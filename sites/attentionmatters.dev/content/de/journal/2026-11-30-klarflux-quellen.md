---
title: "Jede Quelle weiß etwas anderes über eine Stelle"
seoTitle: "KI bewertet schlecht: Liegt es am Modell oder an den Daten?"
description: "Bewertet eine KI Daten schlecht, lohnt zuerst der Blick auf die Quelle: Steht dort überhaupt, was das Modell beurteilen soll? Ein Vergleich aus klarflux."
date: 2026-11-30
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "quellen", "daten", "jobsuche", "schema-org"]
---

## Kontext

Wenn eine KI schlecht urteilt, gerät schnell das Modell in Verdacht. Davor lohnt eine einfachere Frage: Stand in den Daten überhaupt, was sie beurteilen sollte?

Bei klarflux, einer Software für die Jobsuche, war die Antwort zunächst nein. Ein Sprachmodell soll dort einschätzen, ob eine Stelle zum Profil des Nutzers passt. Die erste Quelle waren E-Mail-Benachrichtigungen von LinkedIn, und die nennen nur Titel, Arbeitgeber und Ort. Aus einer erfundenen Angabe wie „Projektleitung, Musterstadt“ lässt sich aber nicht ablesen, was jemand dort den ganzen Tag tut. Das Modell hat also Titel beurteilt und nicht Stellen.

## Vorgehen

Wir haben deshalb nicht das Modell getauscht, sondern [die Quellen verglichen](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0023-first-full-text-source.md): Liefern sie den ganzen Text der Anzeige, und war das automatische Lesen nach ihren Regeln damals erlaubt?

Es ist wie bei Zeugen eines Unfalls. Der eine hat nur den Knall gehört, der andere stand daneben. Den ersten länger zu befragen bringt wenig.

Benachrichtigungen per E-Mail enthalten nur die Eckdaten, und die Seiten von Portalen wie LinkedIn liest klarflux nicht automatisch. Bei unserer Prüfung im November schlossen deren Nutzungsbedingungen das aus. Mehr wissen die Arbeitgeber selbst, und dafür gibt es zwei Wege:

- **Karriereseite:** Manche bieten eine Sitemap an, also eine Liste mit den Adressen ihrer offenen Stellen, die für Programme gedacht ist. Der ganze Text steht erst auf der Seite der einzelnen Stelle, manchmal zusätzlich in einem einheitlichen, maschinenlesbaren Format (JobPosting von schema.org).
- **Offizielle Schnittstelle:** Mehrere Systeme, mit denen Firmen ihre Bewerbungen verwalten, geben den ganzen Text direkt an Programme heraus.

Das passt zu einer Regel, die schon vorher feststand ([ADR-0019](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0019-aggregators-and-origins.md)): Ein Portal gibt den Hinweis auf eine Stelle, maßgeblich ist das Original beim Arbeitgeber.

## Ergebnis

Ende November liest klarflux mehrere Arten von Quellen, die den ganzen Text mitbringen. Für jedes Format gibt es einen eigenen Leser, ein weiterer Arbeitgeber mit einem bekannten Format braucht deshalb meist keinen neuen Code.

Zwei Lücken kennen wir bereits. Stellen aus Benachrichtigungen kommen weiter ohne Text. Und beim Ort schreiben die Quellen Unterschiedliches, mal „Remote“, mal nur ein Land, mal mehrere Städte.

Um wie viel die Urteile durch den Text besser werden, haben wir damit noch nicht gemessen. Der Vergleich zeigt nur, welche Quelle dem Modell genug zu lesen gibt. Mit vollständigen Daten kann es immer noch falsch liegen, dann ist das Modell oder die Anweisung an der Reihe.

**Was ich daraus mitnehme:** Vor dem Modellwechsel steht die Prüfung der Datenqualität, zuerst der Vollständigkeit: Enthält jeder Datensatz die Angaben, nach denen das Modell urteilen soll? Offizielle Schnittstellen und strukturierte Daten nach schema.org (JobPosting) liefern sie eher als ein kurzer Hinweis per E-Mail, und ein Adapter pro Format hält die Datenintegration überschaubar.
