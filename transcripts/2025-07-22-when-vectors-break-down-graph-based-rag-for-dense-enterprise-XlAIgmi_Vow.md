---
title: "When Vectors Break Down: Graph-Based RAG for Dense Enterprise Knowledge - Sam Julien, Writer"
video_id: "XlAIgmi_Vow"
url: "https://www.youtube.com/watch?v=XlAIgmi_Vow"
upload_date: "2025-07-22"
date_precision: "exact"
duration: "15:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3055
---

# When Vectors Break Down: Graph-Based RAG for Dense Enterprise Knowledge - Sam Julien, Writer

[Watch on YouTube](https://www.youtube.com/watch?v=XlAIgmi_Vow) · uploaded 2025-07-22 · 15:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/XlAIgmi_Vow-when-vectors-break-down-graph-based-rag))

## Transcript

**[00:00](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=0s)** [on hold music] Welcome.

**[00:16](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=16s)** So glad to see you all here. Uh, welcome to When Vectors Break Down: Graph-Based RAG for Dense Enterprise Knowledge, and big thank you to swyx and Ben for putting on yet another amazing event.

**[00:28](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=28s)** Um, so it's a pretty interesting signal that we have an entire track dedicated to graph-based RAG, and I think in addition to all of the agentic, uh, promise of graph-based RAG, we're also seeing that the market is starting to catch up, that vector search is just not enough for RAG at scale.

**[00:46](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=46s)** You may have seen this really interesting article by Jo Kristian Bergum, who is around here somewhere, on the rise and fall of the vector database infrastructure category, and his subsequent interview on Latent Space, where he talked about how vector databases have experienced this gold rush after ChatGPT's launch, uh, but that the industry is starting to recognize that

**[01:06](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=66s)** vector search alone is just insufficient for sophisticated retrieval, and that we're going to need multiple strategies beyond simple vector similarity. This is music to our ears at Writer because we've actually been talking about this for a long time.

**[01:20](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=80s)** We've been, uh, talking about the benefits of graph-based RAG for a couple of years now. In fact, if you look at this article from November twenty twenty-three, which in AI time is, like, prehistoric times, um, we actually talk about the benefits of knowledge graphs and the shortcomings of vector databases and simple similarity search for enterprise RAG at

**[01:40](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=100s)** scale. And if, if you're not familiar with Writer, we're this end-to-end agentic platform for enterprises where we build our own models, we build our own graph-based RAG system, and have this suite of software tools on top of that for enterprises to be able to build agents and AI applications.

**[01:56](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=116s)** And so as we've been building knowledge graph over the years, it's been an interesting journey as we've been working with these Fortune five hundred and Global two thousand companies at scale.

**[02:07](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=127s)** Most of them, or many of them are in highly regulated industries like healthcare and finance, where accuracy and low hallucinations are super important. And so our team has been putting together this system over the years of different components put together and different techniques that we could really drive our accuracy rate up high and reduce our hallucinations.

**[02:28](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=148s)** And so what I wanted to share in this talk was kind of the journey of how we got there, and the main takeaway being, as you're seeing in several of these talks, like the first talk about hybrid search, there are many different ways that you can get the benefits of knowledge graphs in RAG.

**[02:42](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=162s)** And also what-- how you get there and what you learn along the way is actually often very valuable as you're building out your retrieval system, uh, uh, j- almost just as valuable as the end result itself.

**[02:54](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=174s)** So I'm gonna weave together these two stories of our journey to graph-based RAG and sort of the first principles thinking that I think has made our team successful in putting together this system as we continue to iterate and improve on it.

**[03:06](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=186s)** So I'm Sam Julien. I'm the director of developer relations at Writer, and you can find most of my writing and books and newsletters and all of those things at samjulien.com.

**[03:15](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=195s)** So I talked about this system composed of multiple pieces put together over a couple of different years, and I wanna talk about sort of how we got to this point and where we are now.

**[03:26](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=206s)** And I'm just gonna put a blanket caveat on here that please consider this a sketch and not a blueprint of what is currently in production. Of course, there are, like, many moving pieces and many layers to this, uh, but I wanna abstract it enough to make it something that is practical and, and usable for people.

**[03:42](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=222s)** So our research team, we have a cracked research team at Writer, and they have four main areas of focus. Enterprise models, like, like our Palmyra X5 model. That's the one powering the chat on the AI Engineer website right now.

**[03:55](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=235s)** Practical e-evaluations like our finance, uh, benchmark called Failsafe QA. Domain-specific, uh, uh, specialization. These are our domain-specific models like Palmyra Med and Palmyra Fin. And then what our focus is here, retrieval and knowledge integration, so bringing enterprise data to work with our models in a secure, reliable way.

**[04:16](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=256s)** And I think what's really cool about the way our research team works is that they're very focused on solving practical problems for our customers. Uh, they're not just sort of, like, working in isolation, uh, working on theoretical things.

**[04:28](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=268s)** They're actually driven by customer insights, and that's, uh, really what I would consider, like, sort of the first meta lesson of wha-why I think this is working so well for Writer right now.

**[04:38](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=278s)** We're really focused on solving the customer problems rather than implementing specific solutions.

**[04:44](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=284s)** So the problem that we are trying to solve kind of constantly, as most of us are here, is that enterprise data is really dense, specialized, and massive. So we're often dealing with terabytes of data, and it uses very specific language, and it's often very clustered together.

**[05:00](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=300s)** There's not a lot of diversity in the language used in these documents, and that's what our research and engineering teams have been focused on these last few years. So like most, we kind of started out with a regular search of, you know, querying a knowledge base u-using an algorithm and passing that to the LLM.

**[05:17](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=317s)** But that quickly sort of, like, ran out because of, you know, it was good for basic keyword searches, but not really great for that advanced similarity search that we needed.

**[05:26](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=326s)** So then again, like most, we went to vector embeddings and did chunking and embeddings and put it in a database and then similarity search, uh, and passing it to the LLM for the end user to query.

**[05:39](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=339s)** But we ran into two major problems with this.

**[05:43](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=343s)** The first is that with vector retrieval, chunking and nearest neighbors can give inaccurate answers. Uh, so if you look at this example of kind of this text about the founding of Apple and the timeline, it's very easy for us as humans to look at these text chunks and pick out the fact that the Macintosh was created in

**[06:01](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=361s)** 1984. But when you chunk this text naively and you just give it to a nearest-neighbor search, uh, it can get confused, and it thinks that it was actually in 1983 instead of 1984 because it's in the same chunk as the introduction of the Lisa.

**[06:14](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=374s)** Uh, side note, I'm a huge, uh, Apple-- vintage Apple nerd, and so I, I liked this example. The other big problem that we ran into with vector retrieval was that it was failing with really concentrated data.

**[06:25](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=385s)** So if you think about a lot of large enterprises, it's not like they're dealing with documents where, like, some of them are talking about animals and some of them are talking about fruit, right?

**[06:33](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=393s)** Like, so if you have a mobile phone company, for example, and they have thousands and thousands of documents that all use megapixels and cameras and battery life and things like that, and you ask the RAG system and the LLM to compare two different phone models, it's gonna really struggle with that because it's gonna find all these answers

**[06:50](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=410s)** and have no idea how to make sense of them.

**[06:54](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=414s)** And so that's what took, took us to graph-based RAG, where instead we would query, uh, a graph database and get back the relevant documents using keys, uh, and generate an answer.

**[07:04](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=424s)** And especially powerful if you combine that with, like, full text and similarity search and things like that. Um, and so this really helped us with our accuracy because we were able to preserve the relationships with the text and provide more context to, to the model.

**[07:20](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=440s)** Uh, and this was really interesting because at the time, there actually weren't that many pe-people doing graph-based RAG o-last-- over the last couple of years. And that's why I think the focus of the team on really trying to solve the problem of the customer rather than chase whatever was, uh, being hyped up at the time was really

**[07:36](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=456s)** important. So that was really great, but we did run into some challenges back then with using graph databases. Now, this is not an indictment of any graph database technology.

**[07:46](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=466s)** It's just that we were running into these issues at the time, a couple of years ago. And so there were four things that we ran into. First, that converting the data into the structured graph was getting really challenging and costly at scale.

**[08:01](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=481s)** Uh, as the, as the graph database scaled, we were hitting the limits of our team's expertise as well as hitting some cost issues. And then we were running into some problems where Cypher was struggling with the ad-advanced similarity matching that we needed, and we were noticing that LLMs were doing better with text-based queries rather than complex graph

**[08:18](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=498s)** structures. Now again, if you were to do this now, you might not run into those problems, but this is what we ran into historically. And so I think the way that the team approached this is also very interesting, where they decided to stay flexible based on their expertise.

**[08:32](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=512s)** So they were running into these problems at-- that I think were not necessarily fundamental to the technology itself, but more like, okay, how can we solve the problems for our customers using the expertise that we have on the team?

**[08:43](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=523s)** And so they came up with a few really interesting solutions to this problem-- to these problems. So first, when it came to converting the data into the graph structure, the team went back to their expertise, and they say, "What do we know how to do?

**[08:54](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=534s)** We know how to build models. So let's build a specialized model that can scale and run on CPUs or smaller GPUs," which I think is a really clever solution.

**[09:05](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=545s)** Now, if you were to do this now, there's probably enough fast, small models out there that you could fine-tune something like that. You wouldn't have to build it yourself.

**[09:12](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=552s)** But at the time, we didn't really have any options like that. So the team built it themselves and fine-tuned a model that was trained to map this data into graph structures of nodes and edges, and we did some, uh, better context-aware splitting and chunking to, uh, preserve the context and the semantic relationships.

**[09:28](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=568s)** And this really helped, uh, preserve the reliability. Okay, and so then the issues with the scaling of the graph databases and the limitations of the, the expertise on the team with the cost at scale.

**[09:40](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=580s)** So again, we went back and, and thought about, like, what is our team's expertise in, and what can we do? And so what we did was instead, we stored the data points as JSON in a Lucene-based search engine.

**[09:50](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=590s)** So we take the graph structure, we convert it into JSON, and we put it in the search engine, and this allowed us to easily handle the large amounts of data without any performance or speed degradation, uh, at scale, while still w-being, uh, something that the team was really good at.

**[10:06](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=606s)** And so the team had started to assemble this concept of, of what our RAG system was look-- was looking like. And again, this is kind of more of a historical snapshot and a, and a, and a sketch over time, but, uh, where we do the context-aware splitting and text to graph with this specialized model and then pass

**[10:22](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=622s)** it to a search engine. Uh, and we were really starting to drive up our accuracy.

**[10:28](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=628s)** But, uh, we still have those problems with the similarity matching and the text-based queries doing better than the complex graph structures. And so again, the team sort of like went back to first principles and thought, "Okay, what, what is it that we're trying to solve here?

**[10:42](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=642s)** And let's go back to the research and figure out, like, what we can build on to build a solution that's best for our customers and our specific needs." And I think this is kind of the final meta point of letting research challenge your assumptions.

**[10:55](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=655s)** So rather than st-staying focused on the solution, you know, step back, look at the research, and figure out what you can do to solve the challenges for your customers.

**[11:04](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=664s)** So they went back to the original RAG paper, and if you go back to the original RAG paper, it doesn't actually ever talk about using prompt context and questions, which is super interesting, right?

**[11:12](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=672s)** That's sort of like the de facto way of doing RAG now. But the, the original RAG paper actually proposed this whole, like, two, uh, component architecture with a retriever and a generator with a, uh, pre-tr-pre-trained sequence-to-sequence model.

**[11:25](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=685s)** Never actually talks about prompt and context and questions. And so that's where they came across Fusion-in-Decoder, which I kind of think of as like an alternate timeline for RAG, like if we, if we didn't go down the road of, uh, prompt and context and questions.

**[11:38](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=698s)** And so Fusion-in-Decoder is this technique that kind of builds upon the original proposal of the original RAG paper, where it processes the passages independently in the encoder to get linear scaling instead of quadratic scaling, but then jointly in the decoder for better evidence aggregation.

**[11:53](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=713s)** So big efficiency breakthrough and lots of state-of-the-art performance. I know this is super abstract, so if you go to Facebook, they actually have a f- a Fusion-in-Decoder, uh, library that you can play around with and actually do the steps of Fusion-in-Decoder.

**[12:07](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=727s)** I also know that at this point you're going like, "What the heck is this guy talking about in a GraphRAG track? Why are we talking about Fusion-in-Decoder?" Well, I'm glad you asked, because the next big breakthrough was knowledge graph with Fusion-in-Decoder.

**[12:17](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=737s)** So you can use knowledge graphs with Fusion-in-Decoder, uh, as a technique, and this sort of improves upon the Fusion-in-Decoder paper by using knowledge graphs to understand the relationships between the retrieved passages.

**[12:30](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=750s)** And so it helps with this efficiency bottleneck and improves, uh, the, the pr- the process. I'm not gonna walk through this diagram step by step, but this is the diagram in the paper of the architecture where it, it uses the graph and then does this kind of two-stage re-ranking of the passages, and it helps with, uh, improving

**[12:46](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=766s)** the efficiency while also lowering the cost. And so the team took all this research and came toge- came together to build their own, um, implementation of Fusion-in-Decoder since we actually build our own models, uh, to make that kind of the final piece of the puzzle, and it really helped our hallucination rate.

**[13:01](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=781s)** It really drove it down, and then we published a white paper with our own findings of it.

**[13:06](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=786s)** And so then we kind of had that piece of the puzzle, and there's a few other techniques that we don't have time to go over, but, uh, point being, we're, we're assembling together multiple techniques based on research to get the best results we can for our customers.

**[13:19](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=799s)** So that's all well and good, but, like, does it actually work? Like, that's the important part, right? So we did some benchmarking last year. We used Amazon's RobustQA dataset and compared our retrieval system with knowledge graph and Fusion-in-Decoder and everything, uh, with our-- with seven different vector search, uh, systems.

**[13:36](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=816s)** And we found that we had the, the best accuracy and the fastest response time. So encourage you to check that out and kind of check out this process. Benchmarks are really cool, but what's even cooler is, like, what it unlocks for our customers, which are various features in the product.

**[13:52](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=832s)** Um, for one, becau-- uh, like most graph structures, we can actually expose the thought process because we have that relationships and the additional context where you can show the snippets and the sub-queries and the sources for how the RAG system is actually getting the answers, and we can expose this in the API to developers as well as

**[14:10](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=850s)** in the product. And then we're also to have-- able to have knowledge graph excel at multi-hop questions- There's someone over there with a- ... where we can, um, reason across multiple documents and multiple topics without any struggles.

**[14:23](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=863s)** And then lastly, it can handle complex data formats where vector retrieval struggles, where an answer might be split into multiple pages, or maybe there's a similar term that doesn't quite match what the user is looking for.

**[14:35](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=875s)** But we c-- because we have that graph structure and, and the, and Fusion-in-Decoder with the additional context and relationships, we're able to, uh, formulate these correct answers.

**[14:46](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=886s)** So again, my main takeaway here is that there are many ways that you can get the benefits of knowledge graphs in RAG. That could be through a graph database.

**[14:54](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=894s)** It could be through doing something creative with Postgres. It could be through a search engine. Uh, but you can, uh, y- take advantage of the relationships that you can build with knowledge graphs, uh, in your RAG system.

**[15:05](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=905s)** And as you get there, you can challenge your assumptions and focus on the customers to be able to get to the end result to, to make the team successful.

**[15:12](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=912s)** And so for our team, it was focusing on the customer needs instead of what was hyped, staying flexible based on the expertise of the team, and letting research challenge their assumptions.

**[15:23](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=923s)** Um, so if you wanna join this amazing team, we're hiring across research, engineering, and product. Uh, we would love to talk to you about any of our open roles.

**[15:30](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=930s)** Uh, and I'm available for questions. You can come find me in the hallway or reach out to me on Twitter or LinkedIn, and that's all I've got for you.

**[15:38](https://www.youtube.com/watch?v=XlAIgmi_Vow&t=938s)** Thank you so much. [applause] [upbeat music]
