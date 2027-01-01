---
title: "Kubernetes"
seoTitle: "Was ist Kubernetes? Einfach erklärt"
description: "Kubernetes betreibt Anwendungen in Containern: Man beschreibt, was laufen soll, und Kubernetes hält es am Laufen. Mit Beispiel und Grenzen."
match: ["Kubernetes"]
---

Kubernetes ist ein System, das Anwendungen auf einem oder mehreren Servern betreibt. Die Anwendungen sind dafür in Container verpackt, also in Pakete, die alles enthalten, was sie zum Laufen brauchen. Man beschreibt, was laufen soll, und Kubernetes sorgt dafür, dass es dabei bleibt.

Ein Beispiel: Eine Website soll in zwei Exemplaren laufen. Kubernetes sucht für beide einen Server mit genug freier Rechenleistung und genug Speicher und startet sie dort. Stürzt eines ab, startet Kubernetes es neu, ohne dass jemand eingreift.

Das ist wie die Schichtleitung in einem Restaurant. Der Plan sagt, dass abends zwei Leute im Service sein sollen. Fällt jemand aus, sorgt sie für Ersatz, und der Plan bleibt derselbe.

Ausfallsicher wird eine Anwendung dadurch nicht von selbst. Gibt es nur einen Server und fällt er aus, kann auch Kubernetes nichts mehr verschieben. Und es kann zwar prüfen, ob eine Anwendung antwortet, aber nicht, ob die Antwort stimmt.

Für kleine Umgebungen gibt es schlanke Varianten wie k3s. Wie ich damit angefangen habe, steht im Beitrag [Mein erster Cluster steht, ohne offene Tür](/de/journal/2026-12-09-cluster-aus-code/).
