---
title: "Mock"
seoTitle: "What is a mock in testing? A simple explanation"
description: "A mock replaces a real service in a test with a stand-in. Why tests can be green even though the real call fails."
match: ["Mock", "Mocks"]
sourceHash: "cbbd280a048fd6fc"
machineTranslated: true
---

A mock replaces a real service in a test with a stand-in. It often returns answers defined in advance, and it can also check whether it was called as expected. Tests then run quickly and without a network, and they check exactly your own logic. With WuffChat, for example, it is not a real language model that answers in such tests but a stand-in called FakeModel. It returns predefined sentences and remembers every request. The test then checks whether the application sent the right model, the conversation so far and the instructions.

A mock is like a flight simulator. Pilots train dangerous situations in it without risk, but the simulator can only do what its developers knew about the real aircraft. If it does not know a quirk, the pilot only learns about it in the air.

That is exactly where the limit lies: a mock reflects what you think you know about an interface, and so it repeats your own mistakes too. Green tests with mocks show that your own logic fits this assumption. Whether the connection to the real service works only becomes clear in an integration test or the first real run.

What this looks like in practice is described in the post [All tests green, and still no result]({{< relref "/journal/2026-12-13-klarflux-fahrzeit" >}}).
