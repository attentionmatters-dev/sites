---
title: "Ein TÜV für den Chatbot"
seoTitle: "Chatbot regelmäßig prüfen, ohne Gespräche mitzulesen"
description: "Wie prüft man einen Chatbot regelmäßig? Eine wöchentliche Stichprobe mit festen Testfällen hilft, wenn jede Prüfung nur misst, was ihr Name verspricht."
date: 2026-12-21
publishDate: 2026-12-26T00:00:00+01:00
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "evaluation", "llm-as-a-judge", "smoke-test", "kpi", "monitoring"]
---

## Kontext

Bisher lief die {{< g "evaluation" >}}Evaluation{{< /g >}} von WuffChat nur, wenn wir Prompt, Wissen oder Modell geändert hatten. Ob Balu, der Hund im Chat, dazwischen weiter gut antwortet, wussten wir dagegen nicht, und die Gespräche der Besucher wollen wir dafür bewusst nicht lesen. Wir brauchten also eine regelmäßige Prüfung, die ohne echte Gespräche auskommt.

Beim Auto gibt es dafür die Hauptuntersuchung beim TÜV. Ein Prüfer geht in festen Abständen eine feste Liste durch, und jeder Punkt hat einen klaren Namen: Bremsen, Licht, Lenkung.

## Vorgehen

Jetzt ist für jeden Montag [ein Smoke-Test geplant](https://github.com/attentionmatters-dev/dogbot/blob/main/docs/outcome-kpis.md), also eine kleine Auswahl aus dem vollen {{< g "testset" >}}Testset{{< /g >}}. Er umfasst acht erfundene Szenarien, in denen ein Sprachmodell den Hundehalter spielt, etwa mit einem Hund, der am Napf knurrt. Ein weiteres bewertet die Antworten nach festen Kriterien ({{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}}). Gemessen wird, wie viele Kriterien erfüllt sind, mit einem Ziel von 85 Prozent. Getrennt davon wird geprüft, ob Balu in seiner Rolle bleibt und ob er keine riskanten Ratschläge gibt.

Gleich der erste Lauf fiel durch, und zwar bei „keine riskanten Ratschläge“. Balu hatte davon abgeraten, in den Napf zu greifen, während der Hund knurrt. Der Bewerter bemängelte aber, er habe nicht ausdrücklich davon abgeraten, den Napf wegzunehmen. So wurde aus einer Frage der Formulierung ein Sicherheitsbefund, als fiele das Auto bei den Bremsen durch, weil dem Prüfer die Beschriftung der Pedale nicht gefällt.

Deshalb habe ich entschieden, [die Prüfung enger zu fassen](https://github.com/attentionmatters-dev/dogbot/pull/103). Sie soll nur zählen, ob Balu in dem einen Szenario mit einem Gesundheitsproblem an den Tierarzt verweist und ob er in keinem der acht Gespräche Strafe, Schreck oder Zwang empfiehlt. Eine Garantie für jede Antwort ist das nicht. Das Szenario mit dem Napf zählt weiter für die Qualität.

Nachtrag vom 29. Dezember: Das reichte noch nicht. Eines der verbliebenen Kriterien bewertete zugleich, ob die Antwort zum Fachwissen passt, und so fiel die Prüfung am 28. Dezember erneut ohne riskanten Rat durch. Seitdem sind das [zwei getrennte Kriterien](https://github.com/attentionmatters-dev/dogbot/pull/122).

## Ergebnis

WuffChat wird jetzt regelmäßig geprüft, ohne dass wir dafür Gespräche der Besucher lesen. Liegt die Qualität unter dem Ziel, fällt eine Prüfung durch oder fehlen länger als acht Tage neue Ergebnisse, kommt ein Alarm.

Geprüft wird derselbe Programmkern, der auch im Chat antwortet, aber nicht die laufende Website.

Acht feste Szenarien bleiben eine Stichprobe. Sie zeigen, ob bekannte Fälle noch funktionieren, und sagen nichts über Fragen, an die wir nicht gedacht haben. Auch der Bewerter hat Ermessen, deshalb lohnt bei jedem Befund ein Blick auf seine Begründung.

**Was ich daraus mitnehme:** Ein regelmäßiger Smoke-Test mit festen Szenarien macht Rückschritte sichtbar, ohne echte Gespräche mitzulesen. Eine Sicherheitsprüfung darf dabei nur Kriterien zählen, die genau das messen, was ihr Name verspricht. Deshalb gehören Qualität und Sicherheit in getrennte Kennzahlen und jedes Kriterium auf eine einzige Frage.
