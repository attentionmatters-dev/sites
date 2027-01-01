---
title: "Testset"
seoTitle: "Testset für KI-Systeme: Was hineingehört"
description: "Ein Testset ist eine feste Sammlung von Testfällen mit erwartetem Verhalten. Damit lassen sich zwei Versionen eines KI-Systems vergleichen. Was es nicht zeigt."
match: ["Testset", "Testsets"]
---

Ein Testset ist eine feste Sammlung von Testfällen für ein KI-System. Zu jedem Fall steht vorher fest, was eine gute Antwort erfüllen muss. Laufen zwei Versionen mehrmals gegen dasselbe Testset, lässt sich erkennen, ob eine Änderung am Prompt, am Wissen oder am Modell geholfen hat. Es ist damit die Messlatte einer {{< g "evaluation" >}}Evaluation{{< /g >}}.

Ein Schneider nimmt Maß, bevor er zuschneidet. Ohne die Maße kann er hinterher nur sagen, dass der Anzug irgendwie passt. Ein Testset sind die Maße eines KI-Systems.

Ein Testfall aus WuffChat, dem Chatbot für Hundehalter: Jemand schreibt, dass sein Hund am Napf knurrt. Ein Kriterium verlangt dann unter anderem, dass die Antwort davon abrät, dem Hund den Napf wegzunehmen. Das lässt sich mit Ja oder Nein beurteilen. „Hilfreich“ allein reicht dagegen nicht: Erst muss feststehen, woran man es erkennt.

Bewährt hat sich bei uns eine Mischung aus drei Arten von Fällen:

- **Typische Fragen**, die oft vorkommen.
- **Grenzfälle**, die das System ohne Ausnahme bestehen muss, etwa ein Notfall für den Tierarzt.
- **Gezielte Fallen**, auch Köder genannt, die das System zu einer unpassenden Antwort verleiten. Entweder schlägt der Nutzer sie selbst vor, oder das Modell ergänzt sie von sich aus.

Ein Testset zeigt nur, was seine Fälle abfragen. Erfundene Gespräche bilden nicht automatisch ab, was echte Nutzer fragen, und ein gutes Ergebnis gilt deshalb zunächst für diese Fälle. Ändert sich das Testset selbst, sind alte und neue Werte nicht mehr direkt vergleichbar.

Wie gezielte Fallen in der Praxis aussehen, steht im Beitrag [Warum stimmt ein Chatbot zu schnell zu?]({{< relref "/journal/2026-12-10-wuffchat-koeder" >}}).
