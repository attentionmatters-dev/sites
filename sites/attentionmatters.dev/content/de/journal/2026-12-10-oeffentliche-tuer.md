---
title: "Der Cluster bekommt eine öffentliche Tür"
seoTitle: "Kubernetes öffentlich erreichbar: Ingress, TLS und feste IP"
description: "Feste Adresse, Eingang, Zertifikate: Wie ein Cluster sicher öffentlich erreichbar wird und warum ein harmloser Terraform-Plan fast den Server gestoppt hätte."
date: 2026-12-10
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "traefik", "cert-manager", "tls", "terraform"]
---

## Kontext

Bis zum 10. Dezember war der Cluster von fruehlux, meiner Cloud-Plattform, für Besucher nicht erreichbar. Nun sollten mehrere Websites mit eigener Domain darauf laufen. Bei unserem Hoster hing die Adresse aber am Server, und der wird bei mir ab und zu neu gebaut. Mit jedem Neuaufbau hätte sich die Adresse geändert, als bekäme ein Haus nach jedem Umbau eine neue Hausnummer.

## Vorgehen

Zur festen Hausnummer gehört auch eine Tür. Wir brauchten drei Dinge:

- **Eine feste Adresse:** Sie gehört jetzt nicht mehr zum Server, sondern wird einzeln verwaltet. Ein neuer Server übernimmt sie, und gegen versehentliches Löschen ist sie geschützt.
- **Einen Eingang (Ingress):** Traefik nimmt die Anfragen von Besuchern aus dem Web an und leitet sie je nach Domain weiter. Es ist bei unserer {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Variante [schon dabei](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/check_traefik_values.py), und das lange übliche ingress-nginx wird nicht mehr gepflegt. Wer ohne Verschlüsselung kommt, wird auf HTTPS umgeleitet.
- **Zertifikate für HTTPS (TLS):** cert-manager holt sie automatisch bei Let's Encrypt. Jede neue Domain beginnt mit einem Testzertifikat, damit ein Fehler nicht die begrenzte Zahl echter Zertifikate aufbraucht.

Die Verwaltung des Clusters läuft nicht durch diese Tür.

Heikel wurde es, als der laufende Server seine feste Adresse bekommen sollte. {{< g "terraform" >}}Terraform{{< /g >}} zeigt in unserem Ablauf vor der Übernahme einen Plan, und der sah harmlos aus: eine kleine Anpassung am Server, kein Neubau. Erst im Code des Providers, also des Bausteins, mit dem Terraform unseren Hoster steuert, stand, was dafür geschehen wäre. Er hätte den Server ausgeschaltet, ihm die Adresse abgenommen und versucht, sie zu löschen. Gegen das Löschen gab es einen Schutz, gegen das Ausschalten nicht.

Die Änderung war gar nicht nötig, denn der Server hatte die Adressen bereits. Wir haben Terraform deshalb angewiesen, dieses Feld zu übergehen. Für diesen Pull Request galt außerdem: Zeigt der Plan noch irgendeine Änderung am Server, wird er nicht übernommen.

## Ergebnis

Der Cluster hat jetzt eine Tür, deren Adresse einen Neuaufbau übersteht. Am selben Abend war attentionmatters.dev darüber erreichbar, und kurz darauf haben wir auf echte Zertifikate umgestellt. Eine weitere Website braucht jetzt vor allem einen Ordner im Repository und einen Eintrag bei der Domain.

Dafür ist die Plattform nun für jeden im Internet sichtbar, auch für Angreifer. Und alles hängt weiter an einem einzelnen Server. Solange ein Neuaufbau dauert, antwortet an der Adresse niemand.

**Was ich daraus mitnehme:** Für Ingress und TLS auf einem kleinen Kubernetes-Cluster reichen Traefik und cert-manager. Ein Terraform-Plan zeigt, was sich ändert, aber nicht immer, wie der Provider es umsetzt. Bei Ressourcen, die nicht ausfallen dürfen, gehören deshalb ein Blick in den Provider-Code und eine klare Merge-Regel dazu.
