---
title: "Test set"
seoTitle: "Test sets for AI systems: what belongs in them"
description: "A test set is a fixed collection of test cases with expected behaviour. It lets you compare two versions of an AI system. And what it does not show."
match: ["Testset", "Testsets"]
sourceHash: "0040f6c560c1bc30"
machineTranslated: true
---

A test set is a fixed collection of test cases for an AI system. For each case, it is defined in advance what a good answer has to fulfil. If two versions run several times against the same test set, you can see whether a change to the prompt, the knowledge or the model has helped. This makes it the yardstick of an {{< g "evaluation" >}}evaluation{{< /g >}}.

A tailor takes measurements before cutting. Without them, all he can say afterwards is that the suit somehow fits. A test set is the measurements of an AI system.

A test case from WuffChat, the chatbot for dog owners: someone writes that their dog growls at its bowl. One criterion then requires, among other things, that the answer advises against taking the bowl away from the dog. That can be judged with yes or no. “Helpful” on its own is not enough: first you have to define how to recognise it.

A mix of three kinds of cases has worked well for us:

- **Typical questions** that come up often.
- **Edge cases** that the system has to pass without exception, such as an emergency for the vet.
- **Deliberate traps**, also called bait, which tempt the system into an unsuitable answer. Either the user suggests it, or the model adds it of its own accord.

A test set only shows what its cases ask. Invented conversations do not automatically reflect what real users ask, so a good result initially applies to these cases only. If the test set itself changes, old and new values are no longer directly comparable.

What deliberate traps look like in practice is described in the post [Why does a chatbot agree too quickly?]({{< relref "/journal/2026-12-10-wuffchat-koeder" >}}).
