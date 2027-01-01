---
title: "Acht Sekunden zu früh"
seoTitle: "Post-Mortem-Beispiel: aus einem Ausfall lernen"
description: "Nach einem Ausfall ist der Fehler schnell behoben. Ein Post-Mortem fragt, warum der Ablauf ihn zugelassen hat. Ein Beispiel aus dem Neuaufbau eines Servers."
date: 2026-12-12
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "post-mortem", "sops"]
---

Am 11. Dezember habe ich den Server von fruehlux, meiner Cloud-Plattform, planmäßig neu aufgebaut. Als der neue Server bereitstand, waren alle Websites und WuffChat noch rund 30 Minuten nicht richtig erreichbar. Daten gingen nicht verloren, aber der Ausfall hat eine Schwäche in unserem Ablauf gezeigt.

## Kontext

Passwörter und andere Geheimnisse liegen bei fruehlux verschlüsselt in Git, mit {{< g "sops" >}}SOPS{{< /g >}}, und der Server entschlüsselt sie. Bisher erzeugte jeder neue Server dafür ein eigenes Schlüsselpaar. Den öffentlichen Teil musste ich nach jedem Neuaufbau von Hand in GitHub eintragen und dann einen Lauf starten, der alles neu verschlüsselt.

Das ist, als zöge ein Empfänger immer wieder um, und jemand müsste dem Absender jedes Mal die neue Adresse durchgeben. Kommt sie zu spät an, geht die Post noch an die alte. So war es diesmal. Der Lauf startete acht Sekunden, nachdem ich den neuen Wert als eingetragen gemeldet hatte, und verschlüsselte noch für den alten Server. Vermutlich war der Wert da noch nicht gespeichert, beweisen lässt sich das nicht. Der neue Server konnte ein einziges Geheimnis nicht entschlüsseln, und das hielt alle Anwendungen auf, auch die, die gar keines brauchen.

## Vorgehen

Behoben war der Fehler schnell, ein zweiter Lauf mit dem richtigen Wert genügte. Damit wäre aber nur dieser eine Ausfall erledigt gewesen. Im {{< g "post-mortem" >}}Post-Mortem{{< /g >}} ([hier nachzulesen](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/postmortems/2026-12-11-sops-key-mismatch.md)) haben wir deshalb gefragt, warum der Ablauf den Fehler zugelassen hat, und nicht, wer ihn gemacht hat.

Zwei Antworten waren entscheidend: Ein Mensch musste einen Wert kopieren, und nichts prüfte, ob er zum laufenden Server passt. Daraus wurden drei Änderungen:

- **Der Handgriff entfällt.** Die Plattform bekommt einen festen Schlüssel, den die Pipeline nach jedem Neuaufbau selbst einsetzt.
- **Ein falscher Schlüssel fällt früher auf.** Eine neue Prüfung lässt [keine Datei mehr durch, die für einen anderen Schlüssel verschlüsselt ist](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/check_sops_recipients.py).
- **Der Neuaufbau meldet erst dann Erfolg, wenn die Anwendungen wieder bereit sind.** Bisher hat das ein Mensch im Browser gemerkt.

## Ergebnis

Die Änderungen sind gebaut, aber erst die Prüfung der Dateien wirkt schon. Die beiden anderen greifen, sobald der feste Schlüssel hinterlegt ist. Ob sie tragen, weiß ich erst, wenn ein weiterer Neuaufbau ohne einen von Hand kopierten Wert durchläuft. Vorher ist das Problem nicht gelöst, sondern nur bearbeitet. Offen ist auch noch ein Alarm, der sich meldet, wenn eine Auslieferung scheitert.

**Was ich daraus mitnehme:** Ein Blameless Post-Mortem, also eine Aufarbeitung ohne Schuldfrage, trennt den Auslöser von der Ursache im Ablauf. Aus der Ursache werden Maßnahmen, und jede braucht einen Nachweis, bei einem gescheiterten Neuaufbau also einen erfolgreichen. Manuelle Schritte beim Umgang mit Secrets sind ein Betriebsrisiko, auch wenn sie gut dokumentiert sind.
