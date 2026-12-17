---
title: "Moondream: how does a tiny vision model slap so hard? — Vikhyat Korrapati"
video_id: "T7sxvrJLJ14"
url: "https://www.youtube.com/watch?v=T7sxvrJLJ14"
upload_date: "2024-11-14"
date_precision: "exact"
duration: "19:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3527
---

# Moondream: how does a tiny vision model slap so hard? — Vikhyat Korrapati

[Watch on YouTube](https://www.youtube.com/watch?v=T7sxvrJLJ14) · uploaded 2024-11-14 · 19:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/T7sxvrJLJ14-moondream-does-tiny-vision-model-slap-so))

## Transcript

**[00:00](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=0s)** [upbeat music] Hi, my name is Vik. I work on a model, an open source vision model called Moondream.

**[00:17](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=17s)** Um, a little bit about myself before I dive into Moondream. Uh, I was at A- AWS for about nine years, um, before I started working on this model. Um, looking at where the stock price is going, I'm not sure if that was the right financial decision, but I'm very happy with the work I'm doing.

**[00:33](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=33s)** Uh, so let's dive into it. We'll talk about Moondream a little bit. Um, it is a tiny vision language model. It's less than two billion parameters, so it can run anywhere, and it's open source, Apache 2.0, so you can use it to do anything.

**[00:49](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=49s)** Um, here's some examples of things you can do with Moondream. You can ask it questions about images, um, you can

**[00:57](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=57s)** caption images, uh, it can detect spe-specific objects inside of images. So here I asked it to tell me where the peak is, and it gives me coordinates. Um, it can count stuff.

**[01:08](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=68s)** It can do all sorts of things. Um, I had the audacity to title my talk, "How can a tiny vision model slap so hard?" So I have to back things up a little bit.

**[01:17](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=77s)** Um, and so here's me doing that. Um, these are two vision, uh, benchmarks, vi-vision qu-question answering benchmarks. One's called VQA v2, the other is called GQA. Um, as you can see, Moondream has been steadily improving over the releases I've made over the last three months.

**[01:33](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=93s)** Uh, I've included a reference line over there for LLaVA 1.5, which is a popular seven billion parameter, uh, vision model. So this shows you that, um, Moondream gives you compare-- performance that's comparable to, uh, models that are about four times bigger than it.

**[01:50](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=110s)** Um, I didn't really set out to build a vision model, um, so I kinda got roped into it. I was originally trying to build a-an application that required an AI agent, so I needed to be able to see what was going on on the user's screen and, um, have it describe what's on the browser page for QA

**[02:06](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=126s)** testing automation. Tried to do this at first with, uh, GPT-4V, but, um, there were too many safety refusals back then. Like, if there was any human being present in the image, it would just refuse to process it.

**[02:19](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=139s)** Um, it was also gonna be really slow and expensive, and so I realized if this is a product I'm trying to build, I really need to have control over the model itself.

**[02:26](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=146s)** So I figured, you know what? How hard can it be? Let me just go try and, um, build this model myself. Now, the task I was trying to perform here was fairly constrained.

**[02:34](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=154s)** Um, I, I just needed to describe s-screens and answer questions about screens, so, um, it, it doesn't need to be generally intelligent. Um, I had a couple of 3090s at home, so I figured I'd train a small version of the model at home and then rent some beefier machines in the cloud to go train a bigger version.

**[02:52](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=172s)** Um, and, uh, once I got done training the small version, I was like, "Hey, this actually works pretty well," so I posted it on Twitter. I thought, "You know what?

**[02:59](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=179s)** I might get 20 likes off of this, and then I'll move on with my side project at the time." Um, it blew up far beyond expectations. I was a little surprised, pleasantly surprised, but surprised nonetheless.

**[03:10](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=190s)** And I immediately started seeing, um, other automated testing companies reach out and be like, "Hey, can I use this to describe browser screens? Um, 'cause this would work really well for us."

**[03:20](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=200s)** Um, as well as other companies. Shout out to our friends at Open Interpreter from Seattle, um,

**[03:26](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=206s)** that basically told us that they were... I figured, you know what? Like, this is getting a lot of traction. Let me pause on the whole automated testing app for a couple of weeks and focus on Moondream and see where it goes.

**[03:37](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=217s)** Um, yeah, so let me dive into a couple of the technical details, um, around what makes the model succeed despite being small. The first thing we did, um, that I think really helped was, um, deciding what problems the model should solve and what it should not solve.

**[03:55](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=235s)** So Moondream wants to be a developer tool. We focus on being really accurate and not hallucinate. Um, it doesn't really have a know-- a lot of knowledge about the world.

**[04:04](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=244s)** So, um, if you ask it to write a poem, it's probably not gonna help you. It's really focused on answering questions, like giving you... helping you understand images. Um, this is really important because it affects the type of data that you use and the sort of benchmarks that you wanna focus on.

**[04:20](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=260s)** Uh, there's a popular vision language model benchmark called MathVista, which measures how good models are at solving math problems. You take a picture of a differential equation, and you see whether the model can solve it.

**[04:30](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=270s)** That was, uh, an example of a non-goal for us because we just want the model to be good at looking at images. The, the most we do is probably generate a LaTeX representation of the problem.

**[04:40](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=280s)** We don't really wanna even attempt to [chuckles] try and solve calculus. Um, it was not pre-trained from scratch. We use, um, um, we, we fuse a vision encoder called SigLIP from Google, uh, with a pre-trained text model called Phi, uh, 1.5 from Microsoft.

**[04:58](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=298s)** Uh, the notable thing over here is Phi-1.5 was also trained on mostly synthetic data, which is very similar to our pipeline, so it works very well. Um,

**[05:07](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=307s)** for this sort of task, pre-training from scratch doesn't really make a difference, uh, as opposed to using pre-trained models, and it is cost prohibitive. So unless you wanna get those brownie points for saying you trained it from scratch, uh, it's probably not worth doing.

**[05:20](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=320s)** We experimented with a bunch of different other models, uh, as they were released, and nothing really made too much of a difference. What does make a difference, though, is, uh, training data.

**[05:29](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=329s)** Um, the latest release of Moondream is trained on around 35 million images, and, uh, the problem is, especially when you're on a budget, like high-quality, multi-modal training data is really hard to come by.

**[05:43](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=343s)** Um, there's companies that, um, there's a lot of companies out there that'll annotate data with humans, um, but it, it's really expensive, and I've heard a rumor recently that they won't even talk to you anymore unless you're willing to sign an upfront seven-figure commitment.

**[05:58](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=358s)** There's a lot of data on the internet, images, alt text pairs. Um, the problem with this is it's often not in the format you want it to be, and it's really noisy, and the noise is really problematic when you're, uh, when, when you're training small models.

**[06:13](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=373s)** Um, and so synthetic data is a way to solve this, uh, where you use that alt text information, process it. It's a bit of an open secret that a lot of people are training on outputs from GPT-4.

**[06:24](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=384s)** Um, you probably don't want to do that. Um, besides being questionable in terms of, terms of use, uh, it's often not helpful. GPT-4 is a very powerful model. It has reasoning capabilities and knowledge that your small model is never going to be able to get.

**[06:39](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=399s)** And so when you train it on GPT-4 outputs, what it learns instead is to hallucinate. It's gonna generate plausible-sounding outputs that include details that it cannot possibly memorize, uh, and so you end up in trouble.

**[06:51](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=411s)** So, um, this is a little important. I'm going to go a little more technically detailed for a couple of minutes to dive into how to do synthetic data, so bear with me for a sec.

**[06:59](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=419s)** We'll pop back up. Um, here's an example of how not to, not to do it. Uh, COCO is a dataset. It has around two hundred K images. Each image has five short descriptions and a bunch of, uh, object annotations, uh, with like, "Hey, there's a bicycle at these coordinates," and whatnot.

**[07:14](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=434s)** Um, and let's say you wanna take those short descriptions and these an-- these object annotations and generate more detailed captions that include the union of all the information present over here.

**[07:22](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=442s)** If you just naively call GPT-4, uh, with this information, uh, it generates this. Not important to read all of it, uh, but there's, uh, two important things to note.

**[07:31](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=451s)** The first is that, um, it hallucinates. It says, uh, in the second paragraph, there's a person near the right side of the harbor. I, I think there's, like, a person way back the...

**[07:43](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=463s)** There's, like, five pixels there that may be a post. It may be a person. We don't really know. That's because the object annotations were bad, but besides that, like, um, the model is also taking a lot of creative liberties over here, like saying there's five yachts standing out from the rest and whatnot.

**[07:57](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=477s)** Um, and so this is, uh... You need to do a little more pre-processing of your data before you feed it to the model. Um, here's another example. There's a dataset from Google called Localized Narratives.

**[08:09](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=489s)** Um, the task annotators here, uh, annotators are given here is, um, verbally describe this image, and as you're describing the image, uh, hover your mouse over the part of the image that you're describing.

**[08:20](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=500s)** So it's nice in that it encourages people to create really detailed descriptions that capture spatial positioning, um,

**[08:26](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=506s)** in the image. So for example, here it says the girl in the front is playing the guitar and whatnot, and spatial reasoning is something that vision language models typically tend to struggle with.

**[08:35](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=515s)** Um, I ended up having to build a fairly sophisticated data processing pipeline to get really good results with this. Um, not really important to dive into the details over here, but the important thing to note is, A, it gets really expensive.

**[08:47](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=527s)** Um, each image ends up being twenty LLM calls, and the LLM here is Mixtral 8x7B, so it gets pretty expensive. Um,

**[08:57](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=537s)** b-but it was necessary. Uh, the training data is the biggest needle mover in terms of model performance, and because of this, uh, I'd say we spent, like, maybe one or two orders of magnitude more compute on generating training data than actually training the model itself.

**[09:12](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=552s)** Um, a couple-- So yeah, this particular dataset we've open-sourced. It's, uh, available on Hugging Face. Here's an example of the type of questions it generates for this image. Um,

**[09:24](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=564s)** the-- there's an interesting question towards the end: What theory does the kid have about the existence of pleasure in the image? I'll talk about that in a sec. But basically you wanna generate a few distractor questions so the model knows to not always agree with the question that the user is ask-- is asking.

**[09:40](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=580s)** Um, so yeah, a couple of the challenges involved in working with synthetic data. Um,

**[09:45](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=585s)** there was an interesting incident I had, uh, early on where a user was like, "Hey, I asked a relatively simple question. Why can't the model answer this?" Um, and when I looked at it, it turned out that they didn't capitalize the first letter in their question, and the model had never seen anything like that during training.

**[09:59](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=599s)** So I was like, "What do I do over here?" Um, and so it's really important for you to make sure that your training data has the, the same rough distribution as your real-world query.

**[10:09](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=609s)** So ended up adding, like, an extra step where we artificially inject, like, capitalization issues and typos and whatnot into the model before training it. Um, there's also this risk of what we call model collapse, where your model has biases inherent to it.

**[10:23](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=623s)** So for example, if you try to ask Mixtral to generate distractor questions, "Hey, just, uh, generate a question that's completely irrelevant to the image," it'll always generate something about dinosaurs and aliens.

**[10:32](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=632s)** And so if you train your model on that, it'll instead learn, uh, to say, uh, "Hey, if the question is about dinosaurs and aliens, always say no," which doesn't really help.

**[10:41](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=641s)** Um, and so there you need to in-inject, like, some entropy into the process of generating synthetic data to avoid this. Uh, in the case of synthetic captioning, you can do something like, "Hey, describe this image," but also consider the alt text on the image, which may be noisy, may be irrelevant, but if it is relevant, use relevant

**[10:55](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=655s)** facts from that. Uh, and that tends to help a lot.

**[11:00](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=660s)** All right, so popping back up, um, there were a couple of important learnings I had over the last three months, uh, that I would like to share with all of you.

**[11:12](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=672s)** Uh, the first was, um, the community was really critical in this whole journey. Seeing that original engagement that we got, uh, from the Moondream release helped me realize that, hey, maybe this is more valuable than that QA testing application that I was working on, 'cause a lot of people have a need for this to build applications like

**[11:29](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=689s)** that. Uh, coming from an enterprise-ish company, uh, it's been really valuable. It's been refreshing to be able to just talk to customers directly, like send someone a Twitter DM and be like, "Hey, just saw you're looking for this.

**[11:43](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=703s)** What do you think?" Um, but it's also helped us connect with a lot of partners, mentors, and get a lot of support from the community.

**[11:50](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=710s)** Being open source was critical. I kinda didn't really have a choice over here because the competition was free, so [chuckles] what am I gonna do? Um, but when you're in the dev tool space, it is pretty important.

**[12:01](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=721s)** Uh, open source is important to a lot of developers. They would like to have the ability to run it in different environments. Um-

**[12:09](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=729s)** It's also pretty important for a lot of enterprise users. In a lot of cases, they don't really want to run the software themselves, but having the option is very important to them because, uh, they've had-- most enterprises have had situations where a vendor goes out of business or decides to, um,

**[12:26](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=746s)** screw them in some other capacity. Um, it's also been really critical for engagement for us. We've had a lot of people in the community help out port it to different platforms, run in-- run the model in the web browser and whatnot.

**[12:36](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=756s)** So it's been pretty valuable for us. Um, this one is a little controversial. I'm not sure everyone agrees with this, but I feel pretty strongly that safety guardrails should be implemented at the application layer, not baked into the model itself.

**[12:54](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=774s)** Um, this was one of my learnings from my first attempt to build a QA testing application with GPT-4V. Um, it made no sense for that application to reject pictures of any picture that contain a human being.

**[13:06](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=786s)** I understand why they felt it was important. Um,

**[13:10](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=790s)** dev tools are kind of B to-- B2B, not B2C, so it's important to make it easy for developers to decide what guardrails they want and implement it in their model as opposed to just deciding it for all users.

**[13:22](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=802s)** Uh, I'm not saying this is not important at all. Uh, kind of makes sense if you're trying to build an assistant to bake that stuff right directly into the model.

**[13:28](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=808s)** But when you're building for developers, makes, makes, makes less sense.

**[13:33](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=813s)** Um, yeah, I believe pretty strongly now that tiny models are gonna run the world. Um, in computer vision more so perhaps than in text models, efficiency is really important.

**[13:47](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=827s)** Um, in a lot of cases, you're really worried about cost because you're processing video, and thirty frames a second at seven-tenths of a cent per second adds up very quickly and [chuckles] doesn't give you a lot of room to work with.

**[14:01](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=841s)** But there's also situations where you're really worried about privacy, uh, or latency, and therefore you wanna run the model really close to where decisions need to be made. Um, which is not to say big models are not useful.

**[14:13](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=853s)** I think they're very useful. I just think that we'll mostly be running them in our development environments, maybe for generating training data. Um, but the artifact that you're gonna want to deploy is most likely going to be a smaller model.

**[14:27](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=867s)** Um, another thing that was a little surprising to me was looking at the different things people were doing with Moondream. There were a lot of people building net-- new applications that weren't possible to do before because the model can understand language as well as images.

**[14:47](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=887s)** But there were also a lot of people doing traditional computer vision things with, um, with the model. It's like, is there a person in the scene or, uh, is there something suspicious going on?

**[14:57](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=897s)** Tell me where the, uh, where the, where the bus is in this picture of, uh, from a road camera. Um,

**[15:05](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=905s)** all of which was possible to do before we had transformers, like just train a YOLOv3 model or whatnot. The thing that was, uh... Yeah. The lesson I took, I took from this was, uh, prompting is a much better developer experience than having to train a custom model.

**[15:20](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=920s)** And so for a lot of developers that would be interested in incorporating vision into their applications, um, before they'd be like, "You know what? It's not worth me spending two weeks learning how to, like, collect data and annotate it and train my own custom model."

**[15:35](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=935s)** Um, giving them the option to say, "Hey, for fairly cheap, you can just in English describe what you want extracted from this image," um, makes it something that they actually consider doing it, doing now.

**[15:48](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=948s)** All right, um, I think I'm a little ahead of time, so I'm excited to maybe do a live demo if the demo gods smile upon me, but we'll see.

**[15:55](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=955s)** Um, in conclusion, uh, yeah, where is Moondream going? We're, we're not AGI people. I'm really focused on making it really easy for developers to build amazing applications with vision.

**[16:09](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=969s)** Um, there's a bunch of model improvements that I'm working on right now. Um, I'll talk about some. Um, right now we use 729 tokens to represent an image, so you can only really send one image to the model at a time.

**[16:22](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=982s)** Uh, we're working on giving users the option to, like, give a more compressed representation to the, to the model, um, which makes sense if you're not trying to read text or something from the image.

**[16:29](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=989s)** If you're just trying to do classification or whatnot, that makes the model run a lot faster, which is important, especially if you're on CPU (as opposed to GPUs), which can't do as much.

**[16:37](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=997s)** Um, CPUs can't do as much parallel compute, and so that sort of thing ends up being really important.

**[16:43](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1003s)** Um, we've also just raised a seed round, um, from Physis, Ascend, and also the GitHub Fund, which I forgot to include in the slide. Sorry, GitHub. Um,

**[16:55](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1015s)** this means more GPUs, but more importantly, it means I can finally get some sleep because we're able to get a couple more people to join the team. Uh, if you're interested, please reach out.

**[17:03](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1023s)** We have a contact email on the website, or just hit me up on Twitter. Uh, we also have an exciting release coming up later this summer that I'm super pumped for, so stay tuned.

**[17:13](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1033s)** Um, I think that's about it. So I have a couple of minutes left, I think, so I'm gonna try doing something that may not be the wisest idea, but we'll see how it goes.

**[17:30](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1050s)** All right, uh, I've turned the Wi-Fi off. This whole thing is running locally.

**[17:37](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1057s)** Um, so what this is gonna do is, like, um, start

**[17:41](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1061s)** taking my webcam in, and it's gonna use Moondream in a, in an infinite loop to describe what it sees,

**[17:48](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1068s)** and we can ask it different questions. So we'll see how that goes. [audience applauding] [chuckles]

**[18:06](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1086s)** And yeah, you can ask it different things. Uh, so let's say, "Is the person wearing glasses?" Um, you do have to tell the model to answer briefly if you want a yes or no.

**[18:18](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1098s)** Otherwise, it gives you, like, a, um... "Answer with a single word." Let's try that.

**[18:27](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1107s)** Yes. Okay, I'll take them off and... I can't see it. [laughs] [audience laughing]

**[18:35](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1115s)** Let's see. [laughs] Did it get it? [audience laughing] [audience applauding] Can you point it at us? Let's do that. I'll go back to the old prompt.

**[18:48](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1128s)** How many people? [laughing] Hey. [audience cheering]

**[19:03](https://www.youtube.com/watch?v=T7sxvrJLJ14&t=1143s)** All right. Well, that was it for me. Thank you all. [upbeat music]
