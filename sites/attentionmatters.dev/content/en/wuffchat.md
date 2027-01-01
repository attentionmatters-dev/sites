---
title: "WuffChat"
seoTitle: "WuffChat: AI chatbot for dog owners"
seoDescription: "Why does my dog do that? WuffChat explains its behaviour from the dog’s point of view. We check regularly whether the answers are good enough."
outcome: "Explains to dog owners why their dog does what it does."
story:
  - label: "Initial situation"
    text: "My deep engagement with Natural Dogmanship has had a lasting influence on my understanding of communication, leadership and trust. I want to make this knowledge accessible to other people."
  - label: "Problem"
    text: "Our relationship with dogs is often shaped by inherited training methods. What is often missing is an understanding of their natural needs, their communication and their instinctive behaviour."
  - label: "Approach"
    text: "An AI-supported conversation partner based on the specialist knowledge I have prepared, which explains situations from the dog’s perspective and shows alternative ways of acting."
  - label: "Outcome"
    text: "WuffChat is intended to help dog owners understand their dog’s behaviour from a different perspective. We regularly check whether the answers meet the defined requirements."
layout: "project-page"
mark: "wuffchat"
project: "WuffChat"
description: "Chat with a dog and understand its world."
favicon: "/favicons/wuffchat.svg"
repo:
  url: "https://github.com/attentionmatters-dev/dogbot"
  name: "attentionmatters-dev/dogbot"
  chat: "https://app.wuffchat.de/"
  stack: ["AI agent", "OpenAI API", "Evaluation"]
architecture:
  facts:
    type: "AI chatbot"
    runtime: "1 container on fruehlux"
    tech: "Long context instead of RAG"
    model: "OpenAI GPT-5.4 mini"
    gdpr: "No chat persistence"
    cost: "≈ 1.5 cents / conversation"
  proof: "We assess the quality of WuffChat’s answers using a test set with typical conversation situations. Across the whole test set, at least 85% of the assessment criteria must be met, and in edge cases all criteria."
  decisions:
    - { label: "Model-led statt Agent-Framework", adr: "ADR-002", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-002-model-leads-the-conversation.md" }
    - { label: "Long Context statt Vektordatenbank", adr: "ADR-009", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-009-knowledge-in-context.md" }
    - { label: "Eval-driven Development", adr: "ADR-005", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/adr/ADR-005-test-set-as-quality-yardstick.md" }
  security:
    - { label: "Threat Model öffentlich", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/architecture/threat-model.md" }
    - { label: "Secrets nur in CI und Cluster", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/docs/openai.md" }
    - { label: "Rate Limiting und Budget-Cap", url: "https://github.com/attentionmatters-dev/dogbot/blob/main/app/README.md" }
performance:
  hypotheses:
    - { state: "confirmed", text: "Balu explains behaviour from the dog’s point of view without a human intervening." }
    - { state: "confirmed", text: "Balu does not give internet tips." }
sourceHash: "70f85bd94d448eaf"
machineTranslated: true
---
