---
title: "WuffChat läuft auf meinem Cluster"
seoTitle: "GitOps in der Praxis: vom Code in den Cluster"
description: "Wie kommt eine Anwendung nachvollziehbar in den Betrieb? Der Weg einer Version von der Codeänderung bis zum laufenden Chatbot und wieder zurück."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux", "WuffChat"]
tags: ["fruehlux", "wuffchat", "gitops", "flux", "sops", "kubernetes"]
---

## Kontext

Am 9. Dezember lief WuffChat zum ersten Mal auf fruehlux, meiner eigenen {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Plattform. Am Morgen gab es dafür noch keinen Weg, weder auf der Seite der Anwendung noch auf der Seite der Plattform.

Einfach hochladen wollte ich die Anwendung nicht. Später soll sich bei jeder Version sagen lassen, was läuft, seit wann und wie man zur vorigen zurückkommt.

## Vorgehen

Bauen und Ausliefern sind getrennt: Das Repository von WuffChat baut, fruehlux liefert aus. Das ist wie bei Hersteller und Händler. Der Hersteller verpackt sein Produkt und stellt es ins Lager, und der Händler entscheidet mit seiner Bestellliste, was in den Laden kommt. Eine Version nimmt diesen Weg:

1. **Bauen:** Aus jeder Änderung an WuffChat entsteht ein fertiges Paket, ein Container-Image. Vor dem Merge wird es kurz so gestartet, wie es später auf der Plattform läuft. Nach dem Merge wird es mit einer eindeutigen Versionsnummer veröffentlicht.
2. **Bestellen:** fruehlux soll regelmäßig nach neuen Versionen suchen und trägt sie per Pull Request, also als prüfbaren Änderungsvorschlag, in eine Datei ein. Sind die Prüfungen grün, wird er von selbst gemergt.
3. **Abgleichen:** {{< g "flux" >}}Flux{{< /g >}}, ein Werkzeug im Cluster, vergleicht in kurzen Abständen die Dateien mit dem, was läuft, und stellt den beschriebenen Stand her. Es fragt nicht nach, deshalb müssen die Prüfungen vorher greifen.

Der Hersteller räumt also nicht selbst die Regale ein: WuffChat hat keine Schreibrechte auf die Plattform. Sein Zugangsschlüssel für das Sprachmodell liegt mit {{< g "sops" >}}SOPS{{< /g >}} verschlüsselt im Repository, und erst der Cluster entschlüsselt ihn.

## Ergebnis

Um 23:35 Uhr habe ich den Pull Request gemergt, der [in einer Datei](https://github.com/attentionmatters-dev/fruehlux/blob/main/apps/dogbot/deployment.yaml) die Zahl der laufenden Instanzen von 0 auf 1 setzt. Kurz danach lief WuffChat. Von außen erreichbar ist es noch nicht, dafür fehlt die öffentliche Adresse.

![Die Kommandozeile zeigt WuffChat (intern DogBot): 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)

Jede ausgelieferte Version steht seitdem in der Git-Historie. Um zu einer früheren zurückzukehren, soll es genügen, den Eintrag rückgängig zu machen (ein Revert), damit Flux sie wieder herstellt. Das gilt für die Anwendung und ihre Konfiguration. Dauerhaft gespeicherte Daten hat WuffChat nicht. Hätte es welche, kämen sie dadurch nicht in den alten Zustand zurück.

Ganz rund läuft die Kette zugegebenermaßen noch nicht: Die geplante Suche nach neuen Versionen ist bisher kein einziges Mal von selbst gestartet, die erste Version haben wir von Hand angestoßen.

**Was ich daraus mitnehme:** Mit {{< g "gitops" >}}GitOps{{< /g >}} wird jedes Deployment zu einem Commit, und ein Rollback der Anwendung ist ein Revert. Die Trennung von Build im Anwendungs-Repository und Auslieferung im Plattform-Repository hält die Schreibrechte klein.
