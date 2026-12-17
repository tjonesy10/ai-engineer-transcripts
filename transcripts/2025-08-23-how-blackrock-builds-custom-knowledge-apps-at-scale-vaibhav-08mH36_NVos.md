---
title: "How BlackRock Builds Custom Knowledge Apps at Scale — Vaibhav Page & Infant Vasanth, BlackRock"
video_id: "08mH36_NVos"
url: "https://www.youtube.com/watch?v=08mH36_NVos"
upload_date: "2025-08-23"
date_precision: "exact"
duration: "18:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3666
---

# How BlackRock Builds Custom Knowledge Apps at Scale — Vaibhav Page & Infant Vasanth, BlackRock

[Watch on YouTube](https://www.youtube.com/watch?v=08mH36_NVos) · uploaded 2025-08-23 · 18:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/08mH36_NVos-blackrock-builds-custom-knowledge-apps-at-scale))

## Transcript

**[00:00](https://www.youtube.com/watch?v=08mH36_NVos&t=0s)** [on-hold music] Hi, everyone.

**[00:15](https://www.youtube.com/watch?v=08mH36_NVos&t=15s)** Thank you for having us. I'm Infant, Director of Engineering at BlackRock. This is my colleague, Vaibhav, Principal Engineer, and we both work for the data teams at BlackRock. And today, we are gonna talk about how we can scale building custom applications in BlackRock.

**[00:28](https://www.youtube.com/watch?v=08mH36_NVos&t=28s)** Specifically, we are talking about, like, AI applications and knowledge apps at BlackRock. Right. So just to level set before I get into the, uh, details. So BlackRock is an asset management firm, the world's largest asset manager.

**[00:39](https://www.youtube.com/watch?v=08mH36_NVos&t=39s)** What we do is our portfolio managers, analysts get a torrent of information on a daily basis. They synthesize this information, they develop an investment strategy, and then they rebalance their portfolios, uh, which ultimately results in a particular trade.

**[00:53](https://www.youtube.com/watch?v=08mH36_NVos&t=53s)** Now, the investment operations teams, you can think of that as the teams that are the backbone or the engine that make sure that all of the activities that the investment managers actually perform on a day-to-day basis, like, runs smoothly, right?

**[01:06](https://www.youtube.com/watch?v=08mH36_NVos&t=66s)** So these teams are kind of responsible for, like, a-acquiring the data that you kind of need, right, uh, to actually executing a trade, running through compliance, all the way to, like, all of the post-trading activities, right?

**[01:17](https://www.youtube.com/watch?v=08mH36_NVos&t=77s)** So all of these teams actually have to build these internal tools that are actually fairly complex for each of their domains, right? So building apps and pushing out these apps, uh, relatively quickly is, like, uh, of utmost important to us, right?

**[01:31](https://www.youtube.com/watch?v=08mH36_NVos&t=91s)** So if you move on to the next slide. Again, if you actually classify what kind of apps we are talking about, what you'll see is it kind of falls into, like, four different buckets, right?

**[01:39](https://www.youtube.com/watch?v=08mH36_NVos&t=99s)** One is everything to do with document extraction. So I have an app, I kind of want to, like, extract entities out of it in that bucket. Second has to do everything with, like, "Hey, I kind of want to define a complex, uh, workflow or an automation."

**[01:51](https://www.youtube.com/watch?v=08mH36_NVos&t=111s)** So I could have a case where I kind of want to run through X number of steps and then integrate to my downstream systems. And then you have the normal, like, Q&A-s type systems that you look at, like, this is your chat interfaces, and finally, like, the, the agentic systems, right?

**[02:05](https://www.youtube.com/watch?v=08mH36_NVos&t=125s)** So in each of these domains, what we see is, um, we have this, like, big opportunity to leverage your models and LLMs to either augment our existing systems, uh, or like, uh, kind of like supercharge those, right?

**[02:19](https://www.youtube.com/watch?v=08mH36_NVos&t=139s)** So that, that is, like, the domain we are speaking about. So I'll move quickly to one particular use case. So this, this is a use case that came to us, like, about, like, three to four months back, right?

**[02:30](https://www.youtube.com/watch?v=08mH36_NVos&t=150s)** And we have a team within the investment operations space. It's known as the new issue operations team, right? So this team is kind of responsible for setting up securities, uh, whenever there is, like, a market event, right?

**[02:41](https://www.youtube.com/watch?v=08mH36_NVos&t=161s)** So a company goes IPO or, like, there is, like, a stock split for a particular organization, right? The team actually has to take the security, and they have to set it up in our internal systems before our portfolio managers or traders can actually action upon it, right?

**[02:55](https://www.youtube.com/watch?v=08mH36_NVos&t=175s)** So we kind of have to build this tool for the investment operations team, right, to set up a particular security. This is like-- Actually, honestly, this is, like, a super simplified version of what happens.

**[03:05](https://www.youtube.com/watch?v=08mH36_NVos&t=185s)** But at super high level, we have to build an app that is able to, like, ingest your prospectus or a term sheet. It pushes it through a particular pipeline, right?

**[03:14](https://www.youtube.com/watch?v=08mH36_NVos&t=194s)** Uh, then you talk to your domain experts, and these are, like, your, uh, business teams, your equity teams, ETF teams, et cetera. They actually n-know how to set up these complex instruments.

**[03:23](https://www.youtube.com/watch?v=08mH36_NVos&t=203s)** You get some kind of structured output. And now that team works with the engineering teams to actually build this transformation logic and the like, and then integrate it with our downstream applications.

**[03:33](https://www.youtube.com/watch?v=08mH36_NVos&t=213s)** So you can see that this process actually takes a long time, right? So building an app, and then you're introducing new model providers, you're trying to put in, like, new strategies.

**[03:42](https://www.youtube.com/watch?v=08mH36_NVos&t=222s)** The-- lot of challenges to get a single app out, right? We tried this with agentic systems. Doesn't quite work right now because of the complexity and the, the domain knowledge that's imbued in the human head, right? [laughs]

**[03:56](https://www.youtube.com/watch?v=08mH36_NVos&t=236s)** So the big challenges with scale are, again, these three categories, right? One is we are spending a lot of time with our domain experts prompt engineering, right? So in the first phase where we have to extract these documents, right,

**[04:11](https://www.youtube.com/watch?v=08mH36_NVos&t=251s)** they're very complex, right? Your prompt itself, uh, in our simplest case, like, started with, like, a couple of sentences. Before you knew it, you're trying to describe this financial instrument, and it is, like, three paragraphs long, right?

**[04:22](https://www.youtube.com/watch?v=08mH36_NVos&t=262s)** Uh, so it, it-- There's this challenge of, like, "Hey, I have to iterate over these prompts. I have to version and compare these prompts. How do I manage that effectively?"

**[04:29](https://www.youtube.com/watch?v=08mH36_NVos&t=269s)** And I think even the previous speaker had mentioned you kind of need to eval and have this data set. How, how good is your prompt performing? So that's the first set of challenges in creating, like, AI apps itself, right?

**[04:38](https://www.youtube.com/watch?v=08mH36_NVos&t=278s)** How are you gonna manage this? In what direction? Second set of challenges is around, like, LLM strategies, right? What I mean by this is, like, when you're building an, uh, um, AI app, so to speak, you have to choose what strategy.

**[04:52](https://www.youtube.com/watch?v=08mH36_NVos&t=292s)** Uh, am I gonna use, like, a RAG-based approach, right? Or am I going to use a chain of thought based approach? Even for a simple task of, like, data extraction.

**[04:59](https://www.youtube.com/watch?v=08mH36_NVos&t=299s)** Depending on what your instrument is, this actually varies, uh, very highly, right? If you take, like, an investment corporate bond, like, the vanilla one, it's fairly simple. I can do this with, like, in context, pass it to model.

**[05:11](https://www.youtube.com/watch?v=08mH36_NVos&t=311s)** I'm able to get my stuff back if the document size is small, right? Some documents are, like, thousands of pages long, ten thousand pages long. Now suddenly you're like, "Oh, okay.

**[05:19](https://www.youtube.com/watch?v=08mH36_NVos&t=319s)** I don't know if I can pass, uh, more than a million tokens into, say, uh, the OpenAI models. What do I do then?" Right? Then okay, I need to choose a different strategy.

**[05:28](https://www.youtube.com/watch?v=08mH36_NVos&t=328s)** And often what we do is we have to choose different strategies and kind of mix them with your prompts to kind of build this iterative process where, like, I have to play around with my prompts.

**[05:38](https://www.youtube.com/watch?v=08mH36_NVos&t=338s)** I have to play around with the different LLM strategies, and we kind of ma- want to make that process as quickly as possible. That's a challenge, right? Then you have obviously the context limitations, model limitations, different vendors, and you're trying and testing, uh, things, uh, uh, for quite a while.

**[05:52](https://www.youtube.com/watch?v=08mH36_NVos&t=352s)** And this g- kind of goes into the month, right? Then the biggest challenge is, like, okay, fine, I've kind of built this app. Now what? How do I get this to deployment?

**[06:00](https://www.youtube.com/watch?v=08mH36_NVos&t=360s)** And it's this whole other set of challenges, right? You have your traditional challenges which just has to do with distribution, access control. How am I going to federate the app to the users?

**[06:09](https://www.youtube.com/watch?v=08mH36_NVos&t=369s)** But then in the AI space, it's like you have this new challenge of, like, what type of cluster am I going to deploy this to, right? So our equity team would come and say something like, "Hey, I need to analyze, you know, five hundred research reports, like, o- overnight.

**[06:22](https://www.youtube.com/watch?v=08mH36_NVos&t=382s)** Can you help me do this?" Right? So, okay, if you're going to do that, I probably have to have, like, a GPU-based inference cluster that I can kind of spin up, right?

**[06:30](https://www.youtube.com/watch?v=08mH36_NVos&t=390s)** This is the use case that I kind of described with this, the new issue setup. In that case, what we do is, okay, I don't really want to use my GPU inference cluster, et cetera.

**[06:38](https://www.youtube.com/watch?v=08mH36_NVos&t=398s)** What I do instead is I use, like, a burstable cluster, right? So all those have to be kind of, like, uh, defined so that our app deployment phase is, like, as close to, like, a CI/CD pipeline as possible.

**[06:51](https://www.youtube.com/watch?v=08mH36_NVos&t=411s)** Then you have, like, cost controls. So these are-- Again, it's not an exhaustive list. I think I'm-- what I'm trying to highlight is the challenges with kind of building AI apps, right?

**[07:00](https://www.youtube.com/watch?v=08mH36_NVos&t=420s)** So what we did at BlackRock is-- What I'm gonna do is I'll kind of give you a high-level architecture, uh, and then maybe Vaibhav, you can dive into the details and mechanics of how this works and how we are able to build apps relatively quickly, right?

**[07:14](https://www.youtube.com/watch?v=08mH36_NVos&t=434s)** We're able to-- We took this, uh, an app took us close to, like, eight months to-- somewhere between three to eight months to build a single app for a complex use case, and we're able to compress time, bring it down to, like, a couple of days, right?

**[07:25](https://www.youtube.com/watch?v=08mH36_NVos&t=445s)** We achieved that by building out this framework. Uh, what I kind of want to focus on is on the top two boxes that you see, which is your sandbox and your app factory, right?

**[07:34](https://www.youtube.com/watch?v=08mH36_NVos&t=454s)** So to the, uh, the data platform and the developer platform, it's, like, the name suggests, hey, platform is responsible for ingesting data, et cetera, right? You have an orchestration layer that has a pipeline that kind of, like, transforms it, brings it into some, uh, new format, and then you kind of distribute that as a app or

**[07:50](https://www.youtube.com/watch?v=08mH36_NVos&t=470s)** a report. What kind of accelerates at app development is, like, if you're able to federate out those pain points or those bottlenecks, which is, like, prompt creation or extraction templates, choosing an LLM strategy, right, having extraction plans or, like, and then building out these logic pieces which are calling transformer and executors.

**[08:11](https://www.youtube.com/watch?v=08mH36_NVos&t=491s)** If you can get that sandbox out into the hands of the domain experts, then your iteration speed becomes really fast, right? So you're kind of saying that, "Hey, I have this modular component.

**[08:20](https://www.youtube.com/watch?v=08mH36_NVos&t=500s)** Can I move across the situation really quickly and then pass it along to an app factory?" Which is like our cloud-native operator which takes a definition and spits out an app, right?

**[08:28](https://www.youtube.com/watch?v=08mH36_NVos&t=508s)** So that's super high level. With that, quick demo. [chuckles]

**[08:33](https://www.youtube.com/watch?v=08mH36_NVos&t=513s)** Perfect. All right. Cool. So what I'm gonna show you guys is pretty slimmed down version of the actual tool we used internally. Um, so to start with, uh, when the operat-- So we have, like, two different, uh, concore components.

**[08:50](https://www.youtube.com/watch?v=08mH36_NVos&t=530s)** One is the sandbox, another one is the factory. So think of sandbox as a playground for the operators to sort of, like, quickly build and refine the extraction templates, uh, sort of run extraction on the set of documents, and then compare and contrast the results of these extractions.

**[09:05](https://www.youtube.com/watch?v=08mH36_NVos&t=545s)** Um, [clears throat] so it's sort of like to get started with the extraction template itself, uh, you might have seen in the other tools, both closed and open source, they have similar concept like prompt template management.

**[09:16](https://www.youtube.com/watch?v=08mH36_NVos&t=556s)** Where you have certain fields that you want to extract out of the documents and you have their corresponding prompts and some metadata that you can associate with them, such as the data type that you expect of the, the final result values.

**[09:27](https://www.youtube.com/watch?v=08mH36_NVos&t=567s)** But when these operators sort of, like, trying to run extractions on these documents, they need far more sort of, like, greater configuration capabilities than just, like, configuring prompts and configuring the data types that they expect for the end result.

**[09:40](https://www.youtube.com/watch?v=08mH36_NVos&t=580s)** So they need like, "Hey, I need to have multiple QC checks on the result values. I need to have a lot of validations and constraints on the fields." And there might be, like, inter-field dependencies, uh, what, what the fields that are getting extracted.

**[09:54](https://www.youtube.com/watch?v=08mH36_NVos&t=594s)** So as Infant mentioned with the new se- security operation, um, issuance basically onboarding that stuff, there could be a case where, uh, the security or the bond is callable and you have other fields such as call date and call price which now needs to have a value.

**[10:10](https://www.youtube.com/watch?v=08mH36_NVos&t=610s)** So there is like this inter sort of like field dependencies that operators sort of like, uh, need to... They, they need to take that into consideration, be able to configure that.

**[10:18](https://www.youtube.com/watch?v=08mH36_NVos&t=618s)** So here is like what a, like a sample, uh, extraction template looks like.

**[10:24](https://www.youtube.com/watch?v=08mH36_NVos&t=624s)** So here is how a-- Again, this is a, a example template where we have like issuer, callable, call price, and call date, these fields set up. And to sort of like add new fields, we will define the field name, uh, define the data type that is expected out of that, uh, define the source, whether it's extracted or

**[10:41](https://www.youtube.com/watch?v=08mH36_NVos&t=641s)** derived. Not every time you wanna sort of like run an extraction for a field. There might be a derived field that operator expect which is sort of like, uh, populated through some transformation downstream.

**[10:52](https://www.youtube.com/watch?v=08mH36_NVos&t=652s)** Um, and once, uh, again, uh, whether the field is required and the field dependencies. Here is where you define what sort of like dependencies this field have and sort of validations, right?

**[11:02](https://www.youtube.com/watch?v=08mH36_NVos&t=662s)** So this is how they set up the extraction. The next thing is the document management itself. So this is where the documents are ingested, uh, from the, uh, the data platform.

**[11:12](https://www.youtube.com/watch?v=08mH36_NVos&t=672s)** They are tagged according to the business category, uh, and they are labeled, they are embedded, all of that stuff.

**[11:19](https://www.youtube.com/watch?v=08mH36_NVos&t=679s)** Okay. While-- I think while, uh, Vaibhav kind of brings it up. So I think, uh, what-- in essence, what we are saying is we have kind of built this tool which has like a UI component and like a framework that actually lets you take these different pieces and these modular components and give it to the hands of

**[11:33](https://www.youtube.com/watch?v=08mH36_NVos&t=693s)** like the domain expert to build out their app really quickly, right?

**[11:38](https://www.youtube.com/watch?v=08mH36_NVos&t=698s)** Look, uh, I think something-

**[11:40](https://www.youtube.com/watch?v=08mH36_NVos&t=700s)** Yeah

**[11:40](https://www.youtube.com/watch?v=08mH36_NVos&t=700s)** ... happened it just saying. So let me just sort of walk you guys the-- what happens next. Um, so like once you have set up the extraction templates and document set management, the operators basically run the extractions.

**[11:50](https://www.youtube.com/watch?v=08mH36_NVos&t=710s)** That's where they basically see the values that they expect from these documents and sort of like review them. Uh, the thing with-- we have seen with these operators trying to use other tools, uh...

**[12:02](https://www.youtube.com/watch?v=08mH36_NVos&t=722s)** No, this is the same. Um- Yeah, I do. Uh, the thing we have seen, uh, with these operators is that most of the tools, tools that they have used in past, uh, these tools basically does extraction.

**[12:14](https://www.youtube.com/watch?v=08mH36_NVos&t=734s)** Uh, they, they, they do a particular job at extraction. But when it comes to like, uh, "Hey, I need to now use this result that has been, uh, sh- presented to me and pass it to the downstream processes," the process right now is very manual, where they have to like download a CSV or a JSON file, do--

**[12:29](https://www.youtube.com/watch?v=08mH36_NVos&t=749s)** run manual or ad hoc transformation, and then push it to the downstream process. So what we have done, and again I can't show you, but what we have done is like build this sort of like lo- low-code, no-code framework where the operators can basically essentially, uh, run the, uh, sort of build this transformation and execution workflows and,

**[12:50](https://www.youtube.com/watch?v=08mH36_NVos&t=770s)** uh, sort of like have this end-to-end, uh, pipeline running. Uh, and-

**[12:55](https://www.youtube.com/watch?v=08mH36_NVos&t=775s)** I, I think, yeah. So I think we'll conclude by saying that our key takeaways of this, right? I would say there are like three key takeaways. Invest heavily on your like prompt engineering skills for your domain experts, especially in like the financial space and world.

**[13:07](https://www.youtube.com/watch?v=08mH36_NVos&t=787s)** Uh, defining and describing these documents is really hard, right? Uh, second is like educating the firm and the company on what an LLM strategy means, uh, and how to actually fix these different pieces for your particular use case.

**[13:19](https://www.youtube.com/watch?v=08mH36_NVos&t=799s)** And I think the third one I would say is, hey, uh, the key takeaway that we had is all of this is great in experimentation and prototyping mode, but if you kind of want to bring this, you have to really evaluate what your ROI is.

**[13:30](https://www.youtube.com/watch?v=08mH36_NVos&t=810s)** And as-- Is it gonna be like more expensive actually spinning up an AI app versus just having like an off-the-shelf, uh, product that does it quicker and faster, right?

**[13:38](https://www.youtube.com/watch?v=08mH36_NVos&t=818s)** So those are the three key takeaways in terms of like, uh, building apps at scale. And what we realized was like, hey, uh, this notion of like human in the loop.

**[13:48](https://www.youtube.com/watch?v=08mH36_NVos&t=828s)** And the one more thing I'll add is human in the loop, super important, right? We all are like really tempted, like let's go all agentic with this. Uh, but in the financial space with compliance, with regulations, you kind of need those four eyes check, and you kind of need the human in the loop.

**[14:01](https://www.youtube.com/watch?v=08mH36_NVos&t=841s)** So design for human in the loop first, uh, if you're in a highly regulated environment.

**[14:05](https://www.youtube.com/watch?v=08mH36_NVos&t=845s)** Yeah. And as Infant said, one thing we couldn't show is the whole app factory sort of like, uh, component, which is all the things that operators do through this iteration cycle of through the sandbox.

**[14:16](https://www.youtube.com/watch?v=08mH36_NVos&t=856s)** They take all that knowledge, the extraction templates, the transform it-- transformers, and executors to build through this workflow pipeline. And through our app, uh, ecosystem within, uh, BlackRock, they sort of like build this, uh, custom applications that are then exposed to the users, where users of this app don't have to worry about how to configure templates or

**[14:36](https://www.youtube.com/watch?v=08mH36_NVos&t=876s)** how to basically figure out how to integrate the result values into final downstream processes. They are presented with this whole end-to-end app, where they can just go and like sort of like-

**[14:45](https://www.youtube.com/watch?v=08mH36_NVos&t=885s)** Yeah

**[14:45](https://www.youtube.com/watch?v=08mH36_NVos&t=885s)** ... upload documents and run extraction and sort of, uh, get the whole pipeline set, uh, running.

**[14:51](https://www.youtube.com/watch?v=08mH36_NVos&t=891s)** Yeah. With that, we'll open up for questions. I think we have like a minute or two left.

**[14:55](https://www.youtube.com/watch?v=08mH36_NVos&t=895s)** Yeah.

**[14:55](https://www.youtube.com/watch?v=08mH36_NVos&t=895s)** Yeah. Um, so I have a question which may directly be related to...

**[15:08](https://www.youtube.com/watch?v=08mH36_NVos&t=908s)** Good morning.

**[15:09](https://www.youtube.com/watch?v=08mH36_NVos&t=909s)** Morning.

**[15:10](https://www.youtube.com/watch?v=08mH36_NVos&t=910s)** I have a question which may directly be related to the, uh, architecture that you developed.

**[15:17](https://www.youtube.com/watch?v=08mH36_NVos&t=917s)** Okay.

**[15:18](https://www.youtube.com/watch?v=08mH36_NVos&t=918s)** You can tell me, I can discuss later. But the question is going to be,

**[15:23](https://www.youtube.com/watch?v=08mH36_NVos&t=923s)** y- you have developed, uh, um, the key takeaways. One of those key takeaways had been in invest heavily on prompt engineering. So you have essentially automated the process from the leaf level.

**[15:41](https://www.youtube.com/watch?v=08mH36_NVos&t=941s)** For example, a company's coming to an IPO from that level all the way to cataloging through ETL processes, and then to finally to the data analytics. So now your CEO, who looks at the balance sheet assets and liability, will be using your AI the most.

**[16:05](https://www.youtube.com/watch?v=08mH36_NVos&t=965s)** And for C-- uh, your CEO, now what are the features involved here at the lowest level? For example, term, maturity, duration.

**[16:16](https://www.youtube.com/watch?v=08mH36_NVos&t=976s)** Yeah.

**[16:16](https://www.youtube.com/watch?v=08mH36_NVos&t=976s)** There are so many metrics at the leaf level. How are you transforming those features from the lowest level to highest level? I'm looking for an answer in reference to decentralized data-

**[16:30](https://www.youtube.com/watch?v=08mH36_NVos&t=990s)** Yeah

**[16:30](https://www.youtube.com/watch?v=08mH36_NVos&t=990s)** ... or-

**[16:31](https://www.youtube.com/watch?v=08mH36_NVos&t=991s)** I mean, I, I can give you a quick answer, and then we can discuss, uh, in detail like, uh, offline. I think, uh, real quickly, like the, the framework that we built was specifically targeting like the investment operation domain experts who are trying to build applications.

**[16:43](https://www.youtube.com/watch?v=08mH36_NVos&t=1003s)** To your question of like, "Hey, what does the CEO care about? Can I construct a memo that gives me my asset liabilities XYZ?" Uh, those would be like different initiatives which may or may not use our particular framework.

**[16:54](https://www.youtube.com/watch?v=08mH36_NVos&t=1014s)** Thank you.

**[16:54](https://www.youtube.com/watch?v=08mH36_NVos&t=1014s)** Um, but, uh, yes, there are many reusable components in here that people can use. Yeah.

**[17:00](https://www.youtube.com/watch?v=08mH36_NVos&t=1020s)** So I kind of wonder, you know, for something similar for each problem.

**[17:11](https://www.youtube.com/watch?v=08mH36_NVos&t=1031s)** Yeah. So I do like a lot of document processing for insurance company, pretty much same problems as you guys run into. So I wonder, how do you build evals around your information extraction from the documents, right?

**[17:22](https://www.youtube.com/watch?v=08mH36_NVos&t=1042s)** Because there are so many things that can go wrong, starting from OCR.

**[17:26](https://www.youtube.com/watch?v=08mH36_NVos&t=1046s)** Yeah.

**[17:26](https://www.youtube.com/watch?v=08mH36_NVos&t=1046s)** Like LLM doesn't understand what all these terms actually mean, no matter how you prompt it, right? All this stuff.

**[17:32](https://www.youtube.com/watch?v=08mH36_NVos&t=1052s)** And I think-

**[17:33](https://www.youtube.com/watch?v=08mH36_NVos&t=1053s)** So that's kind of what's-

**[17:34](https://www.youtube.com/watch?v=08mH36_NVos&t=1054s)** Yeah

**[17:34](https://www.youtube.com/watch?v=08mH36_NVos&t=1054s)** ... what the reason.

**[17:34](https://www.youtube.com/watch?v=08mH36_NVos&t=1054s)** Again, I mean, we had all of that that we wanted to show, but yeah. So it's, uh-

**[17:39](https://www.youtube.com/watch?v=08mH36_NVos&t=1059s)** I mean, I think a short answer-

**[17:40](https://www.youtube.com/watch?v=08mH36_NVos&t=1060s)** But I can... Yeah

**[17:40](https://www.youtube.com/watch?v=08mH36_NVos&t=1060s)** ... short answer to your question is in terms of like information security and what are the boundaries, uh, that we are putting in terms of like, hey, we are not having data leakage or errors or understanding of...

**[17:50](https://www.youtube.com/watch?v=08mH36_NVos&t=1070s)** Like, in terms of security, you can think of it as different layers, all the way from like your infra, platform, application, right, and the user levels. There are different controls and policies in place, uh, and it's also within your SD network.

**[18:03](https://www.youtube.com/watch?v=08mH36_NVos&t=1083s)** Like, I think there are policies across the stack that we can get into in detail later that kind of, uh, addresses your, um, concerns. Yeah.

**[18:10](https://www.youtube.com/watch?v=08mH36_NVos&t=1090s)** And also, also to your point, um, I think we have like different sort of like, uh, strategies that we use based on, uh, the sort of like the use case at hand.

**[18:20](https://www.youtube.com/watch?v=08mH36_NVos&t=1100s)** Uh, so it's not just like, hey, one RAG versus this. There are multiple model providers that we use, uh, multiple different strategies, et cetera, uh, different like, like engineering sort of tweaks.

**[18:31](https://www.youtube.com/watch?v=08mH36_NVos&t=1111s)** Uh, so it's a quite complex sort of, yeah, process.

**[18:35](https://www.youtube.com/watch?v=08mH36_NVos&t=1115s)** All right, very cool.

**[18:36](https://www.youtube.com/watch?v=08mH36_NVos&t=1116s)** Awesome.

**[18:36](https://www.youtube.com/watch?v=08mH36_NVos&t=1116s)** Thank you. All right. [audience applauding] [outro music]
