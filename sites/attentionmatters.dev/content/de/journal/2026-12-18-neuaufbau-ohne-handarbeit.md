---
title: "Ein Schlüssel, den niemand mehr kopiert"
seoTitle: "Schlüsselverwaltung beim Server-Neuaufbau automatisieren"
description: "Beim Neuaufbau eines Servers soll niemand mehr einen Schlüssel kopieren. Wie die Pipeline das mit SOPS und AWS KMS übernimmt und wo ein Mensch zustimmt."
date: 2026-12-18
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "gitops", "sops", "aws-kms", "secrets", "automatisierung", "post-mortem"]
---

## Kontext

Wenn nach jedem Neuaufbau ein Mensch einen Schlüssel übertragen muss, geht das irgendwann schief. Bei fruehlux, meiner Cloud-Plattform, war es am 11. Dezember so weit: Ein veralteter Wert ging durch, und nach dem Neuaufbau war noch rund eine halbe Stunde lang keine meiner Seiten richtig erreichbar.

Der Schlüssel öffnet die Geheimnisse der Anwendungen, die mit {{< g "sops" >}}SOPS{{< /g >}} verschlüsselt in Git liegen. Jeder neue Server erzeugte bisher seinen eigenen, und danach musste alles neu verschlüsselt werden. Das war, als müsste ein Hotel nach jeder Renovierung alle Zimmerschlüssel neu prägen und an der Rezeption von Hand verteilen.

## Vorgehen

Die erste Entscheidung war ein fester Schlüssel für die ganze Plattform. Eine Prüfung stellt sicher, dass [alle Geheimnisse in Git für genau diesen Schlüssel verschlüsselt sind](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/check_sops_recipients.py). Er gilt länger als einer pro Server und muss deshalb besser geschützt sein. Also stellt sich die Frage, wo er liegt.

Ein Geheimnis in GitHub wäre der einfache Weg gewesen. Ich hätte den Schlüssel aber einmal von Hand einfügen müssen, und ein vergleichbares Protokoll darüber, wann er benutzt wird, gibt es dort nicht. Deshalb liegt er nun selbst verschlüsselt in Git, versiegelt mit AWS KMS, einem Dienst zur Schlüsselverwaltung. Nur der Teil der Pipeline, der die Plattform verändert, darf ihn öffnen, und jedes Entsiegeln wird bei AWS protokolliert. Was danach mit dem geöffneten Schlüssel geschieht, zeigt dieses Protokoll nicht.

Diese Pipeline setzt den Schlüssel nach einem Neuaufbau selbst ein. Dafür meldet sie sich bei AWS mit einem kurzlebigen Ausweis über {{< g "oidc" >}}OIDC{{< /g >}} an. Diese Verbindung gab es schon.

Nicht alles sollte ohne mich laufen. Die Grundeinrichtung bei AWS legt fest, welche Rechte die Pipeline dort hat. Auch dafür musste ich bisher Zugangsdaten von Hand kopieren, mit derselben Gefahr, sich zu vertun. Das Kopieren entfällt im Normalfall, aber jeder Lauf wartet auf meine Freigabe. Sonst könnte sich die Pipeline ihre Rechte selbst erweitern.

## Ergebnis

Seit heute liegt der versiegelte Schlüssel in Git, und die Pipeline setzt ihn ein. Der erste Lauf mit dem versiegelten Schlüssel schlug trotzdem fehl. Die Pipeline meldet nur noch Erfolg, wenn alle Bausteine der Plattform bereit sind, und ein Login-Baustein, den keine Anwendung mehr nutzte, war es nie gewesen. Bekannt war das schon, es hatte bisher nur keinen Lauf gestoppt. Wir haben ihn entfernt.

Ein Neuaufbau braucht jetzt zwei gestartete Läufe und keinen kopierten Wert. Der erste vollständige auf diesem Weg steht noch aus. Von AWS hing ein Neuaufbau schon vorher ab, jetzt kommt die Schlüsselverwaltung als weiterer Baustein dazu.

**Was ich daraus mitnehme:** Beim Secrets Management lohnt es sich, zwei Dinge zu trennen, die leicht verwechselt werden: das Kopieren von Werten, das eine Maschine besser kann, und die Freigabe von Rechten, die bei einem Menschen bleibt. Dazu gehört eine Readiness-Prüfung, die erst grün wird, wenn die Anwendungen wirklich bereit sind.
