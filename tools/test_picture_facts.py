"""Reading the facts for the pictures from small sample repositories."""

from __future__ import annotations

from pathlib import Path

import picture_facts
import pytest
from python_package import Package


def write(root: Path, files: dict[str, str]) -> None:
    for name, text in files.items():
        path = root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, "utf-8")


DEPLOYMENT = """kind: Deployment
metadata: {name: app, namespace: space}
spec:
  template:
    metadata: {labels: {app: app}}
    spec: {containers: [{image: "ghcr.io/attentionmatters-dev/sample:1"}]}
---
kind: CronJob
metadata: {name: run, namespace: space}
spec:
  schedule: "0 6,12 * * *"
  jobTemplate:
    spec:
      template:
        metadata: {labels: {app: run}}
        spec:
          containers:
            - image: ghcr.io/attentionmatters-dev/sample:1
              command: [python, -m, sample.job]
---
kind: Deployment
metadata: {name: other, namespace: space}
spec:
  template:
    metadata: {labels: {}}
    spec: {containers: [{image: "example.com/other:1"}]}
---
kind: Ingress
metadata: {name: app, namespace: space}
spec:
  rules: [{http: {paths: [{path: /, backend: {service: {name: app}}}]}}]
---
kind: NetworkPolicy
metadata: {name: run, namespace: space}
spec:
  podSelector: {matchLabels: {app: run}}
  egress:
    - to:
        - namespaceSelector: {matchLabels: {kubernetes.io/metadata.name: database}}
        - ipBlock: {cidr: 0.0.0.0/0}
"""


@pytest.fixture
def code(tmp_path: Path) -> Path:
    write(
        tmp_path,
        {
            "sample/Dockerfile": 'CMD ["uvicorn", "sample.web:app"]\n',
            "sample/src/sample/__init__.py": "",
            "sample/src/sample/web.py": '"""https://docs.example.com/"""\nfrom . import shared\n',
            "sample/src/sample/shared.py": 'URL = "https://shared.example.com/v1"\n',
            "sample/src/sample/job.py": 'import sample.shared\nAI = "https://ai.example.com/v1"\n',
            "sample/src/sample/demo.py": 'FAKE = "https://fake.example.com/"\n',
            "fruehlux/apps/space/app.yaml": DEPLOYMENT,
            "fruehlux/apps/space/key.sops.yaml": "not: [readable",
        },
    )
    return tmp_path


def test_application_reads_the_code(code: Path) -> None:
    facts = picture_facts.application(code, "sample", Package(code / "sample/src", "sample"))
    assert set(facts.found) == {
        "host:ai.example.com",
        "host:shared.example.com",
        "namespace:database",
        "space/app",
        "space/run",
    }
    assert facts.values == {"runs": "2"}
    assert "uses:space/app:host:shared.example.com" in facts.proofs
    assert "uses:space/app:host:ai.example.com" not in facts.proofs
    assert "uses:space/run:host:ai.example.com" in facts.proofs
    assert "uses:space/run:namespace:database" in facts.proofs
    assert "uses:space/app:namespace:database" not in facts.proofs
    assert "ingress:space/app" in facts.proofs


def test_landscape_reads_all_projects(tmp_path: Path) -> None:
    gate = "uses: attentionmatters-dev/quality-gate@1\n"
    write(
        tmp_path,
        {
            "fruehlux/apps/kustomization.yaml": "resources: [dogbot]\n",
            "fruehlux/.github/workflows/ci.yml": gate,
            "dogbot/.github/workflows/ci.yml": gate,
            "dogbot/app/ai.py": 'URL = "https://api.openai.com/v1"\n',
        },
    )
    facts = picture_facts.landscape(tmp_path)
    assert {"runs:dogbot", "calls:dogbot:api.openai.com", "gate:all"} <= facts.proofs
    assert "not-deployed:fruehlux" in facts.proofs
    write(tmp_path, {"halokline/.github/workflows/ci.yml": "jobs: {}\n"})
    assert "gate:all" not in picture_facts.landscape(tmp_path).proofs


def test_klarflux_reads_steps_and_script(code: Path) -> None:
    entries = {"boards": "FETCH", "save": "FINAL", "old": "FETCH"}
    steps = "".join(f'StepEntry("{name}", f, Phase.{p})\n' for name, p in entries.items())
    path = "apps-script/src/main.js"
    write(
        code / "klarflux",
        {
            "Dockerfile": "FROM scratch\n",
            "src/klarflux/hosted/job.py": "run(boards=1)\n",
            "src/klarflux/run_steps.py": steps,
            path: "gmail.readonly /inbound/alerts",
            ".github/workflows/retrieve.yml": "run: python -m klarflux.retrieve\n",
        },
    )
    address = DEPLOYMENT.replace("path: /,", "path: /inbound/alerts,").replace(
        "namespace: space", "namespace: klarflux"
    )
    write(code, {"fruehlux/apps/space/app.yaml": address})
    facts = picture_facts.klarflux(code)
    assert {"step:boards", "step:save", "script:gmail", "workflow:retrieve.yml"} <= set(facts.found)
    assert "step:old" not in facts.found
    assert "inbound:/inbound/alerts" in facts.proofs


def test_wuffchat_reads_modules_and_model(code: Path) -> None:
    agent = 'class Agent:\n    model: str = "gpt-5.4-mini"\n'
    write(code / "dogbot", {"Dockerfile": "FROM scratch\n", "app/dogbot/agent.py": agent})
    facts = picture_facts.wuffchat(code)
    assert facts.values == {"model": "GPT-5.4 mini"}
    assert "module:dogbot.agent" in facts.found


def test_fruehlux_reads_the_platform(tmp_path: Path) -> None:
    chart = "kind: HelmRelease\nspec: {chart: {spec: {chart: loki}}}\n"
    policy = "kind: NetworkPolicy\nspec: {to: {kubernetes.io/metadata.name: database}}\n"
    config = "kind: HelmChartConfig\nmetadata: {name: traefik}\n"
    ingress = "kind: Ingress\nspec: {ingressClassName: traefik}\n"
    write(
        tmp_path / "fruehlux",
        {
            "apps/kustomization.yaml": "resources: [dogbot]\n",
            "clusters/fruehlux/apps.yaml": "metadata: {name: apps}\n",
            "clusters/fruehlux/flux-system/gotk-sync.yaml": "url: attentionmatters-dev/fruehlux\n",
            "platform/logs/all.yaml": "---\n".join([chart, policy, config, ingress]),
            "infra/hetzner/main.tf": 'provider "hcloud" {}\nresource "hcloud_server" "node" {}\n',
            "monitoring/compose.yaml": "services: {grafana: {}}\n",
            ".github/workflows/terraform.yml": "run: terraform apply\n",
        },
    )
    facts = picture_facts.fruehlux(tmp_path)
    assert set(facts.found) == {
        "app:dogbot",
        "chart:loki",
        "chart:traefik",
        "monitoring:grafana",
        "platform:apps",
        "provider:hcloud",
        "server:node",
    }
    assert {"reaches:database", "flux:reads-git", "ci:terraform-apply"} <= facts.proofs
