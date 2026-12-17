---
title: "POC to PROD: Hard Lessons from 200+ Enterprise GenAI Deployments - Randall Hunt, Caylent"
video_id: "vW8wLsb3Nnc"
url: "https://www.youtube.com/watch?v=vW8wLsb3Nnc"
upload_date: "2025-07-23"
date_precision: "exact"
duration: "19:16"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3811
---

# POC to PROD: Hard Lessons from 200+ Enterprise GenAI Deployments - Randall Hunt, Caylent

[Watch on YouTube](https://www.youtube.com/watch?v=vW8wLsb3Nnc) · uploaded 2025-07-23 · 19:16 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/vW8wLsb3Nnc-poc-prod-hard-lessons-from-200-enterprise))

## Transcript

**[00:00](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=0s)** [upbeat music] Everybody excited.

**[00:15](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=15s)** So, uh, what does Caylent do? We build stuff for people. So people come to us with ideas and they're like, "Ah, I want to make an app," or like, "Oh, I want to move off of Oracle onto Postgres."

**[00:23](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=23s)** So you know, and we just do that stuff. We are builders. We, uh, created a company by hiring a bunch of passionate autodidacts with a little bit of product ADHD, and we jump around to all these different things and build cool things for our customers.

**[00:36](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=36s)** And we have hundreds of customers at any given time, everyone from, like, the Fortune 500 to startups, and it's a very fun gig. It's really cool. You get exposed to a lot of technology.

**[00:46](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=46s)** And what we've learned is that, uh, generative AI is not the, the magical pill that solves everything that a lot of people seem to think it is. Uh, and then what your CTO read in The Wall Street Journal is not necessarily the latest and greatest thing.

**[01:01](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=61s)** And we'll share some concrete components of that. Uh, but I'll just point out a couple of different customers here. One of the ones is BrainBox AI. So they are a, uh, building operating system.

**[01:14](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=74s)** They help decarbonize the built environment, so they manage, uh, tens of thousands of buildings across the United States and Canada or North America, and they manage the HVAC systems.

**[01:25](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=85s)** And w- we built an agent for them for helping, uh, with that, uh, decarbonization of the built environment and managing those things. And that was, uh, m- I think in TIME's 100 Best Inventions of the Year or something because it helps drastically reduce greenhouse emissions.

**[01:41](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=101s)** Uh, and then Simmons is, uh, water management conservation, which we also implemented with AI. Uh, and with that, you know, there's a couple other customers here, Pipes.AI, Virtual Moving Technologies, D5 Inventory.

**[01:52](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=112s)** Uh, but I thought it'd be cool to just show a demo. And one of the things that I'm most interested in right now is multimodal search and, uh, semantic understanding of videos.

**[02:01](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=121s)** So this is one of our customers, Nature Footage. They have, uh, a ton of stock footage of, you know, lions and tigers and bears, oh my, and crocodiles, I suppose.

**[02:11](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=131s)** And we needed to index all of that and make it searchable over, uh, not just a vector index, but also, like, a caption. So we leveraged the Nova Pro models to generate understandings and timestamps and features of these videos, store all of those in Elasticsearch, and then we are able to search on them.

**[02:30](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=150s)** And one of the most important things there is that we were able to build, uh, a pooling embedding. So by taking frame samples and pooling the embeddings, uh, of those frames, we can do a multimodal embedding and search with text for the images, and that's provided through the Titan V2 multimodal embeddings.

**[02:46](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=166s)** So, uh, I thought we'd take a look at a different architecture.

**[02:51](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=171s)** I hope no one here is from Michigan because that's a terrible team. I hate them. Anyway, anyone remember March Madness? So this is another customer of ours that, uh, I'm not going to reveal their name, but essentially we have a ton of sports footage that we're processing both in real time and in batch, archival and in real

**[03:07](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=187s)** time. And what we'll do is we'll split that data into the audio. We'll generate the transcription. Fun fact, if you're looking for highlights, the easiest thing to do is just FFmpeg, get an amplitude spectrogram of the audio, and look for the audience cheering, and lo and behold, you have your highlight reel.

**[03:21](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=201s)** Um, very simple hack right there. And we'll take that, and we'll generate embeddings from both the text and from the video itself. And we'll be able to, uh, identify certain behaviors with a c- certain vector and a certain confidence, and we'll store those then into a database.

**[03:37](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=217s)** Oh, I think I paused the video by accident. My apologies. No, I didn't. And then we'll use something like Amazon End User Messaging or SNS or whatever, and we'll send a push notification to our end users and say, "Look, we found, uh, a, a three-pointer," or, uh, "We found this other thing."

**[03:53](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=233s)** And what we found is, um, you don't even have to take the m- the raw video. A, a tiny little bit of annotation can do wonders, um, for the video understanding models a- at, the, as they exist right now.

**[04:05](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=245s)** The SOTA models still just with a little tiny bit of, uh, augmentation on the video will outperform, um, what you can get with an unmodified video. And what I mean by that is if you have static camera angles and you annotate on the court where the three-pointer line is with a big blue line, and then you just

**[04:23](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=263s)** ask the model questions like, "Did the player cross the big blue line?" Lo and behold, you get way better results. And it takes, you know, seconds, and you can even have something like SAM 2, which is another model from Meta, go and do some of those annotations for you.

**[04:35](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=275s)** So that's an architecture. You'll notice that I've put up a couple of different databases there. We had, uh, Postgres, pgvector, uh, which is my favorite right now. We had OpenSearch.

**[04:46](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=286s)** Uh, that's another implementation of vector search there. Um, but anyway, why should you listen to me? Hi, I'm Randall. Um, I got started out hacking and building stuff and, uh, playing video games and hacking into video games.

**[04:59](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=299s)** It turns out that's super illegal. Did not know that. Um, and then I went on to do some physics stuff at NASA. Uh, I joined a small company called 10gen, which became MongoDB.

**[05:09](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=309s)** Uh, they IPO'd. Um, I was an idiot and sold all my stock before the IPO. Uh, and then I worked at SpaceX, where I led the CI/CD team. Fun fact, we never blew up a rocket while I was in charge of that team.

**[05:20](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=320s)** Before and after my tenure, we blew up rockets. Um, I, I don't know what else I can say there. Uh, and then I spent a long time at AWS, and I had a great time building a ton of technology for a lot of customers.

**[05:30](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=330s)** I even made a video about the Transformer paper in July of 2017, not realizing what it was gonna lead to and the fact that we're all even here today is, is still Attention Is All You Need.

**[05:43](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=343s)** Uh, you can follow me on Twitter [REDACTED:username]. Uh, it's still called Twitter. It will never be called X in my mind. And, uh, this is Caylent. You know, we've won partner of the year for AWS for a long time.

**[05:52](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=352s)** We build stuff, like I said. I, I, I like to say our motto is, "We build cool stuff." Um, marketing doesn't like it when I say that, uh, 'cause I don't always say the word stuff.

**[06:00](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=360s)** Sometimes I'll sub in a different word.

**[06:03](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=363s)** And what we build, you know, everything from chatbots to copilots to AI agents, and I'm gonna share all the lessons that we've learned from building all of these things.

**[06:11](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=371s)** You know, this sort of stuff on the top here, these self-service productivity tools, um, these are things that you can typically buy, uh, but certain institutions may need a fine tune.

**[06:22](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=382s)** They may need a- a particular application on top of that self-service productivity tool, and we will often build things for them. Uh, one of the issues that we see organizations facing is how do they administer and track the usage of these third-party tools and APIs?

**[06:37](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=397s)** Uh, and some people have an on-prem network and a VPN where they can just measure all the traffic, they can intercept things, they can look for PII or PHI, and they can do all the fun stuff that we're supposed to do with network interception.

**[06:46](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=406s)** There's a great tool called SurePath. Uh, we use it at Caylent. I recommend them. Uh, it does all of that for you, and it can integrate with Zscaler or whatever else you might need.

**[06:55](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=415s)** Um, in terms of automating business functions, you know, this is typically trying to get a- a percentage of time or dollars back, uh, end to end in a particular business process.

**[07:07](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=427s)** Uh, we work with a large logistics management customer that does a tremendous amount of processing of, uh, of receipts and bills of lading and things like that. And this is a typical intelligent document processing use case.

**[07:19](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=439s)** Leveraging generative AI and a custom classifier before we send it into the generative AI models, uh, we can get far faster, better results than even their human annotators can.

**[07:30](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=450s)** Um, and then there's monetization, which is adding a new SKU to an existing product. It's an existing SaaS platform, it's an existing, uh, utility, and the customer is like, "Oh, I wanna add a new SKU so I can charge my users for fancy AI because The Wall Street Journal told me to."

**[07:44](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=464s)** And that is a very fun area to work in, but if you just build a chatbot, you know, sayonara. Like, good luck, I'll s- you know, you're the Polaroid.

**[07:55](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=475s)** Um, do people still use Polaroid? Are they doing okay? I don't know. Anyway, I used to say Kodak. Um, this is how we build these things, and these are the lessons that we've learned.

**[08:04](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=484s)** Um, I stole this slide. This is not my slide. I cannot remember where it is from. It's from Twitter somewhere. It might've been Jason Wu, it might've been from DSPy, but this is a great slide that I think very strategically identifies what the, uh, specifications are to build a moat in your business.

**[08:22](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=502s)** And the inputs to your system and what your system is going to do with them, that is the most fundamental part, your inputs and your outputs. Um, does everyone remember Steve Ballmer, uh, the former CEO of Microsoft, and how he, uh, famously went on stage, uh, on a tremendous amount of cocaine and just started screaming, um, "Developers.

**[08:41](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=521s)** Developers. Developers. Developers"? If I were to channel my inner Ballmer, what I would say is, "Evals. Evals. Evals. Evals." So when we do this evals layer, this is where we prove that the system is robust and not just a- a vibe check, and we're getting a one-off on a particularly unique, uh, prompt.

**[09:01](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=541s)** Then we have the system architecture, and then we have the different LLMs and tools and things we may use. And these are all incidental to your AI system, and you should expect them to evolve and change.

**[09:10](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=550s)** What will not evolve and change is your fundamental definition and specification of what are your inputs and what are your outputs. Uh, and as, you know, the models get better and they improve and you can get other, like, modalities of output, that may evolve.

**[09:24](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=564s)** But you're always gonna figure out, why am I doing this? What is my ROI? What do I expect?

**[09:30](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=570s)** This is how we build these things in AWS. On the bottom layer we have two services. We have Bedrock and we have SageMaker. Uh, these are, uh, useful services.

**[09:39](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=579s)** SageMaker comes at a particular compute premium. You can also just run on EKS or EC2 if you want. Um, there's two different pieces of custom silicon that exist within AWS.

**[09:49](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=589s)** One is Trainium, one is Inferentia. Uh, these come at about a- a sixty percent price performance improvement over using NVIDIA GPUs. Now, the downside is the amount of HBM RAM is not as big as, like, an H200.

**[10:01](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=601s)** I don't know if anyone saw today, but it was great news. Amazon announced that they were reducing the prices of the P4 and P5 instances by up to forty percent, so we all get more GPUs cheaper.

**[10:10](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=610s)** Very happy about that. Um, the interesting thing with Trainium and Inferentia is that you must, uh, use something called the Neuron SDK to write these. So if anyone has ever written XLA for, like, TensorFlow and the good old, um, what were they called?

**[10:24](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=624s)** The TPUs, and now the new TPU7 and all that great stuff, uh, the- the Neuron Kernel Interface for Trainium and Inferentia is very similar. One level up from that, we get to pick our various models.

**[10:33](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=633s)** So we have everything from, uh, Claude and Nova to Llama and DeepSeek, uh, and then open source models that we can deploy. I don't know if Mistral is ever gonna release another open source model, but who knows?

**[10:44](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=644s)** Uh, and then we have our embeddings and our vector stores. So like I said, uh, I do prefer Postgres right now. If you need, um, persistence in Redis, uh, there's a great thing called MemoryDB on AWS that also supports vector search.

**[10:57](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=657s)** Um, the good news about the Redis vector search is that it is extremely fast. The bad news is that it is extremely expensive because it has to sit in RAM.

**[11:05](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=665s)** Um, so if you think about how you're going to construct your indexes and, like, do IVFFlat or something, uh, be prepared to blow up your RAM in order to store all of that stuff.

**[11:13](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=673s)** Now, um, within Postgres and OpenSearch, you can go to disk and you can use things like HNSW indexes so that you can have, uh, a better allocation and search mechanism.

**[11:22](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=682s)** Then we have the prompt versioning and prompt management. Uh, all of these things are incidental and- and kind of, uh, uni- you know, not unique anymore. But this one, context management, is incredibly important.

**[11:35](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=695s)** And if you are looking to differentiate your application from someone else's application, context is key. So if your competitor doesn't have the context of the user and additional information, uh, but you're able to inject, oh, the, the user is on this page, they have a history of this browsing, you know, these are the cookies that I saw,

**[11:54](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=714s)** this is a... Y- you know, then you can go and make a much more strategic inference on behalf of that end user. So here are the lessons that we learned, and I'll- I'll jump into these, but I'm also gonna run out of time, so I'll- I'll speed through a little bit of it and I'll make this deck

**[12:07](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=727s)** available for folks. But-- Uh, it turns out evals and embeddings are not all you need. Uh,

**[12:14](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=734s)** you know, the, understanding the access patterns and understanding the way that people will use the product, uh, will lead to a much better result than just s- throwing out evals, and throwing out embeddings, and wishing the best of luck.

**[12:25](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=745s)** Embeddings alone do not a great query system make. How do you do faceted search and filters on top of embeddings alone? That is why we love things like OpenSearch and Postgres.

**[12:35](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=755s)** Um, speed matters. So if your inference is slow, sayonara. Uh, UX is a means of mitigating the slowness of some of these things. There's other techniques you can use.

**[12:47](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=767s)** You can use caching, you can use other components. Um, but if you are slower and more expensive, you will not be used. If you are, uh, slower and cheaper, and you're mitigating some of the effects by leveraging something like, uh, a fancy UI spinner or something that keeps your users entertained as the inference is being calculated, uh,

**[13:05](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=785s)** you can, uh, still win. Now, uh, knowing your end customer, as I said, is very important. And then the other very important thing is the number of times I see people defining a tool called get current date is infuriating to me.

**[13:20](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=800s)** Like, it is literally, like, import time, time.now. Y- you know, like, just it's a format string. Just throw it in the string. Like, y- you control the prompt.

**[13:30](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=810s)** Um, so, uh, the downside of putting some of that information very high up in the prompt is that your caching, uh, is not as effective. But if you can put some of that information at the bottom of the prompt after the instructions, you can often, uh, get very effective caching.

**[13:45](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=825s)** Um, then there is... Like, I, I, I used to say we should fine-tune, we should do these things. Uh, it turns out I was wrong. As the models have improved and gotten more and more powerful, uh, prompt engineering has proven unreasonably effective for us.

**[14:01](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=841s)** Like, far more effective than I would've predicted. Within, uh, Claude 3.7 to Claude 4, we saw zero regressions. From Claude 3.5 to 3.7, we did see regressions on certain things when we moved the exact same prompts over to some of our, uh, users and some of our evals.

**[14:16](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=856s)** But from 3.7 to 4, we got faster, better, cheaper, more optimized inference in virtually every use case. So it was like a drop-in replacement, and it was amazing. Um, and I'm hoping future versions will be the same.

**[14:30](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=870s)** Uh, I'm hoping we're-- the era of having to adjust your prompt every time a new model comes out is ending. Um, and then finally, it's very important to know your economics.

**[14:38](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=878s)** Like, is this inference gonna bankrupt my company? Um, if you think about some of the cost of, uh, uh, the, the Opus models, you, you know, it may not always be the best thing to run.

**[14:50](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=890s)** Okay. So just in the interest of time, this is another great slide. This is, uh, from Anthropic actually. And, uh, when we think about how to create our evals, the vibe check, the very first thing that you do when you try to create, um, a, uh, a, a test, that vibe check becomes your first eval.

**[15:11](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=911s)** And then you change the data and the stuff that you're sending in, and lo and behold, uh, twenty minutes later, you do have some form of eval set that you can begin running.

**[15:19](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=919s)** And then you can go for metrics. Now, metrics do not have to be a score like a BERT or a, a, a, you know, a benchmark score that is calculated.

**[15:27](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=927s)** They can just be a Boolean. It can just be true or false. Was this inference successful or not? Um, that is often easier than trying to assign a particular value and a particular score.

**[15:37](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=937s)** Uh, and then you just iterate, you know? Keep going. And like I said, speed matters, but UX matters more. You know, this UX orchestration, prompt management, all of this great stuff, uh, is why we end up doing better than, uh, some of our competitors.

**[15:52](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=952s)** And then, you know, one of our customers, CloudZero, uh, we originally built a chatbot for them for you to chat with your AWS infrastructure and get cost out of that AWS infrastructure.

**[16:03](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=963s)** Um, we are now using generative UI in order to render, uh, the information that is shown in those charts. So in, just in time, we will craft a React component and inject it into the, uh, the rendering of the response, and then we can cache those, uh, components and describe in the prompt, "Hey, I made this for

**[16:23](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=983s)** this other user. Maybe it's helpful one day, uh, for some other user's query." And so this generative UI allows the tool to constantly evolve and personalize to the individual end user.

**[16:33](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=993s)** Um, this is an extremely powerful paradigm that is finally fast enough with some of these, uh, models and their lightning fast inference speed. Um, Nature Footage, we covered that earlier.

**[16:44](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1004s)** Uh, there's also knowing your end user, which is we had a customer, uh, that had users in remote areas, and so we would give, uh, text summaries of these PDFs and manuals and things, and that would, uh,

**[16:59](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1019s)** be great, and then they would get the PDF, and it would be two hundred megabytes, you know? And then, so what we found is on the back end on the server, we could take a screenshot essentially of the PDF and just send that one page so that even when they were in low connectivity areas, we could still

**[17:11](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1031s)** send the text summary of the full documentation and instructions, but just send the relevant parts of the PDF without them having to download a two hundred megabyte thing. So that's know your end customer.

**[17:21](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1041s)** We worked with a hospital system, for instance, that, uh, we originally built a voice bot for these nurses. Uh, and it turns out nurses hate voice bots because hospitals are loud and noisy, and the voice transcription is not very good, and you just hear other people yelling, and they preferred a regular old chat interface.

**[17:35](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1055s)** So we had to know our end customers, figure out what exactly they were doing day to day.

**[17:40](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1060s)** And then let the computer do what the computer's good at. Don't do math in an LLM. It is the most expensive possible way of doing math. Um, let the, the computer do its calculations.

**[17:53](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1073s)** And then prompt engineering, I'm not gonna break this down. I'm sure you've seen hundreds of talks over the last two days about the, uh, way to engineer your prompts and everything.

**[18:03](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1083s)** Uh, but one of the things that we like to do, uh, as part of our optimization is to think about the output tokens and the costs that are associated there and how we can make that perform better.

**[18:14](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1094s)** And then finally, know your economics. There's lots of great tools. There's things like prompt caching. There's things like tool usage and batch. Um, batch on Bedrock is a fifty percent off whatever model inference you're trying to make across the board.

**[18:26](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1106s)** And then context management. You can optimize your context. You can figure out what is the minimum viable context in order to get the correct inference, and how can I optimize that context over time.

**[18:36](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1116s)** And this, again, requires knowing your end user, knowing what they're doing, and injecting that information into the model. And also optimizing stuff that is irrelevant and taking it out of the context so that the model has less to reason over.

**[18:48](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1128s)** If you were interested in this and you want to learn more, if you want to talk more, um, I'm always happy to hop on the phone with customers. You can scan this QR code.

**[18:57](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1137s)** We like building cool stuff. Uh, I got a whole bunch of talented engineers who are just excited to go out and build things for customers. So if you have a super cool use case, come at me.

**[19:08](https://www.youtube.com/watch?v=vW8wLsb3Nnc&t=1148s)** All right. Thank you very much. [upbeat music]
