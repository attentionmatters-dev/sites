"""What the code says about a system, as input for the pictures (docs/pictures.md).

One reader per picture, chosen by ``facts`` in its model. Each returns ``Facts``:

- ``found``: what a picture must show or deliberately leave out, with the file it comes from;
- ``proofs``: everything a box or a line of the model may refer to;
- ``values``: figures that stand in the texts of the picture.

The readers only read files of the checked-out repositories; they run none of their code.
"""

from __future__ import annotations

import ast
import re
from collections.abc import Callable, Iterator
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml
from python_package import Package

IMAGES = "ghcr.io/attentionmatters-dev"
GATE = "attentionmatters-dev/quality-gate"
NAMESPACE = "kubernetes.io/metadata.name"


@dataclass
class Facts:
    found: dict[str, str] = field(default_factory=dict)
    proofs: set[str] = field(default_factory=set)
    values: dict[str, str] = field(default_factory=dict)

    def add(self, key: str, where: str) -> None:
        self.found.setdefault(key, where)
        self.proofs.add(key)


def manifests(root: Path, pattern: str) -> Iterator[tuple[Path, dict[str, Any]]]:
    """Every readable manifest; encrypted files are left alone."""
    for path in sorted(root.glob(pattern)):
        if ".sops." not in path.name:
            for document in yaml.safe_load_all(path.read_text("utf-8")):
                if document:
                    yield path, document


@dataclass
class Workload:
    key: str
    space: str
    labels: dict[str, str]


def workload(document: dict[str, Any], image: str) -> tuple[Workload, list[str]] | None:
    """A deployment or scheduled job that runs the image, and its command."""
    if document.get("kind") not in ("Deployment", "CronJob"):
        return None
    spec = document["spec"]
    if document["kind"] == "CronJob":
        spec = spec["jobTemplate"]["spec"]
    container = spec["template"]["spec"]["containers"][0]
    if container["image"].split(":")[0] != image:
        return None
    meta = document["metadata"]
    key = f"{meta['namespace']}/{meta['name']}"
    labels = spec["template"]["metadata"]["labels"]
    return Workload(key, meta["namespace"], labels), container.get("command", [])


def _addresses(facts: Facts, document: dict[str, Any]) -> None:
    space = document["metadata"]["namespace"]
    for rule in document["spec"]["rules"]:
        for path in rule["http"]["paths"]:
            facts.proofs.add(f"ingress:{space}/{path['backend']['service']['name']}")
            facts.proofs.add(f"path:{space}:{path['path']}")


def _reached(facts: Facts, document: dict[str, Any], runs: list[Workload], where: str) -> None:
    """Parts of the platform that the network rules open for a workload."""
    chosen = document["spec"]["podSelector"].get("matchLabels", {})
    space = document["metadata"]["namespace"]
    names = {
        target["namespaceSelector"]["matchLabels"][NAMESPACE]
        for rule in document["spec"].get("egress", [])
        for target in rule.get("to", [])
        if "namespaceSelector" in target
    }
    for run in runs:
        if run.space == space and chosen.items() <= run.labels.items():
            for name in names:
                facts.add(f"namespace:{name}", where)
                facts.proofs.add(f"uses:{run.key}:namespace:{name}")


def _workloads(facts: Facts, src: Path, repo: str, package: Package) -> list[Workload]:
    command = re.search(r'CMD \[.*?"([\w.]+):\w+"', (src / repo / "Dockerfile").read_text("utf-8"))
    default = command.group(1) if command else package.name
    hosts = package.hosts()
    runs: list[Workload] = []
    for path, document in manifests(src / "fruehlux", "apps/*/*.yaml"):
        match = workload(document, f"{IMAGES}/{repo}")
        if match is None:
            continue
        run, arguments = match
        named = [a.split(":")[0] for a in arguments if a.startswith(f"{package.name}.")]
        near = package.reachable(named[0] if named else default)
        facts.add(run.key, str(path.relative_to(src)))
        facts.proofs |= {f"uses:{run.key}:module:{m}" for m in near}
        facts.proofs |= {f"uses:{run.key}:host:{h}" for h, by in hosts.items() if by & near}
        if document["kind"] == "CronJob":
            facts.values["runs"] = str(len(document["spec"]["schedule"].split()[1].split(",")))
        runs.append(run)
    return runs


def application(src: Path, repo: str, package: Package) -> Facts:
    """A Python application that runs on fruehlux."""
    facts = Facts(proofs={f"module:{m}" for m in package.files})
    for host, modules in package.hosts().items():
        facts.add(f"host:{host}", str(package.files[min(modules)].relative_to(src)))
    runs = _workloads(facts, src, repo, package)
    for path, document in manifests(src / "fruehlux", "apps/*/*.yaml"):
        if document.get("kind") == "Ingress":
            _addresses(facts, document)
        elif document.get("kind") == "NetworkPolicy":
            _reached(facts, document, runs, str(path.relative_to(src)))
    return facts


def wuffchat(src: Path) -> Facts:
    package = Package(src / "dogbot" / "app", "dogbot")
    facts = application(src, "dogbot", package)
    for module, path in package.files.items():
        if module != package.name:
            facts.add(f"module:{module}", str(path.relative_to(src)))
    for node in ast.walk(package.trees["dogbot.agent"]):
        if isinstance(node, ast.AnnAssign) and ast.unparse(node.target) == "model" and node.value:
            name = str(ast.literal_eval(node.value)).replace("gpt-", "GPT-")
            facts.values["model"] = name.replace("-mini", " mini")
    return facts


