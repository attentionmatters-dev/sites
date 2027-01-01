"""The page counter counts visitors as described in the privacy statement, and nobody else.

Runs static/js/count.js in Node with a small stand-in for the browser.
"""

from __future__ import annotations

import json
import subprocess
import unittest
from pathlib import Path
from typing import Any

SCRIPT = Path(__file__).parent.parent / "themes/attention-matters/static/js/count.js"
# Each step opens a page or clicks; the storage lives on between them like in a browser.
BROWSER = r"""
const vm = require("vm");
const { code, steps } = JSON.parse(require("fs").readFileSync(0, "utf8"));
const stored = new Map();
const seen = [];
for (const step of steps) {
  const sent = [], onDocument = {}, onButton = {};
  const guard = () => { if (step.blocked) throw new Error("SecurityError"); };
  class Element { closest() { return new URL(step.click); } }
  const status = {}, button = { addEventListener: (type, run) => { onButton[type] = run; } };
  const panel = {
    dataset: {
      counted: "on", stopped: "off", signal: "signal", failed: "failed",
      turnOn: "+", turnOff: "-",
    },
    querySelector: (selector) => (selector === "button" ? button : status),
  };
  vm.runInNewContext(code, {
    URL, URLSearchParams, Element,
    window: { addEventListener() {} },
    location: new URL(step.url || "https://example.dev/de/?utm_source=x&secret=1"),
    navigator: step.navigator || {},
    localStorage: {
      getItem: (key) => { guard(); return stored.has(key) ? stored.get(key) : null; },
      setItem: (key, value) => { guard(); stored.set(key, value); },
      removeItem: (key) => { guard(); stored.delete(key); },
    },
    document: {
      currentScript: { dataset: { domain: "example.dev", website: "id" } },
      referrer: "https://search.example/path",
      querySelector: () => (step.settings ? panel : null),
      addEventListener: (type, run) => { onDocument[type] = run; },
    },
    fetch: (url, options) => {
      sent.push([url, JSON.parse(options.body).payload]);
      return Promise.resolve();
    },
  });
  if (step.otherTab) stored.set("am-count", "off");
  if (step.click) onDocument.click({ type: "click", target: new Element() });
  if (step.press) onButton.click();
  const { textContent, hidden } = button;
  seen.push({ sent, status: status.textContent, button: textContent, hidden });
}
console.log(JSON.stringify(seen));
"""
VISIT: dict[str, Any] = {"click": "mailto:a@example.dev"}
SETTINGS: dict[str, Any] = {"settings": True}
PRESS: dict[str, Any] = {"settings": True, "press": True}


def browse(*steps: dict[str, Any]) -> list[dict[str, Any]]:
    data = json.dumps({"code": SCRIPT.read_text("utf-8"), "steps": steps})
    run = subprocess.run(
        ["node", "-e", BROWSER], input=data, capture_output=True, text=True, check=True
    )
    seen: list[dict[str, Any]] = json.loads(run.stdout)
    return seen


class CountTest(unittest.TestCase):
    def test_visitor_is_counted(self) -> None:
        view = {
            "website": "id",
            "hostname": "example.dev",
            "url": "/de/?utm_source=x",
            "referrer": "https://search.example/",
        }
        click = {**view, "name": "contact-email"}
        self.assertEqual(browse(VISIT)[0]["sent"], [["/api/send", view], ["/api/send", click]])

    def test_opt_out_stops_every_message_until_it_is_taken_back(self) -> None:
        off, visit, again, back, counted = browse(PRESS, VISIT, SETTINGS, PRESS, VISIT)
        self.assertEqual((off["status"], off["button"]), ("off", "+"))
        self.assertEqual(visit["sent"], [])
        self.assertEqual((again["status"], again["button"]), ("off", "+"))
        self.assertEqual((back["status"], back["button"]), ("on", "-"))
        self.assertEqual(len(counted["sent"]), 2)

    def test_opt_out_in_another_tab_counts_at_once(self) -> None:
        self.assertEqual(len(browse({**VISIT, "otherTab": True})[0]["sent"]), 1)

    def test_settings_page_is_not_counted(self) -> None:
        self.assertEqual(browse(SETTINGS, PRESS)[0]["sent"], [])

    def test_signals_remote_control_and_previews_are_not_counted(self) -> None:
        for navigator in ({"doNotTrack": "1"}, {"globalPrivacyControl": True}, {"webdriver": True}):
            self.assertEqual(browse({**VISIT, "navigator": navigator})[0]["sent"], [])
        self.assertEqual(browse({**VISIT, "url": "http://localhost/"})[0]["sent"], [])

    def test_signal_is_shown_instead_of_the_button(self) -> None:
        seen = browse({**SETTINGS, "navigator": {"doNotTrack": "1"}})[0]
        self.assertEqual((seen["status"], seen["hidden"]), ("signal", True))

    def test_blocked_storage_is_reported_and_visitor_still_counted(self) -> None:
        pressed, visit = browse({**PRESS, "blocked": True}, {**VISIT, "blocked": True})
        self.assertEqual(pressed["status"], "failed")
        self.assertEqual(len(visit["sent"]), 2)


if __name__ == "__main__":
    unittest.main()
