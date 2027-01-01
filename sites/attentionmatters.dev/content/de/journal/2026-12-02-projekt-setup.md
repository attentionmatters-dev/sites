---
title: "Eine Hausordnung für KI-Sessions"
seoTitle: "Feste Regeln für KI-Sessions: CLAUDE.md und CI"
description: "Eine neue KI-Session kennt die Absprachen der letzten nicht. Wie Arbeitsregeln ins Repository kommen und was davon eine automatische Prüfung übernimmt."
date: 2026-12-02
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "setup", "ci", "software-factory"]
---

## Kontext

Was nur im Chat steht, kennt die nächste Session nicht. In fruehlux, meiner Cloud-Plattform, arbeiten wir so, dass Claude umsetzt und ich entscheide. Viele Absprachen dazu hatten wir bisher nur im Gespräch getroffen.

Das ist wie in einem Mietshaus, in dem die Regeln nur mündlich weitergegeben werden. Jeder neue Mieter erfährt sie anders oder gar nicht, bis jemand eine Hausordnung ins Treppenhaus hängt.

## Vorgehen

Unsere Hausordnung besteht aus zwei Dateien im Repository, also dort, wo auch der Code liegt:

- **[CLAUDE.md](https://github.com/attentionmatters-dev/fruehlux/blob/main/CLAUDE.md)** ist für die KI geschrieben, und Claude Code liest sie zu Beginn einer Session ein. Darin stehen harte Regeln, etwa keine Zugangsdaten im Repository, und die Art der Zusammenarbeit: immer nur eine Frage auf einmal und ehrliche Einschätzungen ohne Schmeichelei.
- **[CONTRIBUTING.md](https://github.com/attentionmatters-dev/fruehlux/blob/main/CONTRIBUTING.md)** beschreibt den Weg von der Idee zur fertigen Änderung, für Menschen und KI gleichermaßen. Dort steht auch, wann eine Aufgabe klar genug ist, um anzufangen (Definition of Ready), und wann sie fertig ist (Definition of Done).

Weil beide Dateien in Git liegen, lässt sich nachlesen, wann eine Regel dazukam, und eine Änderung geht denselben Weg wie eine Änderung am Code.

Eine Regel zu lesen heißt aber noch nicht, sie einzuhalten. Einen Teil der Regeln prüft deshalb ein Skript, und zwar dasselbe auf dem eigenen Rechner und in der CI, also bei der automatischen Prüfung jeder Änderung auf GitHub.

Vieles davon stammt aus klarflux, meinem zweiten Projekt, in dem diese Arbeitsweise schon weiter war. Damit die Kopien nicht unbemerkt auseinanderlaufen, führt fruehlux eine Liste der gemeinsamen Bausteine mit Herkunft und Abweichungen.

## Ergebnis

Jede neue Session beginnt jetzt mit denselben Regeln. Den Stand der Arbeit kennt sie damit noch nicht. Der gehört ebenfalls aufgeschrieben, in die Aufgabe oder die Roadmap, sonst beginnt das Erklären doch wieder von vorn.

Eine Lücke zeigte sich gleich am Anfang. Lokal soll die Prüfung vor jedem Commit von selbst starten, in meinen Cloud-Sessions vom Smartphone aus passierte das in der Regel nicht. Umso wichtiger ist, dass die Prüfung in der CI verbindlich ist.

**Was ich daraus mitnehme:** Arbeitsregeln für KI-Agenten gehören versioniert ins Repository (Docs as Code) und nicht in den Chat, und zu jeder Übergabe gehört der aktuelle Stand in schriftlicher Form. Eine Regel, die sich automatisch prüfen lässt, wird zu einem Check in der CI, weil eine Anweisung allein übersehen werden kann.
