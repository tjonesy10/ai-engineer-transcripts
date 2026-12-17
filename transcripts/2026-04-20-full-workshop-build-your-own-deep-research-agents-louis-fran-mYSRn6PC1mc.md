---
title: "Full Workshop: Build Your Own Deep Research Agents - Louis-François Bouchard, Paul Iusztin, Samridhi"
video_id: "mYSRn6PC1mc"
url: "https://www.youtube.com/watch?v=mYSRn6PC1mc"
upload_date: "2026-04-20"
date_precision: "exact"
duration: "1:57:03"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 18902
---

# Full Workshop: Build Your Own Deep Research Agents - Louis-François Bouchard, Paul Iusztin, Samridhi

[Watch on YouTube](https://www.youtube.com/watch?v=mYSRn6PC1mc) · uploaded 2026-04-20 · 1:57:03 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/mYSRn6PC1mc-build-your-own-deep-research-agent-technical))

## Transcript

**[00:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=0s)** [upbeat music] Hello, everyone.

**[00:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=16s)** Not too loud, I hope. Uh, yeah, I hope it's fine. Perfect. Uh, so yeah, we will start to kick off the workshop, and we will introduce ourselves shortly. But first, uh, we just wanted to present this slide because that's basically LinkedIn, uh, this year.

**[00:32](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=32s)** It's, uh, the type of content that when you ask ChatGPT, that's basically what you get, a very generic response. And there, there are a few things wrong with this

**[00:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=43s)** actual response or that we don't really like seeing. The obvious ones are the, the slop words, the AI slop, so the-- all the delve intricacies that we all know about.

**[00:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=52s)** But there are more, uh... And fortunately, there are, there aren't even some em dashes in there.

**[00:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=57s)** Mm-hmm.

**[00:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=57s)** But there are some other problems like the...

**[01:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=60s)** Wow. I will see that.

**[01:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=63s)** All right. The lines are a bit off, but the, the most that is more general, like most companies miss or most, uh, people miss, it does that often. These are some examples from LinkedIn posts where they all say, "Most teams, most, uh, people," or here, "most AI projects."

**[01:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=83s)** And I'm actually guilty of that one. So, uh- [chuckles] -we learn as we do. And there are some other problems with hallucinations or here, outdated information. Obviously, this was generated like last week, and GPT-4 is not state-of-the-art.

**[01:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=99s)** And likewise, um, there are some AI phrases slop with-- that, that we see a lot. The, uh, the obvious rapidly evolving one, but also, uh, the classic, "It's not about something, but something else," that it generates a lot.

**[01:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=114s)** And the worst of all is that, uh, typically this is really meaningless and shallow. It doesn't provide any value or anything useful. And so what we need here is a proper research and proper writing around these language models.

**[02:11](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=131s)** And to give more context of this workshop, uh, we basically at Towards AI create courses and tons of videos, training, and technical content. And to do that, we need to create technical content around AI engineering.

**[02:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=145s)** So we need technical writers, which means we need AI engineers, writers, editors, uh, that iterate together and a lot of time to create a good, uh, storytelling, a good...

**[02:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=157s)** Just a good article, good lesson, or good video in general, which in the end costs a lot of money. So what we try to do is to automate this process, which, uh, we did, or at least a part of it, because a-another part is really a, a human thing to make a good story or relate to the

**[02:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=176s)** others. And so that's what we did. We built a system for replacing this, this whole process of doing a very, uh, thorough research and then technical writing. So what it does is we give a topic like, "What is harness engineering?"

**[03:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=192s)** And we have our own deep research agent that will search various websites and tools, uh, use tools to do lots of things. And then another system to write an actic- uh, an actual technical article with code images and ideally a non-slop writing in there.

**[03:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=210s)** And actually, the system, since we build courses, we used it to build a course to teach it to build this system. So it was a really fun project to do in general, and it allowed us to iterate and test a lot and to have, uh, user feedback directly with our students.

**[03:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=227s)** So it was, uh, it's really nice. And that's what we try to share here in this two-hour workshop, or at least a much more compact version, uh, with a deep rese- a, a smaller, simpler deep research system and a writing agent strictly for shorter content for a LinkedIn type of post.

**[04:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=247s)** And also, we try to share what we learned building it. And, uh, you can open the... or, or get the GitHub repository. Uh, it's public. Uh, in the first thirty minutes, I will just talk with slides, so you won't be needing it.

**[04:20](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=260s)** But after that, uh, my colleagues will jump in with the code, so it might be worth to, to have it. And we will show this, this QR code again later on, so you can get that on time.

**[04:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=273s)** But basically, I will cover what we learned and some terminologies because we are education-- a, an educational company, and that's what we like to do. And so I will cover like some basics to bring everyone to the same level or at least to our definitions of the-- of things and share what we learned by building it.

**[04:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=291s)** And then, uh, Samridhi will take over to, uh, talk about the actual deep research agent and Paul with the rest. So who are we? Uh, on my end, I'm the CTO and co-founder of Towards AI.

**[05:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=303s)** I'm-- My name is Louis-François, and I was a PhD student in AI until, uh, ChatGPT came out, where I basically switched to being an educator full-time and creating Towards AI to, to focus around that.

**[05:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=317s)** I've been doing videos to explain research paper for seven years now, and, uh, obviously right now I'm more around AI engineering. And I've been, uh, developing in the space since 2020.

**[05:29](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=329s)** At a, a first startup I was hired at. And so I will leave Samridhi to, to introduce herself.

**[05:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=335s)** Hi, everyone. Um, um, I'm Samridhi. I am a machine learning engineer. I'm also a technical writer and a consultant helping Towards AI grow. So nice to meet you all.

**[05:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=347s)** Yeah.

**[05:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=347s)** Hello, everyone. I'm Paul Iusztin, and I'm building a software for eight years. And I've been into the teaching AI space for four-plus years. And I'm also the author of the LLM Engineer's Handbook bestseller, and I'm excited to show this, uh, workshop to you guys today.

**[06:09](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=369s)** So I'll start with, um, introducing-- We always start with a problem, and here it's, it's pretty general. I start introducing the AI engineering problem space, where basically it's just that all our decisions as AI engineers are governed by constraints that typically are, are, are applied less to software engineers, which is like the cost per task with-which can

**[06:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=393s)** swing a lot based on the model you use, the architecture you use. We have latency requirements, uh, with reasoning models and other things that we can control. We obviously have some quality to respect and data privacy in this case that we need to be careful of.

**[06:49](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=409s)** Fortunately, we have a stack to be-- to, to help us, uh, whether it is from prompt engineering, context engineering, to using tools, orchestration, or building our own evaluation systems.

**[07:01](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=421s)** And we like to see that as some sort of autonomy slider that goes from very simple, just prompting a model, to building agentic systems, where the more you add complexity from prompting, from prompting to more advanced workflows to agentic systems, the more autonomy you add, but also the less control you have over your whole system, and obviously

**[07:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=445s)** the higher the cost. And to us, that's very important to choose, uh, when we build for-- We also build for clients, so that's why we try to teach what we build in all th-this loop.

**[07:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=456s)** But we, uh, to us, it's really important to build the right system where we don't need, uh, too, too much autonomy where it can add problems and uncertainty. And obviously, most people are interested into building agents, but most of these agents that our clients want are actually, uh, s-somewhat super simple workflows or at least workflows that we

**[07:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=479s)** can come up with pretty easily. And so I want to try to, to start by defining workflows up to multi-agent systems, finishing with this deep research example that we have, uh, that we have made.

**[08:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=493s)** So what is a workflow? A workflow is very simple. It's just a language model but augmented. Mostly because language models just take in tokens and text and generate tokens and text, so you cannot do much with text, uh, other than reading and writing emails, which a lot of us, some of us do more than that.

**[08:32](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=512s)** So ideally, you want to add stuff to it, like adding data that it may not have access to, whether it's at your company or some other data that needs, uh, to, to best answer the user.

**[08:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=526s)** You can add, uh, you can give it access to tools to do other things than just generating tokens, and you can add a memory so that it can remember the interaction and be much more useful.

**[08:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=537s)** But still, this is not an agent. It's just a thing we can build easily that can be reliable. And a workflow can be even more complex than that. You can chain prompts together to reduce the latency and complexity to do many more things based on strict conditions.

**[09:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=554s)** You can even do that with a router to decide automatically based on conditions on what you want to do, whether it is to use a smaller model or, or just do a different task and then come back.

**[09:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=568s)** You can do that in parallel, uh, to be more efficient or to improve the results with, uh, majority voting and other techniques. And you can even add loops to automatically improve the results based on a judge feedback.

**[09:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=583s)** But all this is still not agentic. It's just a workflow that we can build and add all these things. We can even combine them. We can build really advanced workflows.

**[09:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=594s)** So when, when does that thing become an agent? And here again, I'm using a, an, uh, an illustration from Anthropic. It's, uh, that-- It's a definition we really like.

**[10:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=603s)** It's just when it needs to take actions and, more importantly, when it can react to what happens in the environment. So very simply, it's, uh, it, it should be able to take autonomous action and reacts to, to what happens, as I said, and be able ideally to plan, to decide which tool to use, and more importantly, which

**[10:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=624s)** tool not to use, how to respond, and everything. So when should we use this thing, an agentic system, compared to a workflow? Well, typically, we always want to use the simplest solution.

**[10:38](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=638s)** If just a prompt works, that's ideal. And when we build things, we always try to start with questions and use our sort of autonomy slider.

**[10:49](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=649s)** So just a list of simple questions we can answer would be if the model already knows enough, uh, about the task to be done, whether it is the user asking questions or some other task.

**[11:01](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=661s)** Obviously, you can just prompt it and do it and ideally add some examples. So, so few-shot examples just because it's, it really helps the model to adapt, somewhat adapt on the fly, which would be just simple prompting.

**[11:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=674s)** Then if you need external context, if it's not too big and you can paste it in the prom-- in the prompt under somewhat around two hundred thousand tokens, you can just paste it right away and, uh, ideally have it beforehand, before your user ask it and use context caching so that it's more efficient, uh, to just, for

**[11:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=695s)** example, answer several questions about the same report or the same UR privacy documents or whatever internal documents you may have. Now, if the context is not known until, uh, the user asks a question to your model, this is where you may, uh, try to inject knowledge on the fly based on the question, uh, whether it is because

**[11:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=716s)** your data is private and you need to, to retrieve it to answer the question or if it's something recent that the models haven't been trained on or domain-specific, you might want to inject knowledge.

**[12:09](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=729s)** And if you want to do all this In different ways or depending on conditions, this is where you use a more advanced, quote-unquote, uh, work, uh, workflow with predetermined steps and sequences.

**[12:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=743s)** And so in practice, an example of a workflow we built for a client was a support ticket handling, where basically you have always the same steps in the same order.

**[12:34](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=754s)** Uh, the, the, the system receives the tickets, it class... a ticket, it classifies it, route it to the right team, it drafts a response, it can validate it against the policy of the team, and then send it.

**[12:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=766s)** And here, the key point is that these steps are always the same. The order never changes. It always needs to do, uh, this, these six steps in the same order.

**[12:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=776s)** And so building this as an agent would just add overhead without adding anything extra. You don't need to dynamically react on anything, right, uh, here. You just need to execute these steps.

**[13:09](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=789s)** So a workflow definitely makes sense in this case. So for an agent,

**[13:15](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=795s)** what you want to ask yourself is if your system needs to take actions or to be able to branch dynamically. So whether it is to call different API, uh, depending on what the user needs or write to the database or not, do different-- do reasoning and other things.

**[13:31](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=811s)** This is where an agent, uh, can be useful. And an example we had was, uh, a CRM platform in, uh, in, in Canada that wanted to create a chatbot for, for their, for their CRM platform, for their users, their clients, to be able to generate marketing content automatically.

**[13:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=832s)** And initially, uh, they reached out to us because they were applying to an AI grant, and they wanted a multi-agent system to do, uh, a lot of different things with agents for everything, which, uh, did sound really well for the, the, the grant because it was like AI-focused.

**[14:11](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=851s)** But it seemed really overkill to make many agents to do something quite simple as a, as a, a marketing chatbot. So in the end, what, uh, what we always do is to try to really understand what the client needs and wants, which is oftentimes very different.

**[14:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=868s)** And so we, uh, by talking with them, we figured that the actual workflow was always somewhat the same, always simple. We need-- The agent needed to make a plan to decide what it should do, then retrieve the data specific to the u- the client, generate the content, validate it, and fix it if needed.

**[14:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=891s)** And so the tasks were always sequential, the same, the same few tasks that we wanted to do. They were super, uh, coupled, always, uh, the same thing about generating marketing content, but just for different clients and for different formats.

**[15:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=906s)** And the whole sequence is context-dependent, so the-- whether it is the plan, the, the retrieval or generation or fix, it all needs to have the content in mind to be able to generate the, the, the best content as possible.

**[15:20](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=920s)** So splitting decisions across different agents as the client wanted would have been, uh, would have caused a lot of issues, whether it is information or just hand-off errors with tool calls and other things that would add, um, that would reduce reliability.

**[15:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=935s)** So instead, we just built one agent but used tools our, as our capabilities. And this is really great because we, with tools, you can just have, uh, they can have their own system prompt.

**[15:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=948s)** They can have their own validation logic, even their own LLM or own, own LLM calls. So we can do tons of things with tools. And, uh, for, from our example, we have, we had like a validation tool, one tool specific to all format, the SMS tool or email tool.

**[16:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=965s)** And the results is that we use tools as specialists, but the global context stays within our only agent, the decision maker and the planner.

**[16:15](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=975s)** But we- if we do that, it means that everything stays within our agent. So we have a constraint, which is the context window of our agent, of the model that we are using, which is con-- uh, which is, uh, made of many things.

**[16:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=990s)** The system prompt, obviously, the, the instructions that we give it, the tool definitions, the different schemas and how to use these tools. Few-shot examples of, uh, the, the task to be done.

**[16:42](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1002s)** Uh, it's really great, obviously, to teach by examples. As we've seen with models, they, they learn very quickly, uh, that way for most tasks. You can have retrieve data depending on what you want to do, and even entire conversation history, if it's a chatbot or whatever type of agent that evolves over time.

**[17:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1022s)** So all this can take up, take, can take up a lot of space,

**[17:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1027s)** which causes a, a problem because as we go through each of these steps, the context grows and the performance degrades, which, uh, we call context rot. And the problem is that this happens much before the actual context, uh, window limit of like one million token, for example.

**[17:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1046s)** It worsens quite fast after like two hundred thousand, or it keeps changing, but around two hundred thousand now. And, uh, this is mostly because the lost, the lost in the middle problem, where we basically teach the, these long context models to be able to handle long context by feeding them a large corpus, inserting a random fact in

**[17:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1067s)** them, and retrieving that fact. So it's basically more retrieval of one specific thing, but it doesn't teach those models to leverage the whole book, the whole context to answer the question.

**[17:58](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1078s)** So it's definitely not ideal, but it would be too expensive to build this kind of large dataset. So this, this type, this way of training them caused the, the problem of,

**[18:08](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1088s)** uh, of us having to manage this context budget, which means to always keep the context as lean and relevant as possible, both to reduce cost in terms of token amount But also to, uh, improve the, the metrics that we are using.

**[18:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1105s)** And we can use many techniques for that. We can trim the content, we can summarize it, we can retrieve based on, uh, criterias. Or, uh, there are also many, uh, interesting techniques in the Claude Code leak, uh, compaction methods that I recommend looking into.

**[18:42](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1122s)** Uh, really powerful ones. But the one I'm most interested in for this talk is the delegation that we can do to either tools or sub-agents with their own context, which is what most, um, harness that we use are doing.

**[18:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1139s)** And so this leads us to the multi-agent systems, where we basically want to use them when we have too much of this context, mostly like over twenty tools or, or just the context becomes way too large, we can delegate to tools or to agents.

**[19:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1157s)** And, uh, th-there can be other reasons, like if you, if you need to make autonomous decision-making, or you need tool variability, or just security compliance, if you ha- you need to have one agent locally in inside one hospital, for example, because I was in the, the healthcare field, uh, before, and we used to ha- to have everything

**[19:38](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1178s)** local. So that can be a, a reason for multi-agents. And why am I talking about all this? Because what we've seen is that AI products are never just you build an agent or you build a multi-agent CrewAI thing.

**[19:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1194s)** They basically combine all of, all of that. They combine tools, workflows. S-some parts are more specific and predefined, some parts have more flexibility.

**[20:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1205s)** And, uh, we believe that AI engineers need to understand all these to build, to build complex systems. And deep research actually implement that. It's a very good example of a complete system since it's-- since they integrate all of these techniques.

**[20:22](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1222s)** And before we show how we built our own and allow you to use it as well, ju- let me just cover quickly what a deep research agent, uh, system is, just in case.

**[20:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1233s)** It's a reasoning system that will plan what it needs to research about. It has some autonomy to decide what to research about. It has tools, uh, internet or web access.

**[20:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1243s)** It's reliable. It will cite its sources. It has feedback loops, uh, with itself, but also with the human for human feedback.

**[20:53](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1253s)** So this is much more agentic, as we see. It ne- It, it evolves in an environment, which is typically the web or, uh, user-provided sources or just API access.

**[21:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1263s)** And it's goal-driven. It has one objective. We don't tell it how to do it exactly. We just tell it, "Do a research about something." So it's typically much more than just a chatbot.

**[21:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1274s)** It basically replaces someone that would do a very thorough research about a specific topic. It plans, it search, it inspects, pivots. It synthesize information and can iterate. So deep research systems are really, uh, to us, one of the best projects to learn how to build such a complex end-to-end system.

**[21:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1296s)** So we decided to build our own. And in this case, our own is basically an, an end-to-end technical article production from a topic because we create lessons, course lessons in our case.

**[21:49](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1309s)** So it came out of a real utility, which is the, the most important part. So the goal here is to take a topic, research deeply about it, and write a very good technical article with code integration, with...

**[22:04](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1324s)** that is actually runnable, with, uh, images that is useful, not just randomly generated images throughout.

**[22:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1332s)** And, uh, there are a few challenges when doing this. First, you need a really high precision and recall when doing the research because you need as much relevant sources as possible, but you don't need too much of them because of the conte- the limited context problem.

**[22:27](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1347s)** You need to reduce hallucinations and AI slop, obviously, and incorporate a lot of human feedback, especially in writing, in the writing aspect.

**[22:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1357s)** And as we always do with projects, and I think, uh, you also do as well, we started this with asking ourselves questions to better understand how we should do it and if we should do it at all.

**[22:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1368s)** So the first question is: Is this worthwhile? Uh, is there a solution outside of, uh, of what we could build that already exists? So our analysis is that high-quality c- technical content is expensive to produce.

**[23:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1382s)** We do that every day and, and we need a lot of people, and it needs a lot of time and review, and it's just really time-consuming, really expensive, especially because these people need to be somewhat senior AI engineers to be able to explain anything in AI engineering.

**[23:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1398s)** So they need expertise, but to teach someone not to build a successful product. So it's expensive and not that lucrative. So, um, yeah, it would be ideal to automate most of this process.

**[23:31](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1411s)** Uh, as I said, the research needs strong recall and precision. And on the other side, the writing needs to be more constrained, needs to avoid hallucinations, be of high quality, follow your tone or the writing tone that you want, the structure that you want.

**[23:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1426s)** And in terms of deep research tools, uh, we use all of them pretty much daily, and they are re- way too ex-ex-exhaustive. They, they gather way too much content, and they have a lot of noise.

**[24:01](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1441s)** It's, uh, not ideal for us in our case. We do use them, but we decided to build our own just to be, to, to be able to do exactly what we wanted.

**[24:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1452s)** So the decision is, yes, that this was worthwhile, but, uh, especially as a writer augmentation, not to replace them. Uh, because as we've seen, uh, even if you do as-- uh, if you build the best system possible these days-

**[24:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1468s)** It's really hard to create a piece of content, whether it is a video or a written lesson, that connects with the reader or the viewer. You really need a human touch to be-- so that it's relatable to someone.

**[24:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1481s)** You need to make jokes, good jokes, not the same ones all the time, and the ones that are, are appropriate to the, the context. So in-- It was, uh, it's really difficult to automate all this, and we want to keep a human in the loop, uh, there.

**[24:58](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1498s)** Um, now the, the first actual question we ask ourselves is, what should be the architecture? Uh, if it should be an agent, multiple agents, a workflow. And the analysis here is that first we have the research part that is really exploratory.

**[25:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1513s)** It needs to, um, find lots of sources. It needs to explore the web to understand what it needs to find if it misses information. So it needs to be able to iterate, to pivot, to search again.

**[25:27](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1527s)** It needs a lot of flexibility. And on the other side, the writing agent is much more deterministic. It needs to, to follow a specific tone, to follow a structure, to, uh, to, um,

**[25:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1541s)** to... Yeah. It needs to be much more constrained than it needs flexibility. You don't want this AI slop. You don't want specific words, specific sentences. You want specific sentences and specific formats, so it's much more constrained.

**[25:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1554s)** So we have a conflict here where the research needs flexibility, but the writing needs constraint. And so the decision is to split into two systems: the research agent that is more exploratory, dynamic, more agentic, and the writer agent, the writer system that is more deterministic and consistent.

**[26:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1574s)** And we have tons of these questions, and we show in our course exactly how to build these two systems. But here it's just two hours, so I will-- we focus on the research agent a bit more, especially for the next few questions.

**[26:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1588s)** So here, how should it be created? Well, how should the, the research agent communicate with the writer workflow, the writer step?

**[26:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1596s)** Well, we pivoted a few times after testing it, and that's the most important part, is to actually use your product or a potential user should use your product to give you feedback as early on as possible.

**[26:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1607s)** And on our end, we used it to build a course to use it, so it was really easy to iterate and to teach how we-- what we learned and what we did.

**[26:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1617s)** And what we saw is that our users, which were myself and the team,

**[27:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1622s)** s-saw that we always used either both agent or we didn't use a system. So we didn't-- we weren't just alternating between the research and then the writer. If we were to alternate, it was just with the writer at the end to add new suggestions, new topics, new, new, uh, information to add to the article or to remove

**[27:22](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1642s)** to it. But the research was already quite perfect and, and done beforehand, as you will see with, uh, Samridhi.

**[27:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1650s)** And if a big change was needed, we just would rerun the process again. So we didn't need to have proper orchestration in place.

**[27:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1659s)** And the two agents work on the same artifacts. The research agent produce a, a research.md file with all its research summarized and send it to the writer. So they need to have ways to communicate together.

**[27:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1671s)** So the decision that we made i-is to separate the two agents and run them sequentially without orchestration. So just a script, just a very basic script. And our, and our two agents are in the same project so that it's easier to maintain, but also they w-- they share dedicated files, so it's easy to have them communicate with

**[28:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1694s)** each other, but also have them communicate with us through these files. And having them together in the same project is useful for AI-assisted coding with Claude Code or whatever system you are using.

**[28:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1706s)** The next question for the research agent is, uh, how should it behave? So we really need-- We really wanted to understand what would be the process that we would want out of this research assistant before building it.

**[28:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1719s)** And again, we refined this after testing. And in the end, we really needed a good human-written guideline, which would basically be just what is the topic about anything I'm interested in covering in this lesson and, uh, useful links that we think are relevant.

**[28:58](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1738s)** Uh, sometimes I send a AI news, newsletter on some specific topics. Sometimes it's my own videos or other topics that we covered.

**[29:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1747s)** And, uh, we saw that, uh, obviously there's a, like, creator bias here, but we saw that the more we define the agent's goal in the guideline, so the less freedom it had, the better the results were.

**[29:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1759s)** Then if we give links in that, uh, guideline we send to the agent, the agent needs to scrape web pages. They needs to be able to digest YouTube videos, GitHub repositories, even if they are private, uh, to the user, to myself,

**[29:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1775s)** to, uh, gather all the, the necessary context. And then after that, it needs to do its actual deep research thing. So search the web for anything that is missing and needs understanding, and then revise all this context and write that into a very nice final artifact that will be sent to the writer agent.

**[29:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1799s)** So how did we do all that? How did we scrape web content that we give the links to and do web searches? Well, we, as always, simplify the problem and don't reinvent the wheel.

**[30:09](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1809s)** We use existing things, ex-existing systems and APIs and divide the problem into simpler problems. So first, scraping solution, we use, uh, Firecrawl and agentic scraping. And this is for many reasons, uh, that, uh, well, Samridhi will talk a bit more about the research agent, so I won't cover it too much.

**[30:29](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1829s)** But It's really useful to have this kind of, of scraping for more, um, dynamic websites and other types of websites that can block scraping. And for web searches, we used, we used to use Perplexity, now Gemini with grounding for, uh, get, to get precise answers with sources directly, which we can then scrape if we need to.

**[30:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1852s)** But otherwise, we can already prompt it g- uh, well enough to get the information we want from this grounding queries.

**[31:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1860s)** Now, for YouTube videos, because there are a lot of great information on YouTube, we want to ideally pass just the text to the agent because the video is, is quite heavy.

**[31:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1873s)** And we tried, uh, a lot of thing, but typic- a lot of things, but typically you need to download the video and extract the transcript. But fortunately, Gemini now handles this directly with a YouTube URL.

**[31:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1886s)** You just give the YouTube URL and ask questions about it, or even ask to provide the, the transcript, so it's very useful. We decided to use that, obviously.

**[31:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1896s)** And, uh, now for the GitHub content, we just used the GitHub ingest library to get, uh, a GitHub-specific content into markdown, and we can provide it with a, a token to access our private li- liber- uh, private repositories.

**[31:53](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1913s)** So it's really simple, and you will, uh, see that in the, the repository.

**[32:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1920s)** For framework, uh, we used MCP with FastMCP

**[32:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1925s)** so that, uh, we can have tools for the different processes, and we can have an MCP prompt to the-- to basically give a recipe on what to do and how to use the tools to, uh, the agent, which is, uh, very useful.

**[32:20](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1940s)** We will talk in depth about that in the, in the next, uh, hour and a half.

**[32:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1946s)** Then for the research, uh, the, the setup, we basically just used Python, uv for managing the dependencies, and GitHub obviously. And for the models, we, uh, recently changed for everything to be Gemini, mostly because, uh, of the YouTube thing that I mentioned.

**[32:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1963s)** But also we saw that first it works really well, and we can alternate between Pro and Flash, the, the cheaper one and, and more expensive, depending on the complexity of the task.

**[32:53](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1973s)** So we use them alternatively in, in the, the, the code. And, uh, the, the one thing that we really like is also that it has a free tier for our students, so it's, uh, really convenient for us.

**[33:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=1986s)** But obviously we, we also compared to the other models. We were using Opus before and o- and other Claude models and even OpenAI's, but we've seen that Gemini is much more interesting, especially from OpenAI these days.

**[33:20](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2000s)** So, uh, we are using Gemini, but you need to compare with different, uh, models to be sure that you are using the right ones. And finally, for the more theory part, uh, the-- how the, does the research agent communicate with the user?

**[33:38](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2018s)** It's inside the MCP prompt. We have specific steps to stop and, uh, interact with the users. And all these interactions are handled through files, uh, whether it is the guideline or the research file or other files that Paul will talk about in the writer part.

**[33:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2035s)** And by the way, all-- Everything I mentioned and much more is in, uh, some sort of cheat sheet that we also linked in the README of the repository. So you can definitely access it, uh, for free.

**[34:08](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2048s)** Obviously, it's on GitHub. And, uh, now is the part for where we talk about the deep research, and you can... So you can scan the code if you haven't to get the repository,

**[34:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2059s)** and Samridhi will take over.

**[34:21](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2061s)** You wanna come down? Okay. Sorry, everyone. Just give me one minute.

**[34:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2081s)** Okay. Awesome. So I'll be talking about the deep research agent. And so what is a deep research agent? As Louis already explained, um, that, you know, it can search any topic by searching the web.

**[34:58](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2098s)** It can analyze YouTube videos. And finally, it'll give you a cited report. Um, how we've built it. We've used, um, MCP for this, which is an open standard for giving agents, um, you know, access to tools and data.

**[35:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2113s)** Um, the key idea, like the design choice here, is that the agent is the brain, um, that is doing all of the reasoning. As like Louis highlighted, that, uh, any gaps that are there in the research part is being done by the agent.

**[35:27](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2127s)** It thinks if, you know, there's anything missing in the research, if it needs to run multiple researches or it has to search something else, that is the part that is being done by the agent.

**[35:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2136s)** Whereas the server is, uh, the MCP is handling all of the capabilities. So it's gonna be exposing all of the tools. Um, it's gonna be ex- uh, you know, exposing the resources and the prompts that are there.

**[35:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2148s)** Um, we've used something called FastMCP, which is a library that, you know, really, um, makes, um, creation of like agents very easy. So, you know, it hides all of the complexities, and you do not have to write any sort of protocols or any sort of communications between agents.

**[36:04](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2164s)** All of that is handled by FastMCP. And we're using Claude Code as our agent harness. Um, so you know. But this code is independent of that. If you're more inclined towards using Cursor or GitHub Copilot, you can, you know, swap, um, Claude Code with any of the ca- um, agent harness that you like.

**[36:22](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2182s)** Um, so I'll, I'll be repetitively talking about, uh, you know, these three things. So, you know, an MCP server exposes tools, prompts, and resources. So what are tools? Tools are basically all of the actions an agent can take.

**[36:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2197s)** So, you know, like deep research or like, you know, going and doing Google search or like analyzing a video and giving us a transcript or compiling a report. So all of these action-oriented things are done by tools.

**[36:50](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2210s)** Whereas, uh, the second thing that the MCPs exposes is prompt, which is basically instruction. You know, when you're talking to ChatGPT, you give it instructions. So this, in case, is, uh, prompts that the agent can follow.

**[37:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2222s)** And, um, in our case, we have a detailed prompt that I'll show you in a minute with the code. And finally, the third thing is resources, which is the data the agent can read.

**[37:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2232s)** So, you know, this is like static data, which is the model names we're using, those sort of versions that we have. If we have any sort of feature flags, those are all part of the resources.

**[37:21](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2241s)** So these are something that the agent can read. There is no action being done here. Um, in terms of tools, we have three tools. So first is a deep research tool.

**[37:31](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2251s)** Um, the deep research tool basically does, you know, Google search and give us, uh, sources for everything that we have. So it provides us with answers for any sort of query we had, uh, we have, and also it provides us all of the sources of that.

**[37:45](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2265s)** So, um, this is... W- we're using Gemini API for this. Um, the second tool that we have is the analyze YouTube video tool. Um, for this as well, we're using the Gemini API.

**[37:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2276s)** So you can, um, take any YouTube URL and, you know, paste it, and it's gonna give you a transcript here. Um, and finally, we have the compile research tool.

**[38:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2285s)** So what the-- It g- basically compiles the output of the previous two tools. So, uh, we're gonna be talking more about, um, the .memory file and the details of that when I show you the code.

**[38:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2297s)** Um, so, um, I just talked about, um, you know, the, the parts of the tool, uh, the agent that we have, but, you know, this is the overall architecture.

**[38:27](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2307s)** Um, so we are using Claude Code as MCP client. Just to highlight here, um, Claude Code for us is both, um, you know, MCP client and an LLM. So, um, you know, it is like the brain which is being used.

**[38:40](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2320s)** Also, it is, um, MCP client which is talking to the MCP server that we have. Um, the first MCP server that we have has tools, resources, and prompts. Um, these are the details about e- uh, each of the tools that we have.

**[38:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2334s)** Um, so all of these, um, you know, tools, the, the first two tools write to a folder called .memory. And, uh, basically we wanted something, uh, we wanted to like preserve all of this because it is easier for logging.

**[39:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2347s)** It is easier for us to verify all of the results that we're getting. So, you know, we are writing down all of our results to a folder. And the third tool reads from this folder and creates a file for us.

**[39:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2358s)** So a research, a markdown file called research.md. Um, the first two tools do API calls, um, to Gemini 3. And, uh, finally, everything is like, um, you know, read and written to this particular folder.

**[39:34](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2374s)** Um, so now I'm gonna show you the code.

**[39:40](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2380s)** Okay. So this is how the, uh... Let me just zoom a bit.

**[39:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2387s)** Sorry. Okay, perfect. So, you know, this is how we have structured our code. Um, you know, you don't have to get intimidated by this, so we're gonna simplify it a lot.

**[39:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2396s)** So, you know, these are the main two folders, the research folder and the writing folder. Paul is gonna be talking about the writing part. I'll just go, uh, and talk about the research part.

**[40:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2406s)** Uh, so if you remember when I was ta-- when I started my presentation, the first thing I talked about was the MCP server. So, you know, this is the MCP server file that I have.

**[40:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2417s)** And then I, uh, so, you know, this is how you set up the MCP server. So we have, you know, some settings that we are loading up here. So these are basically the name of the models that we have.

**[40:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2428s)** I can show that to you in a minute. And, you know, this is how you set up the server. So you give it a name and the version, and then you register three things.

**[40:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2437s)** So, you know, this is something that you should remember. We're registering tools, resources, and prompts. Um, and then we're just, uh, setting up basic logging here. And we're using something called Opik, uh, for observability, and Paul is gonna be talking, uh, more in detail about that.

**[40:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2455s)** And then we're finally creating the MCP server, you know. And now let's see how we have registered the tools. So if we go to this fold, um, this file called tools, um, the Python tools file, um, this is how we have registered, um, the tools.

**[41:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2473s)** So for registering, um, the tools with, um, you know, um, FastMCP... Sorry, for registering tools, you need three things. Um, the first thing is, of course, the name of the tool.

**[41:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2484s)** So here, uh, the name of the tool is deep research. The second thing is arguments. So we're passing it two arguments. The first one is the working directory, um, and the second is the question or the query that we're gonna be asking it.

**[41:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2497s)** Then you need, um, a definition for what your tool is gonna be, uh, doing. So, you know, you have to be as precise as possible when you're writing this definition.

**[41:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2506s)** And finally, we also have the definition for the arguments that we have. So, um, you know, um, so this is the way you write the tool. Then we just have, um, the code for the observability.

**[41:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2517s)** And then finally, we have the implementation. Um, we're returning the implementation for the tool. So this is it. So, you know, this is how you define a tool and, um, um, there's no complications here.

**[42:08](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2528s)** But let's go into a little bit more detail about the tool itself. So, um, how this tool is working. So for the deep research tool, we are basically in, in the first step, we're just validating all of our paths.

**[42:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2543s)** So, you know, we're checking if we are in the current directory or not. Um, and secondly, we are ensuring that we, the memory file that we're writing to, basically it's a folder where we're writing all our results to, if it exists or not.

**[42:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2555s)** And, you know, we do all of this validation here. And then, uh, you know, we run this grounded search on the query that we have. Um, once we get the result, uh, of this query, you know, we return the status.

**[42:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2572s)** If it's successful or not, what was the query that we sent? What is the answer that we get? So, you know, we get like a detailed response and, you know, this has, like, been very helpful for our team to, like, debug, um, and like, you know, go through, um, all of the data that we get so that,

**[43:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2587s)** you know, we can refine the research results we have. Going into more detail about how we are, um, you know, running the, the research, right? So in-- if you see this, uh, the run grounded search function that we have, we have a prompt that we've already written.

**[43:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2605s)** So if you go here, you can see the research prompt that we have. So we're basically saying that if you have any questions, you have to provide a detailed, comprehensive answer to the question that is there.

**[43:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2615s)** Uh, focus on only official authoritative references and, you know, make sure, um, you're including, um, all the relevant details as possible, and make sure to cite your sources clearly.

**[43:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2626s)** Um, so, you know, this is the prompt that we're using for the deep, um, research tool that we have. And then, uh, we're just calling the Gemini API here, and we're getting the, um, answer text and the sources.

**[44:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2640s)** Um, then, um, in this part of the code, we're just, um... So I mean, every time you get an, uh, um, sources from Gemini API, it's not in a structured form.

**[44:10](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2650s)** So here you're-- we're just like trying to structure it in a better way. I'll show that to you when I resu-- Sorry, when I run it, you'll see that, you know, we get the output in this structure where we get the URL, we get the title, and we get the snippets and, you know, finally we are returning

**[44:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2664s)** the research results. So, you know, this is the-- this is all the details about our first tool. Uh, but going on to our second tool, which is the YouTube video analysis.

**[44:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2675s)** So this has also got the same structure as, um, the, uh, the deep research tool that I showed you. So three things. The first is, um, the name of the tool.

**[44:44](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2684s)** Um, the second is, uh, the arguments that it is using. So even in this case, it is using the working directory and the YouTube URL, and then the details about the tool, um, you know, what it is doing, and the details about the arguments that we have.

**[45:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2700s)** And then we're just returning, um, the execution of the tool. So going into more details about what the analyze YouTube video tool looks like. Um, so here is the implementation for that.

**[45:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2713s)** Similar to what we did for the deep research tool, we're, like, validating all of the paths here.

**[45:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2719s)** Um, and then, you know, we're taking out the v-- uh, YouTube video ID using this get video ID, ID function. If you do not get the, you know, video ID for the YouTube URL that we have provided, uh, we get, um, you know, we, like, try to sanitize the result and get the video ID.

**[45:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2736s)** Um, and then, you know, we're calling... This is the line where we're calling the Gemini API and, you know, similar to the deep research tool, we're returning all of these different details so that, you know, we can keep track of the things.

**[45:50](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2750s)** We can see what is the output that we have got. And let's go into the analyze YouTube video, um, implementation.

**[46:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2760s)** So, um, you know, similar to the deep research tool, we have a prompt for the YouTube transcription, and here is the prompt that we've written. So, um, so, you know, we're just saying that you have to...

**[46:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2772s)** This is basically guiding, uh, the Gemini API to give us the transcript in a certain format and, uh, you know, give us all of the instruction and the details that we want in our output.

**[46:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2783s)** So, um, for this part, um, so here we are, uh, you know, dividing our requests into two parts. Um, the request that we're sending the Gemini API. In the first part, we are sending the file...

**[46:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2796s)** Sorry. In the first part, we are sending the URL that-- the YouTube URL that we have as a file URI, and in the second part, we are sending the prompt that I showed you.

**[46:45](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2805s)** And, you know, this is, like, a very cool thing. So, um, if you, um... So Gemini is a multimodal model, and it actually-- Once you send a YouTube URL as a file URI, it actually sees the video.

**[47:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2820s)** So it goes through part by part. It doesn't access any sort of transcript. And that's why when we'll be running the, you know, um, video, YouTube video analyzer tool, you'll see that it takes, like, two to three minutes because, you know, it is actually going through your entire video.

**[47:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2834s)** So it is, like, really multimodal. Um, I mean, in here we are, uh, you know, like, sending the, um, request to Gemini and once we get the output, we try to, like, clean the, um, output that we are getting in a certain format and then, you know, um, outputting it and, like, saving it in the .memory folder

**[47:34](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2854s)** that we get. Finally, coming back to, um, the final tool that we have, which is the compile research tool. So what it basically does here is, um, it returns and compiles all of the results that we get from the previous two tools.

**[47:50](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2870s)** If you go here and see the implementation for the compile research tool, you'll see that what it is trying to do is it is trying to write to the, um, output research.md file, and then it gives us, like, a success status or a re-- uh, or a return message.

**[48:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2885s)** Um, so, you know, we have seen, um, how we have registered the tool in the MCP server. Similarly, we've got the, you know, code for registering the resources. So, um, you know, here is all the, all the things that we are sharing with the, um, agent as resources.

**[48:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2903s)** So basically, what is the name of the server that we have, the version that we are using, what sort of Gemini model are we using, what is our YouTube transcription model?

**[48:32](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2912s)** And all of these different details are being provided, um, to the agent using resources and Then, um, the MCP prompt. So, you know, um, this is how we have registered the MCP prompt.

**[48:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2926s)** So, um, basically we're returning something called workflow instructions, and this is the detailed prompt that we have written. So basically, the-- in this prompt, we are telling the agent that these are the tools that are available to you, and, you know, you can use this workflow to use these tools and, you know, some additional details about like

**[49:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2945s)** the working directory and where all of the results should be stored. So, you know, this is our detailed prompt, um, that we're giving to the in, um, agent. Awesome.

**[49:15](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2955s)** So going back, um, you know, this is like the... Oh, sorry. One more thing, uh, I wanted to highlight here is that this is our env, uh, file. So, you know, this is all being accessed as resources, but this is where you'd have to add your Google API key.

**[49:31](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2971s)** You can add the Opik API key if you want any sort of observability. Um, but this is the, um, env file that we have. Additionally, uh, apart from that, you know, we have the scripts here, which are like, um, you know, helping us with the code throughout and, you know, these are like scripts, um, we have written

**[49:49](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2989s)** additionally, um, to manage, uh, some of the utils.

**[49:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=2994s)** Um, so... Sorry, yeah. Going back, um, so now we have the entire architecture there. And so how do we exactly connect it with, um, our agent harness? In our case, this is Claude Code.

**[50:08](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3008s)** Um, so this is a very, um, you know, straightforward way. For Claude, you just need to create, um, an .mcp.json file in the project root and, you know, give it a command like this.

**[50:21](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3021s)** Um, and then for our case, we are running the MCP, uh, locally. You know, we're not hosting it anywhere. It's being run locally, and it's using standard in, standard out.

**[50:32](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3032s)** So for communication, so, you know, this works. But in case, you know, your MCP is hosted elsewhere, you would need an URL like, you know... Um, Notion is a very popular example.

**[50:42](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3042s)** Notion has its own hosted MCP. You can a- have access to it by getting the URL. So this part of the code would be changed slightly. Instead of putting the uv command, you would be, um, you know...

**[50:53](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3053s)** Instead of putting the uv command, you would have that URL here. Um, and you can connect with the, you know, any MCP that is available, Snowflake, Notion, anything that you want.

**[51:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3063s)** Uh, one more thing that I would like to highlight here is that, um, as I said at the beginning of my talk, we're using Claude Code as an agent harness.

**[51:10](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3070s)** You can use anything that you want. You know, uh, if you like Copilot, you can use it for this. Um, you know, any, um, sort of agent harness you wanna use, you can use it with that, but this is, um, for Claude Code.

**[51:22](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3082s)** Okay. So let's see where that file is. So it's in the... So you have to create that .mcp.json file in the root directory. And this is, um... I can explain it to you.

**[51:31](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3091s)** It's a very simple thing. So here we have, um, you know, the name of the MCP server we have. So, you know, it's deep research. And this is the command that we have.

**[51:42](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3102s)** So we are using uv because it simplifies everything. So, you know, any sort of, um, a virtual environment that you're creating, any sort of things, packages that you're downlin- downloading, it's all being handled by uv, so you don't have to do anything.

**[51:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3115s)** And, you know, then we have, um, this command, which is basically running the server file that I showed you couple of minutes ago. So it is just doing that.

**[52:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3123s)** So Claude runs the server file as a subprocess locally. So our server is running locally. And this, this, um, entire code is, um... Sorry, this entire command is only doing that.

**[52:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3136s)** It says run fastmcp, run and, uh, path to the server file that we have. And this is the environment file that I told you that you're supposed to create.

**[52:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3146s)** Okay. So, um, you know, now, um, it's time to see, um, how the code works.

**[52:34](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3154s)** Um, okay, cool. Um, so I would go to Claude.

**[52:45](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3165s)** Um. Uh, sorry. Okay. So if you go to Claude and you do /mcp, uh, you can see that I have two servers here. So, you know, because of the .mcp.json file that I have, um, you know, it was automatically able to, um, detect both the agents.

**[53:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3183s)** Uh, so we'll just be seeing the deep research agent right now. And, um, you know, this is all the details. You can see the command. You can see the arguments that we have.

**[53:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3192s)** You can see all of the capabilities that the server is exposing. So, you know, you can just do view tools and, you know, you can see all of the details about the tools.

**[53:20](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3200s)** So, you know, the tool name, the description that I showed you, all of the arguments, the parameters that we have. You know, similarly for all of the other tools, you can see all of the details here.

**[53:31](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3211s)** Um, now, uh, you know, I'm gonna try to, um...

**[53:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3216s)** Sorry. I'm gonna try to, you know, run one of the tools and see, um, how Claude does it. So I've already written out this question. This was, uh, from a previous AI talk about, um, AI agents.

**[53:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3232s)** Um, so I'm gonna just tell it to analyze this video, uh, for me, and it should automatically be able to detect, um, the tool that we have, uh, that is being exposed by the MCP server.

**[54:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3246s)** So you can see here that, uh, you know, it has automatically picked up the tool that we are exposing and, uh, and it is, um, you know, it is, uh, trying to use that.

**[54:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3257s)** And on the side, um, you know, you can see that there's a .memory folder that I told you, you know, where we are tracking all of our results. It is being created, and it's gonna write, um, the transcript to the...

**[54:29](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3269s)** Um, sorry, write the transcript to this, uh, file. So as I told you,

**[54:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3275s)** um, Gemini is watching or like analyzing this video in real time. Um, that's why it's taking-- it's gonna take like a couple of minutes, uh, for it to like produce the transcript.

**[54:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3286s)** Um, so Yeah. Uh, so basically every time you get this question, um, you know, Claude Code tries to see what it can do, what, um, tools are being available, and, you know, then it sends a request to the MCP server can...

**[55:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3303s)** that can you please execute this tool? And once, um, the MCP is, like, MCP executes the tool, it sends the results back to Claude Code, and then it further analyzes that result.

**[55:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3316s)** Um, so we can wait a minute for that.

**[55:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3324s)** Sorry. Yeah. So it has created this markdown file. So it says that this video is from, um, you know, the AI Engineer Code Summit. It has provided me all of the details and, um, you know, it, it is, like, pretty good detailed transcript that we can see here.

**[55:45](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3345s)** And, you know, it also gives, um, uh, you know, gives its input at the end. Plus, I also, like, really like this thing that, you know, we are storing all of the transcript, but it gives you, like, a really neat summary at the bottom where it says, you know, what were the key ideas that were shared in

**[56:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3360s)** the video and, uh, you know, so... And it says that, okay, the transcript is here. So, um, you know, this is, like, a short example of how we could, um, you know, run and see one of the tool if it's, uh, if Claude is able to s- um, run that or not.

**[56:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3374s)** And now, uh, I will try to, um, you know, run the entire pipeline again.

**[56:22](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3382s)** So, sorry. Uh. Okay. So I've already written a question for that.

**[56:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3399s)** So I'm telling it to do an end-to-end research and...

**[56:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3414s)** So, um, now I'm trying to use the deep research tool that I have and the YouTube video tool that I have, and trying to see, um, you know, how it runs both of them together.

**[57:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3425s)** So, um, it says that, um, it is trying to, um,

**[57:10](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3430s)** it is trying to do the analyze YouTube video part first.

**[57:21](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3441s)** So, um, when you have like a, you know, like a big question like this, the entire workflow, how it works is Claude breaks down the question into, like, different parts and then sees which tool it needs.

**[57:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3453s)** So, you know, it has like an entire reasoning going on that, okay, you know, if these are the sort of tools that I have available, I need, um, the YouTube, um, analyze YouTube video tool for analyzing the YouTube video.

**[57:44](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3464s)** I need the deep search tool, uh, de-deep research tool for the first part of the question. So it's gonna divide it into two parts and then try to call, like, both the tools.

**[57:53](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3473s)** Um, okay, let's see. Yeah. Sorry, it usually takes some time for it to...

**[58:11](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3491s)** Can I ask a question while filling the gap?

**[58:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3493s)** Um, sure.

**[58:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3494s)** Um, uh, very clear with the design of the old MCPs. Have you guys thinks about the difference between MCP and skill and whether this helps any from actually-

**[58:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3504s)** Yeah, I'm actually gonna talk... That's, that's the next part. I was, uh, trying to remove the skill initially when I, uh, moved it to the temporary folder so that it doesn't pick up the skill, 'cause it, it tends to do that as well.

**[58:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3515s)** Oh. Uh, my, my question was more like in the whole MCP, the deep research-

**[58:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3519s)** Yeah.

**[58:40](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3520s)** ... have you thought about actually building the whole deep research as the skill rather than MCP?

**[58:45](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3525s)** Not about that. Just the prompt part though.

**[58:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3528s)** Okay. You haven't thought about actually-

**[58:49](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3529s)** No.

**[58:50](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3530s)** ... whether the skill can actually do all of these things.

**[58:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3532s)** Not... So I mean, for us, we're using, um, the skill and replacing the prompt part. So, you know, trying to use that entire thing. I'll tell you, like, just in a minute.

**[59:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3542s)** I, I think that might clarify your question. Um, so I mean, here it gives me, um, you know, it is like, um, analyze the YouTube video again. It didn't give me the entire answer for the first part.

**[59:15](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3555s)** Uh, but yeah, I mean, I th- I think it just, uh, uh... Just give me one second.

**[59:27](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3567s)** Wait. I have to clear the context of Claude 'cause it tends to, um,

**[59:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3575s)** use whatever I asked it previously, and I also had to like, uh, delete the memory folder.

**[59:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3583s)** Um, so till the time, you know, this is, um, you know, running and, um, generating research for us. Um, sorry. Um, till the time it's like running and generating research, I could talk about the next slide that we have,

**[59:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3596s)** um, which is the agent skill. So, um, I'm sure all of you must have heard a lot about, um, you know, agent skill. It is very popular right now.

**[1:00:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3605s)** So, um, this is, uh, basically a compact, concise way of, you know, telling agent about capabilities and workflows and, um, you know. So basically, tools do the work, um, and, um, you know, the skills provide you the way to do it.

**[1:00:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3624s)** So, um, you know, we talked about the entire prompt that I showed you, uh, you know, the workflow prompt that we have. Um, in that, you know, we were, um, telling, um...

**[1:00:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3636s)** Sorry. We were telling, um, our agent that, okay, you know, these are the tools that are available and this is how you should execute them. But instead of, you know, writing it in the prompt, we can instead create a skill out of that And what is the benefit of doing that?

**[1:00:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3651s)** You know, when one thing is already solving the problem, why should we create another one? The reason for that is, um, that, um, skill have something called progressive disclosure.

**[1:01:01](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3661s)** So when you, uh, you know, when, um, like I did, um, you know, f- when I showed you... Uh, I, I'm gonna show it to you in a minute.

**[1:01:09](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3669s)** When you load the skill, so, you know, when Claude just like shows you the skill, um, it doesn't load the entire information. It is only, uh, load the name and the description of the skill.

**[1:01:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3679s)** Once you run a query, it's gonna load the entire thing, and once that query is executed, it is gonna wipe off everything. So, you know, it is not gonna be there in the context.

**[1:01:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3688s)** Whereas when you're using prompt, um, you know, everything is gonna be there in the context. It's gonna pollute the context and so, you know, you'd wanna avoid that. So, you know, um, skills are a very clean way of, you know, doing that, and it is also very shareable 'cause, you know, we internally write a lot of skills

**[1:01:45](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3705s)** for our team and like share it with each other. So it's a very, um, you know, um... It's a concise, shareable way, and it's more maintainable 'cause, you know, you can check it into GitHub.

**[1:01:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3714s)** You can... It's like your go-to place, and you can, um, do the entire thing there. So, um, um,

**[1:02:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3723s)** okay. So we have the results for this, but before that, I would just like to show you how we have written the skills.

**[1:02:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3743s)** Okay. So I mean, we've written the research skills, so this is replacing the prompt that we have. Um, so here we have to write the name, um, of the skill that you want.

**[1:02:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3756s)** You need to write the description. So why this description is necessary? Because when, um, your agent is trying to, you know, match a query to, um, a skill, it is gonna look at this part of, um, you know, this part of the skill.

**[1:02:49](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3769s)** So you need to have like a good description here. And, you know, then this is called the front matter, which is loaded, and then, um, this is like the rest of the part of the skill.

**[1:03:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3780s)** So in our case, you know, we are reusing the research workflow, uh, prompt that we had instead of like writing all of the details in here. We... You can do that, but it's a design choice for us, and, you know, this is like the rest of the body for the skill.

**[1:03:15](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3795s)** Okay. So now how could you see all of those skills, and what do I mean that it only loads the front matter? So if you go to Claude again, and if you do...

**[1:03:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3805s)** Oh, sorry. Uh, /clear. If you do /skills, you'll be able to see. So these are some of the skills that I've already downloaded, and these are the project skills that we have created, so particularly the research skill that I was talking about.

**[1:03:42](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3822s)** And, um, y- and, um, so every time you do this and you see this, only the front matter is loaded, not the entire description, right? And you can actually, if you wanna use this, you can just do something like this, or Claude can like automatically pick up, um, the skill when you ask it a question.

**[1:04:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3842s)** Um, now I'm gonna try to ask it the same question I was trying to ask, um, the MCP, um, with...

**[1:04:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3854s)** Okay. So I'm gonna ask it that it researches what an AI agent skills are and then also analyzes the YouTube video for me.

**[1:04:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3868s)** Yeah, so it is loading the research workflow prompt, and it is able to do that because our server is running locally, and that's why it's able to read the prompt because they're all in the same folder.

**[1:04:40](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3880s)** And now it has started to do a deep research. You can see here. Oh, sorry. Um...

**[1:04:50](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3890s)** Okay. So, so it has created, um... So it is running, uh, you know, the deep research here, and then it has run like... First- firstly, it ra- ran the analyze YouTube video tool, then it is running the deep research tool.

**[1:05:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3907s)** Um, and I think one amazing thing here that I would like to highlight is that the initial query that I had was, um, you know, can you, uh, give me details about what are agent skills?

**[1:05:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3919s)** And every time, you know, our agent harness identifies the gap in the output that it gets. So in my initial question, it is gonna identify all of the gap that exists, and then it's gonna ask a different question every time to fill that gap.

**[1:05:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3933s)** So, you know, it is doing all of the reasoning behind the scene and making sure, um, you know, all of those gaps are filled in the, um, you know, research that we're trying to do.

**[1:05:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3943s)** Um, so yeah. I mean, it's-- it usually takes around two to three minutes for me to like run this entire output. Um,

**[1:05:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3957s)** s- let's see.

**[1:05:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3959s)** Maybe a follow-up question.

**[1:06:01](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3961s)** Sure.

**[1:06:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3962s)** Um, why both skills and MCPs then? 'Cause you could wrap all of this into the skill.

**[1:06:08](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3968s)** Yeah. Um, so I mean, um, we built it originally with, you know, the MCP portion of it, and now, you know, we are like transitioning, but, you know, we wanna like keep our original code and, um-

**[1:06:22](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3982s)** So your view is it can be replaced, I guess.

**[1:06:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3985s)** I mean, not the server part, but like the prompt essentially that we have, we can replace it with skills.

**[1:06:32](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=3992s)** But why not? Like, I, I, I think the whole MCP kind of workflow can be embedded in skill so that the whole code itself with the harness can literally just run it as you expect it.

**[1:06:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4003s)** Yeah, but I mean, we have a lot of detailing and different components-

**[1:06:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4007s)** Yeah

**[1:06:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4007s)** ... within the servers. That's the reason we wanted to like maintain that.

**[1:06:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4012s)** So it's more like comp-

**[1:06:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4012s)** Yeah. Yeah. It's, it's, it's, it's more of the complexity in that case. That's why we wanna, like, maintain that. Um, so here we can see, um, you know, we've got the output of the video, and now we're, we're just gonna wait for it to, like, produce the output for the MCP file.

**[1:07:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4046s)** Perfect. So, you know, here you can see we've got, um... This was my initial question that I asked it, and, you know, it has given me the answer for that.

**[1:07:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4055s)** And this is, like, the first run that we have had, and now it's like, you know, doing like more research on that because it, um, you know, gave us an answer, but it identifies some of the gaps in that.

**[1:07:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4068s)** So, um, this is the second query it ran, and this is like a different question you can see here, right? So it ran two queries, and it is like, "Okay, you know, this is good enough."

**[1:07:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4079s)** And then it says, um, "All three research tasks are complete- completed. Let me run one more targeted query and then complete everything." So, you know, that's why we wanted, um, you know, all of the reasoning to be done by agents 'cause, you know, this is something a human would do.

**[1:08:15](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4095s)** 'Cause if you're reading an article or if you're doing any sort of research, you try to identify the gaps and, like, try to fill it with that. So, you know, that's what it is trying to do, and that's why we needed all of the brain, um, and, you know, are trying to utilize that.

**[1:08:27](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4107s)** So, you know, this is like the third query that is, it is running for me.

**[1:08:32](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4112s)** And then finally, we expect it to, like, create like a compiled report, uh, which is gonna be, um, any minute.

**[1:08:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4123s)** Mm.

**[1:08:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4127s)** Can I ask a question?

**[1:08:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4128s)** Sure.

**[1:08:49](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4129s)** Um, it seems like the identity of Quokka comes from 2025. Do you have an idea of why the pipeline... I mean, Claude Code knows the date. So why is it asking queries about the latest skills architecture in 2025?

**[1:09:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4147s)** Um, I think, um, I mean, that is like intern-- I mean, we would have to, like, see the observability for that and, like, check and identify why it is not, like, seeing the latest, um, code.

**[1:09:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4157s)** But we also have given it a video from 2025, so I think, uh, maybe it's because of that. So the video that I sh- um, asked it to, like, transcribe, it is regarding that.

**[1:09:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4170s)** But I think, um, to probably answer that better, um, I would, like, go into all of the observability, uh, part of the code that we have and, like, see what is going on there.

**[1:09:42](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4182s)** Um, so, you know, finally, it's asking me if it could create a markdown file for me.

**[1:09:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4188s)** And so here is the research.md file that our final tool creates. And, uh, you know, it is, it is really detailed. It has got all of the comparison tables, and it has got all, like, all of the details.

**[1:10:04](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4204s)** So, you know, I think, um, this is like a really nice way to compile, um, everything that we have gotten so far. And, um, it also, like, compiles and adds the YouTube video link that we have, uh, sorry, video transcript that we have at the bottom.

**[1:10:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4218s)** Um, so yeah. Um, thank you so much, everyone. Um, now I'll hand it over to Paul. [audience applauding]

**[1:10:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4228s)** Awesome. Thank you, Louis and Samridhi, for those

**[1:10:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4241s)** great slides, and just give me a second to set up everything over here.

**[1:10:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4257s)** Okay. So now we are moving to part three of this whole system, which is the Linkin- LinkedIn writing workflow, which basically transforms this research from deep research agent to polished posts that pass slop detectors, so we can transform all of you into LinkedIn influencers.

**[1:11:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4277s)** Okay. So just like a high-level overview, this is our full system, uh, architecture, right? So we did... We already implemented the research agent which outputs this research.md file, which will be as input to the writing workflow, which on top of that has as input the guideline.md file, which basically is a fancy way to put,

**[1:11:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4301s)** uh... It's a fancy way of the user input, and this is how we will model the user input to guide the generation process, and the final output will be, well, the, the LinkedIn post, right?

**[1:11:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4314s)** Okay. Now let's actually zoom in into the, the architecture, which is split into three big pieces. So the first one is where we build up the context, and ultimately we, we end up with the big system prompt.

**[1:12:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4327s)** We-- 'Cause remember, this is... Ultimately, this is not an agent. This is just a workflow. Because in reality, like to write a piece of content, regardless of what it is, a LinkedIn post, a video, or an article, you don't really need agents, right?

**[1:12:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4344s)** Because as Louis said in the beginning, this process can be... It's very static. You always kinda go through always the same steps, so an agent will just make it everything a lot complicated.

**[1:12:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4356s)** Of course, you can put agents in some parts of it, but we won't show that into this, um, into the, this workshop. So the first part is to load the context, which is, as I said, the guideline.md file, which is the user input, the research, and then we have some static files, the profiles, and a few

**[1:12:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4375s)** short examples which I will dig into a More detail a bit later. So we take all of these, build the system prompt, and then pass everything to the LLM.

**[1:13:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4386s)** So this is phase two. So, so far nothing fancy. We just basically create this huge system prompt and call the LLM to create the fir-first draft of the post.

**[1:13:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4397s)** And then the last phase is to apply the evaluator optimizer loop, which is probably the most interesting part of this, where we let the LLM to create in a loop reviews and edit the post a, a couple of times, right?

**[1:13:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4413s)** So this is super important because in reality, you can apply this not only to LinkedIn posts but to like any type of content, like starting from video transcripts to reports, financial reports, medical reports, uh, even articles or like book chapters or very detailed article lessons as we did in our course where we needed to follow like text

**[1:13:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4437s)** snippets, images, code snippets, references, and all these little details that LLMs usually sometimes get right, but most often don't get right. And even if they get right 80% of the time, it's annoying to manually go and fix that, right?

**[1:14:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4453s)** That, that's the whole point. So all of this is automated end-to-end. So we'll dig again into this process in more depth later on. So this is like just like one of our examples.

**[1:14:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4466s)** So th- this is the beginning of a LinkedIn post that we asked to generate. And

**[1:14:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4473s)** just for fun, I just want to copy this post, so it's the exact same post,

**[1:14:38](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4478s)** and put it into this like pretty popular slop score detector.

**[1:14:44](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4484s)** So you can trust me that this actually works [chuckles] and hit Analyze. And yay! No, not, not slop.

**[1:14:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4494s)** And this is actually lower and less sloppy than a human. [laughs] As you can see, it's over there on the bottom. Of course, not all the posts are this, uh, not sloppish, but most of them are, are really good and that they sound, uh, human.

**[1:15:11](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4511s)** But remember, this is LinkedIn, uh, language, so we need to sound a bit like LinkedIn, right? But ultimately, as you can see, it doesn't have any em dashes, any weird, uh,

**[1:15:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4524s)** adverbs, verbs and things like this. It can be read very, very nicely. The, the structure i-is well... It's skimmable as we would like for LinkedIn and things, things like that.

**[1:15:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4536s)** You, you can check the full, uh, post, uh, at this link in the GitHub repository and also try, try the slop test yourself if you want using that link.

**[1:15:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4546s)** Okay. So now let's start to dig deeper into the first phase of this, this, this workflow, wh-which-- where our core focus is understanding how we can actually control the generation, right?

**[1:15:58](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4558s)** Because as Louis said in the beginning, we don't want just to write, "Hey, I want a LinkedIn post on topic X." We actually want to dump our ideas, values and thoughts into that post so it actually sounds like us. [clears throat]

**[1:16:11](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4571s)** So the first trick is actually to structure this guideline, which is the user input, uh, and structure it more than just write me a post on X, right? So this, this actually guides what we write, what we want to write.

**[1:16:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4586s)** So usually what we did, we created a template for this where we need to fill in such as

**[1:16:32](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4592s)** what topic we want to address, what angle we want to address, some key points we want to address, the narrative flow and, and, and things like this. And this is the only piece that changes from post to post.

**[1:16:44](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4604s)** So basically from the whole system, this is one we need to write ourself as a human as input to write a different post. And yeah, as I said, this is dynamic and changes.

**[1:16:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4616s)** Next, the... And again, you, you can see an example here into this example from the repo along many others, but I will, uh, show them a bit later.

**[1:17:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4627s)** So the second trick is to add these writing profiles, which basically tell the LLM how to write this post, right? Because i-in reality, you don't really want the LLM to just do its own thing.

**[1:17:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4639s)** You want to guide it. And these are static because, as I said, with the guideline you, you, you define what you want to write and this, this is how you define how you want to write it.

**[1:17:29](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4649s)** It's basically the styling layer on top of it.

**[1:17:34](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4654s)** And we, we mainly created three profiles with-- which by theirselves are mark-markdown files, which are the structure profile, which bas-- where basically we define things such as how many characters on average a LinkedIn post has, like the, the core structure of a LinkedIn post.

**[1:17:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4671s)** We want the hook, like the body, the call to action. Also the terminology... For the terminology, we define things such as the active voice and the AI slop words and expressions that we want to ban.

**[1:18:04](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4684s)** And un-unfortunately, [chuckles] this is all you can do. You just need to keep track of a huge list of delve, tapestry, vibrant, and all those verbs that we love, uh, and just kindly ask the LLM to not use them until you start using them as a human as, as well. [laughs]

**[1:18:21](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4701s)** And the last one is the, the character profile, which is kinda static, but you can also configure it. For example, in our writing workflow, we actually configure it under my, uh, Paul Iusztin biography, right?

**[1:18:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4715s)** So it knows a bit of... about me, like how I want to write, how I, how I like to write, my style and, and things like this. So this is how you can add a bit of personality to, to it.

**[1:18:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4727s)** So again, we put all of this in-into the system prompt plus the guideline that we defined before. And you can see these are static. So as I said, we define them just once and you can access them under Writing Profiles and look around the...

**[1:19:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4742s)** There are, I know, markdown files of a few hundreds of lines of, of, of words, right?

**[1:19:10](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4750s)** So the last trick is actually to add few-shot examples. So this is nothing fancy, but in reality, the hard part is actually to get them, right? Basically, this is, uh, under the data collection part of your system.

**[1:19:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4763s)** And in our particular use case, we added kinda three LinkedIn posts from, from, from my writing. And the, the key idea is to use high-quality and representative, uh, few-shot examples and make them as varied as possible in things such as topic, length, structure, and so on and so forth.

**[1:19:44](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4784s)** And one question I, I think many people are curious about is why three LinkedIn posts? I know three is a magic number, but in reality, I just guessed it.

**[1:19:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4796s)** And the thing is that with few-shot examples, because you always pass them in your system prompt, you want the lower number possible that gets the job done. So usually people tell like three, five, 10, 20 few-shot examples, but usually you want to start with a bigger number and trim down that as much as possible to...

**[1:20:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4816s)** until it works. And when it stops working, you put, put that back in and, uh, because you want to keep the, the idea is that you want to keep your system prompt with the few-shot examples as small as possible because,

**[1:20:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4830s)** well, you always pass that to LLM, which translates to more cost, more latency, and even degradant, de-degradance in performance because the, the context grows.

**[1:20:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4843s)** Okay. So for, for that, we-- I made available a dataset in the GitHub repository where I extracted like, uh, 20 random, um, LinkedIn posts from, from my po- profile that are more, uh, that got more, more traction.

**[1:20:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4859s)** So I use that as a dataset for, uh, this writing workflow and further down the line to configure oth- other things. And one thing to, to, to highlight is that probably the only way to reduce this load on the system prompt with few-shot example is through fine-tuning, but that, that is often overkill and adds a lot of

**[1:21:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4883s)** friction into your, your, uh, tech stack. So the last part of the system is the evaluator/optimizer pattern, which probably is the most, uh, uh, fan-fancy one from, from, from all of this.

**[1:21:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4897s)** And basically it contains two LLM calls, and this is really important. It con-contains two different context windows, right? We have the, the writer and the reviewer, where basically the writer first writes the draft and the reviewer with a complete different context window takes the draft and, and reviews it.

**[1:21:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4917s)** And this is super important to like avoid bias, uh, because LLMs usually tend to be biased in liking what they already written. So by just putting that into a completely new context window can, can, can remove that bias.

**[1:22:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4932s)** So basically how, how this works, the reviewer checks adherence of, of the draft against to the guideline, which is the user input, against the research, basically to remove hallucinations, and against the profiles, those structure, uh, terminology, and character profiles, so we ensure that it adheres to it.

**[1:22:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4953s)** And then the editor, which is often the writer itself, applies the reviews, and then we run this loop in our examples three, four times to basically write the post, review it, edit it, optimize it, and so on and so forth, similar to like a fine-tuning optimization loop.

**[1:22:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4971s)** And a few tricks here that we observed over time is that

**[1:22:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4975s)** just by keeping in our, uh, working directory all those versions, it helps because writing is subjective, and often if you apply this, uh, reviewer too aggressively, it, it, it, it might make it...

**[1:23:09](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=4989s)** You might n- just not like it, you know? So you want to look around the last versions and pick, pick the one that you like the most. And again, because writing is subjective,

**[1:23:20](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5000s)** usually the evaluator/optimizer patterns work with a score. So basically the reviewer gives a score to the input, and you loop until you reach upon a specific threshold. But because creative work is subjective, that threshold is very hard to, to, to quantify, right?

**[1:23:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5019s)** And this loop becomes very noisy and not reliable, and we, we realize that it's just easier to just put a fixed number of iterations and let the user run these iterations again manually if he just wants to.

**[1:23:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5034s)** And now let, let's dig a bit deeper into how the reviewer works. So basically as input, it has the current state of the post.

**[1:24:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5043s)** Next, as context, it gets the guideline, the research, and the profiles, which basically it, it, it's what the writer needs to look around and they are basically the rules the writer needs to, to follow.

**[1:24:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5058s)** And the outputs is actually a set of Pydantic objects, right? And I think this is the most interesting part here is that we actually constrained LLM to output a list of structured objects, and this is powerful because if you give a Pydantic object to an LLM, Pydantic objects have this property where you, you can put a field

**[1:24:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5079s)** under each attribute and actually explain what that field means. So basically this is a prompt engineering technique whi- which guides the LLM a lot better into actually understanding what each attribute of the return object actually needs to contain.

**[1:24:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5095s)** So for example, we-- our review model has this profile location and comment attribute, and an example is, uh, an example output is, for example, it

**[1:25:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5107s)** We violated the terminology profile on paragraph two, where the LLM used it-- used the leverage banned term. And like this, we-- the editor, when it gets these reviews, will understand exactly what, what it violated.

**[1:25:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5125s)** And we-- From our test, we realized that it's a lot easier to use this structured, uh... Actually, it's a lot more performant to use the, these structured outputs than just letting the LLM, I don't know, spit out whatever it wants.

**[1:25:42](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5142s)** Again, you, you can check this code, uh, uh, within this Python file. The code itself i-is pretty simple, so unfortunately, I won't have time to dig too, too deep into it.

**[1:25:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5155s)** And now on, on the editor part, basically it gets this list of Pydantic objects and the current state of the post, and also it gets all the context that the writer initially it has, because the editor is actually the writer itself, right?

**[1:26:11](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5171s)** This is similar to how a team of writer and editors will work. I write something, I give it to a, a team of editors, I get the reviews, and I, I apply them.

**[1:26:21](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5181s)** And another important thing is that reviews are not created equals, right? Especially people like to, to, to, to give reviews on, on everything usually, and this also is true for the LLMs.

**[1:26:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5196s)** And because we loop for a couple of times, we realize that it's super important to put a priority on them. So usually we always want to prioritize the guideline first, which is the user input, then the research, and then the profile.

**[1:26:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5212s)** And this is super powerful when, uh, those, those reviews clash on the same, uh, paragraphs or on the same sentences and things like this. They let me know what to pick up and what to apply.

**[1:27:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5227s)** Okay. Again, you, you can check the system, uh, the prompt, uh, uh, within this Python file, within the repo.

**[1:27:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5236s)** And here is a concrete examples where we can see the post V zero, which is basically what the LLM spits out, uh, before the evaluator optimizer loop. And this is how it looks like after four, uh, reviewing iterations.

**[1:27:31](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5251s)** So we, we can see that the text is nicely formatted for LinkedIn. Al-also, like the first sentence, which is the most important, is a lot-- is punchier and, and things like this.

**[1:27:44](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5264s)** This, this is valid also for like the first part of the post and also for, for the second part, part of the post. Again, it looked at... It modified the structure, the wording, everything to look more on,

**[1:27:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5276s)** uh, to look more, uh, about something that you would expect on, on LinkedIn.

**[1:28:03](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5283s)** And again, you, you can check the whole post and all the versions from zero to four, uh, within the examples directory.

**[1:28:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5293s)** And ultimately, let's-- let me actually show you [chuckles] how this directory looks like. So to test this code, you actually have three levels. So I created a simple make command just to check that everything works.

**[1:28:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5306s)** So no-- nothing crazy here. If this works end-to-end, it means your code works locally, or you can pass that to Claude Code to, to, to make your code work.

**[1:28:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5315s)** Uh, so we serve similar to how the research, uh, agent works everything to an MCP server prompt. And then we coupled-- we connected this MCP with, with a write post skill.

**[1:28:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5331s)** And the thing is that this takes like three, four minutes to run, so I already,

**[1:28:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5339s)** I already ran it to avoid wa-wasting your time. But here, here is how you can run it. So basically, you take this write post skill

**[1:29:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5353s)** and just ask the LLM, um, we take, for example, the same example that, that, that we took. We cop the-- copy the relative path, and we ask it to use the guideline from this dir.

**[1:29:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5370s)** And then basically, it will, it will know to pick up the guideline and the research associated with it and, and, and write a post. And the output is

**[1:29:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5381s)** here. As you can see, we have the four, the four versions of the post... Actually five versions of the post, and also the guideline, which I think is the most interesting one.

**[1:29:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5396s)** So basically, as you can see, instead of just like kindly asking LLM to write about something, you need to be very explicit about what you want from it. So you need to put an angle, the target audience that you want, uh, key points that you actually want to cover, the tone, and things like this.

**[1:30:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5413s)** And al- actually, a constraint of characters that overrides like the, the, the other profiles that are static. So encodit-encoding in the system prompt that within this guideline, you actually can override like the default profiles if you want something different.

**[1:30:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5428s)** And basically here you can go wild and input a-anything you want. But I just wanted to highlight, like you actually need to put in some effort to, to think it through, you know?

**[1:30:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5437s)** You cannot just fully automate, uh, everything if you don't want to sound like true AI slop.

**[1:30:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5446s)** Okay. And on top of this, we actually have like a small image generator. We haven't put a lot of effort into this, but th-this prompt actually generates the post using this writing workflow and then asks another tool to automatically generate an image for, for, for that post.

**[1:31:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5467s)** Okay. So now to move on So just to wrap up on what we build on the writing workflow, we, we build this writing workflow, uh, pipeline that generates reviews and edits the, the post, which again, you can apply to any type of content.

**[1:31:28](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5488s)** We tested it with almost e-every type of content, and it works really well.

**[1:31:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5495s)** You just need to adapt basically the, the profiles, the examples, a-a-and things like this.

**[1:31:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5503s)** And then we learn, like, how to control the generation, the guideline, the profiles, and the few-shot examples. Again, for different, uh, content types, you will need to adapt these.

**[1:31:54](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5514s)** And then how to serve everything as an MCP server and skills. And yes, for this local example, you could do everything through skills. You don't really need MCP servers to make it work.

**[1:32:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5526s)** But from my experience, MPP-- MCP servers help you distribute logic, uh, a lot easier because skills are like your local setup, your, your local hacked setup that works great for you.

**[1:32:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5539s)** But if you want to distribute business logic,

**[1:32:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5543s)** you don't really want to ask someone, "Hey, download those skills. Uh, in-install these uv dependencies over there. Plug in those CLI tools. Oh, no, you also need those credentials."

**[1:32:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5555s)** And it quickly becomes a mess to distribute this at scale. And MCP servers so-solve that problem, and skills can help you personalize how you use that. Or basically, if you want a skill to be more than a prompt and actually run that code, it works, but it can become a, a quick mess to set it up if

**[1:32:53](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5573s)** it's too complicated, right? Uh, so now let's move on to part four of this system, which is observability, more exactly monitoring and ev-evals.

**[1:33:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5586s)** So we will use the writing workflow as an examples for evals, and we did monitoring for, for both.

**[1:33:14](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5594s)** Uh, so for monitoring, we will go really quick over this because, like, theory-wise, there's not much to say.

**[1:33:22](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5602s)** So the idea is that the core problem behind monitoring, which i-in my opinion, like exploded when we started to use agents and workflow, is that debugging workflows and agents purely through the logs is hard.

**[1:33:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5615s)** Like, I personally can't really understand what, what's going on inside the terminal, especially when you see those thinking of the agent w-which hides a lot of stuff. So it quickly becomes painful to debug what's going on just using the, the logs.

**[1:33:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5631s)** So basically, you need some tool to monitor this nicely that captures all your traces, such as all the LLM and tool calls, your input/output, your metadata. It captures everything about your run, and also latency and cost tracking, right?

**[1:34:08](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5648s)** So and as a bonus, it also stores your traces to build AI-- an e- AI eval layer on, on top of everything,

**[1:34:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5656s)** which I will dig la-- uh, which I'll dig more into it a bit later.

**[1:34:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5663s)** So now let's actually look, uh, into our mon-monitoring log. So we used Opik to, to, to monitor both our agents, the research and the writing workflow. And yeah, just let's look into it because it's, it's a lot easier to understand like this.

**[1:34:40](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5680s)** So for monitoring, usually you have like three big concepts. You have those threads, which is basically in our use case is like the whole workflow of writing an end-to-end post, like starting with the post itself plus the image.

**[1:34:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5696s)** Uh, for example, as you can see, this

**[1:34:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5699s)** workflow has forty-four messages which basically captures all the bouncing around between the user and the, the LLM. You can more intuit-intuitively see it as a conversation thread, which that's why it's called a thread, you know?

**[1:35:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5716s)** And then you have the traces, and here you can actually dig deeper into what's going on. So a thread contains multiple traces, right? And within a thread, you can act-- Within a trace, you can actually dig into what, what's going on.

**[1:35:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5730s)** So for example, for a generate post trace, here we have the high level overview generate post call, where we can see how long it took to run, how many tokens it consumed, how much it cost to run.

**[1:35:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5746s)** And here we can see all the tool calls and LLM calls that happen under the hood, right? So we can see the models used, the cost per model, the latency per model, and all of that.

**[1:35:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5757s)** And on the right, we can also see like the,

**[1:36:01](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5761s)** the high level input and output of the system, some metadata, the token usage, and basically everything that happened within that run, which is s- which helps you a lot to quickly understand what's, what's happening, right?

**[1:36:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5777s)** And we have something similar for the research agent as well. Uh, here the thread is a lot easier to, to, to understand because, for example, we have this latest thread which, which captures all those tool calls.

**[1:36:29](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5789s)** Basically, all the deep research, uh, tool calls, the, the, the tool call that creates the final report and all the bouncing around, and then the threads-- the traces which have just single tool calls, that they capture just a single tool call where, where as you can see, uh, we have just one LLM call per, per, per deep

**[1:36:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5811s)** research tool call. Okay. So now let's move on to,

**[1:37:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5820s)** to, to, to, to AI evals. So I want to start with why evals matter because it's not necessarily a cool topic, but it can do a lot on, on, on your system So basically, let, let's take our writing workflow example.

**[1:37:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5838s)** Let's say that we want to, to, to check how well it works, right? We all start with vibe-- with vibes. We, we, with vibe checking. When we do... And when we generate just one post, we read it, we, we say that, "Hey, it's cool, awesome.

**[1:37:32](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5852s)** It works." Well, then we have 10 posts. Uh, we read them maybe, maybe not. Maybe we read two, maybe we read thr-three and call it a day and say, "It works for, for the others as well."

**[1:37:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5866s)** And then when we want to check how well it works in 100 posts, it quickly becomes impossible. And just imagine that you do this at the beginning, but as you evolve your, your, your system, you start to plug in more features, right?

**[1:38:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5880s)** And every feature can just break everything. It... And yeah, this is standard practice in, in software engineering, but here you work with prompts, and just one word somewhere randomly can just break all your features if you're not, not, not, not careful, you know?

**[1:38:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5897s)** And you need this, this, this layer on top of it.

**[1:38:22](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5902s)** So basically, evals fit in three big, big layers. So we have optimization, [clears throat] which is very similar, like, to training a model. So basically, what we have this AI evals layer which lets us quantify how well our writing workflow writes LinkedIn posts, right?

**[1:38:40](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5920s)** Then when we want to improve it, we have a score which tells us that, hey, do we move in the right directions or we don't move? So on every change, we run this AI evals layer, and we know if we did better or worse.

**[1:38:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5936s)** The next layer is regression testing, which is basically similar to testing classic software engineering, where, uh, whenever we start working on a new feature, we just ensure that we don't break current functionality.

**[1:39:10](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5950s)** And the layer three will be to actually run this in production on live traces to actually get warnings and errors and alarms and all of that, uh, when users actually use your system.

**[1:39:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5965s)** And in reality, how this is different for-- from, from like nor-normal unit integration and regression test is that everything starts from the eval dataset, right? So this is a data problem.

**[1:39:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5976s)** We actually build a model here. So here is how we build it for our LinkedIn posts, where we were lucky enough to actually already have the data. So I extracted 20 real posts for-- from, from my LinkedIn.

**[1:39:50](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=5990s)** Why 20? I, I said that is a big enough number for a workshop, but in reality we'll probably need to go at least to 100.

**[1:40:01](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6001s)** Uh, then I reverse engineered the guideline and the research. Basically, I took the, the guideline from, from the post, and then I ran the deep research agent on top of the guideline to find, uh, whatever I need to support that post.

**[1:40:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6018s)** And then I generated the output. So basically, I put the guideline and the research as inputs and generated new posts. And this is super important because you actually want to see results from your real system.

**[1:40:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6030s)** And when you want to generate, like, synthetic data of some sort, never ask the LLM to directly generate the output. Always ask it to help you generate the input, but never the output.

**[1:40:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6041s)** You want the output from your real system because that, that's what you're testing ultimately.

**[1:40:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6047s)** And then I looked around and labeled each output with binary pass and fail, uh, labels and two, three sentences critique on why exactly I gave it a pass or fail, uh, label to it.

**[1:41:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6062s)** And usually I, I stop when I find the first error. It's just easier, uh, for me while labeling and also for the LLM to understand that whenever I see the first fail, I stop at it, I write why it failed in two, three sentences and move on.

**[1:41:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6078s)** And ultimately, I split all of this into a train dev test split because ultimately, uh, remember that here we're building a machine learning AI model, so we need to tre-treat it as such.

**[1:41:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6090s)** So we need a classic split. And only when we have this dataset and, uh, this split, we can actually build the evaluator and evaluate the evaluator,

**[1:41:44](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6104s)** which most often, for some reason, when they build LLM judges, they think they can, they can just skip this, uh, last step, which is probably the most important one.

**[1:41:56](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6116s)** And again, what's the most important and interesting here is the dataset that we created because actually creating a LLM judge out of this if you have the dataset is just very easy.

**[1:42:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6132s)** Okay. So now let's see how this, uh, LLM judge would work for, for our current scenario. So as input, it will take the generated post that it, it needs like to, to label, but also the profiles, research, and guideline.

**[1:42:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6145s)** And this is super important because the LLM judge actually needs to understand the context used to generate this post.

**[1:42:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6155s)** And ultimately, it outputs the pass, fail, uh, label plus the critique. Basically exactly the same labels as our dataset. And then we pass as few-shot examples our train split from the dataset.

**[1:42:50](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6170s)** And this is the most important one because, like, the system prompt of the LLM judge can be extremely simple if it has the right few-shot examples in place that tells the LLM judge, uh, what decisions to take, right?

**[1:43:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6186s)** So the, the few-shot examples look like this.

**[1:43:10](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6190s)** It-- They have the writer input, which is the guidance and research, right? So the input to our writing workflow system. Then the writer output, which is basically the generated post of the workflow and the labels, right?

**[1:43:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6204s)** So in the few-shot examples, we also have the labels, the pass and fail label, and the two, three sentences critique about the label.

**[1:43:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6213s)** And this is like you, you can check out our system prompt, uh, within this file, but th-there, there is nothing fancy. The most important part from this is building the dataset.

**[1:43:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6227s)** And our last step is to actually measure the judge re-reliability. Because ultimately what we did here, the LLM judge is just a binary classifier, right? We, we, we output pass and fail labels.

**[1:44:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6240s)** So yeah, we used an LLM judge because the reality is that it's easy, but we could have just used any, any, any other model that gets the job done and can output these pass and fail labels.

**[1:44:15](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6255s)** And ultimately, when we measure judge reliability, our final goal is to align the LLM judge with the domain expert. And how we will do that,

**[1:44:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6266s)** we will do that by testing it against the dev test, uh, dataset splits.

**[1:44:33](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6273s)** So this is a process very similar to training any other binary classifier. There's, there's nothing new here, just the word LLM judge i-is fancier. So what we do basically is test the LLM judge against the dev test dataset splits, and then use F1 score, the F1 score, which is a combination of precision and recall, to actually measure

**[1:44:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6295s)** how well the LLM judge perform against these splits. And the process look, looks like this.

**[1:45:02](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6302s)** So we first run the LLM judge on the dev split, compute the F1 score, and adjust the LLM judge and prompt examples to maximize this F1 score. Because most probably when we first start this process, the F1 score will be low, and we basically want to

**[1:45:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6319s)** get a score as high as possible. And we repeat until we converge. Usually, you need to do this a couple of times. And when you think you're done and the LLM judge is ready to go, you run it on the test split as the final validation step, right?

**[1:45:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6337s)** Basically training a machine learning model. And now it's ready to run on new data. So after we go through these steps, we have the LLM judge, which is ready to run on new samples of data, which will just output the binary, uh, pass or fail and the critique.

**[1:45:59](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6359s)** Now, like to wire everything together that we had in this, in this section

**[1:46:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6365s)** is that we first build the dataset, then based on that, we build the LLM judge, then we calibrated the judge, and only after that we can run it on real data.

**[1:46:17](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6377s)** And usually all these steps are managed by some observability platform. We used here Opik, but

**[1:46:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6385s)** you can use any other platform or just build something in-house. It doesn't really matter. But the idea is everything should be, uh, managed by a cohesive platform.

**[1:46:37](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6397s)** Okay. So now as a quick demo, let's emulate as much as possible this calibration step, because the LLM judge is already calibrated, so I will just show you

**[1:46:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6412s)** how the LLM judge performs on the, on the eval split.

**[1:47:07](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6427s)** So under the hood with Opik, we, we built like a very simple evaluation harness where it, it allows us to run these calibration steps and then run it on, on production traces.

**[1:47:21](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6441s)** So in reality, the code i-is, for our use case is, is pretty straightforward. So just to show you around

**[1:47:30](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6450s)** a bit until it, it runs. Okay. So actually, what, what it does now, it, it, it, it takes all the generated posts, right?

**[1:47:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6468s)** It pass, passes the LLM judge on top all, all those generated posts. And then what I wanted to show you is this F1 score, where basically we compute an F1 score based on the outputs from the LLM judge against our labels from the, uh, dataset, which I think is more interesting to see how our dataset looks like

**[1:48:12](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6492s)** really quickly to get a sense of it. So

**[1:48:19](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6499s)** basically here we have like a single sample

**[1:48:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6505s)** within our dataset where what's more interesting is like we have a link to the media of the post, to the guideline, to the generated post. Basically links to everything that we need as input and output, both for the deep research agent and the writing workflow.

**[1:48:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6521s)** And then just putting this scope, we plug them in as a few-shot examples e-either for the post generator or for the evaluator or, for example, for the dev split and things like this.

**[1:48:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6535s)** So this is how we are careful that we do the splits the right way between the LLM judge and also the, the, the generator. And for simplicity, we have all those files linked together in this YAML file here, uh, locally within GitHub, so you can check everything and play it, play it

**[1:49:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6558s)** And run everything very easily with, with minimal configuration.

**[1:49:25](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6565s)** Okay, so if we go back into the terminal, we saw that it had like a perfect score. Yay. So now let's actually run this on the,

**[1:49:41](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6581s)** on the test split. And the goal here is to see that our LLM judge did not overfit it, right? So we ran it on the dev split, we get the perfect score.

**[1:49:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6591s)** Usually this is a high signal that it overfitted. So unless the F1 score on the test split is one or around one, it means that our LLM judge is overfitted.

**[1:50:04](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6604s)** So again, similar to the process before, it's basically the s- the exact same, uh, steps but now ran on the test split.

**[1:50:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6616s)** So let's see the final F1 score, which is again one,

**[1:50:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6623s)** which is good. And the scores are so good because we do this just on five samples per split. But i- if you like expand your split, which you should have at least like twenty, thirty samples, uh, the score probably will not be perfect.

**[1:50:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6639s)** Okay, and let me actually show how these experiments look inside, inside Opik.

**[1:50:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6648s)** Can I just quickly ask a question?

**[1:50:49](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6649s)** Yeah, sure.

**[1:50:50](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6650s)** In terms of your decision of deploy the judge, what sort of the range F1 score you would say is good, good practice between overfitting versus reality, et cetera?

**[1:51:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6660s)** Yeah, I, I think that the most important is like the dynamics between the F1 score on your

**[1:51:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6666s)** dev split and the dynamics on your test split. Because the over, the overfit... When the model is overfitted, it is actually

**[1:51:16](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6676s)** like how it's compared between the two. For example, if it... as I said, if it has like a very big score on the dev split-

**[1:51:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6683s)** Yeah

**[1:51:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6683s)** ... and a low score on the test split, it means it overfitted. But the score itself usually is very, um, correlated with your own data. So for example, you're pleased with, uh-

**[1:51:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6696s)** Would you say what you're looking for is more like the relativity of the both score, like if they are more in the same range?

**[1:51:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6703s)** Yeah, yeah. Exactly, exactly.

**[1:51:45](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6705s)** So it's less to do with the absolute value-

**[1:51:46](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6706s)** Yeah, exactly

**[1:51:47](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6707s)** ... of F1 score.

**[1:51:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6708s)** Yeah, exactly. The absolute value usually is very correlated with your data.

**[1:51:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6711s)** Yeah.

**[1:51:52](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6712s)** Usually on the test split you say, "Okay, this F1 score is good enough for me"

**[1:51:57](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6717s)** And then you run on the test split to see that you have the same F1 score on the test split as well.

**[1:52:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6725s)** Okay. So again, usually we- with these observability platforms, you have this experiments tab where you can actually run like,

**[1:52:15](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6735s)** uh, experiments similar to fine-tuning experiment trackers from, from, from, from the old school. And for example, here we have the dev and test experiments. So let's open the, the, the test experiment that we just ran, and here we can actually see the output from the binary LLM judge and our label, and we can see that there's a,

**[1:52:38](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6758s)** a perfect match between the two. And if we hover over this, we can also see like the, the critique of, of the, of the judge. But in reality here, we compute the score only between the, the labels and this critique is more useful for us because ultimately our goal is us as humans to look over these results

**[1:53:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6780s)** and understand what's going wrong with, with the system.

**[1:53:05](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6785s)** And then as a final step, we... I

**[1:53:09](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6789s)** also prepared like a online, uh, simulation where I simulated some online, uh, traces

**[1:53:21](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6801s)** where the LLM judge actually runs on top of them and

**[1:53:26](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6806s)** you get the binary labels and the critique. But the thing is that this takes like five minutes or even more to run because it actually needs to gen-- for real, it needs to generate all the posts and run the LLM judge on top of it.

**[1:53:38](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6818s)** So I'll just show you a result over here,

**[1:53:43](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6823s)** which, uh, I, I bundle it together as an experiment.

**[1:53:48](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6828s)** So it's this online test evaluation suite where, again, for example, just let us dig into, into what further. You can see, for example, the generated post here on, on the right and then the results from, from, from the binary, from the judge where we, we will find the score and the critique itself.

**[1:54:13](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6853s)** And of course, this system is not yet perfect. I probably need to refine it more because here on, on live traces, as you can see, it kind of failed.

**[1:54:23](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6863s)** Uh, to, to be honest, it just passed, uh, an F1 score. Uh, it just give us a pass on all the traces, while in reality I also have the labels, uh, for these simulated scenarios.

**[1:54:35](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6875s)** We can see that it failed. So probably I, I need to go back to the dev split, expand the dev split with new, uh, samples. For example, I could just take these samples and put them in the dev split and start refining it again and again and again until, uh, it actually works.

**[1:54:55](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6895s)** And I'm kind of running out of time, but

**[1:55:00](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6900s)** you also have this skill to actually run a, a demo end-to-end, right? Research and writing. You can, for example, write a guideline about s- about something that you want to write a post about and give that as input to this skill, which is just a file, and it'll know to pick up to do the research and then

**[1:55:18](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6918s)** continue to writing the post. And you can also observe that i- in Opik with all the, the threads, traces and all of that. And yeah, I guess that the final step, if you haven't done so yet, is to actually to open up the GitHub repository, run everything yourself and read the code.

**[1:55:39](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6939s)** Because without reading the code, most probably we, we won't really understand what, what's going inside. So you can do that by accessing this, this link or scanning the QR code.

**[1:55:51](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6951s)** And whenever you're ready and you want to go deeper into building this type of multi-agent systems, we have this agentic engineering course, which basically was inspiration for, for this workshop.

**[1:56:06](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6966s)** But instead our goal was actually to design and build production-ready AI agents and not just some s- small local systems, uh, within thirty-four lessons, three end-to-end pro- portfolio projects, a certificate and a Discord community with access to us.

**[1:56:24](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6984s)** And so far it's rated five by five by three hundred plus stu- students. And if you don't believe us, the first six lessons are, are free to try out.

**[1:56:36](https://www.youtube.com/watch?v=mYSRn6PC1mc&t=6996s)** And you can access it using this link or scanning the QR code. Yeah, uh, and that's it for, for the workshop today. [audience applauding] [upbeat music]
