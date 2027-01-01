---
title: "Flux"
seoTitle: "Was ist Flux? GitOps für Kubernetes erklärt"
description: "Flux gleicht einen Kubernetes-Cluster laufend mit den Dateien in Git ab. Was es dabei übernimmt, was es von GitOps unterscheidet und wo es anhält."
match: ["Flux"]
---

Flux ist ein Werkzeug, das in einem {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Cluster läuft und ihn laufend mit Dateien in Git abgleicht. Es liest dort, was laufen soll, vergleicht es mit dem, was läuft, und gleicht Unterschiede bei allem aus, was es verwaltet. Verschlüsselte Geheimnisse kann es mit {{< g "sops" >}}SOPS{{< /g >}} beim Ausliefern entschlüsseln.

Es arbeitet wie ein Hausmeister mit Bauplan. Er geht regelmäßig durchs Haus und stellt alles so hin, wie es im Plan steht. Wer etwas ändern will, spricht nicht mit ihm, sondern ändert den Plan.

{{< g "gitops" >}}GitOps{{< /g >}} heißt die Arbeitsweise, nach der Git den gewünschten Stand festlegt. Flux ist eines der Werkzeuge, die sie umsetzen, ein anderes ist Argo CD.

Flux prüft nicht, ob der Plan sinnvoll ist. Was im überwachten Teil des Repositorys steht, versucht es umzusetzen, und deshalb müssen Änderungen vorher geprüft werden. Es kümmert sich auch nur um das, was im Plan vorkommt. Die Dateien sind zu Paketen zusammengefasst, den Kustomizations. Lässt sich in einem Paket zum Beispiel ein Geheimnis nicht entschlüsseln, liefert Flux daraus nichts Neues mehr aus. Was schon läuft, läuft in der Regel weiter, und ohne einen Alarm merkt das zunächst niemand. Auf einem neu aufgebauten Server läuft dagegen noch nichts, deshalb standen bei uns in diesem Fall alle Anwendungen still: [Acht Sekunden zu früh](/de/journal/2026-12-12-neuaufbau-und-schluessel/).
