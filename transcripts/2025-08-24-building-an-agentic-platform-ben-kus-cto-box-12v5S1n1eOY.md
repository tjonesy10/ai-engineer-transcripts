---
title: "Building an Agentic Platform — Ben Kus, CTO Box"
video_id: "12v5S1n1eOY"
url: "https://www.youtube.com/watch?v=12v5S1n1eOY"
upload_date: "2025-08-24"
date_precision: "exact"
duration: "19:06"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4092
---

# Building an Agentic Platform — Ben Kus, CTO Box

[Watch on YouTube](https://www.youtube.com/watch?v=12v5S1n1eOY) · uploaded 2025-08-24 · 19:06 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/12v5S1n1eOY-building-agentic-platform))

## Transcript

**[00:00](https://www.youtube.com/watch?v=12v5S1n1eOY&t=0s)** [on hold music] Hello.

**[00:16](https://www.youtube.com/watch?v=12v5S1n1eOY&t=16s)** Um, so I'm Ben Kus. I'm CTO of Box, and I'm going to talk today about our journey of, uh, through AI and in particular our AI agentic journey. Um, and, uh, if you don't know much about Box, uh, a little bit of background.

**[00:31](https://www.youtube.com/watch?v=12v5S1n1eOY&t=31s)** Um, so at Box, we are, um, a unstructured content platform. Uh, we've been around for a while, um, more than fifteen years and, um, our-- we very much concentrate on large enterprises.

**[00:43](https://www.youtube.com/watch?v=12v5S1n1eOY&t=43s)** So, uh, we've got, uh, over one hundred and fifteen thousand enterprise customers. We've got, uh, two-thirds of the Fortune five hundred and, um, our job really is to bring everything you'd want to do with your content to these customers and to provide them all the capabilities they might want.

**[00:58](https://www.youtube.com/watch?v=12v5S1n1eOY&t=58s)** In many cases, uh, for AI, many of these customers, their first AI deployment was actually with Box because, um, of course, many enterprises, uh, worry a lot about data concern-- security concerns and worry about data leakage with AI, make sure to do safe and secure AI, and this is one thing that we, uh, have specialized in over

**[01:15](https://www.youtube.com/watch?v=12v5S1n1eOY&t=75s)** time. Um, but the way that we think about, um, AI is at a platform level. So, um, we have sort of the historic version of Box, which, um, has the idea of the global infrastructure, sort of everything you need to manage and maintain content at scale.

**[01:29](https://www.youtube.com/watch?v=12v5S1n1eOY&t=89s)** We've got over an exabyte of data. We have an awful lot of, of, uh, hundreds of billions of, of files that our customers have trusted us with, um, and we have the natural way to protect them, in addition to the type of services that you provide when you're an unstructured data platform.

**[01:41](https://www.youtube.com/watch?v=12v5S1n1eOY&t=101s)** But then for the last few years, um, one of the key things we've been investing in has been in AI on top of the platform, and I'm here to tell you a bit about our journey here.

**[01:51](https://www.youtube.com/watch?v=12v5S1n1eOY&t=111s)** So, um, we started our journey in two thousand, uh, twenty-three, uh, w- shortly after, uh, AI became sort of production ready from a generative AI sense. And everything I'm talking about here today will be generative AI, of course.

**[02:03](https://www.youtube.com/watch?v=12v5S1n1eOY&t=123s)** So, um, we ended up with a set of features, things like Q&A across documents, things like being able to extract data, things like being able to do AI-powered workflows.

**[02:11](https://www.youtube.com/watch?v=12v5S1n1eOY&t=131s)** Happy to talk about these in general, but, um, today I'm gonna focus on one aspect of, uh, the features that we built, which is the idea of data extraction.

**[02:20](https://www.youtube.com/watch?v=12v5S1n1eOY&t=140s)** This is the idea of taking structured data from your unstructured data and, and using that in an enterprise setting. Um, and partly I'm going to, uh, focus on this one because this is interestingly like maybe the least agentic sort of, um, thing that you might think of when you're, uh, thinking about these other examples about how you

**[02:37](https://www.youtube.com/watch?v=12v5S1n1eOY&t=157s)** interact with AI. This is much less like a standard chatbot-style integration. But, uh, what we learned and what I'll tell you about is how you-- the concepts of agentic, uh, uh, capabilities applies well beyond just sort of, uh, e-end user interactions.

**[02:54](https://www.youtube.com/watch?v=12v5S1n1eOY&t=174s)** So, um, we'll be talking about data extraction for a moment. Just a quick background. When we talk about metadata or data, we talk about the things in unstructured data, be it documents, be it contracts, be it project proposals with anything, that then turns into structured data.

**[03:09](https://www.youtube.com/watch?v=12v5S1n1eOY&t=189s)** Uh, this is a very common challenge in, in enterprises, is that they have, like ninety percent of their data is unstructured, ten percent of their data is in databases, structured data.

**[03:18](https://www.youtube.com/watch?v=12v5S1n1eOY&t=198s)** Um, and, uh, and historically there has been this, this challenge that, like, it was kind of hard to, to utilize this. So many, many inter-- many customers have, for a very long time, wished they had better ways to automate their unstructured data.

**[03:30](https://www.youtube.com/watch?v=12v5S1n1eOY&t=210s)** And there's a lot of it, and it's really critical. In some cases, it's the most critical thing in an enterprise. So, um, uh, the things you do with it would be to like, uh, um, query your data, being able to kick off workflows, being able to do, um, just a, a better search and filtering across all of

**[03:45](https://www.youtube.com/watch?v=12v5S1n1eOY&t=225s)** your data. And so, so this, like, uh, the prototypical example, this is something like a contract where you have an authoritative unstructured piece of data, but then also, uh, the, the key fields in there are, are very important.

**[03:57](https://www.youtube.com/watch?v=12v5S1n1eOY&t=237s)** So, um, this is not a new thing. For many, many years, uh, the world, uh, for Box included, has been interested in pulling out unstructured-- uh, structured data from unstructured data.

**[04:08](https://www.youtube.com/watch?v=12v5S1n1eOY&t=248s)** And, um, there were a lot of techniques to do this, and there, there's a whole industry. If you ever heard of IDP, this is like a, a multibillion-dollar industry whose job in life was to do this kind of, of, of, uh, extraction.

**[04:19](https://www.youtube.com/watch?v=12v5S1n1eOY&t=259s)** But it, it was really hard. You had to build these specialized AI models. Uh, you had to, like, focus on specific types of content. You had to have this huge corpus of training data.

**[04:28](https://www.youtube.com/watch?v=12v5S1n1eOY&t=268s)** Oftentimes, you need to build-- get custom vendors or custom, uh, uh, ML models that you make, and it was quite brittle. And to, to the point, not a lot of companies ever thought about automating most of their most-- uh, their, their critical unstructured data.

**[04:40](https://www.youtube.com/watch?v=12v5S1n1eOY&t=280s)** So this was sort of the state of the industry for a very long time. Like, uh, just, um, don't bother trying too hard with unstructured data. Do everything you can to get it in, in some sort of structured format, but don't try to too, too hard to deal with unstructured data, until generative AI came along.

**[04:56](https://www.youtube.com/watch?v=12v5S1n1eOY&t=296s)** And so this is where our, our journey, uh, sort of begins with AI, uh, is for a long time, we've been using ML models at different, uh, in different ways.

**[05:04](https://www.youtube.com/watch?v=12v5S1n1eOY&t=304s)** And we, we-- it in-- and the first thing that we tried, um, when confronted with, uh, sort of a GPT-2, GPT-3 style of, of, of, uh, of AI models is that you just say, "Uh, I have a question for you, AI model.

**[05:18](https://www.youtube.com/watch?v=12v5S1n1eOY&t=318s)** We-- can you extract this kind of data?" And in the sa-- and, and as we mostly all know is, is, is, uh, AI is not only great at, um, generating, uh, uh, content, it's also great at understanding the nuances of content.

**[05:30](https://www.youtube.com/watch?v=12v5S1n1eOY&t=330s)** So this, uh, so what we did, we, we first started out with, uh, um, some, some, uh, a preprocessing, you know, doing sort of, um, OCR steps, classic ways to do this, um, and then being able to then say, "I want to extract these fields," standard AI calls, single shot or with some, some decoration of the, on

**[05:49](https://www.youtube.com/watch?v=12v5S1n1eOY&t=349s)** the prompts. Um, and this worked great. This was amazing. This was something where suddenly a standard generic off-the-shelf AI model from multiple vendors could outperform even the best sort of models that you had seen in the past.

**[06:04](https://www.youtube.com/watch?v=12v5S1n1eOY&t=364s)** Uh, and, uh, we supported multiple models just in case, and then it got better and better. This was wonderful. So this was flexible. You could do it across any kind of data.

**[06:11](https://www.youtube.com/watch?v=12v5S1n1eOY&t=371s)** You could-- It performed well. Um, it was, uh, uh, yes, you did have to do OCR and pre-process it, but that was straightforward. And so we were just thrilled.

**[06:20](https://www.youtube.com/watch?v=12v5S1n1eOY&t=380s)** This was like, uh, for us, it was like this is, this is, this is a new generation of, of, of AI. And, um, and interestingly, we would go to our customers and say, "We can do this across any data," and then they would give us some, and it would work.

**[06:31](https://www.youtube.com/watch?v=12v5S1n1eOY&t=391s)** And then we'd be like, "Great, AI models are awesome." Until they said, "Oh, now, uh, now that you do that well, and I, I get it, now what about this one?

**[06:39](https://www.youtube.com/watch?v=12v5S1n1eOY&t=399s)** What about this 300-page lease document with 300 fields? What about this really complex, uh, set of digital assets, and you want to give these really complex questions associated with it.

**[06:48](https://www.youtube.com/watch?v=12v5S1n1eOY&t=408s)** What about I wanna do not just extract data, I wanna do risk assessments and things that are these, like, more complex fields?" You start to realize, huh, like this-- As a human, when I-- if you ask me that question, I'm struggling to answer it, um, and then in the same way, the AI sort of struggled to, to

**[07:01](https://www.youtube.com/watch?v=12v5S1n1eOY&t=421s)** answer it. So, um, suddenly, uh, we ended up, uh, with, um, m-more complex documents.

**[07:09](https://www.youtube.com/watch?v=12v5S1n1eOY&t=429s)** Um, also, OCR is just a hard problem. Uh, like, like there's no seemingly, like, no end of, of, uh, heuristics and tricks that you do on, on OCR to get it right.

**[07:18](https://www.youtube.com/watch?v=12v5S1n1eOY&t=438s)** So I've got a scanned document. Somebody writes stuff in it. Somebody crosses stuff out. It's just hard. Um, and then, and then, um, for people who have dealt with, like, things like different file formats, PDFs, like, um, it, it, it's a challenge.

**[07:30](https://www.youtube.com/watch?v=12v5S1n1eOY&t=450s)** So whenever the OCR broke, it would just naturally give bad info to the AI. And then, um, languages were a big pain. Um, and, and so we started getting more and more challenges as we have an international set of customers across different use cases.

**[07:42](https://www.youtube.com/watch?v=12v5S1n1eOY&t=462s)** Um, also, there was a clear limit to the AI in terms of how much it could handle the, uh, attention to so many different fields. So if you say, "Here's 10 fields, here's a 10-page document.

**[07:53](https://www.youtube.com/watch?v=12v5S1n1eOY&t=473s)** Figure it out," they're great. They're-- Most of them are great. If you say, "Here's a 100-page document, and here's 100 fields that are each of them complex with separate instructions," then they-- it loses track.

**[08:03](https://www.youtube.com/watch?v=12v5S1n1eOY&t=483s)** And, and I have sympathy because people would lose track too. And so, um, this became very problematic because if you want high accuracy in an enterprise setting, like, you-- this just starts to not work.

**[08:14](https://www.youtube.com/watch?v=12v5S1n1eOY&t=494s)** Um, and then also just like, well, what is accuracy? What does it mean? In the old ML world, they give you confidence scores, that .865 is this one versus-- And then, of course, large language models don't really know their own accuracy.

**[08:25](https://www.youtube.com/watch?v=12v5S1n1eOY&t=505s)** So we would implement things like LLM-as-a-judge, and we'd come back and tell you, like, "Here's your extraction. Also, we're not quite sure this is right." And, and then our enterprise customers would kind of be like, "Well, that's helpful to know, but, like, I want it to work right, not just you tell me it doesn't work right."

**[08:40](https://www.youtube.com/watch?v=12v5S1n1eOY&t=520s)** And so this became this kind of set of challenges that, that, that, um, we, we, we focused on. And so customers were looking for speed. They were looking for affordability.

**[08:47](https://www.youtube.com/watch?v=12v5S1n1eOY&t=527s)** They were making this work. They were saying, "If AI is this future awesome thing, then like, you know, show it to me." And so-- And on these more complex documents.

**[08:55](https://www.youtube.com/watch?v=12v5S1n1eOY&t=535s)** So at this point, we kind of hit our, our despair moment. Um, our-- We thought LLMs were the solution to everything. We thought that, like, we could have these AI models that worked, but, um...

**[09:05](https://www.youtube.com/watch?v=12v5S1n1eOY&t=545s)** And we actually struggled, like, what do you do now? How do you fix this? And I know, let's just wait until, uh, the next, uh, Gemini model or, uh, you know, OpenAI seems to be on top of this, so, like, wait till the next one, which is part of it, right?

**[09:16](https://www.youtube.com/watch?v=12v5S1n1eOY&t=556s)** The models do get better. But, um, the fragility of the architecture was one that was, uh, we weren't really going to be able to solve on our own. So, um, naturally, uh, one of the answers, uh, that we were-- came up with was, um, bringing agentic approaches to everything that we do.

**[09:35](https://www.youtube.com/watch?v=12v5S1n1eOY&t=575s)** And this is really the, the-- one of the key things that, um, I want to sort of bring out in this session is that, um, it certainly was not obvious that the way to fix all these problems in something like data extraction was to do agentic style of interactions.

**[09:48](https://www.youtube.com/watch?v=12v5S1n1eOY&t=588s)** And when I say agentic, I mean an AI agent that does something like this, uh, amount of instructions, objectives, uh, uh, with the model background, uh, tools. We can make, have secure access.

**[09:58](https://www.youtube.com/watch?v=12v5S1n1eOY&t=598s)** Of course, it has memory from the purposes of, of advancing and being able to look up information inside of, of, of the system, but also with a, uh, full, uh, directed graph.

**[10:09](https://www.youtube.com/watch?v=12v5S1n1eOY&t=609s)** So the ability to orchestrate it to be able to do things like where you say, "Do this, then this, then this." Either it comes up with its own plan, or we actually can orchestrate it ourselves because we have knowledge of what we want it to do.

**[10:18](https://www.youtube.com/watch?v=12v5S1n1eOY&t=618s)** And this was, for us, um, I mean, it's controversial. Like, it was like our engineers were like, "What are you talking about? Like, uh, let's just make the OCR better.

**[10:25](https://www.youtube.com/watch?v=12v5S1n1eOY&t=625s)** Like, uh, like, let's just add another step somewhere. Like, let's just add a post-processing, uh, reg-regular expression checks." And then, and then, of course, everybody always like, "I have a way to do this, um, based on the old way of doing this.

**[10:36](https://www.youtube.com/watch?v=12v5S1n1eOY&t=636s)** Why don't we make, train an ML model? Like, why don't we fine-tune?" And then, and then, and, and so suddenly all of the genericness of it would be-- get lost in this process.

**[10:44](https://www.youtube.com/watch?v=12v5S1n1eOY&t=644s)** So, um, we came up with a mechanism which was a, uh... So this is, uh, think of like kind of LangGraph style of agentic, uh, capabilities. And, um, so we still-- We went, uh-- We still had the same inputs and outputs.

**[10:59](https://www.youtube.com/watch?v=12v5S1n1eOY&t=659s)** In document with fields, out answers. However, the approach was an agentic approach. And so, um, you know, we played with all the models, uh, reflecting, uh, back and forth and criticism, uh, being able to, uh, uh, separate it in multiple d- uh, tasks, uh, to be able to have different multi-agent systems work on this.

**[11:18](https://www.youtube.com/watch?v=12v5S1n1eOY&t=678s)** And we ended up with something like this, where you have a step where you prepare the fields, you go through, you group the fields. We learn quickly that, like, if you-- if there's, like, a set of fields that are like customers, uh, from a contract and then are like, uh, like parties, and then somewhere else, there's like

**[11:30](https://www.youtube.com/watch?v=12v5S1n1eOY&t=690s)** addresses of the parties, like you need the AI to handle those together. Otherwise, it's like you have three parties and two sets of addresses which don't ma-m- uh, match.

**[11:39](https://www.youtube.com/watch?v=12v5S1n1eOY&t=699s)** So we, so we had to break up intelligently the set of fields. We had to go through, and we had to, um, uh, like, uh, uh, do multiple queries on a document.

**[11:47](https://www.youtube.com/watch?v=12v5S1n1eOY&t=707s)** Then after we got that, we would then ha- use a set of tools to, to check and to double-check the results. In some cases, we use OCR. We would then double-check it by looking at pictures of the pages, um, and, and, and, and using multiple models.

**[11:58](https://www.youtube.com/watch?v=12v5S1n1eOY&t=718s)** Sometimes they vote, and they're like, "Wow," like, "this is a hard question." Three, three models from different vendors. Uh, you-- Two of them think this is the answer. That one's probably a good answer.

**[12:06](https://www.youtube.com/watch?v=12v5S1n1eOY&t=726s)** Um, and then on to the idea of the LLM-as-a-judge, not just a judge to tell you that this is a, um, this is the answer, but a judge to tell you, uh, "Hey, uh- Here's some feedback.

**[12:17](https://www.youtube.com/watch?v=12v5S1n1eOY&t=737s)** Keep trying. Now, of course, this takes a little bit longer, um, but, uh, this is something that then leads to the kind of accuracy that you'd want overall. And so for us, this was the, um, the, uh, uh, the architecture that then helped us solve a, a, a set of problems.

**[12:32](https://www.youtube.com/watch?v=12v5S1n1eOY&t=752s)** And it became, um, interesting because every time there was a new set of challenges, the answer was not rethink everything or let's then try like a whole new set of like, "Oh, you know, give us six months and, and we'll come with a new idea."

**[12:44](https://www.youtube.com/watch?v=12v5S1n1eOY&t=764s)** But, uh, I wonder if we change that prompt on that one node, or I wonder if we add another double-check at the end, then we can actually start to solve this problem.

**[12:51](https://www.youtube.com/watch?v=12v5S1n1eOY&t=771s)** So we bring the power of AI intelligence to help us then solve something that we used to think of as a standard function.

**[12:58](https://www.youtube.com/watch?v=12v5S1n1eOY&t=778s)** Um, and then not only that, it, it helped us in other ways. Like, so we-- we're naturally as an unstructured content store, like one of the first things you always see people, if I was like, "Can give you a demo right now," it's, "I have a bunch of, of documents.

**[13:08](https://www.youtube.com/watch?v=12v5S1n1eOY&t=788s)** I have a question." And, and we had the same thing, we had a judge and it would be like, it would tell us like, "Oh, that was a good answer or that wasn't."

**[13:13](https://www.youtube.com/watch?v=12v5S1n1eOY&t=793s)** And then why not just if it's not a good answer, we'll take another beat and, and tell the AI like, uh, try again. Before you tell the user this answer, like, I want you to, um, uh, like reflect on it for a second.

**[13:25](https://www.youtube.com/watch?v=12v5S1n1eOY&t=805s)** And this kind of thing just leads to higher accuracy and then it also leads to much more complexity. So we just announced our deep research capabilities on your content.

**[13:33](https://www.youtube.com/watch?v=12v5S1n1eOY&t=813s)** So in the same way that like OpenAI or Gemini does deep research on the internet, we let you do deep research on your data in Box. It would look something like this.

**[13:40](https://www.youtube.com/watch?v=12v5S1n1eOY&t=820s)** So this would be like roughly the, the directed graph that you'd have where you'd go through, you know, first we search for the data, kind of do that for a while, figure out what's relevant, double-check, then make an outline, kind of prepare a plan, go through, um, um, make, make a, a process.

**[13:53](https://www.youtube.com/watch?v=12v5S1n1eOY&t=833s)** And this is all agentic. Thank you. And it-- and, and this kind of thing wouldn't really be possible if we hadn't kind of laid the fra-- the framework of having an agentic foundation overall.

**[14:03](https://www.youtube.com/watch?v=12v5S1n1eOY&t=843s)** So, um, I will leave you with, uh, these, uh, a few lessons learned here. Um, so this is based on our time in the last two years. Um, the first is, uh, that, um, it, it wasn't obvious to us at first, but the agentic, uh, abstraction layer from an architecture perspective is actually quite clean.

**[14:22](https://www.youtube.com/watch?v=12v5S1n1eOY&t=862s)** It is, it is very, um-- Once you start to think this way, it is very natural to think, "I'm going to run an intelligent workflow, an intelligent directed graph powered by AI models in every step to be able to accomplish a task."

**[14:33](https://www.youtube.com/watch?v=12v5S1n1eOY&t=873s)** Not everything, but sometimes that's a great, that's a great approach. And this, and this is independent of some-- of a high scale set of, of, uh, sort of distributed system design.

**[14:42](https://www.youtube.com/watch?v=12v5S1n1eOY&t=882s)** And, and both are important. Like at some point you have to deal with, you know, a hundred million documents a day. At the sa-- other point you have to deal with that one.

**[14:48](https://www.youtube.com/watch?v=12v5S1n1eOY&t=888s)** And so be-being able to separate these two systems into like somebody who thinks about the agentic framework and somebody who thinks about the, the how to s-- uh, scale a generic process is this is, this is very helpful to keep these distinct.

**[15:00](https://www.youtube.com/watch?v=12v5S1n1eOY&t=900s)** Um, also it's just easy to evolve. Like, uh, in that deep research example, one of our biggest-- We, we, we did it and then it worked really well except for the output was kind of sloppy.

**[15:08](https://www.youtube.com/watch?v=12v5S1n1eOY&t=908s)** And so we were like, "Ah, I guess we gotta re-redesign the whole thing," or add another node at the end to say, "Summarize this and according to this," and it would just f-take that in and just redo the output.

**[15:18](https://www.youtube.com/watch?v=12v5S1n1eOY&t=918s)** Took not that long to fix. And this was something that was not obvious to me until later, which is that, um, if you're going to be using, um, a agentic, uh, uh, AI with a team who's been around for a while, like you start to need to get them to think about agentic first kind of thinking, AI

**[15:34](https://www.youtube.com/watch?v=12v5S1n1eOY&t=934s)** first thinking. And one way to do that is to, um, let them build something so that they can start to think, "Oh, like this is not only how we can build more things," but also because we're also a platform for our enterprise customers, they can think about how to make it better, make it better for them.

**[15:47](https://www.youtube.com/watch?v=12v5S1n1eOY&t=947s)** So things like, uh, really doubling down on the idea of, um, we, we publish MCP servers, what are the tools like for them? What can we do to make it easier?

**[15:56](https://www.youtube.com/watch?v=12v5S1n1eOY&t=956s)** How can we do our agent-to-agent communications, and so on.

**[15:59](https://www.youtube.com/watch?v=12v5S1n1eOY&t=959s)** So, um, this is, uh, all kind of summed up with is if you're confronted with a challenge, the lesson that we learned is that if it's plausible that an, a set of AI models, uh, could he-help you solve that problem, then you should build this AI agentic architecture early.

**[16:16](https://www.youtube.com/watch?v=12v5S1n1eOY&t=976s)** If I go back in time, I would wish to have done this sooner because then we'd kind of be, uh, have been able to continue to take advantage of that.

**[16:22](https://www.youtube.com/watch?v=12v5S1n1eOY&t=982s)** Um, and so that's my, uh, that's my journey and that's my, my, my lessons for you.

**[16:27](https://www.youtube.com/watch?v=12v5S1n1eOY&t=987s)** Uh, so thank you. [clapping] Uh, Ankur, are we, um...

**[16:36](https://www.youtube.com/watch?v=12v5S1n1eOY&t=996s)** Two minutes? Okay. So, um, if anybody-- What?

**[16:39](https://www.youtube.com/watch?v=12v5S1n1eOY&t=999s)** Yeah.

**[16:39](https://www.youtube.com/watch?v=12v5S1n1eOY&t=999s)** Two questions. Okay. If anybody has any questions, I'm happy to answer them.

**[16:45](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1005s)** Is this available as API?

**[16:45](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1005s)** Uh, question being is this available as API? Yes. Um, so we're very API-first oriented, so we have an agent API that you can call upon these agents to do things and give them the arguments.

**[16:53](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1013s)** So yes, uh, we, we, we provide, uh, uh, the, the agent, uh, just APIs across everything and tools, um, to, to call our, our APIs.

**[17:06](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1026s)** Um.

**[17:07](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1027s)** One question.

**[17:09](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1029s)** Okay.

**[17:10](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1030s)** Were you primarily just evaluating your agents with LLM as a judge or are there other ways makes when you start using a more manual approach as well?

**[17:19](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1039s)** Um, in terms of evaluating our agents, uh, and how do we do that? Um, so we, we not only use, uh, LLM as a judge, but we also create an eval set.

**[17:25](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1045s)** So we have our standard set of eval sets. Um, and then we've learned that, um, since the AI gets so, so good over time, we created a challenge set of, of eval sets too, so that we can better explore like things that not everybody asks, but if they did, it would be really hard.

**[17:36](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1056s)** And then that way you can better decide on whether or not you're not only prepared for now, but as people get more challenging things, we, we, we know that we can grow across that.

**[17:44](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1064s)** So a mixture of eval sets plus LLM as a judge, plus the idea of just having people give feedback. We, we have limited ability to look as an enterprise company what happening, but the, the, the idea of them telling us this is still useful in all cases.

**[18:00](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1080s)** Ben.

**[18:01](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1081s)** You can yell if you want. I'll hear you.

**[18:03](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1083s)** Uh, well, so, uh, AI I guess the first time you talk, so apologies if I-

**[18:07](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1087s)** Yeah.

**[18:07](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1087s)** -ask a question before you would have covered that up. Seems like you're mostly building agents like these put together across either fine-tuning or any of those approaches.

**[18:16](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1096s)** Uh, so the question being why bother with agents if you can fine-tune a model? Um-

**[18:20](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1100s)** No, no, I'm saying- Have you tried, have you tried fine-tuning-

**[18:23](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1103s)** Yeah. We're-

**[18:23](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1103s)** -uh, agents?

**[18:24](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1104s)** We're, um, we're pretty anti-fine-tuning at this moment because, um, of the challenges of once you fine-tune something, you have to then fine-tune all of the evolutions of them going forward.

**[18:35](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1115s)** We support mult- every-- m-multiple models, Gemini, Llama, uh, OpenAI, Anthropic, and it's just hard to consistently fine-tune across the board in ways that like not on-- And usually just the next version of the model gets better.

**[18:46](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1126s)** So we've, we, we've gotten to the point where we use these prompts or cache prompts or agenticness as opposed to fine-tuning. That's the approach for our particular use cases.

**[18:53](https://www.youtube.com/watch?v=12v5S1n1eOY&t=1133s)** It works quite well. Okay. Thank you everyone. [upbeat music]
