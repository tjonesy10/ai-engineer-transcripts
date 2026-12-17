---
title: "Retrieval Augmented Generation in the Wild: Anton Troynikov"
video_id: "FDEmbYPgG-s"
url: "https://www.youtube.com/watch?v=FDEmbYPgG-s"
upload_date: "2023-11-15"
date_precision: "exact"
duration: "12:20"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2416
---

# Retrieval Augmented Generation in the Wild: Anton Troynikov

[Watch on YouTube](https://www.youtube.com/watch?v=FDEmbYPgG-s) · uploaded 2023-11-15 · 12:20 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/FDEmbYPgG-s-retrieval-augmented-generation-in-wild))

## Transcript

**[00:00](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=0s)** [on hold music] Hi, everybody.

**[00:15](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=15s)** As they said as I walked up, I'm Anton. I'm the co-founder of Chroma. I'm here to talk to you about retrieval-augmented generation in the wild, um, and what it is that Chroma is building for beyond just vector search.

**[00:27](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=27s)** So by now, you've all seen versions of this probably a half dozen times throughout this conference. This is the basic retrieval loop that one would use in a RAG application.

**[00:37](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=37s)** You have some corpus of documents. You embed them in your favorite vector store, which is Chroma. You [laughing]

**[00:45](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=45s)** I mean, check the lanyards, man. Um, you embed your, you embed your corpus of documents. You have an embedding model for your queries. You, um, find the nearest neighbor vectors for those embeddings, and you return the associated documents which, along with the query, you then put into the LLM's context window and return some result.

**[01:02](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=62s)** Now, this is the basic RAG loop, but I think of this as more like the open loop retrieval-augmented generation application. And my purpose in showing you all this is to show you that you need a lot more than simple vector search to build some of the more powerful, more promising applications that take RAG in the future.

**[01:20](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=80s)** So let's get into what some of those might be. The first piece to this, of course, is incorporating human feedback into this loop. Previously, you, um-- without human feedback, it isn't possible to adapt the data, the embeddings model itself to the specific task, to the model, and to the user.

**[01:36](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=96s)** Human feedback is required to actually pr-return better results, um, for particular queries on your specific data on the specific tasks that you wanna perform. Generally, embedding models are trained in a general context, and you actually want to update them for your specific task.

**[01:49](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=109s)** So basically, the memory that you're using for your RAG application needs to be able to support this sort of human feedback. Now, the other piece that we've seen, and these, these are currently in the early stages, uh, but they're emerging as something like a capable machine, and I think that one of the ways to make agents actually

**[02:06](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=126s)** capable is a better RAG system, a better memory for AI. And that means that your retrieval system, your memory, needs to support, uh, self-updates from the agent itself out of the box.

**[02:17](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=137s)** All in all, what this means is you have a constantly dynamically updating data set. Something that's built as a search index out of the box is not gonna be able to support these types of capabilities.

**[02:27](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=147s)** Next, of course, we're talking about agents with world models. So in other words, the agent needs to be able to store its interaction with the world and update the data that it's working with based on that interaction.

**[02:37](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=157s)** And finally, you need to be able to tie all of these together. Now, this sounds like a very complex system that's, uh, frontier research, and it is currently research-grade, but we're seeing some of the first applications of this in the wild already today.

**[02:50](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=170s)** This is an animation from, uh, I'm sure some of you are familiar with this paper. This is the famous Voyager paper out of NVIDIA, where they trained a agent to play Minecraft, to learn how to play it by learning skills in a particular environment and then recognizing when it's in the same context and recalling that skill.

**[03:07](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=187s)** Now, the other interesting piece to this is several of the more complex skills were learned through human demonstration and then retained in the retrieval system, which of course was Chroma.

**[03:16](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=196s)** Um, my point in showing this to you is that the simple RAG loop might be the bread and butter of most of the applications being developed today, but the most powerful things that you'll be able to build with AI in the future require a much more, uh, a much more capable retrieval system than one that only supports

**[03:35](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=215s)** a search index. Now, of course, in retrieval itself, there are plenty of challenges. Information retrieval is, is kind of a classic task, and the setting in which it's been found previously has been in recommender systems and, uh, and in search systems.

**[03:49](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=229s)** Now that we're all using this in production for AI applications in completely different ways, there's a lot of open questions that haven't really been asked quite in the same way or with quite the same intensity.

**[04:00](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=240s)** A key piece of how retrieval needs to function for AI, and anyone who's built one of these is aware of this, is you need to be able to return all-- not just all relevant information, but also no irrelevant information.

**[04:10](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=250s)** It's common knowledge by now, and this is supported by empirical research, that distractors in the model context cause the performance of the entire AI-based application to fall off a cliff if those distractors are present.

**[04:21](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=261s)** So what does it mean to actually retrieve relevant info and no irrelevant info? You need to know which embedding model you need to be using at all in the first place, and we've all, we've all seen the claims from the different API and embedding model providers.

**[04:32](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=272s)** This one is best for code. This one is best for English language. This one is best for multilingual datasets. But the reality is the only way to find out which is best for your dataset is to have a, a effective way to figure that out.

**[04:43](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=283s)** The next question, of course, is how do I chunk up the data? Chunking, uh, chunking determines what results are available to the model at all, and it's obvious that, um, different types of chunking produce different relevancy in the return results.

**[04:57](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=297s)** And finally, how do we even determine whether a given retrieved result is actually relevant to the task or to the user? So let's dive into some of these in a little bit more depth.

**[05:06](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=306s)** So the bad news is, again, nobody really has the answers. Despite the fact that information retrieval is a long-studied problem, there isn't great solution to these problems today. But the good news is that these are im-important problems and increasingly important problems, and we see much more production data rather than sort of academic benchmarks, um, that we can

**[05:23](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=323s)** work from to solve some of these for the first time.

**[05:27](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=327s)** So first, the question of which embedding model should we be using? Of course, there are existing academic benchmarks, and for, for now, these appear to be mostly, uh, saturated.

**[05:35](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=335s)** The reason for that is these are synthetic benchmarks designed specifically for the information retrieval problem and don't necessarily reflect how retrieval systems are used in AI use cases. So what can you do about that?

**[05:46](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=346s)** You can take some of the open source tooling built to build these benchmarks in the first place and apply it to your datasets and your use cases. Um, you can use human feedback on relevance by adding a simple relevance feedback endpoint, and this is something that Chroma is building to support in the very near future.

**[06:02](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=362s)** You can construct your own datasets because you're viewing your data in production. You know what actually matters to you. And then you need the effect-- you need a way to effectively evaluate, um, the performance of particular embedding models.

**[06:14](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=374s)** Of course, there are great evaluation tools coming onto the market now from several vendors. Um, which of these is best, we don't know, but we intend to support all of these with Chroma.

**[06:22](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=382s)** Um, one interesting part about embedding models, and this is again, this is a piece of-- This is something that's been well known in the research community for a while, but has been empirically tested recently.

**[06:32](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=392s)** Embedding models with the same training objective with roughly the same data tend to learn very similar representations up to an affine linear transform, which suggests that it's possible to project one model's embedding space into another model's embedding space by using a simple linear transform.

**[06:46](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=406s)** So the, the choice of which embedding model you actually wanna use might not end up being so important if you're actually able to, um, to sort of apply and figure out those transform from your own dataset.

**[06:57](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=417s)** So the question is how to chunk. Um, s- of course, there's a few things to consider. Chunking, in part, exists because we have bounded context lengths for our LLMs, uh, so we wanna make sure that the retrieved results can actually fit in that context.

**[07:10](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=430s)** We wanna make sure that we retain the semantic content of, uh, of, um, of the data we're aiming to retrieve. And then we wanna make sure that we retrieve-- that we retain the relevant semantic content of that data rather than, um, rather than just semantic content in general.

**[07:28](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=448s)** We also wanna make sure that we're respecting the natural structure of the data because often, especially textual data, was generated for humans to read and understand in the first place, so this inherent structure of that data provides cues about where the semantic boundaries might be.

**[07:41](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=461s)** Of course, there are tools for chunking. There's NLTK, there's LangChain. Uh, LlamaIndex also supports many forms of chunking. Um, but there are experimental ideas here which we're particularly interested in trying.

**[07:52](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=472s)** Um, one interesting thought that we've had and we're experimenting with lightweight open source language models to achieve these is using the model prediction perplexity for the next actual token in the, in the document based on a sliding window of previous tokens.

**[08:05](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=485s)** Um, in other words, you can see when the model mispredicts or has a very low probability for the next actual piece of text as a determinator of where a semantic boundary in the text might be, and that might be natural for chunking.

**[08:17](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=497s)** And what that also means is because you have a model actually predict- predicting chunk boundaries, you can then fine-tune that model to make sure the chunk boundaries are relevant to your application.

**[08:26](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=506s)** So this is something that we're actively exploring. We can use information hierarchies. Again, tools like LlamaIndex support information hierarchies out of the box and, uh, multiple data sources and signals to re-ranking.

**[08:36](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=516s)** And we can also try to use embedding continuity. This is something that we're experimenting with as well, where essentially you take a sliding window, uh, across your documents, uh, embed that sliding window, and look for discontinuities in the resulting time series.

**[08:51](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=531s)** So this is, this is an important question, and I'll give you a demonstration about why retrieval results, uh, uh, being able to compute retrieval result relevance is actually very important in your application.

**[09:01](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=541s)** Imagine in your application you've gone and you've embedded every English language Wikipedia page about birds, and that's what's in your corpus. And in your traditional retrieval-augmented generation system, what you're doing for each query is just returning the five nearest neighbors and then stuffing them into the model's context window.

**[09:16](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=556s)** Now, one day, a user's query comes along, and that query is about fish and not birds. You're guaranteed to return some five nearest neighbors, but you're also guaranteed to not have a single relevant result among them.

**[09:28](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=568s)** How can you, as an application developer, make that determination? So there's a few possibilities here. The first, of course, is, um, human feedback around relevancy signal. The traditional approach in information retrieval is using an auxiliary re-ranking model.

**[09:42](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=582s)** In other words, you take other signals, um, in sort of the query chain. So what else was the user looking at at the time? What things has the user, uh, found to be useful in the past?

**[09:52](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=592s)** And use those as additional signal around the, uh, around the relevancy. And we can also, of course, do augmented retrieval, which Chroma does out of the box. We have keyword-based search, uh, and we have metadata-based filtering, so you can scope the search, uh, if you have those additional signals beforehand.

**[10:08](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=608s)** Now, I-- to me, the most interesting approach here is actually an algorithmic one. So what I mean by that is conditional on the dataset that you have available and conditional on what we know about the task that the user is trying to perform, it should be possible to generate a conditional relevancy signal per user, per task, per

**[10:26](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=626s)** model, and per instance of that task. But this requires a model which can understand the semantics of the query as well as the content of the dataset very well.

**[10:35](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=635s)** This is something that we're experimenting with, and this is another place where we think open source lightweight language models have actually a lot to offer, even at the data layer.

**[10:45](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=645s)** So to talk about, a little bit about what we're building, um, this is the advertising portion of my talk.

**[10:51](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=651s)** In core engineering, we're of course building a horizontally scalable cluster version. Single-node Chroma works great. Many of you have probably already tried it by now. It's time to actually make it work across multiple nodes.

**[10:59](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=659s)** Um, by December, we'll have a database-as-a-service technical preview up and ready so you guys can try Chroma Cloud. [lip smacks] In January, we'll have our hybrid deployments available if you wanna run Chroma in your enterprise cluster.

**[11:10](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=670s)** And along the way, we're building to support multimodal, um, data. We know that, um, GPT Vision's API is coming very soon, probably at OpenAI's developer day. Um, Gemini will also have image understanding and voice.

**[11:24](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=684s)** That means that you'll be able to use multimodal data in your retrieval applications for the first time. So we're no longer just talking about text. So these questions about relevancy in other types of data become even more important, right?

**[11:35](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=695s)** Because now you start having questions about relevancy, aesthetic quality, all of these other pieces, um, which you need to make these multimodal retrieval-augmented systems work. And finally, we're working on model selection.

**[11:47](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=707s)** Chroma-- Basically, Chroma wants to do everything in the data layer for you so that just like a modern DBMS, just like you use Postgres in a web application, everything in the data layer for you as an application developer should just work.

**[12:01](https://www.youtube.com/watch?v=FDEmbYPgG-s&t=721s)** Your focus should be on the application logic and making your application actually run correctly, and that's what Chroma is building for in AI. And that's it. Thank you very much. [audience applauding] [upbeat music]
