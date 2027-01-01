---
title: "Vom Handwerker zum Architekten"
seoTitle: "KI-Agenten entwickeln Software: Wer behält die Kontrolle?"
description: "Wer jeden Schritt eines KI-Agenten freigibt, wird zum Engpass. Welche Entscheidungen beim Menschen bleiben und was automatische Prüfungen übernehmen."
date: 2026-12-04
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "arbeitsweise", "architektur", "agentic-engineering"]
---

## Kontext

Wer jeden Schritt freigibt, wird selbst zum Engpass. So haben wir in fruehlux, meiner Cloud-Plattform, bisher gearbeitet: Jeder Schritt von Claude wartete auf meine Zustimmung, und jede Änderung habe ich selbst übernommen.

Zugegebenermaßen habe ich dabei auch Details freigegeben, die ich gar nicht beurteilen konnte. Das war keine echte Kontrolle, sondern ein Gefühl davon. Die Entscheidungen, die eine Plattform wirklich prägen, bekamen dagegen nicht mehr Aufmerksamkeit als eine geänderte Zeile.

## Vorgehen

Auf einer Baustelle prüft der Architekt auch nicht jeden Stein. Er zeichnet den Plan und beurteilt, ob das Gebäude ihm entspricht. Nach diesem Vorbild haben wir aufgeteilt, wer was kontrolliert ([ADR-0013](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0013-owner-as-architect-agentic-delivery.md)).

**Bei mir bleiben** Ziel und Rahmen jeder Aufgabe, jede Architekturentscheidung, bevor gebaut wird, und am Ende das Urteil, ob das Ergebnis dazu passt. Auf meine Freigabe warten außerdem Änderungen, die laufende Kosten verursachen, bei denen Daten verloren gehen könnten oder die ein höheres Risiko melden.

**Die Automatik übernimmt**, was sich eindeutig prüfen lässt. Jede Änderung muss durch die CI, also durch technische Kontrollen und Sicherheitsprüfungen. Ist alles grün und keiner der genannten Fälle berührt, soll sie künftig ohne mich übernommen werden. Solche festen Leitplanken heißen im Fachjargon Guardrails.

**Der Agent muss sich melden**, wenn eine Änderung zum Beispiel das Betriebsrisiko, die Angriffsfläche oder den Wartungsaufwand spürbar erhöht. Ich kann nicht jedes Risiko vorher aufzählen, deshalb gilt die Pflicht auch für solche, an die niemand gedacht hat.

## Ergebnis

Die Aufteilung ist beschlossen. Ob sie sich bewährt, muss sich noch zeigen, und sie hat ihren Preis: Ich sehe nicht mehr jede Änderung, bevor sie übernommen wird. Mehr hängt davon ab, wie genau ich Ziel und Rahmen beschreibe.

Weil auch ein guter Rahmen Lücken hat, sind drei Dinge geplant, die sie sichtbar machen sollen: ein regelmäßiger Vergleich zwischen Code und tatsächlicher Infrastruktur (Drift-Erkennung), ein Alarm im Betrieb und eine kurze Zusammenfassung pro Woche. Aus jeder gefundenen Lücke soll eine neue Prüfung werden.

Und ein Architekt muss sein Gebäude erklären können. Deshalb will ich zu jedem Baustein wissen, welches Problem er löst, warum er und nicht die Alternative, wo seine Schwächen liegen und woran man merkt, dass er ausfällt.

**Was ich daraus mitnehme:** Entwickeln KI-Agenten die Software (Agentic Engineering), braucht es eine klare Trennung: Menschen entscheiden über Ziele, Architektur und Risiken, und was eindeutig prüfbar ist, kontrolliert ein {{< g "quality-gate" >}}Quality Gate{{< /g >}}. Eine Meldepflicht verbindet beides, denn manche Änderung besteht jede Prüfung und gehört trotzdem auf den Tisch eines Menschen.
