---
title: What is the Model Context Protocol (MCP)?
slug: model-context-protocol-mcp
topic: AI & machine learning
level: Mid
description: The Model Context Protocol explained - an open standard from Anthropic for connecting AI applications to tools and data, hosts, clients and servers, tools vs resources vs prompts, JSON-RPC over stdio or HTTP, examples, why it reduces custom integrations, and security considerations.
answer: The Model Context Protocol (MCP) is an open standard, introduced by Anthropic in late 2024, for connecting AI applications to external tools and data. An MCP server wraps a system - a database, GitHub, a file system, a company API - and exposes tools the model can call, resources it can read and prompt templates. Any MCP-compatible host application (chat apps, IDEs, agent frameworks) can then use that server without custom code. It works like a common plug: build an integration once, use it from many AI applications.
field_note:
---

## The parts

| Part | Role |
|---|---|
| Host | The AI application the user interacts with (a chat app, IDE, agent) |
| Client | Component in the host that keeps a connection to one server |
| Server | Program exposing capabilities from some system |

## What a server exposes

| Capability | Meaning | Example |
|---|---|---|
| Tools | Functions the model can call | `create_issue`, `run_query` |
| Resources | Data the application can read into context | Files, database rows, documents |
| Prompts | Reusable prompt templates | "Summarise this pull request" |

## Transport

Messages use JSON-RPC 2.0. Local servers usually talk over standard input/output; remote servers use HTTP with streaming, plus OAuth for authorisation.

## Why it helps

Without a standard, every AI app needs its own integration for every service (M apps x N services). With MCP, each service ships one server and each app implements one client (M + N). Many companies publish MCP servers for their products, and major AI platforms support the protocol.

## Security considerations

- Servers can run code and access data: install only trusted ones.
- Tool results can carry prompt injection; hosts should treat them as untrusted.
- Scope permissions tightly and confirm sensitive actions with the user.

## Common mistakes

- Thinking MCP is a model or an agent framework; it is a protocol between apps and tools.
- Exposing broad write access through a server when read-only would do.

## Follow-up questions

- [How do AI agents call tools?](/interview/ai-agent-tool-calling/)
- [What is agentic AI?](/interview/agentic-ai/)
- [What is a large language model?](/interview/large-language-models/)