def _steps(package: Package) -> set[str]:
    """Steps of the hosted run: those the job passes on and those that always run last."""
    passed = {
        keyword.arg
        for node in ast.walk(package.trees["klarflux.hosted.job"])
        if isinstance(node, ast.Call)
        for keyword in node.keywords
    }
    steps: set[str] = set()
    for node in ast.walk(package.trees["klarflux.run_steps"]):
        if isinstance(node, ast.Call) and ast.unparse(node.func) == "StepEntry":
            name = ast.literal_eval(node.args[0])
            if name in passed or ast.unparse(node.args[2]) == "Phase.FINAL":
                steps.add(name)
    return steps


def klarflux(src: Path) -> Facts:
    code = src / "klarflux"
    package = Package(code / "src", "klarflux")
    facts = application(src, "klarflux", package)
    for step in sorted(_steps(package)):
        facts.add(f"step:{step}", "klarflux/src/klarflux/hosted/job.py")
    script = "".join(p.read_text("utf-8") for p in sorted(code.glob("apps-script/src/*")))
    marks = {"gmail": "gmail.readonly", "drive": "drive.file", "github": "//api.github.com/"}
    for name, mark in marks.items():
        if mark in script:
            facts.add(f"script:{name}", "klarflux/apps-script/src")
    for path in sorted(code.glob(".github/workflows/*.yml")):
        if "klarflux.retrieve" in path.read_text("utf-8"):
            facts.add(f"workflow:{path.name}", str(path.relative_to(src)))
    for proof in list(facts.proofs):
        address = proof.removeprefix("path:klarflux:")
        if address not in (proof, "/") and address in script:
            facts.proofs.add(f"inbound:{address}")
    return facts


def _platform(facts: Facts, src: Path) -> None:
    root = src / "fruehlux"
    for path, document in manifests(root, "clusters/fruehlux/*.yaml"):
        facts.add(f"platform:{document['metadata']['name']}", str(path.relative_to(src)))
    for pattern in ("platform/*/*.yaml", "apps/*/*.yaml"):
        for path, document in manifests(root, pattern):
            where, kind = str(path.relative_to(src)), document.get("kind")
            if kind == "HelmRelease":
                facts.add(f"chart:{document['spec']['chart']['spec']['chart']}", where)
            elif kind == "HelmChartConfig":
                facts.add(f"chart:{document['metadata']['name']}", where)
            elif kind == "Ingress":
                facts.proofs.add(f"ingress-class:{document['spec']['ingressClassName']}")
            elif kind == "NetworkPolicy":
                names = re.findall(rf"'{NAMESPACE}': '([\w-]+)'", str(document))
                facts.proofs |= {f"reaches:{name}" for name in names}


def _apps(facts: Facts, src: Path) -> None:
    path = src / "fruehlux" / "apps" / "kustomization.yaml"
    for name in yaml.safe_load(path.read_text("utf-8"))["resources"]:
        facts.add(f"app:{name}", str(path.relative_to(src)))


def fruehlux(src: Path) -> Facts:
    facts, root = Facts(), src / "fruehlux"
    _apps(facts, src)
    _platform(facts, src)
    for path in sorted(root.glob("infra/*/*.tf")):
        text, where = path.read_text("utf-8"), str(path.relative_to(src))
        for name in re.findall(r'^provider "(\w+)"', text, re.M):
            facts.add(f"provider:{name}", where)
        for name in re.findall(r'^resource "hcloud_server" "(\w+)"', text, re.M):
            facts.add(f"server:{name}", where)
    compose = root / "monitoring" / "compose.yaml"
    for name in yaml.safe_load(compose.read_text("utf-8"))["services"]:
        facts.add(f"monitoring:{name}", str(compose.relative_to(src)))
    sync = root / "clusters" / "fruehlux" / "flux-system" / "gotk-sync.yaml"
    if "attentionmatters-dev/fruehlux" in sync.read_text("utf-8"):
        facts.proofs.add("flux:reads-git")
    if "terraform apply" in (root / ".github/workflows/terraform.yml").read_text("utf-8"):
        facts.proofs.add("ci:terraform-apply")
    return facts


def _services(facts: Facts, src: Path, repo: str) -> None:
    """The AI services the code of a project calls."""
    for folder in ("src", "app"):
        for path in sorted((src / repo / folder).rglob("*.py")):
            text = path.read_text("utf-8")
            for host in re.findall(r"https://(api\.(?:openai|anthropic)\.com)/", text):
                facts.add(f"ai:{host}", str(path.relative_to(src)))
                facts.proofs.add(f"calls:{repo}:{host}")


def landscape(src: Path) -> Facts:
    """All projects together: what runs, which AI services are called, who uses the gate."""
    facts = Facts()
    _apps(facts, src)
    facts.proofs |= {f"runs:{k.removeprefix('app:')}" for k in facts.found}
    repos = sorted(p.parent.name for p in src.glob("*/.github"))
    for repo in repos:
        facts.add(f"repo:{repo}", repo)
        if f"app:{repo}" not in facts.found:
            facts.proofs.add(f"not-deployed:{repo}")
        if GATE in (src / repo / ".github/workflows/ci.yml").read_text("utf-8"):
            facts.proofs.add(f"gate:{repo}")
        _services(facts, src, repo)
    if all(f"gate:{repo}" in facts.proofs for repo in repos):
        facts.proofs.add("gate:all")
    return facts


READERS: dict[str, Callable[[Path], Facts]] = {
    "fruehlux": fruehlux,
    "klarflux": klarflux,
    "landscape": landscape,
    "wuffchat": wuffchat,
}
