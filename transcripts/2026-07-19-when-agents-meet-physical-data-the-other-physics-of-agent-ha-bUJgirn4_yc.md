---
title: "When Agents Meet Physical Data: The Other Physics of Agent Harnesses - Dmitry Petrov, DataChain"
video_id: "bUJgirn4_yc"
url: "https://www.youtube.com/watch?v=bUJgirn4_yc"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "27:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3449
---

# When Agents Meet Physical Data: The Other Physics of Agent Harnesses - Dmitry Petrov, DataChain

[Watch on YouTube](https://www.youtube.com/watch?v=bUJgirn4_yc) · uploaded 2026-07-19 · 27:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/bUJgirn4_yc-when-agents-meet-physical-data-other-physics))

## Transcript

**[00:02](https://www.youtube.com/watch?v=bUJgirn4_yc&t=2s)** How coding agent work with physical data? Video recordings, sensor data, robot telemetry, and sometimes all of those combined in a single multimodal project. If you try this, you probably have seen how badly it fails, and today we'll discuss the reasons and all the physics laws, uh, behind the problems and how to fix it.

**[00:30](https://www.youtube.com/watch?v=bUJgirn4_yc&t=30s)** This year, two frontier labs published very interesting results and surprising results that agents in general are not good at data. Uh, Anthropic published that, uh, accuracy, uh, for data projects on their agents is only twenty-one percent until you add specific data harnesses to them

**[00:55](https://www.youtube.com/watch?v=bUJgirn4_yc&t=55s)** and provide context. OpenAI published a whole layers of context, six layers of context in order to make the a... data agent work. And all of those are on structured data which lives in a warehouses with tables, execution engine, and all this like luxury.

**[01:20](https://www.youtube.com/watch?v=bUJgirn4_yc&t=80s)** In my life, I don't have this luxury unfortunately, because I live in a very extreme side of the data universe, messy, unstructured data.

**[01:32](https://www.youtube.com/watch?v=bUJgirn4_yc&t=92s)** Uh, I've worked with data for about ten years. Uh, I built, uh, Data Version Control project, Git for data, and now work on DataChain.

**[01:45](https://www.youtube.com/watch?v=bUJgirn4_yc&t=105s)** In order to make agent work for unstructured data, for physical data, we need to build not only the brain, which we already have, right? It's LLM. Uh, but we need to make harness, data harness, uh, to-- for agents to understand this physical world.

**[02:08](https://www.youtube.com/watch?v=bUJgirn4_yc&t=128s)** It should see the data properly. It should be able to run, kind of giving him a leg. Uh, it should be able to touch data, verify the result, run tests, and also remember the crucial important data sets, im- important result, so this information could be reused, uh, in the future project.

**[02:32](https://www.youtube.com/watch?v=bUJgirn4_yc&t=152s)** And the first we start from the how you see data. Uh, what does it take to understand all these complicated binary file that you have in your object storages?

**[02:47](https://www.youtube.com/watch?v=bUJgirn4_yc&t=167s)** Uh, in reality, how it usually looks, uh, there are just a several files, sometimes several thousand of files, right? It doesn't seems like a big deal, right? But what is usually happens, those files are very complex inside.

**[03:04](https://www.youtube.com/watch?v=bUJgirn4_yc&t=184s)** That what makes unstructured multimodal data complicated. And from two thou-- uh, because video recordings might have clips inside. Clips might have frames. Frames, objects. Objects, confidence, type, class, label.

**[03:23](https://www.youtube.com/watch?v=bUJgirn4_yc&t=203s)** Uh, there's connection between those pieces together. It makes kind of like explosion. It's-- it, it looks like a neutron star.

**[03:34](https://www.youtube.com/watch?v=bUJgirn4_yc&t=214s)** It small size on the surface, right? It's just a size of, uh, one city, but the mass of this object is tremendous. It's more than the mass of our sun.

**[03:45](https://www.youtube.com/watch?v=bUJgirn4_yc&t=225s)** Uh, and one... two thousand objects, two thousand files of videos could easily generate you millions of object inside the videos.

**[03:56](https://www.youtube.com/watch?v=bUJgirn4_yc&t=236s)** And how people usually do deal with these problems? They usually go through like a two major steps. First step,

**[04:04](https://www.youtube.com/watch?v=bUJgirn4_yc&t=244s)** let's put this meta information to JSON files and put it on S3 next to the images, right? And they end up with a millions of JSONs, crazy latency, not efficiency, not consistency.

**[04:18](https://www.youtube.com/watch?v=bUJgirn4_yc&t=258s)** And the next idea, why don't we use database? Brilliant. And the most advanced team do exactly this. Let's put a centralized database when all the met- metadata is, uh, in there.

**[04:33](https://www.youtube.com/watch?v=bUJgirn4_yc&t=273s)** Great, but this way you end up with a two system, with a two programming languages and all the mess around, uh, two different stacks. And this stacks

**[04:44](https://www.youtube.com/watch?v=bUJgirn4_yc&t=284s)** useless for most of the researchers because they don't wanna deal with this complexity.

**[04:51](https://www.youtube.com/watch?v=bUJgirn4_yc&t=291s)** We found that the easiest way for researchers and developers to deal with the schema is Pydantic. Uh, so you use the same language for the data, for the schemas, as well as code.

**[05:03](https://www.youtube.com/watch?v=bUJgirn4_yc&t=303s)** Uh, there are no SQL island in your code base. So in, uh, that way, you kind of transition from the messy world of unstructured data to the structure. The only thing you need is just like transpilers to the SQL, uh, from, from Python, and I'll show you, uh, how it works.

**[05:23](https://www.youtube.com/watch?v=bUJgirn4_yc&t=323s)** But that's the way when you can create schemas, uh, and work with the schemas efficiently. I wanna emphasize that the problem we are solving here is very specific for unstructured data, physical data.

**[05:36](https://www.youtube.com/watch?v=bUJgirn4_yc&t=336s)** It doesn't exist in the structured data world, right? For example, in those, uh, OpenAI and, uh, Anthropic blog posts, because they work with the structured business logic, right? We work with the physical data, uh, binaries and such.

**[05:52](https://www.youtube.com/watch?v=bUJgirn4_yc&t=352s)** Let's see how it works. I will be showing you our open source project DataChain, uh, with, uh, data harness to coding agents So first you need to install the tool, right, using pip install.

**[06:08](https://www.youtube.com/watch?v=bUJgirn4_yc&t=368s)** So we have already done this. Then, uh, Skill needs to be installed. So you

**[06:17](https://www.youtube.com/watch?v=bUJgirn4_yc&t=377s)** choose the coding tool that you use. We will be using Claude Code, uh, but we support three more different, uh, coding agents. And then you run

**[06:33](https://www.youtube.com/watch?v=bUJgirn4_yc&t=393s)** your favorite coding agent. Uh, of course, we are skipping permissions, uh, just to make it faster, right?

**[06:41](https://www.youtube.com/watch?v=bUJgirn4_yc&t=401s)** And then you define the prompt and just solve your problem. So in this case, we will be analyzing, uh, motions, uh, in, uh, video cameras. Uh, that's, uh, open dataset from, um,

**[06:58](https://www.youtube.com/watch?v=bUJgirn4_yc&t=418s)** uh, dashcam recordings. Uh, video, it's a very usual use case for, uh, physical AI projects. Uh, majority of the project do, uh, do include, uh, video recordings, uh, as, uh, one of the modalities, sometimes the major modalities.

**[07:16](https://www.youtube.com/watch?v=bUJgirn4_yc&t=436s)** Uh, and that's one of the, I would say, more interesting and more challenging problems to solve, uh, in this, uh, physical AI world. Let's use, uh, this modality as an example.

**[07:29](https://www.youtube.com/watch?v=bUJgirn4_yc&t=449s)** This data harness asks, uh, some questions from users to understand the scope better. So in this case, it, uh, we need to choose the model. So it decided to use a YOLO model, and we need to choose the size.

**[07:43](https://www.youtube.com/watch?v=bUJgirn4_yc&t=463s)** So let's use the smallest one. Uh, we need to

**[07:49](https://www.youtube.com/watch?v=bUJgirn4_yc&t=469s)** choose the velocity. Uh, so there's a few ways how to track, like speed, uh, but let's use the simplest one. So the second one, uh, adds more, uh, or will require more time

**[08:06](https://www.youtube.com/watch?v=bUJgirn4_yc&t=486s)** for the compute and granularity. So per detection frame, per track. Uh, let's do just per frame in this case and the dataset itself. So we ask for January data, right?

**[08:23](https://www.youtube.com/watch?v=bUJgirn4_yc&t=503s)** Ninety-one clip, but it also ask for, uh, if we need to extend scope and, uh, analyze more images. So let's, let's stay here.

**[08:39](https://www.youtube.com/watch?v=bUJgirn4_yc&t=519s)** So it took us twenty-four minutes to analyze those, uh, ninety videos, and now we have all the information. We can ask, uh, questions about this. For example, [keyboard clicking]

**[08:54](https://www.youtube.com/watch?v=bUJgirn4_yc&t=534s)** how many, um, videos have people in it?

**[09:15](https://www.youtube.com/watch?v=bUJgirn4_yc&t=555s)** This information lives, uh, in the database, right? As we discussed, and it can very quickly query this database and return the result, right? So, okay, ninety-two, uh, oh, eighty-two out of ninety-one clips have some people, uh, detected, right?

**[09:38](https://www.youtube.com/watch?v=bUJgirn4_yc&t=578s)** And, uh, you don't need to kind of go through all the JSON files and download and analyze and parse, right? Information is here in the local database. It can easily, uh, quickly an-answer the question.

**[09:55](https://www.youtube.com/watch?v=bUJgirn4_yc&t=595s)** Uh, we can even see the, um, source code. [keyboard clicking]

**[10:12](https://www.youtube.com/watch?v=bUJgirn4_yc&t=612s)** Okay, just an easy, nice, uh, Python code, uh, to get, uh, get data, get data- dataset, right? Analyze, uh, apply some, uh, simple filters, uh, when label is equal to person, uh, count the number, right?

**[10:34](https://www.youtube.com/watch?v=bUJgirn4_yc&t=634s)** And then see the total, total number. And it goes like, uh, it runs against database, so super fast. So how big is, uh... How many

**[10:47](https://www.youtube.com/watch?v=bUJgirn4_yc&t=647s)** records do we have here? Uh, so that's about the size of our, uh, neutron star, right? It's not supposed to be big because we analyzed only like ninety videos and ninety videos generated one hundred thousands of records, right?

**[11:06](https://www.youtube.com/watch?v=bUJgirn4_yc&t=666s)** So that's how explosion is happening. Uh, if you analyze, uh, thousands of videos, right, uh, it goes to like a million, uh, million scale. And if you go to deeper to the objects, uh, it can easily do, uh, it can easily be multiplied by ten, twenty, even hundreds. [keyboard clicking]

**[11:32](https://www.youtube.com/watch?v=bUJgirn4_yc&t=692s)** Let's take a look at the source code.

**[11:37](https://www.youtube.com/watch?v=bUJgirn4_yc&t=697s)** This code was generated by the agents, uh, power agents using the harness. Uh,

**[11:46](https://www.youtube.com/watch?v=bUJgirn4_yc&t=706s)** the magic part here is the data model. So this data class, uh, that was generated based on our requirements and, uh, it's just a Pydantic, uh, usual Pydantic data model, uh, with a file, uh, right, the video file, uh- Frame ID, timestamp, uh, class ID.

**[12:10](https://www.youtube.com/watch?v=bUJgirn4_yc&t=730s)** That's how you know if it's a person or car or some object, confidence score, bounding box. There are a few more items here, and the object is nested. If you look at the-- If you take a look at the bounding box, right, there's, uh, several columns, but file is more interesting one.

**[12:31](https://www.youtube.com/watch?v=bUJgirn4_yc&t=751s)** Uh, file has, uh, path and the checksums, like a version of the file, ETag, size of the file. So everything that your cloud storage providers provides for you. Uh, and this information is just, uh, become a row in a database, uh, instead of a JSON file in S3.

**[12:55](https://www.youtube.com/watch?v=bUJgirn4_yc&t=775s)** Uh, that's why you can easily, uh, answer, uh, all the questions, uh, all the analytical questions, right? Like before, we ask how many people are there, uh, and it's just a matter of like a simple Python code that runs against the database, uh, to return like results super quickly.

**[13:18](https://www.youtube.com/watch?v=bUJgirn4_yc&t=798s)** Uh, that's how you can make sense of all the messy data you have on your storage, right, in a file. Uh, but you analyze, uh, you analyze this us- using rec- regular analytical, uh, tools and, uh, tool tricks.

**[13:39](https://www.youtube.com/watch?v=bUJgirn4_yc&t=819s)** With the schemas, you can see what is inside the object. You can see the scale of the problem. But how to do the actual heavy lifting wh- when we, when we deal with the terabytes of this messy data?

**[13:54](https://www.youtube.com/watch?v=bUJgirn4_yc&t=834s)** You do know that, uh, data harness have to have execution engine in order to deal with, uh, physical data. It has to work efficiently. Sometimes it spent a lot of resources a- and tokens, uh, if you use LLMs, and if it breaks somewhere in the middle, so you should be able

**[14:18](https://www.youtube.com/watch?v=bUJgirn4_yc&t=858s)** to recover and catch up with all the result that it's already processed, so you don't wanna waste your resources. In the SQL world, structured data world, execution engine is your data warehouse, right?

**[14:31](https://www.youtube.com/watch?v=bUJgirn4_yc&t=871s)** That's obvious and easy. In unstructured data world, you have to reinvent one.

**[14:38](https://www.youtube.com/watch?v=bUJgirn4_yc&t=878s)** And in some teams, they use different types of orchestration tools or distributed compute on Ray or Spark. I like model of Dask, which, uh, connects a compute with the data, structured data.

**[14:54](https://www.youtube.com/watch?v=bUJgirn4_yc&t=894s)** Uh, but unstructured data needs its kind of like own approach, uh, when you connect the Python and schemas with the execution engine.

**[15:07](https://www.youtube.com/watch?v=bUJgirn4_yc&t=907s)** To simplify it, you can connect those Python functions, Pydantic schemas, input sc-- input parameters, output parameters for the function, as well as the data warehouse with all the meta information and files on the storage all together in a, in a holistic experience.

**[15:30](https://www.youtube.com/watch?v=bUJgirn4_yc&t=930s)** And that's wh-- this way it will be more s- simple for developers to code, and it might be simple for the engine to distribute jobs to different machines or different threads based on the files they process, the schema they produce, uh, so far and so on.

**[15:47](https://www.youtube.com/watch?v=bUJgirn4_yc&t=947s)** It's kind of like a Dask approach, if you wish, but for unstructured data world.

**[15:54](https://www.youtube.com/watch?v=bUJgirn4_yc&t=954s)** To make the execution efficient, uh, you need to run this, uh, data processing, data crunching function very efficiently, right, in a parallel way or distributed way. And we use data models and the data storage models a lot.

**[16:14](https://www.youtube.com/watch?v=bUJgirn4_yc&t=974s)** So it kind of connects the file, which is a file in your S3 bucket, uh, to the result. Uh, that's a set of detection object which goes to the data warehouse, right?

**[16:30](https://www.youtube.com/watch?v=bUJgirn4_yc&t=990s)** So this function connects the storage and the data warehouse in a regular Python way. Uh, so that's a very typical Python code. There are no, like, extra assumptions about this code, right?

**[16:44](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1004s)** We don't even use like annotation for the function. It's just a function with the specified types. So the types are important, uh, and all of those are Pydantic. And result, you just generate, uh, generate the objects, and the engine connects all the storages and, uh, warehouse together, right?

**[17:08](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1028s)** That's how you define the parallel, uh, parallelization layer. You can say, [keyboard clicking]

**[17:17](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1037s)** uh, I just need to run it in 40 machines, right? That's how easy it's supposed to be for researchers to run like distributed compute, right? You just spec-specify how many resources you need, so you got it.

**[17:29](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1049s)** And the function itself, right? So we just use it, uh, run it through a generator, or it can be like mapper with one-to-one function. One function, uh, one file, it returns like one object to the database or generator one function, it returns like multiple objects in database.

**[17:45](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1065s)** And it is saved as a, like, dataset, right? Uh, a table under the hood, uh, in your, uh, database.

**[18:01](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1081s)** Processing of those heavy files usually takes a lot of time, and sometimes it's very expensive because you use LLM in order to understand what is inside, uh, of your binary files.

**[18:15](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1095s)** And the last thing you want is to lose this compute It's really sad when you process, uh, hundreds of thousands of files and it fails in the middle because of bugs or API call issue, and you don't wanna execute everything from scratch, right?

**[18:33](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1113s)** You are losing the whole half of this compute and sometimes doing this over and over again. Incremental update and data checkpoints, it's a must-have in this data world. If you fail, you fix the bug, run it again, and catch up all the result that you have already.

**[18:54](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1134s)** If you got more files in the bucket, uh, you run the script again, and it gets only the new files and, uh, update data based on the new compute only without recomputing the, the other stuff.

**[19:10](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1150s)** Running tests is a very fundamental part of coding agents. They do this all the time for quality control, for reasoning to better understand what is around in their universe.

**[19:23](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1163s)** It's kind of like a hands of your agents, hands of your, uh, uh, harness. In data, running test is super slow process. And how to do this because quality and accuracy of the questions is even more important in the data question, uh, data projects compared to software projects.

**[19:46](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1186s)** Uh, as Anthropic put it in the right way, in, uh, software projects, there's a lot of ways how to-- you can solve a particular problem. In data, there is usually only one way and only one current correct answer, uh, to solve the problem.

**[20:06](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1206s)** How to answer questions very fast on your

**[20:13](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1213s)** binary data mess. And first of all, you should stop running all this like complicated Python scripts on top of raw data. That's the most expensive, the slowest way of doing this.

**[20:25](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1225s)** Instead, you need to organize layer of meta information, all the like datasets, uh, or tables around this, uh, raw data, uh, that could answer these questions very quickly. And this is something that data industry knows for like a dozens of years.

**[20:41](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1241s)** It's a dimensional, multidimensional data modeling, uh, star schemas, one big table approach, and all these like fancy theories around, around this. And we need to use this more in order to make our unstructured massive data processing, uh, to be more efficient.

**[21:01](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1261s)** And we actually incorporated these techniques inside the agents, and when you ask a question, instead of answering the question right away, agent ask itself, "Do I have a proper datasets, proper metadata to answer this question quickly in a single like SQL-ish query?"

**[21:23](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1283s)** And if not, it tries to build this layer. It tries to make sure this layer is general enough to answer not your particular question, but a set of questions related to the one that you ask.

**[21:38](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1298s)** And that's where you are building these layers and layers of information that's, uh, could be reused by you and your teammates.

**[21:50](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1310s)** Now you spent a lot of time, a lot of resources to compute those useful slices of the data, and you can use those to answer some interesting questions, uh, efficiently without reruning, re-running expensive compute.

**[22:08](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1328s)** And guess what? People are doing the same job over and over and over again. You're paying double, triple, quadruple price to solving the same problem. So if you discover this neutron star or black hole, it's better to share this information with people, uh, so they won't be wasting their resources and their time, uh, to doing this

**[22:32](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1352s)** stuff. And coding agent as well as data agent doing this, uh, those tricks with memory a lot. Uh, your coding agent like Copilot, Codex, PI knows a lot about your source code, about with all the indexes, uh, and such.

**[22:56](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1376s)** Uh, on the data harness, you need to build and provide this context, uh, to your agents.

**[23:06](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1386s)** And that's not only the fact that, hey, there is a dataset, you need to provide a lot more information with this. Uh, why this dataset was built kind of like a context from the session, uh, description of the dataset which usually enriched by LLMs.

**[23:23](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1403s)** Source code, probably the most important part here is the source code. Uh, that's one of the conclusion in OpenAI data agent blog post. Uh, and this information needs to be explosed, uh, exposed in a way like knowledge base, some way that can easily be used by agents, by people, uh, so you are not wasting this time over

**[23:46](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1426s)** and over again. And the knowledge base is organized in a very traditional way, I would say. Uh, just a set of MD files, right? So, uh, you see this is how it looks like in, in my directory, but when I get more datasets.

**[24:03](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1443s)** So the dataset that we created, that one,

**[24:08](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1448s)** uh, this is the MD file. Uh, so description of the dataset, right? The session context, uh, so why this dataset was created based on the discussion. Dependency to the storage, to the directory that we pointed, uh, to in the beginning.

**[24:27](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1467s)** Uh, preview of the data, uh, very useful information to kind of have a sense of the data. This schema Uh, some stats on the data and the source code.

**[24:42](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1482s)** Uh, as we discussed, the most crucial part, uh, to understand, uh, what is data is about.

**[24:52](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1492s)** And all these pieces together, right, uh, the source data, right, in the bucket, the source code, uh, in the knowledge base, and the result in the,

**[25:06](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1506s)** uh, in the data warehouse create like a data lineage, right? So everything is connected. Agents knows everything. If you share the knowledge graph, then all your teammates already know about this, uh, about this data set, about the resources you spent in order to process.

**[25:25](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1525s)** So next time, if someone asks question about this directory, uh, the recompute won't happen. Uh, agents will be using, uh, your, your result, uh, the result which based on resources you already-- that you have already spent, right?

**[25:42](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1542s)** That's the magic of the, uh, data harnesses when agent knows everything about your data.

**[25:52](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1552s)** Let's put all the pieces together in a single stack.

**[25:58](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1558s)** In the bottom of the stack, there is some huge mass of your unstructured physical data in object storages. No one makes sense of this data, and you need to run expensive compute LLM calls to extract some meta information through the compute engine and organize this meta information in a data sets, in a data

**[26:23](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1583s)** set slices through the some, uh, Dataset DB. Knowledge base is a way how you share this information.

**[26:34](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1594s)** This is a world when your favorite coding agents, such as Copilot, Codex, Claude Code,

**[26:42](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1602s)** do not operate efficiently. Their intuition pushes them in the wrong direction because laws of physics changes.

**[26:54](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1614s)** And in order to make it, you don't use stronger models. Everyone use frontiers. Instead, instead, you are building data harness, data harness that understand the laws of this physical data, and that's a way how to make your favorite coding agent efficient with these problems.

**[27:18](https://www.youtube.com/watch?v=bUJgirn4_yc&t=1638s)** We implement some of those principles in DataChain project, which is open source. So please check it out and put some mass on your agent. Thank you.
