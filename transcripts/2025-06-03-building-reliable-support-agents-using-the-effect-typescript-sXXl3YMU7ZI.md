---
title: "Building Reliable Support Agents Using the Effect Typescript Library - Michael Fester"
video_id: "sXXl3YMU7ZI"
url: "https://www.youtube.com/watch?v=sXXl3YMU7ZI"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "7:22"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1131
---

# Building Reliable Support Agents Using the Effect Typescript Library - Michael Fester

[Watch on YouTube](https://www.youtube.com/watch?v=sXXl3YMU7ZI) · uploaded 2025-06-03 · 7:22 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/sXXl3YMU7ZI-building-reliable-support-agents-using-effect))

## Transcript

**[00:01](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=1s)** Hi, I'm Michael, co-founder and CTO of 14.ai. We're building an AI native customer support platform. Our systems interact directly with end users, rely on LLMs in production, and have to operate reliably under uncertain conditions.

**[00:16](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=16s)** To manage that complexity, we use Effect, a TypeScript library designed for building robust, type safe, and composable systems. The TypeScript language itself gives us a great foundation, but it starts to fall short when we're dealing with unre-reliable APIs, complex dependencies between systems, non-deterministic model outputs, or long-running workflows.

**[00:38](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=38s)** Effect gives us the tools to handle such situations confidently as our platform evolves. Among other things, it provides strong type guarantees across the stack, powerful composition primitives, built-in concurrency, streaming, interruptions, and retry mechanisms, structured error modeling, and a clean dependency injection system that makes testing and modularization much easier.

**[01:02](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=62s)** It also offers very easy observability via OpenTelemetry.

**[01:08](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=68s)** In addition to helping us build more stable, testable, and maintainable code at scale, we chose Effect also because it can be gradually adopted in an existing code base and feels like a natural extension of TypeScript itself.

**[01:22](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=82s)** So quickly about our architecture. We use Effect across our entire stack. Here are how the main components fit together. We have a React front end that powers everything from dashboards to the agent's IDE, knowledge management, insights, analytics, and SDKs.

**[01:38](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=98s)** Then we have an internal RPC server that handles app logic built on Effect RPC and a modified version of TanStack Query on the front end. Our public API server uses Effect HTTP with an OpenAPI docs auto-generated from annotated schemas.

**[01:54](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=114s)** Our data processing engine syncs data from CRMs, docs, and databases and processes it for real-time analytics and reporting. Agent workflows are written in a custom DSL built on Effect, allowing us to mix deterministic and non-deterministic behavior.

**[02:09](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=129s)** And finally, we use a Postgres database for both data and vector storage with Effect SQL handling queries.

**[02:16](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=136s)** Everything is modeled using Effect schemas, so we get runtime validation, encoding, decoding, type-safe input and output handling across the stack, and even auto-generated documentation for free. Our agents are basically planners.

**[02:30](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=150s)** They take input from the user, come up with a plan, choose the right action, workflow, or sub a-agent, execute them, and repeat until the task is complete. Actions are small, focused units of execution, like fetching payment info or searching through logs.

**[02:48](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=168s)** You can think of them like tool calls. Workflows are deterministic multi-step processes. For instance, canceling a subscription might involve collecting a reason, offering a retention option if applicable, checking eligibility, and then performing the cancellation.

**[03:04](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=184s)** Finally, sub-agents group together related actions and workflows into larger domain-specific modules, like a billing agent or a log retrieval agent.

**[03:13](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=193s)** In order to model this complexity, we built a domain-specific language for workflows using Effect's functional pipe-based system as the foundation. And this lets us express things like branching, sequencing, retries, state transitions, and memory in a very clear and composable way.

**[03:31](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=211s)** Now, as you're powering mission-critical systems, reliability really is key. If one LLM provider fails, for instance, we fall back to another provider with similar performance characteristics. For instance, GPT-4o mini could fall back to Gemini Flash 2.0 for tool calling.

**[03:47](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=227s)** We model this with retry policies which also track state, so we avoid retrying failed providers. Oftentimes, answers are streamed to the end user. We, for that purpose, duplicate token streams, one directly to the user and one for storage on our side, for instance, analytics.

**[04:05](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=245s)** Effect allows us to do that very easily.

**[04:09](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=249s)** For testing, we make heavy use of dependency injection to mock LLM providers and simulate failure scenarios. With this DI approach, we can easily swap services providers with mock versions without actually affecting the internals of our system.

**[04:24](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=264s)** This brings us to developer experience. With all these tools available, the developer experience for building agentic systems in Effect really is excellent. First of all, it's schema-centric, so we define input, output, and error types upfront, and those schemas come with powerful encoding and decoding built in.

**[04:40](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=280s)** They provide strong type safety guarantees, and they're automatically documented, so we can get clarity and consistency without extra effort. Dependency injection, obviously, is also a strong point. So services are provided at the entry point of our systems that can be composed however we need and easily mocked for testing.

**[04:58](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=298s)** Dependencies are present at the type level, guaranteeing at compile time that all required services are provided. Services themselves are modular and composable, which makes it easy to override behavior or swap in different implementations without affecting the internals of our system.

**[05:14](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=314s)** And finally, Effect provides very strong guardrails. Engineers who are new to TypeScript can become productive quickly because the framework helps prevent common mistakes. Once you get past the initial learning curve, it's harder to fall into bad patterns.

**[05:30](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=330s)** A bit about the lessons learned here. So Effect is powerful, but using it well takes discipline. It's really nice to write code for the happy path. Things look really clean and explicit, and everything seems to just flow.

**[05:44](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=344s)** But that can also give you a false sense of safety. It's easy to accidentally catch errors somewhere upstream or out of sight and silently lose important failures if you're not careful.

**[05:56](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=356s)** Dependency injection is another area, I would say, where it can be hard sometimes to grasp at scale. It's great in principle, but tracing where services are provided, especially when you're dealing with multiple layers or subsystems, can become kind of hard to follow.

**[06:11](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=371s)** The learning curve is real. Effect is a big ecosystem with a lot of concepts and tools. It can be overwhelming at first, but really once you get past this initial bump, things just somehow start to click, and from that point on, the benefits compound.

**[06:27](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=387s)** So at the end of the day, Effect helps us build systems that are predictable and resilient, but it's not magic. You still have to think.

**[06:35](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=395s)** One of the great things about Effect is that you don't have to go all in on day one. You can adopt it incrementally. Start with a single service or endpoint and build from there.

**[06:45](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=405s)** Effect is especially useful for LLM and AI-based systems where reliability and coping with non-determinism really matter. You want your systems to be predictable and observable, and Effect gives you the right tools to make it happen.

**[06:59](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=419s)** It also brings the rigor of functional programming into real-world TypeScript, but in a way that's practical for production use. You don't have to be a functional programming purist to get a lot of value.

**[07:09](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=429s)** Just start small and let the benefits build up over time.

**[07:14](https://www.youtube.com/watch?v=sXXl3YMU7ZI&t=434s)** So if you're building with agents, LLMs, or exploring Effect, feel free to get in touch. Thank you.
