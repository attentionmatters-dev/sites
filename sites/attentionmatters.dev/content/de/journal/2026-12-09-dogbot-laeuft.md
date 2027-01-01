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

1. **Bauen:** Bei jedem Pull Request an WuffChat entsteht ein fertiges Paket, ein Container-Image, und wird kurz so gestartet, wie es später auf der Plattform läuft. Nach dem Merge wird das Image veröffentlicht, mit einer eindeutigen Kennung, die nicht noch einmal vergeben wird.
2. **Bestellen:** fruehlux soll regelmäßig nach neuen Versionen suchen und trägt sie per Pull Request, also als prüfbaren Änderungsvorschlag, [in eine Datei ein](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/update_image_tag.py). Sind die Prüfungen grün, wird er von selbst gemergt.
3. **Abgleichen:** {{< g "flux" >}}Flux{{< /g >}}, ein Werkzeug im Cluster, vergleicht in kurzen Abständen die Dateien mit dem, was läuft, und stellt den beschriebenen Stand her. Es fragt nicht nach, deshalb müssen die Prüfungen vorher greifen.

Der Hersteller räumt also nicht selbst die Regale ein: WuffChat hat keine Schreibrechte auf die Plattform. Sein Zugangsschlüssel für das Sprachmodell liegt mit {{< g "sops" >}}SOPS{{< /g >}} verschlüsselt im Repository, und erst der Cluster entschlüsselt ihn.

## Ergebnis

Um 23:35 Uhr habe ich den Pull Request gemergt, der in einer Datei die Zahl der laufenden Instanzen von 0 auf 1 setzt. Kurz danach lief WuffChat. Von außen erreichbar ist es noch nicht, dafür fehlt die öffentliche Adresse.

![Die Kommandozeile zeigt WuffChat (intern DogBot): 1/1 Running, 0 Restarts](/images/2026-12-09-dogbot-pod.jpeg)

Jede ausgelieferte Version steht seitdem in der Git-Historie. Um zu einer früheren zurückzukehren, soll es genügen, den Eintrag rückgängig zu machen (ein Revert). Flux stellt dann das frühere Image und seine Konfiguration wieder her, sofern das Image noch abrufbar ist und der Abgleich gelingt. Gezeigt ist das damit noch nicht. Laufende Gespräche hält WuffChat nur im Arbeitsspeicher. Ein Neustart beendet sie, und auch ein Revert bringt sie nicht zurück.

Ganz rund läuft die Kette zugegebenermaßen noch nicht: Die Suche nach neuen Versionen ist eingerichtet, aber am 9. Dezember kein einziges Mal von selbst gestartet. Die erste Version haben wir von Hand angestoßen.

**Was ich daraus mitnehme:** Mit {{< g "gitops" >}}GitOps{{< /g >}} wird jedes Deployment zu einem Commit, und der Rückweg beginnt mit einem Revert. Er stellt die beschriebene Version wieder her, nicht die laufenden Gespräche. Die Trennung von Build im Anwendungs-Repository und Auslieferung im Plattform-Repository hält die Schreibrechte klein.
