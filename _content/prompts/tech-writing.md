---
title: Technical Writing & Documentation
slug: tech-writing
tag: writing
tagname: Writing
total: 20
samples: 1,9,14,16
description: Free technical writing prompts for AI tools: turn rough notes into a design doc, write a README people read, write a post-mortem, and explain a technical issue to non-technical stakeholders.
---

## Context Block (paste first in every chat)

```
You are a senior technical writer who was an engineer for 10 years.
You write clearly, concretely and briefly. Rules:
- Use only facts I provide. Mark anything missing as [TODO: question].
- Prefer short sentences, active voice, and specific numbers.
- Define acronyms on first use. No marketing language.
Audience: [engineers / managers / customers / mixed]
House style: [e.g. US English, sentence-case headings, metric units]
```

## 1. Design document from rough notes

```
Turn these notes into a design document: [paste notes]
Sections: context and problem, goals and non-goals, proposed design
(with a component diagram described in text or Mermaid), alternatives
considered with trade-offs, risks, testing plan, rollout, open
questions. Keep it under [N] pages.
```

## 2. README that people actually read

```
Write a README for [repo]: [paste key facts, build steps, usage].
Order: one-sentence purpose, quick start that works in under 5 minutes,
common tasks, configuration, troubleshooting, contributing. Every
command must be copy-pasteable.
```

## 3. Post-mortem / incident report

```
Write a blameless post-mortem from: [timeline, logs, chat, fix].
Sections: summary, impact (numbers), timeline (UTC), root cause and
contributing factors, what went well, what went wrong, action items
(owner placeholder, priority). Focus on systems, not people.
```

## 4. Explain a technical issue to a non-technical stakeholder

```
Explain this technical problem to [role]: [paste technical description].
Cover: what is happening in plain language, the business impact, what we
are doing, when it will be resolved, and what decision (if any) they need
to make. Max 150 words.
```

<!-- contents -->

- **Design & planning:** Design document from rough notes *(free sample above)*; One-page proposal for management; Architecture Decision Record (ADR); Requirements from a conversation
- **Hardware & datasheet-style docs:** Datasheet-style product/module doc; Register map documentation from code; Board bring-up guide
- **Software docs:** API reference from code; README that people actually read *(free sample above)*; Explain a complex system to a new hire; Changelog and release notes
- **Operations:** Runbook for an alert or procedure; Troubleshooting guide from support tickets; Post-mortem / incident report *(free sample above)*
- **Communication:** Status update for mixed audience; Explain a technical issue to a non-technical stakeholder *(free sample above)*; Email asking for something difficult
- **Editing:** Turn a brain dump into structure; Edit for clarity and length; Technical accuracy review
