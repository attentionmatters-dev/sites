---
title: "Release Candidate"
seoTitle: "Was ist ein Release Candidate (RC)?"
description: "Ein Release Candidate ist eine Version, die als fertig gilt und sich noch bewähren muss. Was vor der endgültigen Freigabe geprüft wird."
match: ["Release Candidate", "Release Candidates"]
---

Ein Release Candidate, kurz RC, ist eine Version, die das Team für fertig hält, die aber noch nicht als endgültige Version freigegeben ist. Zum Testen kann sie durchaus schon veröffentlicht werden. Ab diesem Punkt kommen keine neuen Funktionen mehr dazu, nur noch Fehlerbehebungen.

Im Theater ist das die Generalprobe. Das Stück steht, Licht und Kostüme sind fertig, aber vor der Premiere muss sich zeigen, ob alles zusammen funktioniert.

Was vor der Freigabe geprüft wird, legt das Team vorher fest. Manche Teams verlangen einen Teil davon schon, bevor eine Version Kandidat wird. Typisch sind:

- **Prüfungen:** Alle Tests laufen durch, und bekannte schwere Fehler sind behoben.
- **Betrieb:** Ausfälle werden bemerkt, und eine Wiederherstellung ist erprobt.
- **Bewährungszeit:** Die Version läuft eine festgelegte Zeit ohne einen Vorfall, der die Freigabe verhindert.

Findet sich ein schwerer Fehler, wird er behoben, und es gibt einen neuen Kandidaten, zum Beispiel `1.0.0-rc.2` nach `1.0.0-rc.1`. Die Zahl am Ende zählt die Kandidaten. Bewährt sich einer, wird genau dieser Stand zur endgültigen Version. Ein Kandidat ist also noch nicht die endgültige Freigabe, und wer diese wann erteilt, sollte ebenfalls vorher feststehen.

Welche Kriterien ich für meine eigene Plattform festgelegt habe, steht im Beitrag [Wann ist eine Plattform stabil?](/de/journal/2026-12-12-wann-ist-eine-plattform-stabil/)
