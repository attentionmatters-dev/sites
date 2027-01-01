---
title: "Mock"
seoTitle: "Was ist ein Mock in Tests? Einfach erklärt"
description: "Ein Mock ersetzt im Test einen echten Dienst durch eine Attrappe mit festen Antworten. Warum Tests damit grün sein können, obwohl der echte Aufruf scheitert."
match: ["Mock", "Mocks"]
---

Ein Mock ersetzt in einem Test einen echten Dienst durch eine Attrappe, die vorher festgelegte Antworten liefert. So laufen Tests schnell und ohne Netz, und sie prüfen genau die eigene Logik. Bei WuffChat zum Beispiel antwortet in solchen Tests kein Sprachmodell, sondern ein nachgebautes, das vorher festgelegte Sätze zurückgibt. Geprüft wird dann, ob die Anwendung die Anfrage richtig zusammensetzt.

Ein Mock ist wie ein Flugsimulator. Piloten trainieren darin gefährliche Situationen ohne Risiko, aber der Simulator kann nur, was seine Entwickler über das echte Flugzeug wussten. Kennt er eine Eigenheit nicht, lernt der Pilot sie erst in der Luft.

Genau da liegt die Grenze: Ein Mock bildet ab, was man über eine Schnittstelle zu wissen glaubt, und wiederholt damit auch die eigenen Irrtümer. Grüne Tests mit Mocks belegen, dass die eigene Logik zu dieser Annahme passt. Ob die Verbindung zum echten Dienst funktioniert, zeigt erst ein Integrationstest oder der erste echte Lauf.

Wie das in der Praxis aussieht, steht im Beitrag [Alle Tests grün, und trotzdem kein Ergebnis]({{< relref "/journal/2026-12-13-klarflux-fahrzeit" >}}).
