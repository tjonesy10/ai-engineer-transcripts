---
title: "Effective agent design patterns in production — Laurie Voss, LlamaIndex"
video_id: "72XxWkd8Jrk"
url: "https://www.youtube.com/watch?v=72XxWkd8Jrk"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "15:38"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2931
---

# Effective agent design patterns in production — Laurie Voss, LlamaIndex

[Watch on YouTube](https://www.youtube.com/watch?v=72XxWkd8Jrk) · uploaded 2025-06-27 · 15:38 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/72XxWkd8Jrk-effective-agent-design-patterns-in-production))

## Transcript

**[00:00](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=0s)** [on hold music] Uh, hi, everybody.

**[00:16](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=16s)** Uh, you probably met me this morning, uh, when I greeted you all to the conference. My name is Laurie. I'm VP of Dev Relations at LlamaIndex. Uh, today I'm gonna be talking about LlamaIndex and what it is, uh, very briefly because I've only got 15 minutes.

**[00:29](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=29s)** Uh, and then we're gonna talk about agents and how they are built, plus a very, very brief refresher on RAG, uh, and why it's necessary for agents. Then we're gonna look at some high-level, uh, design patterns that improve the performance of your agent, and we won't have time to build-- to dive into how to build an n-

**[00:46](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=46s)** an agent as well as a multi-agent system because we've only got 15 minutes. So let's go fast. So what is LlamaIndex? We are a bunch of things. Start with the most obvious.

**[00:54](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=54s)** We are a framework in Python and TypeScript for, uh, building generative AI applications. We are particularly good at building agents. We also have a service called LlamaParse. LlamaParse, uh, will parse complicated document formats for you.

**[01:07](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=67s)** So PDFs, Word, PowerPoints, those sorts of things. These are crucial to, uh, building an effective agent, uh, is being able to parse your unstructured data in an effective way.

**[01:18](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=78s)** And LlamaParse will ev- uh, demonstrably improve the quality of the agents you build by making the data easier for an LLM to understand than if you just try and, uh, feed these things in through an open source parser or something like that.

**[01:31](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=91s)** Uh, we also have an enterprise service called LlamaParse. Sorry, LlamaCloud. Uh, if what you wanna do is stuff documents into one end and get a retrieval endpoint out of the other, uh, then that is the service for you.

**[01:43](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=103s)** Uh, unlike the rest of LlamaIndex, it costs money. It is available as a SaaS at cloud.llamaindex.ai, or you can get it deployed, uh, onto your own private cloud. Uh, we also have a website called LlamaHub, uh, which is a huge registry of open source software, uh, that plugs into the framework that integrates with everything.

**[02:01](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=121s)** So if you need to get your data out of Notion or out of Slack or out of any database in the world, that is where you find the adapters.

**[02:08](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=128s)** If you wanna store your data in any vector database that exists, the adapters exist for that. And we also integrate with every LLM that exists. So, uh, 400 different models over 80 different LLM providers, uh, including local ones like Llama 3.

**[02:23](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=143s)** Um, oh, and it also has pre-built agent tools. So if you are building an agent, you can just plug in an existing agent tool without having to build one yourself.

**[02:32](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=152s)** Uh, why should you use LlamaIndex? Because we will help you go faster. That is the base promise of a framework generally. Uh, you have actual business and technology problems to solve, and you have limited time.

**[02:44](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=164s)** A framework is gonna help you, uh, get past those with, uh, by skipping the boilerplate, getting best practices for free, uh, and getting to production faster in general.

**[02:55](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=175s)** Uh, what can you build in LlamaIndex? Well, anything obviously, but there's two things that we are particularly good at. One is Retrieval-augmented generation, uh, and the other one is agents.

**[03:04](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=184s)** Uh, both of which you are, uh, probably familiar with already from, uh, just being at this conference because we won't shut up about agents at this conference. Uh, it's worth covering why you would want to build those things, though.

**[03:18](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=198s)** Uh, so what is an agent? An agent is, uh, a dramatically overused term in the industry. Just about everything is an agent in 2025. Uh, but what I mean when I say an agent is it is a bit of semi-autonomous software that can use tools to achieve a goal without you having to explicitly specify what steps it's

**[03:35](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=215s)** gonna take to achieve that goal. Uh, and the tools can do anything, which is great. They can take-- retrieve information, or they can take action. Uh, agents are a dramatic departure from traditional programming.

**[03:47](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=227s)** Uh, LLMs are given decision-making power to decide what tools to use and stuff like that. That makes them extremely flexible and powerful. So the time to build an agent is when that flexibility, that, uh, ability to deal with the unexpected or the unknown, uh, is gonna come in useful.

**[04:04](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=244s)** And when that's really useful is when you have a bu- a bunch of unstructured data. Uh, LLMs are extremely good at handling messy inputs, and the world is full of messy inputs, so there's a whole lot of applications for LLMs.

**[04:16](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=256s)** Um, in general, I regard a good agent use case as any situation where an LLM is required to turn a large body of text into a smaller body of text.

**[04:25](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=265s)** I think that is a key principle of agent design and LLM use in general, is that they are not good at taking a small prompt and turning it into a big body of text.

**[04:33](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=273s)** They are very good at summarizing stuff down. So interpreting a contract, processing an invoice, uh, applying regulations, summarizing documents, uh, a thing where you need to turn text into less text.

**[04:45](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=285s)** So a calendar event, a decision, a report, an answer to a question, those are good applications for LLMs and good applications for agents. The most obvious application of LLMs is a chat interface where you give it questions and it answers.

**[04:58](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=298s)** I encourage you to think beyond the chatbot. Uh, chatbots are a very 2023 way, way of using an LLM. Uh, we believe a much greater addressable surface is if you integrate them into existing software.

**[05:12](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=312s)** So you use the LLM's capability to handle messy inputs, to handle unstructured data, and turn it into structured data that it can then fee-- make decisions about and feed into your regular software.

**[05:24](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=324s)** That is a really productive and powerful set of use cases, uh, and we think it's much bigger than the market for chatbots. Um, I've talked a lot about unstructured data.

**[05:36](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=336s)** The reason I talk about it is because that is where LLMs become really useful. Um, unless you are building something extremely generic, uh, you are not going to be able to get anything useful out of an LLM by just asking it questions.

**[05:49](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=349s)** You're going to have to give it contextual data relevant to your company, to your domain, to whatever problem set it is that you are working on. Uh, so you have to feed the LLM your data, and the problem is that you have tons of data, and this is the use case for RAG.

**[06:03](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=363s)** Uh-

**[06:05](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=365s)** You take all of your data, you embed it, which is turning it into vectors that you can search for in a vector search, uh, and the-- you can then take your query, take your questions about your data, uh, and turn-- embed them in this-- into the same vector database, and they will end up mathematically nearby in vector

**[06:24](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=384s)** space to the context that you fed in that is relevant. So instead of having to take all of your data and feed it to the LLM every single time, which would be tremendously slow and tremendously expensive, you can just feed in the most relevant context out of your data corpus, uh, and, uh, answer questions about that.

**[06:43](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=403s)** Um, this is why RAG will never die. People keep talking about like larger and larger contexts and, you know, more and more powerful models. Uh, it's always going to be cheaper and faster to send less data that the LLM has to think about less.

**[06:56](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=416s)** It's always going to be, uh-- You're always going to get at more answers, better answers if the context that you have given your LLM is, uh, more specific. Uh, so agents can use RAG as one of their tools, but also, uh,

**[07:12](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=432s)** um, agents-- So agents need RAG, uh, but RAG also needs agents. RAG by itself, naive top K RAG, where you just, you know, throw in a query and retrieve the, uh, retrieve the most relevant context and feed that to the LLM, that's not going to work very well for a variety of situations.

**[07:29](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=449s)** But what we've found through lots of production use cases is that layering an agent on top of your RAG, uh, will produce significantly higher quality results, um, and they're capable of doing things that RAG just can't do.

**[07:44](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=464s)** RAG is a simple question and answer, uh, robot, whereas an agent can do stuff like introspection. Like, could this complicated question be answered more easily if it were a series of simpler questions?

**[07:55](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=475s)** Uh, do I need to try extracting that data again because the data that I got out is nonsense? Did I just give a sensible answer to th- your question, or should I try again?

**[08:03](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=483s)** That is something that an agent can do. It can look at its own responses and improve itself, which RAG by itself obviously doesn't do. Uh, so agents improve the performance of RAG, both in terms of speed, uh, and crucially in accuracy.

**[08:18](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=498s)** Um, in December of last year, Anthropic did an excellent post about how to build agents, uh, in which they codified, uh, some design patterns about how to build an effective agent that we immediately recognized, uh, from our own work, uh, building agents.

**[08:33](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=513s)** So I'm going to go through them very quickly, and given the amount of time I have, that's probably all I'm gonna be able to cover. Um, they are chaining, routing, parallelization, orchestrator workers, and evaluator optimizers.

**[08:47](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=527s)** Um, the first and most obvious is the chain. Uh, you can use an LLM to do some work, and you pass the output of that to another LLM, and you pass the output of that to another LLM.

**[08:55](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=535s)** Uh, it is trivial to build, uh, especially in LlamaIndex. Uh, this is what, uh, a chain looks like in LlamaIndex. We use, uh, an abstraction called workflows, uh, where you define regular Python functions that do whatever you need them to do, uh, and you use event annotations, uh, to define how you-- Sorry, you use type annotations to

**[09:15](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=555s)** define how events pass from step to step within a workflow. Uh, it is a very simple and flexible pattern, uh, that our users like a lot. Um,

**[09:26](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=566s)** so LlamaIndex workflows have a built-in visualizer, the output of which you can see here. Uh, this is obviously a chain. Um,

**[09:34](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=574s)** there is much, much more to LLM applications than a chain though, despite, uh, what the names of some other frameworks might indicate. Um, the next pattern Anthropic called out is routing.

**[09:44](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=584s)** Uh, in this one, you create several LLM-based tools, uh, to solve a problem, uh, in different ways or to solve different types of problems, and you give the LLM decision-making power to say which of these tools should I call?

**[09:57](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=597s)** Which of these different LLM paths should I follow? Uh, again, not that complicated a con-- uh, concept and simple to build, uh, in LlamaIndex. I'm gonna sh-- uh, spare you the code this time.

**[10:07](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=607s)** You can do it using w-- uh, branches. You can just decide that you're going to split off into your own chain, uh, and do a series of, uh, do another series of work, uh, based on the or-original decision made by the LLM.

**[10:21](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=621s)** Um, the next pattern is parallelization, which is where things begin to get interesting. Uh, Anthropic defines this as running several LLMs in parallel and then aggregating their results. Uh, and they define parallelization as having two flavors.

**[10:34](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=634s)** Uh, the first is sectioning. Um, this is where you take the same input, and you act on it in completely different ways. The, uh, sort of canonical use case of this is guardrails.

**[10:44](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=644s)** So the user has a query or a piece of input that they want processed, uh, and you use one of your tracks to actually process the data or to answer the query, and you use the second one of your tracks to query, is this an illegal request?

**[10:58](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=658s)** Is this against my rules? Is this-- Those two ques- those two questions are related, but they can be answered in parallel, and you can use your guardrails to cut off the answer, uh, from your processing if it turns out to be, uh, you know, illegal or otherwise undesirable.

**[11:13](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=673s)** Um, the other par-- flavor lo-- flavor of parallelization is voting. This is where you take exactly the same query, and you give it to, uh, three different, uh, three different tracks.

**[11:24](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=684s)** The tracks can be literally exactly the same LLM because they are non-deterministic, so it might not give the same answer every time. Or you could give it to multiple different LLMs which have different capabilities and different specialties, and then you take the answers, and you allow them-- and you see if, uh, the tracks came to the same

**[11:39](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=699s)** answer. You can take a majority vote. You can take a unanimous vote. And what this does is it allows you to, uh, limit the amount of, uh, uh, hallucination that is happening.

**[11:51](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=711s)** Uh, it's a great way of reducing hallucination because if, you know, three different LLMs come to the same conclusion, then it's probably not the LLM just making stuff up because LLMs hallucinate, but they hallucinate in different ways, so they seldom ha-hallucinate to the same answer.

**[12:06](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=726s)** Uh, whichever flavor you use, it's implemented the same way, uh, using concurrency. Um, we-- uh, uh, L- LlamaIndex workflows allow you to emit multiple events simultaneously, uh, and then collect those events, uh, at the other end, so you can do s- you can do work concurrently.

**[12:24](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=744s)** Uh, and, uh, yeah. And it-- I think the visualization here is particularly pretty. Um, the next pattern is orchestrator workers. Uh, you can use an LLM to look at a complex task, like a multi-part question, uh, and split it into several simpler questions and ask each of those questions in parallel.

**[12:43](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=763s)** So this is how deep research works, basically. Uh, it takes a very complicated question and it says, "I'm going to, I'm going to look at all of the possible questions that could come from this deep question, and I'm going to answer them all at the same time, and then I'm going to aggregate all of the answers that

**[12:57](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=777s)** I've got and turn them into one single coherent answer." This is a very powerful pattern that is, uh, doing a lot of good in the world right now. Uh,

**[13:08](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=788s)** this is also implemented using parallelization. Um, and the final pattern that Anthropic called out is the evaluator optimizer, which is also called self-reflection. Uh, in this pattern, you use the LLM to decide whether or not the LLM has done a good job.

**[13:22](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=802s)** So, uh, you take your output, you feed it to an LLM, and you say, "Here was the original question," or, "Here was the original input and the goal that I had.

**[13:30](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=810s)** Have you actually reached the goal that I had?" Uh, and if not, you can get the LLM to generate feedback and send it back, uh, to the original first step and say, "Okay, you almost got the answer, but you hallucinated something," or, uh, "You missed a part of the question," or, you know, something like that.

**[13:46](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=826s)** Um, this is again easy to do in LlamaIndex. In workflows, you just create a loop, uh, and you can send yourself back to this step one. Um,

**[13:56](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=836s)** and the real power here is obviously combining all of these patterns. You can create arbitrarily complex workflows, uh, to handle any combination of circumstances. Um, right near the beginning, uh, when I was defining an agent-- I have sixty seconds left, so I'm just gonna go through to the syntax super quick.

**[14:12](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=852s)** Uh, I said it was-- that agents are defined by their ability to use tools. In LlamaIndex, this is what a tool definition looks like. It is just a Python function that you have wrapped, uh, in a step wrapper.

**[14:23](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=863s)** Um, and the way that you use your tool function is you just give it to an agent, and the agent will figure out that it is a tool function and start using it.

**[14:33](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=873s)** Uh, this allows you to create workflows that are multi-agent systems. I do not have time to, uh, explain how multi-agent systems work for, uh, this, but this is how you create a multi-agent system in, in LlamaIndex.

**[14:47](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=887s)** Uh, you create, uh, a FunctionAgent which gets-- takes a system prompt, it takes an LLM, uh, and it takes, uh, a set of tools, and you can feed, uh, an array of agents into a multi-agent system, which then just sort of figures it out by itself, passing control back from one agent to another.

**[15:05](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=905s)** Uh, this is technically one line of code, and we're pretty proud of it. Uh,

**[15:10](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=910s)** and that is about it. Um, if you want a full agent workflow and workflows tutorial, this was the simplest possible one. The-- It is available, uh, at that. This little-- this notebook will teach you how to build a deep research of your own.

**[15:23](https://www.youtube.com/watch?v=72XxWkd8Jrk&t=923s)** Uh, and with that, I am pretty much out of time. If I-- if you have any questions, I will be outside in the hallway. Thank you very much. [clapping] [outro jingle]
