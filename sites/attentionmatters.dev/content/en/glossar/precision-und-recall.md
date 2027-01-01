---
title: "Precision and Recall"
seoTitle: "Precision and recall explained simply, with an example"
description: "Precision: how many of the selected results are right? Recall: how many of the right results were selected? The difference in one worked example."
match: ["Precision", "Recall"]
sourceHash: "afe281284a7b8612"
machineTranslated: true
---

Precision and recall measure how good a selection is. Precision is the share of selected results that are actually right. Recall is the share of right results that were selected.

An invented example: there are 20 edible mushrooms in a patch of forest. A mushroom picker comes back with 10 mushrooms in the basket, 8 of them edible and 2 poisonous.

- **Precision:** 8 of the 10 mushrooms in the basket are edible, so 80 per cent. You divide by everything that was selected.
- **Recall:** 8 of the 20 edible mushrooms in the forest were found, so 40 per cent. You divide by everything that should have been selected.

Which figure matters more depends on which mistake does more harm. When picking mushrooms, it is the poisonous one in the basket, so precision counts. If, on the other hand, you do not want to miss anything important, you look at recall. Achieving both at once is often hard: a stricter selection often raises precision but misses more. Someone who picks everything has perfect recall and a dangerous basket.

Precision can be checked on the selection itself. Recall is harder, because the picker does not know how many mushrooms are still in the forest. That is why recall can usually only be estimated with a sample. How a sample uncovers what a piece of software for job adverts has missed, even without putting a figure on recall yet, is described in the [post on the recall probe]({{< relref "/journal/2026-12-16-klarflux-evaluation" >}}).
