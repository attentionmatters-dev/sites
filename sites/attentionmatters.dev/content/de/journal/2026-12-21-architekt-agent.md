---
title: "Wer räumt hinter den Agenten auf?"
seoTitle: "Was die CI nicht findet: ein Architekt-Agent prüft nach"
description: "Automatische Prüfungen finden nur, wofür es eine Regel gibt. Was ein Architekt-Agent zusätzlich gefunden hat und warum ein Mensch entscheidet."
date: 2026-12-21
publishDate: 2026-12-29
projects: ["Attention Matters"]
---

## Kontext

In meinen Projekten schreibt überwiegend Claude den Code, und die CI, also eine Reihe automatischer Prüfungen, kontrolliert jede Änderung. Sie findet aber nur, wofür es eine Regel gibt. Dass der Code eines Experiments nach der Entscheidung noch im Repository liegt oder eine README einen veralteten Stand beschreibt, fällt ihr nicht auf. Einzeln ist das harmlos. Sammelt es sich, wird es zum Problem, denn auch der nächste Agent liest dort nach und hält es womöglich für richtig.

## Vorgehen

Für solche Reste haben wir einen Architekt-Agenten. Sein Vorbild ist die interne Revision im Unternehmen: Sie prüft nicht jeden einzelnen Vorgang, sondern schaut mit Abstand auf das Ganze, schreibt einen Bericht und überlässt die Entscheidung der Geschäftsleitung.

Die CI vergleicht jede Änderung mit festen Regeln. Der Agent soll regelmäßig und unabhängig von einzelnen Änderungen auf den Stand der Repositories schauen und nach Resten, Widersprüchen und Lücken suchen. Dafür braucht es ein Urteil, und das kann falsch sein. Deshalb entscheide ich über jeden Fund.

## Ergebnis

Schon der erste Bericht hat echte Reste gefunden:

- In fruehlux, meiner Cloud-Plattform, standen sechs Architekturentscheidungen noch als Vorschlag da, obwohl sie bereits angenommen und umgesetzt waren.
- In WuffChat, meinem Chatbot für Hundehalter, [lag noch der Code eines abgeschlossenen Experiments](https://github.com/attentionmatters-dev/dogbot/pull/105).
- Die README dieser Website [kündigte einen Link zum Chat an](https://github.com/attentionmatters-dev/sites/pull/62), den es schon gab.

Ein anderer Fund zeigt, wie sich beide Prüfungen ergänzen. Die Seiten dieser Website sollen nichts von fremden Servern laden, und ein Skript prüft das bei jeder Änderung. Für das Skript selbst gab es aber keinen Test. Wäre es kaputtgegangen, hätte die CI weiter Grün gezeigt. Jetzt [bauen Tests absichtlich fehlerhafte Seiten](https://github.com/attentionmatters-dev/sites/pull/66) und stellen fest, ob die Prüfung sie ablehnt. So ist aus einem Fund des Agenten ein fester Test geworden.

Eine Korrektur hat der Agent nach meiner Freigabe selbst als Pull Request vorgeschlagen. Eine feste Prüfung weist dabei Änderungen an Regeln, Workflows, Prompts und Abhängigkeiten zurück, und übernommen wird ein solcher Vorschlag nicht von selbst. Was der Agent übersehen hat, zeigt sein Bericht allerdings nicht.

**Was ich daraus mitnehme:** Ein Qualitäts-Agent ersetzt keine CI, sondern ergänzt sie. Was sich als klare Regel formulieren lässt, gehört in einen deterministischen Check bei jeder Änderung, und dieser Check braucht selbst einen Test. Für veraltete Dokumentation oder toten Code eignet sich ein regelmäßiges Architektur-Review durch einen Agenten, der Funde meldet und die Entscheidung einem Menschen überlässt ({{< g "human-in-the-loop" >}}Human in the Loop{{< /g >}}).
