---
title: "Erst die Hütte, dann der Gipfel"
seoTitle: "MVP zuschneiden: ein großes Vorhaben abschließbar machen"
description: "Wie schneidet man ein großes Vorhaben so zu, dass es fertig werden kann? Mit wenigen prüfbaren Kriterien für das MVP und einer Liste dessen, was wartet."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "adr", "kubernetes", "mvp", "k3s"]
---

## Kontext

Eine große Vision motiviert, aber sie sagt nicht, wann man fertig ist. Bei fruehlux, meiner eigenen Cloud-Plattform, hatte ich genau dieses Problem. Im Februar stand ein Fundament, und darüber war eine {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Plattform geplant, mit eigenen KI-Modellen und automatischen Prüfungen für Regelwerke wie DORA, NIS2 und ISO 27001. Dann ruhte das Projekt neun Monate.

Wer in die Berge geht, nimmt sich für den ersten Tag eine Hütte vor und plant den Gipfel von dort aus. So wollte ich fruehlux neu beginnen.

## Vorgehen

Zuerst habe ich das Ziel enger gefasst: eine Plattform, die meine eigenen Anwendungen betreibt. Daraus haben wir ein kleines erstes Ergebnis abgeleitet, ein Minimum Viable Product (MVP, [ADR-0008](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0008-mvp-scope-and-public-visibility.md)). Es gilt als fertig, wenn sechs Punkte erfüllt sind, und jeden davon kann man nachprüfen. Einer lautet zum Beispiel: Der Server und sein Netzwerk lassen sich mit je einem Befehl aus dem Code aufbauen und wieder abbauen. „Eine gute Plattform“ wäre kein solcher Punkt.

Genauso wichtig ist die Liste dessen, was nicht dazugehört. Hochverfügbarkeit, mehrere Cluster und eigene KI-Modelle auf der Plattform sind nicht Teil des MVP. Die Regelwerke werden ein eigenes, späteres Projekt, denn sie glaubwürdig abzubilden dauert Wochen und lässt sich ohne echte Prüfung nicht belegen. Ganz ohne Sicherheit geht es trotzdem nicht: Einfache Sicherheitsprüfungen bei jeder Änderung gehören von Anfang an dazu.

Der Zuschnitt hat auch die Technik bestimmt. Weil die Plattform dauerhaft erreichbar sein soll und ein Server dafür reicht, läuft Kubernetes künftig in der schlanken Variante k3s auf einem einzelnen Server. Fällt er aus, ist die Plattform nicht erreichbar. Für das MVP nehme ich das in Kauf.

## Ergebnis

Aus der Vision ist eine Hütte in Reichweite geworden. Gebaut ist von den sechs Punkten an diesem Tag noch keiner ganz, aber es steht fest, woran ich erkenne, dass das MVP fertig ist. Bis zum Jahresende soll es so weit sein.

Beim Aufräumen fiel noch etwas auf. Eine alte Entscheidung beschrieb eine Sperre, die verhindert, dass zwei Läufe gleichzeitig dieselbe Infrastruktur ändern. Gebaut war sie nie, das holen wir jetzt nach ([ADR-0011](https://github.com/attentionmatters-dev/fruehlux/blob/main/docs/architecture/adr/0011-s3-native-state-locking.md)). Bevor man neu zuschneidet, muss man also nachsehen, was wirklich da ist.

**Was ich daraus mitnehme:** Ein MVP braucht wenige Abnahmekriterien, die sich mit Ja oder Nein beantworten lassen, und daneben eine ausdrückliche Liste „nicht im Umfang“ (Out of Scope). Verschobenes wird benannt und bekommt einen Platz, zum Beispiel als eigenes, späteres Projekt. Und dokumentierte Entscheidungen gehören gegen den gebauten Stand geprüft, bevor der neue Plan auf ihnen aufbaut.
