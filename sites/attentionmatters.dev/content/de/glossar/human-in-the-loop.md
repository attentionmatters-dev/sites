---
title: "Human in the Loop"
seoTitle: "Was bedeutet Human in the Loop bei KI?"
description: "Human in the Loop heißt: Ein Mensch entscheidet an einer festgelegten Stelle eines automatisierten Ablaufs mit. Dafür muss er nicht jedes Ergebnis prüfen."
match: ["Human in the Loop", "Human-in-the-Loop"]
matchEn: ["human in the loop", "Human in the loop", "Human in the Loop", "human-in-the-loop", "Human-in-the-loop"]
---

Human in the Loop bedeutet, dass ein Mensch an einer festgelegten Stelle eines automatisierten Ablaufs mitentscheidet und so das Ergebnis beeinflusst. Er kann zum Beispiel eine Regel freigeben, ein Ergebnis korrigieren oder die unklaren Fälle übernehmen. Jedes einzelne Ergebnis muss er dafür nicht prüfen.

Eine Sortieranlage für Äpfel findet zum Beispiel einen dunklen Fleck, erkennt aber nicht sicher, ob es eine Druckstelle ist. Sie legt den Apfel zur Seite, und ein Mensch sieht ihn sich an und entscheidet, wohin er kommt. Alle eindeutigen Fälle sortiert die Anlage allein.

Bei klarflux, einer Software, die Stellenanzeigen vorsortiert, setzt die Entscheidung laut Architektur früher an, nämlich bei den Regeln. Wird eine neue Regel vorgeschlagen, soll sie erst gelten, [wenn der Nutzer sie freigibt](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md). Danach kann die Software sie auf künftige Anzeigen anwenden, ohne dass er jede einzeln prüft.

Ein Probebetrieb beantwortet eine andere Frage: Was würde ein Filter aussortieren? Er läuft dann nur zur Probe mit, bevor seine Entscheidungen etwas bewirken. Bei der Freigabe entscheidet dagegen ein Mensch, ob eine Regel überhaupt gelten soll. Eine Garantie für richtige Ergebnisse ist das nicht, denn auch ein Mensch kann eine unpassende Regel freigeben.
