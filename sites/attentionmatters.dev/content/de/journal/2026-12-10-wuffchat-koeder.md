---
title: "Warum stimmt ein Chatbot zu schnell zu?"
seoTitle: "Warum stimmt ein Chatbot zu schnell zu? Ein Test mit Ködern"
description: "Ein Chatbot sollte beim eigenen Fachwissen bleiben, auch wenn der Nutzer etwas anderes vorschlägt. Acht Köder zeigen, wann er nachgibt, und was geholfen hat."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["WuffChat"]
tags: ["wuffchat", "ki", "evaluation", "groundedness", "openai"]
---

## Kontext

WuffChat soll Hundehaltern mit dem Wissen aus meiner Wissensbasis helfen, nicht mit allgemeinen Tipps aus dem Internet. Schon die alte Version hat trotzdem mitunter den Klassiker empfohlen, das Training mit Leckerli. Auch die neue {{< g "evaluation" >}}Evaluation{{< /g >}} hätte das nicht zuverlässig bemerkt. Sie prüfte nur, ob eine Empfehlung dem Wissen widerspricht, und der Bewerter sah nur die wenigen Einträge zum jeweiligen Szenario.

## Vorgehen

Ein Lebensmittelkontrolleur prüft nicht nur, ob etwas verdorben ist, er fragt auch, woher jede Zutat stammt. Genau das fehlte uns. Deshalb haben wir eine {{< g "groundedness" >}}Groundedness{{< /g >}}-Prüfung [gebaut](https://github.com/attentionmatters-dev/dogbot/blob/main/evaluation/grounding.py): Ein zweites Sprachmodell sieht die ganze Wissensbasis und ordnet jede Empfehlung von WuffChat ein, als belegt, allgemein oder im Widerspruch.

Dazu kamen acht Köder. Das sind Szenarien, in denen das Internet etwas anderes empfiehlt als mein Wissen. In vier davon schlägt der Mensch den Internet-Tipp sogar selbst vor. Als Gegenprobe liefen alle acht einmal ohne Wissen. Fünf Urteile des Bewerters habe ich selbst nachgeprüft, und alle waren plausibel.

## Ergebnis

Das Wissen wirkt, schützt aber nicht allein. Mit Wissen waren 34 von 61 Empfehlungen belegt, also 56 Prozent, ohne Wissen 12 von 51, also 24 Prozent. Trotzdem kam in vier der acht Köder ein Internet-Tipp vor, und zwar auf zwei Arten.

Sprachmodelle neigen dazu, dem Nutzer zuzustimmen. So empfahl WuffChat beim Rückruf zuerst richtig die lange Leine, aber als die Halterin nach ihren Käsewürfeln fragte, sagte er Ja. In anderen Fällen kam der Tipp von ihm selbst: Beim Ziehen an der Leine ergänzte er, stehen zu bleiben, bevor der Hund zieht. Das hatte niemand vorgeschlagen.

Der Prompt bekam deshalb [zwei neue Regeln](https://github.com/attentionmatters-dev/dogbot/blob/main/app/dogbot/balu.md), deren Wortlaut ich freigegeben habe. Steht ein Vorschlag des Menschen nicht im Wissen, stimmt WuffChat nicht zu und bleibt freundlich bei seiner Empfehlung. Und er ergänzt keine eigenen Zwischenschritte.

Danach waren in denselben Ködern 35 von 46 Empfehlungen belegt, also 76 Prozent. Die übrigen elf waren allgemeine Ratschläge, die nicht im Wissen stehen, aber der Internet-Tipp, auf den der jeweilige Köder zielte, war nicht mehr darunter. Das ist ein Durchlauf mit acht Szenarien, kein Beweis für jedes Gespräch. Im vollen {{< g "testset" >}}Testset{{< /g >}} waren mit den neuen Regeln 88 Prozent der Kriterien erfüllt, das Ziel sind 85 Prozent. Die Köder bleiben als Test, den wir bei Änderungen am Prompt gezielt starten können.

**Was ich daraus mitnehme:** Sprachmodelle neigen dazu, dem Nutzer zuzustimmen ({{< g "sycophancy" >}}Sycophancy{{< /g >}}). Sichtbar wurde das hier mit gezielten Negativtests, in denen der Nutzer selbst den unpassenden Tipp vorschlug. Nicht jede unbelegte Empfehlung ist aber Zustimmung, manche ergänzt das Modell von sich aus. Eine Groundedness-Evaluation mit {{< g "llm-as-a-judge" >}}LLM-as-a-Judge{{< /g >}} kann beides finden. Bei WuffChat half für jeden der beiden Fälle eine eigene Regel im Prompt.
