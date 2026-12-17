---
title: "Practical GraphRAG: Making LLMs smarter with Knowledge Graphs — Michael, Jesus, and Stephen, Neo4j"
video_id: "XNneh6-eyPg"
url: "https://www.youtube.com/watch?v=XNneh6-eyPg"
upload_date: "2025-07-22"
date_precision: "exact"
duration: "19:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3704
---

# Practical GraphRAG: Making LLMs smarter with Knowledge Graphs — Michael, Jesus, and Stephen, Neo4j

[Watch on YouTube](https://www.youtube.com/watch?v=XNneh6-eyPg) · uploaded 2025-07-22 · 19:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/XNneh6-eyPg-practical-graphrag-making-llms-smarter-knowledge))

## Transcript

**[00:00](https://www.youtube.com/watch?v=XNneh6-eyPg&t=0s)** [upbeat music] We are talking about GraphRAG today.

**[00:16](https://www.youtube.com/watch?v=XNneh6-eyPg&t=16s)** That's the GraphRAG track, of course. Uh, and we want to look at patterns for successful GraphRAG applications, uh, for, um, making LLMs a little bit smarter by putting knowledge graphs into picture.

**[00:27](https://www.youtube.com/watch?v=XNneh6-eyPg&t=27s)** My name is Michael Hunger. I'm VP at-- of Product Innovation at Neo4j.

**[00:32](https://www.youtube.com/watch?v=XNneh6-eyPg&t=32s)** My name is Stephen Chin. I lead the Developer Relations at Neo4j, and, um, actually, we're, we're both co-authoring. This is fun-

**[00:40](https://www.youtube.com/watch?v=XNneh6-eyPg&t=40s)** Yeah

**[00:40](https://www.youtube.com/watch?v=XNneh6-eyPg&t=40s)** ... 'cause we're both already authors, and finally, we've been friends for years, and we-

**[00:43](https://www.youtube.com/watch?v=XNneh6-eyPg&t=43s)** Yeah

**[00:43](https://www.youtube.com/watch?v=XNneh6-eyPg&t=43s)** ... finally get to co-author a book. We're co-authoring GraphRAG: The Definitive Guide for O'Reilly. So-

**[00:49](https://www.youtube.com/watch?v=XNneh6-eyPg&t=49s)** Yeah

**[00:50](https://www.youtube.com/watch?v=XNneh6-eyPg&t=50s)** ... basically, we didn't sleep this past weekend- [laughs] ... 'cause we have a book deadline.

**[00:53](https://www.youtube.com/watch?v=XNneh6-eyPg&t=53s)** Mm-hmm. Yep.

**[00:55](https://www.youtube.com/watch?v=XNneh6-eyPg&t=55s)** So, um, I'm gonna talk a little bit about kind of at a high level what GraphRAG is, why it's important, what we're seeing in the media, and then Michael's gonna drill down into all of the details and patterns, and give you a bunch of takeaways and things you can do.

**[01:09](https://www.youtube.com/watch?v=XNneh6-eyPg&t=69s)** This is probably if, if you wanna know how to do GraphRAG, Michael's quick- [laughs] ... dive, deep dive on this is the best introduction you can get, so I'm also excited.

**[01:19](https://www.youtube.com/watch?v=XNneh6-eyPg&t=79s)** Awesome. Let's get going.

**[01:20](https://www.youtube.com/watch?v=XNneh6-eyPg&t=80s)** Okay. So the case for GraphRAG is where we're gonna start, and the challenge with using LLMs and using other patterns for this is basically they, they don't have the enterprise domain knowledge.

**[01:33](https://www.youtube.com/watch?v=XNneh6-eyPg&t=93s)** They don't verify or explain the answers, they're subject to hallucinations, um, and they've ethical and data bias concerns. And you can see that very much like our, our friendly parrot here, um, they are all the things which parrots behave and act like, except a cute bird.

**[01:51](https://www.youtube.com/watch?v=XNneh6-eyPg&t=111s)** So we wanna do better than this with GraphRAG and figure out how we can use domain-specific knowledge, accurate, contextual, and explainable answers. And really, I think, like, what a lot of companies and what the industry is figuring out is it's really a data problem.

**[02:06](https://www.youtube.com/watch?v=XNneh6-eyPg&t=126s)** You, you need good data, you need to have data you can power your system with. Um, one of the patterns you can do this with is RAG. So you can stick your external data into a, into a RAG system.

**[02:16](https://www.youtube.com/watch?v=XNneh6-eyPg&t=136s)** You can get stuff back from a, um, a database for the pattern. But vector databases in RAG fall short because it's, it's lacking kind of your full data set.

**[02:28](https://www.youtube.com/watch?v=XNneh6-eyPg&t=148s)** It's l- it's only pulling back a fraction of the information by vector similarity algorithms. Typically, a lot of the, especially modern vector databases which everyone's using, they're, they're easy to get started with, but they're not robust, they're not mature.

**[02:40](https://www.youtube.com/watch?v=XNneh6-eyPg&t=160s)** They're not something which has scalability and fallback, and gives you that, what you need to get into build a strong, robust, um, enterprise system. And vector similarity is not the same as relevance.

**[02:52](https://www.youtube.com/watch?v=XNneh6-eyPg&t=172s)** So results you get back from using a basic RAG system, they're-- they give you back things which are related to the topic, but it's not complete, and it's typically also not very relevant.

**[03:04](https://www.youtube.com/watch?v=XNneh6-eyPg&t=184s)** And then it's very hard to explain what's coming out of the system. So we need an answer. Lifeline.

**[03:11](https://www.youtube.com/watch?v=XNneh6-eyPg&t=191s)** Yeah. GraphRAG.

**[03:12](https://www.youtube.com/watch?v=XNneh6-eyPg&t=192s)** GraphRAG. [laughs] And what GraphRAG is, is we're bringing the re- we're bringing the knowledge c- and the context and the environments to what LLMs are good at. So you can think of this kinda like the human brain.

**[03:23](https://www.youtube.com/watch?v=XNneh6-eyPg&t=203s)** Our, our, um, left brain is, um, our right brain is more creative, it does more like a, uh, like building things, it does more, um, extrapolation of information. Whereas our left brain is the logical part.

**[03:35](https://www.youtube.com/watch?v=XNneh6-eyPg&t=215s)** That's what actually has reasoning, has facts, and can enrich data, and it's built off of knowledge graphs. So a knowledge graph is a collection of nodes, relationships, and properties.

**[03:47](https://www.youtube.com/watch?v=XNneh6-eyPg&t=227s)** Here's a really simple example of a knowledge graph where you have two people, they, they live together, you have a car. But when you look into the details, it's actually like a little bit more complex than it seems at first because s- they, they both have a car, but the owner of the car is not the person

**[04:03](https://www.youtube.com/watch?v=XNneh6-eyPg&t=243s)** who drives it.

**[04:03](https://www.youtube.com/watch?v=XNneh6-eyPg&t=243s)** Yeah.

**[04:04](https://www.youtube.com/watch?v=XNneh6-eyPg&t=244s)** This, this is kinda like my family. [laughs] [laughs] My, my wife does all the bills, but then she hands me the keys whenever we get on the freeway. She, she hates driving.

**[04:12](https://www.youtube.com/watch?v=XNneh6-eyPg&t=252s)** So knowledge graphs also are a great way of getting really rich data. Um, here's an example of the Stack Overflow graph built into a knowledge graph, where you can see all of the rich metadata and the complexity of the results.

**[04:24](https://www.youtube.com/watch?v=XNneh6-eyPg&t=264s)** And we can use this to evolve RAG into a more complex system, basically GraphRAG, where we get better relevancy. We're getting b- more relevant results. We get more context because now we can actually pull back all of the related information by graph closeness algorithms.

**[04:39](https://www.youtube.com/watch?v=XNneh6-eyPg&t=279s)** We can explain what's going on because it's no longer just, um, vectors, it's no longer statistical probabilities coming out of a vector database. We actually have nodes, we have structure, we have semantics we can look at, and we can add in security and role-based access on top of this.

**[04:54](https://www.youtube.com/watch?v=XNneh6-eyPg&t=294s)** So it's context rich, it's grounded. This gives us a lot of power, and it gives us the ability to start explaining what we're doing, where now we can, we can visualize it, we can analyze it, and we can log all of this.

**[05:06](https://www.youtube.com/watch?v=XNneh6-eyPg&t=306s)** Now, um, this is one of the, the initial papers, the, the GraphRAG paper from Microsoft Research, where they went through this and they did, they showed that you could actually get not only better results, but less token cost.

**[05:17](https://www.youtube.com/watch?v=XNneh6-eyPg&t=317s)** It was actually less expensive to do a GraphRAG algorithm. Um, there have been a lot of papers since then which show all of the different research and interesting work which is going on in the GraphRAG area.

**[05:30](https://www.youtube.com/watch?v=XNneh6-eyPg&t=330s)** And, um, this is just a quick view of the different studies and results which are coming out. But even from the early Data.World study, where they showed a three times improvement in GraphRAG capabilities, and the analysts are even showing how GraphRAG is trending up.

**[05:46](https://www.youtube.com/watch?v=XNneh6-eyPg&t=346s)** So this is the, um, Gartner, um, kinda hype cycle from, from twenty twenty-four, and you can see generative AI is kind of, you know, on the downtrends. RAG is getting over the hump, but GraphRAG and a bunch of these things actually are providing and breathing more life into the AI ecosystem.

**[06:03](https://www.youtube.com/watch?v=XNneh6-eyPg&t=363s)** So a lot of great reports from, from Gartner showing that it's grounded in facts, it resolves hallucinations. Together, knowledge graphs and AI are solving these problems, and it's getting a lot of adoption by different industry leaders, by big organizations, um, who are taking advantage of this and actually producing production applications and making it work.

**[06:22](https://www.youtube.com/watch?v=XNneh6-eyPg&t=382s)** Like LinkedIn customer support, where they actually wrote this great research paper where they showed that using a knowledge graph for customer support scenarios actually gave them better results and allowed them to improve the, um, quality and reduce the response time for getting back to customers.

**[06:40](https://www.youtube.com/watch?v=XNneh6-eyPg&t=400s)** Um, median per issue resolution time was reduced by twenty-eight point six percent. I mentioned the Data.World study, which basically was a comparison of doing, um, RAG on SQL versus RAG on graph databases, and they showed a three times improvement in accuracy of LLM responses.

**[06:56](https://www.youtube.com/watch?v=XNneh6-eyPg&t=416s)** And let's chat about patterns, Michael, 'cause I think everyone's here to learn how to do this.

**[07:01](https://www.youtube.com/watch?v=XNneh6-eyPg&t=421s)** Exactly. So let's, let's look at how to do this actually, right? So, and, um, if you look at GraphRAG, uh, there are actually two sides to the coin. So one, of course, you don't start in a vacuum.

**[07:12](https://www.youtube.com/watch?v=XNneh6-eyPg&t=432s)** You have to create your knowledge graph, right? So-- And we see basically multiple steps to get there. Initially, you get unstructured information, you substructure it, you put it into a lexical graph, which represents documents, chunks, and their relationships.

**[07:25](https://www.youtube.com/watch?v=XNneh6-eyPg&t=445s)** In a second step, you can then extract entities using, for instance, LLMs with this graph schema to extract entities and their relationships from that graph. And in a third phase, you would enrich this graph, for instance, with graph algorithms doing things like, you know, PageRank, uh, community summarization, and, and so on.

**[07:42](https://www.youtube.com/watch?v=XNneh6-eyPg&t=462s)** And then when you have this, uh, built up knowledge graph, then you do GraphRAG as the, as the search mechanism, um, either with local search or global search and, and, um, other ways, right?

**[07:54](https://www.youtube.com/watch?v=XNneh6-eyPg&t=474s)** So let's first look at the first phase of, like, knowledge graph construction a little bit. Um, so like always in data engineering, there's-- if you want to have higher quality outputs, you have to put in more effort at the beginning, right?

**[08:06](https://www.youtube.com/watch?v=XNneh6-eyPg&t=486s)** So it's basically nothing comes for free. There's no free lunch after all. But what you do at the beginning is basically paying off multiple times because what you get out of your unstructured documents is actually highly-- high quality, high structured information, which you then can use to extract contextual information for your, for your queries, which allows rich

**[08:24](https://www.youtube.com/watch?v=XNneh6-eyPg&t=504s)** retrieval at the end. Okay. And so a-after seeing, uh, GraphRAG being used, uh, by a number of users, customers, we've seen, uh, we looked at research papers. We, we saw that a number of patterns emerging, uh, in terms of like how we structure our graphs, how we query these graphs, and so on.

**[08:43](https://www.youtube.com/watch?v=XNneh6-eyPg&t=523s)** And so we started to collect these patterns and put them on graphrag.com. Um, and we want to-- I wanted to show what, what this looks like. So we have basically, uh, example graphs, uh, in the pattern.

**[08:55](https://www.youtube.com/watch?v=XNneh6-eyPg&t=535s)** The pattern has a name, description, uh, context, and we see also queries that are used for extracting this information, right? So for instance, here's an, uh, mix of a lexical graph and a domain graph, and then we can have the query that fetches, uh, this, uh, information.

**[09:09](https://www.youtube.com/watch?v=XNneh6-eyPg&t=549s)** Let's look at the three steps in a little bit more detail on the, um, on the graph model side. So on one side, we have, uh, for lexical graphs, you represent documents and their elements.

**[09:19](https://www.youtube.com/watch?v=XNneh6-eyPg&t=559s)** So that could be something as simple as a chunk. But if you have structured element, uh, documents, you can also do something like, okay, I have a book which has chapters, which have, uh, sections, which have paragraphs, where the paragraph is a semantically cohesive unit that you would use to, for instance, create a vector embedding of-- that

**[09:35](https://www.youtube.com/watch?v=XNneh6-eyPg&t=575s)** you can use, uh, later for vector search. But what's really inter-interesting in the graph is basically you can connect these things all up, right? So you know exa-exactly who's the predecessor, who's the successor to a chunk, who's the parent of an element.

**[09:47](https://www.youtube.com/watch?v=XNneh6-eyPg&t=587s)** And using something like, uh, vector or text similarity, you can also connect these, uh, chunks as well by, uh, an k-nearest neighbor or similarity graph, where you basically store similarities, uh, between chunks, and then you put on the relationship between them and, and, and weighted score, basically how similarity two chunks.

**[10:04](https://www.youtube.com/watch?v=XNneh6-eyPg&t=604s)** And then you can use all these relationships when you extract the context in the retrieval phase to, for instance, find what are related chunks by document, by, uh, temporal sequence, by similarity and other things, right?

**[10:16](https://www.youtube.com/watch?v=XNneh6-eyPg&t=616s)** So that's on the, on the lexical side. Um, this looks like this. So for instance, you have an, uh, RFP and you want to break it up in a structured way.

**[10:24](https://www.youtube.com/watch?v=XNneh6-eyPg&t=624s)** Then you basically create the relationships between, uh, these chunks, uh, or the, the, these, uh, subsections, uh, add the text, do the vector embeddings, and then you do it at scale, and then you get a full, uh, lexical, uh, gra-graph out of that.

**[10:38](https://www.youtube.com/watch?v=XNneh6-eyPg&t=638s)** Next phase is entity extraction, uh, which is also something that has been around for quite some time with NLP. But LLMs actually take this to the next level with their multi-language understanding, with their high flexibility, good language skills for extraction.

**[10:52](https://www.youtube.com/watch?v=XNneh6-eyPg&t=652s)** So you basically provide an, uh, graph schema and an, um, instruction prompt to the LLM, plus your pieces of information, pieces of text. Now with large context windows, you can then p-put in ten thousand, a hundred thousand tokens for extraction.

**[11:09](https://www.youtube.com/watch?v=XNneh6-eyPg&t=669s)** If you have, you can also put in already existing ground truth. So for instance, if you have exis-existing structured data where your entities, let's say products or genes or partners or clients are already existing, then you can also pass this in as part of the prompt so that the LLM doesn't do an extraction, but more an recognition

**[11:28](https://www.youtube.com/watch?v=XNneh6-eyPg&t=688s)** and, and finding, um, approach. There you find your entities, and then you extract relationships, uh, from them, and then you can store additional facts and, and, uh, additional information into store, uh, as part of relationships and entities as well.

**[11:41](https://www.youtube.com/watch?v=XNneh6-eyPg&t=701s)** So basically, in the first part, you have the lexical graph, which is representing document structure. But in the second part, you extract the relevant entities and their relationships. If you have already an existing knowledge graph, you can also connect this to an existing knowledge graph.

**[11:53](https://www.youtube.com/watch?v=XNneh6-eyPg&t=713s)** So imagine you have an, um, CRM where you already have customer clients, uh, and, and leads in your knowledge graph, but then you want to enrich this with, for instance, uh, protocol from call transcripts, and then you basically connect this to your existing structured data as well.

**[12:08](https://www.youtube.com/watch?v=XNneh6-eyPg&t=728s)** So that's also a possibility. And then in the next phase, what you can do is you can run graph algorithms for enrichment, which then, for instance, can do clustering on the entity graph, and then you generate, uh, something like, uh, communities where, uh, an LLM can generate summaries, uh, across them as such.

**[12:26](https://www.youtube.com/watch?v=XNneh6-eyPg&t=746s)** Right. And, uh, for especially last one, it's interesting because what you identify is actually cross-document, uh, topics, right? So because it's basically each sh- document is in basically temporal, uh, v- vertical representation of information.

**[12:40](https://www.youtube.com/watch?v=XNneh6-eyPg&t=760s)** But what this is, is actually it looks at which topics are reoccurring across many d- different documents. So you find these kind of topic clusters a- across, uh, documents as well.

**[12:50](https://www.youtube.com/watch?v=XNneh6-eyPg&t=770s)** Cool. So if you look at the, the second phase, the search phase, which is basically the retrieval, uh, um, part of RAG, what we see here is basically that in a graph retriever, you don't just do a simple vector lookup, uh, to get, uh, returns, uh, results return.

**[13:06](https://www.youtube.com/watch?v=XNneh6-eyPg&t=786s)** But what you do, you do an i- initial index search. It could be vector search, full text search, hy- hybrid search, spatial search, other kinds of searches to find the entry points in your graph.

**[13:15](https://www.youtube.com/watch?v=XNneh6-eyPg&t=795s)** And then you basically, uh, can take, as you can see here, um, starting from these entry points, you then follow the relationships up to a certain degree or up to a certain relevancy to f- f- fetch in, uh, additional context.

**[13:28](https://www.youtube.com/watch?v=XNneh6-eyPg&t=808s)** And this context b- can be coming from the user question, it can be external user context that comes in. For instance, when someone from, let's say, your, uh, finance department is looking at your data, you return different information than if someone from the, let's say, engineering department is, is looking at your data, right?

**[13:44](https://www.youtube.com/watch?v=XNneh6-eyPg&t=824s)** So it also takes this external context into account, how much and which context you retrieve. And then you return to the LLM to generate the answer, not just basically text fragments like you would do in vector search, but you also create, uh, return these, um, more complete, uh, subset of the, of the contextual graph, uh, to the

**[14:04](https://www.youtube.com/watch?v=XNneh6-eyPg&t=844s)** LLM as well. And modern LLMs are actually more trained on, uh, graph processing as well, so they can actually deal with these, uh, additional pattern structures where you have, uh, node-relationship-node patterns, uh, that you provide as additional context, uh, to the LLM.

**[14:20](https://www.youtube.com/watch?v=XNneh6-eyPg&t=860s)** Um, and then of course, I mentioned that you can enrich it using graph algorithms. So basically, you can s- do things like, uh, clustering, link prediction, PageRank, and other things to enrich your data.

**[14:30](https://www.youtube.com/watch?v=XNneh6-eyPg&t=870s)** Cool. Let's look at some, uh, practical examples. We don't have too much time left. Uh, so one is, uh, knowledge graph construction from unstructured sources. So there's a number of libraries.

**[14:39](https://www.youtube.com/watch?v=XNneh6-eyPg&t=879s)** Uh, you've already heard some, uh, today from people that, uh, do these kind of things. Um, so one thing that we built is an, a tool that allows you to take PDFs, uh, YouTube, uh, transcripts, uh, local documents, web articles, Wikipedia articles, and it extracts your, uh, data into a, an, a graph.

**[14:59](https://www.youtube.com/watch?v=XNneh6-eyPg&t=899s)** And let me just switch over to the, to the, uh, demo here. Uh, so this is the, this is the tool. Uh, so I, uh, uploaded, uh, information from different Wikipedia pages, YouTube videos, articles, and so on.

**[15:13](https://www.youtube.com/watch?v=XNneh6-eyPg&t=913s)** And here's, for instance, an Google DeepMind, uh, extraction. So you can use a lot of different LLMs here, and then you can also, if you want to, in graph enhancement, provide a graph schema as well.

**[15:24](https://www.youtube.com/watch?v=XNneh6-eyPg&t=924s)** So you can, for instance, say a person, uh, works for, uh, a company and, uh, add these patterns, uh, to your, um, to your schema, and then the LLM is using this information to drive the extraction, uh, as well.

**[15:38](https://www.youtube.com/watch?v=XNneh6-eyPg&t=938s)** And so if you look at the data that has been extracted from, uh, DeepMind, it is this one here. We can actually see

**[15:48](https://www.youtube.com/watch?v=XNneh6-eyPg&t=948s)** from the Wikipedia article, um, two aspects. One is the document with the chunks, which is this, uh, part of the, of the graph, right? And then the second part is the entities that have been extracted from, from this, uh, article as well.

**[16:01](https://www.youtube.com/watch?v=XNneh6-eyPg&t=961s)** So you see actually the, uh, connected knowledge graph of entities, which are companies, locations, people, and technologies. So it followed our, um, followed our schema to extract this. And then if I want to run GraphRAG, you have here a number of different retrievers.

**[16:15](https://www.youtube.com/watch?v=XNneh6-eyPg&t=975s)** So we have vector retriever, graph and full text, entity retrievers, and others, uh, that you can select. Uh, all of this is also an open source project, so you can just go to GitHub and have a look at this.

**[16:25](https://www.youtube.com/watch?v=XNneh6-eyPg&t=985s)** And so I just ran this before because internet is not so reliable here. So what has DeepMind worked on? And I get a detailed explanation. And then if I want to, I can here look at, uh, details.

**[16:36](https://www.youtube.com/watch?v=XNneh6-eyPg&t=996s)** So it shows me which sources did it use. AlphaFold, Google DeepMind, Wikipedia, another PDF. I see which chunks have been used, which is basically the full text and hybrid search.

**[16:45](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1005s)** But then I also see which entities have been used from the graph. So I can actually really see from an explainability perspective, these are the entities that have been retrieved by the GraphRAG retriever passed to the LLM in addition, uh, to the text that's connected to these entities, so it gets a richer response, uh, as such.

**[17:01](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1021s)** And then you can also do eval on that with Ragas as well.

**[17:06](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1026s)** Um, so while I'm on the screen, uh, let me just show you another thing, uh, that we worked on, which is more like an agentic approach, where you basically put these individual retrievers into, uh, an, an configuration where you have basically domain-specific retrievers, uh, that, uh, are, um, running individual separate queries.

**[17:26](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1046s)** So for instance, if you look at, uh, let's say this one, it has, uh, the query here and basically a tool with inputs and a description. And then you can have an agentic, um, loop using these tools, basically doing, uh, GraphRAG with each individual tool, taking the responses, and then doing, uh, deeper, uh, tool calls.

**[17:46](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1066s)** Uh, I'll show you a deeper example in a, in a minute. So this is basically what I showed you. This is all available as, uh, open source, uh, libraries.

**[17:54](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1074s)** You can use it yourself in, from Python as well. Uh, I showed, um, NeoConverse, which was also able not to just output text, but also, uh, charts and other visualizations, uh, networks, uh, visualizations as well.

**[18:07](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1087s)** And what's interesting here in the agentic approach, you don't j- just use vector search to retrieve your data, but you basically break down the user question into individual tasks and extract parameters and run these individual tools, um, which then are either run in sequence or in a loop to, uh, return the data, and then you get basically

**[18:25](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1105s)** these, uh, outputs back. And, uh, basically for each of these things, div- individual tools are called and, and used here. And the last thing that I want to show is the, uh, GraphRAG Python package, uh, which is basically also encapsulating, uh, all of this in construction and the retrieval in, into one package.

**[18:43](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1123s)** So you can build your knowledge graph, you can implement the retrievers and create the pipelines here. And here's an example of where I pass in, uh, PDFs plus a graph schema, and then basically, uh, it runs, uh, the import into Neo4j, and then I can, uh, in the Python notebook visualize, uh, the data later on.

**[19:03](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1143s)** And with that, I leave you with, one second,

**[19:07](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1147s)** uh, the takeaway, which is on GraphRAG.com you find all of these resources, a lot of the patterns, and, uh, we'd love to have contributions and love to talk more.

**[19:17](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1157s)** I'm outside at the, at the booth if you have more questions.

**[19:21](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1161s)** Yeah.

**[19:21](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1161s)** Thank you so much.

**[19:22](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1162s)** No, that was great, and I think you're getting it all from the expert with all the tooling. Actually, Michael's team builds a lot of the tools like Knowledge Graph Builder.

**[19:29](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1169s)** Um, very excited you all came to the GraphRAG track and hope to chat with you all more. If you have questions for me and Michael, just meet us in the Neo4j booth across the way.

**[19:38](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1178s)** Thank you.

**[19:38](https://www.youtube.com/watch?v=XNneh6-eyPg&t=1178s)** Thank you. [audience applauding] [upbeat music]
