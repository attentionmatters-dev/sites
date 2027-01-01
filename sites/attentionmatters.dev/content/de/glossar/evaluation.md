---
title: "Evaluation"
seoTitle: "Evaluation bei Sprachmodellen: einfach erklärt"
description: "Was ist eine Evaluation bei Sprachmodellen? Feste Testfälle, feste Kriterien und ein Ergebnis, das man vergleichen kann. Was der Wert sagt und was nicht."
match: ["Evaluation"]
---

Eine Evaluation misst wiederholbar, wie gut ein KI-System seine Aufgabe löst. Dazu gehören festgelegte Testfälle, feste Kriterien für eine gute Antwort und eine Auswertung, die sich über mehrere Läufe vergleichen lässt. Ein einzelner Versuch reicht nicht, weil ein Sprachmodell auf dieselbe Frage nicht immer gleich antwortet.

Das ist wie eine Weinprobe mit Bewertungsbogen. Wer nur einmal nippt, hat einen Eindruck. Wer mit festem Bogen mehrere Gläser verkostet, kann sagen, ob der neue Jahrgang nach diesen Kriterien besser abschneidet.

Zwei verbreitete Ansätze sind:

- **Offline-Evaluation:** Das System läuft gegen ein festes {{< g "testset" >}}Testset{{< /g >}}, meist bevor eine Änderung übernommen wird. Hält ein Wert unter der Schwelle den nächsten Schritt auf, bis er behoben oder ausdrücklich freigegeben ist, wird daraus ein {{< g "quality-gate" >}}Quality Gate{{< /g >}}.
- **Feld-Evaluation:** Geprüft werden echte Fälle aus dem Betrieb. So zeigt sich, ob sich die Qualität dort bestätigt.

Was ein Wert bedeutet, hängt davon ab, was gezählt wurde. Bei WuffChat, dem Chatbot für Hundehalter, waren einmal 88 Prozent erreicht: In zwei Läufen zusammen waren 287 von 326 geprüften Kriterien erfüllt. Das heißt nicht, dass 88 Prozent aller Antworten richtig sind. Was das Testset nicht abfragt, misst die Evaluation auch nicht. Oft bewertet ein zweites Sprachmodell die Antworten. Dann gehört eine Stichprobe durch einen Menschen dazu, denn auch der Bewerter kann sich irren.

Wie eine Evaluation zu einer Entscheidung führt, zeigt der [Vergleich von zwei Wegen, einem Chatbot sein Wissen zu geben]({{< relref "/journal/2026-12-09-wuffchat-wissen-im-kontext" >}}).
