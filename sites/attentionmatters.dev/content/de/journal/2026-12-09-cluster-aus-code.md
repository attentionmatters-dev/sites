---
title: "Mein erster Cluster steht, ohne offene Tür"
seoTitle: "Kubernetes-Cluster ohne offenen Verwaltungszugang"
description: "Wie baut man einen Kubernetes-Cluster auf, den man verwalten kann, ohne ihn nach außen zu öffnen? Mit Code, einer Pipeline und einem privaten Netz."
date: 2026-12-09
draft: false
textLang: "de"
projects: ["fruehlux"]
tags: ["fruehlux", "kubernetes", "k3s", "hetzner", "terraform", "oidc"]
---

## Kontext

Ein Server, der niemanden hereinlässt, ist schwer anzugreifen. Er ist aber auch schwer zu verwalten. Für fruehlux, meine Cloud-Plattform, wollte ich beides: einen {{< g "kubernetes" >}}Kubernetes{{< /g >}}-Cluster, den ich verwalten kann und der trotzdem keinen Zugang für die Verwaltung ins Internet stellt.

Außerdem sollte der Server aus Code entstehen und nicht von Hand. Nur Konten und Berechtigungen haben wir einmalig selbst vorbereitet. Was von Hand entsteht, kann später kaum jemand genau so wieder aufbauen.

## Vorgehen

Wir haben drei Wege getrennt: aufbauen, verwalten und besuchen. Auch in einem Theater benutzen Bautrupp, Technik und Publikum nicht denselben Eingang.

- **Aufbauen:** Den Server beschreiben Textdateien, und {{< g "terraform" >}}Terraform{{< /g >}} legt ihn an, in einer Version, deren [Prüfsumme fest eingetragen ist](https://github.com/attentionmatters-dev/fruehlux/blob/main/tools/install_tools.sh). Beim ersten Start installiert er k3s, eine schlanke Variante von Kubernetes. Bei einem Pull Request zeigt die Pipeline nur mit Leserechten, was sich ändern würde. Angewendet wird das im Normalfall erst nach dem Merge.
- **Verwalten:** Der Server baut von sich aus eine Verbindung zu einem privaten Netz auf, in dem nur zugelassene Geräte sind. Aus dem Internet ist dieser Eingang nicht erreichbar, man sieht ihn von der Straße aus also nicht. Gebraucht wird er vor allem zum Nachsehen.
- **Besuchen:** Den Eingang für das Publikum gab es am 9. Dezember noch nicht. Er kommt erst dazu, wenn Websites auf dem Cluster laufen.

Auch die Pipeline braucht Zugang, zum Beispiel zu AWS, wo Terraform festhält, was es schon angelegt hat. Dafür liegt dort kein dauerhafter Schlüssel. Ein Lauf, der dafür eingerichtet ist, bekommt von GitHub über {{< g "oidc" >}}OIDC{{< /g >}} einen kurzlebigen Ausweis. AWS prüft, ob er von einem zugelassenen Lauf stammt, und stellt erst dann einen befristeten Zugang mit den dort festgelegten Rechten aus. Nicht jeder Anbieter unterstützt das.

## Ergebnis

Am 8. Dezember lief der Cluster zum ersten Mal. Vorher brach die Pipeline zugegebenermaßen mehrmals ab. Einmal hatte GitHub das Format seiner Ausweise für neue Repositories geändert, und einmal fehlte eine Angabe für das private Netz. Solche Fehler bei der ersten Einrichtung lassen sich kaum vorab testen, weil mehrere Anbieter zusammenspielen müssen. Was wir dabei gelernt haben, steht jetzt im {{< g "runbook" >}}Runbook{{< /g >}}.

Ganz ohne Preis ist der geschlossene Zugang nicht. Das private Netz ist ein weiterer Dienst, der ausfallen kann, und dann fehlt der gewohnte Weg zur Verwaltung. Und es ist ein einzelner Server: Fällt er aus, steht der Cluster.

**Was ich daraus mitnehme:** Bei einem Kubernetes-Cluster lohnt es sich, Provisionierung, Verwaltung und öffentlichen Zugriff von Anfang an zu trennen. Infrastructure as Code mit Plan im Pull Request und Apply nach dem Merge macht Änderungen nachvollziehbar, und ein Overlay-Netz, also das private Netz von oben, ersetzt offene Management-Ports.
