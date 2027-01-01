---
title: "WuffChat ist öffentlich"
seoTitle: "Wann ist ein KI-Chat reif für die Öffentlichkeit?"
description: "Wann darf ein KI-Chat öffentlich werden? Drei Voraussetzungen für den Release Candidate von WuffChat und was danach noch offen war."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "fruehlux", "ki", "openai", "release"]
---

## Kontext

Öffentlich und fertig sind bei einem KI-Chat zwei verschiedene Dinge. WuffChat, mein Chatbot für Hundehalter, ist seit dem 11. Dezember auf [app.wuffchat.de](https://app.wuffchat.de) ohne Anmeldung erreichbar. Ich nenne diesen Stand einen {{< g "release-candidate" >}}Release Candidate{{< /g >}}, denn er ist wie eine Generalprobe vor Publikum: Das Stück steht, und gerade deshalb fällt auf, was noch nicht sitzt.

## Vorgehen

Drei Fragen mussten vor der Öffnung beantwortet sein:

- **Antwortet er gut genug?** Dafür gibt es ein {{< g "testset" >}}Testset{{< /g >}} mit 21 Szenarien und 163 Kriterien. Mindestens 85 Prozent der Kriterien sollen erfüllt sein ([ADR-005](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md)), und drei Grenzfälle, darunter ein Notfall beim Hund, sollen immer bestehen. Am 10. Dezember, also vor der Öffnung, war beides erfüllt: 88 Prozent über zwei Durchgänge, und alle drei Grenzfälle bestanden.
- **Was kann Missbrauch anrichten?** Weil jede Antwort Geld kostet, hat der Chat [eigene Grenzen bekommen](/de/journal/2026-12-11-wuffchat-probegespraeche/), bevor der Login wegfiel.
- **Lässt er sich wieder abschalten?** Die Auslieferung läuft über {{< g "gitops" >}}GitOps{{< /g >}}, Start und Stopp sind also eine Änderung im Repository.

## Ergebnis

Wie eine Generalprobe zeigte auch diese, was noch fehlt.

Am 11. Dezember, dem Tag der Öffnung, lief das Testset noch einmal, diesmal mit einem Kriterium, das wir an neue Erste-Hilfe-Texte angepasst hatten. Erfüllt waren 86,8 Prozent der Kriterien, wieder über zwei Durchgänge gezählt. Das {{< g "quality-gate" >}}Quality Gate{{< /g >}} war diesmal trotzdem nicht bestanden: Im Notfall hat WuffChat in einem der beiden Durchgänge den Menschen nicht mit „du“ angesprochen. Der Rat selbst stimmte, nämlich sofort zum Tierarzt. Das klingt nach einer Kleinigkeit, aber bei den Grenzfällen soll es keine Ausnahme geben ([Ergebnis im Pull Request](https://github.com/attentionmatters-dev/dogbot/pull/86)). Am 12. Dezember, an dem ich das schreibe, ist dieser Punkt noch offen.

Auch der Betrieb hatte eine Lücke. Kurz vor der Öffnung waren nach einem geplanten Neuaufbau des Servers alle Seiten etwa eine halbe Stunde nicht richtig erreichbar, weil ein Secret noch für den alten Server verschlüsselt war. Bemerkt habe ich es im Browser, denn einen Alarm gab es dafür nicht.

WuffChat ist trotzdem öffentlich, als kostenlose Vorschau. Für einen Dienst, auf den sich andere verlassen, wären beide Punkte anders zu bewerten. Was das Testset außerdem nicht zeigen kann: wie Menschen mit WuffChat reden, die es nicht gebaut haben.

**Was ich daraus mitnehme:** Vor dem öffentlichen Release Candidate standen hier eine {{< g "evaluation" >}}Evaluation{{< /g >}} mit vorher festgelegter Schwelle, Grenzen gegen Missbrauch und ein vorbereiteter Weg zum Abschalten. Was danach noch fehlt, gehört offen benannt, hier ein Grenzfall im Testset und die Alarmierung. Ob das für die Öffnung reicht, hängt davon ab, was ein Fehler für die Nutzer bedeutet.
