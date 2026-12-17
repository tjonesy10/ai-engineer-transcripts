---
title: "AI System Design: From Idea to Production - Apoorva Joshi, MongoDB"
video_id: "T0HhO4YtTfE"
url: "https://www.youtube.com/watch?v=T0HhO4YtTfE"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "28:53"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4249
---

# AI System Design: From Idea to Production - Apoorva Joshi, MongoDB

[Watch on YouTube](https://www.youtube.com/watch?v=T0HhO4YtTfE) · uploaded 2026-06-28 · 28:53 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/T0HhO4YtTfE-ai-system-design-from-idea-production))

## Transcript

**[00:02](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=2s)** Hi, everyone. I'm Apoorva, and I'm a data scientist turned developer advocate currently at MongoDB. I spent the first years of my career building machine learning applications for various cybersecurity use cases, and I now use that applied machine learning knowledge to help AI builders successfully build AI applications with, uh, MongoDB and Voyage AI.

**[00:25](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=25s)** In this talk, you'll learn how to think through building AI systems end-to-end from idea to production. We'll take a real-world use case and walk through all the steps of designing it, and hopefully in the end you'll walk away with a repeatable framework that you can apply to, uh, any AI system you design.

**[00:46](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=46s)** Now, you might be thinking, in the age of AI, do we even need to think about what we build? Just vibe code it and ship it, right? But that's actually where I want to start.

**[00:57](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=57s)** Now, here's the problem with that. Vibe coding works great when you're building for fun, the stakes are low, and you can easily eyeball whether the output of what you're building is right.

**[01:09](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=69s)** But the moment you're building something real, something other people depend on, something with real consequences, "Just ship it," is actually kind of dangerous. Uh, and it's not just me saying it.

**[01:20](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=80s)** Folks from Anthropic and OpenAI who are so bullish on AI coding are saying the same thing. These are actually quotes from their talks over the past few months.

**[01:30](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=90s)** Specs are the new code. The art is in defining the product requirements, the system design, and evaluation criteria so you can be confident that your AI coding buddies are building the right thing.

**[01:42](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=102s)** And the rest of the talk is just about that. How do we do this well?

**[01:49](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=109s)** It's useful to think about it as a framework. Four phases. You start with product requirements. What are you actually building, uh, for whom, and what are the constraints? Then system design, the data, the architecture, the patterns that actually help you meet these requirements.

**[02:07](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=127s)** Then comes evaluation and monitoring. How do you know, uh, what's being built actually works before and also after you ship? And finally, how do you optimize for cost? Uh, not just for accuracy, but also for cost, latency, and reliability before you ship, uh, and/or as you find gaps in production.

**[02:30](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=150s)** Instead of talking abstractly through a framework, I thought, why not, uh, apply it to a real-world use case so you can see how exactly each decision flows from, uh, one stage of the ne- framework to the next?

**[02:43](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=163s)** So let's take the example of a health insurance claims review system.

**[02:49](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=169s)** So adjudicating health insurance claims has historically been an extremely manual process where, uh, human medical reviewers have to, uh, cross-reference clinical guidelines, insurance coverage policies, uh, patient history and stuff to decide whether or not, uh, a medical treatment, procedure, or medication is covered by a patient's health insurance policy.

**[03:13](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=193s)** Now, if you live somewhere that has free healthcare, uh, even there, there's things that are covered, uh, and things that are not by your healthcare system, so you're still subject to, uh, some version of this process.

**[03:27](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=207s)** Now, our goal with building the system is to see if we can improve or simplify the experience for, uh, medical reviewers with the help of AI.

**[03:38](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=218s)** So let's see what the product requirements stage of the framework for this application might look like.

**[03:46](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=226s)** So first thing to do is quantify the business problem. The business problem should focus on something specific, uh, clearly state who the users of the application are, uh, the current state of things, and quantify the user's pain point.

**[04:02](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=242s)** It should not prescribe what the system is going to be, whether it's going to be an agent, a multi-agent system, something else. Uh, that'll come later.

**[04:14](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=254s)** So here's what the business problem for our claims review system could look like. Medical reviewers at MDB Health spend an average of two days processing claim review requests, which is four times the industry standard for non-urgent cases and twelve times the industry standard for urgent ones.

**[04:31](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=271s)** Delays at this scale postpone patient care, uh, particularly for time-sensitive treatment. So as you can see, this business problem is user-specific. It says this is meant for medical reviewers.

**[04:44](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=284s)** Uh, it states the current state, which is, like, this manual process that leads to them spending two days processing, uh, claim reviews. It's measurable because it states some baselines.

**[04:57](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=297s)** Uh, it's solution agnostic. It doesn't really tell you, uh, what the system should look like. Uh, and it's very focused on a specific problem.

**[05:11](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=311s)** Next, you want to gather any business constraints for the application, so any regulatory, uh, compliance requirements, any constraints on data leaving your organization, procurement constraints, meaning are certain vendors, uh, not approved for use within the organization.

**[05:28](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=328s)** Uh, all of these would be good to know before you even start designing the system. So for our application, say these are some of the business constraints. Patient data has to stay within the approved cloud environment.

**[05:40](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=340s)** Um, only models available on the approved cloud can be used. Um, there's some use cases where human review is required, so any complex use cases require a senior physician's review.

**[05:54](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=354s)** Um, what else? Any denial decisions must be, uh, reviewed by a human reviewer. So there's cases which you can't fully automate with AI. So yeah, all of these are useful design inputs, so you want to have these sooner rather than later.

**[06:14](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=374s)** Also good to know of any performance requirements. Uh, do we need sub-millisecond responses, or do we have some leeway there? Uh, how much can we spend per month on LLM inference?

**[06:26](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=386s)** Any uptime SLAs to be aware of? Next, if you're building an AI product, identifying the role of AI, uh, in your product is helpful. And I like to think about the role of AI along three dimensions.

**[06:41](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=401s)** First, is AI critical to your product or complementary? In this case, complementary, since, um, claims are already happening without... claim reviews are already happening without AI, but they are just slower.

**[06:54](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=414s)** Next, will this be a reactive or proactive system? Meaning, is it triggered by a user or an event, or does it proactively do things? In this case, it's going to be a reactive system since, uh, it's triggered by a claims application actually being submitted.

**[07:12](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=432s)** And finally, what's the level of autonomy, uh, for AI in the application? So in our case, the business constraints prescribe human review in certain cases, so our system can be semi-autonomous at max.

**[07:28](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=448s)** And finally, as part of defining what you're solving for, you also want to come up with one to two, uh, success metrics aligned with the business problem so you can capture what success looks like.

**[07:39](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=459s)** A good success metric is specific, measurable, achievable, relevant, and time-bound. And here's an example of a success metric for our claims review application. So it says, it says reduce the average processing time for urgent claim review requests from two days to one hour, uh, within ninety days of launch.

**[07:59](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=479s)** So it's super specific. It's measurable because it's saying, uh,

**[08:06](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=486s)** the processing time needs to be one hour. Uh, it seems achievable because, um, there'll be AI in the loop, so hopefully any information gathering, uh, getting an initial recommenda-re-recommendation will be faster.

**[08:20](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=500s)** Uh, it's very relevant and rooted in the business problem from before, and it's time-bound because it gives you a, a window for when we need to start seeing success.

**[08:35](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=515s)** Okay, so at this point we've figured out, uh, the what. Let's look at the how.

**[08:41](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=521s)** The first thing you want to think about here is your data strategy. What does... Uh, what data does your application need? Do you even have access to it? Where does it reside?

**[08:52](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=532s)** Uh, is it ready for consumption in its raw form, and so on.

**[08:59](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=539s)** So for our claims review application, these are the data sources that we might need, where they reside, and what their raw access formats might look like. So we need, uh, clinical guidelines probably, uh, which describe what care is appropriate for a given condition.

**[09:14](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=554s)** Uh, MDB Health coverage policies that state what MDB Health will and will not pay for.

**[09:22](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=562s)** And finally, the patient's claims history to know any, uh, past conditions, uh, procedures that were performed, when they were performed, and so on.

**[09:33](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=573s)** Let's assume that the clinical guidelines and coverage policies are stored as PDFs in something like Confluence, uh, and claims are stored in MongoDB as and when they are processed.

**[09:46](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=586s)** The next thing to think about is data update frequency. How often do the data sources update? Now, if you're doing any sort of data processing on these raw data sources, and you typically are, these pipelines are going to have to, uh, run at the right cadence to keep up.

**[10:02](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=602s)** Otherwise, our system is going to work off of stale information, and that's not good, especially in such a high-stakes use case.

**[10:11](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=611s)** So let's work this out for our claims review system. Clinical guidelines probably update annually. Uh, internal coverage policies may be quarterly, and the patient's claim history needs to be updated whenever a new claim is processed.

**[10:28](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=628s)** And in our success metrics, if you recall, uh, we've said we want to aim for a one-hour timeframe for adjudicating urgent claims. So these will probably get updated hourly.

**[10:42](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=642s)** Next, can the data be consumed directly by our application, or does it need any processing? For clinical guidelines, which are typically long documents, you probably want to chunk them, uh, embed the chunks, and also extract metadata such as procedure names, publication dates to make it suitable for retrieval using something like vector search or hybrid search.

**[11:04](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=664s)** Same goes for, uh, coverage policies. But for patient claims history, which is already well formatted and stored in MongoDB, we might just need to remove, uh, personally identifiable information, uh, before passing it to an LLM.

**[11:20](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=680s)** Next, we want to think about what retrieval techniques would be best suited for each of the data sources. And you kind of already start thinking about this in the data processing step, but let's quickly formalize this.

**[11:32](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=692s)** Now, clinical guidelines and coverage policies, um, are well suited for vector search, but they can contain, uh, medical terminology such as diagnosis codes, procedure codes, uh, that might not be picked up by vector search.

**[11:45](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=705s)** So, um, but these will be picked up by metadata filters or something like keyword search. So for these, you'd either want to, uh, use vector search with metadata pre-filtering or hybrid search.

**[12:01](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=721s)** For getting the patient's claims history, you can do an exact match on the patient name or ID, whatever the patient identifier is in the system.

**[12:12](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=732s)** Next, you wanna think about what the system architecture looks like. Now, it can be tempting to jump straight to building an agent, there's so much hype around them, uh, or let a coding agent decide what the system architecture should look like, but you risk ending up with an over-engineered system by doing this.

**[12:31](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=751s)** So what you instead want to do is start with the simplest design, uh, evaluate it, uh, find gaps during the evaluation, and iterate from there.

**[12:42](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=762s)** To decide what the system should look like, let's first map out how an insurance claim would flow through the system, because this will help us, uh, inform the architecture.

**[12:52](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=772s)** So first, the claim request and any clinical notes from the physician are received by our system. Uh, then the system needs to retrieve any clinical guidelines and coverage policies are, that are relevant to the current claim, uh, and also retrieve the patient's claims history.

**[13:12](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=792s)** Then all of this information, along with, um, the claim itself, uh, and any system prompts on how the LLM should generate... go about generating the recommendations, all of these are passed to the LLM, um, and it uses those to generate, uh, a recommendation of whether the claim is...

**[13:31](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=811s)** claim should be approved or rejected. Now, if it's a complex case, our, uh, system, or the LLM at this point, should, uh, send its initial recommendation, um, to a senior physician.

**[13:45](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=825s)** And if the LLM's recommendation is to deny the claim, then it should also be escalated to a human medical reviewer.

**[13:54](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=834s)** And finally, the final decision should be logged to MongoDB, which is where we are storing our claim documents, uh, along with a reasoning for why the claim was approved or rejected.

**[14:10](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=850s)** Now, let's talk about some of the most common AI design patterns that we see, uh, in AI systems today, and see which of those might apply to our system.

**[14:19](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=859s)** So the first one is RAG, uh, short for Retrieval-augmented generation. You all probably know it at this point. Um, basically in these systems, you simply augment an LLM's pre-trained knowledge with external knowledge sources.

**[14:33](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=873s)** So information from external knowledge sources. Then there's AI agents, where you give, uh, a single L- LLM or multiple LLMs in the case of multi-agent systems, full autonomy to complete tasks end-to-end with the help of a set of tools.

**[14:52](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=892s)** And then there's agentic systems, which cover, uh, a broad spectrum of semi-autonomous AI systems.

**[15:01](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=901s)** A common architecture pattern for, uh, these types of systems are control flows, where LLMs perform certain tasks within the workflow, but the sequence of steps in the workflow itself is predetermined by design or by code.

**[15:18](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=918s)** Then there's LLM-as-a-router, where LLMs have limited autonomy, in that their job is simply to, uh, categorize incoming requests and route them to different downstream workflows.

**[15:32](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=932s)** Then you have human-in-the-loop, where an LLM or agent can take certain actions, but it needs human intervention, uh, somewhere in the process.

**[15:42](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=942s)** And finally, there's fine-tuning. So if you're observing that the LLM's failures are behavioral rather than data or orchestration issues, uh, or if you need superior performance on a domain-specific task, then fine-tuning is, uh, a good technique to explore.

**[16:02](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=962s)** I don't have the time to go too deep into these here, but if you'd like to learn more about these design patterns, uh, I'm going to leave this resource here for you to check out later.

**[16:18](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=978s)** So we've thought through what the workflow of the system should look like. We've spoken about a few different AI design patterns. Uh, now let's apply those and decide what design patterns, um, we'd need to implement for our system.

**[16:33](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=993s)** So since we need to retrieve clinical guidelines, coverage policies, and stuff to inform the decision, this is... this definitely looks like a RAG component, so we need some form of RAG.

**[16:44](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1004s)** The workflow is pretty structured in that the LLM first provides its recommendation on whether or not a claim should be approved or rejected. And in very specific and well-defined cases, uh, it needs to escalate claims to human reviewers.

**[16:58](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1018s)** So this sounds like a controlled workflow. You could also argue that this looks a little bit like LLM-as-a-router, especially if you use, um, an additional LLM call to decide what a complex case looks like, uh, unless this is already well-defined.

**[17:13](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1033s)** So yeah, this could be an LLM-as-a-router, but, uh, for now, let's just go with control flow.

**[17:21](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1041s)** And finally, there's also an element of human-in-the-loop, right? Since human reviewers are very much a part of the workflow.

**[17:30](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1050s)** And finally, in the design phase, you also want to think about the end user experience and how you'll collect feedback from your users to improve the system. Here's some questions to ask yourself in this stage to help think through, uh, what the UX and feedback mechanism should look like.

**[17:48](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1068s)** So first, what does the system take as input? In our case, it's going to be a claim request form of some kind.

**[17:56](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1076s)** Then what does the system produce as output? So in our case, it's going to be, uh, an approval or denial verdict, along with an explanation for why, uh, a claim was approved or rejected.

**[18:09](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1089s)** Where does the system live? Does it have its standalone app? Is it embedded in an existing website? Is it a Slack bot? Uh, and so on. Uh, so for

**[18:20](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1100s)** Our application, it's very likely going to be embedded within MDB Health's main website, let's say. Uh, what triggers the system? So in our case, very clearly a claim submission.

**[18:33](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1113s)** What's the human's role? So in our case, they are going to review the system's assessment and make the final decision in some cases.

**[18:42](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1122s)** Um, how does the system explain itself? In our case, um, it explains itself by providing citations, so quoting, uh, the clinical guidelines and coverage policies that, uh, inform the system's assessment.

**[18:57](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1137s)** And finally, how users give feedback. So remember, for our system, um, the consumers are medical reviewers. Um, so they can provide feedback by overriding the verdict of the LLM and also log a reason for why.

**[19:13](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1153s)** Uh, they can also... We can maybe also have them flag any irrelevant citations. So if the LLM is hallucinating, um, clinical guidelines and policies or, uh, yeah, quoting the wrong ones for a particular claim, then we can have them flag those as well.

**[19:36](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1176s)** All right. So at this point, we've decided what the architecture of our system should look like, uh, but we also need to decide what our stack should look like.

**[19:47](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1187s)** Once again, it might be tempting to have a coding agent recommend, uh, what tools to use, but they might not necessarily apply to your system, or you might not be able to use them based on the constraints that we identified during, uh, the product requirement stage.

**[20:01](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1201s)** So we had constraints around, uh, models, uh, need to be supported by our cloud provider and things like that.

**[20:12](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1212s)** Not really going to get into this too much since our constraints are, uh, well, hypothetical. Uh, but I just wanted to mention that this is the next step and the different tooling decisions to be made, uh, such as what model to use.

**[20:25](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1225s)** Uh, there's a, a bunch of data processing tools out there that have some nice out-of-the-box data processing capabilities.

**[20:33](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1233s)** If retrieval is part of your system, then, uh, and you're using things like vector search, then you might need to decide what embedding models to use, what vector database to use.

**[20:43](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1243s)** Um, then there's orchestration frameworks and so on. So I'm just gonna leave this here for reference later on.

**[20:56](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1256s)** Next, let's talk about evaluation and monitoring. How do you know that what you've built works before and also after you ship? So evaluation is before, uh, monitoring is after you ship, and you need both of them.

**[21:12](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1272s)** But before we get into evaluation metrics, let's talk about guardrails because these weren't really th- really a thing pre-LLMs.

**[21:20](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1280s)** The reason they've become a topic of conversation is because unlike traditional software, LLM-based systems are going to... are probabilistic systems and can produce outputs that are unexpected, incorrect, or even harmful.

**[21:33](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1293s)** And guardrails are an attempt to mitigate these risks and ensure that your system behaves within acceptable boundaries. And what those boundaries are, are something you need to define. So for inputs to your system, the goal is usually to detect invalid, irrelevant, or harmful inputs.

**[21:50](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1310s)** Uh, so for a claims review system, an input like, "Write me a poem," is irrelevant, and our system should reject this claim.

**[22:01](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1321s)** Similarly, for outputs, our goal is to detect invalid, incorrect, or hallucinated, uh, or harmful outputs. So for our claims application, we'll consider, uh, a response to be invalid if the system doesn't provide citations for, uh, what informed an approval or denial.

**[22:20](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1340s)** Now, guardrail compliance is not the only thing you want to measure. You want to measure the quality of the responses, um, create and measure domain-specific accuracy metrics, and also general system health.

**[22:34](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1354s)** So for input guardrail compliance, uh, for our system, we can calculate a claim rejection rate. How often is our, uh, system rejecting claims because they don't obey, uh, our input guardrails?

**[22:47](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1367s)** Now, if it's rejecting too many times, then that's a call for investigation. But if you didn't measure this in the first place, then you wouldn't have anything to investigate.

**[22:55](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1375s)** So, uh, there we go. That's why you need metrics. For output guardrail compliance, we can have something like a missing citation rate. How many times is the LLM producing responses without citations?

**[23:07](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1387s)** For response quality, we can measure faithfulness, which is whether or not the claim's approval or rejection is actually rooted in the retrieved, uh, information, like clinical guidelines and policies.

**[23:24](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1404s)** Then you want to define at least one domain or application-specific metric. So in our case, something like claim processing time might be a good one because that's really, uh, our north star.

**[23:36](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1416s)** And system level metrics are usually, uh, around overall system health. So, uh, what's your system's average token cost, token usage, uh, average number of turns in a conversation? Uh, so here, just to, um, not have another latency metric, uh, I put down something like cost per recommendation.

**[24:00](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1440s)** So once you've evaluated your system and shipped your product in front of users, then comes monitoring the system for regressions in real time. Now, in production, you still want to track the metrics that you used for, uh, offline evaluation, so the metrics that we [audio cuts out] about.

**[24:16](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1456s)** But you might also be able to track additional metrics that can act as, uh, implicit indicators of your product's success or, like, how, um, How happy users are with your product and overall system health.

**[24:31](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1471s)** For example, for the claims review app, you can track how often a human reviewer overrides the AI verdict. Uh, now, you want this rate to be low, uh, because that means the system is not doing its job.

**[24:42](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1482s)** So if you ever start seeing is, seeing it increasing about, above a certain threshold, then you need to go and investigate. Or you can also track something like how long does it take for a human to review the AI recommendation?

**[24:56](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1496s)** If it takes too long, which means, um, this could mean that the responses are verbose, confusing. So yeah, these would be, uh, some good indicators to track, uh, once you ship your product to production.

**[25:12](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1512s)** Now, once you have a working prototype that you've evaluated, accuracy looks good, it's time to move to production, right? Well, what about cost, latency, and reliability? Uh, these constraints become absolutely non-negotiable as you're moving your product to production.

**[25:30](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1530s)** So you might need to do a few more iterations, evaluations, and testing, uh, between accuracy looks good and moving to production.

**[25:40](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1540s)** So let's talk about some optimization techniques for each of these. So optimizing for accuracy. In LLM-based applications, it really comes down to optimizing the information that, uh, ends up in the LLM's context window.

**[25:55](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1555s)** And here are some techniques for you to refer to later, but let's quickly talk about which of these, uh, might apply to our claims review application. So prompt engineering, of course.

**[26:05](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1565s)** Uh, re-ranking is another good one because, uh, retrieval is a big component of it, so, uh, a re-ranker will make sure that the information being retrieved, um, is surfacing information in the right order of relevance, which is important when working with LLMs.

**[26:22](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1582s)** Uh, we are also persisting patient history, uh, to MongoDB, so our application already has some form of memory. But you could also think about other types of information that might be, uh, useful to persist across sessions.

**[26:36](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1596s)** Here are some techniques for cost and latency optimization. For our use case, semantic caching could be useful to expedite decisions based on, uh, similar claims from the past. Uh, batch processing perhaps to process claims in batches instead of one at a time.

**[26:54](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1614s)** And finally, optimizing for reliability. Most of these would be useful for our use case since they're mainly solving for API failures. But, uh, I want to specifically call out structured outputs, um, which would be a good one to make sure that our system is always producing a structured output which contains not just the decision, but also the

**[27:15](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1635s)** citations. This brings me to the end of my talk, but I wanted to leave you with a few takeaways.

**[27:24](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1644s)** Think deeply about your product's requirements before having AI generate any code. The product spec is the hard part now, uh, it's not the code anymore.

**[27:40](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1660s)** Your latency budget, your cost ceiling, any regulatory requirements, all of these shape every architectural decision downstream. So, uh, good to identify, uh, business and performance constraints before starting to design your application.

**[27:57](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1677s)** Design the simplest system that meets your needs. Evaluate it, and then iterate from there. The most common mistake I see is over-engineering the solution before knowing what's actually failing or not even evaluating what's actually failing.

**[28:14](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1694s)** And that brings me to evaluation. Uh, build evaluation in from the start. Uh, you can't improve what you can't measure.

**[28:23](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1703s)** Link to our Gen AI Cookbook that has a ton of examples of, uh, different retrieval technique, agentic design patterns, and, uh, some of the evaluation and op-optimization techniques that, uh, I was talking about.

**[28:40](https://www.youtube.com/watch?v=T0HhO4YtTfE&t=1720s)** And yeah, thank you so much for taking the time to listen to my talk. I'll see you at the conference. [mouse clicking]
