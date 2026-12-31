---
title: What is agentic AI, and how is it different from generative AI?
slug: agentic-ai
topic: AI & machine learning
level: Junior
description: Agentic AI explained - LLM agents that plan, use tools and act in loops, the parts of an agent (model, tools, memory, planning, guardrails), how it differs from a chatbot, common architectures, real uses in coding and operations, risks and how agents are evaluated.
answer: Generative AI produces content - text, code or images - in response to a prompt. Agentic AI uses a model as the decision-maker in a loop - it plans steps toward a goal, calls tools such as search, code execution or APIs, observes the results and keeps going until the task is done. The model is the same kind of LLM; what makes it an agent is the tools, memory, loop and permissions around it.
field_note:
---

## Chatbot vs agent

| | Generative AI (chatbot) | Agentic AI |
|---|---|---|
| Interaction | One prompt, one answer | A goal, many steps |
| Actions | Produces text | Calls tools, edits files, runs code, uses APIs |
| State | The conversation | Task state, memory, intermediate results |
| Control | Human drives each turn | Model decides the next step within limits |
| Typical example | Drafting an email | Fixing a failing test across a codebase and opening a pull request |

## The agent loop

```
goal -> [model: think / plan] -> choose a tool + arguments
     -> [run the tool]        -> observation (result, error, page text)
     -> back to the model     -> ... until done or a limit is reached
```

## The parts of an agent

1. **Model**: an LLM good at reasoning and following tool schemas.
2. **Tools**: functions with typed inputs, such as search, a code sandbox, a database or an API. Standards like the Model Context Protocol (MCP) let tools plug into many agents.
3. **Memory**: short-term (the context window) and long-term (files, vector stores, notes).
4. **Planning**: breaking the goal into steps, sometimes handing parts to sub-agents.
5. **Guardrails**: permissions, approval steps, sandboxes, spending limits, and logging.

## Where it is used

- **Software engineering**: coding agents that read a repository, run tests and make changes.
- **IT and operations**: triaging alerts, running runbooks.
- **Research and analysis**: gathering sources, writing reports.
- **Customer support**: resolving tickets end to end using internal systems.

## Hardware angle

Agents generate many more tokens per task than a single chat reply - planning, tool calls and retries all add up - so they drive demand for fast, cheap **inference**: more memory bandwidth, larger context windows and better tokens per watt.

## Risks and how to manage them

- **Compounding errors**: a small mistake early derails later steps. Use checkpoints and verification.
- **Prompt injection**: text in a web page or document tries to give the agent new instructions. Treat tool output as data, not commands.
- **Over-broad permissions**: give agents the least access they need, and require approval for irreversible actions.
- **Evaluation**: measure task success on realistic benchmarks, not just answer quality.

## Common mistakes

- Calling any chatbot with a plug-in an "agent". The defining feature is the autonomous loop toward a goal.
- Assuming a better model alone fixes agent reliability; tools, feedback and guardrails matter as much.
- Letting an agent act on untrusted content without checks.

## Follow-up questions

- [What is generative AI, and how does it work?](/interview/generative-ai/)
- [What is a large language model?](/interview/large-language-models/)
- [What is AI inference, and how is it different from training?](/interview/ai-training-vs-inference/)
