---
title: "Kann eine KI eine Stelle nach ihrem Titel beurteilen?"
seoTitle: "KI-Guardrails: Wann eine KI nicht entscheiden sollte"
description: "Fehlt der Text einer Anzeige, fehlt der KI die Grundlage für ein Urteil. Warum der Guardrail dafür in den Code gehört und wer dann entscheidet."
date: 2026-12-19
publishDate: 2026-12-27T00:00:00+01:00
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "llm", "guardrails", "human-in-the-loop", "prompt", "triage"]
---

## Kontext

Eine KI sollte nicht urteilen, wenn ihr die Grundlage dafür fehlt. Darauf, dass sie das selbst merkt, ist aber kein Verlass. Es braucht eine Leitplanke, einen Guardrail.

klarflux ist eine Software, die Stellenanzeigen sammelt und eine KI einschätzen lässt, ob eine Rolle zum Nutzer passt. Manche Quellen liefern nur den Titel, etwa E-Mail-Alerts von Jobbörsen, und den Text dazu findet klarflux nicht immer. In den Ergebnissen einer Woche sahen wir, dass die KI solche Anzeigen trotzdem bewertet und viele davon aussortiert hatte, auch solche, deren Titel zum Suchprofil passte.

Das ist, als würde man ein Buch nach seinem Umschlag beurteilen. Der Prompt untersagte es sogar: Aus dem Titel allein sollte die KI keine Anforderungen ableiten. Das kleine Modell hielt sich nur nicht daran.

## Vorgehen

Wir haben deshalb nicht am Prompt weitergearbeitet, sondern die Aufgaben anders verteilt. Ob eine Anzeige einen Text hat, ist keine Frage des Urteils, sondern eine Tatsache, und die kann Code zuverlässig prüfen. Das folgt einem [Grundsatz von klarflux](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0004-separate-retrieval-from-ai-assessment.md): Feste Abläufe stehen im Code, die KI liefert nur Urteile. Über eine Anzeige ohne Text entscheidet sie seitdem nicht mehr mit.

Damit stellt sich die Frage, was mit diesen Anzeigen geschieht. Zuerst greifen feste Regeln, für die der Titel und die übrigen Angaben reichen, etwa zum Ort. Was danach übrig bleibt, kommt in eine tägliche Titel-Triage: Der Nutzer geht die Liste durch, öffnet über den Link die Anzeige, wenn der Titel nicht reicht, und entscheidet selbst. Denn auch für ihn gilt: Ein guter Titel beweist noch nicht, dass die Stelle passt.

Findet klarflux den Text später doch noch, darf die KI urteilen.

## Ergebnis

Ob die Grenze hält, zeigt eine Zahl im Protokoll jedes Laufs: Sie zählt Anzeigen, die ohne Text eine wirksame Bewertung der KI bekommen haben. Ihr Ziel ist null, und jeder andere Wert wird als Befund gemeldet.

Die Entscheidungen aus der Triage werden gespeichert. Wiederholt sich darin ein Muster, soll daraus ein Vorschlag für eine neue Regel werden. Von selbst wird sie nicht gültig, denn dafür muss der Nutzer sie freigeben. Der Preis der Lösung ist seine Zeit: Was die KI nicht mehr aussortiert, sieht jetzt ein Mensch durch.

**Was ich daraus mitnehme:** Ein Verbot im Prompt ist eine Bitte, keine Garantie. Ob die Voraussetzungen für ein Urteil erfüllt sind, gehört als Guardrail in den Code. Und für die Fälle, in denen sie fehlen, braucht es einen festgelegten Weg zu einem Menschen, also {{< g "human-in-the-loop" >}}Human in the Loop{{< /g >}}.
