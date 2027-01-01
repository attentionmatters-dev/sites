---
title: "Aus fünf Websites wird eine"
seoTitle: "Eine gemeinsame Website oder viele einzelne?"
description: "Wann ist eine gemeinsame Website besser als mehrere einzelne? An fünf eigenen Seiten: was für das Zusammenlegen sprach und welchen Nachteil es hat."
date: 2026-12-11
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "hugo", "gitops", "container", "i18n", "adr"]
---

## Kontext

Ob mehrere Websites zusammengehören, entscheidet sich an zwei Fragen: Was teilen sie, und wie bewegen sich Besucher zwischen ihnen? Für meine Dachmarke Attention Matters und ihre vier Projekte waren zunächst fünf einzelne Seiten vorgesehen, jede mit eigener Domain und eigenem Repository, also einer eigenen Ablage für Texte und Code.

## Vorgehen

Die erste Frage führte zu einem gemeinsamen Repository. Alle Seiten sollten dasselbe Design haben und sich selten ändern. Fünf Repositories hätten bedeutet, Design, Bauprozess und Auslieferung mehrfach zu pflegen. Deshalb kamen zuerst drei Seiten aus einem Repository und in einem Paket, die beiden anderen folgten kurz darauf.

Einen Tag später standen die fünf Seiten unter fünf Adressen, und da kam die zweite Frage. Für Besucher war es wie in einem Haus, in dem jedes Zimmer nur über die Straße zu erreichen ist: Wer von der Startseite zu einem Projekt wollte, landete auf einer anderen Domain mit einem anderen Menü und musste für das Journal wieder zurück. Dieselbe Technik dahinter half dem Besucher nicht. Mit [ADR-0024](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0024-project-pages-under-attentionmatters-dev.md) habe ich die Projekte deshalb zu Unterseiten von attentionmatters.dev gemacht, mit einem Menü und einem Journal. Die Projekt-Domains leiten dorthin weiter.

Der Chat von WuffChat blieb dagegen getrennt. Er soll sich auf dem Smartphone wie eine App benutzen lassen, und da stört alles, was nicht zum Gespräch gehört.

Am selben Tag kam die englische Fassung dazu. Die Übersetzung musste nur in ein Repository eingebaut werden.

## Ergebnis

Es gibt jetzt eine Website in zwei Sprachen. Eine neue Seite ist im Kern eine weitere Datei, und die Auslieferung über {{< g "gitops" >}}GitOps{{< /g >}} ist für alle dieselbe.

Der Nachteil: Ein Fehler beim Bauen hält alle Seiten auf, und eine fehlerhafte Version trifft alle zugleich. Zurück geht es, indem die vorherige Version wieder in Git eingetragen wird.

Für andere Fälle kann die Antwort anders ausfallen. Haben die Seiten verschiedene Teams, ein eigenes Design oder eigene Zeitpläne, überwiegen womöglich die Vorteile der Trennung. Auch ein Projekt, aus dem ein eigenes Produkt wird, kann seine Domain wieder selbst nutzen.

**Was ich daraus mitnehme:** Ein gemeinsames Repository passt zu Seiten, die Design und Auslieferung teilen. Ob es auch eine gemeinsame Website sein soll, ist eine eigene Frage der Informationsarchitektur, und die beantwortet der Weg des Besuchers und nicht die Technik.
