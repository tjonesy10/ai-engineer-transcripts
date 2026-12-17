---
title: "The Agentic AI Engineer - Benedikt Sanftl, Mutagent"
video_id: "pSto5YaNGUo"
url: "https://www.youtube.com/watch?v=pSto5YaNGUo"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "34:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4424
---

# The Agentic AI Engineer - Benedikt Sanftl, Mutagent

[Watch on YouTube](https://www.youtube.com/watch?v=pSto5YaNGUo) · uploaded 2026-06-28 · 34:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/pSto5YaNGUo-agentic-ai-engineer))

## Transcript

**[00:01](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1s)** Oh. Hi, everybody. Uh, welcome to our talk, The Agentic AI Engineer. I'm Bene, CEO and co-founder of, uh, Mutagent, and I'm here with my colleague.

**[00:13](https://www.youtube.com/watch?v=pSto5YaNGUo&t=13s)** Hi, I'm Burak. I'm the CTO of Mutagent, and today we're basically gonna talk about loops and how the Agentic AI Engineer works.

**[00:28](https://www.youtube.com/watch?v=pSto5YaNGUo&t=28s)** So as you're all aware of now, loops is the hot topic, how you build software, uh, in an agentic loop. And, uh, we apply the same loop to the building of AI agents.

**[00:40](https://www.youtube.com/watch?v=pSto5YaNGUo&t=40s)** And as you're all aware, there's, uh, two concepts here. One is the offline loop, where while you build, you iterate, um, on your agent, you test it, you evaluate it, you improve it, and you go on.

**[00:54](https://www.youtube.com/watch?v=pSto5YaNGUo&t=54s)** And then you have a second loop, which is-- we call the online loop, where once your agent is deployed to production, you monitor its traces, you diagnose this, and then you feed it back into your optimization loop, uh, yeah, to iterate and have multiple versions of your agents.

**[01:13](https://www.youtube.com/watch?v=pSto5YaNGUo&t=73s)** Yeah. Up to until now, um, what we u- did was, uh, this l- doing this loop manually. It's quite slow. Um, the life cycle is basically, um, you have an issue, um, you wanna change something to your agent.

**[01:28](https://www.youtube.com/watch?v=pSto5YaNGUo&t=88s)** Um, yeah, you implement the change. Um, you maybe vibe implement the change if you use coding agents for it. Um, yeah, you generate some samples for this new feature or issue to test it.

**[01:39](https://www.youtube.com/watch?v=pSto5YaNGUo&t=99s)** Um, yeah, then you look at the result, you look through the traces, how does the outcome look like. Then you maybe ship it, you do A/B testing, and all your feedback is kind of manually.

**[01:50](https://www.youtube.com/watch?v=pSto5YaNGUo&t=110s)** It takes very long. Um, yeah, and, uh, the, the bottleneck basically becomes the human, uh, review and the human, yeah, building time. And, uh, yeah, that you can't scale, especially if in your organization you're now planning to roll out hundreds of agents, uh, et cetera.

**[02:13](https://www.youtube.com/watch?v=pSto5YaNGUo&t=133s)** Yeah, and, uh, yeah, this is why we think the Agentic AI Engineer is the natural next step to build agents. And I'll have, uh, Burak deep dive into how we improve timing and, uh, the road to production reliability with the Agentic AI Engineer.

**[02:33](https://www.youtube.com/watch?v=pSto5YaNGUo&t=153s)** Uh, so yeah. The key thing here is basically once you reach a certain number of agents or AI-based features, the human performing this loop, again, cannot really scale in enough time.

**[02:49](https://www.youtube.com/watch?v=pSto5YaNGUo&t=169s)** So this is why doing this agentically is the key to increasing the throughput, because then you can fit many more cycles into the same time window. And now how that loop works is basically we have a few stages.

**[03:09](https://www.youtube.com/watch?v=pSto5YaNGUo&t=189s)** So this is when you are starting from scratch. Uh, like the current software development practices, you first create a spec for your agent or your skill in this case, and here you need to define all the responsibilities and the functions that agents needs to handle, the decisions that it has to make on

**[03:34](https://www.youtube.com/watch?v=pSto5YaNGUo&t=214s)** certain conditions. And here, again, this is only the definition stage. Once you defined your agent's requirements, then you can finally go on to the build, and build is where you then realize that spec in a specific harness or, uh, agent framework or in these days, you could even build it as a Claude Code or

**[03:59](https://www.youtube.com/watch?v=pSto5YaNGUo&t=239s)** a Codex agent. Then comes the next step. This is where you define clear evaluations to evaluate your agent's performance, because these are the key metrics then where you can say, "Hey, my agent is functional or not."

**[04:17](https://www.youtube.com/watch?v=pSto5YaNGUo&t=257s)** Uh, can think of essentially equivalent to unit tests for coding. This is how you verify, uh, your agent works. Then, uh, after evaluation, if everything looks fine, you usually have the ship, uh, basically where you deploy this agent to production.

**[04:37](https://www.youtube.com/watch?v=pSto5YaNGUo&t=277s)** Uh, again, this can be a code update, this can be a direct update on, uh, any agent platform or again, your local, uh, harness agents. Then comes the online part.

**[04:51](https://www.youtube.com/watch?v=pSto5YaNGUo&t=291s)** This is where then the agent is continuously monitored for issues and based on certain trigger conditions, then you can start automatic diagnostics. Again, this can be based on the volume of traces that your agent generates or, you know, weekly or daily jobs.

**[05:10](https://www.youtube.com/watch?v=pSto5YaNGUo&t=310s)** Uh, then we go into diagnosis stage. This is where you collect all the failures for your agents and do structured root cause analysis to then understand where the failures are coming from.

**[05:25](https://www.youtube.com/watch?v=pSto5YaNGUo&t=325s)** Once you understand and categorize the failures, then you can finally go on to the optimization stage. This is where then you create, let's say, very specific changes or mutations for your agents, uh, to deal with the found failure modes.

**[05:43](https://www.youtube.com/watch?v=pSto5YaNGUo&t=343s)** And then the whole cycle repeats again. You evaluate, and if everything looks good, then you can deploy again. Now, we will maybe do a deep dive on each stage, what that entails, uh, then-

**[06:01](https://www.youtube.com/watch?v=pSto5YaNGUo&t=361s)** So, uh, before we continue, Burak, um, we have two paths here. Um, like, uh, one is the cold start path and one is basically existing features. Um, should we dive deeper for like a half a minute on what the difference is here, what, uh, we see and why this is important?

**[06:17](https://www.youtube.com/watch?v=pSto5YaNGUo&t=377s)** Uh, yeah.

**[06:19](https://www.youtube.com/watch?v=pSto5YaNGUo&t=379s)** Yeah. So today, if you again sit down to build an agent, there are, you know, two options. Either you already have an agent, it's built, it's already running somewhere with, um, you know, certain accuracy.

**[06:36](https://www.youtube.com/watch?v=pSto5YaNGUo&t=396s)** Uh, however, um, the other option is, again, you are creating from scratch. So when you create from scratch, obviously you design with the spec and the conceptualization stage. If you have an existing feature, the most likely, again, the agent is there, but then you are optimizing over something that already exists.

**[07:01](https://www.youtube.com/watch?v=pSto5YaNGUo&t=421s)** Okay, cool. And, uh, yeah, let's dive deeper into each phase. I mean, uh, you just mentioned the speccing of new building agent, so this seems to be an important artifact, so let's dive into it.

**[07:15](https://www.youtube.com/watch?v=pSto5YaNGUo&t=435s)** Right. Uh, so with the spec-driven development, also prevalent for building software, uh, artifacts these days or any kind of coding agent workflows, basically the goal is to capture the requirements for the agent and especially the success criteria.

**[07:38](https://www.youtube.com/watch?v=pSto5YaNGUo&t=458s)** Uh, the reason being, apart from coding agents, the agents in other domains, uh, they handle specific processes and this, uh, differs from company to company, so it's very specialized to the environment where the agent is in.

**[07:59](https://www.youtube.com/watch?v=pSto5YaNGUo&t=479s)** And then the key point here is to clearly define which context requirements that the agent, uh, has, uh, again, which integrations and tools it then needs to have, what are the jobs to be done or the responsibilities that the agent will handle and what it will not, and then finally, again, the

**[08:24](https://www.youtube.com/watch?v=pSto5YaNGUo&t=504s)** constraints, uh, and in general, the boundaries for the agent. Um-

**[08:32](https://www.youtube.com/watch?v=pSto5YaNGUo&t=512s)** Okay

**[08:32](https://www.youtube.com/watch?v=pSto5YaNGUo&t=512s)** ... now, once we can define a clear spec, as I said, it becomes like a blueprint for any future development, which then the implementation is held against.

**[08:46](https://www.youtube.com/watch?v=pSto5YaNGUo&t=526s)** Uh-

**[08:46](https://www.youtube.com/watch?v=pSto5YaNGUo&t=526s)** Okay. Then let's dive into how we would then build an agent from the spec, right?

**[08:53](https://www.youtube.com/watch?v=pSto5YaNGUo&t=533s)** Right. So basically then the spec tells your coding agent, uh, what to build, and then here the target platform choice is entirely yours 'cause as, uh, I mentioned, the agent space is very...

**[09:16](https://www.youtube.com/watch?v=pSto5YaNGUo&t=556s)** changing very rapidly these days. So the framework you are using today, you might wanna change, you know, in a year or so. So essentially because of that, uh, spec is, um, isolated from the implementation detail.

**[09:35](https://www.youtube.com/watch?v=pSto5YaNGUo&t=575s)** So once you decide to build, you can pick any target. Here then your coding agent of your choice will take that spec and give you a, you know, initial version of that agent, uh, which is then basically customized to run on any platform that you see fit.

**[09:55](https://www.youtube.com/watch?v=pSto5YaNGUo&t=595s)** And-

**[09:55](https://www.youtube.com/watch?v=pSto5YaNGUo&t=595s)** Why would I want to change the platform, uh, in a year down the line? So what, what, what did we learn out of experience here? Um-

**[10:05](https://www.youtube.com/watch?v=pSto5YaNGUo&t=605s)** Uh, again, building agents for the last three years, sometimes the agent framework or the harness does not always have the capabilities or-

**[10:18](https://www.youtube.com/watch?v=pSto5YaNGUo&t=618s)** Mm-hmm

**[10:19](https://www.youtube.com/watch?v=pSto5YaNGUo&t=619s)** ... occasionally you hit, um, like a bottleneck or a roadblock, and then you have to rely on the underlying framework to kind of get rid of that, and this can sometimes take a while.

**[10:34](https://www.youtube.com/watch?v=pSto5YaNGUo&t=634s)** The key here is to be flexible because, yeah, essentially again, it-- you wanna pick the best harness or the framework that can, you know, fulfill your requirements.

**[10:50](https://www.youtube.com/watch?v=pSto5YaNGUo&t=650s)** Uh-

**[10:50](https://www.youtube.com/watch?v=pSto5YaNGUo&t=650s)** Mm-hmm. I mean, we've all seen it in the, in the last months, uh, we [chuckles] how new harnesses shipped and, uh, yeah, how everything went from like, uh, agents built in code towards, uh, yeah, defined as like an agent loop runtime.

**[11:05](https://www.youtube.com/watch?v=pSto5YaNGUo&t=665s)** I mean, we've seen Hermes coming up, uh, Deep Agents and all of these frameworks, right?

**[11:10](https://www.youtube.com/watch?v=pSto5YaNGUo&t=670s)** Yeah.

**[11:12](https://www.youtube.com/watch?v=pSto5YaNGUo&t=672s)** Okay, let's continue. Uh, what happens after build?

**[11:16](https://www.youtube.com/watch?v=pSto5YaNGUo&t=676s)** Now, after you build for agents, uh, you essentially go into the eval-driven development loop, which I would call, and this is kind of equivalent to test-driven development for building software with agents because then the agent needs a termination condition, right?

**[11:41](https://www.youtube.com/watch?v=pSto5YaNGUo&t=701s)** So when is an AI feature or an agent is good enough? So here again, there are two ways to kind of create your eval suite, which is composed of the evals, uh, like the metrics and the criteria you evaluate, and the data sets themselves, which usually contain the cases you have to satisfy.

**[12:07](https://www.youtube.com/watch?v=pSto5YaNGUo&t=727s)** Now, in the beginning, the original option is that you can sit with your domain experts, uh, and then try to write down

**[12:21](https://www.youtube.com/watch?v=pSto5YaNGUo&t=741s)** eval metrics and criteria that would cover the feature or the agent you want to build. But most teams working on that will already know that this is a bit difficult, as in you cannot pre-guess the entire evaluation suite from the beginning.

**[12:41](https://www.youtube.com/watch?v=pSto5YaNGUo&t=761s)** And secondly, you can always start with historical data or synthesized data from a known, uh, you know, sample of the data that you would like the agent to be tested on.

**[12:57](https://www.youtube.com/watch?v=pSto5YaNGUo&t=777s)** But essentially, the real and the complete eval suite is a product of discovery. What that means is over time, from user feedback, from production failures, you collect the metrics and criteria plus the additional dataset cases, uh, which is often representative for edge cases

**[13:22](https://www.youtube.com/watch?v=pSto5YaNGUo&t=802s)** or, you know, hard cases that the agent needs to deal with. And with that, then you finally have an evaluation suite where you can run the agent against and exactly know where it fails, uh.

**[13:39](https://www.youtube.com/watch?v=pSto5YaNGUo&t=819s)** Okay. Before we continue, why does the agentic AI engineer help us here so much? So, um, obviously we're talking about the evaluator agent, so

**[13:49](https://www.youtube.com/watch?v=pSto5YaNGUo&t=829s)** why is it so, why is it so good to use this kind of concept or thought process in the building?

**[13:56](https://www.youtube.com/watch?v=pSto5YaNGUo&t=836s)** Uh, I mean, one issue is, again, imagine you have a dataset of 200 items. Uh, here without automated evals, running this and evaluating by like human eyes takes quite a while.

**[14:15](https://www.youtube.com/watch?v=pSto5YaNGUo&t=855s)** Uh, you would have to, again, scroll through an observability dashboard and logs, uh, and this in turn increases your loop time per eval stage. So as soon as you have a lot of features that you need to evaluate and experiment on, then it suddenly becomes impossible to, you know, do this quickly or in

**[14:40](https://www.youtube.com/watch?v=pSto5YaNGUo&t=880s)** parallel. Then the human essentially becomes the bottleneck. Uh-

**[14:45](https://www.youtube.com/watch?v=pSto5YaNGUo&t=885s)** Okay. So we just have an agent do this work in, uh, sifting through traces.

**[14:50](https://www.youtube.com/watch?v=pSto5YaNGUo&t=890s)** Yes. As the current era says a bit, you know, the... You design loops for your agent, so then they can autonomously work as many of these things in the background.

**[15:04](https://www.youtube.com/watch?v=pSto5YaNGUo&t=904s)** Uh, and then your job becomes designing these loops with a clear eval or termination gate.

**[15:12](https://www.youtube.com/watch?v=pSto5YaNGUo&t=912s)** Okay. Understood. So let's look at the how a good eval, uh, supposed to be constructed and what it kind of evaluates.

**[15:23](https://www.youtube.com/watch?v=pSto5YaNGUo&t=923s)** Right. So in the context of agents, uh, in general, the mainly the trajectory is important because, uh, agents receive input or let's say intent or tasks, and then they have a specific system prompt or like a decision tree that they kind of operate

**[15:48](https://www.youtube.com/watch?v=pSto5YaNGUo&t=948s)** over. And when doing agent evaluations, again, in general, we check, hey, was the context complete? As in, did the agent have all the required context, uh, to perform the task end to end?

**[16:03](https://www.youtube.com/watch?v=pSto5YaNGUo&t=963s)** Then this includes also chain, uh, checking every, you know, tool output in the trajectory because every wrong tool output in, um, session can in the end lead to a wrong output as the final output.

**[16:22](https://www.youtube.com/watch?v=pSto5YaNGUo&t=982s)** Uh, and apart from that, again, there are different things you can evaluate on. So these days also the harness that the agent is op-operating on, uh, has, uh, quite drastic effects on the agent behavior.

**[16:40](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1000s)** And this is again another vector of optimization. But in the end, when you evaluate an agent, you would like to evaluate all of these things and not something in just isolation.

**[16:55](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1015s)** Mm-hmm.

**[16:58](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1018s)** Right. And in general here, what makes an eval useful? So you can always have, uh, you know, metrics or evals that are working in a LLM as a judge fashion and give you some score.

**[17:19](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1039s)** But here, in order to make an eval, you know, useful, it has to provide actionable feedback. Uh, as in, uh,

**[17:31](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1051s)** when you use score-based evals, unless your rubric is very well defined, then this does not exactly tell you what to fix. Uh, in such cases, using, uh, binary type of evals or criteria, uh, is preferred because there you have a kind of a call to action.

**[17:55](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1075s)** If an eval or a criteria fails, then you know exactly what happened and how to kind of deal with that problem. Then, uh, another point is your LLM as a judge solution should be calibrated so that you don't have the scoring noise between judges because- Since LLM

**[18:20](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1100s)** are, LLMs are undeterministic, what you will mostly encounter is the same judge can, uh, evaluate a problem different ways on each run. And then here you have to make sure your LLM-as-a-judge solution deals with this variance problem.

**[18:40](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1120s)** Otherwise, it's, uh, hard to run experiments and conclusively say, "Hey, my initial or my improved version is better than my initial version of my agent."

**[18:54](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1134s)** Mm-hmm.

**[18:57](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1137s)** Right. Uh, after then evaluation, basically we go live, and this is where then, uh, collecting, let's say, learned failures, failure modes, or primary signals, uh, from the executions takes place.

**[19:20](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1160s)** Um, here the idea is, again, when an agent encounters a problem over time, there will most likely be multiple occurrences of this. So it starts by identifying what failure mode, uh, that the agent has encountered, and then grouping essentially these failure

**[19:45](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1185s)** modes by the root causes and where they originate from. Again, this could be a section in the agent prompt. This could be missing tools or, let's say, malfunctioning tools.

**[20:01](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1201s)** But after your diagnostics results are categorized, then you can finally generate new evaluations, first to detect these problems, and then second, you can generate improvements and remedies based on these problems.

**[20:24](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1224s)** And yeah, with that, over time you have, um, a buildup of these learned failure modes. So then every agent over time, uh, gathers, uh, these historical data that it can always check against.

**[20:44](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1244s)** When you, uh, start diagnosing, there's a bit of a upfront cost in the beginning because you often need to deep read the LLM traces to find out what's going on.

**[20:59](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1259s)** Over time, you can, uh, collect code-checkable indicators, uh, per failure mode. What that means is there are maybe specific pieces of content or there's a specific tool call sequence where you know that the agent will encounter an issue, and then this later on helps you to diagnose problems in your traces without

**[21:24](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1284s)** actually having to read through all your traces. Now, why is that a problem? Because if you have, uh, let's say, millions of agent traces,

**[21:37](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1297s)** trying to read all of these, uh, it actually costs more than the execution itself. So it's not the most efficient way of diagnosing

**[21:49](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1309s)** the problems. Uh, what you want to aim for is, again, try to, uh, pick a representative sample, uh, from your, uh, whole traces, uh, by, you know, um, intelligent segmentation strategies and using, again, as I said, the learned indicators.

**[22:13](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1333s)** Okay. Cool. And-

**[22:16](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1336s)** And then with that, you can finally start building the autonomous optimization loop, because here then given that you have a eval suite, you can, you know,

**[22:33](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1353s)** vary your feature. Again, update certain sections or even run auto-research style experiments to see that whether you can reach the desired or the target scores for your evals. As long as you can reach that, then it's automatically shipped to production.

**[22:52](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1372s)** Then, uh, from production, you have your outer loop. Uh, again, every issue that's found then on diagnostics gives you a improvement or a remedy, which then you can optimize on, and then as long as the eval suite is green, then this again gets deployed to production.

**[23:16](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1396s)** Let's continue now with the whole life cycle. Um, yeah. As we learned now, the details of each, everything starts with a spec. Um, you def-define and design it. Uh, you build your agent and all of this can be done obviously agentic.

**[23:32](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1412s)** So you define agents that do this work, and then they all together become, uh, the Agentic AI Engineer. Um, you go through the offline loop where once you build your evaluation system, uh, yeah, you evaluate, you optimize, you test, you improve your accuracy on your test data set.

**[23:51](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1431s)** Once you feel ready, you deploy it to production, and that's when the online loop starts. Here you get real feedback from users. Um, yeah, uh, real test cases. You continuously monitor them.

**[24:04](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1444s)** You look at your live traces. You diagnose them, as we learned before with the diagnose agent. You can do re-root cause analysis. You can cluster your failure modes. Uh, you'll derive new eval criterias from it.

**[24:16](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1456s)** They become part of the spec. Uh, they become co-part of the agent. So they, they continuously grow with you while you use your agent in production. And, uh, yeah, this becomes the online loop, and the more use cases you collect, the more use production data you see, the better your agent becomes, and the better scoring your agent

**[24:37](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1477s)** becomes. And this all together now, um, becomes one end-to-end loop that you can run agentic and, uh, yeah. From here on, uh, yeah, you can now see the combination to software-driven development with coding agents.

**[24:54](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1494s)** You can transport these concepts also for AI engineering and building AI agents. And, uh, now as we at Mutagent work on this, we're gonna show you now how this l- looks like as a product.

**[25:06](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1506s)** Um, this is kind of how it looks like. Um, for now, everything runs in your environment and we-- in, as cloud and local. Um, we'll offer managed service down the line.

**[25:23](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1523s)** Um, so it's a set of, uh, agents. We have two in research preview, the ones we talk deep about this in our talk. First one is the evaluator agent that helps you build an eval set, a good data set, because this is the core of the optimization, the eval-driven development loop.

**[25:39](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1539s)** The second one we have is the diagnose, the diagnostics agent. It does you-- It helps you diagnose your traces you already have in productions because we learn from our users that reading through these traces took them a lot of time and having kind of an agent they can just spin off from their coding environment to analyze the

**[25:59](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1559s)** traces is, uh, very helpful to them. And, uh, as you can see here, um, both of these agents, um, are connected through an orchestrator, which runs in your coding environment.

**[26:12](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1572s)** And what you need basically is connectors to sources where you basically have all your traces, where you get your incidents from. This could also be like a ticketing system, um, Slack, where people report failures of your agents.

**[26:27](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1587s)** Then you connect them and then obviously, as we mentioned before, there's different target platforms. Um, this could become a PR that automatically gets raised in GitHub. Um, this could be just the adjustment of your agents in, uh, yeah, in MD files.

**[26:44](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1604s)** Uh, yeah, different frameworks we target and, uh, or being deployed to managed services. Um, yeah, kind of this is how our platform works. Um, we spin up different agents.

**[26:54](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1614s)** They're all connected to an orchestrator and, uh, I guess Burak, let's show, uh, our first agent in research preview, uh, to the audience.

**[27:05](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1625s)** Uh, in practice. Uh, as I said, you have, um, orchestrator, which kind of handles the dispatch for all the other sub-agents or the stages we have. Then, then you can use it in any coding, um, harness or agent you want.

**[27:26](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1646s)** In this case, I'm using Claude Code. But then what it will do is when you first boot up, it will show you kind of like a dashboard of which stages you have and also kind of the existing things in, uh, let's say your code base, your agents, and the prior configurations.

**[27:46](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1666s)** Now, here I have some slash commands. These are basically, let's say, trigger commands for the workflows or specific stages. And if I type diagnose here, this will basically start the diagnostic stage for the root cause analysis.

**[28:07](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1687s)** And here, again, you can point the diagnostics into a specific scope. This can be an agent, this can be a skill as well, so you could basically diagnose all invocations of a particular skill.

**[28:24](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1704s)** Here, uh, o- one-- when you start the diagnostics, it will, uh, retrieve traces from your configured source platform. In this case, again, it can be something like Langfuse, it can be your local Claude transcripts or, or another, you know, like a JSONL format that's, like,

**[28:49](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1729s)** exported from one of the observability platforms. Now, uh, the diagnostics run itself takes quite a while to finish, so I will show you instead a pre-generated, uh, kind of version of what it does and how that looks like in the end.

**[29:08](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1748s)** Okay, so what do we see here now?

**[29:13](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1753s)** So basically, once you run the diagnostics agent, as I said, on your agents, you will get, um,

**[29:24](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1764s)** a generated HTML artifact, uh, which basically shows you, you know, the details of your agent, which tools you have.

**[29:35](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1775s)** Uh, then in general, if you've, uh, if you have code access, it will also tell you which harness or the framework then the agent is using. And then here, in general, it will

**[29:50](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1790s)** basically go through your traces and then select, uh, primary signals, or let's say failure modes, depending on how frequent they occur in the trace samples.

**[30:06](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1806s)** Now, as I said, most of the time you don't want to read all of your traces because this is not cost efficient. So there the diagnostics use like a, a multi-tier filtering or segmentation to kind of pick a representative sample.

**[30:27](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1827s)** So- Uh, originally a few, you know, pieces of the traces or let's say a portion will be read by the LLM to see that if there are any, uh, detectable obvious problems.

**[30:44](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1844s)** And based on that, then the diagnostics then decides or to focus on a particular failure mode or a signal. Uh, the other option is then when trigger the diagnostics, you can also specify an issue that you have seen yourself or issue that you're looking for.

**[31:08](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1868s)** This could be something that the users reported. Uh, in this case, it's again more of a guided search, meaning, uh, hey, uh, if you tell the diagnostics agent you have a particular problem you're interested in, then it will try to find all incidents or occurrences regarding, uh, the same problem.

**[31:32](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1892s)** Okay.

**[31:33](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1893s)** Uh-

**[31:33](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1893s)** And what do we see here in, uh, in, uh, yeah, in full here?

**[31:39](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1899s)** Uh, so this is in general the overview, which tells you again, which, uh, issues kind of were detected and kind of shows you like the frequency, uh, giving the given timeframe.

**[31:56](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1916s)** Then for each tab you will have a failure mode and kind of like an explanation of the problem. And then here you can kind of see where that problem comes from or why it happens.

**[32:12](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1932s)** The agent will provide kind of like, um, a recursive why chain, let's say, to then tell you, "Hey, uh, this is where the issue is originating from." Now, in addition, it will offer you kind of remedies or fixes to deal with that.

**[32:33](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1953s)** Uh, and then here you will see an assumptions block. Uh, here this is important because, uh, when you are reading traces, sometimes you don't always have access to the code, so this helps us detect, uh, when the LLM or let's say the diagnostics agent makes certain assumptions that are also not correct, and we can

**[32:58](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1978s)** see and correct them here. Uh, but i- in the end, you will be presented by certain corrections or remedies which then kind of can fix your problem. You can, you know, pick either the recommended or, you know, as many as you need as it's multi-choice.

**[33:18](https://www.youtube.com/watch?v=pSto5YaNGUo&t=1998s)** And, uh, once you basically go through all your problems, uh, at the end, you kind of get to a decisions page. And here again, for those using, you know, uh, text-to-speech or speech-to-text AI features like Wispr Flow, there's always a general feedback

**[33:43](https://www.youtube.com/watch?v=pSto5YaNGUo&t=2023s)** box so that you can always talk into your mic. And finally, when you are happy with all the decisions, you get a markdown, uh, let's say, um, task definition for your coding agent, so all the fixes or the remedies can then be directly applied once you go back to your terminal, uh, and to your

**[34:08](https://www.youtube.com/watch?v=pSto5YaNGUo&t=2048s)** coding agent.

**[34:11](https://www.youtube.com/watch?v=pSto5YaNGUo&t=2051s)** Thanks for the demo, Burak. So last words on our product.

**[34:20](https://www.youtube.com/watch?v=pSto5YaNGUo&t=2060s)** Yeah. So, uh, thanks for listening in to our talk. Um, yeah, I hope we could show you some, uh, good insights on how we envision the future of agent building with the Agentic AI Engineer.

**[34:33](https://www.youtube.com/watch?v=pSto5YaNGUo&t=2073s)** Um, yeah, stop, uh, the debugging. Um, have agents do the tedious work and reach out to us if you have further questions and, uh, yeah, have a great, uh, conference.
