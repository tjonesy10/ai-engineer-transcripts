---
title: "On AI and Knowledge — Pablo Castro, Distinguished Engineer & CVP for AI Knowledge, Microsoft"
video_id: "RGSFUqzqErE"
url: "https://www.youtube.com/watch?v=RGSFUqzqErE"
upload_date: "2026-07-17"
date_precision: "exact"
duration: "17:35"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3149
---

# On AI and Knowledge — Pablo Castro, Distinguished Engineer & CVP for AI Knowledge, Microsoft

[Watch on YouTube](https://www.youtube.com/watch?v=RGSFUqzqErE) · uploaded 2026-07-17 · 17:35 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/RGSFUqzqErE-on-ai-knowledge))

## Transcript

**[00:00](https://www.youtube.com/watch?v=RGSFUqzqErE&t=0s)** [upbeat music] Now taking the stage is CVP and distinguished engineer at Microsoft, Pablo Castro. [upbeat music]

**[00:22](https://www.youtube.com/watch?v=RGSFUqzqErE&t=22s)** Hello everyone. Hello everyone. Good morning. It's great to be back here at the AI Engineer World's Fair.

**[00:33](https://www.youtube.com/watch?v=RGSFUqzqErE&t=33s)** Now, my job at Microsoft is to connect the dots between AI and knowledge. As an information retrieval nerd, like, that's great for me. Like, I spend a lot of time on looking at knowledge representation, extraction, search and whatnot.

**[00:50](https://www.youtube.com/watch?v=RGSFUqzqErE&t=50s)** And thinking about agents and knowledge really invites to reflect and, you know, what it means to know something and, uh, you know, the, the, the nature of how do we get things done based on what we know.

**[01:02](https://www.youtube.com/watch?v=RGSFUqzqErE&t=62s)** Next slide. All right. There. So this morning, what I thought we would do is spend a little bit of time talking about the nature of knowledge and split it into these three categories of intrinsic, extrinsic, and learned.

**[01:27](https://www.youtube.com/watch?v=RGSFUqzqErE&t=87s)** Intrinsic knowledge is just the knowledge that comes with the models. You know, it's what we, uh, train the models on, the training data, and what, um, uh, is stored in the model's kind of parametric memory.

**[01:38](https://www.youtube.com/watch?v=RGSFUqzqErE&t=98s)** And while it's kind of the obvious thing, I would argue this is the knowledge that actually threw us into the exponential we are in today. It's what started many of the scenarios that then grew on all the things we're doing with agents today.

**[01:52](https://www.youtube.com/watch?v=RGSFUqzqErE&t=112s)** Let me give you an example with code. So I wrote these two pieces of code about twenty-five years apart, and yet the process to put this thing together was surprisingly similar.

**[02:04](https://www.youtube.com/watch?v=RGSFUqzqErE&t=124s)** Like, I had to sat-- sit down with what I knew or what I, I had to go look up, and, um, and then just write it up. And, uh, while, you know, I'm illustrating this with knowledge, you could say the same thing about, you know, writing an email or creating a summary of a document.

**[02:19](https://www.youtube.com/watch?v=RGSFUqzqErE&t=139s)** Now, you can see this exponential at play in tasks like these, where, you know, I'm sure you can go further back, but an interesting point in time to start looking at this would be when Microsoft introduced IntelliSense.

**[02:30](https://www.youtube.com/watch?v=RGSFUqzqErE&t=150s)** It was in 'ninety-six. And, you know, it was great. You didn't have to remember function signatures anymore and whatnot. It takes twenty-two years from there to go, uh, for the next step, where w- machine learning helps us actually rank the options we give you in IntelliSense, so it's quicker to pick the right choice.

**[02:47](https://www.youtube.com/watch?v=RGSFUqzqErE&t=167s)** Just three years after that, GitHub Copilot launches, and that was one key inflection point. This was even ch-- before ChatGPT, um, was announced. And, you know, I would argue that GitHub Copilot, ChatGPT, that sort of experiences were heavily grounded on this intrinsic memory, what the models already knew.

**[03:07](https://www.youtube.com/watch?v=RGSFUqzqErE&t=187s)** From there, of course, things shifted. You know, a couple of years later, Cursor launches, GitHub Copilot X launches, and how we do things kind of evolved really quick, which takes us to kind of late last year, Opus 4.5 ships.

**[03:19](https://www.youtube.com/watch?v=RGSFUqzqErE&t=199s)** And then in rapid succession, you know, GPT, Opus, and other models keep getting better and better at coding. Which takes us to early this year, where incredibly successful, uh, software like, like OpenClaw, uh, comes out to existence with not a single line of code written by hand.

**[03:35](https://www.youtube.com/watch?v=RGSFUqzqErE&t=215s)** So this is the shape of the exponential we are in, and a lot of this was powered by the, by the, uh, intrinsic knowledge in models and of course their ability to reason.

**[03:47](https://www.youtube.com/watch?v=RGSFUqzqErE&t=227s)** Now, in the context of Microsoft, we wanna make available all these models and make it easy for you to integrate them into the agents you're building. We do this from, uh, our agent platform that starts in GitHub, where we all go and build.

**[04:00](https://www.youtube.com/watch?v=RGSFUqzqErE&t=240s)** It has a contextualization system, so you can ground your agents. And when it comes to agent hosting, observability, and management, we all do all of this in Foundry. Microsoft Foundry is also where we, uh, offer, uh, thousands of models in our model catalog, so you can pick whatever is the right, uh, model for the right task, and

**[04:19](https://www.youtube.com/watch?v=RGSFUqzqErE&t=259s)** we keep adding more every day. In fact, just yesterday, we announced, uh, that Claude in Microsoft Foundry is generally available, so you can use all the capabilities of Claude, uh, in the context of the kind of unified experience in Foundry, so you get best of bo-both worlds.

**[04:38](https://www.youtube.com/watch?v=RGSFUqzqErE&t=278s)** Now, uh, intrinsic knowledge got us here, but it only gets you so far if you're building a, a system that-- or an agent that needs to participate in what's happening in an organization or a company.

**[04:49](https://www.youtube.com/watch?v=RGSFUqzqErE&t=289s)** Uh, and, you know, as an industry, we realized this early and we, you know, we saw the, the RAG pattern emerge. That started as a pretty low-tech, uh, technique, but quickly evolved, and what we do today with context engineering, uh, and, uh, you know, it, it became a pretty sophisticated system for connecting agents and the knowledge they

**[05:09](https://www.youtube.com/watch?v=RGSFUqzqErE&t=309s)** need to get their job done. Of the many dimensions of, uh, of which, uh, this got kind of complicated, I'm gonna pick on two. One is kind of the evolution from simple and isolated datasets to whole company-wide grounding.

**[05:25](https://www.youtube.com/watch?v=RGSFUqzqErE&t=325s)** And the other one is how we started with simple vector search and whatnot, and we really saw this evolve into fairly complicated retrieval systems. So let's start with company grounding.

**[05:36](https://www.youtube.com/watch?v=RGSFUqzqErE&t=336s)** Like at Microsoft, you know, spending time with customers, one of the things we saw early was that whenever you build an agent, you, you always have the knowledge you care about for that agent, and you'll manage that yourself.

**[05:48](https://www.youtube.com/watch?v=RGSFUqzqErE&t=348s)** But you also need to ground the agent often on the kind of ambient data of your organization, you know, wherever the agent lives. This includes maybe your documents, your emails, your chat, uh, threads, or, uh, the, the information in your data warehouse and whatnot.

**[06:03](https://www.youtube.com/watch?v=RGSFUqzqErE&t=363s)** So we built Microsoft IQ as a way to give you a single entry point into all this kind of ambient data that agents need to get their job done in addition to the specific information that you build into the agent.

**[06:16](https://www.youtube.com/watch?v=RGSFUqzqErE&t=376s)** Microsoft IQ is not one feature. It's more like a set of capabilities that goes from Work IQ that connects your agents to, uh, all the documents in, say, SharePoint, all the emails, calendar, your chats, and the connections between people, uh, to Fabric IQ that gives you access to all the-- uh, all your analytics assets, you know, from

**[06:34](https://www.youtube.com/watch?v=RGSFUqzqErE&t=394s)** data warehouses and data lakes to Power BI reports, and Foundry IQ, which is what you use for your own agents, where you can push your own data and then use it for grounding.

**[06:44](https://www.youtube.com/watch?v=RGSFUqzqErE&t=404s)** And of course, sometimes you have, uh, your agents need to go out to the web to, uh, ground on data. Maybe not yours, it's public information, but, uh, but you need to, uh, use it to comp-complete the picture of what the agent world view is, and for that, we have, uh, Web IQ.

**[07:01](https://www.youtube.com/watch?v=RGSFUqzqErE&t=421s)** Now, this first part allows agents to ground on kind of this ambient data. Now, the second dimension I mentioned before is the evolution of the actual retrieval systems. You know, when RAG first emerged, I think, you know, what we saw is, like, an initial adoption for, uh, vector databases that really unblocked us from, uh, getting a lot

**[07:23](https://www.youtube.com/watch?v=RGSFUqzqErE&t=443s)** of these systems off the ground, and that was great. Um, I think, you know, for a hot second as an industry, we thought that if we could get really, really good at computing cosine similarity between vectors, we would be all set for retrieval.

**[07:35](https://www.youtube.com/watch?v=RGSFUqzqErE&t=455s)** It turns out, you know, things never-- are never that easy. Uh, so you know, what evaluations show over and over again is how, you know, if you combine methods, you just get better results.

**[07:46](https://www.youtube.com/watch?v=RGSFUqzqErE&t=466s)** Like in this case, this is an evaluation from Azure AI Search, the search technology behind, uh, Foundry IQ. And, uh, and you can see how individual methods don't do as well as combined methods, particularly when you apply them to, uh, real-world customer scenarios.

**[08:01](https://www.youtube.com/watch?v=RGSFUqzqErE&t=481s)** Now, the trick is how you build a sy- a platform that allows you to combine all these building blocks without putting the complexity right in front of you. It, like, lets you opt into it when you need control, but when you have a scenario that is clear, then you can have an easy system.

**[08:16](https://www.youtube.com/watch?v=RGSFUqzqErE&t=496s)** So in Foundry IQ, that was one of our core design goals, and, uh, the way we do this is we actually layer the system. So you can start at the top.

**[08:23](https://www.youtube.com/watch?v=RGSFUqzqErE&t=503s)** You can go to Foundry and say, "Hey, I have a bunch of, I don't know, PDFs or pictures over there. Just deal with them." And then we'll do everything under the covers.

**[08:31](https://www.youtube.com/watch?v=RGSFUqzqErE&t=511s)** We'll do, like, I don't know, chunking, vectorization, deal with relevance and ranking, deal with, uh, agentic retrieval and whatnot. Now, if you're an expert and you want control, you can also do that.

**[08:41](https://www.youtube.com/watch?v=RGSFUqzqErE&t=521s)** You can go to the bottom of the stack. You wanna build vector indexes and tell us how to quantize the vectors or control lexical retrieval and whatnot. You can do all of that, and you can do it in the same stack, which means you can go up and down as you, as your needs change.

**[08:56](https://www.youtube.com/watch?v=RGSFUqzqErE&t=536s)** Now, on, on top of the core retrieval system, we also introduced an agentic retrieval stack because we see that for easy cases, like, you know, quick single-shot retrieval is great, but for more sophisticated cases, you do want, uh, a system that, uh, can reflect on, on what's in the dataset and decide whether or not we've satisfied the

**[09:18](https://www.youtube.com/watch?v=RGSFUqzqErE&t=558s)** information need stated in the input before we come back with results.

**[09:24](https://www.youtube.com/watch?v=RGSFUqzqErE&t=564s)** Of course, we see a lot of, uh, patterns like this emerge, and always the question is, is this actually useful? Like, are the results better? Our experience in our own evaluations is, uh, for dif- for difficult cases, agentic retrieval can make a difference.

**[09:38](https://www.youtube.com/watch?v=RGSFUqzqErE&t=578s)** You know, across the many metrics that we, we track, you know, things like, um, the act-actual evidence recall or answer completeness, we see, like, the agentic retrieval approach continuously does better than, than simple-- that, uh, individual simple parts.

**[09:54](https://www.youtube.com/watch?v=RGSFUqzqErE&t=594s)** Now, let me show you some of this in action if we can go to the laptop.

**[10:06](https://www.youtube.com/watch?v=RGSFUqzqErE&t=606s)** Can we switch to the laptop? There you go.

**[10:14](https://www.youtube.com/watch?v=RGSFUqzqErE&t=614s)** So here, I'm in, I'm in Foundry, and, uh, Foundry is where you, you manage your agents, manage models, but also the place where you can manage all the knowledge that you give your agents in order to, uh, do their jobs.

**[10:27](https://www.youtube.com/watch?v=RGSFUqzqErE&t=627s)** Um, when here, you can, you can create knowledge bases as the, kind of the entry point of any agents into the knowledge you care about. In this case, I'll create a knowledge base.

**[10:36](https://www.youtube.com/watch?v=RGSFUqzqErE&t=636s)** I have a dataset about movies. These are agentic retrieval systems, so I'll give it a model to power the retrieval workflow. And I can say w- how much effort you want the model to, uh, to make or the system to make.

**[10:48](https://www.youtube.com/watch?v=RGSFUqzqErE&t=648s)** And this is effectively a trade-off between latency and, and quality. I can configure a number of other things, but critically, I wanna say where the data I wanna ground is coming from.

**[10:58](https://www.youtube.com/watch?v=RGSFUqzqErE&t=658s)** And, uh, I can start from scratch, or in this case, I have a bunch of unstructured data like PDFs and whatnot in, in blob storage. I have a structured, you know, Parquet tables with statistics, and I also wanna ground on the web.

**[11:10](https://www.youtube.com/watch?v=RGSFUqzqErE&t=670s)** So if I take these three steps and then I save this knowledge base, now I have this asset, this knowledge base that I can connect to an, uh, Foundry agent right here, and it'll take a second.

**[11:20](https://www.youtube.com/watch?v=RGSFUqzqErE&t=680s)** Uh, but also it's a standalone asset that if I have already a harness that I'm using in other, in other places, every knowledge base is an MCP server, so you can just connect to it, uh, without having to write any glue code in the middle.

**[11:33](https://www.youtube.com/watch?v=RGSFUqzqErE&t=693s)** Now, a knowledge base like this has, uh, you know, has a bunch of parts. Some of them, like for example, this, uh, storage, uh, content, you usually build indexes, uh, and you, you know, vectorize these things and whatnot.

**[11:45](https://www.youtube.com/watch?v=RGSFUqzqErE&t=705s)** Uh, and if you want control over that, like if I-- If you don't, you can just use it here. But if you do, let me just switch to Azure and sh-show you the service behind that particular instance,

**[11:55](https://www.youtube.com/watch?v=RGSFUqzqErE&t=715s)** where if I go to knowledge bases, this is the knowledge base we just created a second ago, and I can go peek inside. For example, I can go fish out the indexes that back this particular, uh, piece of content.

**[12:06](https://www.youtube.com/watch?v=RGSFUqzqErE&t=726s)** And in that index, I can see what is the structure of the index. Uh, if I'm opinionated about, I don't know, maybe the quantization, uh, approach I wanna use or which i-indexing algorithm I want for my vectors, I can say all of that.

**[12:18](https://www.youtube.com/watch?v=RGSFUqzqErE&t=738s)** And of course, I can actually go and explore the data and, you know, see what's inside, how chunks were organized and, and whatnot. So the goal of this is to, again, give you high prod- a highly productive environment when you ne- uh, when you don't need, uh, the sophistication, and when you need it, to make sure you

**[12:35](https://www.youtube.com/watch?v=RGSFUqzqErE&t=755s)** have it to get your job done. We can go back to slides.

**[12:45](https://www.youtube.com/watch?v=RGSFUqzqErE&t=765s)** And of course, the other aspect of this is, you know, top of mind these days for all of us is token, uh, is token efficiency. And, uh, so, uh, we carefully evaluate the system to make sure that we give you the most information-dense answer that has the fewest tokens, uh, so that you, you know, the, the, your

**[13:03](https://www.youtube.com/watch?v=RGSFUqzqErE&t=783s)** consumption of tokens has a high value when it comes to all retrieval tasks.

**[13:08](https://www.youtube.com/watch?v=RGSFUqzqErE&t=788s)** The last category of knowledge I wanted to talk about is learned knowledge. Now, learned knowledge is the result of us doing the work we do as individuals and as organizations every day.

**[13:19](https://www.youtube.com/watch?v=RGSFUqzqErE&t=799s)** And the, the idea that we can actually observe the processes and get better at them by reflecting and improving every step of it is something that is really, uh, changed now that we have agents doing the work, and we can go tune the agents automatically.

**[13:34](https://www.youtube.com/watch?v=RGSFUqzqErE&t=814s)** Satya wrote about this recently and reflected on the fact that people and agents can really compound in, in how they do the work and how they can create this learning loop that, uh, effectively captures what's unique about the company or, or the organization you're working on, uh, and puts that to work to differentiate the work that you

**[13:53](https://www.youtube.com/watch?v=RGSFUqzqErE&t=833s)** do. Now, in Foundry, we wanted to offer, like, a materia- a materialized version of this that you can use today. So we built a, a component called the Agent Optimizer that effectively goes through this process and allows you to evaluate a baseline, generate candidates, and then, you know, evaluate the new candidates, and we have a strong result,

**[14:13](https://www.youtube.com/watch?v=RGSFUqzqErE&t=853s)** then deploy that to production. Let me give you a kind of a quick flavor of what this looks like if we can switch back to the laptop.

**[14:25](https://www.youtube.com/watch?v=RGSFUqzqErE&t=865s)** All right. So here I'm, I'm in VS Code. I have the Foundry, uh, toolkit installed. And, uh, I have a simple agent. It doesn't matter how you write your agent, as long as you externalize configuration like, you know, your instructions, tool definitions, skills, and whatnot.

**[14:40](https://www.youtube.com/watch?v=RGSFUqzqErE&t=880s)** So once you have one of those, it takes two key steps to do this. So first...

**[14:46](https://www.youtube.com/watch?v=RGSFUqzqErE&t=886s)** Whoops. Um, I can actually-- So usually you have an evaluation already, but if you don't, what you can actually say eval generate, and what we'll do is we'll look at what we know about the agent traces and instructions and whatnot, and we'll produce a task adherence-focused evaluation for you.

**[15:06](https://www.youtube.com/watch?v=RGSFUqzqErE&t=906s)** In this case, I ran this, uh, a little bit earlier. So just to give you a flavor of what this looks like, you c- you have a bunch of tasks and then, you know, the questions and the criteria and whatnot.

**[15:17](https://www.youtube.com/watch?v=RGSFUqzqErE&t=917s)** Once you have a dataset you can evaluate, then what-- the next step is you can say,

**[15:22](https://www.youtube.com/watch?v=RGSFUqzqErE&t=922s)** uh, optimize. And, uh, I could just run optimize on its own, and that will run. In this case, this run for maybe forty-five minutes or so, and you get an optimized version by effectively hill climbing the metric that's established from my evaluation.

**[15:37](https://www.youtube.com/watch?v=RGSFUqzqErE&t=937s)** Um, so I ran this earlier, and so let me show you the output for this particular one, where you can see that, you know, we established the baseline first, and then we kept iterating on candidates, uh, using different combinations, using a GEPA-style kind of loop, uh, and, uh, looking for options that perform better given, uh, the rubric

**[15:54](https://www.youtube.com/watch?v=RGSFUqzqErE&t=954s)** that we have. And, uh, the interesting thing is that once you found one that is, that is better, then you can simply just say optimize apply. And what this does is since you externalize the configuration, it allows you to swap one configuration for the other.

**[16:08](https://www.youtube.com/watch?v=RGSFUqzqErE&t=968s)** Um, if I, if, if we look here, you can see that, for example, I have a baseline and the one we just applied. And just to pick on instructions, these are just the, you know, trivial instructions for this, uh, example agent.

**[16:18](https://www.youtube.com/watch?v=RGSFUqzqErE&t=978s)** But if I look at the optimized one, then you can see a, like, a bunch of instructions that are not hand-written, but are, that they emerged out of the hill climbing process to get to make this particular, um, agent better given what we have in terms of instructions and skills and tools, but also based on reflecting on

**[16:37](https://www.youtube.com/watch?v=RGSFUqzqErE&t=997s)** the actual, uh, traces from the agent as users are using it. So this is a real learning loop materialized in practice. If we can go back to slides.

**[16:49](https://www.youtube.com/watch?v=RGSFUqzqErE&t=1009s)** So this was, like, a very quick overview about how do we think about knowledge in the context of AI and how do, how we think we can enable these learning loops that will capture, you know, this differentiated capability that lives in each one of the companies and organizations we work on.

**[17:05](https://www.youtube.com/watch?v=RGSFUqzqErE&t=1025s)** If you wanna try anything of what I talked about or showed today, you can head to ai.azure.com and get going. And with that, thank you all for listening this morning.

**[17:14](https://www.youtube.com/watch?v=RGSFUqzqErE&t=1034s)** I hope you have a great rest of the event. Thanks. [audience cheering] [upbeat music]
