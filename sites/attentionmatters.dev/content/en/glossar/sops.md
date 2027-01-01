---
title: "SOPS"
seoTitle: "What is SOPS? Encrypted secrets in Git"
description: "SOPS encrypts passwords and keys in configuration files so that they can be stored in Git. Why the key to them must never lie next to them in the open."
match: ["SOPS"]
sourceHash: "eb20dcc2f30ab089"
machineTranslated: true
---

SOPS is a tool that encrypts confidential values in configuration files, for example passwords or access keys. The names of the fields stay readable, the values do not. So nothing confidential should be in the names. This way the file can be stored in Git, and you can still see what changed and when.

It is like a bank deposit box with an inventory list. Everyone can see that there are three documents in it and what they are called, but only the person with the key can read them.

So what matters is where this key is kept. Unencrypted in the same place, it would be as useful as a deposit box key taped to the box. It may only be kept there if it is encrypted itself, for example with a key management service such as AWS KMS. In a {{< g "gitops" >}}GitOps{{< /g >}} setup, it is usually the server running the applications that has it, and the values are only decrypted there.

SOPS protects the values in the file. Once they are decrypted on the server, other measures have to protect them. And if the key falls into the wrong hands, a new one is not enough: the values themselves have to be replaced too, because the old versions in Git can still be opened with the old key.

What happens when file and key do not match is told in the post [Eight seconds too early](/en/journal/2026-12-12-neuaufbau-und-schluessel/).
