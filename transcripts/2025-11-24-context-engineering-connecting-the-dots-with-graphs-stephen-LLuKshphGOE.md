---
title: "Context Engineering: Connecting the Dots with Graphs — Stephen Chin, Neo4j"
video_id: "LLuKshphGOE"
url: "https://www.youtube.com/watch?v=LLuKshphGOE"
upload_date: "2025-11-24"
date_precision: "exact"
duration: "26:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4727
---

# Context Engineering: Connecting the Dots with Graphs — Stephen Chin, Neo4j

[Watch on YouTube](https://www.youtube.com/watch?v=LLuKshphGOE) · uploaded 2025-11-24 · 26:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/LLuKshphGOE-context-engineering-connecting-dots-graphs))

## Transcript

**[00:01](https://www.youtube.com/watch?v=LLuKshphGOE&t=1s)** Hello everybody, and welcome to my session at AI Engineer Code Summit. And I'm gonna talk a bit about how you can connect the dots with graph technology and solve problems like context engineering, um, improving retrieval patterns, and also agentic memory.

**[00:17](https://www.youtube.com/watch?v=LLuKshphGOE&t=17s)** So we're gonna have a lot of fun. My name is Stephen Chin. I'm VP of Developer Relations at Neo4j, and you can find me on all the different social media outlets with my handle, [REDACTED:username].

**[00:27](https://www.youtube.com/watch?v=LLuKshphGOE&t=27s)** So excited you're all here to join for the session today, and I think this is how a lot of us have felt the past couple years as AI technology has basically taken our jobs away.

**[00:40](https://www.youtube.com/watch?v=LLuKshphGOE&t=40s)** We've become slaves to, um, AI programming, to prompt developments, to building things off AI models. Now, it's not all bad. I mean, we, we have a lot more time to, to play games, to hang out in the matrix.

**[00:52](https://www.youtube.com/watch?v=LLuKshphGOE&t=52s)** But what we really wanna be doing is we wanna be doing things which are higher value. So this is where context engineering comes in the picture and transforms what we've traditionally been doing with kind of one-shot clever phrasing, prompt engineering to get different results out of the AI, and we're evolving that to have a more dynamic and,

**[01:12](https://www.youtube.com/watch?v=LLuKshphGOE&t=72s)** and more wider scope of things which we're feeding the AI as context, which gives us much better results. So, um, this allows us to feed the desire of agents to get even more context and information to do things together, um, to have more dynamic models and applications, to make our applications goal-driven, um, selectively curate the information for

**[01:36](https://www.youtube.com/watch?v=LLuKshphGOE&t=96s)** the relevancy of the particular domain which we're working in. So if you're working in a, um, an enterprise domain, if you're working with a lot of business context, this is particularly important.

**[01:45](https://www.youtube.com/watch?v=LLuKshphGOE&t=105s)** And then we can structure the input and get a lot more signal over all the noise of what's being entered into the model, which is one of the biggest problems with models today.

**[01:53](https://www.youtube.com/watch?v=LLuKshphGOE&t=113s)** Um, huge context windows, but very little attention focus, and simply not looking at the right parts of the context to give us good results. And this allows us to think not like prompt engineers, but like information architects, where we're building the model context, which actually gives us superior results coming out of the AI.

**[02:14](https://www.youtube.com/watch?v=LLuKshphGOE&t=134s)** And this evolves us from being, um, you know, your traditional trapped matrix worker to being superheroes. So this is, this is where we wanna be. We wanna be in control of our destiny.

**[02:25](https://www.youtube.com/watch?v=LLuKshphGOE&t=145s)** We wanna be able to give the agents all of the information, all the context which they need to perform the task and to do exactly what we wanna get for results out of it.

**[02:34](https://www.youtube.com/watch?v=LLuKshphGOE&t=154s)** And there's a lot of tools at our disposal now which allow us to manipulate, control the context, and really, um, feed the AIs all the information which they need to be successful.

**[02:44](https://www.youtube.com/watch?v=LLuKshphGOE&t=164s)** So in the kind of the scope of context engineering, there's a whole bunch of things which are clearly, um, part of the domain that this now encompasses. So one is prompt engineering.

**[02:56](https://www.youtube.com/watch?v=LLuKshphGOE&t=176s)** Of course, we need to design, engineer good, good prompts, um, make sure that the AI actually has the right instructions, the right information, and the right grounding which it needs to do its job well.

**[03:08](https://www.youtube.com/watch?v=LLuKshphGOE&t=188s)** But we also need to pull in from different data sources by using things like Retrieval-augmented generation. So, um, RAG is still very relevant for the ability to pull in data from enterprise context, from different business contexts, and then supply that as additional information to the AI that it can use to make decisions.

**[03:27](https://www.youtube.com/watch?v=LLuKshphGOE&t=207s)** Um, pulling in state and history as well. So now we actually want our models want memory, um, both short-term memory, so they can collaborate with each other, and also long-term memory, so they remember the conversation state, the history, and, um, they can do more effective long-term operations.

**[03:45](https://www.youtube.com/watch?v=LLuKshphGOE&t=225s)** And we also want to be able to structure the output in a meaningful way, so we can actually feed into not only other applications, but other tools and things which we need to collaborate with and integrate our, um, context with.

**[03:58](https://www.youtube.com/watch?v=LLuKshphGOE&t=238s)** And when you put this all together, this is kind of the, the scope and domain of context engineering. Now, one of the big focuses of this is all about memory.

**[04:08](https://www.youtube.com/watch?v=LLuKshphGOE&t=248s)** So it's all about how we capture the AI memory and what we're able to do with it. So, um, there's kind of two main categorizations of memory. One is short-term memory, so this is what the AI is currently working with on the current tasks.

**[04:23](https://www.youtube.com/watch?v=LLuKshphGOE&t=263s)** Um, we wanna compress as much information as possible into the short-term memory and give it relevant results which are high up in the context window. Um, be able to integrate tool results into this as well, although, you know, not give it too much information from tools, especially from previous exchanges where the tools might have dumped a lot

**[04:40](https://www.youtube.com/watch?v=LLuKshphGOE&t=280s)** of output or information which will fill our context window. Um, and in addition to this, we also need to mix in long-term memory. So things which you've learned over a long set of conversations, which might be episodic.

**[04:53](https://www.youtube.com/watch?v=LLuKshphGOE&t=293s)** Um, we need to figure out the s- semantic and the structural meaning of past conversations. Um, kinda pull this out into things which can either be used as instructions for the AI and also for procedures and operations which we can use to, to guide and plan the artificial intelligence.

**[05:12](https://www.youtube.com/watch?v=LLuKshphGOE&t=312s)** And, um, when we put this together, this helps us pull the more relevant context higher up into the context window, fill in the gaps, and then avoid a lot of the noise which gives us bad results or, um, hallucinations or other problems coming from our AI applications.

**[05:30](https://www.youtube.com/watch?v=LLuKshphGOE&t=330s)** And, um, memory is really the core of what we need to accomplish. Um, you know, if you're plugging yourself up to the matrix, this is where you sy- synergize all of your memories, all the things which you wanna get into the AI together with, um, your neur- own mind, your own neural network that you want to, um,

**[05:49](https://www.youtube.com/watch?v=LLuKshphGOE&t=349s)** express. And it's extremely important right now because LLMs are only as good as the quality of the response that they're getting from the data. So if you give them bad data, if you give them garbage, then you are gonna get garbage back out again.

**[06:01](https://www.youtube.com/watch?v=LLuKshphGOE&t=361s)** So we need to give them the, the right information in the context window and kind of limit and give it, um, move it up as high as possible. Be able to do more dynamic prompting with things like DSPy and BAML.

**[06:14](https://www.youtube.com/watch?v=LLuKshphGOE&t=374s)** Um, ability to do more reasoning, um, so we can do internal context engineering on top of our data. This will turn us from human developers into agents, where we're actually using more agent technology to fuel our applications to build things.

**[06:31](https://www.youtube.com/watch?v=LLuKshphGOE&t=391s)** Um, and then this allows us to focus more on the time which we're doing our tests rather than just focusing on the time which we're training our models. Um, so together when we have more context now, it allows us to do better things, but then it's still important that we really have structured inform-information, relevant inputs, and this

**[06:53](https://www.youtube.com/watch?v=LLuKshphGOE&t=413s)** improves the reliability and explainability of our models that come out of it. Um, so one of the ways which we can do this is by leveraging knowledge graphs. Knowledge graphs are a technology which has been around for a while, but they're very applicable for AI because they fill in that gap between the AI, which is very good

**[07:12](https://www.youtube.com/watch?v=LLuKshphGOE&t=432s)** at, um, creating things, building things, kind of pulling from different sources it has, but, um, structured information. Knowledge graphs are a structured representation to understand a bit about how a knowledge graph is constructed.

**[07:26](https://www.youtube.com/watch?v=LLuKshphGOE&t=446s)** It's typically built with facts, which are, are nodes about people, places, events, or things. Those are linked together by relationships or, um, um, lines between them, which reference how those things are related.

**[07:40](https://www.youtube.com/watch?v=LLuKshphGOE&t=460s)** It's very easy for both humans and LLMs to read knowledge graphs, so s- both acts as a, um, organizing concept, but also a way which you can understand what your AI is doing and actually look at some of the data behind it.

**[07:53](https://www.youtube.com/watch?v=LLuKshphGOE&t=473s)** And, um, it can be of... also very useful as a digital twin of your organization, of your supply chain, of, um, a whole bunch of different processes in your organization.

**[08:04](https://www.youtube.com/watch?v=LLuKshphGOE&t=484s)** And the basic construct of a knowledge graph is, um, nodes, which represent different people in the situation, relationships, and then you can attach properties to these nodes. So this is an example of a knowledge graph where you have two people, they know each other, they live with each other.

**[08:20](https://www.youtube.com/watch?v=LLuKshphGOE&t=500s)** Well, one person lives with the other, so I guess technically it's Anne's house. And they both drive a car. Now, the car is owned by Dan or, or by Anne, but it's driven by Dan as well.

**[08:33](https://www.youtube.com/watch?v=LLuKshphGOE&t=513s)** So they both have a relationship with the car, and they have a relationship with living with each other, and you can see the, there's attributes on this, how long has Dan lived or driven the car, the type of car, so it's a Volvo, um, it's a, um, model V70, some information about it, and also some embeddings.

**[08:52](https://www.youtube.com/watch?v=LLuKshphGOE&t=532s)** So we can also encapsulate embeddings on the graph as well, so we can do vector lookups. And this allows us to do fairly complex things as we build larger knowledge graphs to capture all this information.

**[09:06](https://www.youtube.com/watch?v=LLuKshphGOE&t=546s)** And what knowledge graphs gives the benefit of is all of that knowledge, context, and enrichment that we can build into a representation of knowledge. In addition to LLMs, which have kind of that language, reasoning, and creativity, and when we put them together, we can do really powerful things.

**[09:23](https://www.youtube.com/watch?v=LLuKshphGOE&t=563s)** Um, so we talked a bit about RAG being an essential part of context engineering, and a even better way of doing RAG is GraphRAG. Now, what is GraphRAG? So GraphRAG is any retrieval pipeline which also uses graphs as part of the retrieval process.

**[09:43](https://www.youtube.com/watch?v=LLuKshphGOE&t=583s)** And so, um, an example of this is a user asks a question,

**[09:48](https://www.youtube.com/watch?v=LLuKshphGOE&t=588s)** um, it goes to the LLM, and it does a search, and it asks for if there's any relevant information, which will go a, as a query out to a knowledge graph.

**[09:56](https://www.youtube.com/watch?v=LLuKshphGOE&t=596s)** This then gets passed in as additional context to the LLM when it's answering the question, and then the LLM gives an enriched answer, which is more relevant. So it's, it's a...

**[10:06](https://www.youtube.com/watch?v=LLuKshphGOE&t=606s)** will give you more relevant results than just a vector similarity search because you also have information about relationships, about nodes, about community grouping, more context. So you can now get domain information, factual information, structured knowledge on your subject.

**[10:23](https://www.youtube.com/watch?v=LLuKshphGOE&t=623s)** You can explain what the LLM is actually doing because you can see the part of the knowledge graph which got passed to the LLM, and you can also evolve the knowledge graph over time, and you can now start to i-implement overlays like role-based access.

**[10:35](https://www.youtube.com/watch?v=LLuKshphGOE&t=635s)** So you can say only these people get access, for example, in a, um, patient i-information system. Only the doctor would have access to the diagnosis, but only the person who, um, handles the administrative information would have access to phone numbers or addresses or other personal information about the patient.

**[10:55](https://www.youtube.com/watch?v=LLuKshphGOE&t=655s)** So it allows you to kind of overloas- overlay that role-based access directly on the knowledge graph and then instruct the LLM on what information it's allowed to respond with.

**[11:05](https://www.youtube.com/watch?v=LLuKshphGOE&t=665s)** And, um, knowledge graphs allow this sort of explainable AI. So in a, in a large graph with a lot of nodes and a lot of information, now you can store the learnings from the user and agents into the interactions of the graph context.

**[11:18](https://www.youtube.com/watch?v=LLuKshphGOE&t=678s)** You can start to visualize conversation flows with the addition of reasoning. You can analyze the context data of agent systems about performance, um, identify opportunities for improvement over time of the, um, either the, um, the quality of the results which are passing in, the relationships, um, removing duplicate nodes so that you get better quality results coming out

**[11:41](https://www.youtube.com/watch?v=LLuKshphGOE&t=701s)** of it. So it gives you a lot of control over the application and the ability to modify and control what the AI is answering, kind of like you're, you're training in a, in a dojo.

**[11:51](https://www.youtube.com/watch?v=LLuKshphGOE&t=711s)** So I think, uh, you know, in the, in the film, Neo spends a lot of time doing virtual training, improving his skills with different programs he's loaded up. And, um, this is how we're able to do a lot of amazing things, like this demo which I'm gonna show you.

**[12:05](https://www.youtube.com/watch?v=LLuKshphGOE&t=725s)** So the first demo we're gonna show is a, um, GraphRAG demo using the LLM Knowledge Graph Builder. So I've already set up a Neo4j Aura instance, this is the, um, um, online free version of Neo4j.

**[12:19](https://www.youtube.com/watch?v=LLuKshphGOE&t=739s)** You can see I have a, a running instance with a bunch of relationships loaded up. And to load up those relationships, I use the Knowledge Graph Builder. The Knowledge Graph Builder is a very simple web application.

**[12:31](https://www.youtube.com/watch?v=LLuKshphGOE&t=751s)** It's open source, and it lets you do a couple things. So it lets you upload files, so you can drag and drop different files into the user interface. Before the presentation, I loaded up a couple representative files of a, um, supply chain use case.

**[12:45](https://www.youtube.com/watch?v=LLuKshphGOE&t=765s)** One is a supply chain document, and as you can see here, it has a whole bunch of information about different artifacts, um, and the digital signatures of them and the relationship in front of them.

**[12:57](https://www.youtube.com/watch?v=LLuKshphGOE&t=777s)** And the second one is the more interesting one. This is a, a VEX document, which is a security standard, and it talks about some vulnerabilities, um, in this case, inside the Jackson library, and talks a bit about, um, how to remediate with it, which versions are affected, um, which commits fix it, and all that good stuff.

**[13:16](https://www.youtube.com/watch?v=LLuKshphGOE&t=796s)** So, um, we have quite a bit of information which we loaded up. And then what I've done is I've already dropped those into the knowledge graph, and we can take a look at what got generated by the LLM.

**[13:28](https://www.youtube.com/watch?v=LLuKshphGOE&t=808s)** So it takes this through an ingest phase, um, where the LLM actually builds out a knowledge graph, and then we can see that the-- some of these nodes represent different parts of the, um, VEX document.

**[13:41](https://www.youtube.com/watch?v=LLuKshphGOE&t=821s)** Um, here we can see some information about, um, um, who found the vulnerability, information about the, um, vulnerability database URL, and, um, all this stuff is connected with different relationships, and this allows us to query, navigate, and traverse this information to build better responses for the LLM.

**[14:01](https://www.youtube.com/watch?v=LLuKshphGOE&t=841s)** So what we're gonna do in this demo is we're gonna take this knowledge graph, which we built, and then we're going to run an LLM which does a two-pass process.

**[14:12](https://www.youtube.com/watch?v=LLuKshphGOE&t=852s)** The first pass, it's going to do a vector lookup and find a similarity search to find related nodes in the knowledge graph. And the second pass, it's going to take those nodes which are related to the result, find related nodes, and then pass those in as context to the LLM.

**[14:30](https://www.youtube.com/watch?v=LLuKshphGOE&t=870s)** And ideally, what we'd, what we'd like to get from the LLM is that, um, it will answer questions with information it has from the knowledge graph, and then it won't be able to answer questions or refuse to answer questions with things which are outside of that knowledge, um, pool.

**[14:45](https://www.youtube.com/watch?v=LLuKshphGOE&t=885s)** So let's ask it, um, about vulnerabilities in the, in the Jasper library. So Jasper is another, um, Java library that's very commonly used. It wasn't actually referenced in the VEX document.

**[15:01](https://www.youtube.com/watch?v=LLuKshphGOE&t=901s)** So we're-- in this case, we're hoping to get a no response. Okay. So that's amazing. I, I made a typo. I should have said Jackson.

**[15:12](https://www.youtube.com/watch?v=LLuKshphGOE&t=912s)** Let's see what we get when we, um, ask about the Jackson library, even with the typo, because LLMs know that humans aren't perfect, and they're very good at fixing our mistakes.

**[15:21](https://www.youtube.com/watch?v=LLuKshphGOE&t=921s)** And, um, here we can see that it actually pulled that information about the Jackson Databind library with an XML injection attack. It knows a bit about the vulnerability, what version it's in, um, whether it's fixed and at which version it's fixed.

**[15:37](https://www.youtube.com/watch?v=LLuKshphGOE&t=937s)** And, um, all this information is, is pulled from and aggregated off the knowledge graph. So, um, it gives us quite a lot of information, um, very detailed and, and very focused because it's grounded in a, um, data which is, um, very, um, uh, complete.

**[15:55](https://www.youtube.com/watch?v=LLuKshphGOE&t=955s)** Um, it's finite, and it's something we can edit, modify, and change the response over time. So knowledge graphs are a very powerful tool. It allows us to do things like this where we can, um, get better responses and better answers.

**[16:09](https://www.youtube.com/watch?v=LLuKshphGOE&t=969s)** And now with knowledge graphs at our disposal, now we can, we can go and we can fight the, um, the evil agents. Actually, it's kind of ironic that the, um, the agents of the Matrix film were, um, the bad guys, but actually they operated and acted a lot like modern agents, where we're having LLMs collaborate, pool together,

**[16:31](https://www.youtube.com/watch?v=LLuKshphGOE&t=991s)** and, um, cooperate on different algorithms. And even the agents of the film had different personalities and, um, different types, um, kinda like individual agents. So, um, we need to power up and, and get our, um, Matrix and graph skills up to a level where we can go tackle the agents with new tools like memory retrieval.

**[16:51](https://www.youtube.com/watch?v=LLuKshphGOE&t=1011s)** So we, we talked a bit about graph retrieval and, um, graphs are also a great tool and mechanism which you can use to do, um, memory retrieval as well.

**[17:01](https://www.youtube.com/watch?v=LLuKshphGOE&t=1021s)** So we can do search, um, in, in memory, use graph memory retrieval tools. We have an open source MCP server which does a lot of this for graph retrievals.

**[17:11](https://www.youtube.com/watch?v=LLuKshphGOE&t=1031s)** And now you can q-query the graph not only for knowledge graphs, but also vectors as we did in the last, um, example. And we can also use graph data science algorithms like, um, community groupings or k-nearest neighbors or different graph algorithms which allow us to get, um, pull some insights out of the relationship and the structure of

**[17:31](https://www.youtube.com/watch?v=LLuKshphGOE&t=1051s)** the graph, pull back relevant information, and then pass this as additional context, um, either for short-term or long-term memory into the agent loop, um, where now we're feeding the agent with additional information and context from either, um, a short-term memory source about the current conversation or knowledge pulled in, like kind of what we showed in the previous

**[17:53](https://www.youtube.com/watch?v=LLuKshphGOE&t=1073s)** example from a graph or from a long-term structure of memory where we memorize, um, previous conversations, give them temporal information, and then structure those into a memory that can be retrieved from the graph.

**[18:07](https://www.youtube.com/watch?v=LLuKshphGOE&t=1087s)** And, um, now we're able to use graph memory to capture knowledge in the form of entities and relationships between them, where some nodes have the relevant properties such as text details and headings, time, and location on top of them.

**[18:18](https://www.youtube.com/watch?v=LLuKshphGOE&t=1098s)** So this is kind of a, a visual representation of our, of our graph, our memory graph. Some of these properties get vector embedded, and this enables us to do vector-based semantic search.

**[18:28](https://www.youtube.com/watch?v=LLuKshphGOE&t=1108s)** So now we can do semantic search on the graphs via projections into vector space. But then we can also use algorithms like k-approximate nearest neighbors, community groupings, um, PageRank algorithms on top of the graph to answer different types of questions and to kind of bubble up the most relevant results into the context.

**[18:51](https://www.youtube.com/watch?v=LLuKshphGOE&t=1131s)** This gives us quite a lot of power 'cause we can do both the vector embeddings, but we can also

**[18:57](https://www.youtube.com/watch?v=LLuKshphGOE&t=1137s)** do additional graph algorithms on top of it.

**[19:02](https://www.youtube.com/watch?v=LLuKshphGOE&t=1142s)** Okay, so now we have our, our superpower with our, our graph. We're, we're able to do amazing things which aren't possible just with, um, vector embeddings and similarity searches, kind of like, like the bullet time in the Matrix films.

**[19:15](https://www.youtube.com/watch?v=LLuKshphGOE&t=1155s)** Um, this will allow us to do amazing stunts and to evade the, um, um, the agents. But let's give a quick example of how this would actually work in practice.

**[19:24](https://www.youtube.com/watch?v=LLuKshphGOE&t=1164s)** So let's say, uh, my question to the LLM was, "Let's update this presentation from the last time I presented with Sid," who's my colleague in India. Um, so we can now search this information in the graph, and there's two relevant people for this, right?

**[19:39](https://www.youtube.com/watch?v=LLuKshphGOE&t=1179s)** So it's, it's me, um, VP of DevRel, it's Sid, who's a community manager, and the event, and the last time we presented it was at an event called GIDS, um, which is, uh, an event in Bangalore, awesome developer conference.

**[19:54](https://www.youtube.com/watch?v=LLuKshphGOE&t=1194s)** So, um, now we have kind of that temporal relationship with the two people and then an event. And we can add to this the, the memory record at a particular time of the presentation.

**[20:08](https://www.youtube.com/watch?v=LLuKshphGOE&t=1208s)** So now we're pulling back information about this presentation at a specific point in time, and we can pass this in as context to the LLM. So when we ask it to update the presentation, we both have the context of who presented, where they presented, and the time period in which they presented for the LLM to build additional

**[20:27](https://www.youtube.com/watch?v=LLuKshphGOE&t=1227s)** information on top of it. This is only possible because we can do this, um, multi-stage query with graphs. Graphs excel in use cases where you're able to pull in multiple facts which are related, um, but don't get pulled back in a single query.

**[20:43](https://www.youtube.com/watch?v=LLuKshphGOE&t=1243s)** If you can do it in a, in a one-shot or you can get a, a single similarity search, um, standard vector RAG is, is fine for those sorts of use cases.

**[20:52](https://www.youtube.com/watch?v=LLuKshphGOE&t=1252s)** It's where the relationships are two or more where you get the real value from doing, um, graph RAG and graph memory.

**[21:01](https://www.youtube.com/watch?v=LLuKshphGOE&t=1261s)** And, uh, this allows us to do a whole bunch of different types of graph retrievers. So, um, we could do explicit retrieval queries where we have pre-canned retrieval queries with different entry points and retrieving some context.

**[21:11](https://www.youtube.com/watch?v=LLuKshphGOE&t=1271s)** So this gives us some great information from the graph, but we can do better by doing text to Cypher, so fine-tuning the LLM with the schema, generating a query for the question.

**[21:21](https://www.youtube.com/watch?v=LLuKshphGOE&t=1281s)** And then we can kind of take this to the next level with agentic traversal, where we iteratively navigating over the graph, collecting information until we answer it, and using an appropriate set of tools.

**[21:30](https://www.youtube.com/watch?v=LLuKshphGOE&t=1290s)** And to show an example of this, um, we're gonna use the same knowledge graph which I loaded up again in our demo number two. But this time, we're gonna query that knowledge graph using Claude Code.

**[21:44](https://www.youtube.com/watch?v=LLuKshphGOE&t=1304s)** So what I've done is I've hooked up Claude Code using the, um, Neo4j MCP Cypher, um, MCP server, which is an open source extension called the Neo4j Cypher MCP server, which I've already configured with the database settings.

**[22:00](https://www.youtube.com/watch?v=LLuKshphGOE&t=1320s)** And now when we talk to Claude and we ask it a question, it can answer with that additional graph context that it can tell us things. So I put a few keywords into the MCP server like, um, graph and database, and we can ask it, um, "What do you know about the Jackson vulnerability,

**[22:18](https://www.youtube.com/watch?v=LLuKshphGOE&t=1338s)** uh, based on your graph database?" And so now in addition to, you know, pulling in information from its standard knowledge sources, it's gonna use the Neo4j MCP server and then query it to get additional information.

**[22:32](https://www.youtube.com/watch?v=LLuKshphGOE&t=1352s)** And you can see that it's doing this multiple step plans, um, search of the graph. So first it gets back the schema of the graph so it can understand the relationships and how the graph is structured.

**[22:44](https://www.youtube.com/watch?v=LLuKshphGOE&t=1364s)** Now that it understands the schema of the graph, it can go back and it can make a bunch of queries to get information about the particular vulnerability. So it's firing off a bunch of different Cypher queries.

**[22:54](https://www.youtube.com/watch?v=LLuKshphGOE&t=1374s)** Cypher is the, um, graph query language for Neo4j, and most graph databases support it. It's also now a standard. The GQL standard that's ratified by ISO is, um, basically is a subset of Cypher.

**[23:09](https://www.youtube.com/watch?v=LLuKshphGOE&t=1389s)** And now that it got back information about the vulnerabilities, it's pulling back some of the text chunks to get additional context which are hanging off of those nodes. And this way it can give us a, a very complete answer with as much information and context as possible from the graph.

**[23:25](https://www.youtube.com/watch?v=LLuKshphGOE&t=1405s)** And the, the main difference between this approach w- compared to the previous one is the previous approach was relatively fast, but you-- the level of detail it gave us on the CVE was limited.

**[23:40](https://www.youtube.com/watch?v=LLuKshphGOE&t=1420s)** When we give a, an, an agent, in this case we're giving the Claude agent the ability to kind of have at it for the graph, do traversals, get information, do more traversals, you can see that it gives us back very detailed information about the vulnerability.

**[23:53](https://www.youtube.com/watch?v=LLuKshphGOE&t=1433s)** So it figured out the CVE number, the affected vulnerability, the type of attack, the severity, and a technical description of the attack, so it's a lot more detailed than what we got before.

**[24:04](https://www.youtube.com/watch?v=LLuKshphGOE&t=1444s)** And it tells us specifically what versions we need to upgrade to remediate the attack, um, and gives us some advisory information as well about this. So, um, if we were trying to develop a, um, vulnerability report or something to kind of explain w- how we should as an organization, um, address this vulnerability, um, using this sort of

**[24:23](https://www.youtube.com/watch?v=LLuKshphGOE&t=1463s)** agentic multi-step, um, MCP retrieval approach is quite powerful because you can see that it gives us, um, the best possible response since it's able to go back and keep pulling additional information from the knowledge graph that it needs.

**[24:38](https://www.youtube.com/watch?v=LLuKshphGOE&t=1478s)** Okay, so we've seen a few different ways which we can apply knowledge graphs to solve and improve the context of our AI applications. So now that we know that we need graphs, we need, we need a lot of graphs, and the best place to find information about graph technology and getting a lot of different use cases for

**[24:56](https://www.youtube.com/watch?v=LLuKshphGOE&t=1496s)** graphs is GraphAcademy. It's a entirely free resource to learn about, um, both Cypher queries. It has courses on Cypher queries, has courses on GraphRAG with examples in both Python and TypeScript.

**[25:09](https://www.youtube.com/watch?v=LLuKshphGOE&t=1509s)** Um, we have some more advanced, um, GraphRAG courses coming up as well. So, um, a lot of information which is all free and very hands-on for you to get started and actually build your first application, kind of like the ones which I showed here in the presentation.

**[25:21](https://www.youtube.com/watch?v=LLuKshphGOE&t=1521s)** Um, now, if we want even more knowledge, kind of a wider span, we can then go to Nodes AI 2026, which is our free online virtual conference. Um, this is following up the amazing Nodes conference we had last week with, um, over 13,000 registrants, so it was a huge event.

**[25:41](https://www.youtube.com/watch?v=LLuKshphGOE&t=1541s)** And Nodes AI is all about AI for, um, an entire day with AI-focused sessions. The CFP is open right now if you'd like to submit, and it's free to attend and watch all the sessions.

**[25:53](https://www.youtube.com/watch?v=LLuKshphGOE&t=1553s)** And if we wanna really get down and, you know, beat the architect at his own game, then we need a lot of deep research and information, and the best place for that is Graphrag.com, which is a community site which we support, um, where it has all the latest research on different GraphRAG approaches, um, how-to guides and conceptual

**[26:17](https://www.youtube.com/watch?v=LLuKshphGOE&t=1577s)** information about how to implement GraphRAG, and just a general resource which will help you to up-level your ability to apply graphs to different problem domains, um, with a whole bunch of, of the cutting-edge latest research which is coming out.

**[26:33](https://www.youtube.com/watch?v=LLuKshphGOE&t=1593s)** So, um, exciting stuff. Thank you very much for joining me for the session today, and I hope you learned a little bit more about how you can use graphs to connect the dots and improve your context engineering for your AI applications.
