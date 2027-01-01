---
title: "Terraform"
seoTitle: "What is Terraform? A simple explanation"
description: "Terraform creates servers, networks and access from text files. What configuration, state, plan and apply mean, and what a plan does not show."
match: ["Terraform"]
sourceHash: "a6e1756a010d063c"
machineTranslated: true
---

Terraform is a tool for infrastructure as code: it creates and changes infrastructure from text files, for example servers, networks and access. Instead of clicking through a provider’s interface, you describe what should exist.

Four terms belong to it:

- **Configuration:** the text files with the desired state.
- **State:** a file in which Terraform records what it manages and which entry in the configuration it belongs to. Things that already exist can be added to it as well.
- **Plan:** the preview. Terraform compares configuration and state with what exists at the provider and shows what will be created, changed and deleted.
- **Apply:** carrying out the plan once it has been approved.

It is similar to having a house converted by a building firm. First comes the list of all the work, that is, what will be built, altered and torn down. Work starts once you have agreed.

The state can contain confidential values. That is why it belongs in protected storage and not next to the code in the repository.

A plan has limits, too: it is a preview, not a guarantee. It shows which properties change, but not always what the provider does to get there. A harmless-looking line can mean that a server is switched off. How we noticed that in time is described in the post [The cluster gets a public door](/en/journal/2026-12-10-oeffentliche-tuer/).
