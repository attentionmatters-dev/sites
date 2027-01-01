// Page counter (ADR-0037 and ADR-0038 in attentionmatters-dev/fruehlux), the only script
// of the pages. It sends the page address, the domain the visit comes from,
// campaign parameters and clicks on contact links to our own domain. It sets no
// cookies. The privacy statement describes exactly this: change both together.
// The page /opt-out/, made for the owner's own visits and linked nowhere, stores the
// choice not to be counted in the browser where it is pressed.
(function () {
  "use strict";
  var script = document.currentScript;
  var domain = script.dataset.domain;
  var KEY = "am-count";
  var signal = navigator.doNotTrack === "1" || Boolean(navigator.globalPrivacyControl);

  function optedOut() {
    try {
      return localStorage.getItem(KEY) === "off";
    } catch (e) {
      return false; // storage blocked: no choice can have been saved
    }
  }

  // Not on local previews, not for browsers that ask not to be tracked, not for
  // browsers under remote control (our own tests) and not after the opt-out.
  // Asked before every message, so a choice made in another tab counts at once.
  function counted() {
    return location.hostname === domain && !signal && !navigator.webdriver && !optedOut();
  }

  function page() {
    var campaign = new URLSearchParams();
    new URLSearchParams(location.search).forEach(function (value, key) {
      if (/^utm_(source|medium|campaign|content|term)$/.test(key)) campaign.set(key, value);
    });
    var query = campaign.toString();
    return location.pathname + (query ? "?" + query : "");
  }

  function source() {
    try {
      var from = new URL(document.referrer);
      return from.hostname === domain ? "" : from.origin + "/";
    } catch (e) {
      return "";
    }
  }

  function send(name) {
    if (!counted()) return;
    var payload = { website: script.dataset.website, hostname: domain, url: page(), referrer: source() };
    if (name) payload.name = name;
    fetch("/api/send", {
      method: "POST",
      body: JSON.stringify({ type: "event", payload: payload }),
      keepalive: true,
      credentials: "omit",
    }).catch(function () {});
  }

  function contact(link) {
    if (link.protocol === "mailto:") return "contact-email";
    if (link.protocol === "tel:") return "contact-phone";
    if (/(^|\.)linkedin\.com$/.test(link.hostname)) return "contact-linkedin";
    // The profile only, not the links to single repositories.
    if (link.hostname === "github.com" && /^\/[^/]+\/?$/.test(link.pathname)) return "contact-github";
    return "";
  }

  function clicked(event) {
    // auxclick with button 1: opened in a new tab with the middle button.
    if (event.type === "auxclick" && event.button !== 1) return;
    var link = event.target instanceof Element && event.target.closest("a[href]");
    var name = link && contact(link);
    if (name) send(name);
  }

  // The page /opt-out/: shows what applies in this browser and switches it.
  function settings(panel) {
    var status = panel.querySelector("[role=status]");
    var button = panel.querySelector("button");

    function show() {
      var off = optedOut();
      status.textContent = signal ? panel.dataset.signal : off ? panel.dataset.stopped : panel.dataset.counted;
      button.textContent = off ? panel.dataset.turnOn : panel.dataset.turnOff;
      button.hidden = signal;
    }

    button.addEventListener("click", function () {
      var off = !optedOut();
      try {
        if (off) localStorage.setItem(KEY, "off");
        else localStorage.removeItem(KEY);
      } catch (e) {
        // Reported below: the choice was not saved.
      }
      show();
      if (optedOut() !== off) status.textContent = panel.dataset.failed;
    });
    window.addEventListener("storage", show);
    window.addEventListener("pageshow", show);
    show();
  }

  // Visits to the settings page itself are not counted.
  var panel = document.querySelector("[data-counting]");
  if (panel) return settings(panel);

  document.addEventListener("click", clicked);
  document.addEventListener("auxclick", clicked);
  send();
})();
