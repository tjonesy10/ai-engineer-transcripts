---
title: "Why Can't Anyone Answer Questions About the Business? — Garrett Galow, WorkOS"
video_id: "iUWwcG-C8OU"
url: "https://www.youtube.com/watch?v=iUWwcG-C8OU"
upload_date: "2026-06-11"
date_precision: "exact"
duration: "19:06"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3787
---

# Why Can't Anyone Answer Questions About the Business? — Garrett Galow, WorkOS

[Watch on YouTube](https://www.youtube.com/watch?v=iUWwcG-C8OU) · uploaded 2026-06-11 · 19:06 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/iUWwcG-C8OU-why-cant-anyone-answer-questions-about-business))

## Transcript

**[00:00](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=0s)** [upbeat music] Good afternoon, everyone.

**[00:16](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=16s)** Know it's the last day. Hopefully you're still holding on, not too tired of talking about AI yet. Um, yeah, today's gonna be a little different. Um, so I work for WorkOS.

**[00:25](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=25s)** My name's Garrett. I run product for the team. Um, I'm not exactly talking about our product today, so I'll do, like, 10 seconds about WorkOS just to, you know, get that out of the way since, uh, my company cares about that.

**[00:38](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=38s)** We do enterprise platform features. We're a developer platform. Uh, the quick and easy is if you've ever logged into Cursor, you've used WorkOS, whether that was, like, username, password, or you went through your enterprise IDP, we power enterprise platform features for the likes of Cursor, Anthropic, OpenAI.

**[00:55](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=55s)** Um, today, though, I'm gonna talk about something a little bit different. I'm gonna talk about how we operate internally and things that we've built to make ourselves more productive.

**[01:02](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=62s)** So, um, I imagine most of you are probably engineers, uh, or on the technical side. Um, you might have questions about things about your company, about how customers are using the product, how things are working.

**[01:15](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=75s)** Uh, your go-to-market teams or your support teams definitely have questions about how customers are using your product, trying to figure out, uh, answers to questions. You might have, like, Retool inside your company.

**[01:26](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=86s)** You might have built, like, dashboards and things like that. Uh, of course, those can be fairly rigid, right? You build a very specific thing. Someone comes and says, "Oh, actually, but I need this extra bit of data.

**[01:36](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=96s)** I need to find out... answer this different question that the dashboard doesn't answer." And so either you go and build that, you change it, right? We kind of see, like, a workflow that looks kinda like this, where

**[01:47](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=107s)** someone has a question, often about the business. They may not be technical enough to go answer it themselves. Uh, they often need something like SQL or someone that has access to the data.

**[01:56](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=116s)** They have to explain their question, why they need it answered, the qu- you know, context to answer it. They wait. Someone like you has to go answer the question, provide that data back to them.

**[02:06](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=126s)** Did you actually answer the question? Did you provide enough detail? Oh, no, no, that's great, but I actually need the next layer deeper. Gotta go back and forth. Uh, you probably share that in Slack.

**[02:15](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=135s)** Sort of a one-off. Doesn't really scale very well. Um, we have this problem. If you didn't, we have this problem every day. And so we built a tool called Studio, uh, that serves as kind of an internal workspace where people can answer questions and build these kind of apps or dashboards themselves.

**[02:33](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=153s)** So I'm gonna show you both kind of what it looks like to build this out. I'll also show you a few examples of some of the tools that we use every day inside of Studio.

**[02:41](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=161s)** And then I'll talk a little bit about how it works under the covers.

**[02:44](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=164s)** So, um, so I don't, uh, get this completely wrong, I have a little prompt here already.

**[02:54](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=174s)** But, so, um, you know, a common thing we have, we do a lot of marketing. You know, we're doing podcast advertisements, we're doing Google ads. We're getting people to come to WorkOS site, whether that's our blog, our docs, or our marketing site.

**[03:08](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=188s)** And then we wanna know what content are they reading and what's effective, right? What is someone reading on our dash- on our site, and then y- converting to actually using the app.

**[03:17](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=197s)** So I wanna know, hey, what content leads to the most new teams? We call all our customers teams internally, so leads to the most new team creations. So I can fire this off, and we will, um...

**[03:30](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=210s)** Studio starts operating. It basically says, "Okay, I wanna find this data. I need to kinda look at, like, what, you know, internal resources do I have access to?" So it knows that it has access to, like, my Linear, my Notion, my Snowflake.

**[03:41](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=221s)** So we have these data sources that we connect to. Um, and then basically understands how to use these tools and starts to run queries. So in this case, it's gonna run a bunch of Snowflake queries, which is our internal database.

**[03:53](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=233s)** It's where we store a lot of this data. Um, and it's gonna go through, figure out the schemas, look at the tables that it needs to, and do it.

**[04:02](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=242s)** While it's doing this, since it might take just a minute, I'm gonna talk a little bit about, uh, how it works,

**[04:09](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=249s)** uh, kind of under the hood. So, uh, you can either go to s- our internal Studio dashboard or in Slack, we have a Slack bot, so you can ask questions of Studio.

**[04:20](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=260s)** That kicks off the process. We run a little API behind the scenes that takes that, parses it, and then runs it through LangGraph, which is an agent that's both tied to, uh, LLM, which in this case we're using Opus, along with the tools and the guidance layer for how we should interact with these systems.

**[04:38](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=278s)** So we have this integration proxy, uh, to the data sources, primarily, like, Snowflake, Linear, and Notion are the tools that we use. Um, and this guidance layer basically defines rules around how you should query this data, the context you need to successfully query the data, right?

**[04:52](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=292s)** Our Snowflake is a pretty sprawling set of databases, so it needs to, like, get context around how do I... what's the representation of a customer inside of Snowflake? How do I join tables in a way that's effective?

**[05:04](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=304s)** So the agent drives all of this, uh, makes queries, the LLM runs, and then of course, it provides back answers or, uh, updates widgets, which I'll show you in a minute.

**[05:15](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=315s)** And then we store a lot of that state today in Convex as a way to locally store this information, so it's preserved over sessions.

**[05:23](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=323s)** So we go back. Um, cool. Looks like we've actually gotten a bunch of data here. Let me make it a little bit bigger for you.

**[05:31](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=331s)** So we can see obviously, like, you know, people go to our homepage, people look at the pricing page. Um, we can see, like, the blog posts that are most effective for driving team signups.

**[05:40](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=340s)** Um, change logs and docs, and we kinda get the summary. Okay. But this is great, so this, like, answers my kinda question. But I want this to be, like, a long-standing thing that I can reuse.

**[05:50](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=350s)** So can you build a table of this that lets me see,

**[05:56](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=356s)** see this data over various time slices? And so here it's not just, you know, run the queries, get the answer, but I actually wanted to build like a reusable tool that I can, that I can share with my teammates, that I can use in like our weekly syncs.

**[06:15](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=375s)** And so it's gonna kind of think through how to do this, and then it's gonna go and build what we call a widget. A widget is, in this case, uh, basically like sandbox code that runs.

**[06:26](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=386s)** Um, and it's both the UI, the APIs, and the query necessary to power like a, a fully usable tool.

**[06:34](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=394s)** Um, so this is gonna think for a minute, uh, as it actually creates the widget. Uh, I have another version of it that I can show you. We'll see if they look the same, uh, [laughs] across instances.

**[06:46](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=406s)** But this is like a one that I had pre-built before this. Um, so it basically gives me this data of like teams over different time spans. You know, what content is driving those signups.

**[06:56](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=416s)** Um, and it, it's live, right? If I, if I run this, it's gonna rerun that query. It's gonna give me the data for different time slices. Uh, I can make it, you know, full screen here, show it.

**[07:07](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=427s)** Um, and so it, you know, it's gonna think through this. Um,

**[07:13](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=433s)** look, and we get like a pretty similar, slightly different view, but, um, this one actually has like category filters, so I can look at, you know, based on the kind of content that it's running, um, and see like, okay, what are the most effective, you know, we wrote a lot of blog posts, which are the most effective

**[07:28](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=448s)** ones, um, that drive traffic to the platform so that way we can tailor our content effectively.

**[07:34](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=454s)** Um, but this isn't, you know, this is useful for a lot of things. Like, for example, uh, Radar is one of our internal products. It's like a security product that blocks bots and bad actors, and, you know, sometimes customers say, "Hey, why did this user get blocked by Radar?"

**[07:49](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=469s)** Right? "Can you help me understand?" And so, you know, we've built some of these dashboards and stuff ourselves, but typically that involves like having to go through. A lot of our GSCs are like sharing SQL queries that'll run to answer these questions.

**[08:01](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=481s)** But instead of having to do all that, I can just, you know, uh, I've already built this widget that has the APIs or the queries hooked up, and I can do a search for myself in this case, my personal email.

**[08:14](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=494s)** Uh, and, you know, in this case, it's, it's running a real query against our database to actually pull this data and, and look at it. And so you can kind of see like the conversation history of here of me talking with it, "Hey, can you build me this dashboard?"

**[08:27](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=507s)** Uh, it runs a bunch of queries. Uh, it actually like kind of messed up at first, but I, you know, saying like, "Hey, can you, can... There seems to be an issue.

**[08:34](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=514s)** Can you keep going?" Um, it did it, and sort of the last thing was like it had like a visual UI bug in the type column. So I was like, "Hey, can you, can you fix that, like visual bug?

**[08:44](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=524s)** Like, I'd like it to be one nice little column." And so here we can see like, uh, for Cursor, who's one of our customers that uses Radar, here's all the times that I logged into Cursor with my personal email and whether I was blocked or not.

**[08:56](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=536s)** Uh, I had a test here where, uh, you know, I blocked myself in one of our test environments. And so like this becomes like a self-serve tool that our support team can use to look this stuff up.

**[09:07](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=547s)** Um, and so this has been really, really powerful for our support team. They use this in Slack all the time because they don't need, um... You know, different customers have different, you know, specific issues, and they can say like, "Hey, can you go find me all the sessions that this customer has so I can find out like

**[09:24](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=564s)** what went wrong?" Right. And so we're not trying to build, you know, we don't need to have some sort of like platform team or data team building these dashboards that are gonna be used and need to be constantly modified.

**[09:35](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=575s)** Uh, our support team can basically, if it's a one-off, get the question answered themselves. And if they're finding that they're actually asking the same question a lot, they can build these and then, you know, we can share them internally to other folks.

**[09:47](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=587s)** And so we kind of build out our own dashboard and tooling, um, in a self-serve manner.

**[09:55](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=595s)** So I'll kind of, uh, wrap up with a little bit of like what did we have to do here to make it, uh, like useful and reliable. So there's kind of three things, um, that became really important in building this.

**[10:07](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=607s)** The first is sequencing. So this is, uh, how should the agent like approach when it gets a new question, when it gets a prompt, how should it do this?

**[10:15](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=615s)** So when we make it run a lot of pre-flight checks, um, so this is, you know, are the tools connected correctly? Do you have enough context to be able to answer the question?

**[10:23](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=623s)** If not, ask clarifying questions, um, and then sort of determine, run through a b- a checklist to determine the tools that it should actually use to call. Um, we actually, at the time it decides to invoke a tool, that's when we inject context around how to use the tool.

**[10:39](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=639s)** So, um, for example, if I show some of the, uh, tooling that we use, like for Snowflake for example, we have this context that we embed, and it's, it's not trivial.

**[10:51](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=651s)** It's fairly long 'cause it encodes basically the schema of our internal database on how to like understand how do you connect teams to the environments, to the resources that they're using.

**[11:01](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=661s)** And so like for example, this gets injected, uh, at runtime when Snowflake is being invoked. I saw someone earlier in a talk talking about how you, you know, you don't wanna preload all that context of all your tools 'cause it blows out your context window.

**[11:14](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=674s)** Second is layering. Um, so we have sort of the base prompt that Studio uses to start off with. We have sort of the defaults, and then we sort of have like org rules around, um, in a given like setup for a given tool, there might be a specific context.

**[11:28](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=688s)** If someone's going and editing a tool, we want that context to be maintained. Um, and then actually last, um,

**[11:35](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=695s)** we tell [laughs] the LLM to specifically like distrust, uh, knowledge about our product often, just because like sometimes the model training is using outdated data. Our product changes very quickly.

**[11:46](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=706s)** Things are moving all the time. And so we actually use, uh, we tell it to like, "No, no, no, go for primary sources. Look up data in our docs and things like that.

**[11:54](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=714s)** Don't just rely on like what the, you know, model knows about WorkOS necessarily." And then last, validation. So, um-

**[12:03](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=723s)** If it's gonna write a query to our Snowflake instance, we have it always run the query and validate that it gets data back. Uh, you know, many times they can have a valid SQL query, but that returns zero data.

**[12:13](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=733s)** If it doesn't notice that, it's not very useful. So it actually runs queries, uh, validates them before it hard codes them into widgets and things like that. So it's basically pre-validating its work before it's deploying it to, like, a dashboard.

**[12:25](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=745s)** Um, and then, yeah, we, we run obviously evals when we're developing the product. Evals are very useful. I don't have time to go into how to develop and design evals, um, but we use evals, uh, in both our staging and production instances.

**[12:39](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=759s)** We treat all of that the same, so that way we get the same experience when we're developing Studio versus when our teammates are using it.

**[12:47](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=767s)** So yeah, that's Studio. It, uh, is our way of basically being able to answer any question about the business. Anything I can answer for y'all?

**[12:57](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=777s)** One quick question.

**[12:57](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=777s)** Yep.

**[12:58](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=778s)** Sorry.

**[12:58](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=778s)** Sorry, go ahead.

**[12:59](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=779s)** Um, did you have to do a lot of cleanup on your Snowflake, uh, data estate before-

**[13:05](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=785s)** No. Actually, and, like, we have... There's this one specific problem where, like, the connection between a customer entity to, like, you know, the users that they have or whatever is, like, four joins deep because of reasons.

**[13:19](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=799s)** And, and, like, every new employee has to learn, like, if you want to do that, you have to, like, copy and paste this join block and use an o- It's like, we tell Studio about it once, right?

**[13:27](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=807s)** It knows how to do that every time. Uh, LMs are quite good at interpreting table schema pretty well. Um, and so there's a lot of stuff they can get if you have, like, pretty self-descriptive, you know, column names and stuff it can figure out.

**[13:41](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=821s)** Um, but again, we do have that, like, context block that we provide because it does matter for, you know, example, um, like in Radar we have attempts, which is people trying to log in.

**[13:49](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=829s)** We have detections for when, like, things and it's like, "Oh, you need to join this... You know, these tables join this way." And just by telling it that, it can basically run effective queries for, for that data.

**[13:58](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=838s)** So there is some, uh, information you wanna provide. Um, but surprisingly good. Like, you don't need to, like, RAG all this stu- you know. Like, we... There's no RAG database for us in all of this.

**[14:10](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=850s)** Like, we're just invoking tools directly, um, with just context on top.

**[14:15](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=855s)** Question?

**[14:16](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=856s)** Uh, yeah. Um, and, uh, interesting, that's exactly what we do. We've just got a, like, a context thing that tells it how to do all the joins-

**[14:21](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=861s)** Yeah

**[14:22](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=862s)** ... and then it knows, and it knows those quirks. Um,

**[14:26](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=866s)** one of the things we've been looking at, though, we, we do something similar-ish-

**[14:29](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=869s)** Yeah

**[14:29](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=869s)** ... but is, so those queries get generated, so it, I mean, those, those are widgets. You call them widgets, the-

**[14:35](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=875s)** Yeah

**[14:35](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=875s)** ... Do those get audited or governed by anyone? Because our, our concern was that, like, someone generates a query, their SQL gets it wrong, and then it becomes a truth, and everyone thinks it's true, and no one's ever checked it.

**[14:45](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=885s)** So do you have anything like that?

**[14:47](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=887s)** Yeah. I mean, there's definitely a little bit of, like, you know, there's always some trust but verify. You know, f- um, I've actually been pretty impressed that, uh, the hit rate on the cross is very, very high.

**[14:58](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=898s)** I think there's, like, sort of a category of, um... Which you can actually embed into the, like, context of, like, you know, make sure you only pull non-deleted entities, right?

**[15:09](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=909s)** Make sure you pull things in an active status, right? There's kind of things that your data probably have c- you have consistency around of a status column, right? And, like, those are the kinds of things that I've seen that LMs will miss if they don't know.

**[15:20](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=920s)** They're like, it's like, "How many users have this resource?" And it's just doing a count, group by, you know, customer ID, right?

**[15:27](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=927s)** Yeah.

**[15:27](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=927s)** And it's like, oh, no, you actually need these filter columns. Um, but if you have that in your context, uh, that's the kind of thing that protects against a lot of those issues.

**[15:34](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=934s)** So I find that that has removed a lot of the, the problems for us. Um, and then, you know, if, if it misses from there, it's, it's, you know, it's, like, making a bigger error that's pretty obvious.

**[15:48](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=948s)** Um, can a single widget have, uh, data from multiple tools, so you mix and match it?

**[15:53](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=953s)** Yeah. Yeah, so, so we have, uh, you know, just those few. We're adding more of those connections. But yeah, it can pull from different tools and combine that data into one interface.

**[16:02](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=962s)** And how would you refresh the data afterwards? Would you need to, like, know how to replay those tools, uh, sequentially and-

**[16:08](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=968s)** So it's actually, the widgets are actually code, so it's writing, um, JavaScript that is-

**[16:14](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=974s)** Oh, it's writing JavaScript

**[16:15](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=975s)** ... that is making the underlying API calls to that service through the tools. So once the widget is created, it is reliable. It is not... The, it's not the LLM running the tool every...

**[16:25](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=985s)** So when I hit, like, refresh here, this is actually just re-querying, uh, data from those tools. So the LLM's not involved once the widget is developed, until I go back and say, "Hey, can you make an adjustment to this widget?

**[16:36](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=996s)** Can you add this column?" Or whatever. So, so the actual final product is very reliable in that regard.

**[16:40](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1000s)** Right. And if you need to pass the different data, it's just, uh, input arguments to that, uh-

**[16:44](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1004s)** Yeah. And I, uh... You know, like, you can do... You know, here it's like I'm giving an input, and that's just being fed into the query like any sort of JavaScript do it, right?

**[16:52](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1012s)** So, like, when you're doing these user input things, again, right, you're not relying on the LLM to be able to, like, parse that correctly. It's writing, you know, declarative code.

**[17:00](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1020s)** Mm-hmm.

**[17:03](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1023s)** Yep.

**[17:03](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1023s)** Um, how did you respect user access to the data?

**[17:07](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1027s)** How do you what?

**[17:07](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1027s)** Respect user access to the data.

**[17:09](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1029s)** Oh, yeah. That's a great question. Today, uh, the integrations are user-based, so, like, I connecting Snowflake and Linear and Notion myself. Um, that's something we're actually working on changing, 'cause that's kind of annoying.

**[17:20](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1040s)** Like, you don't want every employee to have to necessarily do that. And there are cases where, like, you know, maybe you don't have a Salesforce account, but you probably should be able to read certain Salesforce data.

**[17:29](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1049s)** So we're actually working on... The thing that drives these integrations, we have a product called Pipes, which does third-party integrations. So we're actually using our own product under the hood here.

**[17:37](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1057s)** We're building out organ- like, what we call org connectors. So, like, one person sets up the connection, and then can set rules about, you know, what's the default level of access when people are querying that.

**[17:47](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1067s)** So, you know, for example, you could say by default in, you know, Linear you get read-only access. But certain people, based on, like, roles in the Studio application, they get, uh, you know, admin or, or edit access or something like that.

**[18:01](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1081s)** So we're kind of building that permissioning layer on top of it, because, yeah, doing the per user login is kind of annoying.

**[18:09](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1089s)** One more.

**[18:10](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1090s)** Cool. Uh, yeah, sure.

**[18:11](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1091s)** Um, yeah. How did you take, uh, have a handle on costs? So obviously using Opus. Is there any, like, caching that you do?

**[18:19](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1099s)** Um, I mean, s- the widgets themselves, once they're generated, are declarative, so you're not paying the LLM cost every time. But, uh, honestly, for us, we're willing to pay the cost for the questions being answered.

**[18:31](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1111s)** Like, Opus outperforms better than other models so much that, uh, like, I wouldn't... Trading the cost off would trade off quality in a way that we wouldn't deem acceptable.

**[18:39](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1119s)** So, um, I think we're pretty willing to spend the money. [laughs]

**[18:45](https://www.youtube.com/watch?v=iUWwcG-C8OU&t=1125s)** Cool. All right. Thanks so much. [clapping] [outro music]
