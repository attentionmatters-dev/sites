---
title: "Zwei Kurswechsel an einem Tag"
seoTitle: "Architekturentscheidung ändern, ohne die alte zu verlieren"
description: "Eine Architekturentscheidung ändert sich, und die alte Begründung soll erhalten bleiben. Wie ein neuer ADR den alten ablöst, an zwei Beispielen."
date: 2026-12-08
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "adr", "fruehlux", "openai", "hosting"]
---

## Kontext

Wenn sich eine Architekturentscheidung ändert, liegt es nahe, das alte Dokument einfach anzupassen. Dann weiß aber später niemand mehr, warum es einmal anders war.

Bei WuffChat, meinem Chatbot für Hundehalter, standen am 8. Dezember gleich zwei solche Änderungen an. Im November hatten wir festgehalten, dass er beim Anbieter Scalingo laufen und ein Sprachmodell von Anthropic nutzen soll. Inzwischen wollte ich meine Anwendungen auf meiner eigenen Plattform fruehlux betreiben, und beim Sprachmodell habe ich mich für OpenAI entschieden.

## Vorgehen

Wir führen solche Entscheidungen als {{< g "adr" >}}ADR{{< /g >}}, und dafür gilt eine Regel wie in einem Logbuch: Ein alter Eintrag wird nicht überschrieben. Wer den Kurs ändert, schreibt einen neuen dazu.

Für das Hosting heißt das: [ADR-007](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-007-hosting-on-fruehlux.md) löst ADR-004 ab. Im neuen Dokument steht, was sich am Ziel geändert hat, welche drei Möglichkeiten es gab und was die Wahl kostet. WuffChat hängt damit davon ab, dass fruehlux rechtzeitig so weit ist, und an diesem Tag fehlte dort noch der Weg, eine Anwendung aus einem anderen Repository auszuliefern.

Für das Sprachmodell gilt dieselbe Regel: [ADR-008](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-008-runtime-model-openai.md) löst [ADR-006](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-006-runtime-model-anthropic-claude.md) ab. Der neue Eintrag ist hier kürzer und nennt vor allem die Folgen, zum Beispiel dass Entwicklung und Betrieb nun an zwei verschiedenen KI-Anbietern hängen. Am alten ADR ändert sich nur der Status. Dort steht jetzt „abgelöst durch ADR-008“, Begründung und Folgen von damals bleiben lesbar.

Mit dem neuen ADR allein ist es nicht getan. Beim Sprachmodell nannten auch die Arbeitsregeln für die KI und die Anforderungen an den Betrieb noch die alte Wahl. Beides haben wir im selben Zug angepasst.

## Ergebnis

Beide Wechsel brauchten keine Nacharbeit am Code, denn Anwendungscode gab es noch nicht. Später wäre das wohl anders gewesen. Umso wichtiger ist dann, dass jemand nachlesen kann, welche Gründe einmal galten und welche davon weggefallen sind.

Damit ist nicht gesagt, dass die neuen Entscheidungen besser sind. Die ADRs halten nur fest, was bekannt war, als ich entschieden habe.

**Was ich daraus mitnehme:** Eine geänderte Architekturentscheidung bekommt einen neuen ADR, der den alten ablöst (superseded) und auf ihn verweist. Er sollte den Anlass, die Alternativen und auch die unbequemen Folgen nennen. Im selben Pull Request, also im selben Änderungspaket, werden die Stellen angepasst, an denen die alte Entscheidung noch als Regel steht.
