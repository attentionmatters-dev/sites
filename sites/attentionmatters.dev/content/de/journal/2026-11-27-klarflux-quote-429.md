---
title: "Die Architektur stand, nur die Quote fehlte"
seoTitle: "Keine Quote für das KI-Modell: Was nun?"
description: "Ohne Quote für das KI-Modell scheiterte in klarflux jeder Aufruf mit Fehler 429. Was vor der Entscheidung zu prüfen ist und welcher Ausweg half."
date: 2026-11-27
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "claude", "google", "vertex-ai", "adr"]
---

## Kontext

Ob ein KI-Modell bei einem Cloud-Anbieter verfügbar ist, sagt noch nicht, ob das eigene Konto es auch nutzen darf. Dazwischen liegt die Quote, also die Menge, die der Anbieter einem Projekt zuteilt. An ihr ist meine erste Entscheidung für klarflux gescheitert.

klarflux ist eine Software für die Jobsuche, und ein Sprachmodell sollte dort neue Stellen grob einschätzen. Ich wollte Claude Haiku, ein Modell von Anthropic, über Vertex AI nutzen, die KI-Plattform von Google ([ADR-0021](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0021-ai-model-access.md)). Dafür sprach viel: Die Anmeldung bei Google lief schon ohne gespeicherten Schlüssel, und die Verarbeitung wäre in der EU geblieben.

## Vorgehen

Jeder Aufruf kam mit `429 RESOURCE_EXHAUSTED` zurück. Das klingt nach zu vielen Anfragen, war hier aber etwas anderes: Unser neues Projekt hatte für Modelle von Partnern wie Anthropic gar keine Quote. Ich habe eine beantragt, und Google hat abgelehnt, bis Projekt und Abrechnungskonto länger bestehen.

Es war wie bei einem Neubau, dessen Leitungen schon liegen, den der Netzbetreiber aber noch nicht ans Netz nimmt. An den Leitungen zu arbeiten hilft dann nicht.

Damit blieben drei Wege. Warten hätte diesen Schritt um Tage verzögert, mit offenem Ausgang. Auch die Gemini-Modelle von Google, die wir ausprobiert haben, standen dem neuen Projekt nicht zur Verfügung. Also haben wir noch am selben Tag auf die Schnittstelle von Anthropic umgestellt ([ADR-0022](https://github.com/attentionmatters-dev/klarflux/blob/main/docs/architecture/adr/0022-anthropic-api-for-role-fit.md)).

Der Ausweg hat einen Preis. Es gibt nun doch einen Schlüssel, der geschützt werden muss, und die Verarbeitung ist nicht mehr ausdrücklich auf die EU festgelegt. Das habe ich abgewogen und für diesen Zweck akzeptiert. In einem anderen Projekt kann genau dieser Punkt den Ausweg ausschließen.

## Ergebnis

Seit dem 27. November kann klarflux neue Stellen mit Claude Haiku einschätzen, zunächst nur zur Probe und ohne etwas auszusortieren. Der Anbieter ist eine Einstellung, und der Teil des Codes für Vertex AI bleibt erhalten. Kommt die Quote später, lässt sich der Weg über Google erneut prüfen. Die Änderungen in Google Cloud haben wir zurückgebaut, damit dort keine ungenutzten Berechtigungen liegen bleiben.

Auch eine erteilte Quote ist übrigens keine Zusage, dass immer genug Kapazität da ist. Ein erfolgreicher Probeaufruf zeigt nur, dass der Zugang an diesem Tag funktioniert.

**Was ich daraus mitnehme:** Vor einer Architekturentscheidung für ein KI-Modell gehört ein echter Aufruf aus dem eigenen Cloud-Projekt, dazu ein Blick auf Quote und Freischaltung. Ein Provider-Adapter hinter einer Konfiguration hält den Ausweg offen. Und ein {{< g "adr" >}}ADR{{< /g >}} darf am selben Tag abgelöst werden, solange beide Entscheidungen mit Begründung nachlesbar bleiben.
