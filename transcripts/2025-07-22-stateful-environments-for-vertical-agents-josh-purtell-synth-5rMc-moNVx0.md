---
title: "Stateful environments for vertical agents — Josh Purtell, Synth Labs"
video_id: "5rMc-moNVx0"
url: "https://www.youtube.com/watch?v=5rMc-moNVx0"
upload_date: "2025-07-22"
date_precision: "exact"
duration: "6:51"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1129
---

# Stateful environments for vertical agents — Josh Purtell, Synth Labs

[Watch on YouTube](https://www.youtube.com/watch?v=5rMc-moNVx0) · uploaded 2025-07-22 · 6:51 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/5rMc-moNVx0-stateful-environments-vertical-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=5rMc-moNVx0&t=0s)** [upbeat music] All right.

**[00:16](https://www.youtube.com/watch?v=5rMc-moNVx0&t=16s)** Hi, I'm Josh, founder of Synth. I help people make their agents a lot better. And over the last few months, uh, I found s-some patterns around structuring people's agent code that I think they've found very helpful and I've found very helpful for, you know, thinking about how to build effective agents, especially for vertical applications like finance,

**[00:41](https://www.youtube.com/watch?v=5rMc-moNVx0&t=41s)** accounting, health, um, and so on and so forth. So I like to call these stateful environments because they're environments that capture state for the agent.

**[00:51](https://www.youtube.com/watch?v=5rMc-moNVx0&t=51s)** So, um, let's define terms. What is an environment? Uh, it, it feels like a loose term, but it actually has quite a long history. People working on reinforcement learning tasks, which are really just tasks where you're trying to get the AI to do something, um, without stipulating how to do it, have been using environments to kinda containerize

**[01:11](https://www.youtube.com/watch?v=5rMc-moNVx0&t=71s)** the logic behind the task away from their AI algorithm for quite a while. So the first implementation was RL Glue, then OpenAI, back when OpenAI was an RL company and, and not really a language model company, came out with the OpenAI Gym.

**[01:26](https://www.youtube.com/watch?v=5rMc-moNVx0&t=86s)** And then most recently, probably the first kind of vertical-ish application in academic papers, uh, SWE-bench and SWE-agent, um, kinda coined the term of agent-computer interface. So people have been thinking about containerizing a kind of stateful, uh, workspace for AIs to have for, for quite a while.

**[01:47](https://www.youtube.com/watch?v=5rMc-moNVx0&t=107s)** This is not reinventing the wheel, we're just building on top of what o-people have already thought about.

**[01:53](https://www.youtube.com/watch?v=5rMc-moNVx0&t=113s)** Okay, um, so why are we adding on this abstraction of statefulness now? Well, two years ago, um, people mostly gave their LMs tools to calculate simple sums or, uh, you know, maybe search the internet for the weather.

**[02:12](https://www.youtube.com/watch?v=5rMc-moNVx0&t=132s)** You really didn't need to have a lot of clean, heavy-duty abstractions, um, for, for pretty simple logic like that. As models got better and people wanted them to use more effective tools, they moved to API-based tool use and, you know, maybe you see that with some people getting excited about MCP.

**[02:30](https://www.youtube.com/watch?v=5rMc-moNVx0&t=150s)** Um, and it wasn't really until models got a lot better with Sonnet 3.5 that people started, uh, kind of thinking about a wor- a, a product or an artifact that the AI works on and iterates on and improves step over step over a long horizon.

**[02:47](https://www.youtube.com/watch?v=5rMc-moNVx0&t=167s)** Um, and I think when Claude Artifacts came out is probably when a lot of people started thinking about having some abstractions to help agents like Claude work on product, um, and artifacts like Claude Artifacts in the web app.

**[03:03](https://www.youtube.com/watch?v=5rMc-moNVx0&t=183s)** So, um, that's kind of the impetus, the why now. Uh, so what are we contributing? Well, a stateful environment is an engine that computes results external to the agent implementation.

**[03:16](https://www.youtube.com/watch?v=5rMc-moNVx0&t=196s)** Um, the agent manipulates the environment somehow, but there's a lot of logic underneath that might involve, uh, accessing an API, working on, um, a-an Excel document or, or some kind of external, um, uh, you know, source of truth that gets computed on and goes into a, a system of record.

**[03:36](https://www.youtube.com/watch?v=5rMc-moNVx0&t=216s)** It can be a lot for an agent to interact with, uh, Excel though, like the entire application. So a stateful environment exposes a kind of representation or a version of that environment that the agent can, can make sense of, can observe, and, and manipulate, uh, usefully.

**[03:52](https://www.youtube.com/watch?v=5rMc-moNVx0&t=232s)** So you don't have to show the agent the whole, um, OS. You, you kind of just show it what it needs to see in the terminal. And then often, and this is important for people doing RL training, but it can also be really handy in multi-agent settings, network boundaries, um, so that your agent doesn't have to run

**[04:07](https://www.youtube.com/watch?v=5rMc-moNVx0&t=247s)** in the same process as whatever your stateful environment is.

**[04:12](https://www.youtube.com/watch?v=5rMc-moNVx0&t=252s)** Okay, um, so what does this get us? I help people improve their agents. Um, if you containerize the logic of your vertical app into code that never changes, it's a lot easier to completely revamp your agent when the new model comes out.

**[04:27](https://www.youtube.com/watch?v=5rMc-moNVx0&t=267s)** It's a lot harder to do that when all the logic is kind of just clumped together. Um, what else does it give you? Well, if you have a separate process de-determining your environment, um, that has standard network boundaries, you can easily have multi-agent and spin up new models, uh, or spin up new agents to work on this

**[04:46](https://www.youtube.com/watch?v=5rMc-moNVx0&t=286s)** single product together, um, across time and, and there's really no problems. People have thought about how to do asynchronous work, and the an- the answer to that question of how to do asynchronous work in a reliable way in production is network boundaries.

**[04:59](https://www.youtube.com/watch?v=5rMc-moNVx0&t=299s)** Um, and then I think the most exciting thing is once you have, um, this, this boundary, you can start doing things like, uh, resetting the state of the thing that your agent is working on.

**[05:09](https://www.youtube.com/watch?v=5rMc-moNVx0&t=309s)** You could do rollbacks. I think a lot of people working with agents in a co- in a code setting know how valuable it is to just be able to roll back the agent after it's kind of gotten derailed.

**[05:19](https://www.youtube.com/watch?v=5rMc-moNVx0&t=319s)** And if you have stateful environments, that's really easy to implement. And so in particular, um, the-- a few years ago, there was a paper called Language Agent Tree Search, um, that was, you know, really impressive and it got really good results, but it was almost impossible to implement in production because just nobody had really good, um, abstractions

**[05:38](https://www.youtube.com/watch?v=5rMc-moNVx0&t=338s)** for it. And, and techniques like this are really useful in a long-horizon setting, like a lot of builders care about today. Um, and if you have a resettable environment, you sort of get language agent tree search for free.

**[05:50](https://www.youtube.com/watch?v=5rMc-moNVx0&t=350s)** And so here's kind of a screenshot of, uh, a step in the tree search. The agent branched out in two directions while playing Minecraft. Um, one of those branches did a lot better, and then it's really easy to kind of just converge, pick the best branch, and go from there.

**[06:06](https://www.youtube.com/watch?v=5rMc-moNVx0&t=366s)** Um, and in a game like Minecraft where you have hundreds or thousands of steps, avoiding derailing and resetting like that can be really handy. Um, but maybe not just in Minecraft, also in, in kind of a lot of other settings where people are having their agents do a lot of work over long horizons.

**[06:23](https://www.youtube.com/watch?v=5rMc-moNVx0&t=383s)** Um, so if you'd like to see some implementations of stateful environments, you can go to our GitHub. There's an open source repository that captures a lot of these abstractions, and there's implementations across a lot of academic benchmarks.

**[06:37](https://www.youtube.com/watch?v=5rMc-moNVx0&t=397s)** Um, how do you find that? Look for Synth AI Environments. Um, and, and that's the talk. [upbeat music]
