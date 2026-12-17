---
title: "The Prompt is the Platform - Dominik Tornow, Resonate HQ"
video_id: "DqtmZE6Hl0g"
url: "https://www.youtube.com/watch?v=DqtmZE6Hl0g"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "17:33"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2072
---

# The Prompt is the Platform - Dominik Tornow, Resonate HQ

[Watch on YouTube](https://www.youtube.com/watch?v=DqtmZE6Hl0g) · uploaded 2026-06-28 · 17:33 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/DqtmZE6Hl0g-prompt-is-platform))

## Transcript

**[00:02](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=2s)** In 2026, coding agents will quietly retire the first software platform.

**[00:09](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=9s)** Not because it's bad, simply because the platform is unnecessary.

**[00:15](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=15s)** I am Dominik Tornow. I am founder and CEO of Resonate. Resonate is a durable execution platform built with minimalism and simplicity as its core technical values, and these properties will play a central role in this talk.

**[00:31](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=31s)** At Resonate, we have a working theory where software engineering is headed.

**[00:37](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=37s)** General-purpose implementations will increasingly be replaced by bespoke implementations generated on demand, not as a new library, a new framework, or a new platform, but as a minimal extension of the infrastructure that is already in place.

**[00:57](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=57s)** If this theory holds true, reuse will move upstream. Instead of reusing a general-purpose implementation, we will reuse a specification, and we will derive a bespoke implementation from it.

**[01:16](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=76s)** In fact, we can build many bespoke implementations tailor-made for the infrastructure that is already in place. We just have to ask the agent. At this point, the prompt is the platform.

**[01:33](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=93s)** Resonate is a durable execution platform. We have an implementation of the Resonate Server. We have implementations of the Resonate SDK for TypeScript, Python, Rust, Go, and Java. So we have to ask,

**[01:47](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=107s)** what does this new reality mean for us?

**[01:51](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=111s)** If implementations become generatable, where does our value live? And our answer, our value moves from implementation to specification.

**[02:05](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=125s)** Now, this changes how we think about Resonate. The product is no longer the implementation. The product is the specification, the protocol. And from that protocol, we want to derive multiple server implementations.

**[02:22](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=142s)** One is the general-purpose Resonate Server, our reference implementation.

**[02:26](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=146s)** Others are implementations built with infrastructure partners. For customers and partners, this means durable execution right on top of their existing infrastructure with minimal additional dependencies. So the question is no longer can we build a server?

**[02:44](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=164s)** The question is, can we repeatedly synthesize trusted servers from the same specification? And if so, how?

**[02:58](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=178s)** When we talk about agentic engineering, we focus all of our attention on verification. How do we know the result is correct?

**[03:07](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=187s)** But today, I want to focus on the specification instead, and more importantly, how can agents participate in specifying the system, not just building or verifying it?

**[03:23](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=203s)** Now, Resonate is partnering with multiple infrastructure providers to bring durable executions natively to their technology stack. One of them is Synadia, the company behind NATS.io, an open source messaging system designed for building modern distributed systems.

**[03:41](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=221s)** For the rest of this presentation, we will use Resonate on NATS.io to explore our agentic engineering practices. How do we go from specification to implementation?

**[03:53](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=233s)** First, we need to level set our mental model.

**[03:58](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=238s)** This picture is a common view of agentic coding. There's an agent, there's a specification, and then there's an implementation. And for many applications, that is enough.

**[04:11](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=251s)** But it is not enough for what we are trying to do

**[04:15](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=255s)** because we are not trying to generate one implementation from a specification.

**[04:23](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=263s)** We are trying to generate multiple target-specific implementations from the specification.

**[04:30](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=270s)** So the specification must not take any aspect of an implementation into account.

**[04:36](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=276s)** The specification must not assume a concrete database schema or concrete indices.

**[04:42](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=282s)** The specification must not even assume a relational database with tables and transactions at all. It must not assume a key-value store. It must not assume weak consistency. It must not assume strong consistency.

**[04:56](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=296s)** The specification must be abstract. Only the implementation must be concrete.

**[05:04](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=304s)** So we ask the agent to follow the abstract specification and generate a concrete implementation. Specifically, at first, we ask the agent, "Build a Resonate server in Rust on top of Postgres."

**[05:20](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=320s)** And the agent failed. The gap between the abstract specification and the concrete implementation was too large. The agent generated a system that worked on the happy path.

**[05:35](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=335s)** It passed the basic tests, but it was not correct. It broke under concurrency. It broke under process failure. It broke under network failure. The implementation was closer to a prototype, but not a production system.

**[05:52](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=352s)** So we amended the process. Instead of asking the agent to jump directly from abstract spec to concrete implementation, we inserted an intermediary artifact, the concrete specification

**[06:07](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=367s)** That concrete specification was derived interactively with the agent, but the human was the main driver.

**[06:16](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=376s)** For Postgres, that meant making target-specific decisions explicit, the data schema, the indices, the SQL queries, the transaction boundaries.

**[06:28](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=388s)** Once those decisions were written down, the agent was indeed able to implement a production system, so this worked.

**[06:37](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=397s)** But it also revealed the limitations. The agent helped us build the system,

**[06:43](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=403s)** but the agent did not help us design the system.

**[06:48](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=408s)** And if the specification is a reusable product, then that's not enough.

**[06:54](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=414s)** Now, the next step is obvious. Agents have to move upstream.

**[07:00](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=420s)** But how? When we started building Resonate on NATS.io, we changed the question.

**[07:09](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=429s)** We did not ask, "Can the agent build the production system?" Instead, we ask, "What does the agent need in order to design the system first and build the system second?"

**[07:23](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=443s)** So we gave the agent access to a deterministic simulation environment,

**[07:28](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=448s)** and we gave it a different task. Do not build the production system.

**[07:35](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=455s)** Build a simulated implementation. The simulated implementation is not the product.

**[07:42](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=462s)** It is executable design. Its purpose is to discover the correct algorithm under partial order, under partial failure. And once these algorithms are discovered, tested, and verified in simulation, then we ask the agent to write the concrete specification, and only then do we ask the agent to write the production implementation.

**[08:06](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=486s)** So the process becomes abstract specification, simulation implementation, concrete specification, and then concrete implementation.

**[08:17](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=497s)** This is a point where the agent moves upstream. Humans are still involved in the design process, but now the agent is a driver.

**[08:29](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=509s)** Two ingredients make this possible, minimalism and simplicity.

**[08:35](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=515s)** Unfortunately, minimalism and simplicity are not the starting point. They are the finish line. We spent three years making the protocol smaller and simpler. Every time we ran into a problem, we ask, "What can we take away?

**[08:49](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=529s)** What abstraction can we erase? What property can we remove? What relationship can we break?"

**[08:56](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=536s)** The result is a very small protocol centered around two objects, a Durable Promise and a Durable Task.

**[09:05](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=545s)** That simplicity matters because even simple concurrent distributed protocol have a complex state and behavior space. So in other terms, implementing even simpler protocols on top of a few simple primitives is tough.

**[09:24](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=564s)** Let's make this concrete with NATS. NATS gives us a small set of primitives we can build on, queues, a key value store, and delayed or scheduled messages.

**[09:38](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=578s)** These are not Resonate concepts. These are the concepts of the target platform.

**[09:44](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=584s)** So the design question becomes, how can we express the Resonate protocol using only these primitives?

**[09:54](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=594s)** Let's focus on the key-value store. The key-value store is versioned. We create a key with value foo, then we update it to bar, then we update it to baz.

**[10:06](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=606s)** So the latest value is baz at version two.

**[10:11](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=611s)** Most of the time, when we read the key, that is exactly what we get,

**[10:17](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=617s)** a fresh read. And if all reads were fresh, the design would be straightforward.

**[10:23](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=623s)** But sometimes the read is stale. Here, the latest value is still baz at version two,

**[10:33](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=633s)** but the read returns foo at version zero.

**[10:38](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=638s)** That is not corruption. That is not a bug in the key-value store.

**[10:44](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=644s)** That is a valid read under the consistency model of the target platform.

**[10:52](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=652s)** And that matters because our implementation cannot be correct only when the target behaves conveniently.

**[10:59](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=659s)** The implementation has to be correct when the target behaves legally.

**[11:06](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=666s)** So the simulation environment has to expose exactly this kind of behavior, fresh reads, stale reads, and the version information that tells us which world we are in.

**[11:21](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=681s)** Unfortunately, we do not know the read was stale simply by reading. We will find out later when we try to write.

**[11:29](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=689s)** Here we read version zero, so we try to update version zero,

**[11:35](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=695s)** but the key has already moved on. The write fails.

**[11:39](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=699s)** That is the moment the target tells us, "The world you saw is not the current world."

**[11:48](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=708s)** Building always correct applications on top of a concurrency model that allows occasional stale reads is not simple,

**[11:57](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=717s)** not for humans, not for agents. So how do we set up our agent for success? What tools does our agent need to ace this task instead of falling flat on its face?

**[12:11](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=731s)** Agents thrive on feedback. Immediate, unambiguous feedback. Not just feedback that shows this went wrong. Feedback that shows why and how this went wrong.

**[12:27](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=747s)** What stale value was returned? What logic was triggered? What write failed? And which invariant broke because of that?

**[12:38](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=758s)** So we built a deterministic simulation testing environment in Python. And inside that environment, we simulated the parts of NATS.io we depend on.

**[12:48](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=768s)** Here, for example, is the simulated key-value store.

**[12:53](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=773s)** It keeps a full version history for every key.

**[12:57](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=777s)** On get, the simulated store sometimes return the latest version. But sometimes, controlled by the deterministic random generator, the store returns an older version. On update, the store enforces optimistic concurrency.

**[13:14](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=794s)** The write only succeeds if the version you read is still the latest version. Otherwise, it raises.

**[13:23](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=803s)** This gives the agent a store that behaves like the real store in the ways that matter for correctness. But unlike the real target, the simulation is deterministic, it's repeatable, and it's inspectable.

**[13:37](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=817s)** So when the agent writes the wrong algorithm, we can reproduce the exact execution that broke it, and the agent can repair the algorithm against that trace.

**[13:53](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=833s)** But deterministic simulation does more than just inject stale reads.

**[14:02](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=842s)** It lets us expose facts the real platform hides.

**[14:07](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=847s)** We call this the forbidden fruit. In production, when you read from the key-value store, you only get the value and the version you observed. You do not get to know whether that read was fresh or stale.

**[14:20](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=860s)** You do not get to see the latest value you missed, and you shouldn't get that information because real code cannot depend on it.

**[14:30](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=870s)** But in simulation, we can record it. Here, every get emits a trace event. If the read is fresh, the trace says this was fresh. If the read is stale, the trace says this was stale.

**[14:44](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=884s)** This is what you got, and this is what the latest value was.

**[14:49](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=889s)** That information is forbidden to the algorithm, but it is incredibly useful to the agent.

**[14:57](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=897s)** It lets us explore failures in terms the agent can act on.

**[15:05](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=905s)** Now, this is what a trace event looks like.

**[15:09](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=909s)** The production code only receives the result. It sees the promise was pending.

**[15:17](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=917s)** This is all the real platform would tell us.

**[15:21](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=921s)** But the simulation also records the type of the read. This read was a stale read,

**[15:28](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=928s)** and it records the latest value that was hidden from the algorithm. The latest value says the same promise is already settled.

**[15:38](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=938s)** That difference is exactly the kind of fact an agent needs when it's debugging a distributed algorithm.

**[15:45](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=945s)** Not just the invariant failed, but the invariant failed because the algorithm made a decision from a stale view of the world.

**[15:54](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=954s)** Again, the algorithm is not allowed to depend on this information, but the agent is allowed to use it to explain why the algorithm it designed was wrong.

**[16:04](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=964s)** Cause and effect becomes visible. The agent does not just learn that the system is wrong, it learns why the system is wrong.

**[16:16](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=976s)** And with this approach, the agent was able to close the gap.

**[16:22](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=982s)** First, the agent built a proof of concept in the deterministic simulator

**[16:29](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=989s)** verified by fuzz testing. From the proof of concept, the agent derived the concrete specification where we already knew the algorithm was correct.

**[16:45](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=1005s)** And like before, from the concrete specification, the agent derived an implementation. Deterministic simulation lets agents participate in the design, not just in the implementation.

**[17:03](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=1023s)** Humans are still in the design process, but this time the agent is the driver. From a single abstract specification, the agent designed and built the platform via simulation to concrete specification to concrete implementation.

**[17:18](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=1038s)** The prompt is the platform, and the specification is the product.

**[17:24](https://www.youtube.com/watch?v=DqtmZE6Hl0g&t=1044s)** Thank you very much for watching. If you have any questions, please don't hesitate to reach out. You will find me in Resonate's Discord.
