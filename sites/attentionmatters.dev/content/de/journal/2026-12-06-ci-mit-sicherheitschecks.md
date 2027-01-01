---
title: "Auch der Wachhund braucht einen Wachhund"
seoTitle: "Supply Chain Security: Prüfwerkzeuge in der CI absichern"
description: "Ein Sicherheitsscanner kann selbst zum Einfallstor werden. Wie feste Versionen und Prüfsummen die Werkzeuge absichern, die eine Software prüfen."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "ci", "sicherheit", "terraform", "checkov", "trivy", "supply-chain"]
---

## Kontext

Ein Sicherheitsscanner sieht alles, und genau das macht ihn gefährlich. Bei fruehlux, meiner Cloud-Plattform, soll keine Änderung übernommen werden, bevor Prüfwerkzeuge sie angesehen haben. Diese Werkzeuge laufen in der CI, also in der automatischen Prüfung auf GitHub, und lesen dort den gesamten Code.

Im März 2026 wurde die offizielle Erweiterung gekapert, mit der viele Projekte den Scanner Trivy in GitHub einbinden. Wer sie über eine der manipulierten Versionsmarken einband, ließ fremden Code in der eigenen Prüfung laufen. Dann hatte der Wachhund selbst den Einbrecher hereingelassen.

## Vorgehen

Wir nutzen Trivy trotzdem. Es sucht im Repository nach Passwörtern und nach bekannten Lücken. Dazu kommt Checkov, das den Code für die Infrastruktur gegen Sicherheitsregeln prüft. Auf die Erweiterung verzichten wir aber und laden das Programm selbst herunter. Dabei gelten drei Regeln:

- **Feste Version:** Es läuft genau die Version, die wir eingetragen haben, und nicht automatisch die neueste.
- **Prüfsumme:** Bei {{< g "terraform" >}}Terraform{{< /g >}} und Trivy vergleicht [ein Skript](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/install_tools.sh) nach dem Herunterladen den digitalen Fingerabdruck der Datei. Weicht der Fingerabdruck ab, bricht die Installation ab.
- **Kein stilles Überspringen:** Fehlt in der CI ein Werkzeug, schlägt die Prüfung fehl. Ohne diese Regel sähe ein Lauf ohne Scanner genauso grün aus wie einer ohne Funde.

Nicht jede Regel von Checkov passt zu einer kleinen Plattform. Beim ersten Durchlauf prüfte Checkov den Code für unseren Cloud-Speicher und dessen Zugriffsrechte. Von 27 Regeln waren 21 erfüllt, sechs habe ich bewusst ausgenommen. Eine davon verlangt eine zweite Kopie in einer anderen Region, obwohl ältere Stände schon gegen Verlust schützen. Jede Ausnahme steht mit Begründung direkt neben der Stelle im Code.

## Ergebnis

Ob die Prüfung anschlägt, haben wir mit einem absichtlich eingebauten AWS-Schlüssel getestet. Trivy fand ihn, und die Prüfung schlug fehl.

Ein Beweis für die Sicherheit der Werkzeuge ist das nicht. Die Prüfsumme zeigt nur, dass wir genau die Datei bekommen, die wir eingetragen haben. War diese schon beim Hersteller verändert, hilft sie nicht. Und feste Versionen veralten, wenn sich niemand um Updates kümmert.

Die Prüfung kann auch rot werden, obwohl sich am Code nichts geändert hat. Dann ist seit dem letzten Lauf eine Lücke in einer Abhängigkeit bekannt geworden, und genau das soll sie melden.

**Was ich daraus mitnehme:** Supply Chain Security gilt auch für die Sicherheitswerkzeuge in der CI: feste Versionen (Version Pinning), geprüfte Prüfsummen und ein Abbruch, wenn ein Werkzeug fehlt. Ausnahmen von automatisch geprüften Regeln (Policy as Code) gehören mit Begründung neben die Ressource, damit aus einer Ausnahme keine Gewohnheit wird.
