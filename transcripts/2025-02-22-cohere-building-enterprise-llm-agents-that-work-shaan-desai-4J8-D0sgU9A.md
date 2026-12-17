---
title: "Cohere: Building enterprise LLM agents that work (Shaan Desai)"
video_id: "4J8-D0sgU9A"
url: "https://www.youtube.com/watch?v=4J8-D0sgU9A"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "18:29"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2522
---

# Cohere: Building enterprise LLM agents that work (Shaan Desai)

[Watch on YouTube](https://www.youtube.com/watch?v=4J8-D0sgU9A) · uploaded 2025-02-22 · 18:29 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/4J8-D0sgU9A-building-enterprise-llm-agents-that-work))

## Transcript

**[00:02](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=2s)** Hello. My name is Shaan and I am a machine learning engineer here at Cohere. And today I'll be talking to you about building enterprise LLM agents that work.

**[00:16](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=16s)** So quick overview is that, uh, you know, we'll have an introduction. We'll discuss some of the frameworks and approaches that we're really excited about, and we'll also address some of the critical components around evaluation and failure mitigation for LLM agents.

**[00:31](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=31s)** And then ideally, hopefully bring all of these things together into a nice product overview.

**[00:38](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=38s)** So, you know, agents continue to be the most exciting application of generative AI today, with growing demand across a host of sectors, including customer support assistants, personal assistants, RAG agents, uh, as well as financial analyst agents.

**[00:57](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=57s)** However, any developer who's spent time building LLM agents knows that doing so in a scalable, safe and seamless way is actually a very difficult and challenging task.

**[01:12](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=72s)** You might ask, why is th- why is that so? Well, turns out there's a panacea of frameworks, tools, models, approaches, evaluation criteria to choose from and to effectively put together into one end-to-end pipeline.

**[01:30](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=90s)** So we really hope in this talk we can go through the critical decision-making process in setting up enterprise agents, really touching on the insights and key learnings we've had in building these agents.

**[01:43](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=103s)** From addressing the frameworks we love to discussing single versus multi-agent strategies, as well as addressing some of the critical components that are less discussed around evaluating LLM agents.

**[01:59](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=119s)** So let's start with frameworks. Now, over the past few years, there have been an increasing number of frameworks that have come into the market

**[02:11](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=131s)** from, uh, components such as AutoGen, CrewAI, as well as LangChain. Now, they all have, uh, their own, uh, benefits and disadvantages depending on a given use case.

**[02:26](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=146s)** But our core learning in the past year has really been to focus on three critical components, and those are observability, right? Is it easy to debug and fix? The second is the setup cost.

**[02:42](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=162s)** You know, how quickly can you iterate, uh, and resolve an issue, as well as build and piece together the entire, uh, agent you're interested in building? And then of course, lastly is support.

**[02:55](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=175s)** You know, is the framework well documented? Does it support various models and tools and functionalities? So we've often viewed these frameworks under these three criteria,

**[03:10](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=190s)** and generally, we tie these three criteria to a given use case. And more concretely, what this might look like is building large scale enterprise agents often requires high levels of ob-observability for which we would really recommend going native or building with LangGraph.

**[03:32](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=212s)** Now, of course, the space of frameworks is a continuously evolving, uh, landscape, and so this is a recommendation at this point in time. But we obviously expect this to change, uh, as frameworks continue their support to improve observability and ease of use.

**[03:52](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=232s)** And you know, in the same vein, what we recommend for quick tests and proof of concepts is frameworks like CrewAI and AutoGen. Uh, the reason for this is that there's generally a low setup lift, uh, with low code, um, to get things working out of the box.

**[04:09](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=249s)** And of course they're easy to leverage, um, pre-existing or pre-built agents and tools and orchestrate them all together in a multi-agent setting. So these are our immediate recommendations. Of course, here at Cohere, we are continuously improving our integration support for these various frameworks and we hope to s-- and, you know, continue doing this support and watching this

**[04:32](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=272s)** space evolve. Um, and in part, what we're particularly excited about is seeing a sliding scale spectrum

**[04:43](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=283s)** across these various frameworks for different use cases. Um, okay. Now once you decide on which framework you want to use, of course you need to decide on the approach or the strategy that you plan to use this framework in, right?

**[05:00](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=300s)** Do you plan to use single agent? Do you plan to use multi-agent? Will you have human-in-the-loop feedback? Our core recommendation, and this is insights that have come from a number of use cases, is always start simple.

**[05:15](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=315s)** A single LLM with a handful of tools can often go a long way. But more importantly, being very, um, diligent about the tool specifications really helps uplift performance.

**[05:32](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=332s)** So what we found is, uh, you know, we worked with one of-- one client and one of their asks was, "Hey, we've got a long list of APIs, and these API specifications could take in up to ten to fifteen different parameters.

**[05:51](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=351s)** And could you get a model to successfully, uh, run tool calls, uh, for these tasks?" And what we have really found is to achieve the performance gains that they were trying to achieve We needed to really simplify the entire approach.

**[06:10](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=370s)** We need clear descriptions with very sharp examples on how to call the tool, as well as providing and simplifying the input type. So converting complex nested dictionaries into list, str, or float types.

**[06:27](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=387s)** Now, in addition to these learnings, we've also found that providing a clear instruction list, ah, which is short, pithy, and to the point, goes a much longer way than providing a long set of instructions that can actually provide confusion to the model and induce potential, uh, hallucinations.

**[06:49](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=409s)** Um, furthermore, we found that long streams of chat history, in other words, back and forth conversations between the user and chatbot that go over twenty turns, for example, can induce certain hallucinations.

**[07:07](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=427s)** And this is true across a whole host of models and frameworks. Uh, to handle that particular problem, we really recommend caching. Essentially, caching that history and retrieving it whenever it is particularly relevant to a new user query can actually help your LLM agent, uh, achieve better performance through time.

**[07:29](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=449s)** And we'll get to what we mean by performance in some later slides. Now,

**[07:36](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=456s)** indeed, there are frameworks such as AutoGen that support multi-agent style orchestration. And so, you know, in, in multi-agent-- obviously in the multi-agent setting, it's a collection of simple agents tied together, and they have a routing model that decides which sub-agent to go to and retrieve information from.

**[07:58](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=478s)** There's been a growing interest in the industry to build multi-agents that are very robust and versatile. Of course, this requires a good routing model, good reasoning model, and of course, sub-agents that are well constrained.

**[08:14](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=494s)** And so what we've learned for the router is that it should really contain a list of tools with clear descriptions. That always holds. But it should also contain a sharp set of routing instructions that can encompass potential edge cases, right?

**[08:30](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=510s)** So if you're trying to route information from the router to a sub-agent and then back to another agent, providing that type of clarity and, and instruction to the model can really help it decide what it should do at each stage, rather than it autonomously and continuously trying to attempt things that may not be, uh, the most optimal

**[08:53](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=533s)** path to getting to the final answer. Of course, we also recommend that for sub-agents, they should be constrained to performing independent tasks with a small set of tools to return the final answer, right?

**[09:07](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=547s)** Each sub-agent should be decomposed into a specific task that it should handle. Um, so those are key insights we've had from building both simple and multi-agents in, uh, the enterprise setting.

**[09:21](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=561s)** And now the most important bit, right? Uh, we've glossed over the fact that agents can act quite autonomously to achieve final results. But we do think safety is paramount to any scalable real-world application, right?

**[09:38](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=578s)** Uh, and so-- and here are some examples. If we decide to use, um, if we decide to use a, um, Gmail agent, for example, we may want to request permission prior to sending emails, right?

**[09:53](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=593s)** We might want the user to get a, a pop-up that says, "Hey, are you okay with me sending this email?" Right? We don't want random emails to be sent, and this might be true in the HR support bot setting, as well as in the financial analysis agent setting.

**[10:10](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=610s)** What we've learned essentially is that incorporating human-in-the-loop is thus, like, really critical for business applications. And what's really nice about it is that you can codify a set of rules under which human-in-the-loop is triggered, right?

**[10:24](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=624s)** So under various criteria, we can force human-in-the-loop to be triggered, and typically this can happen before or right pri-- like right before a tool is called. But it could also happen right after a tool call is made, uh, especially if the execution output, for example, may contain various parts of information that you may not want to process

**[10:47](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=647s)** completely. Okay, great. So we've addressed frameworks, we've addressed various approaches we've explored and the insights we've gained. Now, importantly, we need to discuss evaluation.

**[11:02](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=662s)** How are we going to assess the performance of the agent, uh, that we've built? So, you know, what really makes a successful agent is a lot of things, right?

**[11:16](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=676s)** It's a lot of moving pieces that need to come together for it to be successful. Essentially, the model needs to make, uh, the, the right tool call at the right time.

**[11:26](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=686s)** Uh, the model needs to be able to essentially receive executed tool results and reason on top of it, and it needs to make tool calls very succinctly and accurately, passing the right input parameters, and it needs to have the ability to course correct even when things are going wrong, right?

**[11:43](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=703s)** So what's quite interesting here is for the final product or the end user, the only thing that particularly matters to them is the final product or the final answer they get from the agent.

**[11:55](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=715s)** But what does-- what matters most to, I think, developers as they're debugging and understanding how the LLM is making decisions, is not just the final output, but all the intermediate stages that go into getting to the final answer.

**[12:11](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=731s)** And so we have an example here where, for example, a user may ask a model to, uh, you know, uh, provide information about weather in New York City on February fifth.

**[12:24](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=744s)** Ideally, the model should decide to, you know, use a specific tool, pass in the right parameters, um, get a returned, uh, set of results from those tools and reason over the returned response to provide a final output, which is, you know, New York City will be mostly sunny, et cetera.

**[12:45](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=765s)** Now, as you can see, there are a number of intermediate stages that take place to get to the final response. And typically, what we do here at Cohere is we build a golden set of ground truth, uh, user queries, expected function calls, expected parameter inputs, expected outputs, as well as expected final

**[13:09](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=789s)** response. The nice thing about doing this and building this evaluation set is that we can run this large corpus of evaluations through our agentic framework and assess any critical points of failure or where we think the model may be going wrong.

**[13:26](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=806s)** And this makes debugging particularly easy from an evaluation standpoint.

**[13:32](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=812s)** Now, you might be asking why I've mentioned debugging and observability as very important. Well, it turns out that autonomous LLM agents do indeed have a tendency to fail, as most developers know.

**[13:47](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=827s)** And so we, we at Cohere are continuously exploring various failure mitigation strategies, right? And what we've really come and-- come down to is this, this table of insights. It's really short and simple, but it's essentially that if you're dealing with failures, uh, um, at, at a low severity or a low failure rate, what we found is actually

**[14:10](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=850s)** prompt engineering can go a really long way to im-- essentially just improving the quality of the tool API specs or the tool inputs can really help uplift the final, uh, mile, uh, on performance gaps.

**[14:25](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=865s)** However, if you do see a tool type failure or model hallucinating on specific, uh, task, uh, in the tw-- ten to twenty percent range, what we've really found is actually building a targeted annotation data set is really useful, uh, for closing the gap.

**[14:43](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=883s)** And lastly, and you know, perhaps most critically is if you are seeing a high failure rate, particularly if an API is very difficult to call or API names are very similar and you need to disambiguate between them, actually building a larger corpus using synthetic data and fine-tuning is the strategy that we employ here at Cohere.

**[15:07](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=907s)** So I've talked to you about frameworks, approaches, uh, value-- v-various, uh, evaluation criteria, and failure mitigation strategies. Uh, and what's quite nice here is that at Cohere, we're constantly working on developing and improving these various criteria.

**[15:26](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=926s)** And one way in which we do this is we are continuously improving the base model performance at tool calling. And as you can see here, we're particularly performant on, uh, BFCL V3, which is a standard evaluation criteria for single and multi-hop tool calling.

**[15:44](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=944s)** Um, and it's a really highly performant seven B model as there is a continued interest for really lightweight tool calling models. In addition to this, we're also codifying the whole host of insights.

**[15:58](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=958s)** So in essence, we're bringing together the learnings from the frameworks, approaches, and deployment-- deploying these models in the wild for agentic applications into a single product, a product we've termed North.

**[16:13](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=973s)** And essentially, it's a single container deployment that has access to RAG, has access to various vector DBs and search capacities, but also has connectivity to various applications of interest, including Gmail, Outlook, Drive, and Slack, to name a few.

**[16:33](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=993s)** So you can think of North as a one-stop shop for using and b- and building, uh, agentic applications as a single package.

**[16:46](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=1006s)** So I even have a demo for you here from, uh, North, uh, and this is it in motion. Essentially, it's connected to Gmail, Slack, Salesforce, uh, and G Drive.

**[17:03](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=1023s)** Question is asked about, uh, opportunities at Salesforce. The model invokes reasoning, uh, chains of thought. Essentially, uh, is able to pull the relevant document of interest, um, and essentially provide a, a breakdown of both the reasoning chain, the tools that were called, and the tool outputs, which is pretty nice

**[17:28](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=1048s)** if you're hoping to debug and assess, uh, what the model is doing under the hood. Um, you can also then retrieve information from recent convers-conversations. Um, and ins-- essentially this would pull, again, both from Salesforce, uh, calls using a SQL-like style query, um, and you can also update, um, specific, uh, tool calling

**[17:53](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=1073s)** capacities. For example, you could ask the model to correct which tool call was used, and [clears throat] ideally, what the model does is it updates its reasoning, and the package decides to then eventually use Gmail and return the relevant information.

**[18:11](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=1091s)** So I hope this is an insightful, uh, talk, and hopefully, you've taken away some learnings about deploying enterprise LLM agents, uh, that we found particularly useful and have packaged into North.

**[18:27](https://www.youtube.com/watch?v=4J8-D0sgU9A&t=1107s)** Thank you.
