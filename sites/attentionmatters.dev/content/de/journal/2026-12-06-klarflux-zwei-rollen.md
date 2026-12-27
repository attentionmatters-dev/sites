---
title: "Zwei Paar Augen sehen mehr als eins"
seoTitle: "Kann eine KI ihren eigenen Text prüfen?"
description: "Dasselbe Sprachmodell kann schreiben und prüfen, wenn beide Rollen getrennten Kontext haben. Wie das in klarflux gelöst ist und wo die Grenze liegt."
date: 2026-12-06
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "ki", "skills", "claude", "generator-critic", "review"]
---

## Kontext

Mehr Regeln machen einen Text nicht besser, wenn derselbe Blick schreibt und prüft. klarflux ist eine Software, die unter anderem Unterlagen passend zu einer Stellenanzeige entwirft. Das macht ein Claude-Skill, also eine Anleitung, der die KI Schritt für Schritt folgt. Bisher sammelte eine einzige Session alles ein, schrieb und prüfte am Ende selbst.

Dabei zeigten sich zwei Schwächen. Die Texte erzählten gern eine schöne Geschichte, statt mit der Aufgabe zu beginnen, um die es ging. Und ob sie zur Anzeige passten, wurde erst ganz am Schluss geprüft, als die Entwürfe schon fertig waren.

## Vorgehen

Wir haben Schreiben und Prüfen deshalb auf zwei Rollen verteilt, jede mit eigener Anleitung und frischem Kontext. Es ist wie bei einem Text, den ich einer Kollegin gebe: Sie liest, was dasteht, und nicht, was ich mir dabei gedacht habe.

Beide Rollen bekommen dasselbe kurze Briefing. Es entsteht vorab, und der Nutzer bestätigt die drei oder vier Kernanforderungen darin. Die schreibende Rolle arbeitet nur damit und gibt zu jeder Aussage an, auf welchen Eintrag im Erfahrungsinventar sie sich stützt, einer Sammlung von Fakten samt ihren Grenzen. Die [prüfende Rolle](https://github.com/attentionmatters-dev/klarflux/blob/main/.claude/skills/draft-application/recruiter.md) kontrolliert, ob jede Kernanforderung abgedeckt und jede Aussage belegt ist.

Was sich mit den vorhandenen Fakten verbessern lässt, geht höchstens zweimal zurück an die schreibende Rolle. Fehlt ein Fakt, wird er nicht erfunden, sondern beim Nutzer erfragt.

## Ergebnis

Der Nutzer sieht einen Entwurf jetzt erst, wenn er geprüft ist. Ob dadurch weniger nachzuarbeiten ist, ist eine Hypothese und noch nicht gemessen.

Eine Grenze bleibt: Beide Rollen übernimmt dasselbe Modell. Getrennt ist nur der Kontext, und was das Modell grundsätzlich falsch einschätzt, kann es beim Schreiben und beim Prüfen gleichermaßen übersehen. Die letzte Prüfung und die Entscheidung, ob ein Text rausgeht, bleiben deshalb beim Menschen ({{< g "human-in-the-loop" >}}Human in the Loop{{< /g >}}). Streng genommen sind es also drei Paar Augen.

**Was ich daraus mitnehme:** Ein Generator-Critic-Muster trennt den Kontext von Erstellung und Review, damit die Prüfung unvoreingenommen liest. Ein kurzes Briefing gibt beiden Rollen denselben Maßstab, und Belege zu jeder Aussage machen die Prüfung nachvollziehbar.
