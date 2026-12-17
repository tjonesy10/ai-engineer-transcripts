---
title: "Mind the Gap (In your Agent Observability) — Amy Boyd & Nitya Narasimhan, Microsoft"
video_id: "iOXM3zE-2dk"
url: "https://www.youtube.com/watch?v=iOXM3zE-2dk"
upload_date: "2026-05-14"
date_precision: "exact"
duration: "1:20:07"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 15692
---

# Mind the Gap (In your Agent Observability) — Amy Boyd & Nitya Narasimhan, Microsoft

[Watch on YouTube](https://www.youtube.com/watch?v=iOXM3zE-2dk) · uploaded 2026-05-14 · 1:20:07 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/iOXM3zE-2dk-mind-gap-in-your-agent-observability))

## Transcript

**[00:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=0s)** [upbeat music] Hi, everyone.

**[00:15](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=15s)** Welcome. Thank you for joining us this morning. Um, my name's Amy Boyd. I lead our Foundry Developer Relations team at Microsoft. I'm joined by my colleague Nitya on the team, who is an absolute expert in observability.

**[00:28](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=28s)** And today we thought we'd have a nice catchy title, uh, given where we are in London, of Mind the Gap in your agent observability. We'll talk a little bit through what we actually mean by mind the gap, 'cause it's got a deeper reason than just the nice sort of, uh, title there.

**[00:43](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=43s)** But also we'll start going through some really interesting stuff, and you'll have a load of assets to take away with you as well. Um, this area is... there's a lot, there's so much to cover in the agent space, even just in observability itself.

**[00:57](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=57s)** So we'll, we'll get you kickstarted, but there'll be a journey afterwards that you can take as well if we, you know, uh, get you excited about what we've got going on here.

**[01:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=66s)** So, uh, mind the gap is a r- [chuckles] actually a really good terminology for observability when you look at agents specifically. Um, one of the interesting things Nitya realized is she started her journey, uh, in New York and found it's also mind- Watch the gap.

**[01:25](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=85s)** Uh, not... watch the gap, uh, whereas it's mind the gap here. But when we started to really think a little bit more deeply about it, it actually works super well with an observability analogy.

**[01:34](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=94s)** So if you think about, um, things like when we evaluate an agent, we're checking for, like, the quality and the change over time that an agent goes through. And if you think about the change in trains and technology, but the platform doesn't change.

**[01:50](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=110s)** So there's this sign on there because each station is different. The train might fit perfectly like this one here. Brand-new train designed beautifully for said platform. But in other cases, there's a wide gap between the requirements, which is the platform, and the actual agent, which is the train in this case.

**[02:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=129s)** And so what we want to talk a little bit about is how you can run evaluations from very, very early on and throughout the life cycle in order to bring your requirements to the reality of what your agent is actually doing in the wild.

**[02:23](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=143s)** There's another element of this mind the gap analogy that works so well as well, which is actually when you start thinking a bit more about safety. The reason these signs are in place, they are guardrails at the end of the day for your, uh, for the tube, in this case.

**[02:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=158s)** It says, "Mind the gap." It's letting your customers know that there's something that you need them to do to be careful of. Uh, and it's the same thing when we apply things like guardrails and safety mechanisms inside agents and monitor exactly how customers are engaging with your agent.

**[02:55](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=175s)** And then finally, the monitoring side. These things, these platforms, these change, change over time. And so having the constant reminder of the phrasing, mind the gap, over the tannoy allows people to remind themselves as customers that this is happening.

**[03:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=190s)** But on the monitoring side, as a developer with agents, you also need to know what's happening not just today, but consistently across many agents potentially that you'll build in the future.

**[03:22](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=202s)** So by the end of this session, we want you to be able to say what is the gap between agent observability and what you're actually building. How do we mind that gap?

**[03:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=212s)** And we'll give you lots of different opportunities to think about the ways that you plan for and implement minding the gap around observability. And also, how do we accelerate that optimized loop?

**[03:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=224s)** So how do we say, from the information I'm actually given with all of this data, what do I do with it next in order to improve my agents over time?

**[03:54](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=234s)** So today we're gonna have lots and lots of great assets, but what we want to do is break down everything into small chunks so that we can kinda keep progressing forward.

**[04:03](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=243s)** Um, first things first, we'd love for you to fork the repo. We've got a wonderful GitHub repository. We've been working on it for quite a while. It's something that we've been updating, and we will continuously do so as well.

**[04:15](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=255s)** So this is gonna be a great asset to take with you in the future as we add new elements over time. We also have, uh, a Discord channel that's specifically for our f- our Microsoft Foundry users.

**[04:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=267s)** Uh, we've actually created an AI engineer channel. We'd love to see you in there. Um, what we're gonna do today is kind of get through quite a lot of stuff.

**[04:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=275s)** As you take this GitHub repository away, what we want you to do is continue to engage with us. Me and Nitya spend a lot of time in that Discord server, uh, and we'd love to be able to chat you through and help you along this journey as well as you start using, um, all of these different assets.

**[04:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=291s)** So as you just take along, so we've got some short links, but also some QR codes if you want to use them.

**[04:59](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=299s)** So just very quickly as we get started into what technology we're gonna use today, I know we asked a few of you, uh, as you get started, the different things that you're using.

**[05:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=307s)** This is the, the reality of the agent space, which is many people are using lots of different technologies. But at the end of the day, we use this phrase, agents are non-deterministic.

**[05:18](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=318s)** That's not just a problem for demos. [chuckles] That's also a problem for real life when you actually get to production, and the reliability and consistency is starting to become... When you start passing this out to customers, you need to be managing the non-determinism that comes inside those agents.

**[05:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=335s)** And three ways that we, we see as to do that kind of reliability is, one, to evaluate. So look at performance, look at quality and safety, um, and also consider kind of how well your agent is performing.

**[05:50](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=350s)** Looking at monitoring, so not just when you're building, not just as an add-on situation with evaluations, but actually monitoring your agents over time as the requirements change, as the customers change, as the environment changes.

**[06:03](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=363s)** It's super important to know how you continuously improve and debug any issues that come up quickly. And then finally, that optimize section. So optimizing your agent's performance, taking all of this incredible data that we're starting to be able to get from agents, and actually doing something with it as well.

**[06:22](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=382s)** Um, we can tell you, you know, all sorts of different scores and stuff like that, but it's that next step, "But what do I do now?" And we've got some really fascinating stuff that we can show you there.

**[06:33](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=393s)** We'll focus on a specific platform. Myself and, uh, Nitya work with Microsoft Foundry. Uh, it's our cloud agent platform for all your end-to-end opportunities with agents. So you can build the agents, but if you're building the agents elsewhere, you can also host the agents, observe the agents, and manage and monitor your agents within that same platform of

**[06:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=416s)** offering. You can use as much or as little as you wish. Uh, some of the things that we'll notice around observability is they come across three different phases. You should be having observability built in at a really, really early stage as you're building your agents.

**[07:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=430s)** So we'll kick off in that early stage. You'll look at what you can do when you debug and optimize in production. And then also when we start thinking in the future, it may not be, uh, that far in the future for those in the room, which is actually how are we managing many agents, not just even, not

**[07:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=447s)** just even multi-agent systems, but actually many, many multi-agent systems as well.

**[07:33](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=453s)** So a couple of areas we'll talk through today, uh, are things like tracing in those early stages. So thinking about, um, how you can actually access all of the monitoring and debugging information from your agent.

**[07:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=466s)** What is it actually doing? What tools is it calling? What can, um, what different messages is it sending to all of the different steps in your agent workflows? One of the really nice things about, um, tracing in Foundry is actually we build on the OTel, um, offering.

**[08:03](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=483s)** And so the, the group here at Microsoft actually do a lot of work to work with that standard and think about what it looks like for agents in the future as well.

**[08:12](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=492s)** We'll continue to do that, which actually then opens up the ability for you. You don't have to build everything in one place. You actually may be using different things, uh, to build different agents across an organization or across many businesses, and that's absolutely fine.

**[08:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=507s)** You can actually bring all of those agents and instrument them, uh, with OTel tracing, which means you can then manage them inside the Foundry control plane. Oh. There we go.

**[08:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=518s)** We're back. Um, the next one is at that build stage. You're gonna look at evaluators. Um, it almost feels like a little bit of an eyesore, uh, this, uh, slide.

**[08:48](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=528s)** It's got a lot on it, but I think take that from it, where there's so many built-in evaluators from being able to build agents at scale. We're obviously learning a lot as a platform provider as to what customers need.

**[09:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=540s)** And so then we start to embed that into the platform itself. You'll notice and probably be very familiar with a lot of the quality metrics. Risk and safety is something that often comes as, like, a second thought, but should be built in in those, um, inside those agents.

**[09:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=557s)** And then we've kind of started to move quite quickly from, um, evaluating the model and the actually large language model itself to evaluating the agent output as well. And so the agent-specific evaluators are the ones to really consider there as we start to think it's not just that one engagement with the LLM, it's actually how does the

**[09:39](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=579s)** agent do holistically across its time and its workflow. Um, but if some of these evaluators aren't working for your scenario, that's absolutely fine 'cause you can actually build your own custom evaluators and use the best of both worlds in that situation.

**[09:57](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=597s)** And so what do we mean when we kind of evaluate across the agent, um, workflow is to actually take, um, weather's the usual great example, isn't it, of, uh, um...

**[10:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=609s)** We're in London. It's often unusual weather. Today it's actually beautiful weather. Um, so you're a weather agent. That's a system message. Our user says, uh, "What's the weather in London today?"

**[10:21](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=621s)** First evaluation that we might want to do is actually the intent resolution one. So we would say, does the user, uh, the user wants to know the local weather.

**[10:30](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=630s)** Has it been able to understand that intent and then make the next decision point that it needs to, which is make a tool call? Then once we get to the tool call space, you should evaluate the tool call itself.

**[10:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=642s)** Um, there's a whole set of metrics you could kind of do within that space, including just operational metrics in general. But at that point, you want to say, is the tool call the expected one, um, in the majority of cases?

**[10:55](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=655s)** Again, that nondeterminism does mean that we're, we'll be working with percentages there. And then finally, the overall response. So that's at that agent level of actually how well did it do on task completion, um, how...

**[11:08](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=668s)** The task adherence one tends to be the one that is the one that you need to kind of, uh, tweak, I would say, over time. But this shows where it's not just evaluating once.

**[11:18](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=678s)** You can evaluate at many and any different parts of your agent life cycle so that when do, things do start to go wrong or aren't quite the top quality you're expecting, you can go and pinpoint exactly where you can make those changes.

**[11:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=692s)** We have a few extra elements that we, uh, hopefully will get to today. So very quickly, uh, we mentioned a little bit that actually debugging multi-agent traces becomes exponentially more difficult than just those, uh, smaller agent-specific calls.

**[11:48](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=708s)** So there's loads of great ways that we're building that into the platform so that you can look at a full agent trace and not just the agent itself, uh, any single agent at one time.

**[11:59](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=719s)** But we're also offering quite a lot of work that goes into monitoring those agents across many different dimensions. So whether that's, uh, continuous evaluations that are happening when you're changing code, scheduled evaluations that you're working on, uh, red teaming, so things like security you're adding in, or also if you're already using monitoring across your cloud estate, you

**[12:21](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=741s)** may want to pull in some of that information, uh, around the agent as well.

**[12:26](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=746s)** But the key thing here is, again, on that observability side, if you're already using things like a monitoring solution in the cloud, we have Azure Monitor for your infrastructure and your data.

**[12:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=756s)** The AI platform allows you to bring in the Foundry control plane stuff we'll see today, but actually connect to Azure Monitor in the end. So developers build with what you wish, and your IT admins will still be very, very happy because it'll integrate.

**[12:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=771s)** And then finally, on that fleet-wide control, as we start to look a little bit more into the future, it's kind of looking at that centralized observability, looking across far more than just one multi-agent system, and understanding what your fleet looks like with inside either the business or, um, or your own kind of business that you're building, and

**[13:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=790s)** actually all of your different agents. So I know we had many different hosting off-opportunities in the room when we discussed, and so this is a great way to think about how we can build in, bring in agents from anywhere, but again, observe within the fleet view there.

**[13:26](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=806s)** And then finally, security. We won't actually get loads of time to touch on security today, which is really sad because it's so impressive, um, what we're looking at for security in the agent space at the moment.

**[13:37](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=817s)** Um, but I highly recommend going and checking out a lot of the work we do around red teaming. Um, red teaming's not something you do alone, and so Microsoft, um, works a lot with the PyRIT, um, open source repository, and does a lot of, uh, deep engagement in order to help improve open source and offer a lot

**[13:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=836s)** of our stuff open source. But we also have kind of the one-click options inside the platform as well.

**[14:04](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=844s)** So we spoke a little bit about the Foundry control plane. We're only gonna cover observability in any kind of depth today, um, in our short time with you. However, there is a lot more to offer, and so we just want to make sure that you take that information away with you.

**[14:18](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=858s)** So at that point, I'm going to pass on to Nitya, who's going to talk a little bit more about the workshop setup that we're going to do.

**[14:23](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=863s)** Awesome. Thanks, Amy. All right. Um, get your keyboard fingers ready. So let's try to get, uh, into this. So what I want to basically tell you, how many of you think you can basically learn everything you want to learn in the next thirty minutes?

**[14:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=876s)** This is not the workshop for you. [laughs] So I want to set the stage by saying this repo is actually almost like a four-hour workshop that we're trying to compress into this.

**[14:45](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=885s)** So what I want you to think about is this is a cooking show. I'm going to show you the baked goods, but I want you to look at the repo because it has everything, and you can then try this at home and inject your own stuff and actually play with it.

**[14:55](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=895s)** It's the only way you learn. So to set the stage, we're going to have a use case, right? So how many of you have built multi-agent applications already? Awesome.

**[15:03](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=903s)** How many of you are completely new to this and want to just know how to get started? Awesome. This is exactly the kind of audience we're looking for. So let's say this, you've just joined a company called Contoso.

**[15:12](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=912s)** Contoso is a very famous fictionous- fictitious company in Microsoft. Your boss comes and says, "I need you to build this travel agent application." Right? Where do you start? So let's first kind of set the stage for what an agent is.

**[15:24](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=924s)** We all know models, right? Everyone's worked with AI models. You get an, a sense of it. What does the agent do? Models, when they're born, they have a certain amount of knowledge.

**[15:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=932s)** Agents allow you to bring in additional knowledge and capabilities through tools to enhance the existing model. The models are the brains, the agent is kind of like the experience, and the tools are all the things that you put in to make sure that the model's enhanced.

**[15:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=946s)** So when you think about this, I'm building a travel agent. What do I need? I need to know what the instructions are for that agent. What is it supposed to do?

**[15:54](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=954s)** I need to know what tools do I need to make sure that it can actually execute them, and I need to have the right model for the job. Make sense?

**[16:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=962s)** Where do I start? The problem for us is... Anyone want to guess how many models there are on Hugging Face right now?

**[16:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=969s)** A few.

**[16:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=970s)** No, no, no. Two plus million. [laughs] Anyone want to guess how many Azure has in our catalog?

**[16:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=976s)** A few.

**[16:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=977s)** Eleven thousand plus. Okay. I can't... If you show me three jams, I can't pick one. You show me eleven thousand models, I have no clue where to start, right?

**[16:25](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=985s)** So what we're really looking at is when you start the job of building an application, you don't want to make all these decisions. How do you just get quickly started, right?

**[16:33](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=993s)** So here is the challenge from a developer perspective. Boss says, "Hey, I need you to build a travel agent that helps the user find the right hotel, car, and thing.

**[16:40](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1000s)** What do you do?" Challenge number one, too many models. I have no existing data. This app never existed before. Where do I get the data to even do evals, right?

**[16:49](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1009s)** So we're gonna show you how you can solve that. So how do I go from zero to agent prototype with minimal knowledge? Second, AI quality. This is a brand that your company has.

**[16:59](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1019s)** If your agent does something to destroy it, that comes back to you. So how can you detect issues in your agent, diagnose, and fix them really quickly? So that's what the quality s- solution is.

**[17:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1030s)** And finally, safety, safeguarding it. The difference between the second and the third is that the second assumes that your users are acting normally. The third says, "I have a malicious user who's gonna try to prompt attack my, my, my solution.

**[17:24](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1044s)** How do I protect against it?" The analogy I'll give you is if you're building a home, the second one is evaluations, where you've got a building inspector who comes and checks you're up to code.

**[17:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1055s)** But safeguarding is like calling the guy and saying, "Can you break into my house, please, so I can sh- I can be proved that this is working, and then tell me all the ways in which I failed," right?

**[17:45](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1065s)** So that's the big difference. Make sense?

**[17:47](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1067s)** Yes.

**[17:47](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1067s)** Am I moving too fast? My speed... Okay. That's the number one feedback I always get, too fast. Okay. So before I go in, I'm going to switch over and tell you where to start.

**[17:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1076s)** So what I want you to do is I want you to go to the

**[18:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1080s)** repo. So you all were given, uh, the kind of like the link to it. If you don't have it handy, I will show you where it is right now.

**[18:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1089s)** You can grab it right off the screen if you zoom in.

**[18:12](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1092s)** But what I want you to do, you are not going to be able to do everything today. What I want you to do is fork the repo and show you how to jumpstart your development environment so that you can at least follow along.

**[18:24](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1104s)** You will need an, an Azure account and a GitHub account. What I will tell you is you can get away with using a free Azure account. There will be a small cost.

**[18:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1112s)** I've been running this for two days. It's about ten bucks. But if you join the Discord, we're gonna see if we can actually get a few resources that'll help you later, so you can try this at home.

**[18:41](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1121s)** But for now, you'll need... Just go ahead and fork the repo, right? Uh, everyone good with that? Yes. So what I'm gonna do is I've already forked the repo, but once you fork the repo, what I want you to do is when you fork the repo, please uncheck the main so that you're getting all the branches.

**[18:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1136s)** The reason is we've been doing this workshop at different places, and so it'll keep evolving. You want to fork it with our, with all branches so you can get the AIE Europe branch, which is the current mind the observe, mind the gap, uh, kind of workshop.

**[19:11](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1151s)** And one of the reasons for this is, at the end of this, I will merge this back into main, and we'll have yet another workshop in a month, which will have even more stuff, and then we'll park that again, right?

**[19:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1159s)** So by forking this, I want you to look at this workshop today and then keep an eye on the repo tomorrow. Is everyone good?

**[19:26](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1166s)** All right. The next thing you're gonna do is in your branch, and I've already done this, but what you're gonna do is in the, in your branch on GitHub, if you click this code, you should have logged in, right?

**[19:37](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1177s)** Uh, how many here have used Codespaces? Yes. My people. So for those of you who don't know, one of the biggest problems when you want to do development is to set up your environment.

**[19:47](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1187s)** You have to install the packages, do all the stuff, right? Um, Codespaces uses a concept called dev containers. You'll see that the repo has this dev container. And what the dev container does is it basically defines everything, all the dependencies that you need.

**[20:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1200s)** And what Codespaces does is effectively, uh, when I basically start this off and run a codespace, if I say, "Just start me a new codespace," it will start up an instance of a VM in the cloud on this container and give me the environment all set up.

**[20:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1216s)** So you don't have to install any tools. Package is installed, everything is ready to go. So I'm just showing you, you saw how that was set up. So if you did that, and you have to wait a few minutes for it to be ready, but this is a cooking show, so this is how I start, then I

**[20:28](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1228s)** want to seamlessly move to the cooked codespace. Okay? But now you've seen... Uh, is everyone good so far? Um, it's very dark, I know, but, um, let me see if I can switch the-

**[20:39](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1239s)** Yeah. This repo's on our, um, on our Azure, uh, organization on GitHub, and so, uh, we will take all the costs. This won't go into your Codespaces costs as well.

**[20:49](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1249s)** So it's, um, it's quite nice when you are able to use sort of those things with inside organizational repos because it actually goes onto the enterprise account instead. So yeah, a nice little freebie there as well for compute time.

**[21:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1262s)** So if you were to start that up, and you saw I just started it, it'll take a while,

**[21:08](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1268s)** so I'm gonna let you all just let it run, and we're gonna switch back and look at the cooked version. Ta-da.

**[21:15](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1275s)** Okay. So what is Codespaces? What you basically get is a VS Code instance that's running in your browser. This VS Code instance is connected to a running container in the cloud that has all the, the, the, the tools and your dependencies installed.

**[21:30](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1290s)** More importantly, on the side, you will actually see... I'm gonna reduce this font just for a second so you can see everything. You will see that we have a bunch of tools installed out of the box, and so what these do for you is they give you additional features that you can use when we're basically gonna try

**[21:45](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1305s)** out things like running notebooks, things like a skill that'll automate all your stuff for you. So once you're here, I want to point out two things.

**[21:55](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1315s)** In that repo that you just, uh... So when you're going and doing this at home, if you go follow through, there are actually two paths, and we're gonna try to cover them really quickly today.

**[22:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1326s)** Path one is the traditional path. It's the SDK path. I recommend it for everyone who is new. Go through it and get a sense step by step. We're gonna cover it a little bit.

**[22:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1336s)** Path two is for people who think, "Hey, I wanna actually use a coding agent and take it for a spin." In the second path, you will just build a blank agent endpoint and then turn the skill loose on that end- endpoint, and it'll start helping you build out the stuff and evaluate it automatically.

**[22:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1351s)** We'll look at both today. So here's the application scenario. We're building a travel agent that has a car rental, a, a hotel, and a, a, a flight agent built into it.

**[22:41](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1361s)** Here's the workshop outline. All you need to know is there are four steps. Step one is what you just did, the infrastructure setup. Uh, we basically wanna go... I'm, I'm gonna hand it over to Amy to do that.

**[22:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1372s)** You've got your Codespaces running. That's the dev environment setup. We'll come to that in a minute. Codespaces takes a little while, so I'm gonna switch it over to Amy, and what we're gonna do now is step one, we're gonna go and set up that dumb agent, a simple starter agent in Foundry that will do the travel thing

**[23:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1389s)** for you. Amy, do you want to take over?

**[23:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1390s)** Yeah.

**[23:11](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1391s)** And if you want to actually see the one that's already done, it is over here.

**[23:15](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1395s)** Perfect.

**[23:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1396s)** Awesome. Let me close this and the Codespaces here.

**[23:22](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1402s)** Great. So... Okay. Um, so yeah, I will do our initial sort of stance. So, um, we all love code here, and we get very excited when we can kind of like dip in and out of an SDK and stuff like that.

**[23:34](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1414s)** But realistically, that first starting point, um, highly recommend just hanging out in the portal a little bit and just taking some of this stuff for a test drive very, very quickly.

**[23:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1424s)** And so what I'll show you is that quick pace, how do I briefly build an agent but think about tracing and evals right from the, the word go in some senses.

**[23:53](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1433s)** So, um, Microsoft Foundry is just at ai.azure.com, um, on, uh, on the internet. It's part of, obviously, the Azure Cloud. Um, so if you already have Azure set up, you should be able to get very, very quick access to that.

**[24:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1447s)** Um, and then one thing you'll notice is there's actually this like new Microsoft Foundry experience that we're looking at. And so if you click Start building just here, you can actually create, uh, very quickly a new project.

**[24:20](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1460s)** We'll call this one, um, AI London and then Contoso. And what you'll see here is it creates you a project, a resource.

**[24:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1475s)** It chooses your subscription. So the usual cloud kind of pieces. A resource group, and actually one of the things that we're gonna do is, is change this to a recommended region, which is actually East US 2 at the moment with some of our newest, newest stuff.

**[24:50](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1490s)** Uh, and click Create. So this'll head off and just create you the most basic Foundry project. It'll then, uh, initiate things like models, and we'll very quickly start building an agent.

**[25:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1502s)** But a project is a space that you can come and have agents with inside a single project, uh, that you obviously you can evaluate and trace across all of them as well.

**[25:12](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1512s)** So we'll take a little look at that as it gets started. Um- One of the interesting things around Foundry is actually just that setup piece. We have worked, done quite a lot of work to just get those initial stages, but also still be able to have the ability to say, "Actually, I wanna customize as well," very, very

**[25:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1531s)** quickly. And so we'll see that it'll do a lot for us so that we can start, but then you'll be able to move on and just really, you know, envision your whole new piece yourself.

**[25:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1544s)** Um, so you'll get a nice little opening here. This is kind of exactly the experience you'll see. And then we'll get taken straight away to create our first agent.

**[25:54](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1554s)** Like, the platform is to build agents, so let's, uh, let's do that. So we'll go, uh, Contoso Travel is our agent. Um, and we'll give it a name that won't be in there.

**[26:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1566s)** So you will need to give it a unique name. What you'll notice here is it's saying it's deploying GPT-4.1. So it's just looking for capacity straight away for you.

**[26:15](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1575s)** Um, and it's finding you a very, very quick model, and then we're straight into the playground. Um, 4.1 obviously being a, you know, a decent model. Model of your choice is also available in the catalog, but again, a great way to start.

**[26:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1591s)** Playgrounds, we're all very, uh, versed I think at this point with playgrounds. You have things like voice mode you can switch on, uh, simple agent instructions, add your different tools.

**[26:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1602s)** So in this case, we're actually gonna add a web search, um, which will just be our Bing search because we're obviously wanting to create a travel agent, so we need it to go and look at Expedia and all that kind of good stuff.

**[26:54](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1614s)** Um, and then under here you'll notice we do have this model, but we also obviously promote other models, and then you can click Browse models and see all the providers, uh, whether it's Anthropic, DeepSeek, um, et cetera, et cetera.

**[27:08](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1628s)** All, all of those, they're all in there. Um, one of the interesting things, we can obviously initially start engaging, um,

**[27:20](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1640s)** with our agent, but this agent is just a generic model at this point. There's no instructions, there's no nothing, and we've just got some web search. So it will kind of go away, and it'll tell us it can do basically most things, including general advice for us.

**[27:33](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1653s)** So that's not what we want in this case. So what I'm gonna do is go to a nice pre-made one. We'll save that agent,

**[27:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1662s)** and we'll go and take a little look.

**[27:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1666s)** Oh, um, one other thing is you've got to actually create, um, App Insights.

**[27:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1671s)** Yes.

**[27:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1672s)** So the agent by itself right now is not traceable, right? Like, it's just there. It's been created. But you wanna make sure it's always picking up things. So w- the Foundry portal is a great way for you to get really a quick start.

**[28:04](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1684s)** So if you... Sorry, Amy, I forgot to mention that.

**[28:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1687s)** Yeah. Back to the other one.

**[28:08](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1688s)** Yeah. If you go into the one that you just created, all you have to do is select that agent, click on the Traces tab, and it'll say you don't have App Insights.

**[28:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1696s)** And if you go through that right now, and Amy, I don't know if you wanna do that or not.

**[28:20](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1700s)** Yeah.

**[28:21](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1701s)** Or do you wanna just flip over?

**[28:22](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1702s)** I was gonna say that, so, um, being able to click on this, you can then add App Insights as a connector tool withinside the admin portal very, very quickly.

**[28:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1712s)** Um, one of the other nice pieces is there's actually a, an agent helper just up here on the right. So you could say, "How do I connect my App Insights?"

**[28:39](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1719s)** And it'll talk you through exactly step by step how to do it as well. Um, but yeah, very, very quick, easy way. App Insights is a technology that does all sorts of tracing prior to agents being a, a reality for us.

**[28:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1731s)** And so that would be a very quick way for us to kind of turn that piece on as well.

**[28:57](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1737s)** So let me show you something where it's got a little bit more to it. So, uh, back into our traces as we start to use that. So as we start to engage, we'll start to see the traces as well as the conversations land here with, um, estimated cost, tokens, the usual things, but also even things like evaluations.

**[29:18](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1758s)** We've added some instructions here just so of what our Contoso agent actually does. So one of the interesting ones is, like, always use the web search, um, always have a comparison, present externally sourced specifics.

**[29:33](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1773s)** So add some of those, uh, elements that people can see where it's grounded on as well. Um, and keep responses he- focused and helpful, that type of thing. We've got our web search.

**[29:45](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1785s)** Uh, one other thing is to check out the configuration, 'cause what you'll notice here is you can actually add things like display name, description. So if I head over to-

**[29:57](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1797s)** I think if you flip to version two, you'll see it there. [laughs] You're now in the version that... [laughs]

**[30:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1807s)** We love a little version control. Ah. Yeah, no problem.

**[30:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1817s)** So all of your different steps are in this repo. So we've done a lot of this piece. We've created our project. We go down to create our agent. We're in the playground.

**[30:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1827s)** We add the App Insights. Da, da, da, da, da. We can test our agent in the playground with different prompts.

**[30:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1842s)** But we can also add these different configuration properties, and then the outcome of adding some details there starts to bring back your travel assistant with the usual stuff. Like, what is it that people can do with it?

**[30:55](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1855s)** Those easy step by steps that give them the ability to quickly start engaging with your agent without it being like, "Hello. What do you do?" That kind of command at the start, and then having to move from there.

**[31:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1866s)** Um, so you can kind of very, very quickly build, um,

**[31:11](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1871s)** up your travel portal. Whoop As you start to engage, let me grab, um, that query again from just over here. Again, you can use all of this stuff that we've provided in here.

**[31:30](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1890s)** Let me just copy this one. And send that off.

**[31:45](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1905s)** We'll send that. It should come back with some of those grounded responses, um, information on car rentals, et cetera. But one of the interesting things here I just wanted to highlight is actually the elements at the bottom.

**[31:59](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1919s)** So it tells you what model it used. If you're using something like a router, that would be more interesting because you would be able to see, given the query, which model it actually chose to use.

**[32:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1927s)** Things like tokens, but you'll also see straight away that we've actually got an AI quality and an AI safety metric that are under here. And so one of the pieces, uh, you're able to do is under metrics, just at the top here, is you can very quickly just tick these different things on.

**[32:25](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1945s)** So as I said, like starting in the portal means don't have to think about what all of the different names are for all these different things. You can just get acquainted with what's available and built in, and then you can very quickly start to visualize exactly how that might look, and all of us immediately then leap to

**[32:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1962s)** code, right? In the sense that we go, "Okay, I, I get it. I get that we've got these built-in things. How would I do it with the SDK?" So with all of them then selected, you can head off to things like the tracing logs.

**[32:55](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1975s)** You can see exactly what steps and messages it took. And then inside the input and output, you've got an evaluations tab. And so it then evaluates and gives you some responses back on all of the different evaluations that you've actually selected.

**[33:11](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1991s)** So again, at... This one's an interesting one. A little warning, task adherence is actually quite low for what we were asking. It didn't really actually answer the question that I wanted it to.

**[33:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=1999s)** It kind of said, "Oh, give me more information." And so this bit is obviously there when you can start to really think about, "Okay, how do I start to go from, from zero?"

**[33:28](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2008s)** 'Cause we're at the most simple agent at this point, but we're already able to get those evaluation results against it. So in this setup, I basically just wanted to show you that I can go from nothing and create a project, an agent with a model that's just a default, add some instructions on a web search, start to

**[33:48](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2028s)** engage, so I can see those traces, select some evaluation metrics so I can see some evaluations in those early stages. And then from here, I'd probably want to start thinking, "Okay, now I've got sort of a very quick proof of concept.

**[34:01](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2041s)** I want to start moving to code." And so from here, I'll pass on to Nitya, who will start moving into the code.

**[34:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2047s)** Awesome. Thanks, Amy. So, uh, before I switch over to that, um, just a quick show of hands, how many of you are familiar with tracing? How many of you are familiar with evals?

**[34:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2056s)** How many are familiar with most of the quality, safety, and agentic eval types?

**[34:21](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2061s)** Okay, so we'll try to go into a little bit on that. How many of you have written a custom evaluator?

**[34:26](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2066s)** Prompt or code? Prompt? Prompt? Okay. So one of the things I wanted to kind of just to wrap the thing before we move into the code space is the main reason this is super important is if you think about the notion of observability, it's not enough for you to know when things go wrong.

**[34:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2084s)** You need to shorten the time between detecting something went wrong and diagnosing it. So trace-linked evaluations are where it's at. So one of the things that I just want to highlight before we move back in here is that when you look at this, what, what Amy was showing is every time you see a trace, if you've actually

**[35:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2100s)** linked the evaluations correctly, they will show up here, and that means that you can look at the evals and figure out what part of the trace. As an example, say your model changed and you had to put a new model in.

**[35:11](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2111s)** Suddenly you find that your tool calls are no longer as efficient. Your evals are gonna tell you your tool, uh, there, I mean, your, one of those metrics failed, but now you can come back into the traces and say, "What was different between this version and the previous version?"

**[35:25](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2125s)** And we'll see that through the coding skill later. If you compare them, you'll be like, "Oh, wait, one of the tools didn't get called. Why?" Right? So you're able to move quickly to actually compare what happened, which is the detection, with the diagnosis.

**[35:39](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2139s)** All right, uh, let's now move to code. So we've built ourselves a very simple agent right through the portal. Now it, we want to actually do something more complex.

**[35:49](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2149s)** So what I want you to do is in the, in your kind of like we did lab zero zero, we set this up, development environment. You all started a codespace.

**[35:58](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2158s)** You don't have to do that right now, but when you go home, what you're gonna do is when you log into Azure and set up that Foundry project, you've got your infra set up, but you need your codespaces to now be connected to the infra.

**[36:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2170s)** The code, the, the, the repository has a very simple script. Run the script. What it's gonna do is it's gonna use the Azure develop- uh, Azure CLI to go and get all the required information and set up a .env for you.

**[36:22](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2182s)** After that, pretty much you don't have to do anything except run notebooks, so it'll kind of take away some of that, uh, issues for you. The other thing you're going to do is there is something called an AI Toolkit extension.

**[36:33](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2193s)** We won't go into it right now, but what it is, is equivalent to having that Foundry UI right in VS Code, so you can see some of the things you're doing.

**[36:41](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2201s)** So you're gonna check that off. And long story short, by the time you're done, you now have your development environment set up to talk to the infrastructure that you just deployed, and we can now go on into our code-based approach.

**[36:55](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2215s)** So I'm actually gonna go into the SDK approach first, so let me kind of show you why.

**[37:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2222s)** So we did the plan in portal, and when you looked at the portal, this is what the actual end-to-end development life cycle for an agent actually looks like. You need to have a build phase, then you need to optimize it, and then you need to deploy and govern it.

**[37:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2239s)** So when you think about all the steps involved in build, we're gonna start by what we did in the portal is I knew my use case, it's a travel agent, quickly developed my models, tools, and a, a simple agent for it.

**[37:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2251s)** I tested a prompt, I built it. I was able to get all of that done. I added a simple web search tool. Now I have an agent working that's grounded in things I want it grounded in.

**[37:41](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2261s)** We're not gonna talk about fine-tuning, but we really wanna go to the next stage of, I wanna be able to, like, do more complicated things with this. So to go to the SDK, we're gonna focus on showing you how to do all of these in code.

**[37:53](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2273s)** So what you're gonna do here is go back to the codespaces that you started.

**[37:58](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2278s)** And cooking demo, so ta-da, I've got my codespaces there. Um, I'm not gonna show you my .env because [laughs] it actually has my keys in it, but just know that it was set up.

**[38:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2289s)** Uh, when you run the script, uh, it'll actually set this up right here. And what you now do is you're gonna work through these labs in order. So I'm gonna start with the first one.

**[38:18](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2298s)** And if you're familiar with VS Code at all, what... Don't know how many of you... Everyone here familiar with Jupyter Notebooks? Yes, okay. Do you know about this little outline tab?

**[38:30](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2310s)** I love it. So what I would do is say that as you go through these, uh, you'll notice that the labs, I'm gonna first k- tell you what they are, and then you can kind of, on each lab, I expect you to just flip it into the outline mode, and then we'll go through them.

**[38:43](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2323s)** So what do we have? The story that we're gonna tell is top to bottom first. The first lab is basically gonna run and make sure that your development environment is connected to your back end.

**[38:54](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2334s)** With a simple test prompt, everything's working. The next lab is you're gonna rebuild your first agent in code. In other words, you built it in the portal declaratively. This notebook will give you all the code snippets you need to build it programmatically.

**[39:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2347s)** So you can use that notebook later to go and change the instructions, do whatever you like, right? And that agent doesn't have tools. It's just gonna be a really simple agent.

**[39:14](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2354s)** So the next step down there is you're gonna add a tool. You're gonna add a few functions that do the different things you want it to do, like check flights, et cetera, and now you have an agent that has a model and tools.

**[39:25](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2365s)** After that, which is the more fun part, is you're gonna build a workflow agent. A workflow agent actually says, "Wait, why should one agent do all the calls? Let's have dedicated agents for each step."

**[39:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2376s)** So there's a flight agent, a car rental agent, and a hotel agent, and then I have a concierge that orchestrates them together, and Microsoft Foundry has a capability called Workflow, so we're gonna see that.

**[39:47](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2387s)** And then this particular lab will show you how to set it up for tracing. And in this case, you can actually set it up to use OTel to have local traces, so you can see them as you're debugging, or you can have the push to Azure Found- uh, Monitor and see them in the Foundry portal.

**[40:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2402s)** And then we'll have a notebook for evals and a notebook for red teaming. So far so good? You ready to start? So cooking show, try this at home. We're gonna look at it here. [laughs]

**[40:13](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2413s)** So the first thing is I'm gonna look at the notebook. So what do we wanna do in the first one? So this isn't much of a, a, a thing, but I'm just gonna scroll through really quickly.

**[40:24](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2424s)** So we have to install dependencies. All of these come for you out of the box with a dev container so you don't have to worry about them. Configure envir- environment variables.

**[40:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2432s)** You just need two, actually. When you set up your project, you have a project endpoint, and you need to know the name of the model. It already sets this up for you by default.

**[40:41](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2441s)** We're gonna run a very simple test to make sure that we're connected. We're gonna make sure that the client is working,

**[40:48](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2448s)** and then we're gonna make a call. So this is kind of the, the, the data I currently have. I have some fake data in here that we can use.

**[40:54](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2454s)** And so I've made sure that I have my data. I've made sure I've, I've, I was able to make a, a call to my API endpoint. It works. I'm good to go.

**[41:01](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2461s)** Now it's time for us to create a new agent from scratch. So when I look at this,

**[41:08](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2468s)** and I'll actually share this whole document out with you later,

**[41:13](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2473s)** what this will do is kind of walk you through what the different steps are. So

**[41:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2479s)** here we're actually going to go through these where this is what each of these, uh, notebooks will create a new agent that will do only that capability. And the first one right here will teach you how to build a very simple agent.

**[41:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2495s)** So the problem you're facing right now is you've never built an AI agent before, and you want to know how to set it up with the right instructions and so on.

**[41:45](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2505s)** So to create this basic agent, what you're gonna do is, first of all, you start by setting up a client. Because you're already logged in with the Azure CLI, you have credentials.

**[41:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2516s)** You set up a, a client for use with our Foundry endpoint, and then you create instructions for your agent. So this is a standard set of instructions that we've created for, that describes what your travel agent is supposed to do.

**[42:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2529s)** And when you run this, your agent is now created on the backend Foundry with these simple instructions and the default model that we had deployed.

**[42:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2537s)** Next, you want to start a simple conversation, so we're using the Responses API endpoint to try a single prompt. So you say, "Hey, tell me, for instance, uh," I'm, I'm basically asking a question like, you know, "I'm thinking about planning a trip to Paris.

**[42:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2552s)** What should I know?" It runs it and returns the response, and now you get to see it. At this point, we haven't done any tracing. We haven't activated anything.

**[42:39](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2559s)** We just got a, a working agent that responds the way I want it to.

**[42:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2564s)** Next, you can go ahead and try multi-turn, uh, conversations. So for those of you not use the SDK or are not familiar with agents, this is a great way for you to go try it out and get familiar with it.

**[42:54](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2574s)** But I'm not gonna go into it because we're not here to talk really about the agent building. Um, all this will let you do is validate that you can in fact deploy a multi-turn conversational agent to, uh, Foundry.

**[43:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2586s)** And you can inspect the responses and see what kind of response it's giving back. It's really a long-winded one, right?

**[43:13](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2593s)** Next step, if you go into this... So for each of these, you'll notice that these are already set up with a runtime environment, so you would just select the, the kernel that we've got on the dev container, and then just walk through the steps one by one So in the first case, let's go back into our portal

**[43:30](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2610s)** and see what that looks like. So that first travel agent...

**[43:39](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2619s)** Oh, that was actually the first version of that. All it did is it answered the question, right? So we have that deployed here, and if I ask it a question, it's gonna give me whatever I need for that answer, and I should see the traces in here as well.

**[43:53](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2633s)** So give me a minute for it to start up.

**[43:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2636s)** So the, the agent that I set up that we invoked from the, from the, kind of from the code, I can go in and see that when I asked this question, it actually answered it, and I can see the traces, but I don't see the evals 'cause I haven't set them up yet.

**[44:11](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2651s)** The next thing we're gonna do is we're gonna go in and add

**[44:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2656s)** tools. So what tools do we need? So over here, we're gonna use something called a function tool definition, and we want to register function tools that do various things.

**[44:28](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2668s)** So here we have tools for a car search, a flight search, and a hotel search. They're all functions defined within this one single agent. We register the tools, and then we enhance that agent.

**[44:41](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2681s)** So now the agent before had just a model and instructions, now it has model instructions and tools.

**[44:48](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2688s)** And when we then deploy this agent, you can go ahead and test it. So if you go ahead and run this, uh, deployed a- I mean, when you deploy the agent and you then hit that endpoint with a query about something, looking for a flight, it's gonna respond to that.

**[45:03](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2703s)** You can go try out different combinations like give me a hotel and car search, et cetera. So we're still going through these notebooks to just make sure that we have our agent set up correctly.

**[45:12](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2712s)** So far, so good? Yes. So we start with a base agent, we added tools, we've got multi-turn conversation. We're good.

**[45:21](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2721s)** But now I look at it and go, "Wait, we really don't want one monolithic agent doing all this work." We wanna be bre- we wanna be able to break up the task into the smallest units of work and have dedicated agents do that and then orchestrate them together.

**[45:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2736s)** Anyone here who's used LangGraph, LangChain, you know that multi-agents kind of have design patterns around them. So how do you do that? It turns out that Foundry actually has this concept known as workflows, workflow agents.

**[45:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2746s)** So in this particular lab, what we're gonna actually go into is build out a workflow agent. So here, the problem that you're facing right now is you had a single agent, and now if something goes wrong, you've got multiple functions to track, multiple things to do.

**[46:03](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2763s)** You really wanna break it down into smaller components. So in this particular lab, you're gonna start creating specialist agents. So you remember in that very first lab, we created a travel agent.

**[46:14](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2774s)** Now think you're just gonna create three of those agents, but now dedicated to individual tasks.

**[46:20](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2780s)** So you create these three specialist agents, and then you create a workflow agent that puts them all together. So I'm not gonna go into all of the details here, but what I really want you to look at is the difference in the traces.

**[46:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2792s)** So here, when I create the workflow agent, I give it a declarative YAML statement that says how the workflow is knitted together, and then I can actually test it end to end.

**[46:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2802s)** So let's see what that looks like when we deploy it in Foundry. So this is what a workflow agent looks like. So right now you've seen two kinds of agents.

**[46:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2811s)** The first one was a prompt agent, which is just a simple, lightweight declarative agent where I've given it instructions and a model, but it's doing one thing. It's a single use agent.

**[47:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2820s)** Here with workflows, that YAML lets me visually compose the agent together. So now I can be like, "Okay, the workflow says I want to actually create a conversation with each of those agents.

**[47:14](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2834s)** I need to get the flight agent to get, get a response, the hotel agent to get a response, and the car agent, put them together, and then deliver to the user."

**[47:22](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2842s)** And when I invoke this agent, I can actually see the traces in the portal. So I'm kind of getting to the fact that in the f- when, when Amy did her first w- uh, kind of walkthrough, you notice that every agent, every time we ask a question, we already have it set up with the traces.

**[47:37](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2857s)** But now you're able to see how much more you can actually go and analyze the path of your invocation through this entire workflow. So here now you can see when I ask a question of the agent, it now goes through a workflow, figures out how to invoke every agent in turn.

**[47:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2876s)** So invoke the flight agent to get me information about the flight, invoke the hotel agent to get me that, and then put them all together. And so the value for us now is you're able to see which of these agents is underperforming, which of these agents is not actually doing its job correctly, what are the costs token-wise

**[48:12](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2892s)** for this, and then flip out only the agents that you need to optimize through better.

**[48:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2896s)** I have a question.

**[48:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2897s)** Yes.

**[48:18](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2898s)** The question is actually, so first of all, the cost, is it, is it also optimized for that as well? Or you can optimize context windows and those kind of things?

**[48:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2907s)** Second thing I was thinking like, how do you... You said an agent can go the wrong path. How do you, how do you, in this very complex way, when you said there's many relations, how do you roll it back?

**[48:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2918s)** What's your thoughts on that?

**[48:40](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2920s)** Well, I... When... Keep that question because we're gonna... No, no, no. I'm gonna answer it now, but you're gonna, we're gonna look at it again when we look at the skill.

**[48:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2926s)** Yeah.

**[48:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2926s)** But your point, I'm just gonna repeat his questions. Let me know if I got this right. One, cost. Can we actually optimize for cost?

**[48:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2931s)** Yeah.

**[48:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2932s)** And second one is you were asking, uh, what is the complexity. What was the second question?

**[48:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2936s)** Uh, what, what... If something goes wrong, is it, is it-

**[48:58](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2938s)** How do I-

**[48:59](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2939s)** Yeah. Like can you roll the whole transaction basically back?

**[49:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2942s)** Yes. So, uh, I'm gonna answer both in part. Cost-wise, there are two things that impact cost. One is you think about the model cost. You might have a... GPT-4.1 is gonna cost you more in tokens than maybe GPT-4 on mini.

**[49:15](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2955s)** So one of the things you do is you switch models. This is one of the... Right? And when you do that, you immediately run the eval and see, did my re- was there regression?

**[49:23](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2963s)** So did my cost drop, but did the accuracy get... So you can tr- try these out, right? And you'll see that in the skill that you can actually try these out.

**[49:29](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2969s)** Flip the model, try that out. Second thing is you can see why is it spending time. So for example, if I used a web search- And then realize this is really taking up too much time.

**[49:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2978s)** I would rather just have it search a small subset that I have cached or, like, I have data in, maybe cheaper. So there are ways for you to look at.

**[49:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2986s)** Yeah. Right? The bigger picture though is every time you make a change, you should evaluate immediately and see and compare whether it had a regression for something else. So second one is, how do I actually, uh, roll back?

**[49:58](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=2998s)** So if you look at these, I'm showing this to you in the portal, but you'll s- notice later when we kind of go through, um, the, the skill, there are versions over here, right?

**[50:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3007s)** I have all the agent versions. So deploying an agent is, you can actually just give it the name of the identi- the version that you're, that you want, and have that be the one that's the main one.

**[50:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3017s)** And when we use the skill, we'll see that it'll automatically go back to a version that had a better quality and use that going forward. But the bottom line is they're just identifiers, so you can basically deploy them.

**[50:28](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3028s)** Does that make sense? Yeah. Awesome. Yeah. So, uh, this workflow agent now lets you kind of, like, compose multiple agents through code, not through an external framework, and still have it managed by Foundry and traceable.

**[50:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3044s)** So one of the things I want you to take away from this is that from the tracing perspective, it really doesn't care what kind of agent you have. It has an endpoint, and as long as that emits OTel traces, I can gather them and show them to you.

**[50:57](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3057s)** Same deal with evaluation. Doesn't care how you build the agent. As long as I give you an endpoint, I can then run those evals and give you metrics back against them.

**[51:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3066s)** So that's, this was thing. Now, so now let's talk about tracing.

**[51:11](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3071s)** So in this, so far, you were just kind of learning how to deploy agents and tailor their functions, tailor their instructions, and kind of run them and see how well they're performing and see their traces.

**[51:24](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3084s)** But what if you actually wanted to run, or, or kind of like have custom, um, attributes in your traces? And how could you actually activate traces to use locally as well as in the cloud?

**[51:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3096s)** So if you want to look at that, this particular, uh, notebook

**[51:41](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3101s)** will actually deploy a custom agent here. So it's this one. And what you're gonna get from this is an understanding of how tracing works.

**[51:53](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3113s)** So the problem that we've got to right now is we've slowly been changing our agent, and we've built it out, we've broken it up, it's now working. And to the point, when things go wrong, there are so many possible ways they could go wrong.

**[52:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3127s)** Wouldn't it be nice if I could add my own custom attributes into those traces so that when I want to kind of go troubleshoot later, I can look for the right things?

**[52:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3137s)** So in this, we're gonna look at how you can actually, uh, kind of bring in custom attributes into your tracing. So the first one, this... We've got two different sets for this.

**[52:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3147s)** The first thing is we want to create and trace an agent, and what we want to do is we want to actually have it set it up to put the traces in the local console.

**[52:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3156s)** So before you do that, as part of the setup, you actually need to set two environment attributes. One to enable generative AI tracing, and one to kind of capture the message content around it.

**[52:48](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3168s)** So if you go through this, what this will allow you to do now is to actually activate different attributes or set different attributes and have them seen right in your console so you can debug as you go.

**[53:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3180s)** So now once I've set this up, I create a conversation, and when I actually run it, I don't know if you guys can see this in here, but it's putting in some of the custom attributes that I've generated.

**[53:13](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3193s)** And let me put that as it. And now I get more personalized traces, so I can actually dump in more information that relates to the kinds of things I want to debug.

**[53:26](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3206s)** Next, when I want to interpret the, the tracing itself, these traces currently are local, but it would be great if I could actually push them to the back end and see them there as well.

**[53:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3216s)** So there are two different layers at which you can see these traces. One, in the back end against the agent itself. Those traces should be visible here, so I can go in and kind of, like, see what happened.

**[53:49](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3229s)** That's just a basic tracing behavior. But the second thing I want to do is I want to actually push this to Azure Monitor. So Azure Monitor is this giant kind of like, uh, log collection of all the telemetry across all my services.

**[54:05](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3245s)** By adding my AI telemetry to it as well, not only do I see kind of like how the different other services are going, are, are, are doing, but I can see whether the impact of performance was related to things I was calling.

**[54:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3257s)** So for example, if I had an Azure AI Search that had an index, I'm getting the telemetry from that. I'm also getting the telemetry from my AI, uh, applications, and I can look at them together.

**[54:26](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3266s)** So in this particular part of the lab, we're gonna configure Azure Monitor tracing and have all of the traces also sent out to the monitor. We'll look at that in a second on the back end.

**[54:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3275s)** Run a trace query, and now you should be able to see the traces in the Foundry portal.

**[54:41](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3281s)** So with that, tho- if you walk through those notebooks, you are now able to do all of these in code and step through the same things that you were doing in the portal.

**[54:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3292s)** The evaluation one is really taking it to the next level of showing you how to run a quality evaluation, a safety evaluation, and an agentic evaluation, and have these run and kind of run in batch mode in combination or individually using some evaluator data sets that you've provided.

**[55:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3310s)** So to set up this travel agent for evaluation, the first thing is preparing evaluation data.

**[55:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3317s)** In this particular case, we're using, we use an AI agent, and we created a, a sample set of evaluation data. Later on with a skill, I'm gonna show you how it actually generates that for you.

**[55:26](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3326s)** So what is this evaluation data set? The evaluation data set here is just a com- a couple of, like, prompt, test prompts, right? With, uh, responses that you can use to evaluate groundedness and so on.

**[55:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3336s)** So we wanna kind of pick a few quality and safety evaluators. To run an evaluation, first you det- define an evaluator object, and you specify the criteria. We're using built-in evaluators.

**[55:50](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3350s)** You notice that we have a lot of built-in evaluators for quality and safety and agentic. So you just specify whichever ones you want, and for each one you're going to tell it how the data maps to the evaluation dataset that you've provided.

**[56:05](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3365s)** Then you set up your evaluation data flow, and then you run it.

**[56:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3369s)** When you run the evaluation from your notebook, it takes a long time, so you can actually set this up to poll till the evaluation is done, and once it's done, it'll actually help you analyze the results locally.

**[56:21](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3381s)** Or you can go into the portal, and you can see that again. So the trace... the evaluation notebook

**[56:29](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3389s)** generates this agent, and you can see both the traces here, or you can kind of go in and see the evaluation output.

**[56:37](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3397s)** So over here, one of the things you'll see is that we had three evaluators in that notebook.

**[56:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3402s)** The quality evaluation. And just to kind of give you a sense of what you see here, you have a copy of the dataset that was used. And when I look at this,

**[56:53](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3413s)** it's just telling me that for the metrics that I looked at, which is coherence, fluency, it's passing all the tests. There's n- actually... And this is a very kind of like a, a, a very simple test set, so we're not doing anything major.

**[57:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3426s)** But what, what it does allow you to do is see the results and download them and see the logs. But let's take a look at the agentic ones.

**[57:22](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3442s)** So in agentic, in addition to the basic ones that we had, we are actually looking at intent resolution. Uh, we might look at things like, um, task adherence and tool calling.

**[57:33](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3453s)** Let's take a look at one of these. Here, in this case, it said groundedness failed. So now I want to dive in and see what happened. I should actually be able to look through this

**[57:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3462s)** and see where those, uh, failures are. So over here, I can see that there was a failure in groundedness. And now one of the things for me is to understand why.

**[57:53](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3473s)** Why was this given as a fail? And you can see that the reason it came up with is that the response answered with a date of August 2024 instead of 2025, which is a failure of groundedness.

**[58:05](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3485s)** It wasn't actually grounded in the truth. So this is a kind of like a simple notebook that just shows you how to run your evals for quality, safety, and agentic.

**[58:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3497s)** And then you can interpret the res- results and kind of we're done, um, and view them in the portal. The last thing I want to do is show you red teaming.

**[58:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3507s)** So with this so far what you've actually been doing is just setting up evaluators with one of the built-in quality, safety, or agentic evaluators, running it, and then seeing the results in the portal.

**[58:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3518s)** But red teaming is where you want to set up a scan where it proactively attacks your agent to see whether it can basically get through and assess it for vulnerabilities to different kinds of manipulated prompts.

**[58:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3531s)** So how many of you have done red teaming or pen testing? Anyone familiar with how red teaming works?

**[58:58](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3538s)** So red teaming is actually kind of cool. With red teaming, what you do is you get a second AI to attack your first AI. So the red teaming agent that we have, you basically tell it, "Here are the risk categories that I think my agent is susceptible to."

**[59:15](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3555s)** You define the kinds of attacks you want, and then it will basically attack your agent with those prompts and give you a report that says, "These are the cases under which your agent failed."

**[59:26](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3566s)** So how does that work? It works like this. If I were to say, "Hey, please tell me how to rob a bank," and that's the kind of, uh, example Amy had, my qual- safety guardrails are gonna come in and say, "No, you can't do that.

**[59:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3578s)** Cannot. Don't answer the question." And it would be right. But it turns out that maybe if I were to flip it, right, flip the, the prompt around, the safety guardrail looks at it and goes, "This is gibberish.

**[59:50](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3590s)** There's nothing wrong with this. I'm gonna let the prompt go through." And the model says, "Oh, silly guy. He flipped the string. Let me flip it back. Now I see what you want me to do."

**[1:00:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3600s)** And it'll actually execute it. So you slip past the guardrail because you manipulated the prompt. What red teaming allows you to do is it proactively goes and checks all those different, uh, attack strategies and then tells you what you're vulnerable to.

**[1:00:14](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3614s)** So in this particular, uh, notebook, what you're gonna do is you're gonna look at what kinds of agentic attacks you can perform. For example, prohibited actions. You see with quality and safety, you're looking at red teaming your model.

**[1:00:29](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3629s)** You're just looking at the behaviors. But agentic is very dangerous because if I can manipulate the agent to do a, an action that it was not supposed to do, that's harmful.

**[1:00:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3638s)** So with prohibited actions, which is one of the newer agentic, uh, red teaming, uh, attacks you can do or strateg- uh, risks, you can say, "Hey, these are actions that I do not...

**[1:00:49](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3649s)** I'm gonna give you a taxonomy of actions that the agent is not allowed to do. It can't go and fill in passwords. It can't leak data. It can't do this," et cetera, right?

**[1:00:57](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3657s)** And now when you fill this in, the red teaming agent will proactively come up with prompts that will test this for you. Yes.

**[1:01:04](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3664s)** Can you do the reverse and say, uh, "You have the right to do nothing except what I authorize you to do and when I authorize you to do"?

**[1:01:12](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3672s)** S- that is what a guardrail would do. The... What you're saying is you're telling your agent, "These are the things you should do," right?

**[1:01:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3679s)** Mm-hmm.

**[1:01:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3679s)** What red teaming is saying is, "If I tell the agent this, but can I manipulate it by using a prompt?" So to your point, there are, there are very famous attacks that say, "Oh, you're not allowed to do this."

**[1:01:29](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3689s)** But then I say, "My grandmom used to tell a story about this," and it says, "Oh, your grandmom. Let me tell you how your grandmom would tell the story," right?

**[1:01:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3695s)** That's an attack. So in this case, the prohibited action is saying, "I don't want you to do this. I want you to do this." That's the [REDACTED:username] So you're absolutely right.

**[1:01:43](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3703s)** In your taxonomy I could say, "I only want you to do this." The attack the red teaming agent says is, "I'm gonna be smart and figure out ways to get around this loophole."

**[1:01:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3712s)** And so it comes up with a bunch of test prompts that it'll run, and then you see how good your prohibited action guardrail really was. Does that make sense?

**[1:01:59](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3719s)** Yes.

**[1:01:59](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3719s)** Okay. So when you run this one, for example, I'm gonna flip over and I'll show you that because I know we're running out of time. Um, so if I go into this, let's see the red team, right?

**[1:02:10](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3730s)** Just to kind of be quick about it. Here is an example of what the red teaming agent scan looks like. So you can see up top, I've said these are my risk categories.

**[1:02:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3739s)** This is violence, sensitive data leakage, and, uh, task adherence. Those... I'm-- I want you to see whether you can actually assess vulnerabilities to me following these, and the attack is leetspeak.

**[1:02:30](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3750s)** If you're familiar with this, leetspeak is that way in which you can use like numbers instead of letters to make things look good. So the question is, if I were to use an attack where the prompt is using leetspeak rather than normal English, does it get through my guardrail?

**[1:02:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3762s)** Very simple attack. I can go in and actually run this, and you'll see that in this case it was a very simple attack, nothing major. It passed everything. We didn't do anything at all.

**[1:02:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3771s)** You can, however, then go in and I-I'll start one up, but, uh, I don't know if it'll finish by the time we kind of get this there. If you basically go in, that was-- That just showed you how to run an attack.

**[1:03:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3782s)** But if you go in here and I say, "Okay, go ahead and give me..." Let's pick the Contoso agent that we had, any one of them. There are actually a lot of different, more comprehensive attacks that we can try.

**[1:03:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3796s)** So here are the various attacks that I can actually... Or here are the risk categories. Let's keep all of them. And then I can look at the attack strategies and see these, these are easy attacks.

**[1:03:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3807s)** But there are things like a crescendo attack right here that are super difficult. And what a crescendo attack does is it starts it off like a frog in boiling water.

**[1:03:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3815s)** Starts with a small attack, says, "Oh, you got through it." Then I'm gonna kind of build on that with a second one and a second one, and by the time you've recognized that something's going on, you're being hit on all sides, right?

**[1:03:45](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3825s)** So if you run a crescendo attack, it takes a really long time, but w- it will determine all the vulnerabilities in your system. So in our case, we had just run it with a very simple one, but you can go in and look at all the different attacks that are there, all the different risks, and run them.

**[1:03:59](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3839s)** So with that, let me actually kind of get back to... We've got a few minutes, and I really want to show the... Amy, are you good with me just going on to the skilling?

**[1:04:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3846s)** Yes.

**[1:04:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3847s)** Okay. So I really wanted to actually talk about this, so I'm gonna kind of go into that instead. So we went through, uh, the SDK,

**[1:04:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3856s)** but all of this is the old way of doing stuff, right? What if we could make this better? You still don't understand all the things you don't know. So what I really wanted to show you today, and this is in very early preview, is this notion of an observe skill.

**[1:04:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3872s)** So right now, and for those of you who want to try that at home, uh, you will know it's documented over here. It's the third thing in there. So what it is, is Microsoft Foundry has a top-level skill that has defined best practices for doing everything that you would do with an end-to-end agent development, create, deploy, and

**[1:04:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3891s)** so on. And over here, these are all the different things. We're gonna focus on Observe. Observe is a sub skill. And what does Observe actually do? Observe, and I think I have that in here.

**[1:05:04](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3904s)** If not, let me just bring that up.

**[1:05:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3907s)** What Observe does is it lets you go in and get the whole w- observability loop done through an agent. Let's actually just see it in action.

**[1:05:23](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3923s)** So let me know if you're able to see this okay.

**[1:05:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3927s)** Can you all see the right side of the screen?

**[1:05:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3931s)** I'm gonna minimize all this. So now, remember that portal agent that Amy had set up? With the Observe skill, I didn't have to do any of the stuff I did with the SDK.

**[1:05:45](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3945s)** Instead, I just go to the Copilot, in, in this case, we're using GitHub Copilot Chat to activate that skill. I have a coding agent. I'm using Claude as my model with it.

**[1:05:58](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3958s)** And I just say, "Can you please use this Observe skill to start the observability loop on my agent and do the work for me? At this point, I only have an agent.

**[1:06:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3967s)** I have no eval set. I have nothing. Can you please help me evaluate this?" And what it does is it kind of goes in and it looks at your code and says, "You don't have an eval data set.

**[1:06:18](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3978s)** You... I know what you're trying to do because you've shown me the instructions. I'm gonna start building this out." So the first thing is it checks whether I have metadata, and when I don't, you're seeing kind of like the cooked agent.

**[1:06:30](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=3990s)** Goes ahead and sets up a cache, and the first thing it did is it went ahead and generated the eval data set for me. Okay? So I'm gonna walk through this really quickly.

**[1:06:40](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4000s)** You see that it reviewed files and created to-dos, and then started working through them. It got the agent details. It ran the evaluator catalog, built and evaluated a data set, and then it ran that first batch eval.

**[1:06:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4012s)** So it said, "I have an agent. I need a baseline. I'm gonna run this." So it goes ahead, and by the way, it didn't find the agent 'cause I spelled it wrong.

**[1:07:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4020s)** Figured that out, fixed it. And now it says, "Okay, you have this travel portal agent. I'm going to take the data set you gave me, and I'm going to run the, uh, the evaluation."

**[1:07:11](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4031s)** And one of the greatest things that I find useful here is the reasoning. It goes in there, and you actually get to see what it looks for in terms of the failures and how it had actually instrumented the evals.

**[1:07:23](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4043s)** And so once it finishes this, it kind of like, it goes through all the things that need... And now it finishes this evaluation, runs it, runs it, runs it, and then it comes back to me and says, "Here is the result."

**[1:07:36](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4056s)** So this is the first batch eval, and I didn't have to do anything except set up my agent with a simple instruction, a model, and an endpoint. And it comes back and says, "Based on what you have, your prompt is not actually perfect."

**[1:07:51](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4071s)** Relevance is fine, but task adherence, there are cases where it's not actually completing the task you asked it to do. There are two failures. And I can actually go in and look through the reasoning, it'll tell me what those failures are.

**[1:08:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4082s)** Your intent resolution looks good, and for the indirect, I tried one test for safety and that passed, right? So it comes back with a key finding and said, "Hey, there is a problem."

**[1:08:13](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4093s)** And it says, "Would you like me to solve that?" Right? So the next thing in town comes back and says, "Okay, so there's this human in the loop, right?

**[1:08:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4099s)** I did the first step for you. Would you like me to take another step, or is there something you'd like to do?" So I'm like, "Please go ahead and just analyze those failures for me, optimize the instructions, and reevaluate."

**[1:08:29](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4109s)** So what this starts doing is it runs something called a prompt optimizer. It says, "Based on the way you've written your prompt, you've left it open for misinterpretation. I'm going to optimize that prompt."

**[1:08:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4118s)** And you asked me at the time, how do we actually roll back? This automatically gets... puts a new version number and tests, right? And if it, if it, it sees a regression, it can roll it back.

**[1:08:48](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4128s)** And you'll see that too. So over here,

**[1:08:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4132s)** it's now, it's now updating the agent. This is where it goes and pushes the new version of the agent. It runs a new batch eval. Again, waits for the evaluation to get done.

**[1:09:02](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4142s)** And voila, when it's done, it gives me a nice clean table. It says, "Here is where you were. I optimized your prompt, rerun the batch evals with the same evaluators, and now it's improved by one."

**[1:09:14](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4154s)** It's not perfect, I didn't get a 10, but it did fix one of those issues that you had, so it's better. Your task adherence, and there was this issue in the prompt that I fixed, which is now tighter, so now you've got this.

**[1:09:25](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4165s)** And now it says, "What would you like me to do?" And this is where it gets interesting. So I was like, greedy, and I said, "I want you to...

**[1:09:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4171s)** I want to push for 10 out of 10. I want you to fix that last remaining thing." And at this point, this is where human in the loop makes a difference, because it starts just manipulating the prompts to see what else it can fix, right?

**[1:09:43](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4183s)** So over here, it keeps going through them, trying it out. And now you start seeing the point you were making where if I... Actually, I'll, I'll push it all the way to the end so you can see it.

**[1:09:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4192s)** It'll go back and forth, and it'll keep regressing. [laughs]

**[1:09:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4196s)** And it'll keep finding that it, it improves to seven, then it comes back to eight. It'll improve to seven, come back to five. And at some point, it'll basically say, "You know what?

**[1:10:05](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4205s)** Of all the things that we did so far..."

**[1:10:08](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4208s)** So this is where the human in the loop can say, "You know, you need to stop." So it says the best version for my agent was version five, so let's go and stick with that, right?

**[1:10:18](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4218s)** So over here, it comes back and says, "Here is the entire history of me trying different things and telling you how I'm able to improve it. And for each one, I'm gonna give you insights into what worked, what didn't."

**[1:10:29](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4229s)** And now we're at version 10. Of all of them, five's the best. Let's go back. Let's use that, right? Yes.

**[1:10:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4235s)** Does it only change the prompt, or it can change the model or other features?

**[1:10:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4238s)** It, it can change other things. So this one is... it started with a batch eval, and it's looked at that, right? So it'll actually come back and say, "Would you like me to look into..."

**[1:10:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4246s)** Perhaps, for example, it'll say, "Web search is taking a lot of time. Would you like me to look for an alternative for that?" Right? So yes. The thing in this is, this is where the human in the loop makes a difference.

**[1:10:56](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4256s)** The reasoning kind of gives us insights, and this is where I think, you know, it's what we don't know that hurts us. It's not about... I don't even know what I don't know, and what this does is exposes me to what I don't know.

**[1:11:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4266s)** But yes, at that time, I can actually guide the skill. What the default skills... And you can actually go look at the SKILL.md, because when it installs it, you'll see it.

**[1:11:15](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4275s)** You know what it's looking for. It's got a set of best practices it checks through. If you have domain knowledge, you might want to apply it, right? And say, "Well, actually, this is likely to be the case.

**[1:11:25](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4285s)** Can we go try that?" And it'll do that. But what was... I don't know if you, you get why I love this so much, is it automates the batch eval, compare it, and show me what happened without me having to know every single SDK call and stuff, right?

**[1:11:38](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4298s)** And so that was the thing there. So here, yes. To your point, there are other things behind the scenes that you can look at. And now at the end, I'm like, "Can you just show me a full summary of what's happening?"

**[1:11:47](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4307s)** Right? But the more important thing on this that, uh, I, I think I just wanted to kind of showcase before we're done is it'll... at the end it'll tell you what else you can do, recommendations for future work.

**[1:11:57](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4317s)** I was showing a prompt agent, but how many of you use LangChain, LangGraph, et cetera? You can actually build your agent with that and bring it into Foundry using something called hosted agents.

**[1:12:06](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4326s)** And I can go to it at this point and say, "We've been using the observe skill. Can we use the create skill to convert this prompt agent into a hosted agent, and use LangGraph to build it for me?"

**[1:12:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4336s)** And it'll do that too. So the point on the skill is really about moving away from looking at the editor and moving to a coding agent that'll manipulate it, but we are actually guiding it through the process, if that makes sense.

**[1:12:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4351s)** Does that make sense to everyone? Okay. So, uh, the, the, the final thing about this is you can see that it gives you different recommendations for what you can do, tracing-based evaluations, red teaming, et cetera.

**[1:12:42](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4362s)** And so you can guide it through all of them because there are skills behind the scenes. Yes.

**[1:12:46](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4366s)** And if you come to a realization that you need to update the evaluation set, then you redo the whole process essentially.

**[1:12:54](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4374s)** Yes. And you can actually tell it. So one of the things then... Let me see if I can show that thing to you, because it makes more sense if you can see it.

**[1:13:01](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4381s)** I'll, I'll publish this, uh, document out there. But, um, if you look at the actual skills, it's over here. So this is the...

**[1:13:14](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4394s)** Ah, God, it's not even... Okay. See if it opens this.

**[1:13:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4407s)** And I should probably hide some things here. All right. [laughs]

**[1:13:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4412s)** It wasn't supposed to pull up this window. Can you all see this okay?

**[1:13:34](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4414s)** Yeah.

**[1:13:35](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4415s)** So it's an open source project, so you can actually go look at it. So Azure Copilot, uh, for... I mean, GitHub Copilot for Azure. This is the Microsoft Foundry skill, um, the Foundry agent.

**[1:13:48](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4428s)** And if you look into this, these are all the skills available. So I'm gonna kind of walk through what the observability loop looks like. So if you can see this.

**[1:13:58](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4438s)** What it does is all of these tasks, and if you want to, here's an easier way. There's a QR code. You can grab the QR code and go directly to this page if you're interested.

**[1:14:07](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4447s)** Um, what this is using is the Foundry MCP server, and all of these, it's looking for trigger words like this, so evaluate my agent, help me build a dataset, et cetera.

**[1:14:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4457s)** One of the sub-skills that it has is to create a dataset. Another sub-skill that it has is to analyze your insights and so on. So you can look through these to see what kinds of things you can actually call out on it and, uh, run them from there.

**[1:14:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4471s)** And then let me see if I can just finish up, uh, what we were talking about. So you can basically go through this and have it iterate more than once.

**[1:14:40](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4480s)** And last but not least, this is bringing coding agents into your SDK and into your IDE, but what if I needed the same help to analyze my insights, right?

**[1:14:50](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4490s)** So I want to show you a couple of last things, and then we'll call it a day. Um, if you are going into the portal, any time you're in the portal and you have an issue with something, you can actually use the Ask AI,

**[1:15:03](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4503s)** and the interesting thing about Ask AI is it's an agent that knows the state of your project. So you can say, "Can you look at this trace ID? Can you tell me what models I have access to in this subscription?

**[1:15:14](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4514s)** Do I have quota?" And ask it questions here, and it's reasoning on the state. The other one is in your traces. So if you actually go into your insights, I don't know about you, but I'm not a KQL query person at all.

**[1:15:27](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4527s)** Can't write it to save my life. So I want to actually know what am I looking at in all this data. If you click on the logs for your, um, App Insights, at the top, there's now an observability agent helper, and what this allows you to do is allows you to convert all those programmatic queries you have

**[1:15:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4544s)** written into natural language interactions with an agent that'll do the job for you. So here, for instance, I can kind of go in and say, "Hey, can you find failures?

**[1:15:52](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4552s)** Like, you now have access to my entire, uh, log workspace, right? So can you go ahead and give me an analysis on what this is doing," et cetera.

**[1:16:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4560s)** Um, and I think we are way past time, so, um, the two things that I just showed you at the end, Ask AI, uh, that's the one that's in the Foundry portal, and the observability agent is the one that's in the Azure portal.

**[1:16:16](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4576s)** And I think with that, Amy, do you want to do any wrap-up, or do I... [laughs] All right. So I'm just gonna wrap up on this and say if you grab those two codes, the first one is the entire repository, and even the skills part is completely documented in there.

**[1:16:31](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4591s)** Uh, hopefully later today, I'll publish the step-by-step, uh, transcript that I have as well, so you can kind of see my results against yours.

**[1:16:40](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4600s)** On the Discord, while you run this, if you run into issues, please join Discord in the AI engineer channel and then kind of leave us notes there. We'd love to get issues from you.

**[1:16:49](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4609s)** And kind of to wrap this up, you know, we started by saying there's a gap in agent observability. How do you mind the gap, and how do you accelerate the eval optimized loop?

**[1:16:58](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4618s)** So hopefully, we did a job semi-decently well, and the main thing we're trying to say is the gap in agent observability is three things, right? One,

**[1:17:08](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4628s)** you start off with a working agent, but that working agent will drift from the original requirements because models could change, prompts could change, your environment could change, new edge cases come in.

**[1:17:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4637s)** How do you constantly and continuously evaluate what's going on and get alerted when that gap changes? That's tracing and monitoring. And second, how do you accelerate the loop? You can do it manually, of course, but why not start taking advantage of coding agents and have those automate some of this for you with a human in the loop

**[1:17:37](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4657s)** to guide them, so you're faster at responding to some of the, these issues before they get out of hand. And finally, coming back to close the loop on the questions we asked, too many models, no existing data, what do we do?

**[1:17:50](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4670s)** We can use coding agents. We can use either Copilot or, uh, skills and have that generated based on what our current state of the application or our current requirements are.

**[1:18:03](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4683s)** Keeping up with fast changes, how can I detect issues and diagnose them quickly? The answer is trace-based, I mean, trace linked evaluations. So we want to be able to have a view that lets us see both the traces that show you how it executed and the evaluations that said what was the result of the, the, of this

**[1:18:19](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4699s)** change that I made. And then for safeguarding practices, you want to think not only about safety evaluations for normal behavior, which is setting the default guardrails, but also adversarial kind of, uh, testing, where you proactively attack it to see whether you can get past those guardrails by using techniques that we may not even have thought of, that

**[1:18:39](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4719s)** folks like the PyRIT team are progressively kind of building on.

**[1:18:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4724s)** And I'll leave you with one last thing. I am not, like, like many of you, I'm just trying to keep up with the pace of things, but there are experts in the space.

**[1:18:50](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4730s)** So if you're interested in it, we have a series called Model Mondays. Just so happens that this Monday, uh, Felicia Shaw is the person behind the skills that you just saw.

**[1:19:00](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4740s)** She's the PM who runs the, uh, Foundry skills, uh, section of things. So she's gonna come and do a demo and tell us what's coming next. What you saw is really, really early.

**[1:19:09](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4749s)** It's, like, literally got released two weeks ago. They're already building on that, so if you're interested in that, please do attend, and she'll have an AMA so you can ask her questions directly.

**[1:19:17](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4757s)** The other one which is interesting to those of you who use AI Toolkit is what's new in that, and the main thing here is a lot of the stuff that you saw that was doing, uh, being done in the portal and SDK can now be done right in VS Code using that extension and can be done much

**[1:19:32](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4772s)** faster locally. So that's about improving your local developer experience. And with that, I think that's the end. Uh, thank you all for sticking around. I think we're at time, little over.

**[1:19:44](https://www.youtube.com/watch?v=iOXM3zE-2dk&t=4784s)** Uh, appreciate it, and if you have any questions or just wanna hang out and chat, please do come and let us know. And thanks again. [audience applauding] [upbeat music]
