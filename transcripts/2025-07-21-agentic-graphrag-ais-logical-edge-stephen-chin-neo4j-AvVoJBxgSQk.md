---
title: "Agentic GraphRAG: AI’s Logical Edge — Stephen Chin, Neo4j"
video_id: "AvVoJBxgSQk"
url: "https://www.youtube.com/watch?v=AvVoJBxgSQk"
upload_date: "2025-07-21"
date_precision: "exact"
duration: "15:27"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2885
---

# Agentic GraphRAG: AI’s Logical Edge — Stephen Chin, Neo4j

[Watch on YouTube](https://www.youtube.com/watch?v=AvVoJBxgSQk) · uploaded 2025-07-21 · 15:27 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/AvVoJBxgSQk-agentic-graphrag-ais-logical-edge))

## Transcript

**[00:00](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=0s)** [on-hold music] My name's Stephen Chin.

**[00:16](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=16s)** I run the developer relations team at Neo4j. Um, actually, I just started writing a, um, a new book on GraphRAG with O'Reilly, so that was my weekend was writing chapters.

**[00:29](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=29s)** Um, first chapter done, so I think, I think we'll actually put, like, the pre-release version of it up soon. Um, and what I am gonna talk about for the next ten minutes is agentic GraphRAG and a little bit about how you can accomplish this.

**[00:42](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=42s)** Okay? So, um, first of all, who, who here is familiar with graph databases?

**[00:48](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=48s)** Okay, that's really good. Okay, you are, you are well above and ahead of the curve. Um, how many folks have, have given, um, GraphRAG a try to, to build systems using graphs?

**[01:00](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=60s)** Okay, so one guy in the back, he's the expert, if you have any questions [laughs]

**[01:06](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=66s)** ask him. And just to set the context on, like, like, why is, um, we, we need... We basically have a problem with a lot of agentic systems where they're not meeting use cases.

**[01:16](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=76s)** This was, you know, Gartner's prediction of doom and utter failure. Um, and they have a lot of hallucinations in them. And so, um, this is an example. I'm like-- I'm gonna kind of breeze through this a little bit, but I basically asked the OpenAI o3 reasoning API to solve, like, a, a question about biases, reasoning, and math.

**[01:35](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=95s)** And the, the basic problem is it, it doesn't do a good job if you don't give it enough deep information sources of answering things correctly. And, um, the, the question is like how many girls you can fit in a classroom.

**[01:46](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=106s)** So, like, it's a tech computer science bias. It's a little bit about, like, math and reasoning 'cause I ask it about a grid. It, it, it inaccurately anchors, um...

**[01:56](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=116s)** These are the grid sizes which you could choose and the number of girls you can fit. It inaccurately anchors on some article about a, um, um, non-attacking kings problem, assumes the square's-- it's a square, like grid.

**[02:10](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=130s)** So, like, the audience, you guys always win against the reasoning AI, even though it takes forty seconds to, to noodle on this. And it, it further... So I ask, like, um, are the, are the girls and boys gonna go to home economics or to, um, um, whatchamacallit, to, to sports?

**[02:28](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=148s)** And again, it-- this is both a bias and also I misled it by giving information about the ratio of girls and boys, and it comes up with an answer calculating that all the girls will go to cooking class.

**[02:41](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=161s)** Which is, which is horrible. I mean, I, I'm the chef at home and I, I love cooking. Um, so I think that these, these are the biases. Now, this is kind of funny because we can reason about the situation and it's like, it's a problem that we can think about.

**[02:54](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=174s)** But imagine if this was, like, in life sciences about drug discovery or if you're sup-- or if you're solving a supply chain issue. So the fact the LLM has, has gone and inserted biases, it's done incorrect reasoning along the way, this means you're gonna get the wrong business results.

**[03:11](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=191s)** And it's very hard to figure this out. So basically, the, the problem is the, the LLM is good at extrapolating information, like, like doing language tasks, figuring out things, and it, it gives the impression of intelligence where there's, there's no real intelligence.

**[03:26](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=206s)** There's no real kind of human reasoning behind it. And so we, we over-ascribe things it can do, and there's a bunch of things it can't do well. Now, those, those are things that knowledge graphs are actually really good at.

**[03:40](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=220s)** So one way we can solve this problem is by throwing more computers at it, more agents, right? And, um, agentic systems are good at improving the quality of results because you have LLMs talking to each other and reasoning with each other about the problem.

**[03:55](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=235s)** So, like, you know, basically you have agents who observe, they think, and they take actions. So you have different types of agents which are doing different things in the workflow.

**[04:03](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=243s)** Um, an agentic runtime might look something like this, where you, you're building out and you have a, um, orchestration layer which is, is working on the agents. You have some gen AI models hooked up.

**[04:14](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=254s)** You have some tools. Um, and then these all collaborate to give you better results than one LLM to give you to-- can give you together. Now, the challenge with this is that it's a very monolithic architecture.

**[04:27](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=267s)** It's hard to maintain. It's hard to swap out the tools. And it also kind of puts you in a situation where you can't secure the system, you can't do a bunch of things.

**[04:36](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=276s)** So a good way to solve this is using MCP.

**[04:40](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=280s)** You kind of use MCP as your tools where your agents are talking to them. Um, with MCP now, you have your servers and you have your data sources which are now talking to each other.

**[04:51](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=291s)** Um, you have your client and server, so now you can give it, um, you know, files or database records. You can give it a graph database as the system of record.

**[05:00](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=300s)** And we built a bunch of tools at Neo4j on top of MCP. So we built a, um, a Cypher tool, which Cypher is the query language for graph databases.

**[05:10](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=310s)** Um, so what basically it'll, it'll use, it'll-- When you ask the MCP server, it gives capabilities to generate Cypher queries off of prompts or questions or the things you want to pass it.

**[05:20](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=320s)** We have a memory module, so this gives you some agent memory you can use to plug into agentic systems. And then we also have, um, uh, MCP on top of our cloud APIs if you wanna provision databases or do different things on top of it.

**[05:33](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=333s)** And I think this is a pattern you'll see with a lot of people who are the vendors who are building things, is now you can plug these tools into your agent architecture and you can use them together with your, your graph.

**[05:44](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=344s)** Typically, like, agents are represented in some sort of graph. This is a picture of a LangGraph agent. And you can layer memory on top of it. So these are all folks who just spoke in our panel.

**[05:56](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=356s)** So Zep, Cognee, Mem0 were all talking about their approach to agents. Um, actually, they all run on top of Neo4j. Um, so they use Neo4j as the core graph database as, uh, some of them are pluggable, so you can choose your graph database of choice.

**[06:11](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=371s)** But they're a really good way of giving memory to your agents, which is graph based and matches the way LLMs want to store, communicate, and retrieve information. And, um, also, um, one of our other speakers on the GraphRAG track showed his architecture for doing video search and summarization, and if you notice, um, they, they do a bunch

**[06:31](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=391s)** of this already, right? So they, they do short-term memory, they have, um, a whole bunch of lookup information, and they give you a choice of, they, they have both a GraphRAG pipeline and a vector pipe.

**[06:43](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=403s)** So I, I highlighted the GraphRAG in, in red, and the reason they're doing this is because when you use GraphRAG, you get some advantages in terms of the results coming back, and typically a lower rate of hallucinations.

**[06:56](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=416s)** This would be your, like, direct LLMs are kind of, you know, they give you very generic responses to a healthcare question. Um, baseline RAG, you get better results back, but it's, it's incomplete because it's doing, um, [lip smack] basically it's doing vector similarity.

**[07:11](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=431s)** So similarity is not relevance. It, it doesn't mean it actually understands the problem. Um, this would be a system which does GraphRAG, and the, the typical pattern that would get you this is, um, first do your search in a, in a vector search.

**[07:26](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=446s)** You could use a vector database. We also support vector search on top of Neo4j, and it gives you back results, and that's a good way of translating the question into, like, vectors.

**[07:35](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=455s)** And then you have mappings from the vector embeddings to your graph, and you f- you pull back the nodes which are relevant. So in this case, like you're asking about a, um, emphysema, you'd get back the, the node for emphysema.

**[07:48](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=468s)** You'd pull back all the related nodes and diagnosis and conditions, and you see it's just, it lists them all, right? So it's a very effective way to get really good responses back when you're dealing with something where you, you kind of have this mix of structured and unstructured data.

**[08:02](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=482s)** Here's a quick architecture of how you could put this together using, you know, you're using traversal and vector similarity. Um, you take in the question, you do the query against either vectors or knowledge graphs.

**[08:15](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=495s)** Um, graph data science or graph analytics are helpful as well to do community algorithms and groupings and things like this. Um, some of this is in the Microsoft GraphRAG paper and other research which is going on in this area.

**[08:27](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=507s)** And, um, you feed that back as context to the LLM to improve the quality of the answers. Um, some of the patterns I've talked about quickly, so text to Cypher is what our MCP server does.

**[08:38](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=518s)** It's, it can be good, but sometimes it can be really bad because the generation of Cypher by LLMs is not as good as you need it for some cases.

**[08:49](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=529s)** Um, the one I was talking about is, is, um, which one was it? Um, ba- basically vector search with graph context, right? So you do a vector search, and then you use that to pull back related nodes and graph context.

**[09:00](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=540s)** That's a really good pattern to start with, and, um, you can also do pre and post filtering of vector results to bubble things which are more relevant to the top of the context.

**[09:09](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=549s)** Um, certain systems, this is quite good as well because all you wanna do is make sure the LLM gets things higher up in the buffer for context windows. Even if LLMs now have larger context windows, basically what, what the eval- evals show is they ignore most of it, and they look at the stuff at the top.

**[09:25](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=565s)** Okay, so a quick example of a company which is doing this. So Klarna basically replaced all of their SaaS systems with a gr- GraphRAG project. Um, they're one of our customers.

**[09:35](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=575s)** Um, they took an enterprise wiki, HR systems, internal documentation, 250K employee questions asked in the first year, 2,000 daily queries processed, and 85% employee adoption. So like a really good adoption of this technology.

**[09:51](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=591s)** Um, and I'll give you a couple resources, and I think we're at time. Is that about right, crew?

**[09:56](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=596s)** You have five minutes.

**[09:57](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=597s)** Oh, okay.

**[09:58](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=598s)** You still have five minutes.

**[09:59](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=599s)** Oh, I see there's five minutes between sessions. I was, I was rushing to do this even quicker. Okay, so we have time for questions, which is great. Um, so one resource I'd recommend is the, um, Neo4j Certified Developer Program.

**[10:13](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=613s)** Um, so with the number of hands [laughs] in the room here for folks who said they know graphs, I'm pretty sure you could all pass the Neo4j certified exam if you just took it today.

**[10:23](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=623s)** And we basically will, will mail you a Neo4j certified T-shirt. You get a little LinkedIn badge to put on your profile, and it's a nice way to just show the world that, like, you, you actually know this stuff, like, you know graph technology, you know stuff.

**[10:36](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=636s)** We'll probably add in additional certifications for like, you know, GraphRAG and other stuff in the future. But the base certified developer class is a good way just to get base knowledge in this, and we do have classes in GraphAcademy on building chatbots, using LLMs, using all of this stuff as well.

**[10:52](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=652s)** Um, second resource is our NODES Conference. So the Neo4j NODES Conference is an annual conference. It runs in three different time zones, 24 hours, all free content, free sessions.

**[11:03](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=663s)** You know, come, come out and join and check out some of this content.

**[11:08](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=668s)** Okay, and I'll let people finish who want to do the QR code. And thank you very much for coming, and we have a few minutes for questions. Okay, so what we'll do is anyone who has questions, just raise your hand and shout it out.

**[11:21](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=681s)** If anyone wants to leave the room, feel free to do that as well. I don't wanna keep you trapped in here. Okay, so in the back.

**[11:27](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=687s)** To be clear on the architecture, user submit query, you embed that, do a sem search, get the nearest node, and grab related nodes. Is that the correct kind of basic-

**[11:40](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=700s)** Yeah, yeah. Okay, so the question is, like, what the pattern is for-

**[11:43](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=703s)** Yeah

**[11:43](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=703s)** ... for doing this type of search, and that is exactly right. So, so basically, what you're doing is you're, you're using the LLM for what it's good at, which is language translation.

**[11:53](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=713s)** So the user can enter whatever convoluted question they want, which would never translate to a beautiful Cypher query, and then you, you first tell the LLM, "Well, do a vector search on that.

**[12:05](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=725s)** Like, find vector similarity in this." And then because you've generated like the graph and the embeddings to point to each other, now you can go to the graph and you can say, "Well, this, these em- th- these embeddings all point to this node in the graph, so it's probably about, in the, in the case, emphysema."

**[12:23](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=743s)** Now, I wanna pull back the nodes which are either, like you could use cosine similarity or you could use, um, um, community grouping algorithms or different algorithms to figure out what's relevant and then pass that as context.

**[12:35](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=755s)** In a simple architecture, the chunks are the same. What? The chunks you embed in your nodes are the same pieces Yeah. So, so like what, what we typically do, a- and this is what'll happen if you, um, import unstructured data into Neo4j, we'll...

**[12:53](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=773s)** We, we, we can create a node con- structure out of it using LLMs, and then you hang your embeddings, your text embeddings of, as properties off of the nodes.

**[13:02](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=782s)** And who does that? Sorry. Who does that association? Um, so we have a couple plugins for this. We have a Neo4j Python library- Okay ... which that has-- will do a lot of this.

**[13:11](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=791s)** Uh, we also have an integration with LangChain. Oh, okay. So you can use LangChain or, um, LlamaIndex- And that- Or Haystack ... you can pick your own, whatever Yeah.

**[13:20](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=800s)** So whatever framework you wanna do, you can choose, and we pretty much have integrations with all of them to, to help with the, um- Associations ... yeah, the associations.

**[13:28](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=808s)** Thanks. Okay. And there are a bunch of hands, but I don't know who's first, so...

**[13:34](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=814s)** I think you go.

**[13:34](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=814s)** You, you, you can go. [laughs] Yeah, you can go.

**[13:36](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=816s)** I think you just said that you have an MCP server for memory.

**[13:39](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=819s)** Yeah.

**[13:39](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=819s)** Or you just... Okay. Does that know also the logic, like the update, the deleting and so on, or it exposes only tools and then other framework like Neo or other handles those logic?

**[13:51](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=831s)** Okay. So, so the question's about like how the MCP agent for memory works. Um, so that, that is a great question, but I actually don't [laughs] know the answer. It's a, it's an open source MCP server.

**[14:04](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=844s)** Now- Go to- Now, if, if you want the answer, um, the session which I'm giving with Michael Hunger and Jesus, um, in, I don't know, in a, in a bit.

**[14:16](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=856s)** Um, Michael's team built all the MCP servers, so he, he actually will know the answer and... Yeah. It's, it's today. I think it's right after this or shortly after this.

**[14:25](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=865s)** And Michael will go on for hours if you ask him that, so that's a [laughs] great question. Okay. And we're at time. You get the last question.

**[14:33](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=873s)** Yeah. So I want to ask about your opinion between, uh, LangChain and LangGraph frameworks. Uh, are they like complementary or they're like... What, what's your perspective on that?

**[14:44](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=884s)** Um, the... Okay. So the question is like, like LangChain versus LangGraph.

**[14:49](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=889s)** Yeah.

**[14:49](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=889s)** I thought, I thought LangGraph was like the agent thing that the LangChain folks built, no?

**[14:53](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=893s)** Did, did you, did you use any of that? Like, I'm, I'm also new to that, so.

**[14:58](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=898s)** Yeah. So we, we have a bunch of experiments and prototypes with, um, LangGraph-

**[15:03](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=903s)** Mm-hmm

**[15:03](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=903s)** ... for, for doing agents and things. Um, we have integrations with LangChain.

**[15:08](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=908s)** Mm-hmm.

**[15:09](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=909s)** We also integrate with all the other memory vendors. I mean, like I, I would say from our perspective, use the tool that's best for you and we'll integrate with everything.

**[15:17](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=917s)** Mm-hmm. [laughs]

**[15:19](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=919s)** Yeah. Okay. Thanks for coming.

**[15:20](https://www.youtube.com/watch?v=AvVoJBxgSQk&t=920s)** Thanks. [outro music]
