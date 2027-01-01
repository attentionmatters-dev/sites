---
title: "SOPS"
seoTitle: "Was ist SOPS? Secrets verschlüsselt in Git"
description: "SOPS verschlüsselt Passwörter und Schlüssel in Konfigurationsdateien, damit sie in Git liegen können. Warum der Schlüssel dazu nie offen daneben liegen darf."
match: ["SOPS"]
---

SOPS ist ein Werkzeug, das vertrauliche Werte in Konfigurationsdateien verschlüsselt, zum Beispiel Passwörter oder Zugangsschlüssel. Die Namen der Felder bleiben lesbar, die Werte nicht. In den Namen darf deshalb nichts Vertrauliches stehen. So kann die Datei in Git liegen, und man sieht trotzdem, was sich wann geändert hat.

Das ist wie ein Bankschließfach mit Inventarliste. Jeder sieht, dass drei Dokumente darin liegen und wie sie heißen, aber lesen kann sie nur, wer den Schlüssel hat.

Entscheidend ist deshalb, wo dieser Schlüssel liegt. Unverschlüsselt in derselben Ablage wäre er so nützlich wie ein Schließfachschlüssel, der am Schließfach klebt. Er darf dort nur liegen, wenn er selbst verschlüsselt ist, zum Beispiel mit einem Dienst zur Schlüsselverwaltung wie AWS KMS. In einem {{< g "gitops" >}}GitOps{{< /g >}}-Aufbau hat ihn meist der Server, auf dem die Anwendungen laufen, und entschlüsselt die Werte erst dort.

SOPS schützt die Werte in der Datei. Sind sie auf dem Server entschlüsselt, müssen andere Maßnahmen sie schützen. Und gerät der Schlüssel in falsche Hände, reicht ein neuer nicht: Auch die Werte selbst müssen ersetzt werden, denn die alten Fassungen in Git lassen sich mit dem alten Schlüssel weiterhin öffnen.

Was passiert, wenn Datei und Schlüssel nicht zusammenpassen, erzählt der Beitrag [Acht Sekunden zu früh](/de/journal/2026-12-12-neuaufbau-und-schluessel/).
