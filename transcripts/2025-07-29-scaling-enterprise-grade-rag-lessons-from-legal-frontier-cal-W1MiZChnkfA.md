---
title: "Scaling Enterprise-Grade RAG: Lessons from Legal Frontier - Calvin Qi (Harvey), Chang She (Lance)"
video_id: "W1MiZChnkfA"
url: "https://www.youtube.com/watch?v=W1MiZChnkfA"
upload_date: "2025-07-29"
date_precision: "exact"
duration: "16:40"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2967
---

# Scaling Enterprise-Grade RAG: Lessons from Legal Frontier - Calvin Qi (Harvey), Chang She (Lance)

[Watch on YouTube](https://www.youtube.com/watch?v=W1MiZChnkfA) · uploaded 2025-07-29 · 16:40 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/W1MiZChnkfA-scaling-enterprise-grade-rag-systems-lessons))

## Transcript

**[00:00](https://www.youtube.com/watch?v=W1MiZChnkfA&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=W1MiZChnkfA&t=15s)** Uh, thank you everyone. We're excited for, uh, to be here, and thank you for, uh, coming to our talk. Uh, my name is Chang. I'm the CEO and co-founder of LanceDB.

**[00:23](https://www.youtube.com/watch?v=W1MiZChnkfA&t=23s)** I've been making data tools for machine learning and data science for about 20 years. I was one of the co-authors of pandas library, and I'm working on LanceDB today for all of that data that doesn't fit neatly into those pandas data frames.

**[00:35](https://www.youtube.com/watch?v=W1MiZChnkfA&t=35s)** And I'm Calvin. I lead one of the teams at Harvey AI working on RAG, um, tough RAG problems across massive data sets of complex legal docs and complex use cases.

**[00:44](https://www.youtube.com/watch?v=W1MiZChnkfA&t=44s)** All right, cool.

**[00:46](https://www.youtube.com/watch?v=W1MiZChnkfA&t=46s)** So yeah, our talk is about ... Oh.

**[00:51](https://www.youtube.com/watch?v=W1MiZChnkfA&t=51s)** One sec.

**[00:52](https://www.youtube.com/watch?v=W1MiZChnkfA&t=52s)** Maybe we should have used the other clicker. [laughs]

**[00:53](https://www.youtube.com/watch?v=W1MiZChnkfA&t=53s)** Yeah, yeah. All right, that's okay. We'll use the laptop.

**[00:57](https://www.youtube.com/watch?v=W1MiZChnkfA&t=57s)** So we're gonna talk about some of the tough RAG problems on the legal frontier, um, sort of challenges, some solutions, and learnings from our experiences working together on it.

**[01:05](https://www.youtube.com/watch?v=W1MiZChnkfA&t=65s)** So we'll start roughly with, like, sort of how Harvey tackles retrieval, the types of problems there are, and then the challenges that come up with that, all with, like, retrieval quality, scaling, uh, security, all that good stuff, and then how we end up sort of creating a system with good infrastructure to support that.

**[01:23](https://www.youtube.com/watch?v=W1MiZChnkfA&t=83s)** So first of all, a quick intro to what Harvey is. We're a legal AI assistant, so we sell our sort of AI product to a bunch of law firms to help them do all kinds of legal tasks like draft, analyze documents, um, sort of go through legal workflows, and a big part of that is processing data.

**[01:40](https://www.youtube.com/watch?v=W1MiZChnkfA&t=100s)** So we handle data of all different sort of volumes and forms. Um, the sort of different scales of that are we have an assistant product that's, like, on-demand uploads, the same way you might, like, on-demand upload to any AI assistant tool.

**[01:51](https://www.youtube.com/watch?v=W1MiZChnkfA&t=111s)** So that's like a smaller one to 50 range. We have these vaults, which are sort of, uh, larger scale project contexts. So if there's, like, a, a big deal going on that the law firm's working on or, like, a data room where they need sort of all their contracts, all their, you know, litigation documents and emails in

**[02:06](https://www.youtube.com/watch?v=W1MiZChnkfA&t=126s)** one place, that's a vault. And then the third is the largest scale, which is data corpuses, which are, like, knowledge bases around the world, so, like, legislation, case laws of a particular country, um, all the sort of laws, taxes, regulations that go into it.

**[02:22](https://www.youtube.com/watch?v=W1MiZChnkfA&t=142s)** So yeah, some big challenges that come up, come with that. Uh, one is scale, just very large amounts of data. Uh, some of these documents are, like, super long and, and dense and packed with content.

**[02:34](https://www.youtube.com/watch?v=W1MiZChnkfA&t=154s)** Um, sparse versus dense I'm sure is, like, a sort of retrieval challenge that all of you deal with, um, of how to represent the data, how to retrieve over it and index it.

**[02:43](https://www.youtube.com/watch?v=W1MiZChnkfA&t=163s)** Uh, query complexity is a big one. We get very sort of difficult expert queries, and I'll show you an example of that in the next slide. Um, the data is very domain specific and complex.

**[02:53](https://www.youtube.com/watch?v=W1MiZChnkfA&t=173s)** Uh, there's sort of a lot of nitty-gritty legal details that go into it, so we have to, like, work with domain experts and lawyers to understand it and try to, like, translate that into how we represent the data, how we, you know, index, query, pre-process over it.

**[03:06](https://www.youtube.com/watch?v=W1MiZChnkfA&t=186s)** Um, data security and privacy is a big one. A lot of this data is sensitive for, like, confidential deals or confidential, I don't know, IPOs, financial filings, stuff like that.

**[03:15](https://www.youtube.com/watch?v=W1MiZChnkfA&t=195s)** So we have to respect all that for our clients and then, of course, evaluation of how to make sure our systems are actually good.

**[03:22](https://www.youtube.com/watch?v=W1MiZChnkfA&t=202s)** So yeah, I'll show a quick demonstration of a retrieval quality challenge. So, uh, this is just on the query side of, like, this is maybe the average complexity of a query someone might issue in our product.

**[03:31](https://www.youtube.com/watch?v=W1MiZChnkfA&t=211s)** Um, they're much more complex and maybe simpler ones, but this is right in the middle. And you can see that, like, there's a lot of different components that go into this.

**[03:39](https://www.youtube.com/watch?v=W1MiZChnkfA&t=219s)** Um, there's sort of a seme- Well, to read it out, it's like, what is the applicable regime to covered bonds issued before 9 July 2022 under the directive EU 2019/2062 and Article 129 of the CRR?

**[03:50](https://www.youtube.com/watch?v=W1MiZChnkfA&t=230s)** So you know that, that's a handful. Um, what goes into it is, like, there's a semantic aspect. There's sort of implicit filtering going on of, like, you know, we want applicability before a certain date.

**[04:01](https://www.youtube.com/watch?v=W1MiZChnkfA&t=241s)** Um, there's a specialized data set being referenced, which is EU laws and directives. Um, there's kind of keyword matches of, like, the specific, you know, regulation directive ID. Um, it is multi-part in that it's sort of asking how this applies to two different regulations, like one directive, one article, and there's, like, domain jargon here where this is

**[04:19](https://www.youtube.com/watch?v=W1MiZChnkfA&t=259s)** like an abbreviation. Uh, I forget what it was, capital regulations something. I looked it up this morning. Um, but yeah, so very complex and we sort of need a, need a system that can tackle all this complexity and sort of break down this query and, um, use all the appropriate technologies for the different parts of it.

**[04:39](https://www.youtube.com/watch?v=W1MiZChnkfA&t=279s)** And yeah, so one common question we get sort of in response to this complexity is, how do you evaluate your systems? How do you make sure they're good? Um, and that's actually where we spend a ton of time.

**[04:49](https://www.youtube.com/watch?v=W1MiZChnkfA&t=289s)** It's, you know, not as much on the algorithms and the, the fancy agentic techniques, but more, like, how to validate them. Um, and I'd say, like, investing in eval-driven development is a huge, huge key to building these systems and making sure they're good, especially when it's a tough domain that, like, you don't inherently know much about as

**[05:06](https://www.youtube.com/watch?v=W1MiZChnkfA&t=306s)** maybe an engineer or researcher. Um, so I'd say there's no silver bullet eval, but we have, like, a whole range of them of, like, different task depths and complexities.

**[05:14](https://www.youtube.com/watch?v=W1MiZChnkfA&t=314s)** So in sort of one dimension, you have it being sort of higher fidelity but more costly, and then the other direction, it's like more automated evals that are faster to iterate on.

**[05:24](https://www.youtube.com/watch?v=W1MiZChnkfA&t=324s)** So as an example, like, the, um, sort of high fidelity would be, like, expert reviews of just having them directly review outputs and analyze them and write reports. Um, so that's, like, super expensive but super high quality.

**[05:37](https://www.youtube.com/watch?v=W1MiZChnkfA&t=337s)** And then maybe something between is, like, an expert labeled, like, set of criteria that you can maybe evaluate synthetically or evaluate in some automated way. So it's still expensive to curate, maybe a little expensive to run, but more, um, more tractable.

**[05:50](https://www.youtube.com/watch?v=W1MiZChnkfA&t=350s)** And then the third is sort of the fastest iteration, which is, um, sort of more au- automated quantitative metrics like just, you know, retrieval, precision, and recall, sort of different, more deterministic success criteria of, like, am I pulling documents from the right folder?

**[06:04](https://www.youtube.com/watch?v=W1MiZChnkfA&t=364s)** Is it the right section? Do they have the right keywords in them? Things like that.

**[06:11](https://www.youtube.com/watch?v=W1MiZChnkfA&t=371s)** And yeah, give you a quick sense also of sort of the scale and complexity on the data side, not only on the query side. So the datasets we integrate with are pretty massive.

**[06:21](https://www.youtube.com/watch?v=W1MiZChnkfA&t=381s)** Um, as you can see, we support like, you know, datasets across all different kinds of countries, and for each one there's sort of complex filtering and organization and categorization that goes into it.

**[06:32](https://www.youtube.com/watch?v=W1MiZChnkfA&t=392s)** Um, so we sort of work with domain experts for all of this, but also try to apply automation whenever possible, like use their guidance to maybe come up with heuristics or LLM processing techniques, um, to be able to categorize all this.

**[06:44](https://www.youtube.com/watch?v=W1MiZChnkfA&t=404s)** Um, and I'd say that the performance implications are, are pretty significant as well. Um, we need very good performance both online and offline. Online being like querying over this, you want good latency, and then offline being like ingestion, re-ingestion, running ML experiments for different variations and such.

**[07:03](https://www.youtube.com/watch?v=W1MiZChnkfA&t=423s)** Um, and I'd say generally one of these corpuses can be like, yeah, tens of millions of docs. Uh, so yeah, pretty large scale, and each document is often quite large.

**[07:15](https://www.youtube.com/watch?v=W1MiZChnkfA&t=435s)** So I can talk quickly about the kind of infrastructure needs to support this. So at this scale, of course, we, you know, we want infrastructure to be reliable, available, um, for all users at all times.

**[07:29](https://www.youtube.com/watch?v=W1MiZChnkfA&t=449s)** I'm sure that's something that, you know, all, all products need. Um, we also want smooth sort of onboarding and scaling where, you know, we definitely want our ML and data teams to be able to focus more on the sort of the business logic and the quality, um, and spinning up new applications and products for customers and, you

**[07:47](https://www.youtube.com/watch?v=W1MiZChnkfA&t=467s)** know, not too much about like the nitty-gritty details of the database or tuning that or manually scaling. Um, and of course, there's always something between where you, you wanna have awareness of it.

**[07:56](https://www.youtube.com/watch?v=W1MiZChnkfA&t=476s)** It can't be like fully 1,000% automated. Um, likewise, we, we need sort of flexibility and capabilities around data privacy and data retention. Um, like I mentioned with some, uh, storage needing to be like segregated depending on the customer, depending on the use case, sort of retention policies on some docs that we might only be allowed to store

**[08:16](https://www.youtube.com/watch?v=W1MiZChnkfA&t=496s)** for certain amounts of time for legal reasons. Uh, we want good sort of telemetry and usage around the database. And then, of course, any sort of vector or, or keyword or any filtering database we need, we want it to support good performance, query flexibility, scale, especially for all the different kinds of query patterns I mentioned before where

**[08:36](https://www.youtube.com/watch?v=W1MiZChnkfA&t=516s)** it's like you need exact matches, you want semantic matches, you want filters, you might want sort of to sort of navigate it maybe, yeah, agentically or like in some dynamic way.

**[08:48](https://www.youtube.com/watch?v=W1MiZChnkfA&t=528s)** Um, so yeah, all that flexibility is important to us at scale.

**[08:55](https://www.youtube.com/watch?v=W1MiZChnkfA&t=535s)** And that's where LanceDB comes in. Cool. Thank you. Awesome. So... [feedback]

**[09:02](https://www.youtube.com/watch?v=W1MiZChnkfA&t=542s)** Sorry. [chuckles] Um, okay, I'm gonna try to hold this here maybe so there's no echo. Okay. Um, yeah. So, uh, as I was saying, um, so, uh, you know, I, I work at LanceDB, and what we are delivering for, um, AI is, uh, beyond what I call, uh, just a vector

**[09:26](https://www.youtube.com/watch?v=W1MiZChnkfA&t=566s)** database, but what we call an AI-native multimodal lakehouse. And so if you think about back to maybe Jerry's talk, right, in addition to search, you also need, um, a good foundation, a good platform for you to do all of the other tasks, um, that you need to do with your AI data.

**[09:45](https://www.youtube.com/watch?v=W1MiZChnkfA&t=585s)** So this can be feature extraction, um, generating summaries, generating text descriptions from images, managing all of that data, and you wanna be able to do that all together. So what you really need is sort of this lake ar- house architecture where all the data can be stored in one place on object store.

**[10:04](https://www.youtube.com/watch?v=W1MiZChnkfA&t=604s)** Um, you can run search and retrieval workloads, you can run analytical workloads, you can train off of that data, and of course, you can pre-process that data to iterate on new features that you can experiment for your applications and models.

**[10:20](https://www.youtube.com/watch?v=W1MiZChnkfA&t=620s)** Um, specifically too, in, in, uh, sort of in addition to these like large batch offline use cases, um, you know, lakehouse architectures generally are good for that, but not necessarily for online serving.

**[10:34](https://www.youtube.com/watch?v=W1MiZChnkfA&t=634s)** And this is where in a LanceDB, um, th- this distributed architecture, uh, comes in and, uh, it's actually good for both offline and online context so that we can serve at massive scale from cloud, uh, object store.

**[10:49](https://www.youtube.com/watch?v=W1MiZChnkfA&t=649s)** Uh, we can deliver cloud, uh, compute, memory, and storage separation and give you a simple API for sophisticated retrieval, whether you wanna combine multiple vector columns, uh, vector and, uh, full text search, and then do re-ranking on top of that.

**[11:07](https://www.youtube.com/watch?v=W1MiZChnkfA&t=667s)** Those are all available with an API in Python or TypeScript that feels, um, what, you know, folks have told me feels kind of like pandas or Polars, like very familiar to data workers who've, uh, are used to data frame-y type of APIs.

**[11:24](https://www.youtube.com/watch?v=W1MiZChnkfA&t=684s)** And of course, for large tables, uh, we support GPU indexing, so I think the, our, our record has been around something like three or four billion vectors in a single table, um, that can be in, uh, indexed in under, uh, two or three hours.

**[11:41](https://www.youtube.com/watch?v=W1MiZChnkfA&t=701s)** All right. So, um, all of that is to say like LanceDB excels at massive scale, uh, and it's, this is happening at a fraction of the cost because of the, uh, compute storage separation and because we take advantage of object store.

**[11:57](https://www.youtube.com/watch?v=W1MiZChnkfA&t=717s)** And, um, so of course, uh, w- and I talked about, uh, sort of having one place to put all of your AI data. So this is the only database where you can put, you know, images and, uh, videos and the audio track-

**[12:12](https://www.youtube.com/watch?v=W1MiZChnkfA&t=732s)** Next to your embeddings, next to text data, next to your, um, tabular data, uh, time series data. You can put all of that in a single table.

**[12:23](https://www.youtube.com/watch?v=W1MiZChnkfA&t=743s)** Um, and then you can, of course, use that as the single source of truth for all the different workloads that you wanna do that, do on that data, from search to analytics to training, and of course, pre-processing or feature engineering.

**[12:35](https://www.youtube.com/watch?v=W1MiZChnkfA&t=755s)** A lot of that, um, is possible because of the open source Lance format that we built from the ground up. Um, so, you know, if you're working with multimodal data, whether it's documents, um, you know, PDF scan slides, or just large, even large scale videos, uh, if you're doing that in, let's say, like, WebDataset or Iceberg

**[12:57](https://www.youtube.com/watch?v=W1MiZChnkfA&t=777s)** Parquet, you're missing, uh, out on a lot of features. Um, and th- things like, you know, lack of random access, or the inability to support large blob data, or not being very efficient about schema evolution.

**[13:12](https://www.youtube.com/watch?v=W1MiZChnkfA&t=792s)** Uh, so Lance format, by giving you, uh, giving you all of those, right, it makes it so that you can store all of your data in one place rather than split up, uh, across multiple, um, parts.

**[13:26](https://www.youtube.com/watch?v=W1MiZChnkfA&t=806s)** And so this is the, I would say, like the, the foundational innovation in LanceDB, where, um, without it, what we see a lot of AI teams doing is they, they have to have different copies of different parts of their data in different places, and they're spending a lot of their time and effort just sort of keeping those,

**[13:44](https://www.youtube.com/watch?v=W1MiZChnkfA&t=824s)** um, pieces glued together and in sync with each other.

**[13:49](https://www.youtube.com/watch?v=W1MiZChnkfA&t=829s)** All right, so, um, kind of to, to... Basically, you can think about, uh, Lance format as sort of Parquet plus Iceberg plus secondary indices, but for AI data, and that gives you fast random access, which is good for search and shuffle.

**[14:06](https://www.youtube.com/watch?v=W1MiZChnkfA&t=846s)** Uh, it still gives you fast scans, whi- which is still good for analytics and, you know, data loading and training, and, um, it's the only one out of this, this set that is uniquely good for storing blob data or, or more importantly, a mix of, uh, large blob data and small, like, scalar data.

**[14:27](https://www.youtube.com/watch?v=W1MiZChnkfA&t=867s)** Um, and by using Apache Arrow as the main interface, Lance format is already compatible with your current data lake and, and, uh, lakehouse tool. So you can use Spark and Ray to write very large amounts of Lance data in a distributed fashion very quickly.

**[14:44](https://www.youtube.com/watch?v=W1MiZChnkfA&t=884s)** Um, you can use PyTorch to load that data for training or fine-tuning. Um, you can certainly query it using tools like, you know, pan- pandas and Polars.

**[14:55](https://www.youtube.com/watch?v=W1MiZChnkfA&t=895s)** All right. So what's your take back?

**[14:59](https://www.youtube.com/watch?v=W1MiZChnkfA&t=899s)** Yeah, so can we... We back? Okay. So, uh, just wanna share some general take home messages about building RAG for these sort of large scale domain specific use cases.

**[15:11](https://www.youtube.com/watch?v=W1MiZChnkfA&t=911s)** So the first is that these domain specific challenges require very creative solutions around understanding the data and also choosing sort of modeling and infrastructure around that. Like I mentioned about, like, trying to understand the structure of your data, what the use cases are, what the explicit and implicit query patterns are.

**[15:27](https://www.youtube.com/watch?v=W1MiZChnkfA&t=927s)** Um, so definitely spend time with that, work with domain experts, and try to sort of immerse yourself as much as possible in that. Um, the second is to make sure you're building for iteration speed and flexibility.

**[15:38](https://www.youtube.com/watch?v=W1MiZChnkfA&t=938s)** I think this is a very new technology, a very new industry, and a lot of things are changing. New tools are coming out, new paradigms, new model context windows and everything.

**[15:46](https://www.youtube.com/watch?v=W1MiZChnkfA&t=946s)** So you kind of wanna set yourself up for flexibility, um, and iteration speed, and you can kind of ground that in evaluation, where if you have good evaluation sets or either procedures or automation around that, then you can iterate much faster and just get good signal on whether your systems are good or accurate.

**[16:02](https://www.youtube.com/watch?v=W1MiZChnkfA&t=962s)** Um, so definitely invest time into the evaluation to enable that iteration speed. And then, yeah, the third, which Chang covered, is that new data infrastructure has to recognize that there's sort of this new world we're entering with multimodal data, a lot heavier on, you know, vectors and embeddings.

**[16:19](https://www.youtube.com/watch?v=W1MiZChnkfA&t=979s)** Workloads are very diverse, and the scale is just gonna keep getting larger and larger as we try to sort of ingest and, uh, query over all the data that exists, public and private.

**[16:31](https://www.youtube.com/watch?v=W1MiZChnkfA&t=991s)** Yeah. Thanks for listening to our talk. [outro music]
