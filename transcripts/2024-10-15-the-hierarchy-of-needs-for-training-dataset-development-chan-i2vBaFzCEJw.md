---
title: "The Hierarchy of Needs for Training Dataset Development: Chang She and Noah Shpak"
video_id: "i2vBaFzCEJw"
url: "https://www.youtube.com/watch?v=i2vBaFzCEJw"
upload_date: "2024-10-15"
date_precision: "exact"
duration: "16:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2793
---

# The Hierarchy of Needs for Training Dataset Development: Chang She and Noah Shpak

[Watch on YouTube](https://www.youtube.com/watch?v=i2vBaFzCEJw) · uploaded 2024-10-15 · 16:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/i2vBaFzCEJw-hierarchy-needs-training-dataset-development))

## Transcript

**[00:00](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=0s)** [upbeat music] We're excited to be here, and we're excited to be talking to you about, uh, training dataset development for LLMs.

**[00:21](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=21s)** So my name is Chang She. I'm the CEO and co-founder of LanceDB. I've been creating data tools for data science and machine learning for almost two decades, uh, starting with being one of the co-authors of pan- the pandas library a long time ago.

**[00:34](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=34s)** Uh, spent a bunch of years in, you know, big d-data systems and recommender systems and most recently I started this company, um, LanceDB, which is the database for multimodal AI.

**[00:46](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=46s)** And these days I spend about roughly equal time, uh, tweeting and, and on GitHub. [laughs]

**[00:53](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=53s)** And yeah, hi everyone. I'm Noah. I currently lead the AI data platform at Character, and Character.ai is one of the leading personalized AI platforms, so we train our own foundation models as well as run a direct consumer online platform.

**[01:05](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=65s)** And I focus on data research, so since we train our own foundation models, we need to learn what we need to train on to engage our users. And so we're focused both on academic benchmarks as well as things like AB tests and trying to get more engagement on our platform.

**[01:23](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=83s)** My team is focused on research acceleration as well, so we tend to build a lot of tools and leading to this collaboration with Lance and how we think about storing our data.

**[01:34](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=94s)** So I think if there's one thing I wanna convey with this whole talk is that you should really care about what you're training on, and you should care for it by giving it a nice format that does a lot of nice things for it.

**[01:46](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=106s)** I wanted to start just kinda broad strokes talking about how we think about pre-training and how we think of post-training. There's definitely a lot of overlap, but at least in terms of pre-training, you tend to th-think wider, right?

**[01:56](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=116s)** You wanna think about more like what domains you're training on. Are you thinking about books or more chat data? Um, and then you wanna also think about quantity, right?

**[02:05](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=125s)** How big is your model? How many tokens do you need? Compared to post-training where you're looking at very specific tasks, and maybe not just looking at the context of that task, but also how difficult is that math problem, how easy is that multiple choice problem?

**[02:19](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=139s)** So you kinda have to get much deeper and more granular in terms of the things that you understand about your data at scale.

**[02:26](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=146s)** In the middle, I, I guess I've grouped together some of my favorite problems right now that a lot of people are looking into. So ranging from data efficient learning, right, how do we reduce the amount of data we need to get good results from a similarly sized model?

**[02:40](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=160s)** How do we sample from data, right? Like, what kind of metrics do we need? And then how do we look at diversity, right? Measuring diversity is very difficult, and looking at some of the automated ways that we do that in industry and all the different papers that are out there.

**[02:56](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=176s)** So everyone loves a good hierarchy of needs. Uh, I think that for us, we always start with clean data and quickly go right up to evaluations. For us, we always start there because it's hard to measure anything without a compass, and since we're focused a lot on post-training nowadays, having systems for dataset management is becoming more and

**[03:15](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=195s)** more of a problem. So when we're thinking about mixtures, right, these collections of datasets, and usually you have different ways of how you're including them in your batches and in your training sets.

**[03:25](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=205s)** You wanna understand those collections, not just in terms of what dataset they are, you know, is this Wikipedia or is this some other thing, but also what's in there, right?

**[03:33](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=213s)** So it naturally rolls up into analytics. So we want token counts and understanding of length, and you might even want things that are more complicated, right? So you might be classifying your code data into not just, say, is this Python or is this Java, but also how difficult is it?

**[03:49](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=229s)** How many functions are in this problem? How many classes were you supposed to generate? And really having more and more analytics lets you understand your data more. I think more than anything, reading data has probably been the biggest win, so these are kind of just ways of automating things that we've learned from looking at data, looking at

**[04:06](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=246s)** outputs, looking at performance, and trying to understand what is going on.

**[04:11](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=251s)** Everything in kind of the top half, I guess, of this is more about using language models to improve language models, so things like synthetic data, things like quality scoring, things like dataset selection.

**[04:22](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=262s)** And dataset selection is probably the simplest and one of my favorites, right? You're just kind of looking at ways to match distributions for the behavior you want from your model and the data that you do have.

**[04:33](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=273s)** And so a lot of what we do is do retrieval or do clustering. You know, you can embed the web nowadays pretty quickly, and how do we pick the data that we like according to what kind of evaluations we're looking at?

**[04:45](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=285s)** Quality scoring is similarly simple. Like, we build a lot of classifiers in-house for a variety of things, and there's a lot of cool work around how people are actually doing this with just prompting classifications.

**[04:56](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=296s)** So you can do it even more simply than, say, having to go down the route of actually building a classifier and evaluating it and doing that whole loop.

**[05:05](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=305s)** And synthetics, given the way that we've structured our platform, is also super powerful for us because we have this ecosystem of big data tools like Spark and Trino alongside some GPU-backed services for doing prompting, for doing embedding, and for classifying things.

**[05:20](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=320s)** And so we can enrich our datasets. We can augment them. Um, you can generate quick examples of, say, preference pairs and try to explore a method, not at its peak of quality, right?

**[05:31](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=331s)** Synthetics are gonna have problems. But you can start getting signal for what types of data and what shape is that data and how can you kind of start looping in human labeling to make it even better.

**[05:42](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=342s)** So at the top, right, we use human labeling a lot for improving these classifiers, um, and we also wanna use them for rewriting synthetic data that maybe has issues or rewriting data that just has issues in itself.

**[05:54](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=354s)** And so all of this kinda comes together to motivate a lot of our, our platform tooling and, uh, we'll go on to the next slide to, to talk about kind of how we try to make all of this easy for researchers working in this domain

**[06:09](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=369s)** So I said at the beginning, accelerating research is a big part of this. I've included some beautiful YAML here that hopefully people can see that there's a SQL block over there.

**[06:17](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=377s)** And I think that this is pretty motivating in terms of how we materialize datasets. So if you've worked in machine learning at all, you know that usually you have a specific training format, maybe it's TFRecords, maybe it's JSON Lines, depending on where you're coming from.

**[06:33](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=393s)** And at least in my experience, it's one of the most error-prone components of training, right? I don't know what data this is. I'm training on it, I'm getting weird results.

**[06:41](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=401s)** So for our team, since we're doing so much iteration around data, making it part of your training job and separating concerns in terms of how your data's materialized and what your training job is doing is really, really nice for us.

**[06:55](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=415s)** And this is kind of where Lance started becoming a [REDACTED:sexual_orientation] deal, especially as we start thinking about multimodal and how the data volumes are much, much larger, and the problems that we're trying to solve become much more complicated.

**[07:07](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=427s)** So the materialization service aside, you know, it's kind of this nice interface that you send it some request, and it gives you some lists of, of files.

**[07:16](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=436s)** Um, really starts hitting the road when we think about data loading, which is its own problem in and of itself if, uh, especially once data volume becomes really large.

**[07:26](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=446s)** So Lance has this nice property that Chang will talk about a lot more that allows for quick random access, and it lets us shuffle data very cheaply, right? So it, it essentially lets you shuffle references to rows rather than shuffling the rows themselves, which allows you to save a lot of time in iteration speed.

**[07:43](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=463s)** And at the end of the day, for us, we just wanna watch the GPUs go brrr and the numbers go up. So I'll pass over to Chang, who can talk a lot more about the Lance format in detail.

**[07:52](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=472s)** Thanks. Cool. So you've heard from Noah about the importance of data in developing models. And so if data is critical, then it's also critical to have the right data infrastructure for the w- for your workloads.

**[08:08](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=488s)** Now, AI workloads tend to be a little bit different from your traditional data warehousing, OLAP, and analytics workloads i- in a couple of different ways. But let me give you just one motivating example.

**[08:20](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=500s)** If you think about a distributed training workload, typically it breaks down into three steps. You have a filter. You wanna select the right, uh, samples from your raw dataset.

**[08:32](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=512s)** Then you'll have a shuffle step, where you will then, uh, draw random rows, uh, from the filtered set, and then you'll stream-- Typically, if the dataset is large, you'll be streaming those observations, whether they're text or images or videos, from object storage into your GPUs.

**[08:52](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=532s)** So in that one workload, you needed fast scans to run s- the filter. You need r- fast random access to do the shuffling, and then you need to be able to deal with potentially very large binary data, large blobs, uh, to be able to quickly stream data in directly into your GPUs.

**[09:12](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=552s)** So these three properties are required often in one AI workloads from training to, uh, search and retrieval, but existing data formats and data infrastructure is good for at most two, but, but often just one of the three.

**[09:28](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=568s)** And so this is what I'm calling the, the new CAP theorem for AI data, um, and that's the motivation for us for designing, uh, Lance format, uh, around which we've built LanceDB.

**[09:41](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=581s)** So, uh, this problem is of course exacerbated by scale of AI data, and especially multimodal data. So if you look at tabular data from the past, one row of tabular data j- just scalar, simple scalar columns, on average is about a hundred and fifty bytes per row.

**[10:01](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=601s)** Uh, if you add embeddings to that, that gets about twenty, twenty, twenty-five times larger, depending on the number of dimensions. If you add images, uh, that's another twenty times, and if you add videos, that gets pretty astronomical, and that's one single row.

**[10:17](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=617s)** Um, and with generative AI, data it isn't limited by the speed at which, you know, manual human interaction can generate observations. Uh, n- new, new rows of data is being generated at thousands of tokens per second.

**[10:32](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=632s)** So scale often blows, blows up. Um, in the past, 'cause I've been in data for a long time, if you were in the tens of terabytes, you were a fairly large company, and I think these days, uh, if you're working in generative AI, it's not unheard of for, you know, uh, ten-person, twenty-person teams to be managing, like,

**[10:52](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=652s)** tens of terabytes to even pe- uh, petabytes o- of data.

**[10:57](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=657s)** Um, so what does Lance format do to solve these problems? Well, so Lance format, first it's a columnar file format, so like Parquet, but-- or, uh, optimized for AI.

**[11:09](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=669s)** So it gives you the ability to do fast scans like Parquet. It supports fast lookups, unlike Parquet. And, uh, we've actually gotten rid of a big limiting factor in Parquet called row groups, uh, and so that we can allow you to store blobs in-line.

**[11:27](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=687s)** Lance format is also a lightweight table format, so as you a- add data, uh, it's automatically versioned. You can also add additional columns without having to copy the original dataset.

**[11:40](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=700s)** So it makes it a lot easier if you're working with large, uh, multimodal datasets to, uh, add experimental features and then roll, roll them back later on. Um, and we'll call this a zero-copy schema evolution.

**[11:54](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=714s)** And then finally, of course, it supports time travel, so that oftentimes if you make a mistake or there's an error or there's bad data, it's instantaneous to roll back to a previously known good version so that it doesn't corrupt, uh, down- downstream, um, model training processes.

**[12:12](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=732s)** And the third aspect of Lance format that's really interesting is indexing extensions. So in Parquet, there are indices, but, uh, the indices can quickly tell you which rows you need.

**[12:24](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=744s)** But with Parquet, because it doesn't support random access, even if you know which rows you need to fetch, it's really slow to fetch those rows, um, and, and not so with Lance.

**[12:33](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=753s)** So with, uh, with Lance, we've added indexing extensions for embeddings, so you can do, you know, essentially billion-scale vector search directly off of S3. Um, you can-- we can have scalar indices to make filtering metadata columns really quickly, uh, and then, uh, full-text search indices to do keyword or fuzzy search, uh, and directly from, uh, from

**[12:58](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=778s)** your S3 dataset. Uh, you-- and you don't really need that, uh, Elasticsearch cluster anymore. So what Lance gives you is the ability to have a single table for many, many different workloads.

**[13:12](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=792s)** So, uh, if you have metadata columns or time series columns, you can run SQL. So you can plug Lance directly into, say, um, DuckDB or, uh, Trino, uh, or Spark, and you can run SQL on that.

**[13:27](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=807s)** Uh, you-- if you're storing large blobs and tensors like te- uh, the videos or text or images, you can plug your Lance data, the same table, into PyTorch training.

**[13:39](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=819s)** Um, and if you have embedding vectors, you can use the embedded, uh, uh, vector index to do similarity search.

**[13:48](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=828s)** And so this makes it a lot easier, uh, for a full AI workflow from, um, analyzing and exploring your dataset to searching and retrieving throughout your dataset to, uh, fine-tuning and training, uh, your model.

**[14:05](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=845s)** Around this format, we built LanceDB, um, uh, vector database and the, more generally, database for multimodal AI. So, uh, one big feature is a distributed vector search, so billion, uh, search through billions of vectors at low latency and very high QPS with order of magnitude less infra than other vector databases.

**[14:28](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=868s)** And it provides data infrastructure for all of your multimodal data needs. When we talk about multimodal, we often think narrowly about just image generation or video generation. But when you look at the data, multimodal, I think, has many different meanings.

**[14:42](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=882s)** One, of course, is the data. The data can be, uh, multimodal. So un-unlike traditional tabular data, we can store features, um, and then audio waveforms, images, and all that.

**[14:52](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=892s)** That's what we're familiar with that already. Um, and of course, vectors, and, and vector is a vector, so whether they're, they're image, uh, embeddings or, or text embeddings. Now, the workload can also be multimodal.

**[15:04](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=904s)** Um, so, you know, not just running OLAP SQL, but you can run vector search, you can run full-text search, uh, and filtering, and then, um, uh, and other, uh, sort of data frame and SQL workloads.

**[15:18](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=918s)** And then finally, the use case and the scenario can also be multimodal. So, uh, operational scenarios where you're in a production service for, uh, RAG or search and retrieval and personalization, or Lance can be used in training, uh, or it can be part of your data lake to analyze and explore all that multimodal data that you have.

**[15:45](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=945s)** Yeah. So I think that from at least my team's experience and a lot of what Chang is describing, we just think that speed is probably our, our best bet in terms of strategy.

**[15:55](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=955s)** And a lot of the tools that we've worked with really slow down under load, under new multimodal needs, and we're looking to develop out what the future for those data systems looks like.

**[16:07](https://www.youtube.com/watch?v=i2vBaFzCEJw&t=967s)** So thanks so much for listening to our talk. Yeah. [outro music]
