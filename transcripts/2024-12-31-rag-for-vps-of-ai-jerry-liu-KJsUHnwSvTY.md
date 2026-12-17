---
title: "RAG for VPs of AI: Jerry Liu"
video_id: "KJsUHnwSvTY"
url: "https://www.youtube.com/watch?v=KJsUHnwSvTY"
upload_date: "2024-12-31"
date_precision: "exact"
duration: "26:51"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5292
---

# RAG for VPs of AI: Jerry Liu

[Watch on YouTube](https://www.youtube.com/watch?v=KJsUHnwSvTY) · uploaded 2024-12-31 · 26:51 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/KJsUHnwSvTY-rag-vps-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=0s)** [on-hold music] Hi, everyone. I'm Jerry, co-founder and CEO of, uh, of LlamaIndex.

**[00:18](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=18s)** And, uh, I'll probably spend the first ten minutes just giving, like, a brief overview, I, I mean, of RAG and also just, like, LlamaIndex, uh, how we see the enterprise developer space and, and how it's progressing, as well as, uh, give an overview of the product offerings.

**[00:31](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=31s)** Um, and then I think in the li-- next fifteen minutes, happy to, like, you know, generally field questions and kind of answer, uh, actually maybe, like, have a discussion on what's top of mind, uh, throughout enterprises today.

**[00:41](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=41s)** So let's get started. Um, you know, throughout the enterprise, um, what we're seeing, and this might resonate with some of you, um, there's a lot of different use cases that we're seeing pop up, um, and a lot of it's around RAG, right?

**[00:52](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=52s)** I'm pretty sure we all probably know what RAG is. Uh, you know, you point it at some, like, directory of files, and then you get the LLM to somehow understand these files and then generate answers from them.

**[01:03](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=63s)** Um, some other use cases that we see include, like, document processing and extraction, um, being able to maintain conversations over time. And then this year, there's a lot of people, like, you know, building agents.

**[01:13](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=73s)** Um, we haven't seen as many, like, fully autonomous agents in production. They typically are a bit more constrained. Um, but actually curious to get your takes as well. Um, so happy to discuss that.

**[01:24](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=84s)** So obviously, RAG has been a very popular, um, like, set of techniques basically for helping you build a question-answering interface over your data. That's really the end goal, is to help you build a question-answer interface.

**[01:36](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=96s)** And what are the main components of RAG? I won't go into, like, the super technical details, but, you know, you need an LLM, um, to do the final synthesis.

**[01:43](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=103s)** You need an embedding model. Um, you need a vector database, or you need some database. Um, could be, you know, a document store, it could be a graph store, it could be, uh, like a SQL database, um, or a vector database.

**[01:55](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=115s)** And then here's the thing that's interesting, is that you basically need a new data processing stack to handle the data parsing and ingestion side. Um, this is different than traditional ETL, which is primarily for kind of like, you know, analytics workloads as well as there's a lot of, like, technologies that popped up around that.

**[02:13](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=133s)** Here, you know, you're really, you know, at a very basic level, say, taking in a PDF, slicing it up into a bunch of chunks, um, figuring out how to do that well and index it and represent it in a bunch of different, uh, storage forms, um, so that LLMs can have easy access to it, right?

**[02:28](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=148s)** And a lot of what LlamaIndex is trying to solve is on that data processing piece.

**[02:33](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=153s)** So at a very, you know, um, a, a big pain point that we see, um, for a lot of companies, uh, building LLM applications is going from prototype to production.

**[02:46](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=166s)** Um, unlike traditional ML, um, it's actually really easy to build a prototype, uh, with, like, some of the tools that LlamaIndex offers. It takes, like, ten minutes to build a RAG pipeline, um, that kinda works over your data.

**[02:57](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=177s)** But going from kinda works to something that's production quality is a lot harder. Um, and so as we see you scale up the number of documents, as w- as the documents get more complex, as you try to add more data sources, you have a higher quality bar that you need to meet.

**[03:12](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=192s)** And then some of the general, you know, pain points that we see include accuracy issues, um, knowing how to tune, like, a bunch of different knobs, and then also scaling to a lot of data sources.

**[03:21](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=201s)** Oftentimes, this either takes a lot of developer time or, um, they just don't know how to do it. And so what ends up happening is that POC you're building for the higher-ups, uh, just ends up not, like, really working.

**[03:32](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=212s)** Um, and so therefore, like, the value of that overall project is, uh, diminished.

**[03:38](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=218s)** Um, the other problem that we see is that generally speaking, um, most of these-- a lot of these larger companies that we talk to have a lot of data, um, and there's this, like, general issue of just, like, data silos, right?

**[03:49](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=229s)** Um, you have unstructured data, structured data, semi-structured data, APIs. And somehow, you know, uh, like this is, um, a, a similar problem occurs during the LLM application development, where you wanna somehow bring in all this data into some central place so that your LLMs can understand it, right?

**[04:07](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=247s)** And when they're able to understand it, and ideally, you know, somehow if you had this magic tool that made that happen and made it work well, then you're able to have this kind of like holy grail of RAG, uh, just being able to synthesize answers, um, and do stuff over, like, any of your knowledge, um, uh, anywhere

**[04:24](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=264s)** in the enterprise. Um, a thing that we talk about a lot, uh, both during the keynote yesterday as well as more generally, is the importance of data processing and data quality.

**[04:35](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=275s)** Um, like, you know, we've probably all heard the term, like, garbage in, garbage out, and this is true in machine learning, but this is, uh, also true in, uh, LLM application development.

**[04:46](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=286s)** If you don't have good data quality, and I can go into an example of what that means, um, you're not going to get back, uh, well-represented information, um, so that even if your LLM is very good, uh, oftentimes, if your data quality is bad, this leads to hallucinations within your application.

**[05:05](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=305s)** And so we believe in developers. Like, if you're kind of, you know, um, leading AI at, at one of these, like, enterprises, uh, you do wanna make a bet on developers and, and, like, you know, I, I think generally speaking, and I tell-- I say this, like, pretty often, um, you should generally bet on probably building a

**[05:24](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=324s)** little bit more than, more than just, like, buying pure out-of-the-box solutions. And there's a few reasons why this is the case. First, the AI space is moving really quickly.

**[05:32](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=332s)** The underlying technology is shifting. Developers are the best positioned to translate that technology into enterprise value that are custom to your use case. Um, if you, you know, go through the procurement process and purchase, generally speaking, like, out-of-the-box tools, that will solve maybe, like, the current pain point that you have around that, um, or, like, right?

**[05:52](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=352s)** And, and provide a solution for that. But it will probably be a lot slower to basically adapt it as new techniques pop up- Uh, new workflows are possible. And so we care a lot about developers, and we wanna basically provide the tooling and infrastructure to enable developers to build LLM applications over their data.

**[06:11](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=371s)** This helps you get, um, applications with high data response quality that's actually ready for production. Uh, and importantly, it's, like, easier for developers to set up and maintain, so you don't have to keep throwing developers at it and kind of like banging their heads against the wall to figure out how to actually make this thing generate good

**[06:26](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=386s)** responses. Um, and you can scale this to more data sources.

**[06:32](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=392s)** Great. I'm not gonna go through, you know, kind of, um, all the different features of LlamaIndex, but I'm just gonna quickly run through some of the main components. Um, our main goal as a company is to help, uh, any developer build context-augmented LLM apps, uh, from prototype to production.

**[06:47](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=407s)** We have an open source toolkit, right? And this is an open source framework that's a very popular framework to help you build, uh, help developers build production LLM apps over your data.

**[06:57](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=417s)** Uh, a lot of the use case that we've seen in the past year have been around, like, you know, productionizing RAG. Uh, in, you know, the next six months, we anticipate a lot more agentic use cases to arise as well, and it's primarily focused on orchestration around, like, retrieval, prompting, agentic reasoning, tool use.

**[07:14](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=434s)** The other piece that we have is LlamaCloud, which is a centralized knowledge interface for your production LLM application. Unifies your data sources, starting with unstructured data, is able to process and enhance that data for good data quality so that you actually have, you know, good quality data from your very complex, like, PDFs and PowerPoints, for instance, and

**[07:33](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=453s)** spreadsheets, and helps you build managed pipelines so that you as a developer don't have to worry as much about that and can basically worry, uh, about building the actually interesting stuff around the orchestration of that data, uh, with LLMs.

**[07:48](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=468s)** Um, yeah, I think I mentioned this already, open source toolkit, lot of people using it. I'm gonna skip this. And then LlamaCloud is, again, this, like, centralized knowledge interface for your production LLM app.

**[08:00](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=480s)** Um, you spend-- Like, the idea is to help manage a lot of the data infrastructure so that developers, generally speaking, have to spend less time wrangling with data and spend more time building some of the core, you know, uh, prompting, agentic retrieval logic that, uh, makes up, like, the custom use case that they wanna build for.

**[08:18](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=498s)** Um, I'm not gonna run through all the features that we have, 'cause this is basically just, like, one of the, um, you know, some of these things are upcoming.

**[08:25](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=505s)** But one specific thing that I think has actually gotten a decent amount of interest from users is LlamaParse, which is a specific component of LlamaCloud. It's basically our advanced document parser that helps solve this data quality problem.

**[08:40](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=520s)** Um, basically, if you wanna build LLM applications over, like, a complex financial report or a PowerPoint with a lot of different messy text layouts, um, like, uh, tables, images, diagrams, and so on and so forth, we provide a really nice toolkit to basically help you parse that data specifically so that LLMs can understand it and don't hallucinate

**[09:02](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=542s)** over it. Um, so far, you know, we've released this, like, a few months ago. Um, there's been some impressive usage metrics so far. Um, basically half a million monthly downloads on the client SDK, uh, like, tens of millions of pages processed, and a lot of, like, important customers basically using this throughout the enterprise.

**[09:27](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=567s)** And yeah, uh, generally speaking, maybe just in terms of, like, discussion topics, I'm happy to talk about any of these components. Um, I'm very interested in, generally speaking, like, kind of the enterprise, like, data stack and how that translates into LLM applications.

**[09:41](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=581s)** I'm also interested on the use case side, um, basically the kind of like advancements from simple QA interfaces into more agentic workflows that can actually take actions and automate, uh, more decision-making, uh, from, from different teams, right?

**[09:55](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=595s)** Either internally or externally. Um, and just a quick shout-out is, you know, we have like a general wait list for LlamaCloud, um, that's already gotten pretty popular. Uh, there's been a decent number of sign-ups, but, uh, there's-- Uh, the goal is to basically help enable more users to kind of like process and index their unstructured data.

**[10:14](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=614s)** Uh, so again, they can help, like, manage that and still, uh, build a lot of the kind of like important use cases, um, as enterprise developers. Cool.

**[10:25](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=625s)** Go for it.

**[10:28](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=628s)** Um, I, I understand LlamaCloud requires people to upload documents to your cloud. Um, how do you deal with, uh, customers who are very, uh, sensitive to privacy, uh, of their data?

**[10:47](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=647s)** Yeah, that's a great question. Uh-

**[10:48](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=648s)** Can you just repeat part of the question just 'cause I didn't catch it with the microphone, sir.

**[10:51](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=651s)** Um, so the question was about the enterprise product, LlamaCloud, where, um, the understanding is that you upload cl- uh, documents to our cloud. So how do we deal with, like, data privacy?

**[10:59](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=659s)** Uh, there's two, uh, kind of answers to that. The first is that we have both a cloud service as well as a VPC deployment option. I'm happy to chat about that, uh, if you sign up on the kind of like contact form.

**[11:08](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=668s)** So we deploy in, in, um, AWS and Azure, with GCP coming soon. And then the second is, uh, we're all like kind of a data orchestration layer, so we actually intentionally don't store your data.

**[11:18](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=678s)** Um, we try to integrate with the existing storage systems.

**[11:22](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=682s)** Yeah.

**[11:23](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=683s)** Yeah.

**[11:25](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=685s)** Um, you made a comment on, like, the differences between traditional ETL, um, and, um, you know, kind of the, the new skills and tools, et cetera, required. Can you expand on that a bit so that, you know, in, in my company where I get a- like asked maybe, "Hey, let's have this, uh, ETL person who's done a

**[11:42](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=702s)** lot of other ETL do it," what, what kind of instruction would I give them on like, "Hey, these other skill sets or tools might be necessary"? And if there's any other sort of gotchas around that, if, if you could highlight those, that'd be great.

**[11:52](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=712s)** Totally. I think just on a very technical level, the steps you actually take, um, are just different. Um, basically, instead of writing like SQL or using dbt, um, you Uh, just, you know, uh, this is how you, like, set up a RAG pipeline.

**[12:03](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=723s)** You have a PDF. Um, first, you need to parse that PDF, uh, so either using LlamaParse or another document parser. Um, that parsing step, if you don't get it right, then that leads to a lot of kind of like downstream failure modes in, in your LLM application.

**[12:18](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=738s)** Um, after you parse the document into some representation, whether it's text or increasingly we're seeing like multimodal representations as well with, um, well, like image representations of a document, you then need to chunk that, uh, document, right?

**[12:32](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=752s)** And so the very naive approach is, uh, you basically set a chunk size of like a thousand and twenty-four tokens, and you split every thousand and twenty-four tokens, right?

**[12:41](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=761s)** And that specifically also, you know, introduces a bunch of complexities because if you split, like tables down the middle, you split pages, uh, that split, like, um, there's like, th- there's like a section that spans multiple pages or something, you somehow need to better like semantically join them together, um, so that like most information is preserved within

**[13:00](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=780s)** a chunk, and that you add like the right metadata to that chunk. Um, and then you need to figure out a good way to index it, and this is where like a vector database or a graph store or document store comes in.

**[13:11](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=791s)** There's a lot of different ways to index it. So just very fundamentally, it's just like a different set of like steps you need to do. And the issue here, and the difference actually with traditional ETL, is all these steps are kinda like, um, fuzzy to understand without the end-to-end, uh, performance.

**[13:26](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=806s)** Like with traditional ETL, you know, it's kinda like you do some step and then it's-- you, you know exactly what you want. Here, like it's really hard to tell what the chunk size you need to set is without having an eval dataset and having a rigorous end-to-end testing and eval flow.

**[13:40](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=820s)** Yeah. Oh, sorry. Oh, just wanna make sure. I, I think I saw a hand over there. Yeah. Do it. Yeah.

**[13:49](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=829s)** Um, how, uh, how do I integrate audio sources into, into a LlamaIndex pipelines? Uh, would it be a video with parser? I'm building something specifically that does semantic chunking and paragraphing, uh, from transcript.

**[14:05](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=845s)** Uh, so what would be the desired route to integrate that into LlamaIndex?

**[14:09](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=849s)** Yeah. So I think we have a few, uh, audio loaders. So I think the default is just, uh, take-- So the question was basically how do you integrate audio sources into your RAG pipeline using, you know, uh, LlamaIndex or other frameworks.

**[14:20](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=860s)** Um, the simplest is probably just like you just directly, uh, like parse that into text and then ingest it. I think in the future, as models become more natively multimodal, um, you might just be able to represent audio as like a specific entity, right?

**[14:32](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=872s)** And then as a chunk almost, and directly feed that into a model. But I don't think we're there yet. Um, and then, okay, I'm gonna go this way. Yeah.

**[14:39](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=879s)** I got a question to-- for about, uh, how do you determine whether your parsing is better than other parsers? Are there datasets, are there eval sets that are public and you can say, yeah, our LlamaParse is so much better than-

**[14:57](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=897s)** For sure. I think the benchmarking is important. It's also challenging 'cause we're actively working on that right now to basically find a general benchmark. What typically happens is we do like a, just within the enterprise, they just do a bake-off on their own data, um, and then compare it.

**[15:09](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=909s)** And we basically show them a notebook on, you know, here's how you build a RAG pipeline with LlamaParse. Uh, here's how you could do it with other parsers. Yeah.

**[15:16](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=916s)** Um, just wanna make sure I cover-

**[15:18](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=918s)** Yeah, mic. [laughs]

**[15:20](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=920s)** Yeah.

**[15:20](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=920s)** Yeah. M-my question is, uh, um, what options do you have like for versioning or different promotion across environments to, you know, do staging and production? Uh, that's one part, and the other one is, um, what regions are you available?

**[15:34](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=934s)** So that's maybe a, a little more easier.

**[15:37](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=937s)** Yeah. Um, I think the versioning piece is, is definitely important. I think, um, at a high level, we are building out features to help you, like, better version your pipelines.

**[15:46](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=946s)** We don't have that yet, but it's kind of like upcoming and also requested by some enterprise customers. Um, and then, uh, the, the second question around, um, kind of regions where, uh, the SaaS service is in North America.

**[15:58](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=958s)** Uh, it's just hosted on, uh, uh... But we do, we do, um, kind of like on-prem deployments as well, right? And, and so that's, that's part of, you know, generally the, the enterprise plan that we offer.

**[16:08](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=968s)** Yeah. Yeah.

**[16:10](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=970s)** Hi. Um, I'm building a RAG system for a big, uh, fintech, basically a bank. Uh, the struggle I'm having is I'm obviously working with the servicing team, which has other channels, right?

**[16:20](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=980s)** I'm working on an-- in a chatbot and a WhatsApp chatbot. The servicing team also has, say, like a help center, an IVR, a bunch of other, like, channels, right?

**[16:29](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=989s)** Um, it's been very tough for me to convince them that maybe the CMS that they're using, you know, to feed these other sources is not the best way to feed a RAG.

**[16:38](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=998s)** I'm curious to know if you've seen other customers that have like a similar issue where, you know, internally, they wanna have like this single source of truth-

**[16:45](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1005s)** Mm-hmm

**[16:45](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1005s)** ... that kind of feeds into all of these channels, where the RAG system's nature is obviously extremely different than like a help center or an FAQ or that kind of stuff.

**[16:54](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1014s)** I see. Wait, so why, why is that CMS not the right, um, tool to basically help-

**[16:58](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1018s)** I'm curious to know if you think that could be the right tool or like getting a little bit more into the details, that's like we have like Q&A pairs.

**[17:06](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1026s)** That's how the CMS works right now.

**[17:07](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1027s)** Mm-hmm.

**[17:08](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1028s)** Which could work for RAG, but we're missing all the metadata, the different clusterings of like different documents for different maybe use cases, different credit cards. It's a bit tough to explain in a quick question, but like have you seen a single system work as a single source of truth?

**[17:22](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1042s)** And kinda how have you seen that work-

**[17:24](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1044s)** Yeah, I-

**[17:24](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1044s)** ... like in real big use cases?

**[17:26](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1046s)** So I, I think, um, the, uh, yeah, I think, I think the full details, there's probably like a lot to dive into there. I think generally speaking, what we see is, um, for like homogenous data sources where it's like of the same kinda like data type, let's say it's all like, uh, financial reports, you can generally use

**[17:40](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1060s)** like the same set of parameters to basically parse it, 'cause there's like an expectation they're roughly the same format. For very diverse and different data sources, like if all of a sudden you're bringing in not just like, uh, PDF documents, but also, um- Like semi-structured data from like, you know, uh, Jira or something or, or, um, uh,

**[17:58](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1078s)** what was it? Like Salesforce for instance, like JSONs. Um, you typically need to set up like a separate pipeline there. And then what, you know, we both offer on the open source, but also the enterprise side, um, is this ability to like combine, um, all these different data sources, and then you just have to like combine them

**[18:14](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1094s)** together and re-rank them, right? And, and have some re-ranking layer at the, at the, at the top.

**[18:19](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1099s)** All right.

**[18:19](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1099s)** Yeah.

**[18:19](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1099s)** Thank you.

**[18:21](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1101s)** Um, just yeah.

**[18:23](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1103s)** So I've been using Llama-

**[18:23](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1103s)** Hang on. I'll give-- I'm gonna give you the mic just because it's for the-

**[18:25](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1105s)** Oh, sorry.

**[18:25](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1105s)** It's for the recording.

**[18:27](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1107s)** So I've been using LlamaParse for a little bit, and first of all, I love it, so it works really well. So thank you for producing it.

**[18:33](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1113s)** Thanks.

**[18:33](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1113s)** Uh, however, two weeks ago, I was working on a project for a client, and, uh, all of a sudden I was getting all these failures.

**[18:40](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1120s)** Mm-hmm.

**[18:40](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1120s)** And I contacted support via the chat, and there was a gentleman helping me out, and he's like, "Oh, pass me the job IDs. Give me the job IDs." And all of a sudden just went MIA, never replied back.

**[18:50](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1130s)** So the question is, what are the support options so in case I get stuck over the weekend, I could actually get somebody to help me out?

**[18:56](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1136s)** Totally. First of all, I'm sorry you ran into those issues. I know we had like a cluster of just, uh, failures. I think that specific weekend it was just-- It was, um, it was a good lesson for us, right?

**[19:05](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1145s)** Uh, keep in mind, we're like fifteen people at the company. Um, and so we're-- Uh, when, when you talk to support, it's probably like one of the, the founding engineers just like jumping in.

**[19:13](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1153s)** Uh, so I promise we're making that process more streamlined. Um, typically on the enterprise side, like especially, uh, for kind of like the, like, enterprise plans that we offer, I'm happy to pa-chat about this offline, like we offer dedicated SLAs, right?

**[19:24](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1164s)** And so this is kinda like there's, uh, some support option we're doing on the casual, like kind of, uh, like self-serve APIs. But, um, we're offering like dedicated SLAs on, on the enterprise.

**[19:42](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1182s)** Hey. So [clears throat] we are building, uh, building hallucination detection and other evaluation systems for our customers that have a very large, uh, collection of documents. And typically that's like, uh, you could have, of course, like thousands of PDFs, and also those PDFs typically, of course, contain a lot of tables and all that.

**[19:59](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1199s)** Uh, and then there's question of how to combine like OCRs-

**[20:02](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1202s)** Mm-hmm

**[20:03](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1203s)** ... and other PDF processing on that. So the question is like what is your general recommendation? Like last-- Does LlamaParse, uh, take care of all this, or do you recommend like building some kind of custom system directly on top of LlamaIndex, or how do you, how would you recommend handling that?

**[20:18](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1218s)** Yeah, I think, I mean, I, I guess I didn't actually show the capabilities of LlamaParse in, in these slides. Um, but, uh, maybe if I dig around a little bit, I can-- I can try to find the, the specific, um, uh, slides where, where it showcases.

**[20:31](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1231s)** Um, yeah, like the-- Basically, what you want when you parse these documents is you want some generally good parser, um, that will lay out the text like, uh, in a spatially aligned way.

**[20:43](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1243s)** Um, and so it doesn't matter if you have all the bells and whistles of like bounding boxes and all these things. You generally like bare minimum, like just want the text to be like faithfully represented, and that's exactly what LlamaParse does, especially for like tables.

**[20:55](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1255s)** So we have a few examples, for instance, where like you have tables within a document, um, and then you lay it out in a spatially aligned way. And then when you feed this to an LLM, LLMs generally are trained to respond pretty well to like well spa-- like just formatted pieces of text, uh, so they can understand

**[21:11](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1271s)** what's going on, um, in that text chunk. Uh, whereas if you use like a very naive parser, like a baseline PDF parser, um, it's gonna like collapse the text and numbers and therefore kind of, uh, it's gonna generate a lot of hallucinations.

**[21:23](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1283s)** But yeah. Yeah.

**[21:29](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1289s)** With the, with the increase in size of context windows that are available to us-

**[21:33](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1293s)** Mm-hmm

**[21:33](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1293s)** ... and also the improvements that we're finding for like doing the haystack kind of problems-

**[21:37](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1297s)** Yeah

**[21:37](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1297s)** ... what is your perspective on where we're headed towards RAG?

**[21:41](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1301s)** Yeah. I think there's two general trends. Uh, one is longer context windows, the other is like multimodality. Um, I do think, uh, there's a few things that will probably go away and a few things that will stay.

**[21:51](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1311s)** One is, uh, good parsing is still important. Um, the reason is like, you know, in the end, if your parser is bad, you're just gonna feed bad data into the LLM, and it's gonna hallucinate information.

**[22:00](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1320s)** Um, what I think will probably go away is as context windows get bigger, chunk sizes can also get bigger. Um, so you know, you are probably not gonna need to worry about like intra-page splitting, like splitting a single page into a bunch of smaller chunks.

**[22:14](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1334s)** Um, in the future, we could see you just, uh, like putting entire documents as chunks and basically indexing stuff at a document level. I think that actually makes a lot of sense because documents are typically like self-contained entities.

**[22:25](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1345s)** Um, and I think that'll make it a lot easier for developers. Um, however, in general, for a multi-doc system, which, you know, if you're in a company, you probably have like billions of documents, um, many gigabytes of documents.

**[22:37](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1357s)** It's-- You're probably not gonna feed all billion documents into the, uh, context window on every inference call, even with context caching, um, which I think Gemini has. Uh, because context caching is right now super expensive, um, probably doesn't make sense from a cost perspective, and also is a black box, so you don't get accountability into the data.

**[22:54](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1374s)** Um, you basically store the transformer weights for those of you who like kind of are familiar with that. Um, and you don't really get like full, uh, transparency into what the data is actually being fed, um, into the language model at each step.

**[23:04](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1384s)** So actually, I think for a variety of reasons, the overall idea of retrieval from an external storage system, whether it's a vector database or graph database, still matters for a variety of reasons.

**[23:13](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1393s)** Um, but you know, the minute chunking decisions will pro- will probably go away. The second thing which you didn't ask about but which I'll talk about anyways is, is multimodal.

**[23:21](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1401s)** Um, I think as multimodal, uh, models get better, um, I think it actually makes sense to basically start having like diverse representations of the same thing. Um, so for instance, we have a PowerPoint presentation.

**[23:32](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1412s)** Um, you're able to, uh, like represent each page, for instance, as an image in addition to just like parse text. And by storing native image chunks, you basically preserve all the information within that data.

**[23:43](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1423s)** Um, anytime you do parsing, it's in-inherently lossy, right? 'Cause you're inherently like trying to extract out stuff in like a textual format as opposed to preserving the full picture.

**[23:52](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1432s)** Um, and by having like, um, like different ways of representing the same amount of data, you can basically trade off between like cost, performance, and latency.

**[24:03](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1443s)** Just checking the...

**[24:06](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1446s)** Hi, um, so I see you- you've done a lot of work improving the accuracy, reduce the hallucination. I wonder if you are working on anything to make the conversation flow better.

**[24:16](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1456s)** Uh, in my experience, uh, th- it is so hard to, to get, um, the, the conversation to, to feel natural. Sometimes they overemphasize the, the, the context, uh, data, while I just want, want to give it an FYI and just continue talking like a normal human.

**[24:30](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1470s)** Hmm. So you're, you're talking about like basically how to create more natural conversation flows? That's, uh, that's, uh... Yeah, I think I'll-- So that, that's very interesting. I think, um,

**[24:42](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1482s)** the, the, um, the overall answer to that is I think the default way most people are building these conversation flows is you have some like, say, RAG pipeline as like a tool, right?

**[24:53](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1493s)** Um, and then you basically have an agent as an outer layer, um, that reasons over the conversation history and can, um, basically, you know, synthesize the, the right answer at the given point in time.

**[25:03](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1503s)** So the, the, the knobs basically that you wanna tune are the, the agent reasoning like prompt, um, as well as the memory. And I think the memory is actually pretty important because, um, right now most memory modules are like very primitive.

**[25:15](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1515s)** Um, there's not a lot of good things beyond just like dumping the conversation history into the prompt. Um, so happy to chat more about that as well, but I think there's like a lot of, lot of stuff there that you could probably try.

**[25:26](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1526s)** Um, just wanna double-check the time. Yeah. We are at time. Oh, okay. It's the last one. Okay. No worries. Yeah.

**[25:31](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1531s)** How are you using Llama Agents internally? What's the most complex task?

**[25:36](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1536s)** That's a great question. Um, so for those of you who weren't at the keynote, we launched this thing called Llama Agents, which is an open source, uh, multi-agent, um, framework basically for helping you basically deploy agents as microservices.

**[25:46](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1546s)** Right now, agents primarily live in like notebooks, um, and the idea is to spin them up as like API services. Right now, I think we're mostly just like, uh, using it to build like kind of more constrained simple RAG pipelines, and it's actually still in a alpha state, so I encourage all of you to basically try it

**[26:01](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1561s)** out. Um, there's a lot of things that I already know it can't do. Um, for instance, have like more general, um, kind of like, uh, there's like communication protocols and interfaces that we wanna build in, a more interesting message queue system.

**[26:14](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1574s)** But, you know, if you have an enterprise use case that's like going agentic, and you wanna basically kind of understand it as microservices, uh, so that you can basically reuse, encapsulate it, um, please check it out, come talk to us.

**[26:26](https://www.youtube.com/watch?v=KJsUHnwSvTY&t=1586s)** But cool. Fantastic. Thank you. Yeah, sorry for going over. No, that's all fantastic. [clapping] [outro jingle]
