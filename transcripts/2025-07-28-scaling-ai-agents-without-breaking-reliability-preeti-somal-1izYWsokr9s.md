---
title: "Scaling AI Agents Without Breaking Reliability — Preeti Somal, Temporal"
video_id: "1izYWsokr9s"
url: "https://www.youtube.com/watch?v=1izYWsokr9s"
upload_date: "2025-07-28"
date_precision: "exact"
duration: "15:01"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2186
---

# Scaling AI Agents Without Breaking Reliability — Preeti Somal, Temporal

[Watch on YouTube](https://www.youtube.com/watch?v=1izYWsokr9s) · uploaded 2025-07-28 · 15:01 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1izYWsokr9s-scaling-ai-agents-without-breaking-reliability))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1izYWsokr9s&t=0s)** [on hold music] Uh, my name is Preeti, and I am part of the engineering team at Temporal.

**[00:19](https://www.youtube.com/watch?v=1izYWsokr9s&t=19s)** How many people here have heard of Temporal?

**[00:22](https://www.youtube.com/watch?v=1izYWsokr9s&t=22s)** Perfect. Great. So Temporal is the company that takes reliability incredibly seriously. So seriously that our mascot is a tardigrade. Does anybody know what a tardigrade is? Yes, some folks.

**[00:38](https://www.youtube.com/watch?v=1izYWsokr9s&t=38s)** Well, it is what is also called a water bear and is the most resilient animal known to humankind. And so that's how seriously we take reliability. Definitely stop by our booth for some stickers and some pins to just show how much you care about reliability.

**[00:55](https://www.youtube.com/watch?v=1izYWsokr9s&t=55s)** All right, so my goal in the next seventeen minutes or so is to convince all of you that Temporal is the right choice of platform as you go out to build agentic AI applications.

**[01:09](https://www.youtube.com/watch?v=1izYWsokr9s&t=69s)** So let's dive right in. We've heard a lot about how, uh, you know, agents are just software. However, they are complex distributed systems. They need to cope with LLMs, and they must scale and provide durability and reliability.

**[01:28](https://www.youtube.com/watch?v=1izYWsokr9s&t=88s)** Otherwise, no one's gonna trust your agent. Uh, you know, we can build, like, really cool stuff, but if it doesn't work, nobody's using it.

**[01:38](https://www.youtube.com/watch?v=1izYWsokr9s&t=98s)** We also know that complex systems need orchestration. Uh, Dex used the word workflow a few times, and essentially at the core of agentic AI applications is a complicated workflow, uh, that orchestrates multiple processes, uh, needs to handle state potentially over long periods of time.

**[01:59](https://www.youtube.com/watch?v=1izYWsokr9s&t=119s)** There needs to be human interaction for approvals or other reasons. And of course, they need to be able to be, uh, able to run in parallel for efficiency, call tools.

**[02:12](https://www.youtube.com/watch?v=1izYWsokr9s&t=132s)** There's just a lot of things going on. You know, how, how many of you feel like building agents is really simple? You're just calling one switch statement, right? Yeah.

**[02:21](https://www.youtube.com/watch?v=1izYWsokr9s&t=141s)** I mean, there's a lot of things that are interacting here, and how can you actually keep track of that, make sure it's running reliably, as well as tracing and looking at the visibility of all of these pieces.

**[02:35](https://www.youtube.com/watch?v=1izYWsokr9s&t=155s)** And again, you know, these systems are inherently unreliable. How many of you have called an LLM, and it succeeded a hundred percent of the time? Yeah. Nobody's raising their hands.

**[02:46](https://www.youtube.com/watch?v=1izYWsokr9s&t=166s)** So we've dealt with this. As you're building these applications, you are seeing inherently how unreliable some of the tool chain here is.

**[02:57](https://www.youtube.com/watch?v=1izYWsokr9s&t=177s)** And then, uh, you know, difficult to debug and test, and Alex has been talking about Agent Ops being kind of built around this. But clearly, the insight into what's happening has been incredibly hard to get.

**[03:10](https://www.youtube.com/watch?v=1izYWsokr9s&t=190s)** It's been incredibly difficult to test this in pre-production.

**[03:15](https://www.youtube.com/watch?v=1izYWsokr9s&t=195s)** Well, the interesting thing here is that these problems have existed for some time in building complex distributed systems. And Temporal is a company that was founded around solving these problems.

**[03:29](https://www.youtube.com/watch?v=1izYWsokr9s&t=209s)** Our mission really is to outsource the reliability and scalability parts of building a complex distributed, uh, uh, application seamlessly. So again, you can focus on the hard parts of writing your business logic.

**[03:46](https://www.youtube.com/watch?v=1izYWsokr9s&t=226s)** The way that Temporal works is that we, we built, uh, language idiomatic SDKs. We-- The languages are available there, and in fa- in fact, one of the fun facts here is that Python has overtaken all the other languages in the month of January, and, and that sort of is showing how much of Python is being used in

**[04:08](https://www.youtube.com/watch?v=1izYWsokr9s&t=248s)** building these applications. We handle all the plumbing code for you, making sure that every process executes reliably and providing you guardrails. And this is a battle-tested product. Temporal has been in production for over a decade.

**[04:26](https://www.youtube.com/watch?v=1izYWsokr9s&t=266s)** Temporal is used in mission-critical applications. These are just a few examples of our customers using Temporal in production today. So we feel that using Temporal for running these-- for building your agentic a-- uh, AI applications gives you reliability out of box.

**[04:45](https://www.youtube.com/watch?v=1izYWsokr9s&t=285s)** But, you know, I can stand here and talk all day about it. You, you probably don't believe me. Uh, so we have some customer quotes here that will help you understand this.

**[04:55](https://www.youtube.com/watch?v=1izYWsokr9s&t=295s)** Uh, one of them is from a customer called Dust that is building their agents on top of Temporal. And the other is a company you may have heard of that recently talked about the tech stack they use, and Temporal is very clearly featured there as well.

**[05:14](https://www.youtube.com/watch?v=1izYWsokr9s&t=314s)** We also have a number of use cases published. So Gorgias, for instance, is using AI agents today in production built on Temporal. This is the company that does customer service for brands like Reebok or Timbuk2 or Glossier.

**[05:31](https://www.youtube.com/watch?v=1izYWsokr9s&t=331s)** These are all household names. And, and the reason I'm bringing this up is just to help you understand that customers are today running agents on Temporal at scale in production.

**[05:45](https://www.youtube.com/watch?v=1izYWsokr9s&t=345s)** And what's this-- what, what Temporal is bringing to them is incredible agility and speed because they can focus on writing their business logic and don't need to worry about reliability.

**[05:58](https://www.youtube.com/watch?v=1izYWsokr9s&t=358s)** The reason I put up the payments example here is to show you how mission-critical some of the workloads that are running on Temporal are.

**[06:07](https://www.youtube.com/watch?v=1izYWsokr9s&t=367s)** And finally, you know, some more quotes here from customers, developers using Temporal around building agentic applications. I hope some of this is resonating in terms of the issues that you are seeing as well as you're going out and building these applications.

**[06:25](https://www.youtube.com/watch?v=1izYWsokr9s&t=385s)** All right. Let's talk a little bit about architecture and code, because no talk here can be complete if we don't talk architecture and code, right? All right. I was hoping I would get some claps, so let's get this going. [clapping]

**[06:39](https://www.youtube.com/watch?v=1izYWsokr9s&t=399s)** All right. So this is, this is an example of an architecture before Temporal. What, what we're seeing here is there is a lot of interaction and error handling that developers are being forced to code.

**[06:56](https://www.youtube.com/watch?v=1izYWsokr9s&t=416s)** And when you use code using Temporal, essentially we can abstract all of that out into this concept of a workflow. A workflow is something that you write. This is, this is very much a developer-focused tool.

**[07:09](https://www.youtube.com/watch?v=1izYWsokr9s&t=429s)** This is not a tool that a business user or a non-technical per- person would use. This is a developer going in and coding and building their applications using these SDKs around the concept of a workflow abstraction.

**[07:25](https://www.youtube.com/watch?v=1izYWsokr9s&t=445s)** And at the end of the day, when you think about agents, you essentially are just orchestrating a number of pieces around the interaction, the large language models, the chat history database, and the tools, right?

**[07:39](https://www.youtube.com/watch?v=1izYWsokr9s&t=459s)** These are, are the key abstractions that are in play, and you're orchestrating that using Temporal.

**[07:47](https://www.youtube.com/watch?v=1izYWsokr9s&t=467s)** What's the impact? You know, everybody's gonna tell you they've got the best platform here, but what, what, what is the impact for engineers? What we really are able to do is accelerate development.

**[08:00](https://www.youtube.com/watch?v=1izYWsokr9s&t=480s)** And you-- what you can do is take Temporal, and you can put applications out in production in weeks. We've had customers with case studies where we've sped up their velo-- feature delivery velocity by over six X once they've started using Temporal.

**[08:19](https://www.youtube.com/watch?v=1izYWsokr9s&t=499s)** You can reach greater scale. Um, one of our customers is a consumer application that is scaling with events and, and they don't need to worry about handling any of that scale logic at all.

**[08:33](https://www.youtube.com/watch?v=1izYWsokr9s&t=513s)** So we, we, our cloud will handle the scale for you. Uh, of course, you know, once you've got reliability nailed, you can sleep better at night, and that's always important.

**[08:44](https://www.youtube.com/watch?v=1izYWsokr9s&t=524s)** Uh, and with reliable applications, customers are happier. Now, I've talked a lot. I wanted to walk through a q-- example. I, I'm not doing a demo because of all the various issues.

**[08:57](https://www.youtube.com/watch?v=1izYWsokr9s&t=537s)** Uh, and it also seems like for some reason, travel is like the, the classic use case everybody seems to be demoing. So let's dive right in. So we've got a demo of a ticket booking agent.

**[09:09](https://www.youtube.com/watch?v=1izYWsokr9s&t=549s)** This demo is live at our booth as well. So if you're interested, you can go look at that at the booth. Um, and what we'll do is I'll quickly walk you through a little bit of the architecture and how Temporal would work here.

**[09:22](https://www.youtube.com/watch?v=1izYWsokr9s&t=562s)** And so clearly, you know, some of the key pieces here are around the user, the system, which is Temporal and AI, your language models, goals and tools. And w- the way that Temporal works here is, um, essentially going to be able to take this flow and wrap pieces of this in Temporal concepts.

**[09:47](https://www.youtube.com/watch?v=1izYWsokr9s&t=587s)** So for instance, the workflow defines the flow of the application, and it's written as code. So this is where you would orchestrate the interactive loops. You would receive... We have this notion of a signal, which is how the workflow gets input.

**[10:06](https://www.youtube.com/watch?v=1izYWsokr9s&t=606s)** We have a notion of a query. So there's a, a rich set of abstractions that you program against to build that workflow that will essentially take kind of all of the pieces of this model that I'm showing you and translate that into code.

**[10:22](https://www.youtube.com/watch?v=1izYWsokr9s&t=622s)** And nowhere in there will you have any statements or code that we call plumbing code, code. At-- That is, you, you-- nowhere in there will there be statements like, "If something fails, you know, keep retrying it."

**[10:37](https://www.youtube.com/watch?v=1izYWsokr9s&t=637s)** All of those pieces are handled by Temporal.

**[10:42](https://www.youtube.com/watch?v=1izYWsokr9s&t=642s)** We also store all of the workflow history, uh, so that you can go in and you can look at the visibility of what is happening as your agent is navigating this complex set of interactions.

**[10:57](https://www.youtube.com/watch?v=1izYWsokr9s&t=657s)** Temporal has the notion of activities, and so the tools that you use can be wrapped into activities, and again, this is just code.

**[11:09](https://www.youtube.com/watch?v=1izYWsokr9s&t=669s)** And of course, with LLMs, you can use whatever provider you need. We are able to help you validate the inputs and drive towards the goal. Um, and again, failures are handled transparently by Temporal.

**[11:26](https://www.youtube.com/watch?v=1izYWsokr9s&t=686s)** Um, and then interactions are managed through Temporal signals and queries, um, and they're stored in the workflow history. So there's a very clear sort of record of how your agent is executing, and you can go in and look at that.

**[11:44](https://www.youtube.com/watch?v=1izYWsokr9s&t=704s)** You can also export that. One of the things we are hearing is customers want access to that history for compliance reasons or for the-- for kind of being able to go and debug in their test dev environment.

**[11:57](https://www.youtube.com/watch?v=1izYWsokr9s&t=717s)** So we allow the capability to export that entire history, and you can use it for whatever sort of purpose you might need.

**[12:08](https://www.youtube.com/watch?v=1izYWsokr9s&t=728s)** Uh, and finally here, you know, you can kind of look at the fact that we've got the ability to have loops. We can... You know, it, it's a, it's a very rich programming model where you can take the various, uh, sort of, uh, use case patterns for your agent, and you can build them as a workflow pretty

**[12:28](https://www.youtube.com/watch?v=1izYWsokr9s&t=748s)** quickly and get up and running. Uh, and then Temporal Cloud, of course, is where we do all of the heavy lifting around the reliability and scalability pieces for you.

**[12:40](https://www.youtube.com/watch?v=1izYWsokr9s&t=760s)** So your agent, your workflow, the code actually runs in your environment, and Temporal Cloud is where all of the execution state, the call stack, the... You know, looking at all of the failures and retries, all of that is happening within Temporal Cloud.

**[13:01](https://www.youtube.com/watch?v=1izYWsokr9s&t=781s)** I know I'm speeding through a lot here, but, um, definitely come by our booth as well. Uh, the worker is what I was just talking about. This is your code.

**[13:10](https://www.youtube.com/watch?v=1izYWsokr9s&t=790s)** It runs in your environment. It is essentially fitting into any of your own CI/CD practices. A big part of the Temporal focus has been on meeting developers where they are.

**[13:24](https://www.youtube.com/watch?v=1izYWsokr9s&t=804s)** We don't want you to change how you write code. We just want you to get more efficient and help you focus on writing your business logic and not having, having to worry about all of the reliability and scalability issues here.

**[13:42](https://www.youtube.com/watch?v=1izYWsokr9s&t=822s)** And this, for instance, is, uh, the, the worker code for the, um, uh, use case that I was just showing. I know this is a screenshot. I- what I wanted to show here is we've got this concept of co- a Code Exchange.

**[13:58](https://www.youtube.com/watch?v=1izYWsokr9s&t=838s)** Temporal, if you weren't aware, is an open source product as well. So you can go in, and I know this conference loves QR codes for some reason, so you can go in, and you can actually look at the code at the Code Exchange and see how Temporal operates there.

**[14:16](https://www.youtube.com/watch?v=1izYWsokr9s&t=856s)** Finally, Temporal Cloud is available. Uh, you can go sign up. We are giving away credits, so getting started and kicking the tires on using Temporal is fairly easy. You can go to Code Exchange.

**[14:30](https://www.youtube.com/watch?v=1izYWsokr9s&t=870s)** You can look at any example you want. You can run that in your local dev environment. You can run it against cloud, and you can be up and running pretty quickly here.

**[14:42](https://www.youtube.com/watch?v=1izYWsokr9s&t=882s)** And we are, like I said, we are on the, uh, on the expo floor. Come by and chat with us. We are booth G3.

**[14:52](https://www.youtube.com/watch?v=1izYWsokr9s&t=892s)** Perfect. Thank you. [applause] [outro jingle]
