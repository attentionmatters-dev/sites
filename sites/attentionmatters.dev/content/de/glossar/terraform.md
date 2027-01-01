---
title: "Terraform"
seoTitle: "Was ist Terraform? Einfach erklärt"
description: "Terraform legt Server, Netze und Zugänge aus Textdateien an. Was Konfiguration, State, Plan und Apply bedeuten und was ein Plan nicht zeigt."
match: ["Terraform"]
---

Terraform ist ein Werkzeug für Infrastructure as Code: Es legt Infrastruktur aus Textdateien an und verändert sie, zum Beispiel Server, Netze und Zugänge. Statt sich durch die Oberfläche eines Anbieters zu klicken, beschreibt man, was es geben soll.

Vier Begriffe gehören dazu:

- **Konfiguration:** die Textdateien mit dem gewünschten Stand.
- **State:** eine Datei, in der Terraform festhält, was es verwaltet und zu welchem Eintrag der Konfiguration es gehört. Auch Vorhandenes lässt sich darin aufnehmen.
- **Plan:** die Vorschau. Terraform vergleicht Konfiguration und State mit dem, was beim Anbieter existiert, und zeigt, was neu entsteht, was sich ändert und was gelöscht wird.
- **Apply:** die Ausführung des Plans nach der Freigabe.

Das ähnelt einem Umbau mit einem Handwerksbetrieb. Erst kommt die Liste aller Arbeiten, also was neu gebaut, umgebaut und abgerissen wird. Angefangen wird nach der Zusage.

Der State kann vertrauliche Werte enthalten. Er gehört deshalb in einen geschützten Speicher und nicht zum Code ins Repository.

Auch ein Plan hat Grenzen, er ist eine Vorschau und keine Garantie. Er zeigt, welche Eigenschaften sich ändern, aber nicht immer, was der Anbieter dafür tut. Eine harmlos aussehende Zeile kann bedeuten, dass ein Server ausgeschaltet wird. Wie wir das rechtzeitig bemerkt haben, steht im Beitrag [Der Cluster bekommt eine öffentliche Tür](/de/journal/2026-12-10-oeffentliche-tuer/).
