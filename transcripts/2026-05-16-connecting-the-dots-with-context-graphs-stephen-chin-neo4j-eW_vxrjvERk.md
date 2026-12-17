---
title: "Connecting the Dots with Context Graphs — Stephen Chin, Neo4j"
video_id: "eW_vxrjvERk"
url: "https://www.youtube.com/watch?v=eW_vxrjvERk"
upload_date: "2026-05-16"
date_precision: "exact"
duration: "17:39"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2870
---

# Connecting the Dots with Context Graphs — Stephen Chin, Neo4j

[Watch on YouTube](https://www.youtube.com/watch?v=eW_vxrjvERk) · uploaded 2026-05-16 · 17:39 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/eW_vxrjvERk-connecting-dots-context-graphs))

## Transcript

**[00:00](https://www.youtube.com/watch?v=eW_vxrjvERk&t=0s)** [upbeat music] Hello, and welcome everybody to Connecting the Dots with Context Graphs.

**[00:20](https://www.youtube.com/watch?v=eW_vxrjvERk&t=20s)** My name is Stephen Chin. I run the developer relations team at Neo4j, and you are in store for the power hour of context and graphs and all this technology.

**[00:31](https://www.youtube.com/watch?v=eW_vxrjvERk&t=31s)** So, um, I'm the first speaker. We have some other amazing talks after me. So I hope you enjoy all the great content which you're gonna see over the next, um, hour or so.

**[00:40](https://www.youtube.com/watch?v=eW_vxrjvERk&t=40s)** So, what I'm gonna talk about is a bit about how we've all been feeling with the AI revolution, where we are trapped as engineers. We are using AI coding tools or, or maybe they're using us, where our work is being reviewed.

**[00:57](https://www.youtube.com/watch?v=eW_vxrjvERk&t=57s)** Who, who here has their work reviewed by an agent when they check in their PRs? Yes, all of you. So we are, we're stuck in this limbo where we have amazing tools, we have amazing capabilities, but rather than us controlling them, they are controlling us.

**[01:14](https://www.youtube.com/watch?v=eW_vxrjvERk&t=74s)** And we would like to get to a state where we're in control of this. So, we have to decide, is it going to be the, the blue pill where we're stuck inside of this mire of disparate knowledge, stuck in, in Slack discussions and little customer threads and different enterprise systems which are all segregated and

**[01:39](https://www.youtube.com/watch?v=eW_vxrjvERk&t=99s)** siloed? And when, when we ask the agents to make critical business decisions or, or applications to make critical business decisions with, with all this spread, it can't possibly give good answers 'cause it doesn't have the context.

**[01:52](https://www.youtube.com/watch?v=eW_vxrjvERk&t=112s)** Or do we wanna dive in and, and embrace the red pill, escape from the matrix, and have a system of reasoning where we actually have all these systems connected,

**[02:06](https://www.youtube.com/watch?v=eW_vxrjvERk&t=126s)** all of our different enterprise data sources, previous decision traces, the reasoning tool, calls of the tools to give us a more consolidated view of our enterprise stack,

**[02:19](https://www.youtube.com/watch?v=eW_vxrjvERk&t=139s)** and escape from the matrix? So who, who's, who's gonna... who's in the escape club? Who, who wants to break out? Okay. Hopefully, if you're in the room, you're, you're with me.

**[02:28](https://www.youtube.com/watch?v=eW_vxrjvERk&t=148s)** Um, and guess who else is with us?

**[02:33](https://www.youtube.com/watch?v=eW_vxrjvERk&t=153s)** Gartner [laughs] has now officially made context graphs as part of the AI hype cycle. So, we have been officially recognized by the, um, the analysts of the world. They, they also realize that we're all stuck in this, in this mire.

**[02:49](https://www.youtube.com/watch?v=eW_vxrjvERk&t=169s)** Um, Foundation Capital actually started this thread with their three trillion dollar startup opportunity post about how context graphs are gonna move forward the industry and dramatically change how we build applications.

**[03:01](https://www.youtube.com/watch?v=eW_vxrjvERk&t=181s)** And, uh, what I'll do is I'll, I'll show some demos, and I'll talk about how we can move from being stuck in this matrix, stuck in this world, and then become the superheroes of our organization and actually build the capability of the systems using technologies like knowledge graphs.

**[03:18](https://www.youtube.com/watch?v=eW_vxrjvERk&t=198s)** So, knowledge graphs are a very powerful tool for us to aggregate all this information, create the connections, create the locations. And at a fundamental level, they, they hold nodes, which are, are people or, or things or companies or relationships.

**[03:34](https://www.youtube.com/watch?v=eW_vxrjvERk&t=214s)** Um, you, you have relationships between nodes where, um, in this case, um, you know Dan, those are properties, um, lives with Anne. They, he drives her car, apparently, so we know who, who wears the pants in this relationship.

**[03:49](https://www.youtube.com/watch?v=eW_vxrjvERk&t=229s)** And we have some embeddings on top of the car, so we're embedding vector information in it, so we can also do similarity searches and kind of combine the best of both worlds with building information, but then also combining it with LLMs.

**[04:03](https://www.youtube.com/watch?v=eW_vxrjvERk&t=243s)** So when we take what LLMs are really good at, this language, this reasoning, this creativity, when we combine that with what knowledge graphs are really effective at, so knowledge, context, and enrichment, then we can start doing things with our data like, um, storing all these relationships together, visualizing them, so we can get to the data which matters,

**[04:25](https://www.youtube.com/watch?v=eW_vxrjvERk&t=265s)** finding hidden patterns, and then analyzing this and getting more insights, which will help power the context graph demonstrations, which I'm gonna show you all.

**[04:37](https://www.youtube.com/watch?v=eW_vxrjvERk&t=277s)** So here's a, a simple example of how graphs power retrieval, because I think it's, it's good to understand what the difference is between a baseline LLM. So this is a, um, healthcare case.

**[04:49](https://www.youtube.com/watch?v=eW_vxrjvERk&t=289s)** What was the care plan associated with Andrea Jenkins' emphysema?

**[04:53](https://www.youtube.com/watch?v=eW_vxrjvERk&t=293s)** And when you ask the LLM, it has broad knowledge. It, it understands a lot of information. It knows what emphysema is. It knows what standard practice is. So it gives a, a very generic answer, preventing damage to the lungs, yada, yada, yada.

**[05:05](https://www.youtube.com/watch?v=eW_vxrjvERk&t=305s)** Now, when we give it a RAG system, so we go to vector database, now it has more context. It knows a bit about the, the patient and their information, and it tells you, maybe recommend some activities like respiratory therapy, deep breathing, coughing exercises.

**[05:20](https://www.youtube.com/watch?v=eW_vxrjvERk&t=320s)** So this is pretty generic medical advice. Now, where we wanna get to

**[05:26](https://www.youtube.com/watch?v=eW_vxrjvERk&t=326s)** is grounded, complete information, where we're pulling in who's the patient, what was the previous diagnosis, what operations have they had? And you can see here that it, it's specifically me- recommending medication management, smoking cessation counseling, pulmonary rehabilitation exercises.

**[05:42](https://www.youtube.com/watch?v=eW_vxrjvERk&t=342s)** So that, clearly, the parent here has a, the patient here has a history of, of smoking, has had an operation. So, like, there's, there's certain things which are background information that was lost in the similarity search.

**[05:55](https://www.youtube.com/watch?v=eW_vxrjvERk&t=355s)** And if our agents had this information, then, like The Matrix, now we've loaded all up this information, and we can, you know, we're like Neo. We can do kung fu.

**[06:05](https://www.youtube.com/watch?v=eW_vxrjvERk&t=365s)** We can shoot bullets. We can do all this amazing stuff.

**[06:09](https://www.youtube.com/watch?v=eW_vxrjvERk&t=369s)** With the right memory structure in place. So this is kind of the second layer. So now we have the, the grounding with, with GraphRAG and retrieval, and we can pull things out of knowledge graphs.

**[06:20](https://www.youtube.com/watch?v=eW_vxrjvERk&t=380s)** But we need to now store the, the memories, the short-term memory, the long-term memory, and the reasoning memory so that we have our complete history of what's happened and we can build on top of this.

**[06:32](https://www.youtube.com/watch?v=eW_vxrjvERk&t=392s)** Um, so I think you all know that short-term memory is things which are happening in the current pipeline with agents, the conversation, the, the current state of, um, activities which your, your agent architecture is working on.

**[06:46](https://www.youtube.com/watch?v=eW_vxrjvERk&t=406s)** So this can all be persistent in the knowledge graph, and it gives important information in the execution pipeline.

**[06:53](https://www.youtube.com/watch?v=eW_vxrjvERk&t=413s)** Long-term memory is really important and needs to be organized well 'cause there's so much of it, so you have to figure out how to aggregate and pull this information in, have a good domain model for representing the, the different business processes, the entities, the, um, folks who are part of your application or part of your domain.

**[07:14](https://www.youtube.com/watch?v=eW_vxrjvERk&t=434s)** And then you can actually store the information which your agents are working on over longer, um, tasks and procedures and across multiple different, um, user or customer interactions to give that history and context for what your application has done.

**[07:30](https://www.youtube.com/watch?v=eW_vxrjvERk&t=450s)** And then finally, reasoning traces give us the ability to understand why decisions were made and how they're done. So typically, what we get from LLMs is we, we get the result, right?

**[07:42](https://www.youtube.com/watch?v=eW_vxrjvERk&t=462s)** They'll, they'll tell us, "Well, this is what I recommend. This is, you know, advise this." But to get to that result, there's, there's thinking, there's reasoning, which happens behind the scenes, and we'd like to make it repeatable where that information, it's learning from the experience of the previous traces.

**[07:59](https://www.youtube.com/watch?v=eW_vxrjvERk&t=479s)** It has that decision provenance for if there were previous decisions. You're going to draw on that knowledge, and we'll use that to come up with better future decisions. And this also gives us a great hook in for compliance and debugging.

**[08:13](https://www.youtube.com/watch?v=eW_vxrjvERk&t=493s)** One of the great things about knowledge graphs is they're great for tooling, they're great for LLMs. LLMs can build Cypher, which is the query language for knowledge graphs. They can create knowledge graphs and create structure out of, um, unstructured documents, but it's also how we would represent things as humans.

**[08:30](https://www.youtube.com/watch?v=eW_vxrjvERk&t=510s)** It's how we would draw things on a whiteboard. It's how we would show things. And with these, now we are loading up the memory

**[08:39](https://www.youtube.com/watch?v=eW_vxrjvERk&t=519s)** into a structure where we can actually start to do interesting things with our memory. So graphs are a, a great use case for memory because relationships are first class within knowledge graphs.

**[08:53](https://www.youtube.com/watch?v=eW_vxrjvERk&t=533s)** They're part of the structure. It's not like you have to join a bunch of tables together. It's a natural progression. They're highly performant for multi-hop traversal. Um, a lot of the GraphRAG research papers talk about this specifically as a major advantage to GraphRAG and graph AI architectures, where they can navigate more complex structures at a very performant

**[09:13](https://www.youtube.com/watch?v=eW_vxrjvERk&t=553s)** speed. Um, using graph embeddings like FastRP, we can also do vector lookups, which is a great way to get a starting point or hook into the graph, where we navigate using algorithms like the Louvain algorithm for community grouping.

**[09:28](https://www.youtube.com/watch?v=eW_vxrjvERk&t=568s)** And then we get explainable decisions. We have more cross-knowledge, and we're building ACID-compliant, um, solutions with things like the Neo4j Agent Memory package. So this is an open source package which we built on top of Neo4j.

**[09:44](https://www.youtube.com/watch?v=eW_vxrjvERk&t=584s)** We have an open GitHub repo. We encourage other folks to contribute for it. And it brings these three concepts together, short-term memory, long-term memory, reasoning into a context graph structure.

**[09:57](https://www.youtube.com/watch?v=eW_vxrjvERk&t=597s)** And the first demonstration I'm gonna show is an example of how you can build a knowledge graph which ties your short-term, your long-term memory, and your reasoning memory together to answer questions from Lenny's podcast.

**[10:14](https://www.youtube.com/watch?v=eW_vxrjvERk&t=614s)** Who's a, who's a fan of Lenny's podcast in the room? Oh, okay. A bunch of folks. Um, it's a great resource and, um, but it's hard. Like, podcasts are hard.

**[10:23](https://www.youtube.com/watch?v=eW_vxrjvERk&t=623s)** They're very dense. There's a lot of connected information and topics, and we'd like to be able to extract that and then understand more of the context and things which are happening with the help of AI.

**[10:35](https://www.youtube.com/watch?v=eW_vxrjvERk&t=635s)** So, um, we built a little demo, Lenny Memory Podcast, again, an open source project. Um, what it lets you do is it has all the podcasts loaded up. Um, for those of you who don't know, Lenny talks a lot about different AI topics, about product management, and, um, one of the things we can do is we provide

**[10:54](https://www.youtube.com/watch?v=eW_vxrjvERk&t=654s)** the AI with different tools for accessing the memory. This is all written on top of the Neo4j Agent Memory APIs. And then, for example, we're pulling back locations in the episode, and it's using that to design and build a graph and, or in this case, a, a map, and show us all the different locations of things mentioned

**[11:15](https://www.youtube.com/watch?v=eW_vxrjvERk&t=675s)** in the episode by aggregating all that context. And because we have it in a graph format, it's not just pulling out some similar locations and getting, like, part of the data.

**[11:24](https://www.youtube.com/watch?v=eW_vxrjvERk&t=684s)** We get a holistic view of the entire data set, which can be navigated and queried dynamically.

**[11:32](https://www.youtube.com/watch?v=eW_vxrjvERk&t=692s)** So now we've shown what we can do with graphs, what we can do with memory,

**[11:38](https://www.youtube.com/watch?v=eW_vxrjvERk&t=698s)** but what we're all here for is, is context graphs, right? How can we take this and actually apply this to solve those cross-domain business problems where it's very hard to get the information, it's very hard to quantify why decisions are made.

**[11:53](https://www.youtube.com/watch?v=eW_vxrjvERk&t=713s)** And, um, context graphs are really powerful for this because unlike a traditional audit log, they're capturing the, the why, the decision traces that happens while you're evaluating your models.

**[12:05](https://www.youtube.com/watch?v=eW_vxrjvERk&t=725s)** It organizes these by entities and relationships. And then it's pulling all the knowledge from, from different sources. So rather than having conversations hidden in Slack or emails or other informal, um, conversations, now your app becomes a central point where they can look up previous decisions, they can get that advice, and then they can add that recommendation back

**[12:27](https://www.youtube.com/watch?v=eW_vxrjvERk&t=747s)** to the reasoning traces for, um, future lookups. Broadly, the architecture is you're, you're searching, you're using your context graph retrieval tools from your agentic architecture. It's using a combination of knowledge graphs, vector search, and, um, data science algorithms.

**[12:44](https://www.youtube.com/watch?v=eW_vxrjvERk&t=764s)** Then the... When you go through the agent loop, it's then pushing that back into the context memory, which gets added back into the graph, and subsequent queries are then pulling this back as part of your reasoning traces and your output to solve specific domain problems.

**[12:58](https://www.youtube.com/watch?v=eW_vxrjvERk&t=778s)** So what I'm gonna show here as an example is a financial services application. Um, for this, we're going to have entities of different people and organizations, um, different events for decisions, transactions, and approvals which happen during the workflow of the application, and then the context of why.

**[13:16](https://www.youtube.com/watch?v=eW_vxrjvERk&t=796s)** What policies were applied? What risk factors are there? What was the employee reasoning behind giving a certain recommendation? And the architecture, again, it's an open source project. You can try this out on...

**[13:29](https://www.youtube.com/watch?v=eW_vxrjvERk&t=809s)** We have a hosted version of this, and you can try it out with a GitHub project and run it locally. But it's pulling in from a variety of different data sources.

**[13:37](https://www.youtube.com/watch?v=eW_vxrjvERk&t=817s)** So we've hooked it up to a support ticket system, a CRM, and an internal business data system with 10 different MCP tools that it has access to. And then we've used our Claude agents to create OpenAI embeddings, and then populate a Neo4j context graph with a lot of this information so that it has a, a domo- domain

**[13:55](https://www.youtube.com/watch?v=eW_vxrjvERk&t=835s)** graph and a reasoning graph which it can look into.

**[14:00](https://www.youtube.com/watch?v=eW_vxrjvERk&t=840s)** And then finally, it's exposed with a user interface, which is a simple Next.js application that gives us a front end like what we'd want a, an end user or consumer to, to use for this particular use case.

**[14:16](https://www.youtube.com/watch?v=eW_vxrjvERk&t=856s)** And for this application, what it does is it presents to you a prompt where you can ask it a bunch of questions. We're gonna ask it about Jessica Norris and see whether she should get an approval.

**[14:28](https://www.youtube.com/watch?v=eW_vxrjvERk&t=868s)** And it's going back to the graph, and it's querying both information about her history, so it, it knows what her bank account is, it knows that she has some related margin trades.

**[14:38](https://www.youtube.com/watch?v=eW_vxrjvERk&t=878s)** You can see some of the Cypher queries there that were queried through the model. And you can also see the knowledge graph that we're traversing and populating. So this is why knowledge graphs make things explainable and auditable, because now we see exactly the information which is being populated and used.

**[14:55](https://www.youtube.com/watch?v=eW_vxrjvERk&t=895s)** You can see there was a previous rejection. And these are the sort of things which get, which get lost in, in disparate systems and tooling, where we don't bring all this information together in a, in a queryable, in a understandable form where we can build and pull out that knowledge.

**[15:12](https://www.youtube.com/watch?v=eW_vxrjvERk&t=912s)** Now, unfortunately for Jessica, [laughs] the, the AI model recommends not giving her the loan, but it gives us the reasons, the risk factors, it gives us previous decisions which should influence this, and, um, fraud detection patterns about why this may be a big risk for our organization.

**[15:32](https://www.youtube.com/watch?v=eW_vxrjvERk&t=932s)** And as a, an agent who's... Or a, a c- a user, a human who's using the system to make decisions, this is the sort of information you need to actually make a decision you can stand behind and you can justify to your organization.

**[15:48](https://www.youtube.com/watch?v=eW_vxrjvERk&t=948s)** And then us as developers, now we can justify why our agentic applications are actually solving real business problems, providing grounded information that our users can rely on,

**[16:02](https://www.youtube.com/watch?v=eW_vxrjvERk&t=962s)** and are taking advantage of the latest techniques with context graphs, which, um, as we know, Gartner approves of.

**[16:10](https://www.youtube.com/watch?v=eW_vxrjvERk&t=970s)** All right. So let me leave you with some resources that you can use to learn more. Um, I run the DevRel team. One of our big pushes is free education, so we just wanna help people to understand how to, how to use graphs, how to use context graphs, how to use, um, AI.

**[16:26](https://www.youtube.com/watch?v=eW_vxrjvERk&t=986s)** We have a new context graph course that we just released on GraphAcademy. Um, also, it makes it really easy to get started because we, in the background, we spin up a free Aura instance, so you just have a graph database to play with for free.

**[16:39](https://www.youtube.com/watch?v=eW_vxrjvERk&t=999s)** You can try a bunch of these techniques out before you even try it in, you know, your own production instance, your own enterprise instance.

**[16:47](https://www.youtube.com/watch?v=eW_vxrjvERk&t=1007s)** So, I hope you guys enjoyed the talk and learned a little bit about what the possibility with context graphs is. The next set of presenters, my, my colleagues, um, Zayd and ABK, are gonna dig a little bit more into agentic use cases of context graphs.

**[17:02](https://www.youtube.com/watch?v=eW_vxrjvERk&t=1022s)** And, you know, please come chat with us, either after the talk or at the Neo4j booth. We're, we're happy to have conversations, kind of dig more into demos, dig more into your use cases, and help all of us to escape the matrix.

**[17:17](https://www.youtube.com/watch?v=eW_vxrjvERk&t=1037s)** So, thank you very much. [audience applauding] [upbeat music]
