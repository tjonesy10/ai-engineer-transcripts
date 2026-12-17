---
title: "Building Multimodal AI Agents From Scratch — Apoorva Joshi, MongoDB"
video_id: "640KMYtxCeI"
url: "https://www.youtube.com/watch?v=640KMYtxCeI"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "36:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 6196
---

# Building Multimodal AI Agents From Scratch — Apoorva Joshi, MongoDB

[Watch on YouTube](https://www.youtube.com/watch?v=640KMYtxCeI) · uploaded 2025-06-27 · 36:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/640KMYtxCeI-building-multimodal-ai-agents-from-scratch))

## Transcript

**[00:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=0s)** [upbeat music] Hi, everyone.

**[00:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=16s)** Um, thanks for taking the time to be here today. Um, welcome to this workshop where you will learn about agents, multimodality, and hopefully get to build... Not hopefully, you will build, uh, a multimodal agent of your own from scratch.

**[00:32](https://www.youtube.com/watch?v=640KMYtxCeI&t=32s)** Uh, whose first workshop of the day? How many? Show of hands. Okay, first workshop. How many people already been in a workshop? Oh, wow. Like really proactive, overachieving crowd.

**[00:44](https://www.youtube.com/watch?v=640KMYtxCeI&t=44s)** Great to see that. All right. Um, with that, here's a little bit about me. I'm Apoorva. Uh, I'll be your lead instructor for today. I'm also joined by, um, my awesome team here.

**[00:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=57s)** We have Richmond. He's waving at you. There's Rafa back there. He's waving at you as well. There's Thibaut, and we have Mikiko. Um, but yeah, g- here's a bit about me.

**[01:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=69s)** Uh, I'm Apoorva. I'm currently an AI-focused developer advocate at MongoDB, which means I spend a lot of my time building, uh, workshops like this one for AI developers like you, uh, to help them build AI applications of their own.

**[01:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=84s)** Uh, prior to this role, I spent about six years working as, uh, a data scientist in the cybersecurity space. And outside of work, I like to read a lot.

**[01:33](https://www.youtube.com/watch?v=640KMYtxCeI&t=93s)** I try to yoga pretty regularly, or used to try to till I, uh, [laughs] busted my knee a while ago. Uh, and I'm always on a mission to, um, visit as many local coffee shops as I can in whichever city I'm in.

**[01:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=106s)** So this is what the next hour and twenty minutes is going to look like. Uh, we'll be going over key concepts of AI agents, discuss what multimodality is, and finally, we are gonna put the two together and build a multimodal AI agent from scratch using good old Python.

**[02:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=124s)** And since this is a relatively short workshop session, um, this is what you can expect. Uh, we are going to focus on getting concepts down, um, and we'll see what we have time for.

**[02:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=135s)** Based on my practice sessions, uh, I believe you get about fifty-five minutes to an hour to actually take your time to write code or just, like,

**[02:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=146s)** get a really good understanding of how, uh, multimodal agents work in code. So just wanted to, uh, set that expectation there.

**[02:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=155s)** And with that, let's get started. So let's first answer two questions. What are AI agents, and why do we need them? But even before I get into that, uh, how many of you already have some experience with AI agents?

**[02:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=170s)** Okay, there's some of you. Hopefully, there'll be something new for you, uh, at this workshop. And for those of you who are new to the concept, there's a lot of stuff coming your way.

**[02:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=179s)** So, uh, apologies for that, or not. Okay, so here's my definition of an AI agent. Um, I like to define an AI agent as a system that uses a large language model, I'll be referring to this as an LLM, uh, to reason through a problem, create a plan to solve, uh, the problem, and execute and iterate on

**[03:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=201s)** the plan with the help of a set of tools.

**[03:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=205s)** So in the past two years or so, uh, we have seen three main paradigms for interacting with LLMs. There's simple prompting, RAG, and agents. So let's briefly, uh, talk about each of these because this will help us build an intuition for, uh, when you want to use an AI agent versus something else.

**[03:44](https://www.youtube.com/watch?v=640KMYtxCeI&t=224s)** So with simple prompting, you're simply asking, uh, the LLM questions and expecting the LLM to rely on its pre-trained, or as we call it, parametric knowledge, uh, to answer these questions.

**[03:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=235s)** So this means the LLM cannot answer questions, um, if the information required to answer them is not present in its pre-trained knowledge. It cannot really handle complex queries, and it cannot provide personalized responses or even refine its responses.

**[04:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=252s)** With RAG, uh, how many of you have built a RAG application? Okay, some of you. So, you know, with RAG, you take this up a notch. You augment the LLM's knowledge with information from external data sources.

**[04:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=265s)** And as you can imagine, this solves some problems where you can now be, uh, reasonably certain that the LLM has, uh, the information required to, uh, answer user questions and also incorporate some basic light personalization if it's given access to the right sources of information.

**[04:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=283s)** But this still doesn't equip the LLM with the ability to handle, uh, complex, uh, multi-step tasks or to self-refine its responses, but that's okay because not all tasks might require this capability.

**[04:58](https://www.youtube.com/watch?v=640KMYtxCeI&t=298s)** And finally, uh, 2025 is the year of agents. So if you need-- uh, if you have complex multi-step tasks or need, uh, deep personalization, any sort of adaptive learning in your applications, then you'd want to use AI agents.

**[05:13](https://www.youtube.com/watch?v=640KMYtxCeI&t=313s)** So with AI agents, what we've done is given LLM the agency to determine the sequence of steps required to, uh, complete a particular task. And they do this by taking actions with the help of tools that you provide them and reasoning through the result-results of these tool executions and also its past interactions, um, to inform what to

**[05:36](https://www.youtube.com/watch?v=640KMYtxCeI&t=336s)** do next. And this is what makes agents extremely flexible and capable of handling a wide variety of complex tasks. But the... Yeah. Sorry, will you share these, uh, the presentation?

**[05:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=347s)** Yes, it will be shared. The you- uh, recordings will be up on YouTube as well. So yeah. Uh, the one thing to note here, though, is that agents come with, uh, higher cost and latency.

**[05:58](https://www.youtube.com/watch?v=640KMYtxCeI&t=358s)** After all, you're expecting LLMs to do all the heavy lifting of, uh, thinking through the problem, coming up with a plan of action, uh, executing, um, the actions, rectifying its responses.

**[06:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=369s)** So my word of caution here is only use agents if you need to. Don't complicate whatever it is you're trying to build. But we are building an AI agent today, so for today, let's just throw an agent at the problem, a simple problem.

**[06:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=384s)** Okay. So to summarize, use agents for complex tasks that don't have a structured workflow, or where the series of steps required to solve the problem is hard to predict, or tasks that have a high latency tolerance, as I was just mentioning, or for tasks where it's acceptable for, uh, your application or system to return non-deterministic outputs, which

**[06:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=407s)** means, um, the same, uh, result is not guaranteed for the same out- inputs. And this is true for any application that uses LLMs, but this effect is especially amplified, uh, in agentic workflows.

**[07:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=420s)** And finally, tasks that might benefit from any sort of personalization or adaptive behavior over a long period of time, all of these are fair game for AI agents.

**[07:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=432s)** Now let's talk about the different components of AI agents, just to get a better understanding of, uh, how these systems work.

**[07:22](https://www.youtube.com/watch?v=640KMYtxCeI&t=442s)** So an agent typically has four main components. There's perception, which is how, uh, agents gather information about their environment. Planning and reasoning, which helps, um, the agent reason through a problem and come up with a plan to solve it.

**[07:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=458s)** Then there's tools, which are external interfaces that help the agent act upon and solve a problem.

**[07:45](https://www.youtube.com/watch?v=640KMYtxCeI&t=465s)** And memory, which helps agents learn from past interactions. And if you are passionate about memory, we have Richmond, who knows a lot about this topic, so definitely, uh, catch him, um, after or during the presentation.

**[08:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=480s)** So all of this sounds a bit like a human, doesn't it? But that's the whole goal of agents. The goal with, uh, LLM-based agents is to give, uh, these systems the autonomy to carry out complex tasks, much like we humans do.

**[08:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=492s)** So it's not a surprise that the components kind of resemble how we, um, think through problems and go about the world.

**[08:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=501s)** So let's dive a bit deeper into each of these components.

**[08:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=505s)** Let's talk about perception first. So perception, as I said, is the mechanism by which agents gather information about their environment. And this happens via some form of inputs, whether it's, uh, a user like you interacting with the agent or triggered by something else, like an email or a, a Slack message.

**[08:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=523s)** And text inputs have been the most common form of, uh, interacting with LLMs and agents so far. But over the past few months, we've seen, um, images, voice, video also being part of this, uh, perception mechanism for agents.

**[08:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=537s)** And in today's workshop, we'll be working with two of these, which is text and images.

**[09:03](https://www.youtube.com/watch?v=640KMYtxCeI&t=543s)** The next component we have is planning and reasoning.

**[09:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=547s)** And shocker, [chuckles] the component that helps, uh, agents plan and reason is LLMs. So given a user query, it's the LLM's job to determine how to go about, uh, solving the problem.

**[09:19](https://www.youtube.com/watch?v=640KMYtxCeI&t=559s)** But they can't do all of this on their own. They need some guidance, and the way to provide guidance, uh, at this point is to, um, prompt the LLM.

**[09:29](https://www.youtube.com/watch?v=640KMYtxCeI&t=569s)** And you can start simple by prompting the LLM to create a plan of action based on its initial understanding of the problem, and this is what we call planning without feedback, since the LLM doesn't really modify, uh, its initial plan of action based on information gathered from tool outcomes or its own reasoning traces.

**[09:48](https://www.youtube.com/watch?v=640KMYtxCeI&t=588s)** And a common design pattern for this kind of planning is chain of thought.

**[09:54](https://www.youtube.com/watch?v=640KMYtxCeI&t=594s)** And chain of thought is as simple as prompting the LLM to think through a problem step by step without, um, directly jumping to, uh, giving the user an answer.

**[10:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=604s)** And you can do this in two ways, uh, in a zero-shot manner, where you literally prompt the LLM, like, tell it, like, "Let's think step by step," or you can do this in a few shot manner, where you're providing examples of how the LLM should go about thinking through a problem, so that the next time you give

**[10:19](https://www.youtube.com/watch?v=640KMYtxCeI&t=619s)** it another problem, it'll, uh, use your examples to guide its reasoning process.

**[10:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=626s)** Then there's planning with feedback, where you can prompt the LLM to, uh, adjust and refine its, uh, initial plan based on new information, again, obtained from, uh, tool outcomes or based on its own, uh, previous reasoning.

**[10:40](https://www.youtube.com/watch?v=640KMYtxCeI&t=640s)** And a common design pattern that you will implement today is, uh, ReAct, which is short for reasoning and act. And what we do in this pattern is you prompt the LLM to generate

**[10:53](https://www.youtube.com/watch?v=640KMYtxCeI&t=653s)** verbal reasoning, uh, traces and also, uh, tell you the actions that it'll take to solve the task. And then after each action, we ask the LLM to make an observation based on, uh, the information that it gathered from that tool execution and think through that and plan what to do next.

**[11:10](https://www.youtube.com/watch?v=640KMYtxCeI&t=670s)** And this continues until the LLM determines that, "I have the final answer," and that's when it'll exit that execution loop and provide the answer to the user.

**[11:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=681s)** Then the next thing we have is tools. And tools are essentially interfaces for, uh, agents to interact with their external world in order to, uh, achieve their objectives. And these tools can range from simple APIs such as, I'm sure you've seen, uh, examples of weather and search APIs, to, uh, vector stores, to even specialized machine learning models.

**[11:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=706s)** And tools for LLMs are typically defined as functions. And most recent LLMs have been trained to identify... Uh, when a function should be called, and also the arguments for a function call.

**[11:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=717s)** But the one thing to note is, um, the LLM doesn't actually execute the function. This is something, uh, we will have to implement in our code.

**[12:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=727s)** And in addition to actually defining the function, uh, you typically also need to provide, uh, the LLM a function or tool schema. And this basically is just a JSON file, or with, um, MCP servers, you might have seen a different way of, uh, defining, uh, tools.

**[12:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=744s)** But essentially, you're providing, um, the name of the tool to call, a description of what the tool does, and the pa-parameters that the tool takes, and also their types and descriptions.

**[12:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=755s)** So, for example, I have a weather tool here, and in my tool schema, I'm saying, uh, the name of the tool, the description, I'm saying, uh, the input that it takes as a city, the type is string, and, uh, the description of that parameter.

**[12:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=770s)** And finally, uh, the last component is memory.

**[12:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=775s)** This component is what allows AI agents to store and recall past conversations, uh, and enables them to learn from these interactions. And memory, if you think of human memory, it's a pretty nebulous concept.

**[13:06](https://www.youtube.com/watch?v=640KMYtxCeI&t=786s)** There's so many different types of memory. If you ask a psychologist, they'll tell you, uh, all about that. But, uh, I'm not a psychologist, so [chuckles] uh, I think of it in pretty primitive terms.

**[13:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=796s)** Uh, I think of it in as two broad categories. Uh, one is short-term, which deals with storing and retrieving information from a single conversation, and then there's long-term, which deals with storing, updating, and retrieving information, um, ha- obtained over multiple conversations had with the agent over a longer period of time.

**[13:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=818s)** And this is really what, um, enables agents to personalize their responses over a long period of time. But in today's lab, we'll implement short-term memory for our multimodal agent.

**[13:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=830s)** And again, if you wanna learn more about this, uh, nebulous and extensive topic, then here's a talk that I gave a few months ago. Uh, so I'll leave this here for a few seconds, but if you wanna talk to someone live, then talk to me, Richmond, Mikiko, uh, anyone from our team.

**[14:11](https://www.youtube.com/watch?v=640KMYtxCeI&t=851s)** Moving on. Okay. So let's take an example and understand how, how all of these components work together, right? So the first thing that happens is a query comes into the agent here.

**[14:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=863s)** Uh, I'm asking this agent what's the weather in San Francisco today?

**[14:28](https://www.youtube.com/watch?v=640KMYtxCeI&t=868s)** The agent forwards the query to an LLM. So think of agent, uh, agents as a software application or system with different components, one of them being, uh, one or more LLMs.

**[14:41](https://www.youtube.com/watch?v=640KMYtxCeI&t=881s)** And the LLM, in this case, has access to a set of tools. In this case, it has access to a weather and search API and also its past interactions or memories.

**[14:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=890s)** So based on the tools it has access to, in this case, for this query, the LLM might, uh, decide that the weather API would be the most suitable to get information about this query, and it'll also parse out the arguments for this tool from the user query.

**[15:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=907s)** And like I mentioned, the-- your agent also needs to have code to actually execute the tools, so we have that in our agent. It's going to make a call to the weather API, uh, with the arguments extracted by the LLM, get a response back from the API, forward that to the LLM.

**[15:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=925s)** And at this point, the LLM has two options. It can either decide that it needs to-- needs more information and decide to call more tools, or it can be like, "I have the final answer.

**[15:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=935s)** Uh, I'm gonna generate that now." So in this case, it has the temperature in San Francisco, so it might be like, "I know the answer." It generates a natural language response, and that gets forwarded to, uh, the user.

**[15:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=947s)** So that's kind of the full flow of how, uh, a tool calling, simple tool calling agent works.

**[15:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=957s)** The other thing we need to talk about today, which is the more interesting part, uh, I believe, is multimodality b-because we are, after all, building a multimodal agent.

**[16:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=968s)** So what is multimodality? Multimodality in the context of machine learning or AI is the ability of machine learning models to process, understand, and at this point, uh, even generate different types of, uh, data, such as text, images, audio, video, et cetera.

**[16:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=986s)** And like I mentioned, in today's lab, we'll be working with two of these modalities, which is text and images.

**[16:33](https://www.youtube.com/watch?v=640KMYtxCeI&t=993s)** So here are some real-world examples of data that contains a combination of, uh, images and text, just to give you some inspiration for, uh, the kind of problems and domains you can apply your learnings from today too.

**[16:45](https://www.youtube.com/watch?v=640KMYtxCeI&t=1005s)** So there's graphs, tables, and then there's these types of data interweaved with text. So think of research papers, financial reports, any sort of organizational reporting, uh, which typically has, like, some graphs, analysis, and text, um, all combined together or healthcare documents.

**[17:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=1025s)** The list is virtually endless. There's a lot of, uh, a lot of real-world, um, data looks something like this.

**[17:13](https://www.youtube.com/watch?v=640KMYtxCeI&t=1033s)** So to make sense of this type of data, we currently have two classes of multimodal machine learning models. And the first type of models we see are multimodal embedding models.

**[17:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=1043s)** And the job of these models is essentially to take, uh, multiple types of data as input and generate embeddings for them so that all of these diverse data types can be searched and retrieved together using techniques like vector search, hybrid search, graph-based retrieval, whatever retrieval mechanism you want.

**[17:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=1063s)** And the other class of models is multimodal LLMs, which can, um, be... DeepSeek does that at this point, Claude, uh, OpenAI, um, like ChatGPT has a voice mode. So- The job of these LLMs is to take all of these different data types as input and also generate, uh, outputs in these different data formats.

**[18:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=1084s)** Now, if you give a multimodal LLM tools to search through multimodal data and use its reasoning capabilities to make sense of this information and to solve, uh, complex problems, what you have at your hands is a multimodal agent.

**[18:20](https://www.youtube.com/watch?v=640KMYtxCeI&t=1100s)** So let's build that. Enough talk. Let's actually talk about the agent that we are going to build today.

**[18:27](https://www.youtube.com/watch?v=640KMYtxCeI&t=1107s)** So we are gonna start with something simple. Uh, we are gonna,

**[18:31](https://www.youtube.com/watch?v=640KMYtxCeI&t=1111s)** um, remove as many abstractions as possible, uh, start with very simple objectives, uh, and build an agent from scratch. You get a really good understanding of what it really takes to, uh, build a multimodal agent in practice.

**[18:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=1126s)** So our agent has two simple objectives, the first one being answer questions about a large corpus of documents, and then also given a chart or diagram, help the user, uh, make sense of it by explaining and analyzing that, uh, figure.

**[19:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=1140s)** I do this all the time when I'm reading research papers. I'll just take a screenshot, pass it to Claude, and be like, "Explain that equation," especially with all those, like, mathematical symbols and whatnot.

**[19:10](https://www.youtube.com/watch?v=640KMYtxCeI&t=1150s)** Sounds pretty reasonable, easy. Not quite. There's a small catch, and the catch is we want to search our documents with mixed modalities. So in our case, our corpus is going to be, uh, documents that have text interleaved with things like images and tables.

**[19:30](https://www.youtube.com/watch?v=640KMYtxCeI&t=1170s)** And that complicates things because, uh, retrieving the right information from mixed modality documents is not a trivial problem.

**[19:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1179s)** The challenge lies in actually preparing the corpus of documents for search and retrieval. So typically, for text-based documents, if you've built a RAG application, you chunk up those documents, embed those chunks, and then, uh, retrieve relevant chunks to pass as context to an LLM.

**[19:54](https://www.youtube.com/watch?v=640KMYtxCeI&t=1194s)** But you can't really do this when you have images and tables in your documents. And one way to do this, there's so many tools out in the market. There's like LlamaParse, Unstructured, that use, uh, vision transformers or object recognition models to first identify and extract the different elements.

**[20:11](https://www.youtube.com/watch?v=640KMYtxCeI&t=1211s)** Like they'll extract text, images, tables separately. Then you chunk the text as usual, but you summarize the images and tables instead, and then basically convert everything to the text domain by, uh, creating embeddings of the text chunks and summaries using a text embedding model.

**[20:28](https://www.youtube.com/watch?v=640KMYtxCeI&t=1228s)** I know that's already a mouthful, but you'll see how to simplify this process using a new type of models. I'll just get to that in just a little bit.

**[20:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1238s)** Another technique similar to the previous one is that you still extract the text and non-text elements, you chunk the text, but instead of summarizing the images and tables, you would embed all of these, like the text chunks, images, and tables using a multimodal embedding model because, uh, it has the capacity to, um, understand and embed all of

**[20:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=1259s)** these different data types. I already see some, some of you losing me because these, uh, pro-data processing pipelines are pretty complex, and they ha- they come with their own limitations, right?

**[21:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=1272s)** They sound promising, but they have, um, mainly these two limitations. So the first one is that they face the same drawbacks, uh, that you see with chunking. So to me, the biggest problem with chunking is, uh, the loss of context at the chunk boundaries, which is why techniques like parent document retrieval, metadata pre-filtering are becoming popular, where

**[21:31](https://www.youtube.com/watch?v=640KMYtxCeI&t=1291s)** you add back context that was lost during chunking at either retrieval or generation time. Also notice how complex these, uh, processing pipelines were, right? You need an object recognition model, uh, to extract the elements.

**[21:46](https://www.youtube.com/watch?v=640KMYtxCeI&t=1306s)** Another, potentially another LLM call to, um, actually summarize these elements in addition to chunking and embedding, which is already one too many steps.

**[21:57](https://www.youtube.com/watch?v=640KMYtxCeI&t=1317s)** Another limitation with a lot of, uh, multimodal embedding models lies in the architecture of, uh, the models themselves. So until recently, the architecture of most multimodal embedding models, at least for text and images, was based on OpenAI's CLIP model.

**[22:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=1332s)** Um, and what happens in this architecture is text and images are, um, passed through separate networks for generating the embeddings of these data types.

**[22:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=1344s)** And this results in something, uh, we call a modality gap, where irrelevant items of the same modality end up, uh, close to each other rather than, uh, relevant items of different modalities.

**[22:36](https://www.youtube.com/watch?v=640KMYtxCeI&t=1356s)** So in a CLIP model, for example, text vectors of irrelevant text might appear close together in vector space rather than, uh, text and images corresponding to related subjects, and that's a problem.

**[22:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=1370s)** But this has changed with the advent of, uh, vision language model or VLM-based, uh, architectures. So in this architecture, both moda-modalities are vectorized using the same encoder, and this ensures that both text and visual features are treated as part of a more unified representation than as distinct components.

**[23:13](https://www.youtube.com/watch?v=640KMYtxCeI&t=1393s)** So with these models, all you really need is a screenshot of documents containing whether it's purely images, purely text, or an, a combination of text, images, tables, et cetera.

**[23:25](https://www.youtube.com/watch?v=640KMYtxCeI&t=1405s)** And this is what, uh, because of that unified architecture, it ensures that the contextual relationships between, uh, text and visual data is preserved. So as you can imagine, this greatly simplifies the data processing pipeline for multimodal data and also ensures that you get, uh, better retrieval quality, uh, because you're no longer separating these texts and images.

**[23:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=1427s)** So basically, given a document containing a combination of text and images, you simply take a screenshot of it, pass it through a multimodal embedding model, and the embedding that you get from that makes this data ready for retrieval.

**[24:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1441s)** Pretty straightforward process there. So let's quickly look at some of the... how some of the key features of the agent that we are going to build is work, and then we can go implement these in code.

**[24:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=1454s)** So let's talk about the dep- data preparation pipeline for, uh, the corpus of documents that our agent is going to use to answer questions. So, like I mentioned, the first thing we are going to do is, um, for each document in our corpus, we are gonna convert that into a set of screenshots, and in our case, each,

**[24:33](https://www.youtube.com/watch?v=640KMYtxCeI&t=1473s)** uh, screenshot is going to represent a page in the document.

**[24:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1478s)** We'll then store the screenshots locally, but if you were to do this in production, then you might want to store them to some form of blob storage, like S3, uh, Google Cloud Storage, whatever, uh, your preferred cloud provider is.

**[24:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1491s)** And we'll also note the path to where the image is stored,

**[24:56](https://www.youtube.com/watch?v=640KMYtxCeI&t=1496s)** and then store this as metadata along with the embeddings of the screenshots generated using a multimodal embedding model, and store these into a vector database.

**[25:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=1508s)** So in our lab, we'll use the latest multimodal, uh, embedding model from Voyage AI, and we'll use MongoDB as a vector database, because I work at MongoDB. [laughs] Uh, not that... [laughs]

**[25:20](https://www.youtube.com/watch?v=640KMYtxCeI&t=1520s)** So one thing to... important thing to note here that we are not storing the raw screenshots. Yes.

**[25:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=1526s)** Yeah, one quick question.

**[25:27](https://www.youtube.com/watch?v=640KMYtxCeI&t=1527s)** Yeah.

**[25:27](https://www.youtube.com/watch?v=640KMYtxCeI&t=1527s)** Um, so you are retrieving the documents into screenshots. There are screenshots or you're picking up the screenshots from your document and sending into the...

**[25:45](https://www.youtube.com/watch?v=640KMYtxCeI&t=1545s)** So, okay, so say I have a PDF containing multiple pages. Each page in the PDF, I'm going to take a screenshot of it, and each screenshot is going to be saved separately in blob storage, and references will be stored as metadata along with embeddings in the vector database.

**[26:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1561s)** Okay. And why do you have to take the screenshot of each page? Is it to save the space or?

**[26:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=1568s)** Uh, so like I showed you two methods before, right? Like, to be able to use the image and table data, uh, for reasoning, you need to, uh, be able to retrieve that document that contains all of that together.

**[26:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=1581s)** And the reason I'm taking a screenshot is to preserve, like the continuity between the text elements and the image elements, so all of them can be retrieved together as context.

**[26:30](https://www.youtube.com/watch?v=640KMYtxCeI&t=1590s)** So this is, is worse than chunk- chunks, uh-

**[26:32](https://www.youtube.com/watch?v=640KMYtxCeI&t=1592s)** What's that?

**[26:33](https://www.youtube.com/watch?v=640KMYtxCeI&t=1593s)** I mean, a screenshot for each page-

**[26:36](https://www.youtube.com/watch?v=640KMYtxCeI&t=1596s)** Mm-hmm

**[26:36](https://www.youtube.com/watch?v=640KMYtxCeI&t=1596s)** ... loses the context of, of the whole, I mean, document.

**[26:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1599s)** But then with chunking it's worse because you have like a very, uh... usually you're keeping like two paragraphs together or something. So, like slightly better, you would alway... of course, maybe want to augment this method with metadata pre-filtering, other methods that you use for traditional chunking.

**[26:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1615s)** But I still think one page is better than two paragraphs or a small paragraph of text. Yeah. Do you want overlapping segments here as well, just like you do with text chunking?

**[27:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=1624s)** Uh, yes. Yeah. So when you... So here, we'll take screenshots of like distinct pages, but, uh, if you want that continuity, you might want to like keep some overlap as well.

**[27:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=1634s)** Yeah.

**[27:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=1634s)** How is this-

**[27:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=1635s)** Good point

**[27:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=1635s)** ... better than giving it the full PDF at once?

**[27:18](https://www.youtube.com/watch?v=640KMYtxCeI&t=1638s)** Uh, because LLMs have like that lost in the middle problem. So if you give it... Like just because you have a large context window doesn't mean you should flood it, because they still have the problem of searching through like the full...

**[27:30](https://www.youtube.com/watch?v=640KMYtxCeI&t=1650s)** a large document to find the right, uh, information. So you're trying to-

**[27:34](https://www.youtube.com/watch?v=640KMYtxCeI&t=1654s)** Is the relation between these different screenshots really maintained after the

**[27:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1658s)** Uh-

**[27:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1658s)** ... after the

**[27:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1659s)** Yeah. I think as, as she was pointing out, either you'd have to like, uh, maybe structure it a little differently to have some overlap or store some additional metadata to maintain that continuity, like page numbers or...

**[27:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1671s)** And whenever you're retrieving a page, you could do something like retrieve the previous two, next two pages, things like that. Yeah.

**[27:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=1679s)** Thank you.

**[27:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=1679s)** Any more questions?

**[28:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1681s)** Yes.

**[28:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1681s)** Yeah.

**[28:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=1682s)** Uh, you talked about Voyage Multimodal 3. Like why-

**[28:04](https://www.youtube.com/watch?v=640KMYtxCeI&t=1684s)** Mm-hmm

**[28:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=1685s)** ... why that one versus others?

**[28:07](https://www.youtube.com/watch?v=640KMYtxCeI&t=1687s)** Uh, any VLM based model really. Like the whole point is to show you that CLIP-based models have that. I'm not using a CLIP-based model because it has a modality ga- uh, yeah, modality gap.

**[28:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=1696s)** But any VLM based model is very good. Yeah. So this works for text and image. Yeah. Are there more like video- Right. Yeah ... voice? Like, uh, yep, 100%.

**[28:29](https://www.youtube.com/watch?v=640KMYtxCeI&t=1709s)** So this doesn't really deal with that, but essentially you could, um, extend this concept to different modalities. It's just I typically don't see like video or audio occurring with text.

**[28:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=1723s)** Like I just chose this because, uh, like images, uh, figures typically, uh, occur with text, but... So yeah, screenshots might not apply to other modalities. There are different ways to handle it.

**[28:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1735s)** Today we are only focusing on images and text. Uh, okay, two more questions. [laughs] Okay. Yeah.

**[29:00](https://www.youtube.com/watch?v=640KMYtxCeI&t=1740s)** So VLM, um, I, I guess this, uh, is different from the large language model, right? So it has, I guess, smaller parameters than large language model, then-

**[29:10](https://www.youtube.com/watch?v=640KMYtxCeI&t=1750s)** Yeah

**[29:10](https://www.youtube.com/watch?v=640KMYtxCeI&t=1750s)** ... performance is a bit less, I guess. Is it-

**[29:12](https://www.youtube.com/watch?v=640KMYtxCeI&t=1752s)** Um, it's just, it's still a large-

**[29:16](https://www.youtube.com/watch?v=640KMYtxCeI&t=1756s)** It depends on language to language.

**[29:17](https://www.youtube.com/watch?v=640KMYtxCeI&t=1757s)** Mm-hmm.

**[29:17](https://www.youtube.com/watch?v=640KMYtxCeI&t=1757s)** For example, like we make an embedding from the VLM-

**[29:20](https://www.youtube.com/watch?v=640KMYtxCeI&t=1760s)** Mm-hmm

**[29:20](https://www.youtube.com/watch?v=640KMYtxCeI&t=1760s)** ... text, and then if you make an embedding from the, um, uh, let's say, um, Ada 002, which is bigger parameters, then performance probably, accuracy probably less.

**[29:32](https://www.youtube.com/watch?v=640KMYtxCeI&t=1772s)** VLMs tend to get pretty big too. So they're basically-

**[29:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=1775s)** Oh, okay

**[29:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=1775s)** ... still large models. They just can handle like images and text, but they're still gr- pretty sizable models. [laughs] Yeah. And I could point you to s- to some benchmarks that show that they're still good at even purely text or purely image data, and then a combination of both.

**[29:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=1790s)** How to run it on local?

**[29:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1791s)** What's that?

**[29:52](https://www.youtube.com/watch?v=640KMYtxCeI&t=1792s)** How to run it, uh, run in the local machine, I guess.

**[29:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1795s)** Um, like you'd find a model that works with your hardware specifications, just like a, an LLM, right? Like, not all LLMs can be run on your machine. So it would be similar to those.

**[30:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=1805s)** Yeah Um, no, that was one

**[30:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=1809s)** Let's skip one

**[30:09](https://www.youtube.com/watch?v=640KMYtxCeI&t=1809s)** Okay. One more.

**[30:11](https://www.youtube.com/watch?v=640KMYtxCeI&t=1811s)** Yeah, so in this case, you're using multimodal retrieval, right?

**[30:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=1814s)** Mm-hmm.

**[30:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=1815s)** It is true that your image and text is strongly aligned to the modalities. But what if you have a modality that's really weakly aligned to the time series, right?

**[30:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=1823s)** So which means your latent space, they're not really close. How do you handle those?

**[30:26](https://www.youtube.com/watch?v=640KMYtxCeI&t=1826s)** Sorry, can you say that again?

**[30:27](https://www.youtube.com/watch?v=640KMYtxCeI&t=1827s)** If you have a modality that's, kind of, not strongly aligned with the rest of the modalities, like for the whole time series, right?

**[30:34](https://www.youtube.com/watch?v=640KMYtxCeI&t=1834s)** Mm-hmm.

**[30:34](https://www.youtube.com/watch?v=640KMYtxCeI&t=1834s)** If you embed it into the same latent space, they are not, like, really close to each other.

**[30:39](https://www.youtube.com/watch?v=640KMYtxCeI&t=1839s)** Yeah.

**[30:40](https://www.youtube.com/watch?v=640KMYtxCeI&t=1840s)** So in those situations, how do you handle it?

**[30:43](https://www.youtube.com/watch?v=640KMYtxCeI&t=1843s)** Um, so like time series data with text? Like, I'm, I'm trying to understand, like, a situation where you would have totally disparate-

**[30:50](https://www.youtube.com/watch?v=640KMYtxCeI&t=1850s)** So it could be like you have like a text, um, image and a time series too.

**[30:53](https://www.youtube.com/watch?v=640KMYtxCeI&t=1853s)** Mm-hmm.

**[30:53](https://www.youtube.com/watch?v=640KMYtxCeI&t=1853s)** And that time series data may not be really aligned with the rest.

**[30:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1855s)** Yeah.

**[30:56](https://www.youtube.com/watch?v=640KMYtxCeI&t=1856s)** And that means when you retrieve them-

**[30:58](https://www.youtube.com/watch?v=640KMYtxCeI&t=1858s)** Yeah

**[30:59](https://www.youtube.com/watch?v=640KMYtxCeI&t=1859s)** ... they don't really go very well. So how do you handle those?

**[31:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=1862s)** Yeah, I think time series data, typically you don't even, like, use embeddings for it. It's to... It's just like you treat them like any other features like you would for traditional ML models.

**[31:11](https://www.youtube.com/watch?v=640KMYtxCeI&t=1871s)** You definitely want like a different, uh, retrieval strategy for those. It'd be hard to put them in the same, uh, yeah, vector space as text and images. So you might need to work with like different retrieval methodologies.

**[31:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=1883s)** Okay.

**[31:24](https://www.youtube.com/watch?v=640KMYtxCeI&t=1884s)** Yeah. All right. Uh, I'm gonna move, uh, forward here very... Like, in a few minutes, we will hit the hands-on portion. So if we have more questions, just, um, call out to our team, and we'll take more questions then.

**[31:38](https://www.youtube.com/watch?v=640KMYtxCeI&t=1898s)** Cool? All right. Um, okay. Okay, let's quickly talk about the workflow of our agent. We looked at a random example before, but let's talk about the agent you are buil- you're going to build.

**[31:51](https://www.youtube.com/watch?v=640KMYtxCeI&t=1911s)** So query comes in, agent forwards the query to a multimodal LLM. So note we are going to use a multimodal embedding model for retrieval, but we also need a multimodal LLM.

**[32:01](https://www.youtube.com/watch?v=640KMYtxCeI&t=1921s)** We are going to use, I think, Gemini 2.0 Flash Experimental, some long name. Uh, but yeah, basically we need that LLM because once we give it like, um, that interleaved document with text and images, we need, uh, an LLM that can make sense of both these modalities.

**[32:19](https://www.youtube.com/watch?v=640KMYtxCeI&t=1939s)** So that's why I'm using that LLM. It has, uh, just one tool, which is a vector search tool to, uh, retrieve those multimodal documents and also its past interactions and memory.

**[32:31](https://www.youtube.com/watch?v=640KMYtxCeI&t=1951s)** So based on the query, the LLM can decide to call the vector search tool, and if it does that, it'll return the name of the tool and the arguments, um, to use to call the tool.

**[32:42](https://www.youtube.com/watch?v=640KMYtxCeI&t=1962s)** Again, the agent has code to actually call the tool, so it calls the vector search tool. And typically, if you're working with text-based data, you get the, uh, documents back directly from, uh, vector search.

**[32:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=1975s)** But in this case, what we are gonna get back is references to the screenshots. Remember, we didn't store those in the vector database. Those are in our local or blob storage.

**[33:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=1985s)** So then our agent needs to have that additional step of using those image references to actually get the screenshots from blob storage, and then it's going to pass those images along with the original user query and, uh, any past conversational history to the multimodal LLM.

**[33:21](https://www.youtube.com/watch?v=640KMYtxCeI&t=2001s)** So each time an LLM call is made, whether it's to determine what tools to call or generate the final answer, uh, the images are also going to be passed along with the query and conversation history to the LLM.

**[33:35](https://www.youtube.com/watch?v=640KMYtxCeI&t=2015s)** Then it generates an answer, and that gets, uh, returned back to the user.

**[33:41](https://www.youtube.com/watch?v=640KMYtxCeI&t=2021s)** And finally, depending on the query, the LLM might also decide that it doesn't need to call a tool. So for example, if the user is simply asking like, "Hey, summarize this image," it might not need to, uh, call a tool.

**[33:53](https://www.youtube.com/watch?v=640KMYtxCeI&t=2033s)** So in that case, it'll say, "I don't need to call tools." It'll simply generate an answer, and that gets forwarded to the user.

**[34:02](https://www.youtube.com/watch?v=640KMYtxCeI&t=2042s)** Um, and the final thing, um, let's talk about the memory management mechanism for our agent because this is important for it to actually have, uh, coherent multi-turn conversations with the user.

**[34:14](https://www.youtube.com/watch?v=640KMYtxCeI&t=2054s)** So like I mentioned before, we'll be implementing short-term memory for the agent, and the way this works is each user query is associated with a session ID, just as some identifier to distinguish between different conversations.

**[34:29](https://www.youtube.com/watch?v=640KMYtxCeI&t=2069s)** So given a user query, we obtain its session or conversation ID, and we query a database consisting of previous turns in the conversation to get that, uh, chat history for that session.

**[34:41](https://www.youtube.com/watch?v=640KMYtxCeI&t=2081s)** And each time, again, in addition to, like, the context, we also pass in that, uh, chat history just so the LLM can use that as additional context to determine if it need, it even needs to call tools or not.

**[34:55](https://www.youtube.com/watch?v=640KMYtxCeI&t=2095s)** And then when the LLM generates a response, the other thing that happens is we add, uh, this current response and the current, um, query back to the database to add on to, uh, the history for that session.

**[35:08](https://www.youtube.com/watch?v=640KMYtxCeI&t=2108s)** Now, you can also log, uh, tool call, their outcomes, any, um, reasoning traces from the LLM, but at a minimum you at least want to be logging, uh, the LLM's response and the user queries themselves.

**[35:23](https://www.youtube.com/watch?v=640KMYtxCeI&t=2123s)** And finally, that is enough talking from me. You... I'll be quiet for the rest of, uh, the workshop. We have about forty-five or s- forty-five-ish minutes. So head over to that link, uh, to access the hands-on lab.

**[35:37](https://www.youtube.com/watch?v=640KMYtxCeI&t=2137s)** Recommend running that on your laptop. So instead of QR, that QR code, uh, actually type in that URL. This should take you to a GitHub repo. Uh, follow the instructions in the README to get set up for the lab.

**[35:49](https://www.youtube.com/watch?v=640KMYtxCeI&t=2149s)** That should take about ten minutes, and then you have two options. Um, you can either... There are two notebooks in there. One is called lab.ipynb. And if you actually want to, if you're in the mood to actually write code right now, that's the notebook you'll be using.

**[36:05](https://www.youtube.com/watch?v=640KMYtxCeI&t=2165s)** You'll have, you'll see reference documentation in line in the notebook indicated by that books emoji that tells you, "Use this documentation, fill in your code." You can do that.

**[36:15](https://www.youtube.com/watch?v=640KMYtxCeI&t=2175s)** If that sounds too daunting, there's also a notebook called, called solutions.ipynb that has all the code prefilled. So you can just run through that notebook, read the comments to get an understanding of, uh, how the agent works.

**[36:29](https://www.youtube.com/watch?v=640KMYtxCeI&t=2189s)** But whichever option you use, I'm here, my team is here. Just call on us to, uh, if you have any questions. And yeah, for anyone actually filling in the code, you can also refer to the solutions.

**[36:41](https://www.youtube.com/watch?v=640KMYtxCeI&t=2201s)** Don't get too frustrated if you get stuck. Uh, we don't want that. All right. So

**[36:47](https://www.youtube.com/watch?v=640KMYtxCeI&t=2207s)** I'm shutting up now. Um, let's go ahead and build that agent. [clapping] [outro music]
