---
title: How do AI agents call tools? Function calling explained
slug: ai-agent-tool-calling
topic: AI & machine learning
level: Mid
description: AI agent tool calling explained - describing tools with JSON schemas, how the model emits a structured tool call, the agent loop (model -> tool -> result -> model), parallel calls, error handling, choosing and limiting tools, security (prompt injection, least privilege, confirmations), and how to evaluate agents.
answer: Tool calling lets a language model act instead of only writing text. The application gives the model a list of tools, each with a name, description and JSON schema for its inputs. When the model decides a tool is needed, it outputs a structured call such as get_weather with a city argument. The application - not the model - runs the tool, returns the result as a new message, and the model continues, possibly calling more tools, until it can answer. This loop of model, tool and result is the core of an AI agent.
field_note:
---

## The loop

```
user request
   -> model (sees tool definitions)
   -> tool call {name, arguments}
   -> application executes tool, returns result
   -> model reads result, calls another tool or answers
```

## A tool definition

```json
{
  "name": "search_tickets",
  "description": "Search the bug tracker. Use for questions about open issues.",
  "input_schema": {
    "type": "object",
    "properties": {
      "query": {"type": "string"},
      "status": {"type": "string", "enum": ["open", "closed"]}
    },
    "required": ["query"]
  }
}
```

Clear names and descriptions matter as much as the schema: the model chooses tools by reading them.

## Design tips

- **Few, well-defined tools** beat dozens of overlapping ones.
- Return **concise, structured results**; huge outputs waste context.
- Make errors informative ("no ticket with id 42") so the model can recover.
- Allow **parallel calls** when tasks are independent.
- Set **step limits** and timeouts to stop runaway loops.

## Security

- Treat tool results (web pages, emails, files) as untrusted: they may contain prompt injection.
- Give tools the **least privilege** needed; separate read and write tools.
- Require human confirmation for irreversible actions (payments, deletes, sending messages).
- Log every call for auditing.

## Evaluating agents

Measure task success rate on realistic scenarios, number of steps, cost, and safety failures - not just single-turn answer quality.

## Common mistakes

- Letting the model execute arbitrary code or shell commands without sandboxing.
- Vague tool descriptions that cause wrong tool choices.

## Follow-up questions

- [What is agentic AI?](/interview/agentic-ai/)
- [What is the Model Context Protocol (MCP)?](/interview/model-context-protocol-mcp/)
- [What is RAG?](/interview/rag-retrieval-augmented-generation/)
