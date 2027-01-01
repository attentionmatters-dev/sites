---
title: "Threat Modeling"
seoTitle: "Was ist Threat Modeling? Einfach erklärt"
description: "Threat Modeling sucht Sicherheitsrisiken, bevor etwas passiert: Wo überqueren Daten eine Grenze, was kann dort schiefgehen und was hilft dagegen?"
match: ["Threat Modeling", "Bedrohungsmodell", "Bedrohungsmodelle", "Bedrohungsmodellen"]
---

Threat Modeling ist die geplante Suche nach Sicherheitsrisiken in einem System, möglichst bevor etwas passiert. Sie geht vier Fragen nach: Woran arbeiten wir, was kann schiefgehen, was tun wir dagegen, und war das gut genug?

Die Polizei bietet für Wohnungen etwas Ähnliches an, die Einbruchschutzberatung. Jemand geht einmal ums Haus und fragt an jeder Tür und jedem Fenster, wie man hineinkäme und was es dagegen gibt.

Bei Software sind die Türen und Fenster die Vertrauensgrenzen, also Stellen, an denen Daten zwischen Bereichen wechseln, denen man unterschiedlich weit vertraut. Ein Beispiel ist die Grenze zwischen dem Internet und einem öffentlichen Chatbot:

- **Bedrohung:** Jemand schickt massenhaft Anfragen.
- **Folge:** Jede Antwort kostet Geld, und im schlimmsten Fall ist der Chat für andere nicht mehr erreichbar.
- **Maßnahme:** Grenzen pro Besucher bremsen die Anfragen. Ist ein Tagesbudget aufgebraucht, ruft die Anwendung das Sprachmodell nicht mehr auf. Der Chat ist dann für diesen Tag zu, und die Rechnung des Anbieters kann vom gezählten Verbrauch abweichen. Dieses Restrisiko ist bekannt.

Damit man an keiner Grenze etwas Naheliegendes vergisst, gibt es Fragenkataloge. Verbreitet ist STRIDE mit sechs Arten von Bedrohungen: Spoofing, Tampering, Repudiation, Information Disclosure, Denial of Service und Elevation of Privilege, also zum Beispiel eine gefälschte Identität oder veränderte Daten.

Das Ergebnis heißt Bedrohungsmodell. Vollständig ist es nie, und es veraltet, wenn eine neue Verbindung dazukommt und niemand es anpasst. Wie wir damit arbeiten, steht im Beitrag [Wie findet man die Schwachstellen im eigenen System?](/de/journal/2026-12-20-bedrohungsmodelle/)
