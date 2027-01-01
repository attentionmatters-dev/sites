---
title: "Ein Ausweis statt eines Schlüssels"
seoTitle: "GitHub Actions bei Google Cloud: Anmelden ohne Schlüssel"
description: "Workload Identity Federation: Wie eine Pipeline auf Google Cloud zugreift, ohne dass ein Schlüssel gespeichert ist. Mit einem Ausweis pro Lauf, der verfällt."
date: 2026-11-25
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "google", "github-actions", "sicherheit", "workload-identity-federation"]
---

## Kontext

Der sicherste Schlüssel ist der, den es nicht gibt. klarflux, eine KI-gestützte Anwendung für die Stellensuche, soll Dateien aus einem Ordner in Google Drive lesen, und zwar automatisch in GitHub Actions, also auf einem fremden Rechner und ohne dass ich dabei bin.

Üblich wäre ein Schlüssel für ein Dienstkonto, also ein Google-Konto für Programme statt für Menschen, abgelegt in GitHub. Das ist wie ein Haustürschlüssel, den man beim Nachbarn hinterlegt: Er funktioniert für jeden, der ihn in die Hand bekommt, und das so lange, bis jemand das Schloss tauscht.

## Vorgehen

Stattdessen haben wir Workload Identity Federation eingerichtet, ein Verfahren, das ich zugegebenermaßen vorher nicht kannte. Der Zugriff läuft in drei Schritten:

1. **Ausweis:** Ein Lauf, der dafür eingerichtet ist, bekommt von GitHub einen kurzlebigen, signierten Ausweis. Darin steht, aus welchem Repository er kommt, also aus welcher Code-Ablage.
2. **Prüfung:** Google prüft die Signatur und eine Bedingung, die ich festgelegt habe. Nur Läufe aus genau diesem Repository kommen hinein.
3. **Zugriff auf Zeit:** Erst dann bekommt der Lauf einen Zugang, der nach kurzer Zeit verfällt.

Der Ausweis sagt nur, wer da kommt. Was derjenige darf, ist eine zweite Entscheidung. Das Dienstkonto hat keine eigenen Rollen in der Cloud und sieht nur, was ich ausdrücklich mit ihm geteilt habe.

## Ergebnis

Für den Zugriff auf Google liegt in GitHub kein dauerhafter Schlüssel, den jemand stehlen könnte oder den ich erneuern muss. Ganz ohne Risiko ist das nicht. Wer eigenen Code in einen Ablauf bringt, der den Ausweis anfordern darf und die Bedingung bei Google erfüllt, kann ihn auch nutzen. Der Schutz verlagert sich also darauf, wer dort etwas ändern darf.

Beim Einrichten fiel noch etwas auf. Unsere Zugriffsprüfung meldete Erfolg, obwohl Google die Anfrage abgelehnt hatte. Sie [schlägt jetzt fehl, wenn der Zugriff fehlschlägt](https://github.com/attentionmatters-dev/klarflux/pull/56).

Zwei weitere Stolpersteine: Google Drive schlägt Dienstkonten beim Teilen nicht vor, man muss die Adresse vollständig eintippen. Und stimmt die Kennung des Ordners nicht genau, meldet Google nur, dass nichts gefunden wurde.

**Was ich daraus mitnehme:** Workload Identity Federation mit {{< g "oidc" >}}OIDC{{< /g >}}-Tokens ersetzt langlebige Service-Account-Keys in der Pipeline. Die Bedingung auf das eigene Repository gehört dazu, ebenso möglichst wenige Rechte für das Dienstkonto. Und jede Zugriffsprüfung braucht einen Negativtest, der zeigt, dass sie auch scheitern kann.
