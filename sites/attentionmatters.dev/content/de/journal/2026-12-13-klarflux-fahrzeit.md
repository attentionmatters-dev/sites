---
title: "Alle Tests grün, und trotzdem kein Ergebnis"
seoTitle: "API-Integration: Warum grüne Tests mit Mocks nicht reichen"
description: "Ein Mock kann dieselbe falsche Annahme enthalten wie der eigene Code. Wie ein Accept-Header das zeigte und warum der Fehler nichts aussortieren konnte."
date: 2026-12-13
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "mock", "api", "integrationstest", "accept-header", "fail-safe"]
---

## Kontext

Grüne Tests zeigen, dass ein Programm mit der Schnittstelle zurechtkommt, die wir uns vorgestellt haben. Ob der echte Dienst genauso antwortet, zeigt erst der Kontakt mit ihm.

Bei klarflux, einer Software, die Stellenanzeigen vorsortiert, haben wir das an einem Kartendienst gelernt. Die Software soll prüfen, ob ein Arbeitsort mit dem Auto in einer vorgegebenen Zeit erreichbar ist. Dafür fragt sie openrouteservice zweimal: Zuerst wird aus dem Ortsnamen eine Koordinate (Geocoding), danach aus zwei Koordinaten eine Strecke mit Fahrzeit (Routing). Aus unserer Entwicklungsumgebung war der Dienst nicht erreichbar, deshalb haben wir nur mit nachgebauten Antworten getestet, also mit {{< g "mock" >}}Mocks{{< /g >}}.

Ein Mock ist wie ein Flugsimulator: Er trainiert genau das, was seine Entwickler über das echte Flugzeug wussten.

## Vorgehen

Im ersten echten Lauf fragte klarflux 100 Orte ab und berechnete keine einzige Strecke. Das Geocoding funktionierte, das Routing nicht. [Die Ursache](https://github.com/attentionmatters-dev/klarflux/pull/278) war ein Header: Unser Client verlangte über `Accept` die Antwort als `application/json`, das Routing antwortet aber als GeoJSON (`application/geo+json`). Diese Anfrage lehnt der Dienst ab. In unseren Tests kam die Ablehnung nicht vor, weil wir beim Nachbauen der Antworten selbst nichts von ihr wussten.

Dass der erste Lauf mehr zeigen würde als die Tests, hatten wir eingeplant. [Schon beim Einbau](https://github.com/attentionmatters-dev/klarflux/pull/277) stand fest, dass wir danach die Zähler im Protokoll prüfen: Wie viele Orte wurden abgefragt, wie viele Strecken berechnet? Null Strecken bei 100 Orten fielen sofort auf. Für viele Orte braucht es zwar gar keine Strecke, weil sie schon in der Luftlinie zu weit weg liegen, aber die 24 Anfragen, die nötig gewesen wären, waren alle gescheitert. Seit der Korrektur akzeptiert der Client beide Formate, und der nächste Lauf berechnete 57 Strecken.

## Ergebnis

Der Fehler konnte keine Anzeige aussortieren. Scheitert die Abfrage zu einem Ort, gilt er als „unklar“, und das führt nicht zum Ausschluss. Ein fehlgeschlagener Aufruf wird auch nicht als Ergebnis gespeichert, sondern im nächsten Lauf wiederholt. Hätten wir fehlende Fahrzeiten stattdessen als „zu weit“ gewertet, wären passende Anzeigen unbemerkt verschwunden.

**Was ich daraus mitnehme:** Mocks prüfen die eigene Logik, aber nicht, ob die Annahmen über eine fremde API stimmen. Das zeigt erst ein Integrationstest gegen den echten Dienst. Ist der nicht möglich, braucht der erste Lauf eine geplante Prüfung anhand von Zählern und einen Fail-safe-Default, bei dem ein Fehler nichts aussortiert.
