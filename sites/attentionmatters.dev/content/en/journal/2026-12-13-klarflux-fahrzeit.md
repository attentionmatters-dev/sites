---
title: "All tests green, and still no result"
seoTitle: "API integration: why green tests with mocks are not enough"
description: "A mock can contain the same wrong assumption as your own code. How an Accept header revealed this, and why the error could not filter anything out."
date: 2026-12-13
draft: false
textLang: "de"
projects: ["klarflux"]
tags: ["klarflux", "mock", "api", "integrationstest", "accept-header", "fail-safe"]
sourceHash: "c1d1bfa535a77d18"
machineTranslated: true
---

## Context

Green tests show that a program copes with the interface we imagined. Whether the real service answers in the same way only becomes clear on first contact with it.

With klarflux, a piece of software that pre-sorts job adverts, we learned this from a map service. The software is meant to check whether a place of work can be reached by car within a given time. To do so, it queries openrouteservice twice: first a place name is turned into coordinates (geocoding), then two sets of coordinates into a route with a driving time (routing). The service could not be reached from our development environment, so we had only tested with imitated responses, known as {{< g "mock" >}}mocks{{< /g >}}.

A mock is like a flight simulator: it trains exactly what its developers knew about the real aircraft.

## Approach

In the first real run, klarflux looked up 100 places and did not calculate a single route. Geocoding worked, routing did not. [The cause](https://github.com/attentionmatters-dev/klarflux/pull/278) was a header: through `Accept`, our client asked for the response as `application/json`, but routing answers in GeoJSON (`application/geo+json`). The service rejects such a request. The rejection never appeared in our tests, because we did not know about it ourselves when we imitated the responses.

We had planned for the first run to show more than the tests. [When we built the step](https://github.com/attentionmatters-dev/klarflux/pull/277), it was already settled that we would check the counters in the log afterwards: how many places were looked up, how many routes calculated? Zero routes for 100 places stood out at once. Many places do not need a route at all, because they are too far away even in a straight line, but the 24 requests that were needed all failed. Since the fix, the client accepts both formats, and the next run calculated 57 routes.

## Result

The error could not filter out any advert. If the lookup for a place fails, the place counts as “unclear”, and that does not lead to exclusion. A failed call is not stored as a result either, but repeated in the next run. Had we treated missing driving times as “too far” instead, suitable adverts would have disappeared unnoticed.

**What I take from this:** mocks check our own logic, but not whether our assumptions about someone else’s API are right. Only an integration test against the real service shows that. If that is not possible, the first run needs a planned check based on counters, and a fail-safe default where an error filters nothing out.
