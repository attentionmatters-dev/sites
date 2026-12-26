---
title: "Human in the Loop"
seoTitle: "Was bedeutet Human in the Loop bei KI?"
description: "Human in the Loop heißt: Ein Mensch entscheidet an einer festgelegten Stelle eines automatisierten Ablaufs mit. Dafür muss er nicht jedes Ergebnis prüfen."
match: ["Human in the Loop", "Human-in-the-Loop"]
matchEn: ["human in the loop", "Human in the loop", "Human in the Loop", "human-in-the-loop", "Human-in-the-loop"]
---

Human in the Loop bedeutet, dass ein Mensch an einer festgelegten Stelle eines automatisierten Ablaufs mitentscheidet und so das Ergebnis beeinflusst. Er kann zum Beispiel eine Regel freigeben, ein Ergebnis korrigieren oder die unklaren Fälle übernehmen. Jedes einzelne Ergebnis muss er dafür nicht prüfen. Manche fassen den Begriff enger und meinen nur Abläufe, in denen ein Mensch jede Entscheidung bestätigt.

Bei einer Sortieranlage für Äpfel legt ein Mensch fest, wie groß ein Apfel mindestens sein muss und dass Äpfel mit Druckstellen aussortiert werden. Danach sortiert die Anlage allein. Nur wenn sie nicht sicher ist, ob ein Fleck eine Druckstelle ist, schaut noch einmal jemand hin. In beiden Fällen entscheidet ein Mensch, aber nicht über jeden Apfel.

Bei klarflux, meiner Anwendung für die Stellensuche, entscheide ich über die Regeln. Welche Ausschlusskriterien gelten, [gebe ich frei](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0008-human-approval-for-decisions.md). Den Vergleich der Anzeigen mit diesen Kriterien übernimmt danach die Software.

Der {{< g "shadow-mode" >}}Schattenmodus{{< /g >}} beantwortet eine andere Frage: Was würde ein Filter aussortieren? Dort läuft er zur Probe mit, bevor seine Entscheidungen etwas bewirken. Bei klarflux gebe ich die Regeln auch danach selbst frei. Eine Garantie für richtige Ergebnisse ist die Freigabe nicht, denn auch ein Mensch kann eine unpassende Regel freigeben.
