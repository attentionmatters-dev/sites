---
title: "OpenID Connect (OIDC)"
seoTitle: "Was ist OIDC in CI-Pipelines?"
description: "Mit OIDC meldet sich eine CI-Pipeline ohne gespeicherten Schlüssel bei einem Cloud-Anbieter an. Was der Ausweis sagt und was er nicht erlaubt."
match: ["OIDC"]
---

OpenID Connect, kurz OIDC, ist ein Standard, mit dem ein Dienst einem anderen bestätigt, wer sich gerade anmeldet. In einer CI-Pipeline, also dem automatischen Ablauf, der Software prüft und ausliefert, kann sich ein Lauf damit bei einem Cloud-Anbieter ausweisen, wenn er dafür eingerichtet ist, ohne dass dafür ein dauerhafter Schlüssel gespeichert ist.

Das ist wie ein Tagesausweis für den Besuch bei einer fremden Firma. Der eigene Arbeitgeber stellt ihn aus, die Pforte prüft ihn und öffnet nur die vereinbarten Türen. Am Abend ist er ungültig.

Dabei geschehen zwei Dinge, die man leicht verwechselt:

- **Wer bist du?** Der Ausweis, ein signiertes Token, sagt zum Beispiel: Ich bin ein Lauf aus diesem Repository.
- **Was darfst du?** Das legt der Betreiber vorher beim Cloud-Anbieter fest, meist über eine Rolle, und der Anbieter setzt es durch. Er prüft den Ausweis und stellt erst dann einen befristeten Zugang mit genau diesen Rechten aus. Im Ausweis selbst stehen keine Rechte in der Cloud.

Deshalb hilft ein kurzlebiger Ausweis wenig, wenn die Rolle dahinter zu viel erlaubt. Genauso wichtig ist die Bedingung, welcher Lauf sie überhaupt bekommt, etwa nur der aus einem bestimmten Repository und Branch. Voraussetzung ist, dass der Anbieter OIDC unterstützt. Sonst braucht es einen anderen Weg, am besten ebenfalls mit kurzlebigen Zugangsdaten und immer mit möglichst wenigen Rechten.

Ein Beispiel für beide Schritte zeigt der Beitrag [Ein Ausweis statt eines Schlüssels](/de/journal/2026-11-25-klarflux-anmelden-ohne-schluessel/).
