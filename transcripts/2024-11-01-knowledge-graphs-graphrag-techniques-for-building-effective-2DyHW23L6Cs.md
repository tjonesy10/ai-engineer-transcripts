---
title: "Knowledge Graphs & GraphRAG: Techniques for Building Effective GenAI Applications: Zach Blumenthal"
video_id: "2DyHW23L6Cs"
url: "https://www.youtube.com/watch?v=2DyHW23L6Cs"
upload_date: "2024-11-01"
date_precision: "exact"
duration: "1:39:52"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 16579
---

# Knowledge Graphs & GraphRAG: Techniques for Building Effective GenAI Applications: Zach Blumenthal

[Watch on YouTube](https://www.youtube.com/watch?v=2DyHW23L6Cs) · uploaded 2024-11-01 · 1:39:52 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/2DyHW23L6Cs-knowledge-graphs-graphrag-techniques-building))

## Transcript

**[00:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=0s)** [upbeat music] So thank you everyone. We have a, a very full room today.

**[00:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=19s)** Um, so we'll get started with the repo here in a second. There is a QR code here, and then in a couple other slides that all link to the same place.

**[00:26](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=26s)** We'll be using a, uh, Python notebook. Um, and we'll be doing GraphRAG with some real data using [REDACTED:username]. So it'll be myself, um, I'm Zach, and then we have, uh, Andreas or ABK in the back who will be helping.

**[00:40](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=40s)** And then we have Michael Hunger, um, somewhere else in the room who can help, um, answer questions.

**[00:48](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=48s)** And Tomasz.

**[00:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=49s)** Um, and-

**[00:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=49s)** Tomasz

**[00:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=49s)** ... and Tomasz as well. Hello, Tomasz, um, back there in the beige who can help answer questions as well as we go through. Um, so, um, this is an interactive secti- session.

**[01:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=60s)** We have only two hours, so we're asking to save the big questions to the end. But basically, we'll be hopping back and forth between the slides, um, and then between hands-on work inside of a notebook.

**[01:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=70s)** Um, so if you do get stuck with anything, raise your hand. Um, we'll come over and try to help you through, and try to stick to our schedule as well with around 10 to 15 minutes, um, per each section, and there's about five sections for us to walk through.

**[01:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=83s)** So before we start, there's two things we want to do if you haven't done them already. The first thing is we wanna create a blank [REDACTED:username] Graph Data Science Sandbox.

**[01:35](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=95s)** This is gonna be at sandbox.[REDACTED:username].com. So basically what you're gonna do, if I go ahead and click this link, um, you might have to create an account really quickly on this page.

**[01:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=106s)** Um, and then you're gonna click For Data Science here, and then it's gonna be this, if you can see, um, this blank graph data science thing here. So you're gonna click on that blank sandbox graph data science, um, and then you're...

**[02:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=121s)** that'll create an instance for you. Um, and it should come up with a username and password that you're gonna use inside of the notebook. So this will be the database that we'll use throughout the course.

**[02:12](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=132s)** Um, the next thing that you're going to do is go to the notebook. Um, so the notebook is going to be in this link. Um, and also, by the way, this QR code.

**[02:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=141s)** So I'll go back to that in just a second if you missed it. Um, but before that, I just wanna show you this GitHub repository, um, and it's GenAI Workshop is the notebook.

**[02:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=151s)** So what you're gonna wanna do is you're gonna wanna go to this notebook, and then you're gonna wanna click Open in Colab. Um, this will require a Google account.

**[02:40](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=160s)** If you don't have a Google account, um, you can use VS Code or you can run it locally. That's fine. Um, but then when you go in, if you are using Google Colab, um, the Internet's a little bit slow, so it might take a while, um, for it to load here.

**[02:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=175s)** Um, hopefully once everyone's get settled, it will go a little bit faster. Um, but basically what will happen is you just wanna go to the top menu, um, and you're basically gonna go, like, File, um, and you're gonna Save a Copy in Drive, um, just so that you have the ability to edit it.

**[03:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=193s)** Um, so you go File, and then you say Save a Copy in Drive, and then it will create another copy for you.

**[03:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=201s)** So I'm gonna go back to the slide, and I'll, um, give everyone, um, a little while to get that all set up. Um, actually, too, while we're waiting on that-

**[03:33](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=213s)** 15 people can still sit in the front if you don't want to stand in the back. So feel free.

**[03:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=217s)** Yes. Um, it might be a good idea for you to start running the notebook cells, so, um, especially the first cell, the pip install, um, just 'cause that might take a little while.

**[03:50](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=230s)** Um, if... When you just start, that might... It's probably the longest running cell in the whole notebook. It's just loading all the requirements for today. Um, so to say again, create your sandbox, uh, blank sandbox at, um, blank sandbox, uh, GDS, graph data science, and then you're going to open that notebook, create a copy of it or

**[04:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=253s)** have it locally, and then start running that, uh, pip install, uh, cell right here.

**[04:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=261s)** Um, so what happens... I, I did the blank sandbox instead of the blank, uh,

**[04:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=268s)** data science sandbox. I did the blank sandbox instead of the blank data science sandbox.

**[04:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=277s)** That one will maybe work, but what I'd recommend doing is just terminating that instance. So if you go to the, um... If you go to the screen, once it's there, just, uh, press Terminate.

**[04:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=289s)** There's, like, a garbage can icon.

**[04:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=291s)** Oh.

**[04:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=291s)** And then go and create a graph, uh, data science sandbox.

**[04:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=295s)** Okay. Thank you.

**[04:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=295s)** Yeah, blank. It's blank sandbox-graph data science is the one we want.

**[05:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=301s)** Thank you.

**[05:02](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=302s)** So the main difference is actually that the graph data science sandbox has a little bit more of memory. So as you're doing some more involved operations, it's just faster to complete.

**[05:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=311s)** So the, the-

**[05:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=313s)** Yes

**[05:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=313s)** ... regular blank one should still work, but it will take longer. So the graph data science one will just be faster. So it runs with a little bit more memory.

**[05:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=320s)** Yes. It, it says blank, so it's-

**[05:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=323s)** Yeah, I know. It's... We need to work on that. It's a little bit tricky.

**[05:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=328s)** It's

**[05:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=328s)** All righty. So, um, I'll leave this here. Is there... Can I get a show of hands of how many people have the notebook set up?

**[05:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=339s)** Okay. So we're pretty good. Um, is there, is there anyone who still needs to stay on this QR code?

**[05:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=349s)** No.

**[05:50](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=350s)** No? Okay. We'll go ahead and move on Um, so I'm gonna do, like, my general spiel that I normally do. I think for a lot of us, this is gonna be review.

**[05:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=359s)** Um, we're gonna be talking a lot about retrieval-augmented generation today. Um, and for those who are, you know, unfamiliar, right, retrieval-augmented generation is just when you have this step in the middle when you're communicating with a large language model, where instead of sort of like in a ChatGPT-like way, where you're just sending a, a question and getting

**[06:18](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=378s)** a response back, um, you're going to have that, uh, LLM application go and pull relevant data through some query, um, that it can then use to reduce hallucinations, provide more domain-specific context, um, enable better traceability, et cetera.

**[06:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=394s)** And when we talk about graph-powered retrieval-augmented generation, and we'll use the word GraphRAG kind of throughout this course, um, is we're talking about the combination of three things that we're gonna look at today.

**[06:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=406s)** So that's gonna be vector search, which I'm sure a lot of you are already fairly, fairly familiar with; knowledge graph traversals, which is gonna be traversing over structured data in addition to the vector search; and then we're gonna do some cool things with graph data science.

**[07:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=420s)** So we're actually gonna create a new type of embedding, a graph embedding, and we're gonna use that, that vector to do some very interesting things for recommendations with structured data.

**[07:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=431s)** Um, and today, so, um, everyone does chatbots, which chatbots are wonderful. I wanted to do something a little bit different today. Um, so we're actually gonna do an example of using a large language model to construct an email, um, sort of like a recommendation, recommendation type of email.

**[07:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=449s)** Um, and this is going to be for clothing. So imagine, um, someone's looking for something like a halter neck top, right? How do you choose what to buy? Well, you need a list of things that are available in your online store.

**[07:42](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=462s)** You need to match that specifically for that specific customer, right? Which different customers might have different preferences. Um, and then you might wanna have other recommendations to pair with that item, like maybe a pair of pants, um, or, or a hat or other accessories and things of that nature.

**[07:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=479s)** Um, and so what we're gonna do today is sort of build an AI fashion assistant, so to speak, to help scale this. Um, so we're gonna use real-world data from a Kaggle competition from H&M, um, and we're gonna do some search and retrieval.

**[08:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=494s)** We're gonna add some context for personalization, a small recommendation engine, and we're gonna wrap that into sort of an LLM chain inside of LangChain to show you how to generate that response.

**[08:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=504s)** Um, and the idea behind this, right, is again, we're combining sort of this knowledge graph, which provides this context and this enrichment with the large language model, giving that reasoning and that creativity and sort of the-- We're giving some liberty to the large language model to kind of take what's in the knowledge graph based on the customer's

**[08:42](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=522s)** purchase behavior and other textual data and vectors, um, and, and kind of say, "Use your creativity to put something together for this customer," basically. Um, and while we're doing sort of a fashion recommendation thing here, this same process could work for different types of support agents, um, or, or a lot of different types of internal search and

**[09:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=541s)** customer experience use cases. Um, and this is what we're gonna build today. Um-

**[09:08](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=548s)** Will you be sharing the deck? What's that? Will you be sharing the deck? Deck is in the GitHub repo. I need to-- It's not the most-- It's not exactly the one that I have here, but I'll, I'll update it tonight.

**[09:18](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=558s)** The PDF? PDF. The workshop slides. PD-- A p- Workshop slides. The, the PDF of the workshop slides is in the repo. Yep. Yep, yep.

**[09:26](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=566s)** Um, so this is what we're gonna build today. It's a little Gradio app, um, where basically we're gonna enter in some customer information, their ID, a time of year, um, and some of the things they're interested in, and we're gonna generate an email that provides, uh, various recommendations to that customer.

**[09:43](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=583s)** Um, so imagine you're trying to create targeted marketing content or whatever it may be. This is sort of an example of how to do that. Um, and these are the specific technologies we'll be using.

**[09:53](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=593s)** Um, so we're gonna use OpenAI for the language model. We could, of course, substitute that out, um, with Vertex AI or Gemini or, or whatever we wanted to there.

**[10:02](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=602s)** Um, we have LangChain that we're using to orchestrate everything, so that's gonna be creating the vector stores and also the large language model chain. Um, we're using Colab, obviously, and then Gradio just to kind of show you an example of a very simple UI that you can put on top of that, um, just for demonstration purposes.

**[10:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=621s)** Um, and this is gonna be how we're splitting the course up. Um, so basically, there's this journey that we're gonna follow. We're gonna start with building our graph. That's gonna be built inside of that sandbox instance that you just made.

**[10:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=634s)** Um, after that, we're going to be showing you how to do some very simple vector search. Then we're going to, um, explore how to integrate knowledge graph traversal patterns into that to better personalize the retrieval data, so not just based on, um, sort of text similarity, but also on, um, similarity based on co-purchasing behavior.

**[10:56](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=656s)** Um, and then when we get to recommendations, we're actually gonna use an unsupervised machine learning model to generate graph embeddings. Um, and we're going to use, um, k-nearest neighbor there to locate other recommendations that we can make inside of the graph.

**[11:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=669s)** And then we're gonna put that all together inside of, um, an LLM chain to show you how you can use that to create a better, more curated response with the language model.

**[11:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=680s)** All righty, so that was a lot. Um, I'll go ahead and get started with graph building.

**[11:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=687s)** Um, again, the way this will work is I'll spend a little bit of time in slides just talking about what we're gonna do. Then we're gonna hop over to the notebook, and we-- we're gonna run through those cells.

**[11:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=698s)** You, you might already be running through those cells, um, 'cause I know a lot of us, we, um-- It's gonna be pretty easy to just sort of click through.

**[11:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=706s)** Um, there's not actual-- a lot of hands-on coding you need to do, um, but we're gonna walk through that anyway. So- Um, this is the data model that we're gonna use.

**[11:56](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=716s)** A reminder, right, that we're working inside of a graph database, um, which means that everything that we're working with is natively represented as nodes and relationships inside of a graph.

**[12:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=726s)** So we have these entities. Um, we have customers and articles and then products. So basically, what this graph is telling us is, um, a sample of customers that exists, um, different purchases that they made of articles of clothing.

**[12:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=740s)** So think of these like the halter tops, the jeans, the boots, you know, all the accessories. A variant of, um... So an article is a variant of a product in the sense that you can have a certain style of jeans, but they can be, you know, have different color patterns, different sizes, et cetera.

**[12:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=757s)** So the product is sort of like the product, and then the article is like the variant of that product. Um, we also have, um, each department that the article is sold in.

**[12:48](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=768s)** Um, we're not gonna use that department node very much, though, um, in this specific workshop.

**[12:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=775s)** Um, and of course, all of these things can have, um, properties associated with them. So we have, for example, the customer ID to uniquely identify a customer. For articles, we have product, uh, we have color and different, uh, design patterns.

**[13:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=789s)** And then for the product, we have sort of the description of the product, the garment group that is in, the type of the product, and the name of the product, et cetera.

**[13:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=799s)** Um, so again, um, I think we've, we've all done this step hopefully by now. Uh, so I will go ahead and, um,

**[13:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=809s)** enter into our notebook. So hopefully everyone can see this. Um, this was the first cell that we wanted to run before just 'cause it takes a while. If you haven't run the, uh, first cell for pip install, please go ahead and do that now.

**[13:45](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=825s)** Once you've run that, um, go ahead and just kinda keep going down here, run the, um, import. Um, this just gets us all the libraries we need. And now here's the part where we're going to have to, um, inject some things here.

**[13:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=839s)** So when you made that sandbox instance-- I'll actually go to my-- I have to log out and go to a different account here.

**[14:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=850s)** Um, you should get connection details. So if I go and I just click this and I go to connection details. So please don't use mine so that we're not fighting on the same database. [laughing]

**[14:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=867s)** Um, but copy, copy the Bolt URL here, um, and you're gonna go back into your, uh, workshop code, and you're gonna put that here for your [REDACTED:username] URI. It's gonna be that Bolt connection.

**[14:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=879s)** The password as well is gonna be, um, is gonna be this one right here, the password. And then you're gonna keep the username as [REDACTED:username], so you don't have to change either of these two.

**[14:52](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=892s)** We're gonna keep the LLM as GPT-4o. Um, and then for the OpenAI key, um, if you have your own, please, please do use that. If you don't, um, if you click on this link, uh, it'll take you to a workshop key that we'll keep live for a little bit that you can use, um, to run through the

**[15:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=911s)** workshop. And so basically you're just gonna copy it in, kind of like I've done here, um, and you're gonna give that a run. And then this next cell is just if you wanted to do it the proper way and have a separate environments file, um, which you can skip, or you can do that if you want, um,

**[15:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=927s)** uh, but that, uh, is not necessary. So once you've run that, we get down to the knowledge graph building section, and we've already talked about the graph we're gonna import.

**[15:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=937s)** And basically what you're going to do is you're gonna connect to [REDACTED:username]. Um, so this is our graph data science client. We have multiple different drivers and, um, different wrappers around those drivers to connect to the database.

**[15:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=951s)** I'm using graph data science for this just to simplify things. It's, um, basically you're just gonna hand it the URI, the username, and the password, um, and that'll get you connected.

**[16:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=960s)** And there's some warnings there that we're gonna get rid of. Um, and then if you can run this cell successfully right after it, this GDS debug, um, that means you're connected and you're good to go.

**[16:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=971s)** So you're connected to a blank database. Once that is run, um, there's one cell here that I have for pretty much loading ninety percent of the data. So you're gonna go ahead and run this.

**[16:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=985s)** Um, what this is doing is I've gone ahead and there's another notebook inside of this repository that's prepared these CSVs. So there's, uh, five CSVs here. Um, there's department, product, article, uh, customer, and transaction.

**[16:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1001s)** Um, and so most of these are self-explanatory. The department is the department node. The product is the product node. Article is the article node, et cetera. Customer the, uh, the customer node.

**[16:50](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1010s)** And then transactions are all the purchase transactions between customers and articles. Um, so the-- If you were to dig into this clo-- code, and because we only have two hours, I mean, we can spend all our time talking about this, but I decided, uh, not to so we can, we can get to more of the vector stuff.

**[17:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1025s)** Um, this is gonna create uniqueness constraints, which are gonna be useful for querying later, um, in [REDACTED:username], so it's just, uh, a general best practice. Um, and then if I go, there's basically two functions here, one for loading the nodes and the next for the relationships.

**[17:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1041s)** Um, if you were doing this sort of in a non-automated setting, um, this is kind of what the Cypher looks like. So just like, um...

**[17:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1054s)** So just like in SQL how you, or for RDBMS, you have SQL for graphs, um, and for [REDACTED:username] specifically, you have Cypher. So what this code is doing that I have above is basically for loading the different nodes.

**[17:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1067s)** It's generating this Cypher. So you see it says, "Use this Cypher query, unwind merge set." So That's the actual code behind the scenes, right? The Cypher code that's being run to load this data.

**[17:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1078s)** Um, so if you are interested in how to load more data into [REDACTED:username], you can take a look at that. Um, and we have other GraphAcademy resources as well if, if you wanted to dig into that piece, um, in more detail around just how to model data and how to load data into a graph.

**[18:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1095s)** Um, and then we'll stop there, and I think we're at fifteen minutes now, so we can probably do, um, I'd say five to ten minutes, and we can wait for people to catch up.

**[18:32](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1112s)** As a quick show of hands, how many people have made it through the loading?

**[18:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1117s)** Awesome. Okay. That's really good. Um, and then Michael and Tomasz- [background chatter]

**[19:02](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1142s)** Oh, so do you have-- Yeah, if you go to this tab here, it should-- So instead of this, um...

**[19:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1155s)** Yeah. So it should-- Let's see. Actually, so do you-- You've got the credentials as well. Yeah. Okay. So instead of, uh, single sign-on, there's username, password. Just add the password over there.

**[19:32](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1172s)** It says we're leaving in- So this is like the built-in Cypher query kind of thing. As soon as it connects.

**[19:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1187s)** So one thing it's gonna do is if you click on this database icon here,

**[19:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1194s)** it should end up looking for... It looks like it might be blank still, or it's just slow to load. Okay. So end up updating. So for every node that has a label, it'll show the labels that exist, the relationship types, obviously the properties.

**[20:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1211s)** If you click on any of those, actually, if you go to the top, click on anything, it'll basically run a query. This is a Cypher match query, so it'll match for records that have a label article, and it'll return twenty-five nodes.

**[20:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1224s)** Yeah. Yeah. Cool. [background chatter]

**[22:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1369s)** Do you

**[23:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1391s)** have Josh Michael in here?

**[23:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1400s)** Josh? [background chatter]

**[24:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1460s)** Does anybody else need some help that I can tell Tomasz to help with? [laughs]

**[24:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1479s)** Everyone's good? So there, there might still be some people having network connectivity issues. We've seen a couple different variations on that. We'll try to help figure those out and get that sorted.

**[24:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1491s)** Um, I think we can maybe- Okay. Yep. Awesome. Slides have been- Um. We just-

**[25:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1501s)** Can you try to unplug and re-plug it?

**[25:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1510s)** Oh, it's crowd sh... It's the stupid- Okay.

**[25:17](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1517s)** What?

**[25:17](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1517s)** By the way, I have to say, you're all pretty good for such a big room, everyone being on top of things. I'm really impressed, so well done, everyone.

**[25:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1524s)** It's the software they installed on the... Yes. Fun, uh, security software on my laptops preventing me from connecting USB devices. So hopefully it's there. If it disappears again, let me know.

**[25:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1538s)** Um, one thing that I wanted to point out, someone had a good question about, uh, what we were loading. Um, so there is, uh, there's a couple things that we do kind of at the end of this block.

**[25:48](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1548s)** One of them is I'm gonna create a fake sort of dummy URL, um, 'cause it wasn't included in the data, so we'll use that to help. The LLM will basically provide a link to the product, which won't be a real link, but you can imagine substituting a real link into the database, so we're just creating a new

**[26:02](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1562s)** URL property for that. And then this thing here is creating-- It's basically taking other properties that were in the database, so when we looked at the product, um, and we'll see what these fields actually look like in a second.

**[26:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1574s)** But, um, there's a product name, a type, a group, its description, all this stuff, and this statement here is just creating a new text property to kind of squish all of that together in one place.

**[26:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1585s)** And we're gonna use that, um, for our upcoming vector search. So we're gonna index that. So that's why we're creating this one text property. Um, so just wanted to mention that really quickly before we move on to our next section.

**[26:42](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1602s)** Um, so now we're gonna, we're gonna start talking about vector search, and we're gonna do some initial, uh, search and retrieval. So when we think about what embeddings are, and I'm assuming a lot of people in this room are already, uh, quite familiar, right?

**[26:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1617s)** But an embedding is basically a type of data compression that takes some messy data like text, images, or audio, and it puts it into a compact format that's machine learning friendly, right?

**[27:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1629s)** Um, and so these are gonna be most often numeric vectors or arrays with hundreds or thousands of elements. Um, and they preserve information such that similar items have proportionately similar embedding vectors.

**[27:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1641s)** And this similarity is gonna be measured mathematically using something like cosine or Euclidean or ex- et cetera. Um, and another thing that I wanna mention is we will, and maybe I'll save it a little bit for the end, but just like you can, um, embed audio, text, and videos, uh, you can also embed graph structures.

**[27:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1658s)** Um, and so when you have co-purchase relationships in a graph or you're trying to do entity linking in a graph or anything like that, that can become very valuable for then using downstream, um, in vector search.

**[27:50](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1670s)** Um.

**[27:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1671s)** Are you gonna come to the model statements then?

**[27:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1674s)** Yes. Yep, we will walk through that. Um, so similarity, um, for something like a text embedding is referring to semantic similarity, so the meaning behind a text sequence. For a graph embedding, right, similarity can mean similar in position or structure inside of a graph, and that can have semantic meaning too.

**[28:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1693s)** Um, and right now what we'll be using vector search for is just on text embeddings, and later when we get to recommendations is when we're gonna use graph embeddings and specifically node embeddings, um, that we're gonna use there inside a vector search.

**[28:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1708s)** Um, so talking a little bit about just what's inside of [REDACTED:username]. So [REDACTED:username] has multiple indices, um, and you can use these in combination, um, with each other. So we have things like range indices, which is just a general, um, kind of index that can do, um, you know, range comparisons and equality comparisons on numbers and dates

**[28:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1727s)** and things like that. Um, point indices, which are geospatial or I guess point space indices, right? Um, text indices and full text indices. So we have a full text index, um, that's backed by Lucene, for example, that is tokenization and analyzers.

**[29:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1743s)** Um, and today what we're gonna be focusing on primarily, um, are vector indices. And our vector index uses, um, HNSW, hierarchical navigable small world. Yes. There we go. For approximate nearest neighbor search.

**[29:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1759s)** Um, and so a lot of this might be review for the folks in this room, um, right? But the idea behind this is that if we have some product, some text about a product, um, and let's say a, a search prompt on the right here, um, for a halter neck top, we can start to identify things that

**[29:36](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1776s)** might be more similar to that, um, using that embedding vector, right? And sort of the, the semantic similarity inside of that space.

**[29:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1786s)** Um, and right, and that can-- that semantic similarity can be measured by either in Euclidean distance, right, or cosine distance. Um, and like I said before, we're using HNSW, um, to perform approximate nearest neighbor search, or we will be here in just a second

**[30:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1803s)** Um, so we're gonna start, um... You know what, let me just go ahead and jump into the notebooks. I think it'll be easier, um, to do live. So, uh-

**[30:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1813s)** May I ask a question before you-

**[30:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1814s)** Yep

**[30:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1815s)** ... For those who are not familiar with [REDACTED:username], how to visualize a node from... We, we have created something, but how to-

**[30:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1824s)** Yes. So, um, right when we're done with the vector indexing, um, I will go into Browser, which is one of our tools for visualization, um, and we can take a look at that.

**[30:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1834s)** But basically, um, if you go into, uh, this page here, I can go to Open, um, and then it, it will take me basically into the Browser tool. This is gonna take a while because of the internet lag, um, and we can visualize in there.

**[30:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1849s)** Um, if you're, if you're willing to bear with me, um, in creating a vector index first, 'cause I wanna just go over that very quickly, um, and then we can go into the visualization portion.

**[31:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1860s)** Um, but yes, we will very soon be, uh, visualizing the data. Um, what I wanted to do first, though, was just kind of get it, um, get our index set up and just show you how to do some searching.

**[31:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1874s)** Um, so basically what we're gonna do with our data, we're specifically gonna match the product node. So if you remember, we have that, um, product node which is a variant of an article.

**[31:26](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1886s)** Um, and the way that this is going to work,

**[31:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1890s)** um, you can call embedding models externally too, uh, but what we're gonna do here is, uh, basically match the product where it has a detailed description. So basically, some of these products don't have complete information, so we're just gonna take the ones that have complete information.

**[31:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1904s)** Um, and then all this thing is doing is it's using this code, genai.vector.encodeBatch, um, to, on the server side, create embeddings and then set that embedding property on a property called text embedding.

**[32:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1920s)** Um, we're using OpenAI for this. There's a few other models that we can use here, um, or a few other API providers rather. Um, by default, this is using text embedding, um, ADA or A-D-A.

**[32:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1933s)** Um, but you could also use Vertex AI here, um, as well as Azure OpenAI or, um, [paper rustles] AWS Bedrock. And then you can also just generate your own embeddet- embeddings externally, um, and ingest them for any other type of model.

**[32:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1949s)** So if you go ahead and give this a run, it will start creating your embeddings.

**[32:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1954s)** Um, and then the cell after that is gonna create your vector index. So this isn't creating an, an index. All this is doing is basically populating in batch a text embedding property.

**[32:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1966s)** Um, and then after you create that, this cell down here, if you run that, is going to create your, um, your vector index. We're gonna set it ahead of time to use cosine as a similarity function.

**[33:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1980s)** Um, and then you're just, this next call is just to wait for it to come online since once you set it, it just takes a little bit of while for it to index all the data and become available for querying.

**[33:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1993s)** Yes.

**[33:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=1994s)** Can you, can you just clarify the difference between generating the embedding, which is the semantic representation [coughs] of the text, right, versus creating the vector index, like what's the-

**[33:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2004s)** Right. So when you're, when you're doing the, uh, embedding generation, all you're doing is you're taking this text field that I talked about earlier, you're sending it to OpenAI to say, "Hey, embed this."

**[33:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2018s)** You take that back, and then you set that as a property. So all this cell is doing is basically making these, uh, vector array properties inside of the node.

**[33:48](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2028s)** And then the vector index actually sets the index to make that searchable.

**[34:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2041s)** Um, once you've, once you've gotten that done, we can do a couple examples of search. Um, and again, this is, this is sort of just using Cypher here, and you can do this externally as well.

**[34:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2053s)** Um, but in this cell I'm taking a search prompt that is very simple, just denim jeans, um, and then I'm passing it to this function, which is running Cypher.

**[34:22](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2062s)** All this is doing actually is just encoding. So basically, it's just creating the query vector, right? So if I were to just encode denim jeans, this is the query vector that that creates.

**[34:35](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2075s)** Um, and then if you take that query and you go to the next, uh, cell here, what this will do is it will do that same encoding. So this is the first part of the query that we just ran, which just creates a query vector.

**[34:48](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2088s)** Um, and then inside of Cypher, I say call db.index.vector.queryNodes, um, and I say hit this index that we just created, give me the top 10 with that query vector, and yield the node as, um, product and the score, um, and then give me some fields like the product text and the product code, et

**[35:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2106s)** cetera. And so when you run that, it should hopefully give you some results that look something like this, and this is returning different products. So you see all of these are, uh, denim jeans or denim products, um, or they should at least be jeans and/or denim, right?

**[35:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2121s)** I think all jeans are technically denim. Maybe not. Um, but you see here we have the product descriptions, um, and the product text that it brought back, so you can see all the descriptions, and that's basic vector search inside of [REDACTED:username].

**[35:40](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2140s)** Should we let you know if we have a problem with something?

**[35:42](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2142s)** Um, yeah.

**[35:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2144s)** Sure.

**[35:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2147s)** So unknown property warning.

**[35:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2151s)** Oops.

**[35:53](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2153s)** We're still seeing it for one specific page.

**[35:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2159s)** Hmm. Oops.

**[36:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2163s)** I, I have a question.

**[36:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2164s)** Yes.

**[36:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2165s)** Do you, do you build the HNSW on every, uh-

**[36:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2170s)** Do we build it on every node? Well, we build the index, and then every node has a property, so it's built on top of all those properties, right?

**[36:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2180s)** One HNSW for the entire graph.

**[36:22](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2182s)** Um, maybe I don't understand. It's one index.

**[36:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2185s)** Well, HNSW is its own graph, right?

**[36:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2188s)** Yes.

**[36:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2189s)** It's a different algorithm.

**[36:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2189s)** Yeah, this-- So our graph representation is not the HNSW graph representation.

**[36:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2194s)** Right. So I'm just trying to understand the scale. You put an HNSW, and now we're talking graph to graph. HNSW its own graph for every node in your graph or is it, or is it one HNSW for the entire [door shutting] graph?

**[36:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2209s)** Wouldn't it be one HNSW for every index?

**[36:53](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2213s)** Yeah. It seems.

**[36:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2214s)** Yeah.

**[36:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2214s)** I'm not familiar with what-- Are you talking about a Lucene index?

**[36:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2218s)** We are using a Lucene index on the back end. Yeah.

**[37:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2220s)** Okay, okay.

**[37:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2221s)** Yeah, this is a Lucene implementation.

**[37:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2223s)** Yeah. Okay.

**[37:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2225s)** Other questions?

**[37:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2229s)** Yes.

**[37:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2231s)** If I already have embeddings, would it be easier to just, like, load them?

**[37:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2235s)** Yeah, if you do, I have, um-

**[37:18](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2238s)** If they match the size of the index.

**[37:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2241s)** Yes. Well, yes. If you, if you already have embedding... So I commented this out. Um, I haven't run this block for a while. But basically, you've-- this is just showing you how you can create, like, you know, use OpenAI embeddings here.

**[37:36](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2256s)** Um, I'm using LangChain in particular. But this is a workflow where you have embeddings external, right, and then you can import them into [REDACTED:username]. Um.

**[37:45](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2265s)** And, uh, thank you. Same question for a vector database. You have a-- another system where I have vector database. It would be easy to call the vector database to get an answer?

**[37:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2275s)** Or does the vector database need to be instanced, like, in the application?

**[38:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2281s)** Um, so there's multiple different ways to do it. Um, if you have your vector index inside of [REDACTED:username], that can make certain things more efficient. Um, but there's certain situations for scale where using something like LangChain or another orchestration framework, for example, um, you, you can query your vector data inside of your chosen vector database and then

**[38:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2301s)** do your graph traversal stuff in [REDACTED:username], right? [door shutting]

**[38:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2307s)** Yes.

**[38:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2309s)** Um, why do I need a graph database if I'm using vector search?

**[38:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2314s)** We're gonna get to that in a second.

**[38:36](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2316s)** What was his question? Do we know?

**[38:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2319s)** It's why do you need a graph database if you're, um, if you're already using vector search? And so what we're gonna explore today is there's a couple different things.

**[38:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2327s)** One of them is using structured data or data that's been structured inside the graph to better sort of personalize or make the responses more relevant for a large language model, um, for search.

**[38:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2337s)** And then we're also gonna do some things with graph embeddings, which is a different type of embedding that we can create, um, inside of this database.

**[39:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2344s)** I have a follow-up. Is there a possibility to do the-

**[39:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2350s)** Okay. Let's go fast

**[39:12](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2352s)** ... getting the cosine similarity or the distance where you pre-compute the distance and the distance vector, not doing it like right then so that you can have the same queries and things really fast.

**[39:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2363s)** Yes, we do that here. There's an example of that. We'll do KNN, and we'll show you how to draw relationships for that. Yes.

**[39:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2370s)** I was gonna ask just a question or just to follow up that. Since it's structured data, what would be the advantage of using [REDACTED:username] over something else?

**[39:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2379s)** Um, well, so it's a good question, and we should, we should definitely have a longer conversation afterward. But the advanta-- There's a few different advantages. Um, we have, um, index-free adjacency, and we have very performant, like, multi-hop patterns.

**[39:52](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2392s)** So you'll see some of the patterns in here are very complicated, and it's easier to do inside of a graph. First, for just writing the code to do it, but then also the performance on it will be better.

**[40:02](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2402s)** Um, and so there's-- and there's a very flexible schema, so it's very robust in terms of being able to change and pivot things around very quickly. Yep.

**[40:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2411s)** I have one more. With the HNSW, do you scalar quantization?

**[40:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2415s)** Not yet. Um, not yet. All righty. So I'm gonna, I'm gonna move on a little bit here. Um, this next part of the vector search portion, I'm gonna just integrate LangChain into the mix.

**[40:35](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2435s)** Um, so basically, the reason I'm gonna start using LangChain here is because when we get to the LLM portion, it'll just be a natural fit where we'll create a chain for this.

**[40:45](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2445s)** Um, but all we're doing here is we're gonna create a vector store using [REDACTED:username] vector. So this is part of the, um, LangChain vector stores. Um, again, instantiate, um, an OpenAI embedding model.

**[40:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2459s)** We're just gonna use the default with fifteen thirty-six as the default size. And then you see we can create a LangChain vector store from index, um, with that embedding model and our same credentials and the index name that we created earlier.

**[41:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2474s)** Um, and when we do that, basically what this will allow us to do, uh, is start running from our search prompt, which is denim jeans. We're gonna be able to run the results through, um, this vector store here.

**[41:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2485s)** So this is what we're gonna be using throughout the rest of the notebook. Um, instead of just using our Cypher, our query language directly, um, we're gonna be using LangChain, which gets this done under the hood for us.

**[41:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2497s)** Um, so that's that, and you can see it brings back the different documents with the product descriptions and the representative URL and all the metadata. Um, and if you want it to be in a pretty data frame so it's easier to see, um, you can run that to kind of get the-- to get the view we had

**[41:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2514s)** before, and this should match what we were doing earlier.

**[41:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2519s)** Um, and of course, you can try yourself with your own prompt. Um, so if you were to type in

**[42:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2526s)** something else here, you can see it'll bring back, right, a result that's relevant to that. So I typed in oversized sweaters, and it will bring back, um, different oversized sweaters.

**[42:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2544s)** All righty. So, um, how many people were able to get through the vector search section, if you just raise your hands? Okay. Good. Very fast class. Okay. Anyone having trouble, struggling, need help?

**[42:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2561s)** One person over there. All righty.

**[43:17](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2597s)** Can I, can I ask one more question?

**[43:18](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2598s)** Yep.

**[43:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2599s)** So, like, if you're using Lucene, how do you determine how many Lucene indices do you need?

**[43:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2607s)** Do you pre-compute that on your side because the user has to figure that out? Because each HNSW can only take up around 50 gigs.

**[43:35](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2615s)** So right now you... I might not fully understand your question. Um, when you cr- you basically instantiate an index for one or a set of properties that can be on a node or it can be on a relationship, right?

**[43:48](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2628s)** So if I make one index to cover, you know, the property of text, that's one index. I can create another index to cover, like, a product description or another name or something, right, if I wanted to.

**[43:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2638s)** Um, but that's-- there's nothing that would, you know... So it would be like it's one index at a time, right? Does that, is that getting towards you or is that totally off?

**[44:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2646s)** Let's say we have, like, billions of documents. I'm gonna vectorize the hell out of them. I'm gonna create an index. So you create... You di- you said you're using Lucene, right?

**[44:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2654s)** Right.

**[44:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2655s)** So Lucene is HNSW compatible, so each Lucene index takes 15 gigs of data. What do you do on your s- I'm just curious, what do you do on your side so it doesn't puke?

**[44:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2665s)** Because after 15 gigs, it's, there's diminishing returns.

**[44:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2667s)** Right.

**[44:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2667s)** Are you, like, automatically auto-sharding it? Like, what are you doing to make sure-

**[44:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2671s)** There are, there are ways to, uh, federate the database. Like, you could, you could create different shards based off of metadata values. Um, but we're... That's stuff that we're, like, currently building on and experimenting with.

**[44:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2686s)** Um, and for very, very large, like, if you, if you truly had, like, tens of billions of documents, um, you can also integrate with your vector store of choice, right?

**[44:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2695s)** And then just basically you substitute out the vector retrieval call, um, with- for that vector database, and then you can use [REDACTED:username] for doing a lot of the graph traversals.

**[45:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2704s)** But it's one of those things where we're continually improving. So, um, we're coming out with new features to handle that sort of stuff.

**[45:18](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2718s)** All righty. So let's start with semantic search with graph patterns. Um, so this is going to be, um, basically building on top of vector search where we start to work with structured data.

**[45:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2731s)** So when we think about [REDACTED:username] and semantic search, there's sort of multiple layers. Uh, so the first part is vector similarity search, which we just went over, which is just finding relevant documents.

**[45:42](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2742s)** Um, after that, there's graph pattern matching, which is basically saying, "Hey, can I find entities associated to these documents and the sort of patterns in that connected data?" Um, and then we have the more data science and machine learning part on top of it, where we can improve search relevance and do other things by running graph algorithms

**[46:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2761s)** like embeddings, right? Um, so when we think about semantic search patterns with graph, um, there's connections that we have, um, based on purchase behavior. So basically given that you have one person who purchases relatively the same things as another person in this graph, you can start to make inferences about what they might want to purchase next, right?

**[46:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2781s)** So this is sort of like if you've ever dealt with collaborative filtering or sort of those types of patterns, this is a very common recommendation pattern that we can do with structured data.

**[46:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2791s)** Um, and when we go back to the graph, we'll start exploring the dataset now in a little bit more detail with visualizations. So

**[46:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2801s)** what I want you to do, and I don't have these calls saved, but I'll go ahead and copy them over. Um,

**[46:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2811s)** basically you're gonna go back to your browsing window, um, and you're gonna open your, uh, blank instance. So I'm gonna click Open.

**[47:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2824s)** And hopefully that'll work, and if not, I might actually start, uh,

**[47:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2829s)** hotspotting myself. Yeah, that part failed for at least some of us. Yeah.

**[47:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2845s)** It took me, like, a minute to refresh.

**[47:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2848s)** Yeah. Me.

**[47:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2867s)** All

**[48:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2893s)** righty. Hotspot. Yeah, I'm hotspotting. All right. All right. Thanks. Turn on the Wi-Fi. I'm on the-- I think I'm on the Wi-Fi.

**[48:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2903s)** All righty. So basically what I did is I just entered into something called Browser from our sandbox. So again, you just go here, or I guess I'm, I'm back to this window now.

**[48:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2914s)** You go here, and you press Open, and then you can either do the SSO sign-on, or you can use your username and password. And so once I'm here, I'm gonna copy.

**[48:42](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2922s)** If you go back to the notebook, you can copy these calls. This is just Cypher that you can put in to help visualize, uh, the data that we've ingested.

**[48:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2931s)** So this will give me my schema, right? Um, you won't have this relationship yet, but what you should have is these four nodes, um, which,

**[49:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2940s)** let me get rid of this window, um, will give you an idea of your data model. That should reflect what we have in that picture inside of the notebook.

**[49:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2947s)** We have our articles, our products, our departments, um, and our customers. [coughs]

**[49:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2953s)** Excuse me. Um, and then if we go back to our notebook, I'm gonna pull a sample of that data just so you can see the graph. So this Cypher statement here, um, is just saying, "Hey, get me all the products, match all of the articles that are variants of those products, um, and then all the customers that

**[49:33](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2973s)** purchased those articles." And I'm just gonna return all of that, and I'm gonna limit it to results.

**[49:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2979s)** Um, and so if I do that, what's gonna happen, and again, the Wi-Fi is, is kind of hurting me right now,

**[49:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2986s)** um, I'll get this pretty graph. So this is a sample of the data that we loaded. So customers are in orange, articles are in blue, and products are in red.

**[49:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=2995s)** So what you'll start to see, right, is we have these customers. Some of them make multiple purchases. So here's a customer making multiple purchases.

**[50:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3005s)** Make that a little bit bigger so you can see. When I go to purchase, it should have a transaction date, a price, all that sort of stuff. Here's my customer with the customer ID and some metadata about the customer, and then here's my article, and my article is a variant of a product.

**[50:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3021s)** So what we've done so far, um, is if you go down here, we've created, right, this text field for every product. Um, that's what the text description looks like.

**[50:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3030s)** And then we've created this text embedding. This is our OpenAI embedding that we have here. And if we zoom out, the graph structure that I was talking about before in slides, we start to see that.

**[50:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3041s)** So you start to see that you have these customers that are co-purchasing things, right, at different times. And so we can start leveraging that graph structure, and we can use that graph structure to start informing our search and our LLM how to return better responses.

**[50:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3055s)** So for example, um, what I'm gonna do is I'm gonna feed it a specific customer ID. So all this does is it basically caches this parameter for this specific customer ID so I can, um, use that in later query calls.

**[51:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3069s)** So I'm gonna go ahead and put that in.

**[51:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3074s)** And then I am going to, uh, take this query here, and basically what this query is just gonna do is tell me the history of this specific customer, their purchase history.

**[51:26](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3086s)** So I'm gonna go back here, and I'm gonna say, "Hey, get me the customer with that ID, and then get me all the things that they purchased, and then all of the product categories that those were in, basically, and just return some metadata about that."

**[51:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3099s)** So I'm gonna go ahead and give that a run, and it will tell me this person purchased the specific product names right here, um, the product type that they belong to, et cetera, um, and the description of those products.

**[51:52](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3112s)** Um, and then the cool part about graph, um, is I can basically start taking, uh, I can pull the latest purchase history, and then I can start making recommendations off of that latest purchase history.

**[52:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3123s)** So there's lots of more complicated and fancy ways to do this, um, but the basic idea here, right, is that if I go with, um, this, I can pull the latest purchases.

**[52:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3133s)** So similar to what we did before, just say, "Hey, take this customer, get everything they purchased, get sort of the max date as the latest purchases," and then I'm gonna do this long query here.

**[52:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3144s)** And basically what this long match statement is saying is say, "Hey, take this customer, take their latest purchases," right? "Look at other customers that purchased the same thing, and then look at what they purchased," right?

**[52:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3159s)** That's what it's saying. So it's like, right, if ABK, if I buy the same things as ABK does, I can say, right, which, okay, thumbs up, right? Okay, and then I can basically say, "Well, um, for me, look at what ABK has purchased and a few other people that have similar purchasing behaviors, and is there anything there

**[52:56](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3176s)** that I haven't bought yet?" That's basically what this query is doing. So when you run this query, um, what you'll see is you'll start to get these different sweaters and everything, and this will change for every customer.

**[53:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3187s)** And so the idea here is that this structured data that can feed us this, this, these, you see here how they have these common purchase scores. This is basically scoring the amount of times that you had, um, that you had common purchases between, uh, customers and then, like, sort of the next thing that they buy.

**[53:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3204s)** So for example, um, eight other, there's been eight other common purchases between people that have bought this and between something that this particular customer has bought. And so these top, um...

**[53:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3217s)** Go ahead.

**[53:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3218s)** Uh, you can imagine this as your peer group, right? So the people that are like you, that, that buy the same stuff or are interested in the same stuff, so that's your peer group.

**[53:45](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3225s)** And you just look what, what else has your peer group bought that you haven't bought yet, right? So that's kind of what is behind that-

**[53:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3231s)** Yes, exactly

**[53:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3231s)** ... as collaborative filtering.

**[53:52](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3232s)** And these are the top ranked things in the peer group. So this specific sweater, this T-shirt.

**[53:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3238s)** Can you just say slowly again what, what the, what the common purchase score means in plain language?

**[54:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3244s)** Yep.

**[54:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3245s)** Thanks.

**[54:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3245s)** Um, and let me look at it again just to make sure I have it right here. Um, so we're basically counting the number of paths between the number of co-purchase paths.

**[54:18](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3258s)** So basically, this customer, when we go out and look at what other people have bought in that peer group, basically, how many times has that item been bought in that peer group?

**[54:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3267s)** Does that make sense? Yes.

**[54:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3271s)** It says high score means lots of people who bought it.

**[54:35](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3275s)** Yes, exactly.

**[54:36](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3276s)** Thank you.

**[54:36](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3276s)** Yep. Is that clear for everyone?

**[54:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3281s)** How does it-- Sorry, how does it know it's a peer group?

**[54:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3284s)** Peer group being that it's sort of the local graph structure. So what I'm doing, right, is I'm basically, um...

**[54:53](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3293s)** If I look at, if I look at this graph-

**[54:56](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3296s)** Yeah

**[54:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3297s)** ... I'm basically going, like, I'm starting at a specific customer, then I'm looking at the article, and then I'm looking at everyone that bought this, and then I'm going out one more hop, right, to see everything they bought.

**[55:08](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3308s)** And then I'm gonna count up how many times those purchases appear, and the more purchases there are, the more likely it is, right, that that individual customer, um, is likely to like that product just based on the common purchase behaviors in the graph.

**[55:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3321s)** Does that make sense?

**[55:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3323s)** Yeah. Uh, so in this case then, the customer that you were just pointing at, um,

**[55:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3330s)** the-- Well, yeah, before you scrolled away.

**[55:32](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3332s)** Oh, sorry.

**[55:33](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3333s)** I'm just-- I wanna make sure I understand the graph. So you picked that one random customer, and you said you go one hop away from...

**[55:42](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3342s)** Uh, so yeah, so assuming that person, then the, that blue product, um, I guess, so that's the one they bought, and then the one to your left, I suppose, uh, that would...

**[55:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3354s)** Or I guess right, whatever. The next, the, the closest blue dot, that's another product.

**[55:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3359s)** Yep.

**[55:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3359s)** Because there are links between, uh... Oh my goodness.

**[56:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3363s)** Yes. There's lots of products, right? So it's basically going, bought this, this person bought that, and then for all of... See, and there's a lot of interconnected relationships too.

**[56:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3373s)** And then it, and then, yes, for all of that, and then go out one more purchase relationship. Um, so you're basically going out and then you're saying, "Okay, how many times do these other blue nodes show up?"

**[56:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3384s)** Right?

**[56:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3385s)** Okay.

**[56:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3385s)** Um, and the more that they show up inside of that graph, the more shared purchasing behavior you have.

**[56:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3391s)** Yeah, yeah.

**[56:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3391s)** Yeah. So it's basically just counting that, um-

**[56:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3394s)** And you could write the query to go out further if you wanted to.

**[56:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3397s)** You could.

**[56:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3397s)** You could build on this.

**[56:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3398s)** Yeah.

**[56:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3398s)** And w- and part of the machine learning piece, it does that, um, automatically, so, but yes.

**[56:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3406s)** Can I ask a question about time window? So [clears throat] for example, here you are considering, like, you know, the person, no matter if it's one month or one year, that's one transaction.

**[56:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3417s)** Versus if I'm considering window, right? One month win-- versus one year versus one week, is there a way, like, you know, to-

**[57:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3425s)** Yeah

**[57:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3425s)** ... make this even?

**[57:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3426s)** Yeah. So you notice, um... Let me get out of this view.

**[57:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3430s)** Um, if I go up to, uh, the query that I just made here, and maybe I went through this a little bit too fast. Um, but you should see,

**[57:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3440s)** um, in here I'm saying I'm just going on max date. But you could filter the date to say, like, uh, t_dat, which is the purchase date variable. You could say, "Do that for only the last week or only the last two weeks," or whatever filter was relevant for that.

**[57:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3457s)** Okay.

**[57:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3459s)** Um, and so that's basically the idea that we're gonna use, um, to provide additional, um... We're actually gonna do a graph post-filtering pattern with vector search. Um, so what we're going to do is if you, if you come back to the notebook, um, and you go down and run.

**[57:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3475s)** So this is-- here's the query, right? So basically what we're doing is we're gonna instantiate another vector store. Um, except here what we're going to do is we're gonna say, we're gonna put a retrieval query at the end.

**[58:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3489s)** So what this is gonna do is it's gonna do vector search like before, but then after it does the vector search, it's gonna try to match for that customer.

**[58:16](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3496s)** It's going to create that, uh, sort of peer group, that local graph, and then it's going to score, well, how many times does that product show up? So this match is maybe almost backwards, making it probably a little bit hard to read, right?

**[58:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3510s)** But it's the same query that we had before where we take the customer ID, and then we go sort of one or, I guess, two hops. But really we're saying, "Okay, get me that peer group where we go to the article, we look at all the purchases, um, the common purchases between customers, and then we compute that

**[58:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3527s)** same score." And there is some multiplication here that I do basically to combine the vector search score with the, um, what we're calling the purchase or the co-purchase score here.

**[58:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3537s)** Um, but basically what this does is it now allows me to s- pass a customer ID into the search result. Um, and then when I, when I do similarity search with that, um, it will start sorting things by, um, basically this, this purchase score.

**[59:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3555s)** So now instead of getting... 'Cause denim jeans is, like, this really generic thing, right? So different customers, and we'll see when we run the app later, if you plug in different, uh, customer IDs, this result is gonna be different.

**[59:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3568s)** It's personalized now to this customer. So basically with vector search, we're now using this post-filtering pattern in the graph. Um, and we can also do a pre-filtering pattern, but we're using a filtering pattern, right, to now rescore these things.

**[59:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3581s)** So now, okay, we're just returning, for example, these different denim items which are much more relevant for this specific customer.

**[59:53](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3593s)** Yes.

**[59:53](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3593s)** Can you explain the difference between search score and purchase score?

**[59:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3597s)** Yes. Um, let me see what I did here. So search score is basically just the vector score that came back from the cosine similarity. So when you're doing similarity between two vectors, right, for the text description, that's gonna be your search score.

**[1:00:12](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3612s)** Um, purchase score is going to be what we were showing before, which is showing the popularity inside of the peer group. Um, and then I'm just multiplying them together to create a combined score here, but there's different ways that you can do that.

**[1:00:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3624s)** So are you going to use this product as, as a way of ranking the, the final results?

**[1:00:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3630s)** Yes. So if you look down here, um, these results are now ranked differently, and it's actually different from the query we ran before. So we ran the same search prompt with denim jeans.

**[1:00:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3639s)** Um, but here you can see we get, like, Rachel HW denim. We get Jade HW denim skinny and all this sort of stuff. If you look at what we ran before- Um, if I were to scroll up to the top here,

**[1:00:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3654s)** um, this one, um, you, you'll see that these are different, and actually this is the wrong one. But this is the right one here. Um, you'll see that these are actually different, um, these are different...

**[1:01:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3666s)** It's a different ordering. There's some similarities here, like this is number three where it was number one below. Um, but the idea is that you're sort of re-ranking this, right?

**[1:01:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3675s)** Now that you're personalizing it to this specific customer. And this gets really powerful as you get more and more, um, structured co-purchasing data, right? Yes.

**[1:01:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3685s)** Why are there a bunch of, uh, purchase score zeros in the result?

**[1:01:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3689s)** Because there's going to be if you-- It's an optional match, so if you notice

**[1:01:35](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3695s)** the, the sort of literal reason is that, um, this is an optional match. Um, but the other reason too is that there could be a situation where s- they're searching for something that isn't bought in their peer group yet.

**[1:01:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3709s)** Um, so this is just organized so that even if you didn't catch anything in the graph structure, you would still have a way to return results based on the vector scoring.

**[1:01:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3717s)** Um-

**[1:01:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3718s)** So it could start from the graph.

**[1:01:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3719s)** Yeah.

**[1:01:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3719s)** So if a customer hasn't bought anything, it could return at least some results, like, that are based on the vector search only. So what's another question?

**[1:02:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3729s)** So the basic idea is like whether, for example, if I search denim-

**[1:02:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3733s)** Yeah

**[1:02:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3733s)** ... so it brings up all the, uh, denim-related products from the vector search and, uh, the number of people who bought in my peer group using the graph. Right?

**[1:02:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3744s)** Yes. And it will, and it will try to see if there are-- if anyone else has bought anything of that nature, right? And if they have, then it will, it will help reorder the ranking.

**[1:02:33](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3753s)** Yeah.

**[1:02:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3754s)** Yeah. Um, and you could do it the other way around too, where basically, and we have another app, and I might take it to our, um, booth, where you could do the graph traversal first, right?

**[1:02:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3764s)** So, like, if you, if you had a scale problem that was, you know, very large, one of the, one of the ways we can scale is through, um, basically, hey, I would do the graph search first, um, and then after that, I can do the, the vector search.

**[1:02:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3779s)** So, um, whatever you are getting in this, uh, purchase score from your graph database, uh, how is that different from, like, batch, uh, recommendation for products that you may have?

**[1:03:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3789s)** Let's say you have a separate system for feeding batch recommendation for you. That-- Let's say gives you top 10, uh, recommended products for you. Is that, is that easy to just use those recommendations instead of traversing this graph to get the purchase score?

**[1:03:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3804s)** Well, you should repeat the questions, otherwise people don't know what you're asking.

**[1:03:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3807s)** Oh, people can't hear. Um, so the que- the question was, um, why can't you use, like, an external batch recommendation? Um, so you potentially could. What you're getting here is basically as this data is updated in real time in a transactional store, right?

**[1:03:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3824s)** You're going to be able to re-query it. Um, so you're getting everything kind of in real time, right? So if you're doing RAG and you want answers to be, you know, adjusted for what people had just purchased, right?

**[1:03:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3835s)** This would be a way to accomplish that inside of a graph database. Um, and then there's a lot of flexibility. You can change the way this query is... You know, you can shorten the time period.

**[1:04:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3844s)** You could, um, create a different type of traversal to go more than one hop out, et cetera. And-

**[1:04:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3850s)** There's so many reason we had a question.

**[1:04:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3853s)** Okay.

**[1:04:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3853s)** Go ahead.

**[1:04:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3854s)** Okay. Sorry, I'm hang- hiding in the corner over here.

**[1:04:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3859s)** It's okay.

**[1:04:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3859s)** Um, I was wondering if you could speak more about combining the scores. It seems like, um, just multiplying them together is a good way to get started, but is there a better theory there?

**[1:04:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3868s)** Or it seems like something that have pitfalls, you know, to just multiply the two scores together. You don't know, are they normalized? What's the distribution between them? Like, how are you going to achieve-

**[1:04:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3878s)** Yeah

**[1:04:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3878s)** ... the results you want?

**[1:04:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3879s)** Yeah, that's true. Um, yeah, so again, this is just an example to get you started. Um, I suppose, like, you could maintain a rank ordering where you say, "Hey, rank by, um, like the search score first, and then rank by the vector score," which would be kind of independent of scale.

**[1:04:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3898s)** Um, but yeah, there's, there's a few different ways you can do it. This was just a quick way for me to put it together, and I could probably do it better.

**[1:05:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3906s)** Um, but yes. And, you know, with these systems, it's always good to have labeled data and sort of figure out how you can fine-tune things. So, like, you know, in a production system, you would have recommendations and whether or not those recommendations were successful, and then you can try different methodologies and see which ones get the best

**[1:05:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3923s)** historic score too.

**[1:05:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3925s)** For normalization, Cato, if you-- Just one second. One second. One altogether. Just make sure.

**[1:05:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3931s)** Thank you.

**[1:05:32](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3932s)** Ask him a question.

**[1:05:32](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3932s)** Yes, please.

**[1:05:33](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3933s)** Uh, maybe a follow-up, right? If I thought-- If I had this problem in front the first time, I would probably gone filtering. So filtering on the graph relations and then filtering on a fixed threshold on the semantic matching.

**[1:05:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3951s)** Can you speak to how you would think about doing it my way [chuckles] uh, versus computing scores like this and multiplying them?

**[1:06:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3960s)** So you're saying, um, filtering. So basically, you would do the graph pattern first.

**[1:06:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3965s)** Yeah. I would restrict all the graph to only the sub-graph that matches these patterns.

**[1:06:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3971s)** Yes.

**[1:06:12](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3972s)** And then there filter to only the articles that ma- that have a similarity score above threshold.

**[1:06:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3979s)** Yep.

**[1:06:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3980s)** Um, return those.

**[1:06:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3981s)** Yep. You could, you could do it that way. Um, and in fact, we have a demo of exactly, I think, something very close to what you're describing. Um, the issue is for this course, like if there's a chance that whatever you put inside of the graph, inside of that local graph could have a cold start problem, right?

**[1:06:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=3999s)** Where it might not very well match the vector search. Um, so it is a way of doing it. It just might end up that you're-- you could be over-restricting, right, to a local area of the graph that might not have, in this case, good denim jeans, for example.

**[1:06:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4014s)** Um, but you could do it that way. Uh, you could also do a filtering where, like you said, for example, give me, um- I guess you could do vector search filtering first, um, and then filter down to the graph, and then if there was nothing in the graph, default to the vector search, right?

**[1:07:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4029s)** Results and the scores there. So you could do it that way too.

**[1:07:12](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4032s)** Any intuition onto, you know, what you expect to work best in your training steps for multiplying into one score?

**[1:07:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4040s)** Um, I think multiplying into one score is a good way to-- it's just a way for me to get started. Um, and some of it will depend on the scale of your graph, right?

**[1:07:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4049s)** So if you-- the more, um, sort of purchase transactions you have, the more well connected the graph is gonna be, and the better you're gonna be able to, you know, sort of match things almost like with a pre-filtering pattern where you just restrict to that area of the graph first.

**[1:07:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4064s)** When it's a little bit more sparse, then, um, you're going to probably not have that same reliability, and you're gonna need to either do an optional match or some post-filtering pattern where, um, you make sure not to, not to over-filter things.

**[1:07:56](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4076s)** I have a question.

**[1:07:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4079s)** Yep.

**[1:07:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4079s)** Okay. Um, just two real quick. Uh, I, I wasn't gonna ask you about scoring, but since there's been a couple. Um, normalization, a typical way to do it is re-reciprocal rank fusion.

**[1:08:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4089s)** Is that available here?

**[1:08:12](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4092s)** Um, not, not that specific one, no. We have some normalization. Um, we have-- it's the graph data science library. There are some normalization functions, but they're not going to normalize things at query time in the way you're thinking.

**[1:08:26](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4106s)** Okay. Yeah.

**[1:08:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4107s)** Yeah.

**[1:08:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4107s)** That's the most popular way. Okay. And then, uh, the other one is just, um... And if, if I'm getting ahead of myself, just tell me and I'll be quiet.

**[1:08:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4114s)** Yeah.

**[1:08:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4114s)** But everything we've done so far, it seems like creating the peer group, you can do that with a graph database, right? And, and infer relationships. But what part of this is actually the knowledge graph part of it, which is infer unknown relationships based on unsupervised understandings?

**[1:08:52](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4132s)** Have we gotten to that yet?

**[1:08:53](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4133s)** Yeah. So we'll get to some of that in a little bit.

**[1:08:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4135s)** Okay.

**[1:08:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4135s)** Um, yes. So I-- we'll, we'll get through, we'll get through to that.

**[1:08:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4139s)** By the way, there are also some empty chairs here if someone wants to sit down, uh, such.

**[1:09:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4147s)** Thanks.

**[1:09:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4147s)** Any other questions? Otherwise, we probably need to progress. By the way, we also have a really big booth with really comfy chairs over there. Uh, so you can always come the next two days and ask Zach, and Andreas, and Tomasz, and me many more questions.

**[1:09:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4164s)** Right. So... And we have swag at its store-- booth as well, so.

**[1:09:33](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4173s)** Awesome. Thank you, Michael. All righty. Um, so now we're gonna start, um, on augmented semantic search for knowledge graph inference. So this will get a little bit into what you were talking about.

**[1:09:46](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4186s)** Um, there's a lot more, so I didn't-- Like, we have a whole knowledge graph builder where we build relationships from unstructured data that we're not doing in this course, but we do have it at our booth.

**[1:09:56](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4196s)** Um, so basically, this is where we're gonna start using the graph data science portion of [REDACTED:username].

**[1:10:08](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4208s)** So, um, we have this thing called graph data science, um, inside of our product. Uh, and basically, what it does is it offers various graph algorithms to you and this special workspace and data representation.

**[1:10:22](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4222s)** So you can effectively create a projection of part of your graph, um, in sort of this sparse matrix representation, and that allows you to run a lot of algorithms very efficiently.

**[1:10:32](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4232s)** So things like pathfinding, centrality, community detection, um, different machine learning algorithms, and of course, embeddings and KNN similarity, which is what we're gonna talk about here, um, with a lot of focus on this graph embedding piece.

**[1:10:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4247s)** Um, this is a, this is a customer who created a very nice, uh, sort of periodic table of all of our algorithms for reference. Um, but there's a lot of different areas, right?

**[1:10:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4257s)** So there's a lot of things that we aren't going to get to talk about here. So things like community detection, pathfinding, centrality, um, topological link prediction, and, um, directed, directed acyclic graph algorithms.

**[1:11:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4271s)** Um, but we are gonna talk about similarity and embeddings.

**[1:11:15](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4275s)** So basically, a node embedding, um, works just like any other embedding, except it's for a graph where the things you're embedding are nodes in a graph. So this is a picture of a very small graph.

**[1:11:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4288s)** I think it's Zachary's Karate Club is the name of the graph, and it's basically the relationships between, uh, different people in a karate club. Um, but the idea is that I can, uh, take this graph, and I can turn it into a set of vectors.

**[1:11:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4301s)** And in this case, it's a 2D vector, which is a 2D representation. We're gonna create longer vectors for the notebook. Um, but the idea here, right, is that the yellow nodes that are similar in the graph in the sense that they're really close in the graph, um, are gonna be really close in the embedding space, and the

**[1:11:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4318s)** orange nodes, and the green nodes, and the blue nodes, et cetera. So that's the idea of what we're doing. We're basically embedding what we call homophily, which is basically this fancy term for, like, the locality inside of the graph structure.

**[1:12:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4331s)** And once we do that embedding, what we're gonna be able to do is start inferring relationships. So someone mentioned, um, being able to do sort of inference beforehand, so calculations are available at query time.

**[1:12:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4343s)** Um, and we're gonna use K-nearest neighbor for this. So basically, this is, this is happening outside of an index. Uh, what we're gonna be doing is creating graph embeddings, um, specifically on the articles.

**[1:12:36](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4356s)** Um, and then we're gonna be tr-- inferring these K-nearest neighbors between them based on, um, KNN, which is this semi-supervised or unsupervised algorithm. Um, and you can do this for a lot of different things.

**[1:12:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4367s)** We are going to use co-purchase relationships for this and kind of scale that process for multiple hops. Um, but you could do this for other forms of link prediction.

**[1:12:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4375s)** Um, for example, things like entity resolution, or if you're trying to resolve, you know, maybe you have people and locations in the same graph and you're trying to resolve whether or not a person is in a specific location.

**[1:13:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4386s)** Um, you can use these sorts of models to start, um, making those knowledge graph Um, analytics and, and drawing those relationships.

**[1:13:16](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4396s)** Um, so let's dive into the notebook to see how that works.

**[1:13:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4400s)** Question.

**[1:13:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4400s)** Yes.

**[1:13:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4401s)** You mentioned you're embedding the nodes. Are we essentially throwing away the edges? Uh, we're not embedding the edges?

**[1:13:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4408s)** Um, so we're doing a node embedding, which is specifically focused on nodes. We could do different types of knowledge graph embeddings, which embed, like, the edge and, like, right, it embeds the, what is it?

**[1:13:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4421s)** The, the head and the edge to the tail, right? So there are those types of embeddings, um, and there's different types of subgraph embeddings. Uh, for today, we are-- the relationships are used to understand where nodes fit inside of that vector space, right?

**[1:13:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4435s)** Um, in terms of clustering of, in this case, what's going to be co-purchase behavior. So we're not throwing them away. They're gonna be used, um, but we-- and we'll use the-- Yeah, you'll see as we go along.

**[1:14:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4446s)** We'll continue to use the relationships.

**[1:14:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4450s)** Okay.

**[1:14:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4450s)** Um, so basically what we're gonna do here, um, is we're going to create a customers also like relationship. So basically, um, this cell, so it's gonna be the first cell after you get to augmented semantic search with knowledge graph and ML, and if you run that cell, it's going to run our GDS algorithms.

**[1:14:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4471s)** So, um, I have some utilities to kinda help clear-- clean things up. Um, and then basically, we're gonna create something called a graph projection, and we don't have a whole ton of time to go into detail on these in a two-hour course, but the basic idea, right, is that I'm going to look for these, um, common co-purchase

**[1:14:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4491s)** relationships between articles and customers, um, and then I'm going to project that as a co-purchase relationship to an in-memory graph. So I'm creating basically this graph that contains articles and then a weighted co-purchase relationship between them.

**[1:15:08](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4508s)** After that, I'm going to run our, uh, node embedding model. So we have supervised models, um, that we can use, but in this case, I'm gonna use something called FastRP, um, which stands for fast random projection.

**[1:15:22](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4522s)** And basically, what this is is a graph embedding, um, that is going to use, um, a lot of sort of this matrix multiplication, um, with sort of this sparse random matrix.

**[1:15:33](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4533s)** So the math behind it basically allows it to calculate an embedding really quickly without necessarily needing a neural network. Um, I'm gonna make these embeddings a hundred and twenty-eight dimensions.

**[1:15:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4544s)** I'm gonna specify certain things like an iteration weight that will tell me how many hops to go out when looking for, um, other similar nodes.

**[1:15:52](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4552s)** Um, and then once I, once I create that embedding, um, I'm going to write gds.knn.write. So basically, what this is gonna do is it's going to find nodes with similar, um, embeddings, um, and it's gonna write a customer also likes relationship between those nodes.

**[1:16:08](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4568s)** Um, and then there's some sampling procedures that I can use inside of kNN to make it run faster, which I'm doing here. Um, and then once I have that, I can write my, both my embeddings back to the graph, um, and in kNN, I just wrote the relationships back.

**[1:16:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4584s)** So now we have these customer also like relationships between articles inside of the graph.

**[1:16:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4590s)** Um, and I get some stats when that's run telling me about whether or not it converged, the number of new relationships written, which is gonna be generally a lot because it's doing this quadratic, uh, comparison, um, and each relationship is scored.

**[1:16:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4604s)** Um, I had a similarity cutoff at, I think, seventy-five, um, and this was using cosine similarity. Um, so, um, it would be negative one to one, I think, uh, that it was using.

**[1:16:57](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4617s)** Um, and we can visualize node embeddings as well, and that's interesting to do in the sense that it will tell me, uh, clusters of purchase behavior. So these, uh, cells that I have here, I've, I've commented out because they take a while to run.

**[1:17:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4631s)** Um, but basically, this should still be able to be rendered here, this visual. And basically, what this visual will show you is you see we get these clusters, and basically what I did is I took those one hundred and twenty-eight dimensional embeddings, and I used, uh, t-SNE, which is just, um, a way to condense that down to

**[1:17:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4649s)** a smaller space, and I condensed it down to a 2D space. Um, and basically what you'll see is you'll get these clusters of commonly purchased things. And so this is sort of doing the multi-hop thing that you were referring to earlier, where now it's starting to look at, okay, well, these different clusters, right, these clusters represent items

**[1:17:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4669s)** that are often co-purchased together.

**[1:17:52](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4672s)** Baskets, right?

**[1:17:52](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4672s)** Baskets, yeah. Um, and yes, baskets in a sort of sense. Right now, it's just co-purchasing, but you could organize into orders inside of the graph, and you could do co-purchasing baskets as well.

**[1:18:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4684s)** Um, and so with that information, we can start to sort of scale how we power just plain recommendation. Um, so I can create a new, uh, query here where basically, instead of going to the vector database, I can just say, "Okay, well match the customers, get me everything they purchase as the articles, um, get me what else

**[1:18:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4703s)** customers also like to buy, and get me the product behind that." So it's similar to what we did before, um, except it's scaling it to sort of a, to a multi-hop pattern, and you can substitute other machine learning models in here if you wanted to too.

**[1:18:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4717s)** So if you had, um, for example, a supervised model that you wanted to use for recommendation, um, that could be substituted in here to make these inferences, and then you all of a sudden have these customer also purchase relationships.

**[1:18:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4729s)** Um, you could also create a vector index for that graph embedding, um, which we're not doing here. We've sort of done the kNN beforehand, right? And we've written the relationships to the graph, um, and that allows me to do this customer also liked relationship that I can draw in the query, um, and that gives me a set

**[1:19:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4745s)** of recommendations. Again, not necessarily based off of a search pattern, um, but just based off of what the customer had purchased before. Um, and to your point earlier, we could create time, date, and day cutoffs and things like that.

**[1:19:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4760s)** Um, so this is basically just a way to kind of scale things with the machine learning model and leverage graph embeddings. So that was it for the, uh, the graph embedding and sort of the graph machine learning section.

**[1:19:33](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4773s)** And again, um, you can use a lot of different types of machine learning models here to basically infer these relationships, um, some of which exist, like, inside of our platform through graph data science and others that you can bring in externally.

**[1:19:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4787s)** Um, we're at four forty-eight, so we have, um, what, forty-five minutes left, a little under, and we haven't taken a break yet. Um, wondering if we should power through.

**[1:20:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4800s)** Yeah.

**[1:20:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4801s)** How do people feel? Should we keep going?

**[1:20:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4803s)** Yeah. Yeah, keep powering through.

**[1:20:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4805s)** Okay. Yes.

**[1:20:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4807s)** Uh, I have a question again with the graph embeddings.

**[1:20:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4810s)** Yep.

**[1:20:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4811s)** Do you always have to recalculate it? Is there like any limitation when new customers are coming in?

**[1:20:16](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4816s)** So right now you do, yes, have to recalculate the graph embedding. Um, ideally, right, if you... Like, over time, if customers have been in there for a while, that graph embedding, like, will-- it'll slow down how much it changes.

**[1:20:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4831s)** Um, we are working on things for the future that might make that easier, um, in terms of getting things in real time. Um, but right now for calculating graph embeddings, it is something where you have to recalculate it for the graph.

**[1:20:43](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4843s)** Thankfully, though, um, with something like FastRP, that'll work. I mean, we've-- I've seen it work on graphs with billions of nodes and relationships, and it can calculate in like half an hour.

**[1:20:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4854s)** Um, but yes, right now you do have to recalculate it.

**[1:21:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4864s)** Um, you could use other methods too, like averaging the neighborhood as well for sort of like intermediate embeddings as well. So, like, um, if you didn't wanna recalculate it right away, you could take like the average of the neighborhood and use that as like a stand-in embedding.

**[1:21:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4884s)** All righty.

**[1:21:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4885s)** Is there an upper limit, like how large-

**[1:21:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4888s)** What's that?

**[1:21:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4891s)** Is there an upper limit in graph embeddings?

**[1:21:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4891s)** Is-

**[1:21:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4891s)** How many-- Is there an upper limit? Like now you have hundred twenty-eight, which is not a lot.

**[1:21:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4899s)** Yes. Um.

**[1:21:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4901s)** Do you want me to repeat?

**[1:21:43](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4903s)** Oh, yeah. Go for it. I think, um,

**[1:21:48](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4908s)** you, you had a question about dimensionality. Sorry.

**[1:21:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4911s)** Yes, about the dimension. Is there an upper limit to the dimension? I think you had now hundred twenty-eight, which is quite small.

**[1:21:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4918s)** There's, there's-- Yeah, there's no upper limit to dimension. Um, right now, inside of this graph, we only have... Let me see how many customers we have. Um. [keyboard clicking]

**[1:22:17](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4937s)** So this graph only has a thousand customers, right? There's been other examples, um, and demos that we have where it's like millions or tens of millions of customers, right?

**[1:22:26](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4946s)** So the more transactions you have, the more customers and articles you have, the higher that dimension needs to be, right? For demo purposes right now, when we're working off of sandbox instances, I kept it pretty small.

**[1:22:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4957s)** Um, but you can expand this to two fifty-six or keep going up in orders of two. Um, I found that these generally don't need to be as big as, like, the text embeddings that you get from OpenAI because it's a smaller space, right?

**[1:22:50](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4970s)** When you-- Even if you have billions of nodes in your graph, it's still a smaller space than the entire human language, right? So you-- So they tend to be on the-- tend to be smaller, but y- they can go up, and there's no upper limit that we, that we inherently have inside of the product, no.

**[1:23:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4986s)** And what is the biggest use case you have at the moment deployed?

**[1:23:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4990s)** For embeddings?

**[1:23:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4991s)** Uh, graph embeddings, yes.

**[1:23:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=4993s)** Um, I'd say, um, entity resolution, um, different forms of classification, like for fraud detection, um, and then also for, um, recommendation and things like customer segmentation, where you wanna, like, create clusters, um, based on, you know, behavior or other data inside of the graph.

**[1:23:32](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5012s)** Okay.

**[1:23:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5024s)** Um, is it possible to semantically retrieve the information about the graph structure itself? So let's say that you have ten different types of pants, but you want to ask a question, how many types of pants do you have?

**[1:23:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5039s)** Which is-- Like, it's not in the data itself specifically. It's kinda metadata about it.

**[1:24:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5047s)** Right. Yes. So, um, very good question. So there's different types of retrieval patterns that are better at those sorts of queries. So we have something called text to Cypher.

**[1:24:16](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5056s)** Um, we have it. It's sort of-- It's a pattern, right, where you can actually get the LLM to generate like the, a Cypher query to query the data, and those tend to work well for aggregation.

**[1:24:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5068s)** So, like, if you were building out a more mature system, you can have, um, like a semantic layer with different tools. And so if you knew that you had more of like an aggregation question about types of things, um, then you can send it to that tool, which can do like a ty-- a text to Cypher or

**[1:24:43](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5083s)** another, um, sort of, um, a Cypher snippet that was like pre-generated or template that was pre-generated. Does that make sense?

**[1:24:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5091s)** Yeah. Uh, have you tried using that with like function calling so you don't have to like specifically know in advance that you'd like to use it, but rather like-

**[1:24:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5099s)** Yes

**[1:24:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5099s)** ... get the LLM the ability to do that?

**[1:25:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5100s)** That is something that Michael, if he's still here, has done some work on for function calling.

**[1:25:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5109s)** Yeah. So, uh, yes, in general, um, you can make many of these graph operations available as, as functions, uh, to an LLM, and then basically, uh-

**[1:25:22](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5122s)** Depends on the selectivity of how you describe the, the function, uh, and what you pass in, uh, to make this available, right? So you can do, uh, this kind of, uh, embedding work, but also other graph queries can be made available as functions, uh, to an LLM, and then it just selects them.

**[1:25:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5138s)** So for instance, get a neighborhood of a node, or find the shortest path between two nodes, or find similar, uh, nodes to this nodes using, uh, graph embeddings or whatever.

**[1:25:47](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5147s)** And then you have these kind of some generic functions that you offer to the LLM, and then you have-- could have also specific functions that are basically built by an subject, subject matter expert that, uh, for instance, for legal domain or for an f-fintech domain, they have s-specific graph queries that are really specific to that domain, and

**[1:26:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5167s)** then add them as functions as well. So you can have, you know, five, 10 functions available, and then the LLM picks the ones that are necessary to answer the questions and such.

**[1:26:16](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5176s)** But it should work with all the LLM models that support function callings and such.

**[1:26:26](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5186s)** Yes. Thanks.

**[1:26:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5190s)** Well, if you have more questions, you can always come to talk to us at tomorrow-

**[1:26:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5194s)** Yes

**[1:26:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5194s)** ... tomorrow, uh, or Thursday.

**[1:26:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5197s)** Um, so I was just trying to gain a little more intuition about the idea of graph embeddings. I'm pretty new to graphs in general. It seems to me like the whole motivation for using embeddings that's really taken off in the last four years or so, and it's beca-because you've got transformers, you've got unsupervised pre-training where you can

**[1:26:55](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5215s)** leverage all of, you know, the text on the internet or all of the images on the internet and whatnot, and train these embedding models that are just general purpose foundation models.

**[1:27:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5225s)** And this is very different from that because you're just completely training your embeddings, um, or if it even is training from scratch. I'm wondering if there's like a deeper intuition to

**[1:27:17](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5237s)** why you'd be using embeddings for this instead of-- It almost seems like there's a lot of more like traditional machine learning techniques that you could be using. Um, I, I just don't know what the state of the art is, and I'm curious what the intuition is for using embeddings for this.

**[1:27:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5251s)** Yeah, I mean, so embeddings here basically is helping you, um, kind of scale these other graph traversals, right? To go-- 'Cause when we do that embedding, what we're basically doing is we're taking a graph traversal that's similar to the one we went over and going multiple hops, right?

**[1:27:48](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5268s)** So you're sort of taking the structure of the graph and you're scaling your ability to search for related things inside of the graph without having to do a Cypher query every single time.

**[1:27:58](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5278s)** Um, so it's basically-- And it, it can help you also infer information that you didn't know before. So like in this example, right, we're, we're making these relationships on customer also liked.

**[1:28:09](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5289s)** Um, we could also do things like say, "Hey," like if we had like an identity graph of people and different identifiers and, and transactions, we could start resolving people in the same household, for example, using embeddings.

**[1:28:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5301s)** Um, so even though it is kind of local to your graph, um, you're-- the idea behind embeddings is that you're able to infer relationships between things inside of your graph that, you know, would be very hard to do without some sort of machine learning or just traditional methods, if that makes sense.

**[1:28:39](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5319s)** A little bit?

**[1:28:40](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5320s)** Some sense. [laughs]

**[1:28:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5321s)** Yeah. Yeah, because you're, you're basically using, um, depending on the, depending on the graph embedding you're using, um, you're basically taking the structure of the relationships and that topology, and you're using it as features, right, to power what something should look like in a representative space.

**[1:28:59](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5339s)** Um, and then you can then use those to basically predict where links should exist inside of the graph.

**[1:29:05](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5345s)** Yeah. Okay, that makes sense.

**[1:29:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5346s)** Yep.

**[1:29:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5347s)** Thanks.

**[1:29:07](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5347s)** Hopefully. I don't know if it really did, but [laughs]

**[1:29:10](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5350s)** It's-

**[1:29:11](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5351s)** Any more questions?

**[1:29:13](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5353s)** I mean, it's that you're, uh, you're providing this sort of intermediate representation where you can do more general purpose things with it.

**[1:29:23](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5363s)** Yes.

**[1:29:24](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5364s)** Is that good paraphrasing?

**[1:29:25](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5365s)** Yes, I think so.

**[1:29:26](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5366s)** Okay.

**[1:29:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5367s)** Yeah.

**[1:29:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5367s)** Understood something. [laughs]

**[1:29:30](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5370s)** All righty. Awesome. So this is gonna be the final step for tonight, and then, uh, we'll see, maybe we'll even be able to get out a little bit early and get to, uh, the reception.

**[1:29:41](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5381s)** So we're now gonna take what we have, and we're gonna start using a large language model. Um, so we're basically gonna use the retrievers that we were just working on, and we're gonna take them, um, into this prompt, and we're gonna have a language model generate an email for us.

**[1:29:56](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5396s)** Um, so this might be a little bit hard to see, but it's also in the notebook, um, for when we go there. Um, this is the prompt that we're gonna use.

**[1:30:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5403s)** We're gonna instruct an LLM. We're gonna give it a name. We're gonna say it works for a certain company, and we're gonna tell it to write an engaging email to a customer, um, to promote and summarize products relevant to them, given, one, the current season and time of year, and two, recent searches and interests, which is gonna

**[1:30:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5419s)** be our search prompt. Um, and so all of sort of the red things are where we're gonna inject things inside of the prompt. And then, then the RAG part comes in.

**[1:30:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5428s)** So we're gonna tell it, "Hey, please only use, um, the below relevant products." So there's gonna be what we're calling search products and recommendation products, which search products is gonna be based on a vector search combined with a graph traversal, so that will give us something that matches the customer interest.

**[1:30:44](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5444s)** The recommendation products are gonna leverage our graph embeddings to give us additional recommendations that we can add to that. So there's gonna be sort of two lists that it gets.

**[1:30:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5454s)** Um, and there's some other instruction there to tell it to only pick, um, a certain number from those things and kinda be creative with that and make sure it aligns to the current season and time of year.

**[1:31:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5464s)** Um, and this is kind of what it looks like. I'll just go to the end of this thing. So, um, if you were to think about the chain that we're gonna put together, um, we're gonna come in with Basically four things, that search prompt, the customer ID, the customer name, and the time of year.

**[1:31:20](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5480s)** The search prompt is gonna go with the customer ID for the personalized search, which is gonna be that, um, sort of peer group pattern. The customer ID is gonna go directly to get recommendations ba-based off of graph embeddings.

**[1:31:34](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5494s)** And then these four things here, the, the products that were recommended here and the customer name and the time of year are gonna go into the prompt to then generate an answer.

**[1:31:43](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5503s)** Um, so we're doing basically two retrievers here. Um, one for recommendations, um, and then another for basically search results. You can think of it that way.

**[1:31:54](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5514s)** All righty. So let's go and dive into the notebook. So,

**[1:32:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5520s)** um, we're gonna use LangChain for this. Um, we're gonna instantiate the LLM. That's gonna be based off of GPT-4 Omni, which we have here.

**[1:32:12](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5532s)** Uh, and then we are gonna recreate, um, two retrievers. So the first retriever here is gonna be for the personalized search. This is going to use the, uh, text embeddings, and then it's gonna do this sort of post-filtering pattern with that, um, combined score where we do this optional match to look at the peer group to kind

**[1:32:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5551s)** of filter those results. Um, we're gonna create another function here based off of that. I'll zoom into this a little bit more. Um, where basically we are going to take the, um...

**[1:32:43](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5563s)** This function is just so we can pass a customer ID parameter in. Um, so this is the KG personalized search function, which is gonna use this retrieval pattern. And then we have a KG recommendations function, which is gonna use that customer also liked, uh, relationship, um, that's going to just basically go off of customer history.

**[1:33:03](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5583s)** Um, and then both of these will sort of join. It'll do some formatting for the documents, um, and return them, um, for injection into the prompt.

**[1:33:12](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5592s)** Um, here's the prompt itself. So this is just the prompt we looked at in the slide before. Um, it mentions, you know, customer name, time of year, and then it has the relevant products where you put in the, um, the search products, um, and then other recommendations generated from the graph embedding.

**[1:33:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5611s)** Um, and then when you create the chain, so you can see here on this chain, um, we have four inputs, right? So the search products, which again comes from the personalized search pattern, the recommendation products, which comes from the recommendation pattern.

**[1:33:45](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5625s)** So there's these two retrievers that are supplying each of these respectively, the customer name and the time of year and the, uh, customer interests as well. So I guess all five of these things, right, get passed and injected into that prompt, go to the LLM.

**[1:34:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5640s)** This is all, uh, LangChain expression language. This is kind of a LangChain thing where the-- we have this pipe operator that's just basically taking this dictionary of things and then passing it to be injected into the prompt, calls the LLM, in this case, GPT-4o, and then just gets outputted.

**[1:34:17](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5657s)** And so if we, uh, look at what it looks like when we invoke that chain, again, using our search prompt, which is denim jeans, our customer ID, and then I gave it a customer name, um, and a time of year.

**[1:34:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5669s)** And the customer name is probably something that could be stored in a database too. It says that this data was anonymized, so we don't have that, um, we don't have that in the, in the database itself.

**[1:34:40](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5680s)** Um, but anyway, what this will do, you see it'll give me, um, its responses. It'll make a subject header for the email. "Hi, Alex. I hope this email finds you well and enjoy the start of the summer.

**[1:34:50](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5690s)** As the days get warmer, it's a perfect time to refresh your wardrobe." Um, and then it will give you the denim jeans. So these are the items that came from the search that was personalized to this user.

**[1:35:01](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5701s)** Um, and you see we get, um, a set of five, uh, jean products here. Summer essentials to pair with your denim. And then this is where it uses the graph embeddings to provide those other recommendations down here.

**[1:35:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5714s)** So it's basically, right, using a combination of this vector search to pull things back, personalizing it so that it becomes, um, specific to just this user, and then adding additional recommendations to that as well.

**[1:35:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5727s)** And of course, you can change the prompt to be just the recommendations portion if you wanted to, or just the search portion or, you know, whatever, whatever was appropriate, um, for the application at hand.

**[1:35:38](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5738s)** Um, and, um, if we just looked at... So basically this cell, if I run it, all this next cell will do is show you the, um, the prompt, the full prompt that was sent to the language model.

**[1:35:51](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5751s)** So if we look at this, um, this is basically showing you, if I were to scroll all the way to the top, it provides quite a few products. Um, you can see here this is the data that it retrieved and formatted from the database.

**[1:36:02](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5762s)** For the relevant products, all the different garments that it selected. Um, and then if I were to go down more, it would eventually bring me down to the recommendation products, which I think it already did here.

**[1:36:14](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5774s)** So if I go up further, um, yes, relevant products, um, and then it should give me about ten of those, and then other recommendations from the graph embeddings that go along with that going down here.

**[1:36:28](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5788s)** And then it basically chose from those products to generate that, uh, given response.

**[1:36:36](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5796s)** So-

**[1:36:36](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5796s)** So we are, we are limiting the number of products, right, because of the context length so that-

**[1:36:43](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5803s)** Yes. Yeah. If you look at the way those queries were written, um, in the, in the cells before, I think the first one, um, for the search responses, I limited them to ten.

**[1:36:53](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5813s)** And then for the recommendations, I'm actually passing a hundred, so I'm passing quite a few. Um, but yeah, eventually, if you provide enough of them, you will hit a context window issue.

**[1:37:04](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5824s)** Um, and then, so basically, once we have that, we can run a short demo app. So in this case, we're using Gradio. Um, this is just some examples, um, preset examples for-- that we can use in the application.

**[1:37:18](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5838s)** Um, and this is running the application So I'll go ahead and give it a run, and if you have it in your notebook, it should just give you a link that you can go to.

**[1:37:27](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5847s)** And basically, let me make this bigger so it's seeable. So here's just a UI of what we had before, right? So this is the example that we ran earlier.

**[1:37:37](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5857s)** So if I say submit, um, for this specific user, um, it should pull back hopefully in the next 20 seconds or so 'cause the internet's slow. Normally, it's around 10 to 15 seconds.

**[1:37:49](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5869s)** Um, yep, and this will pull back the email response. And the interesting thing about this is if I took... You see this customer ID is, like, [REDACTED:account_number]. If I select a different customer ID but the same prompt, so say it's this person,

**[1:38:06](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5886s)** so I click that, and then, yes, let's change to this other customer. This answer should, um, be different, and if it isn't different, it's because they have a very similar, um, peer group and a very similar, um, piece in the graph.

**[1:38:21](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5901s)** But if you see HW denim and skinny jeans and then this, you'll see they get a bunch of different recommendations and search patterns. So the idea here, right, is even though these two, um, individuals have the same interest, based on their purchase behavior in the graph, we're able to give them very different recommendations because they exist in

**[1:38:40](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5920s)** very different parts of the graph and have different interests based on their purchase history. And you can play around with this. Like, if I... You'll see it'll give me some summer things here.

**[1:38:50](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5930s)** If I change this to, like, February, right? This is nothing to do with graph. This is purely an, an LLM thing at this point, and I submit it. Um, it should...

**[1:39:00](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5940s)** The email should change to winter, and then it should give you, um, instead of summer must-haves, it should give you, um, something about winter, and it should be able to select, um, different products down here that should, um, hopefully if the LLM [laughs] is doing its job correctly, um, go for more winter-related items like sweaters that you see

**[1:39:19](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5959s)** here. Um, so that's the, that's the full app, um, that kind of leverages all the things that we just went over.

**[1:39:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5969s)** Cool.

**[1:39:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5969s)** All right.

**[1:39:29](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5969s)** Thank you so much, everyone. This was really great.

**[1:39:31](https://www.youtube.com/watch?v=2DyHW23L6Cs&t=5971s)** Thank you so much. [outro music]
