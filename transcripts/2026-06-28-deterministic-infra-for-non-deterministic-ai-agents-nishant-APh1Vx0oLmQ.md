---
title: "Deterministic Infra for Non-Deterministic AI Agents - Nishant Gupta, Meta Superintelligence Labs"
video_id: "APh1Vx0oLmQ"
url: "https://www.youtube.com/watch?v=APh1Vx0oLmQ"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "7:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1052
---

# Deterministic Infra for Non-Deterministic AI Agents - Nishant Gupta, Meta Superintelligence Labs

[Watch on YouTube](https://www.youtube.com/watch?v=APh1Vx0oLmQ) · uploaded 2026-06-28 · 7:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/APh1Vx0oLmQ-building-deterministic-infrastructure-non))

## Transcript

**[00:03](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=3s)** Hey everyone. My name is Nishant Gupta. I'm a software engineering tech lead at Meta, working on building the training and inference arc infrastructure. And today we're going to be talking about building deterministic infrastructure for non-deterministic AI agents.

**[00:19](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=19s)** So most of the conversations around AI over the last few years has been focused on models, bigger models, more parameters, better reasoning. But as organizations move from chatbots to autonomous agents, a different problem emerges.

**[00:31](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=31s)** The challenge is no longer im- intelligence. The challenge is, is reliability. At Meta and across the industry, we are seeing agents move beyond answering questions and beginning to plan, call tool calls, coordinate workflows, and make decisions that affect production systems.

**[00:46](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=46s)** These systems are fundamentally probabilistic. Infrastructure is not allowed to be. Today, I want to discuss this topic in more detail.

**[00:58](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=58s)** The modern cloud infrastructure evolved around a set of assumptions. A request-- Most of the requests are short-lived. Services are deterministic, more or less. Execution paths are known. Failures are bounded.

**[01:10](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=70s)** However, autonomous AI agents violate nearly every one of those assumptions. They're stateful, they're long-running. They make decisions dynamically. They make, may execute different workflows for same inputs. This is what I call the great mismatch.

**[01:23](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=83s)** We are trying to run autonomous systems on infrastructure that was designed for deterministic workflows.

**[01:30](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=90s)** This is probably the most important mind shift. Most AI demos showcase capability.

**[01:36](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=96s)** But can it solve a problem? Can it use a tool? Can it compete-- complete a workflow? Production systems be-- have a different objective. Can it do it reliably? Can it do it ten thousand times?

**[01:47](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=107s)** Hundred thousand times? Million times? Can it recover from failures? Can it operate safely? Can it do it in an ac-- at an acceptable cost with an acceptable latency, with an acceptable outcome?

**[01:57](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=117s)** The majority of the engineering effort moves below the model layer into orchestration, monitoring, safety, evaluation, and recovery systems.

**[02:06](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=126s)** When people hear AI failures, they immediately think hallucinations. In reali-in reality, hallucinations are often the least interesting failure mode. What we see instead are infrastructure failures, recursive reasoning loops, overflowed logs, retry amplification, context corruption, memory poisoning, cost explosions.

**[02:25](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=145s)** The model makes mistake, but however, the infrastructure turns that mistake into an outage. That's the real challenge.

**[02:33](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=153s)** So the as-- this slide shows a pattern that distributed system engineers will probably recognize immediately. An agent calls a tool incorrectly. The tool returns an error. Instead of recovering, the agent generates a slightly different but still invalid request.

**[02:48](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=168s)** The cycle repeats. Each retry consumes more compute. Reasoning depth increases. GPU consumption rises. Eventually, you get exponential resource growth. What started as a minor API error became a compute incident.

**[03:01](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=181s)** This is why unco-- uncontrolled retries are one of the biggest risks in agentic systems.

**[03:08](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=188s)** This is the architecture principle I recommend most strongly: Never let the model directly control production systems. The model should generate proposals, infrastructure validates them, policy engine approves them, execution gateway enforces them.

**[03:20](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=200s)** The model just suggests. The platform decides. This separation allows us to build reliable systems even when the underlying model remains probabilistic.

**[03:30](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=210s)** As we know, containers gave rise to Kubernetes. Microservices created service meshes. AI agents are creating something new, an agentic control plane. This layer becomes responsible for scheduling, memory coordination, policy enforcement, evaluation, monitoring, workload routing, which is very important.

**[03:49](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=229s)** And think of it as an operating system for autonomous AI. The organizations that build this layer will have significantly more competitive advantages. So traditional logs tell us what happened.

**[03:59](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=239s)** Agentic systems require understanding why it happened. We need traces to capture planning decisions, tool calls, memory lookups, state transitions. When debugging an autonomous workflow, understanding the chain of decisions and reasoning is often more important than the final output.

**[04:15](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=255s)** Observability becomes multi-dimensional. Without it, production debugging becomes nearly impossible.

**[04:23](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=263s)** So as you can see, memory is one of the most underestimated challenges in agentic architectures. Once multiple agents share state, familiar distributed system issues appear: stale reads, conflicting up- updates, context drifts, inconsistent views.

**[04:37](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=277s)** The challenge becomes even harder when memory itself may be probabilistic and retrieval based. Many multi-agent failures are actually consistency failures masquerading as reasoning failures.

**[04:50](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=290s)** Safety cannot be a single component. It must be layered. Prompt level controls, tool permissions, policy validations, human approvals, audit systems. Each of these layer catches a different class of failures, defense in depth is a well-understood security principle.

**[05:05](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=305s)** It applies equally well to autonomous AI systems.

**[05:09](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=309s)** Many people frame human involvement as temporarily-- temporary necessity. I don't think that's correct. The most successful systems are likely to remain human supervised. Humans became-- become exception handlers. They review ambiguous situations.

**[05:23](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=323s)** They handle novel scenarios. They provide calibration signals. The goal is not to remove humans. The goal is allocating human attention where it provides the maximum value.

**[05:36](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=336s)** So one of the biggest infrastructure shifts is that AI workloads increasingly resemble cluster scheduling problems. Demand is bursty. Reasoning depth is inpred-- unpredictable. Workflows may run for minutes instead of milliseconds.

**[05:48](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=348s)** Resource requirements vary dramatically. As a result, GPU efficiency, workload placement, elastic capacity management, and scheduling becomes critical. Inference is no longer just a model problem, it becomes a resource orchestration problem.

**[06:03](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=363s)** The good news is that many of these problems are not entirely new. Distributed systems have solved something similar for decades. Circuit breakers become tool isolation. Rate limits become agent limits.

**[06:14](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=374s)** Retries become controlled recovery. Resource quotas become cost governance. Observability becomes agent tracing. Instead of inventing entirely new infrastructure, we can adapt proven reliability patterns to autonomous systems.

**[06:27](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=387s)** The industry has gone through several phase, phases. Then initially, prompts were the differentiator. Then the models became the differentiator. Now both are rapid- rapidly commodit- commoditizing. The next frontier is infrastructure.

**[06:38](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=398s)** The organization that won't-- that wins won't necessarily have the best prompts. They'll have the most reliable systems. The competitive advantage is moving up the stack.

**[06:48](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=408s)** If there's one thing I want you to remember, it's this: AI agents should be treated as distributed systems. Models are stochastic. Infrastructures must be deterministic. Reliability is increasingly an infrastructure problem.

**[07:01](https://www.youtube.com/watch?v=APh1Vx0oLmQ&t=421s)** Observability is mandatory. Control planes are emerging as the foundation layer, and ultimately, the future of the AI, AI won't be won by better prompts. It will be won by better systems.
