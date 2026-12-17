---
title: "Real AI Agents Need Planning, Not Just Prompting - Yuval Belfer"
video_id: "Th5e4h-oVmc"
url: "https://www.youtube.com/watch?v=Th5e4h-oVmc"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "7:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1307
---

# Real AI Agents Need Planning, Not Just Prompting - Yuval Belfer

[Watch on YouTube](https://www.youtube.com/watch?v=Th5e4h-oVmc) · uploaded 2025-06-03 · 7:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Th5e4h-oVmc-real-ai-agents-need-planning-not-just))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=0s)** The year is 2022. OpenAI just released InstructGPT, which is the first model who can take instructions and actually follow them, really do what you want it to do. They have even called their model InstructGPT.

**[00:16](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=16s)** So how come three and a half years later, in 2025, when they release GPT-4.1, they still have trouble to follow instruction? And it's not just them, right? Every language model has some problems with following instructions.

**[00:34](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=34s)** And why is that? So if you remember the good old days of InstructGPT, this was one of the examples that blew everybody's mind, right? Explain the moon landing to a [REDACTED:age].

**[00:45](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=45s)** We got something nice, and everybody went bananas. And then with time, more and more developers started to use language models, and now the instruction looks more something like this,

**[00:58](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=58s)** or this, or this. Right? And that's what everybody's doing, just taking all the information, all the context, all the constraints, all the requirements, and just put everything in one prompt and hope for the better.

**[01:13](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=73s)** And really, even for simple tasks such as instruction following, LLMs alone are no longer enough, and this is where AI agents come to play. And agents don't just use prompting, they need planning.

**[01:27](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=87s)** I'm Yuval. I work at AI21 Labs, where we developed our own language models and also an agentic framework, and I want to talk to you about planning. So let's maybe start first with what is an agent.

**[01:40](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=100s)** There's a philosophical debate, everybody's wondering, and the truth is, as an engineer myself, I don't care. Whatever works, just make it work, call it an agent, call it a workflow, call it whatever.

**[01:54](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=114s)** Some people call LLM as a router an agent, where we have some sort of a routing model that just takes any query and directs it into a specialized LLM.

**[02:05](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=125s)** Is, is this an AI agent? Who cares? We also have function calling, right, where essentially we're providing the LLM a list of external tools that it can use and let it interact with other APIs, with the world, Google Search, uh, where this is something that now a lot of people talk about MCP, where it standardize this and

**[02:27](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=147s)** everything MCP related is an agent. Again, doesn't matter, as long as it works, and there's a lot of information about MCP right now, so we will not get into it.

**[02:36](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=156s)** And maybe the most popular agent, uh, of it all is ReAct, Reasoning and Action, where this is a framework that can be done with any language model in the framework of thought, then act upon that thought, and observe, and so on, and so on.

**[02:52](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=172s)** Every time the model wants to do some sort of a step towards, uh, the solution, but this is something that happens each step at a time, and there is no look ahead to the entire plan.

**[03:04](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=184s)** Right? This is kind of like part of a plan. I know the situation right now, I know what the next step I want to go to, and so on, and so on.

**[03:12](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=192s)** And what is planning that, that we're talking about, that every AI agent essentially needs to do? So it's figuring out the steps that you have to take to reach your goal.

**[03:24](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=204s)** And when do you want to use it is when there is no straightforward problems, essentially complex tasks, and that it requires parallelization and explainability, right? Rather than ReAct, where you can't really understand what happened, you can just see all the thoughts that happened throughout, but you don't really know why.

**[03:43](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=223s)** You can talk about forms-based, uh, planners, such as text bl- based, as Magentic-One by Microsoft, or code-based planners by smolagents, uh, from Hugging Face.

**[03:56](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=236s)** What do you mean when I say dynamic planning, is that there is an option to do replan. And essentially, it's not just have one plan and go all the way in this plan.

**[04:06](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=246s)** In the middle, you can ask yourself, "Mm, is this plan good, or should I do replanning and go somewhere else?" And when we talk about efficiency, we want to put smart execution into that.

**[04:18](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=258s)** Essentially, every planner need an execution engine because an execution engine can analyze dependencies between steps, which enables paral- parallel execution, and can also have some sort of a trade-off between speed and cost.

**[04:34](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=274s)** For instance, you can use branch prediction for s- uh, faster systems. Let's take a look of a simplified version of AI21 Maestro, which is a system that uses both a planner and smart execution engine.

**[04:49](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=289s)** So you can see here the very simple case of instruction following. Really, we have a prompt, which is essentially some context and the task, and the requirements are all those, uh, shouldn't be more than 10 paragraphs, the tone should be formal, all mentions of our brand should be positive, and so on, and so on.

**[05:08](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=308s)** The thing that you usually just shove in the prompt, now they are separated, so it will be easier to validate. And you can see that in every step here, we have some sort of a, an execution tree or execution graph, if you will, where in every step the, uh, planner and the execution engine chooses several candidates and

**[05:27](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=327s)** only continue to fix and improve those who seem promising. And really, there are several techniques here that you can use for any system, such as using Best-of-N, where essentially instead of one generation, we sample from any LLM with high temperature, several generations, or maybe use different LLMs.

**[05:49](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=349s)** We also ditch the candidates that do not seem like they will be good and only pursue the best candidate or candidates based on predefined budget. And also, we have some sort of validation, so iterations, and keep fixing, and so on, and so on.

**[06:05](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=365s)** Here is how it looks in something where it may be a bit more complicated, where again we have the input, the original, uh, input of the system, and then we have those, uh, tracks where the execution engine can say what is the expected cost, the expected latency, latency, and success probability, and the planner will choose accordingly the

**[06:27](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=387s)** right path to go. Where at the end, we will have some sort of a reduce, where we will have a lot of, uh, results, and we want to take the best one or combine all of them for a complete answer to the query that we had in, in the beginning.

**[06:41](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=401s)** And you can see that it actually works. Right? You can actually see that for IFEval, for instance, uh, we get really high results for GPT-4o, or Claude Sonnet 3.5, or o3-mini.

**[06:54](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=414s)** We're getting very, very high results by just improving them and using our planner and smart execution engine. Also, for requirement satisfaction, which is a data set that we build internally based on customer data, again, you can see that we improve upon just a single call for LLMs, and we are paying a little bit here, uh, with, right,

**[07:14](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=434s)** more runtime and more money, but we get higher quality.

**[07:20](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=440s)** So this is really the takeaways here, that LLMs alone are not always enough, even for what we call simple tasks, such as just instruction following. I will always say start simple and then use whatever work.

**[07:32](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=452s)** So if you can use SLMs, use SLMs. If you can just take a model and put, uh, some tools into it, have at it, that's great. Use ReAct if you can.

**[07:42](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=462s)** And if you really need, if your task is so complex you have to use planning and execution e- engine, this is where you should go and explore, and I do invite you to join the Maestro waitlist to check it out and see if it works for you.

**[07:57](https://www.youtube.com/watch?v=Th5e4h-oVmc&t=477s)** Thank you.
