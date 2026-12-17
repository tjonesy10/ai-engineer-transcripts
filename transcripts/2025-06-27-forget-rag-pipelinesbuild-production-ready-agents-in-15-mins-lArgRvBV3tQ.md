---
title: "Forget RAG Pipelines—Build Production Ready Agents in 15 Mins: Nina Lopatina, Rajiv Shah, Contextual"
video_id: "lArgRvBV3tQ"
url: "https://www.youtube.com/watch?v=lArgRvBV3tQ"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "1:15:43"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 13210
---

# Forget RAG Pipelines—Build Production Ready Agents in 15 Mins: Nina Lopatina, Rajiv Shah, Contextual

[Watch on YouTube](https://www.youtube.com/watch?v=lArgRvBV3tQ) · uploaded 2025-06-27 · 1:15:43 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/lArgRvBV3tQ-forget-rag-pipelines-build-production-ready-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=0s)** [on-hold music] Welcome, everybody.

**[00:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=15s)** Thanks for showing up bright and early this morning. We're gonna make your life easier for RAG, so just hang in there. If you wanna get started, we have the link right there, contextual.ai/aie25.

**[00:29](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=29s)** That's gonna get you a notebook. It's gonna get you the Getting Started link, which will get you an API key that you'll be able to use for the notebook.

**[00:35](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=35s)** So feel free to jump ahead and start on those pieces like that. All right. So let me first introduce the team that's here. So I'm Rajiv Shah. I'm the chief evangelist of Contextual AI, so I do a lot of these talks, workshops.

**[00:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=52s)** I endlessly talk about AI, which I'm kind of in this position. For background, I've been in the AI space for a while. Before this, I was over at Hugging Face for a number of years as well.

**[01:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=62s)** So besides me talking, we also have Nina. You wanna introduce yourself?

**[01:07](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=67s)** Hi, I'm Nina. I'll be presenting along with Raj. [clears throat] This is my fourth week at Contextual, so very exciting for me. Uh, thank you all for joining us this morning.

**[01:16](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=76s)** I've been working in, uh, NLP and language modeling for the past seven or eight years, um, really since, uh, BERT was considered a large language model and, uh, I'm excited to show you how you can, uh, simplify your RAG pipeline with Contextual today.

**[01:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=92s)** Thanks.

**[01:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=94s)** For you.

**[01:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=94s)** And besides Nina, we also have two other members of our team that are in the back that if you raise your hand and have questions, they will come to you.

**[01:41](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=101s)** So one of them is Matthew, who's a platform engineer. So if you have questions about how we scale up, what's the-- what are the things going on in the back end?

**[01:49](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=109s)** He's the person for you. We also have John on our team, who's one of the solution architects. So if you're like, "Hey, how would I integrate this into my environment?"

**[01:57](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=117s)** He's the guy who's gonna be able to handle that as well. So let's kick this off.

**[02:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=123s)** What I wanna do is for you to all get-- One of the big pieces out of this is we can treat RAG like a managed service. We don't go out anymore and train our own language-- large language models.

**[02:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=135s)** If we're working with embeddings, we don't build our own vector databases. Same thing with RAG. We can treat RAG just like any other managed service.

**[02:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=145s)** And so what we're gonna do today is I'm gonna do this quick introduction here, but then we're gonna get you started right away with building this RAG agent, with ingesting some files.

**[02:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=153s)** And Nina and I will go back and forth, where I'll go and give you a bit more of an overview of Contextual. You'll build up an agent, run a number of queries against it, get a feel for it, and then I'll do a deep dive on some of the advanced settings that developers like around extraction, re-ranking, retrieval

**[02:50](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=170s)** like that. And we'll end with a little bit on evaluation as well as how you can use, um, MCP, for example, and connect your RAG agent to Claude Desktop as well.

**[03:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=182s)** Now, to start with, we all know the value of AI, right? We're all here 'cause of the importance of AI. But for many of you also know the struggles of AI, how it's easy to build that [REDACTED:username] with ten documents when you're doing RAG.

**[03:17](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=197s)** But when you go to scale that out, all of a sudden it's hard to extract across thousands of documents of diversity, right? Your accuracy isn't there. Your users are complaining that they aren't happy with it 'cause they don't know how to query properly.

**[03:30](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=210s)** Now, what we at-- We at Contextual have focused on this. So our founders here, Douwe and Aman, come from working on RAG for a long time. Douwe was an author, was leading the team on the initial RAG paper.

**[03:47](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=227s)** Aman was with him at Meta. I knew both of them from my time at Hugging Face, where I was helping people do RAG years ago on question answer systems, and I would be able to pull their researchers in to help work with customers as I was cobbling together kind of open-source components to build these pipelines.

**[04:05](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=245s)** Well, they saw the need in that. They wanna change how the world works, and so Contextual has come around for focusing on enterprise. And we still have this dedication to AI research, and you'll see that as we go through our product as well.

**[04:20](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=260s)** Now, for, again, just the basics, just in case there's n-some of you in here not familiar with it, right? When we're talking about RAG, retrieval-augmented generation, the value here is when you have lots of that unstructured enterprise data, we want to be able to understand it.

**[04:37](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=277s)** So RAG allows us to take that information. A simplif-- A very simple RAG pipeline uses a vector database to keep all of that, use cosine similarity to find similar pieces, pass it to an LLM.

**[04:50](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=290s)** That's the simplest. We're gonna get much more complicated today like that. And what I wanna do is show off our platform to you. The platform is built for a couple of different l-levels.

**[05:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=301s)** So one is there's a no code. So if you're a business user, you just have a bunch of docs, you wanna be able to ask questions to 'em. We've made it very simple with opinionated defaults on that.

**[05:12](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=312s)** Now, if you're a developer, on the other hand, you know what you want in your RAG pipeline. You're spending time evaluating it. You're spending time tweaking it. Well, we built a platform where you can then orchestrate and change.

**[05:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=325s)** How do I wanna do querying? How do I wanna do generation along the ways? And finally, some of you might already have RAG-- You might already have RAG pipelines in production where there's just, uh, one component that isn't working that well.

**[05:39](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=339s)** Maybe your extraction isn't working that well or you want a better re-ranker. Well, we've made our system modular, so if you just wanna use one piece of it, you can.

**[05:50](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=350s)** And all we focus on is RAG. Other companies focus on other pieces. We just think about building RAG. And again, the reason we're here is as you go and try to do this in production, you'll see, like once you get to lots of documents, it gets messy.

**[06:05](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=365s)** All of a sudden, then you're orchestrating a big environment full of lots of different models. Now I need a BM25. I need a re-ranker. Putting all that stuff together Ends up sucking up your time.

**[06:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=375s)** It's fun to do the first time, but after that, [laughs] it ends up sucking up your time, ends up with slow, kind of costly, um, RAG pieces. So

**[06:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=385s)** that's enough to get started. I'm gonna turn it over to Nina g- who's gonna get you started on building that first agent.

**[06:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=398s)** All right. We're on the clock. [laughs] Fifteen minutes to get our agent up and running. Um, just kidding. We'll take a little longer than that to explain everything. But how you can get started is, um, you can find the notebook and the Getting Started page at contextual.ai/aie25.

**[06:56](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=416s)** And then the GUI for Contextual is at app.contextual.ai, ai. That's what that Getting Started button will point you to. And so we're going to start by loading a few documents.

**[07:08](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=428s)** Um, we're gonna load some financial statements from NVIDIA and some fun, spurious correlations to see how our RAG system treats data that's not, uh, fitting with conventional wisdom. And then we'll try out a few queries, uh, cont- including quantitative reasoning over tables and some data interpretation.

**[07:27](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=447s)** And so I'm gonna have, uh, these two screens here side by side, the notebook on the left and the platform on the right. So you can get started by signing up in the platform if you haven't already.

**[07:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=463s)** That's at app.contextual.ai. That's where you're gonna get your API key. So everyone take maybe a minute or so. You'll need to log in to that and, uh, you'll need to set up your workspace.

**[07:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=475s)** I already have my workspace set up, and I'm actually using, uh, my reg- uh, not my work account just so that you'll see exactly, um, what a general access user would see on their screen on my screen.

**[08:08](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=488s)** And just a tip for setting up those workspace names, it's gonna have to be a unique name. So you can't call it AIE-[REDACTED:username]. I just throw my name into the names just to make it a little bit more unique.

**[08:20](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=500s)** So, um, so everyone just, uh, take a minute to do that. And, uh, to help me get a sense of where folks are, just briefly raise your hand and put it down once you have your workspace set up and you see this welcome screen.

**[08:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=518s)** Okay. Folks are making fast progress. Um, yes, Matthew?

**[08:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=524s)** Can you maybe zoom in on the, especially on the workshop? Yeah. Like, or sorry, on the, on the, on the student text a little bit.

**[08:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=533s)** Yeah.

**[08:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=534s)** Thank you. And maybe also on the platform on the right.

**[09:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=541s)** Thank you.

**[09:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=541s)** Thanks. Um, so yeah. So we can start by, in the notebook, doing our pip installs. Oh, start by making a copy of the notebook. So you can just do go to File, Save a copy in Drive,

**[09:19](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=559s)** and then that will create a copy for you of the notebook so that you can save whatever changes you're making to it, if you wanna make any changes.

**[09:31](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=571s)** It is a bit slowly making a copy. Um, but yeah, after the pip installs and the imports, to get your API key, you go into your Contextual app, click on API keys here on the right.

**[09:46](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=586s)** Copy.

**[09:46](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=586s)** Save a copy of the notebook, and then in our Contextual platform on the right, you can go to API keys. Um, click on Create API key. So Nina,

**[10:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=601s)** [REDACTED:username] is my name, and then we'll copy that. And then we can go to our notebook secrets on the left here, the key there, and then add a new secret, and then you'll just add contextual_api_key.

**[10:20](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=620s)** Load up.

**[10:20](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=620s)** Yeah, it's refreshing. [laughs] Um, but if yours is working, then, uh, you can--

**[10:28](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=628s)** I'll just do it in the notebook without making a copy. contextual_api_key, and then just paste the value there. And then you'll save that. Um,

**[10:39](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=639s)** and yeah, that's all, that's the only API key we need. For those of you that have spun up RAG on your own, it's often an API scavenger hunt just to get started, and this is literally the only API key we're gonna use for the whole rest of the workshop.

**[10:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=653s)** So we have just finished the, uh, hardest part of setting this up.

**[10:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=659s)** Mm.

**[11:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=661s)** So once we've saved those credentials, then we're going to set up our client here. So we're just going to, uh, run the client in our notebook. So here I'm on the left in the notebook, and then we're going to create our data store.

**[11:16](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=676s)** So you can change the name on this, uh, data store name

**[11:21](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=681s)** variable, um, and then it's going to see if there's an existing data store or load that one. [clears throat]

**[11:31](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=691s)** Um, and then after that, which seems to still not be running.

**[11:45](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=705s)** Okay. Yeah, after the pip installs and the imports,

**[11:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=715s)** that data store is going to be where you're going to be loading all of your documents. And then we have

**[12:04](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=724s)** some code here in step two, uh, that will download those files that I mentioned earlier to your notebook. So that's gonna be a few quarterly reports and-

**[12:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=735s)** Spurious correlation reports. And so here in step two, you'll see that it's fetching the data and then uploading it to the data store. And then you can go to your app.contextual.ai, and,

**[12:31](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=751s)** uh, this is the AIE [REDACTED:username] data store that I made just here. So if you click on your documents, you'll see that they're processing. And once they're done processing, um, you can click on these three dots, and then once the files are loaded, you'll be able to inspect them and see how those files have been parsed and

**[12:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=773s)** ingested. So I'll just take a quick look at the run I did yesterday of all these same exact files. Um,

**[13:04](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=784s)** and so if you click on Inspect, once your files are loaded, for example, if you have a table, you're going to see the raw text and then also the rendered preview.

**[13:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=795s)** So you can see this table is, uh, has both the structure and the contents of the table in this image below, and you're welcome to take a look at these.

**[13:24](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=804s)** Uh, the numbers match very perfectly and the structure. So that's kind of step one of getting your RAG system set up, is having really accurate parsing. And you can look at some of the, um, image files.

**[13:36](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=816s)** We chose some spurious correlations, which are a fun way to test how much a RAG system will actually, uh, answer based on your own documents rather than its conventional wisdom.

**[13:46](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=826s)** And so you can see there also there will be raw text and, uh, rendered previews, um, with like key data points from figures and, uh, summaries of the figures in addition to the text and other information extracted.

**[14:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=842s)** So while your files are ingesting, uh, Raj will come back and expand on the,

**[14:11](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=851s)** uh, on the platform. [laughs]

**[14:16](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=856s)** All right. Seems to me I need to update this slide with Wi-Fi issues as well. But any of you who've built RAG systems before know that there's several components of it.

**[14:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=865s)** There's a lot of tasks you have to do, right? You have to think about building out an extraction pipeline. Besides that, when you're thinking about accuracy, am I-- how am I gonna chunk out?

**[14:35](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=875s)** What am I gonna do for chunking? What am I gonna do for re-ranking? And then finally, you have to think about scaling it, and there's a lot of these issues that come up.

**[14:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=883s)** And again, it's interesting the first time you do it, but maintaining this stuff after a while gets tiresome, and that's where Contextual comes in, where it's really an end-to-end platform for managing RAG.

**[14:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=894s)** And our platform runs in our SaaS. It can run in your VPC. We have a UI for those business users, but we also have an API, REST API endpoints as well.

**[15:05](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=905s)** And when the-- within the platform, we manage all those pieces for you, so you don't have to worry about maintaining a vector store for your embeddings. And the way it works is, you'll come with your structured and unstructured data.

**[15:16](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=916s)** We bring that in. We have a document understanding pipeline, and that's the extraction part that we're gonna walk through here, where we need to cleanly be able to pull all that information out of your documents, your tables, your images.

**[15:29](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=929s)** Once we have that, we chunk that up, and then we go through, uh, the best practices around retrieving. So we have a mixture of retrievers, so BM25, as well as an embedding model.

**[15:41](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=941s)** We have a state-of-the-art re-ranker that we've trained ourselves that's in our pipeline, and then we pass it all to a grounded language model. Now, we don't use a model from OpenAI or Gemini.

**[15:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=952s)** We trained our own grounded language model because for RAG use cases, we want the model to be grounded. We want it not to give its own advice just because it can pass the law exam or know everything about medicine.

**[16:06](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=966s)** We don't want it to use its knowledge when it's answering questions. We want it to instead stay grounded, respect the context that we're giving like that. And finally, there's lots of different ways we can output this, and I'll show you this along the way as well.

**[16:22](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=982s)** Now, for each of these parts, we have that academic pedigree, as I mentioned earlier. So one thing we always do is look at the academic benchmarks. Nowadays, we have lots of customer dataset points that we use as well.

**[16:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=992s)** But whether we think about the end-to-end accuracy of our platform or the specific parts around document understanding, retrieval, grounded generation, each one of those we focused on to make them state-of-the-art for what they do like that.

**[16:48](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1008s)** So once we've done that, when you go to use them, there's a lot of different uses that you can have for this. I think often when we think of, initially of, of RAG, we think about, "I'm gonna build a question-and-answer chatbot," right?

**[17:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1023s)** Like I'm gonna ask a question, get back an answer. Well, yes, that's one use of what you can do with this, but we have customers like Qualcomm who use Contextual on their website.

**[17:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1035s)** So if you go live to their website right now and you ask a question there, it's powered by Contextual on the back end, and you can see similarly the question, the answers, right?

**[17:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1046s)** Our feedback module sources are all available there.

**[17:30](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1050s)** Besides that, we have other customers, for example, some folks in the finance-- financial spectrum. Ugh, my audio.

**[17:39](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1059s)** And they're thinking about automated workflows. How can I take all the unstructured data I have, structure it to make it useful for folks? Well,

**[17:47](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1067s)** we have APIs. You can hook up those APIs, be able to run them against here.

**[17:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1075s)** Is it good? Ah, okay, no worries. But we can take all that unstructured, use our RAG agents in, in the context of something like a spreadsheet or some other workflow to be able to use that.

**[18:08](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1088s)** Finally, we can connect it with lots of other tools.

**[18:12](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1092s)** I'm gonna put this in there even though I know it's not gonna work. But just for all of you, we can show you, and I'm gonna show you at the end here today, how you can, for example, integrate the RAG agents with something like Claude with MCP.

**[18:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1106s)** So that way you can take advantage of the enterprise knowledge that you have in there.

**[18:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1112s)** All right. So with that, I'm gonna hand it back over to Nina, and let's get you started on your agents.

**[18:49](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1129s)** Looks like the Wi-Fi might be down again.

**[18:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1134s)** Um. Um, yeah, it looks like

**[19:20](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1160s)** the speaker Wi-Fi and my hotspot are not working, so we'll just continue with the notebook, and we'll talk through it, and then, uh, I guess, is anyone else's Wi-Fi working?

**[19:31](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1171s)** Raise your hand if you have Wi-Fi. Okay, well, you guys can follow along. [laughs]

**[19:37](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1177s)** You have the videos too, right?

**[19:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1178s)** Hmm?

**[19:39](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1179s)** You have the vi-

**[19:39](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1179s)** I do have-- Oh.

**[19:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1180s)** Yeah.

**[19:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1180s)** Oh, it's back up. Okay, cool. Um, so yeah, where we were in the notebook on the left here is, um, hopefully all of your, uh, data stores have loaded now.

**[19:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1194s)** Um, yes. So as-assuming you had Wi-Fi to upload them, uh, these are the ones I just loaded in the workshop earlier. And then in the notebook on the left, you can see, um, that you can access these files, uh, through the API just the same as you can through the GUI.

**[20:11](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1211s)** And then you can have the document metadata, like when it was created, the name, uh, the status of the ingestion. And now we're going to create our agent. Uh, so over here we have our system prompt.

**[20:23](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1223s)** Uh, this is kind of just our default system prompt that the agents are loaded with. And then you can run this next block of code here on the left to set up your agent.

**[20:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1233s)** You can change the name if you'd like. I called it [REDACTED:username]-AIE. And then in, on the right, in our GUI, if you click on Agents, uh, there it is.

**[20:42](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1242s)** There's my new agent right here that I just created. And, um, and then you can put in your question based on these documents. So, for example, um, one question that we can ask is, "What was NVIDIA's annual revenue by fiscal year twenty twenty-two to twenty twenty-five?"

**[21:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1261s)** And so, uh, what you'll notice here is we have our responses. What we were provided was quarterly data, so what the agent is doing is adding that up and then listing it here on the right and then noting that this is based on quarterly data.

**[21:17](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1277s)** And then you'll see these little numbers in a circle, the two and the one. So if you click on the two here, you'll actually see the image that this data came from.

**[21:27](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1287s)** Uh, and similarly, if you click on one, you'll see the other image. So interestingly, this came from two separate files that were unrelated in any way. They actually don't even have like a standard naming convention for these.

**[21:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1298s)** I pulled these from the NVIDIA financial reports website, and it knew to reference those documents, um, to pull that information across documents. And then you can do the same exact thing that we just did pro-- um, in the GUI programmatically.

**[21:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1313s)** So here in step four, we're running our query, uh, and we're getting the exact same response in the API. So this can make it easier to integrate it into your, um, into your application.

**[22:06](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1326s)** And so we can also here visualize which files were used to reference in the API. And so now we're printing, uh, the documents here. The Base64 encoding is getting returned with another API query.

**[22:21](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1341s)** Um, so just 'cause it's a more fun and visual [REDACTED:username], uh, we'll ask the next few questions via the GUI here. So, uh, NVIDIA used to be a gaming compute company.

**[22:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1353s)** So I'm gonna ask the chatbot, "When did NVIDIA's data center revenue overtake gaming revenue?" And so,

**[22:41](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1361s)** um, the crossover point was in Q1 fiscal year twenty-three, uh, with data center revenue at three point seven million and gaming revenue at three point six. And then here I can click on the one here.

**[22:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1375s)** So that's Q1 fiscal year twenty-three, and we can look at our slide here, and here it is. That's actually like the exact crossover point where, uh, data center revenue overtook gaming revenue.

**[23:09](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1389s)** Now we're gonna look at the spurious correlation files, uh, that we've also loaded. So for those of you unfamiliar, this is a website that, uh, basically data crawls and finds correlations between things that have no correlation.

**[23:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1405s)** So we're searching for what's the correlation between the distance, uh, between Neptune and the Sun and burglar-burglary rates in the US. That would be some extreme astrology there if that actually [laughs] determined burglary rates.

**[23:41](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1421s)** And so what you'll find is that our RAG system that's really, really focused on avoiding hallucinations, um, and really following the data that you've loaded, it will give you that correlation coefficient, which is very high, but then it will also share that context.

**[23:58](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1438s)** Um, so otherwi-elsewhere in the document, they talk about how they're doing data dredging and, um, that this is not really a valid statistical correlation. And so you can then also reference where in that document these claims were made, both the statistical correlation and the, uh-

**[24:18](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1458s)** And the, the caveats which are not loading, I think from Wi-Fi issues, but you can test this out in your own instance, uh, as well. Um, we have another fun one that was, uh, what's the correlation between global revenue generated by Unilever Group and Google searches for "lost my wallet"?

**[24:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1478s)** That's another spurious correlation that we loaded, and it will do the same thing. It will give you the actual answer, uh, and then note the caveats. And I'll note that if you run these same queries in ChatGPT here on the right, if you just ask the question without any files, not doing RAG, it will just start with

**[24:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1499s)** telling you there's no meaningful correlation. We know that's true, but think about if your own documents don't follow conventional wisdom or have some information that's not out there, it's going to argue with the information in your documents rather than presenting it, even though it may not be, um, may not actually be true in this case.

**[25:18](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1518s)** Uh, and then if you do a document upload and use the long context in ChatGPT, you will get that response of the actual correlation, but then it will just say it's a spurious correlation, and it won't really go into why.

**[25:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1533s)** So it's not really going to, um, you know, a simple system like this is not really going to hew to the facts that you've presented it with. Um,

**[25:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1543s)** and, uh, for a fun question, we just searched about, uh, global revenue from Unilever Group and Google searches for "lost my wallet." Does this imply that Unilever Group's revenue is derived from lost wallets?

**[25:58](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1558s)** And it will answer, "No, that's not true." Um, which we know. And then if we ask another query that relates two different documents that don't have any information shared between them, now we're looking up the correlation between the distance between Neptune and the Sun and global revenue generated by Unilever Group, and it will not answer that question.

**[26:18](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1578s)** It will just say it does not have that information. And so, you know, these are all, uh, pretty straightforward questions and answers, but, um, you set up with our default settings, but if you go to your agent and you click on Edit in the admin panel, there's actually a lot that you can change if, you know, for

**[26:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1598s)** example, that last question I asked, if there was data that supported it and it wasn't found or something, uh, you can check which data stores are linked, so you can link multiple data stores.

**[26:48](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1608s)** You can adjust the system prompt, and that is, uh, also something you can do via API that we'll go over briefly later. There are some settings on query understanding.

**[26:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1619s)** So we disabled multi-turn in our setup just to have everyone, uh, have the same consistent responses as they're trying it to make the workshop easier to follow. Um, you can set up query expansion or decomposition.

**[27:13](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1633s)** Uh, you can set some retrieval settings, settings for the re-ranker, settings for the filter, including the prompt, generation settings, and you can even set up a user experience where you have suggested queries for the user.

**[27:29](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1649s)** Um, and so, uh, going back to our notebook here,

**[27:35](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1655s)** um, what we have next in the notebook is going to be examples of code for some of the components. So these are the individual components that make up the full RAG system.

**[27:46](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1666s)** We won't run through this in the workshop. I'm just gonna sh- uh, share what we have here before Raj does a deeper dive into what these components can do.

**[27:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1674s)** So for each component, we've shared a link to, uh, a full-- a more complete notebook that lets you use more features of that component. We have our benchmarks, uh, that compare it to other solutions.

**[28:07](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1687s)** And then we have a little bit of example code that we'll run in the notebook, um, to try out these components alone. And you don't need to set up the-- You-- It's the same API key that we set up before, so everything will just run.

**[28:17](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1697s)** I will just say you want to, uh, let your file process before you display it. But in this example, uh, we're just printing the first page of the Attention Is All You Need paper.

**[28:27](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1707s)** We have our re-ranker, which is the world's first instruction following re-ranker, and that's also a standalone sub-component that you can use independently of the full platform. We have our generate model that is, uh, according to the FACTS Grounding benchmark, the most grounded language model in the world.

**[28:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1724s)** That's available as a standalone component, and here's some sample code for that. And then, uh, after Raj's deep dive on the platform and components, we'll go over the LMUnit, the natural language unit testing model available as an endpoint that we will use for our evaluation.

**[29:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1743s)** Uh, so yeah, back to Raj for the, uh, next portion of the workshop.

**[29:13](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1753s)** All right. Yep. All right. I just need this one.

**[29:21](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1761s)** All right. If anybody knows me, I love to kinda talk and get into the technical pieces and what's going on a little bit deeper. So this is useful for learning about contextual, but if you're even building your own RAG pipelines as well, all these components come into play, um, to start with.

**[29:36](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1776s)** Now, to start with, how many people have had issues with hallucinations in their RAG pipelines? Has this been... A few. Have people not have issues, not had issues? [chuckles]

**[29:49](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1789s)** Okay. Yeah. I think everybody, yeah, finds this.

**[29:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1792s)** Now, when we start thinking about hallucinations, there's a couple of ways we can think about how to prevent them. The first is making sure we retrieve clean information. If we don't do a great job at extraction, if we don't do a good job at retrieval, well, then we're not gonna give good information to that generator model.

**[30:11](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1811s)** It makes it-- The generator model will then put its own-- will try to answer it itself, leading to hallucinations. So that's one big piece.

**[30:20](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1820s)** The next is that language model itself, and we'll talk about that, is how we can ground that language model so it refers back to the context that it was given rather than substituting its own judgment.

**[30:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1832s)** And then I wanna talk about having some checks in place because even if you do that, you still want your end users to be able to trust the system.

**[30:39](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1839s)** So I'll talk about groundedness checks as well as, you've already seen it inside the platform, the bounding boxes for attribution as well.

**[30:49](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1849s)** So to start with, when you first build your first RAG project, right, you need to extract from some PDFs. You maybe have used, like, an open source PDF extraction tool.

**[30:58](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1858s)** Have folks used, like, open source extraction tools like that? pdfplumber, things like that? Not that many.

**[31:06](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1866s)** Have people been happy with them in terms of how they've worked for tables and charts?

**[31:13](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1873s)** Yeah. Uh, it's-- The, the document on the left is the easy one, right? That's what you show in the demos. But your folks are gonna show up with complex tables, multimodal, and that's when it gets much trickier because when you get to these types of documents, if you have a parsing error in that table and things get

**[31:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1892s)** shifted over, right, that's gonna cause problems that you can't fix later on, right? If your v-vision language model hallucinates and adds some other information in there when it's reading that multimodal chart, right, you're stuck with that, right?

**[31:45](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1905s)** Like, that's gonna lead to downstream problems. So making sure you have very good extraction is, like, top of the list when you get to complex documents.

**[31:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1915s)** And so this is, this is how I like to think about kind of what we're doing at Contextual right now. It's an evolving system. We update, like, every couple weeks.

**[32:04](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1924s)** The engineers probably don't exactly like how I've diagrammed it like this, but at least for me, the mental model works where, say you have a PDF document. The first thing we're gonna do is add some metadata around it, right?

**[32:17](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1937s)** Like, when was it created? What's the file name?

**[32:21](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1941s)** Once we have that, then you wanna do a layout analysis. Is this a document that's image only that we need to do an OCR for? Does it have images, maybe technical descriptions, multimodal charts, graphs that we need to add image captioning where we're gonna get a text description of those features?

**[32:42](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1962s)** If you have tables, we have a special table extraction mode that focuses on getting high quality results out of tables.

**[32:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1971s)** Now, beyond that, the structure of the document also carries meaningful information, right? What are the section headers? What are the different subsections in there? Using that information can make your, make your extraction go a lot better.

**[33:07](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=1987s)** Now, once we have that, we create a nice markdown kind of JSON version of that. I'll show you that in the platform here. But then for RAG use cases, we're gonna take those documents, and we're gonna chunk them down into smaller pieces to work with, right?

**[33:22](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2002s)** Because LMs, as much as the long context is growing, you can't take some of these large documents and chunk them in. And especially there's the overall compute cost of trying to use those long contexts fully.

**[33:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2013s)** So we create chunks. We use some of that metadata that we've created, inject that in, like knowing the hierarchical structure of that. Along the way, we set bounding boxes.

**[33:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2023s)** This is one reason when we do, uh, image captioning, for example, we don't wanna take the entire whole page and do that. We like to know where the images are, so we can do bounding box so the user knows when we say sales went up by, you know, ten, ten dollars, they know where on the page exactly

**[34:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2040s)** it was. So within the platform, and I know you can't get to it right now, we have what's-- the components you can see on the left side. Let me see if I can kinda...

**[34:14](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2054s)** Right there. All the individual parts of our platform you can work with individually, and we have a playground for that. So this is the parse piece here where you can just take a PDF document, decide how you want the extraction.

**[34:28](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2068s)** I just want text or, hey, I want the full works where I want image captioning as well, or I have long tables, I want the table extraction mode. And you can do that right inside the UI, see what the results look like.

**[34:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2080s)** Now, of course, right, we're developers. We also have an API, Python SDKs, JavaScript SDKs as well, so you can do this programmatically as well.

**[34:50](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2090s)** But that's the first step, getting that clean information.

**[34:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2095s)** Next, and this is again my, my diagram. The engineers would not be happy with this. Um, the query path.

**[35:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2102s)** So once you have that query, when your user's asking a question, what's the process that it goes through?

**[35:09](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2109s)** Uh, first, we have a translation module for folks that-- for when we need to do that. But the first big step here is the query reformulation. And so here, depending on if you're doing multi-turn, we need to take into account the p-previous conversations.

**[35:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2126s)** Query expansion. Maybe the types of users are doing lots of abbreviations inside your company. So we need to take that query, make it a little richer and fuller before we pass that in to get good results.

**[35:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2138s)** Or on the other hand, maybe your folks are putting in long, complex queries where what we want to do is take that query, break it up into smaller sub-queries, answer each of those.

**[35:49](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2149s)** So this is where you have the flexibility. You can turn these knobs on and off as you want, as Nina was showing you in the edit, to use those.

**[35:58](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2158s)** Now once you've gone through that process, that long query might-- that you have might break into three sub-queries. Each of those reformulated queries then passes through your semantic search and lexical search, so hybrid search, kind of classic best practices there.

**[36:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2175s)** And then we give you the option of using a, what we call a datastore filter, because maybe your query is asking what's the revenue of Apple computer and your datastore has Apple, Microsoft, Tesla, all those documents.

**[36:28](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2188s)** Well- If you already know they, they're interested in the Apple company, why not just filter out all the other documents so you don't have to worry about that? That's where that data store filter comes into play.

**[36:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2200s)** Now, typically for retriever, our, our defaults are something like a hundred chunks that will come back.

**[36:45](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2205s)** Retrieval's fast, you can do that. But then to get better accuracy, we like to use a re-ranker. And again, this is best practices around RAG. We've trained our own, the instruction following re-ranker, and that helps you go from that eighty and like the default is fifteen, but again, you can change it for your application and give you,

**[37:04](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2224s)** let's say, fifteen high-quality results that you can then pass all the way through to the end. We have another filter stage if you want to, for example, drop out some of those as well.

**[37:14](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2234s)** So this is-- all of these pieces are orchestrated with lots of different m- m- machine learning models like this. So this is where it's like a pain to build this for yourself, but we've built this like this.

**[37:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2246s)** Now, if I had the time, I'd go into all those pieces in depth, but I wanna highlight a couple of things. I like our re-ranker, I think is interesting, where you have the ability to provide it instructions.

**[37:37](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2257s)** So a common one might be, for example, if you're asking questions about Apple and you wanna get the most recent documents. So you can give it a prompt, and then when it re-ranks those, it's gonna look at the contents of the chunks and use that prompt to help re-rank it.

**[37:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2271s)** So lot of possibilities kind of with this, and we're kind of excited to have this piece there.

**[37:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2279s)** Now, the last step is generation. So we've retrieved back all of the query. Next, we're taking it to our grounded large language model. Again, the notion here is we want a large language model that's been specifically fine-tuned on to, to respect the knowledge that it's given, not give its own knowledge like that.

**[38:21](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2301s)** Besides that, we have the two pieces that I've talked about earlier, the groundedness and the attributions. You've already seen the attributions, and I'll talk a little bit more kind of about groundedness.

**[38:30](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2310s)** Now, the grounded language model, since we trained it ourselves, we got to kinda do some different things with it. So one thing we've done is the m-- language model will tell you the difference between facts and commentary.

**[38:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2323s)** So when you have some text, it will look at that answer and see, hey, this is the important facts in here. The rest is just other commentary. So this is where when you're working with this, if you want, I need a super grounded model, like I just want the facts in my RAG system.

**[38:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2339s)** I don't want any of the superfluous stuff. Like you can turn this setting on to eliminate the commentary and just focus on the facts, for example. So this is where kind of training our own gives us flexibility to do this kind of thing.

**[39:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2355s)** The second thing is, is the groundedness check we have. So the groundedness check works directly in our UI. You can also use this through the API, where for every response that comes back, what we do is we look s- sentence by sentence essentially and see, is the claim that's made it found in the documents that were given?

**[39:37](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2377s)** So here, if you look, you'll see the bottom sentence is in yellow.

**[39:41](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2381s)** And it's in yellow because the claim it's making is a totally BS claim that it just made up, right? It's not actually in the source documents. I literally prompted it to make up something.

**[39:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2393s)** And so here, we'll automatically in the UI highlight that's yellow. So if you have users that you're worried about, ugh, like they, they, they keep falling for these hallucinations, this is kind of a helper feature inside there.

**[40:05](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2405s)** And the, and the way it works is when we retrieve all the context, and again, you have access to all the chunks, all the things that are retrieved,

**[40:14](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2414s)** that answer's gonna be generated, but then we're gonna decompose that answer into specific claims. So we have a, a model that just does this decomposition and looks and sees, is this claim grounded back in that context or not?

**[40:29](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2429s)** So we can run this live at time, be able to get those groundedness scores, show you that with the response as well.

**[40:37](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2437s)** All right. Nina has got more on evaluation like that.

**[41:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2461s)** So for our last step of setting up our RAG agent, we will get to the evaluation step. So we're gonna use our LMUnit model for natural-language unit tests, which may be a little bit different from how you've been doing evaluation of your RAG system before.

**[41:18](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2478s)** So we have a fine-tuned model as a judge, and that has state-of-the-art performance on FLASK and BiGGen Bench. And the way that it works, as we'll get into in the notebook shortly, is that you'll put in, um, the prompt and get the model response as your RAG system would generate.

**[41:37](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2497s)** And then we're going to create unit tests for the prompt that will ask specific questions that you want tested about those responses. Then we're going to use the LMUnit model to evaluate these unit tests-

**[41:50](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2510s)** Every time, victory

**[41:50](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2510s)** ... and then we can look at those scores. So we'll be fully in the notebook now, and I have just given up on the Wi-Fi now. I'm just gonna go through what I ran earlier, so we can just look at the results.

**[42:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2522s)** Uh, if you had internet, you could run this all on your own. So, [clears throat]

**[42:08](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2528s)** um, in this section, we have, uh, we have commented out the code that we used to generate the dataset. So that has our set of questions about the dataset, uh, six questions.

**[42:23](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2543s)** And then this is the section that, uh-

**[42:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2546s)** That's some pictures of me when I'm up there. I hate that camera

**[42:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2546s)** ... will generate those results from those queries. So to save some trees, we just ran this ahead of time and saved it in our GitHub, so you could load it directly, um-

**[42:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2558s)** And, uh, that's, uh, at this file here, we have this eval input CSV. Um, and then that just has prompts and responses for six queries from that same agent that we set up earlier.

**[42:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2573s)** And the unit tests we're going to ask, uh, I thought these would be interesting ones for this, uh, for this document set and the queries. Does the response accurately extract specific numerical data from the documents?

**[43:09](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2589s)** Um, does the agent properly distinguish between correlation and causation? That could be useful if you have some sort of statistical analysis in your documents. Are multi-document comparisons performed correctly with accurate calculations?

**[43:24](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2604s)** Are potential limitations or uncertainties in the data clearly acknowledged? Are quantitative claims properly supported with specific evidence from the source documents? And does the response avoid unnecessary information?

**[43:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2620s)** We know that, uh, LLMs like to blab on and on in their response, so this is a good unit test, I think, overall. Uh, some of the other ones you can set based on your own documents if you wanna try this out later.

**[43:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2633s)** And so we just set up our unit tests here. Um, and then

**[44:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2640s)** the LMUnit model will score on a one to five scale, and it's been fine-tuned for this specific task. And so then the next block of code that you would run would be this, uh, response generation.

**[44:14](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2654s)** So we put in our query, what was NVIDIA's data center revenue in Q4 fiscal year twenty-five? And then you get your response, and that does have the, uh, the correct amount, the citation, but then it has a lot of other information.

**[44:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2672s)** And so the unit test we used was, does the response avoid unnecessary information? And the score was two point two out of five. So for example, if we wanted to-- if this was an important criteria for us, then we could later update the system prompt or change some of those other settings to specifically target this, um, the

**[44:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2691s)** results from this unit test. Of course, we don't wanna operate from an N of one, so, um, we're now testing this batch of six, which of course, again, is a small batch.

**[45:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2700s)** This was meant to run in, uh, real time if we had internet. [chuckles] Um, and this would just run through all of those six queries and all of those six unit tests to get the results.

**[45:14](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2714s)** Then this is the line here, um, run unit tests with progress. This, uh, will give you the results from those unit tests. And so here we can look at those results.

**[45:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2725s)** We can see the prompt response and, um, and then we can see the scores here for each of our six unit tests, and those are gonna be from one to five.

**[45:41](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2741s)** Um, and then we can also then map those long sentences to just a one-word category. So just accuracy, causation, synthesis, limitations, evidence, and relevance. You can set these as you'd like.

**[45:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2755s)** And we're gonna create polar plots that show us, uh, for example, for our second question, what is the coefficient between Neptune's distance from the Sun and US burglary rates?

**[46:06](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2766s)** We can see in the polar plot that, um, the causation was very well addressed by our model. The accuracy and limitations also scored high on the unit test, but the synthesis was not as highly scored, um, and these other factors were not as highly scored.

**[46:23](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2783s)** So we can look at all six, and, uh, we can kind of see some of these queries scored really well across all our unit tests. Others may point to areas to improve.

**[46:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2794s)** We linked earlier to the full LMUnit notebook where you can look at these categories and, uh, cluster them. So for a larger scale evaluation data set, you could actually, like, look for, um, for meaningful insight, insights from this unit test.

**[46:50](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2810s)** Um, and so, uh, your first homework, if you've made it this far, is to improve the agent based on the unit test results. And so one way that you could do that in the API would be, uh, here to update the system prompt.

**[47:05](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2825s)** So I have our original one, and you could, you know, change something here like, "Hey, keep the responses really brief. Only answer, um, uh, the direct question." And then you could run this line of code here to update the agent and, um, and yeah, that's our, that's our end-to-end pipeline.

**[47:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2846s)** And now for a bonus, Raj is going to show you how you can connect your agent to Claude Desktop via MCP. And for that, we have links to our GitHub here and the YouTube how-to if you wanna try this out yourself.

**[47:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2860s)** Um...

**[47:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2863s)** Okay. Yeah.

**[47:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2864s)** Yeah.

**[47:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2871s)** I'm dealing with the challenges of the Wi-Fi and working around that, so let's talk about this. Let's see if we can get this running.

**[48:04](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2884s)** So if we're lucky for all of you, I spend way too much time making videos, so I have a copy of the video integration that I wanna show. So we built a RAG agent.

**[48:12](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2892s)** You can ask questions, right? You wanna be able to use it. One of the most common ways of being able to use it, right, that was introduced, what, like six months ago here, um, at AI Engineer was MCP server.

**[48:24](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2904s)** So one of the things I like to do is kind of show people how I can connect the RAG agents that we built at Contextual, and you can use them inside of other MCP clients.

**[48:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2914s)** And so here's an example of using it inside of Claude Desktop, where now- When it has this particular topic, it's going out to the contextual RAG agent to be able to get the answer to do that.

**[48:47](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2927s)** So you can do this working inside of clients like Claude. You can also be able to do this, for example, if you're working with code, you wanna be able to do this in something like Cursor, that works as well.

**[49:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2940s)** So to do this, if you're like, "Hey, I wanna do this, I wanna be able to use this RAG agent everywhere else," to do that, we have a repo that's out there.

**[49:09](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2949s)** So the contextual MCP server, it's the, the link is in the notebook as well. So you can grab that. It's a neat-- It's a very basic MCP server. You could probably build your own, let us know, um, like that.

**[49:21](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2961s)** But the workflow is you clone that repo, and then inside that repo, there's a server.py file, and we're just using our contextual, um, our contextual APIs and just pointing to that.

**[49:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2974s)** So the important thing, of course, is that docstring that you kind of describe what your RAG agent is about because that's what your client, whether it's Claude or Cursor, is gonna be able to use that.

**[49:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2983s)** So to make this a little bit more--

**[49:48](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2988s)** Here's a copy, for example, inside of mine, where

**[49:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=2994s)** you can see in my local environment I have that MCP server locally hosted. This is what my server.py file looks like, where you can see I've got two different

**[50:06](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3006s)** ones set up, one for technical queries, one for financial queries, depending on who I [REDACTED:username] to, and it can have the client then pull into that piece there.

**[50:17](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3017s)** So that's the, the s- the server that's sitting in the middle. The next piece is configuring it with your client. And every client's a little bit different like that, but you just wanna be able to have that client point to where that server file is.

**[50:31](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3031s)** So if we look at, for example, in the case of Claude Desktop, which is not running now, but luckily, we can still do this.

**[50:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3040s)** And Claude Desktop has a developer piece where you can edit the config for where it should look for MCP servers. And if I click here, Edit Config, I can go see the file that it's there.

**[50:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3052s)** We can open that up. We're not gonna open it up in Cursor. But you get a sense, that's the config file that's gonna point towards where my server location is.

**[51:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3062s)** So again, if you're not sure about this, I have all the directions on the GitHub. There's an accompanying video as well. But it just allows you to use that RAG agent now in lots of other ways as well.

**[51:13](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3073s)** For example, if you're building your own deep research tool, you want to be able to do that, you can do that.

**[51:20](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3080s)** All right. We're gonna open it up for questions here in a couple of minutes. And again, if you're having any issues, raise your hand. We got a couple of people in the back that can help out.

**[51:30](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3090s)** So one question often is, is like, "What is this gonna cost me? Like, you give me the sales pitch, what is it gonna cost me?" Well, if you use our individual components, the parse, the re-rank, the generate and LMUnit, we've made that all consumption-based.

**[51:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3104s)** You pay by the token for those. So the pricing is up on the website. It's pretty straightforward like that. Um, when you signed up today, you started off with a twenty-five dollar credit, so you should be able to go start playing around with it as well.

**[51:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3119s)** So those are the individual components. We're also making our RAG platform consumption-based pricing as well. So the pricing will be based on the number of documents you ingest and how many queries you do.

**[52:13](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3133s)** So based on that, you'll be able to kind of calculate out, know what your workload is like that. Now, some-- We-- I work with some enterprise customers. For some sensitive places, they're like, "Hey, we really need a guarantee on latency or qu-- amount of queries per second like that."

**[52:28](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3148s)** This is where we can work with that team, do a provisioned throughput, so that way you have dedicated kind of hardware for your particular use case like that. But I think one of the great things that's gonna really open it up to developers is the consumption-based, because just like you're doing today, you're gonna be able to sign

**[52:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3164s)** up, pass documents through that, and just pay for what you use like that.

**[52:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3172s)** All right. So some final takeaways. I'm hoping that you got out of this that how you can treat RAG just as any other managed service. You don't have to go through, build out all those pipelines yourself like that.

**[53:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3183s)** You've got the code, you can get started now building this pipeline individually. Or if you just need parts of it, just the components, try them out as well. You, your re-ranker you're not happy with, give it a shot.

**[53:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3195s)** So go try out the app to do that. All of this stuff is documented over in docs. We have kind of full API docs over there. We also have a bunch of example notebooks showing, for example, integrations with things like Ragas as well, if you wanna use that for evaluation.

**[53:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3212s)** So those example notebooks will walk you through, "Hey, how do I improve an agent? W- How would I use all of these settings?" If you need other example notebooks, let us know.

**[53:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3220s)** Nina and I will work on that as well. So finally, fill out our survey, kinda share your feedback as well. We've got some nice kind of merch we can hand out to people who have good questions as well.

**[53:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3233s)** I think we got a little bit of time for that. How does that sound?

**[54:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3242s)** I've thrown this RAG platform at you. Are you all ready to sign up? Okay. Yeah.

**[54:08](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3248s)** Go a-- Go ahead.

**[54:10](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3250s)** When you found people using this platform, there's a whole-- there's an interesting feedback loop where people can set their eval with a prompt and then like-

**[54:19](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3259s)** Can you use the Q&A mic?

**[54:21](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3261s)** Is there a, is there a mic?

**[54:22](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3262s)** There's a Q&A mic, or I'll try to repeat back the question to the wider audience. So if you want my interpretation of the question or [laughs]

**[54:31](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3271s)** I can't massage it then.

**[54:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3273s)** Is that on?

**[54:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3273s)** Yes.

**[54:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3274s)** Yeah. Um, so there's a really interesting feedback you're defining here around you can- Define evals via prompt. You can see how they're doing. You can let people change the system prompt.

**[54:46](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3286s)** Do you find that your users of, like, the platform or the enterprise customers, like, who is it that's doing that? Is it, like, technical people, or is it the people that's using it day to day?

**[54:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3295s)** So one of the things, by putting it in the UI, what you have is you have some of the business users will try to mess around and play with it, and some pieces like a system prompt, like non-technical people have a sense of using ChatGPT and doing that.

**[55:08](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3308s)** But when you get to what's your-- my top K for my retrieval or using query reformulation, those business users are just gonna mess up, and their agents are gonna just kinda not stop-- work well like that.

**[55:19](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3319s)** So a lot of the settings there, as you get to the a-advanced hill climbing, because a lot of that stuff comes into, like I've built a good RAG agent, it's hitting eighty percent, but the business wants us to get to ninety percent.

**[55:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3332s)** Now I have to build the evaluation. Now I have to see where are my errors. Are they on the retrieval side? Are they on the generator side? And this is where having that developer perspective of understanding and being able to do that error analysis is important to figure out which of those settings to do it.

**[55:45](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3345s)** Because we give you a lot of settings, [chuckles] but you still have to have some sense of, like, which settings are appropriate to change for what outcomes like that.

**[55:56](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3356s)** Um, company I work for is relatively new to AI. We're loving what we're discovering, but, uh, it's also pretty overwhelming.

**[56:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3363s)** Mm-hmm.

**[56:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3363s)** Uh, the information you presented, uh, hints at some of the answers to, to our major questions, which are-- We have thousands of PDF documents. We have thousands of e-- uh, you know, Excel documents.

**[56:17](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3377s)** We have an MRP system with an SQL back-end. Do we need to be writing custom queries for this environment to consume? Um, I guess, does your environment have a checklist of the approach for different data types and how to package this information for your environment?

**[56:35](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3395s)** Yeah. I, I, I can repeat back the question like that. So, uh, so the question is, is, uh, g-- and I'll, and I'll paraphrase here. Getting into it, we have lots of documents.

**[56:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3403s)** We have Excel documents, PDF documents, structured data. Like, how am I gonna make sense of that and figure out what the best way to kind of use your platform is?

**[56:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3411s)** Is that fair?

**[56:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3412s)** Yeah.

**[56:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3413s)** Yes. And so this is where, as a startup, we have a couple of different levels. We have, we have the developer, go figure it out yourself. We've given you the buttons, the API commands to do that.

**[57:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3423s)** But this is where we've grown, and we have a dedicated team that we call customer machine learning engineers, that all they do is work with customers, and they do that process of, "Hey, let's walk you through building your evaluation datasets.

**[57:16](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3436s)** Let's help you kind of hill climb and improve that." So depending on what you need, we have a team that's just focused on helping customers through that process as well.

**[57:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3445s)** And in the meantime, Nina and I are trying to document it and make it more available for the rest of the users. But there is that gap of, like, there's a lot of knowledge to effectively use these systems to be able to do that.

**[57:38](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3458s)** Is that fair? Okay.

**[57:39](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3459s)** And it's a consulting fee or a startup package?

**[57:42](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3462s)** Yeah, talk to us. We, we can-- we got it. We'll find a way to take your money. [laughing] [laughing]

**[57:47](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3467s)** Maybe a little bit.

**[57:48](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3468s)** Uh, go ahead.

**[57:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3471s)** Hey, Rajiv. Um, um, we've built a few agents, and I'm very interested in exploring the RAG-only part of, like, what you described. Is there a way to integrate these into our agents that we're building in TypeScript, JavaScript?

**[58:09](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3489s)** A-absolutely. So each of the-- Okay, yes. I don't have to repeat. So each of the pieces here, we have kind of APIs. We have a j- we have a JavaScript SDK like that.

**[58:18](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3498s)** So if you just wanna use the components of this, this is where-- When the company first started about a year ago, if you'd asked to kinda do a [REDACTED:username], we would've sold you.

**[58:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3506s)** Like, "You have to buy the entire platform. You have to get the end-to-end." But we've realized, like, if we want to appeal to developers, that lots of times you've built stuff out that you just want some components of it.

**[58:36](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3516s)** So yes, w-we, we've kind of modularized that out. So if you just wanna use parts of it, you can, and integrate with others like that, so. And in fact, you know, most of our customers don't use, like, the UI that we've showed.

**[58:47](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3527s)** Most of them have other UIs that they're integrating their applications with like that, so.

**[58:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3534s)** Uh, in response, uh, in addition to the costing or pricing, um, how far can the twenty-five dollars go? Like, because we weren't able to test it right now. Like, how many documents can we, you know, experiment on it, you know, so-so-

**[59:07](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3547s)** So, uh, uh, the, the question is, like, how far will your twenty-five dollars go? Uh, I, I, I don't know exactly. [chuckles] I get unlimited use of it. Um, but try it out.

**[59:18](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3558s)** If, if you run into issues, let's let us know. We can, we can talk to sales. We can figure out something like that if, depending on what you're doing like that.

**[59:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3566s)** So don't let the twenty-five dollars be an issue. We want the-- We want you to use it. We wanna hear your feedback. If you need help, let-- we can talk to you and figure out something to do like that.

**[59:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3574s)** So, yes. Do people like the idea of a managed RAG service? Does this feel like something? Okay. Okay. Okay. Yes.

**[59:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3584s)** Well, to that point, uh, I guess I'm wondering how managed is it? So at my company, we build RAG applications for government and other clients who have really strict data sovereignty, data residency questions, uh, or requirements.

**[59:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3595s)** Mm-hmm.

**[59:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3595s)** So are you in either of the big clouds where I can decide to be in, like, a gov cloud or some other sovereign data service? Like, how much control do I have over where stuff lives?

**[1:00:10](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3610s)** Yeah. So, so again, we're early-stage startup. We're starting out. Right now, we have our own cloud, which doesn't help you like that. We have partnered with Snowflake, so we are on Snowflake if that can work for you.

**[1:00:21](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3621s)** We can also install in VPC, but right now we're limiting it to VPC. We're not doing kind of custom on-premises deployment just because that takes a lot of upfront work to be able to do like that.

**[1:00:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3634s)** Does that help?

**[1:00:35](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3635s)** Uh, yeah. Can you do VPC in, say, like AWS GovCloud or Azure's government solution?

**[1:00:41](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3641s)** We have not yet done, like, AWS in kind of GovCloud like that. Like, if you have a strong demand for that, let us know. We can, we can work and try to figure out something like that, but we haven't taken on that yet.

**[1:00:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3651s)** Okay. I'll come find you. Thanks.

**[1:00:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3652s)** Yeah. Thanks.

**[1:00:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3655s)** Hello.

**[1:00:56](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3656s)** Hi. [laughs]

**[1:01:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3660s)** Sorry.

**[1:01:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3660s)** I think-- Oh, yeah, go ahead. [laughs] I don't know.

**[1:01:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3662s)** Hi.

**[1:01:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3662s)** It's all right.

**[1:01:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3663s)** I was curious, you know, like, how does the performance of your RAG platform vary as the number of documents vary? For example, like, do you have s- uh, like, recommendations of best practices when you're working with millions of documents as compared to hundreds of documents?

**[1:01:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3675s)** What kind of, you know, configurations and knobs work better? Would be curious to learn.

**[1:01:19](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3679s)** Yeah. So I'm gonna give the hand-wavy answer of, we have customers like Qualcomm, for example, that have tens of thousands of docum-documents. Their documents have hundreds of pages in them, and we handle that fine.

**[1:01:31](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3691s)** All I know is that I have engineers, like Matthew in the back, that works the platform that makes sure it kind of scales up like that. So I would say go grab him if you have questions about scalability.

**[1:01:41](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3701s)** Right now, we've been able to kind of scale with our customers, um, along those lines like that, so...

**[1:01:49](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3709s)** Let me get-- take this, and then I'll come back over here.

**[1:01:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3711s)** Hey there. This is specifically about the LMUnit, um, tool.

**[1:01:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3714s)** Mm-hmm.

**[1:01:55](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3715s)** Um, how deterministic and repeatable are the re-- are the-- is the scoring from that?

**[1:02:03](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3723s)** I'm looking to see if they have... I f-- I mean, it's still a large language model, so I think there might be a little bit, but I think it, it's fairly good.

**[1:02:14](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3734s)** Is it-

**[1:02:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3735s)** It's, uh, it's, it's pretty repeatable. There was actually a paper released when this model was released, so there's a lot more details in there too. But, like, there was a lot of analysis done about the correlation with other trusted metrics and, you know, how, you know, running-- Sorry.

**[1:02:28](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3748s)** Run it-- running the LMUnit tests repeatedly, making, like... Um, we use kind of a random seed to make sure it's repeatable. So, like, all of our testing has suggested that, uh, it is repeatable.

**[1:02:42](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3762s)** Of course, like, you're-- if you're, like, altering the prompt, you're altering kind of the natural-language unit test, that can have, you know, unforeseen impacts on the results. But I think keeping the prompt consistent, it should be pretty consistent with different types of queries.

**[1:02:58](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3778s)** Awesome. Thank you.

**[1:02:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3779s)** Yeah. Check out the paper as, as Matthew said, that it goes into a lot of those pieces like that, so thanks.

**[1:03:07](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3787s)** Question here.

**[1:03:07](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3787s)** Yeah.

**[1:03:09](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3789s)** So is this already integrated with, uh, Microsoft Copilot and Azure? And the second question is, uh, are there any APIs that you guys are exposing it? Meaning if we are developing our own custom code, but we want to, you know, use your RAG, and what's approach?

**[1:03:28](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3808s)** So we have the API. So if you're developing your own custom solutions, you can easily integrate kind of what we have to do that. In terms of installing inside of kind of, um, Azure like that, that's one of those custom VPCs that we can support like that.

**[1:03:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3823s)** In terms of integrations with Copilot, I don't know if we've really done anything. Usually, like, people are like, "I'm sick of Copilot," and that's why they come to our RAG solution like that.

**[1:03:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3832s)** So again, we have the APIs though, so I don't know what the integrations would require for something like Copilot like that. Mm-hmm.

**[1:04:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3840s)** Thank you.

**[1:04:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3842s)** Hi. First of all, great presentation because I have used your product. And the other thing is, like, regarding RAG, I have a question, like, uh, you as a company, what are the challenges that you're facing in the RAG and where do you see RAG would go in future?

**[1:04:19](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3859s)** So what are the challenges we're facing in RAG?

**[1:04:22](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3862s)** Apart from hallucination, internet search, or things like that. Apart from that, what are the different challenges that you're facing?

**[1:04:29](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3869s)** Uh, Matthew, I might have you g- chime in on this too. I think

**[1:04:35](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3875s)** one of the big challenges right now is around the extraction, where we've spent a lot of time and energy, and there's still, I think, room for improvement when we're talking about working with complex tables along charts.

**[1:04:46](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3886s)** I think there's one there. I think scalability is always a piece like that because everybody wants to ingest more documents in a, in a faster amount of speed like that.

**[1:04:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3899s)** I think if you talk about doing generated, um-- working with structured data, I think that's a challenge for everybody in the industry when you're trying to do those queries of, like, text-to-SQL type queries like that.

**[1:05:10](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3910s)** So tho-those are some of the top ones on my list like that. D- do you have...?

**[1:05:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3915s)** Yeah, I, I agree. I think document understanding, like making sure that you are correctly understanding long, complex documents with hierarchy and interrelations between sections and really large tables and gnarly figures.

**[1:05:27](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3927s)** Like, I think that has been a consistent thing that we've been working on and seeing improvements on, but there's definitely still room to grow there. Um, I think another kind of broader change in the RAG space that our research team is very focused on, and it hasn't directly translated into our product yet, but it's kind of coming

**[1:05:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3944s)** soon, is, um, moving away from the more, like, static RAG pipelines that Raj, like, beautifully described in his presentation, toward kind of a fully dynamic flow with, you know, model routers, uh, at certain kind of inflection points, deciding which tools to use, how many times to retrieve, you know, w- how to alter the retrieval config in order

**[1:06:04](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3964s)** to correctly answer the query. So I, I think those sorts of, like, dynamic workflows will greatly increase what you can answer with any RAG platform. Um, almost like deep research for RAG, uh, is one way to think about it, and I think that's something that our research team is working very hard on and will be, like, coming

**[1:06:23](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3983s)** into our platform in the near-ish future.

**[1:06:27](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3987s)** Great. Thanks.

**[1:06:29](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3989s)** Come back in six months. [laughs]

**[1:06:32](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3992s)** Last one.

**[1:06:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=3993s)** Uh, do you have plans for a public-facing, like a web search feature, particularly one that could be configured on a company's domain?

**[1:06:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4004s)** So are what you-- Are you looking for kind of a general, "I need to be able to search the internet," because, like, there's Tavily, Firecrawl, places like that, or...?

**[1:06:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4012s)** It's more that, uh, companies that have public-facing websites where it makes sense to, instead of running RAG on

**[1:06:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4019s)** Your, like, CMS database, you're actually just-

**[1:07:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4021s)** Yeah

**[1:07:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4022s)** ... yeah.

**[1:07:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4022s)** You, you wanna run it on that live. And so, John, I might pull you in here because I think one of the things John's worked with quite a bit.

**[1:07:08](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4028s)** Because a lot of what that requires is the integrations to be able to pull from that webs, from those sources as well. And so I know, John, you've done some of those things for customers with Firecrawl and pieces.

**[1:07:18](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4038s)** Yeah. Sorry, what was the question for me again?

**[1:07:20](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4040s)** About ingesting customer websites-

**[1:07:22](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4042s)** Oh

**[1:07:22](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4042s)** ... and being able to use that in RAG.

**[1:07:24](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4044s)** Oh, yeah. So, um, there's a lot of, like, uh, ways that you can scrape for websites or, like, directly you're like, um, kind of set up, like, an ETL pipeline with, like, pulling the records from the APIs or just pulling the unstructured data from, like, a data cloud, um, or blob storage, and then kind of just setting

**[1:07:39](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4059s)** up, like, an ingestion queue, which is what we do on our side for larger customers. Um, or basically any customer that needs, like, a kickstart for lots of data coming in.

**[1:07:48](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4068s)** Um, some customers are, like, super happy to write their own scripts or, like, their own kind of functions or daily cron jobs to update, uh, documents. But we're also working on, like, a managed solution on our side so that you can just give us your credentials and then on our front end, and then we'll just start pulling

**[1:08:02](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4082s)** and syncing all the data on our back end. But that's, like, something coming on the roadmap in, like, two to three months.

**[1:08:09](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4089s)** And so please, if there's pieces like that you see that you want us, let us know because we like to kind of push the product team to kind of make that stuff happen.

**[1:08:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4095s)** So. Yeah. All right.

**[1:08:19](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4099s)** Yeah. Hi. Uh, hi. Uh, how do you deal with, uh, frequently updated content and, uh, uh, document-level permissions if not everybody can see specific documents?

**[1:08:30](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4110s)** Y- yes. So those are both tricky things. One of the things we'll do for frequently, um, frequently updated documents is we have a continuous ingestion pipeline. John, if you can talk to in the back, can talk to you more about that piece as well.

**[1:08:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4124s)** So that's one piece for the frequently updated. For-- The other piece is the harder one, entitlements. How do you deal with all the permissions, right? Like you're indexing HR RAG stuff next to customer support stuff.

**[1:08:57](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4137s)** How do you make sure that the person doesn't look up the salaries of anybody else like that? So this is where within our platform, one of the things we're adding is an entitlements layer like that.

**[1:09:07](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4147s)** Because as we've talked to lots of customers, they're like, "This is nice when you do it over our customer support. But inside of a real enterprise, we have governance, we have permissions.

**[1:09:16](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4156s)** We have to be able to respect that when we do these types of searches." And so we're adding an entitlements layer on top of ours to be able to handle that.

**[1:09:24](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4164s)** So yeah, that's an important piece.

**[1:09:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4166s)** Hi. Uh, so my question is regarding, uh, in last six months, uh, what are some of the major breakthroughs in, uh, RAG area? If you can-

**[1:09:35](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4175s)** Ooh, what are the major breakthroughs in the last six months in the RAG area? Um,

**[1:09:40](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4180s)** uh, so I think, uh, the re-rankers continue to get better. I think that's, that's an easy place, um, where we've seen that. I mean, I think part of it is just every piece of that has steadily been getting better.

**[1:09:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4192s)** I think one of the biggest changes you've seen in the last six months, year, is the rise of the vision language models and how strong they are at being able to handle kind of images like that.

**[1:10:01](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4201s)** That's, that's off the top of my head. I see Matthew's busy talking to somebody else, otherwise I'd have him weigh in as well. Does that help? Yes.

**[1:10:10](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4210s)** Um, does the contextual parser module can replace like DocLink or GSP invoice parsers and things like this? And if, if it does, does it have the ability to parse QR codes and barcodes and extract their metadata to kind of read that data as well?

**[1:10:29](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4229s)** Yes. So I think one of the things is there's a lot of different types of documents out there in terms of document types, and there's a lot of different solutions.

**[1:10:36](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4236s)** So I don't-- We're not gonna be able to handle every type of thing perfectly like that, that I think there's gonna be lots of pieces. But this is where we've made those APIs, so you can try that out, um, o- on those piece.

**[1:10:46](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4246s)** Like we haven't specifically focused on, for example, that type of document. We do have the image captioning, so maybe it would pick them up, maybe it wouldn't like that.

**[1:10:54](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4254s)** So but the idea here is to go in that same space where there's a lot of these other companies doing this parsing thing and making sure that we have a module that you can just stick in and replace and kind of use with ours like that.

**[1:11:06](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4266s)** So. Yes.

**[1:11:09](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4269s)** How do you deal with, uh, domain-specific language?

**[1:11:13](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4273s)** That's a good question. How do you deal with domain-specific language? And, and this can get a little tricky. And we've seen it, for example, when we're working with technical companies that have very specific words that they use inside there.

**[1:11:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4285s)** Where on one hand you can do things like changing system prompts a little bit, um, for the retriever part. But sometimes what we've done with some of those customers is fine-tune that grounded language model that's closer to their vocabulary and how they speak, and that's been one technique we've used.

**[1:11:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4303s)** Now, and this is where at one point in the platform we had that available to end developers, but fine-tuning models can get a little complex for using for RAG.

**[1:11:51](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4311s)** So we've kind of put that away now, and that's more for kind of our service-oriented customers that work with our customer machine learning engineers. But that's one thing we've done to, if that knowledge is out there and you need to get that into your grounded language model, is to do a kind of a fine-tuning process step.

**[1:12:07](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4327s)** Go ahead. Oh, I don't know where the mic is. We're making them run. [laughs]

**[1:12:13](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4333s)** Getting their steps in today.

**[1:12:16](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4336s)** Hey. Um, so how about HIPAA regulations like, uh, PHI data-

**[1:12:22](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4342s)** Yeah

**[1:12:23](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4343s)** ... like this kind of stuff? Like how you deal with that? Should we hash it before go to the platform or the LLM can, can understand and, and deal with that?

**[1:12:34](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4354s)** So there's two aspects to that. One is we just got HIPAA certified, and people are gonna think I'm paying the audience members out there, [laughing] um, like that. The second is, is well, what do you do in extraction?

**[1:12:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4364s)** Like maybe I have PHI data, I want you to automatically mask or filter that. So this is one thing that we've been talking with the product team about whether to include that capability for during that parsing piece, um, to automatically kind of flag and identify that, that behavior.

**[1:12:59](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4379s)** Right now, we don't kind of have that in the product. But again, like if that's something you need or want, let us know. It's not that hard to kind of build on.

**[1:13:06](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4386s)** But you can also do that as a supplement to the parsing and have a second job that runs and looks for that PII information. Does that help? Good

**[1:13:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4395s)** Uh, I know garbage in, garbage out, but if we have a document with, say, two different numbers on a particular, like, statistic or fact, how does your RAG deal with that?

**[1:13:26](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4406s)** Or how would it answer a question?

**[1:13:28](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4408s)** Yeah. So what, what happens in that case is often the retrieval's gonna bring both of those pieces of information over to the grounded language model, and it's gonna be up to the language model to use its reasoning ability to try to r-reason out the two differences.

**[1:13:44](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4424s)** So sometimes if one is, for example, if it's obvious that one is n-not, like, uh, let's, let's, let's say it's the size of a mosquito and one of the answers is 100 feet and the other is, right, like, three millimeters, the ra- the language model's gonna know, like, one of these is junk and, and to ignore it.

**[1:14:00](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4440s)** But if they're both close and reasonable, yes, that, and that can get you in trouble, um, with, with those pieces like that. So I assume this is a pain that you're having now. [laughs]

**[1:14:11](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4451s)** Yeah. We have lots of, like, not updated Excel sheets, and so we're just trying to, we're just trying to see how we can organize that. Um, because a lot of my job right now is just telling people information that should be in a document, but it's not updated. [laughs]

**[1:14:27](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4467s)** So, so one thing that can help with that is taking advantage of metadata and using as much rich information about those documents, so when at retrieval time, it can help it kind of figure out, like,, "Hey, these are the two differences, and this is why I should prioritize this answer over another answer."

**[1:14:43](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4483s)** Like, maybe this is the most recent or this was written by the authoritative person, like that. Like, that's, like, one, one thing that we kind of recommend for those use cases like that.

**[1:14:52](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4492s)** Thank you.

**[1:14:53](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4493s)** So. All right. Okay. Well, thank you all for staying. I've loved the kind of the questions like this. Please use the application. Give us feedback on how you're finding that as well.

**[1:15:04](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4504s)** Good, bad, negative, ha-happy to take that all like that. So thank you again for kinda spending your morning with us like that. Anything else we have, Nina? Or are we good?

**[1:15:13](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4513s)** Oh, you've got the mic off. [laughs] Oh.

**[1:15:15](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4515s)** I think I still have my mic.

**[1:15:16](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4516s)** Oh.

**[1:15:17](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4517s)** Uh, yeah, I've been going around distributing swag to folks that have asked questions. Sorry if I missed some of you that were farther away. I have one more pair of socks.

**[1:15:25](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4525s)** Anyone wants them? [laughs]

**[1:15:27](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4527s)** The guy in the back wants the socks. [laughs] [laughs]

**[1:15:30](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4530s)** All right.

**[1:15:31](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4531s)** Yeah.

**[1:15:33](https://www.youtube.com/watch?v=lArgRvBV3tQ&t=4533s)** All right. Thank you all. We'll be hanging around for a little while if you have that, so. [outro music]
