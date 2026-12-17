---
title: "Building AI Agents with Real ROI in the Enterprise SDLC: Bruno (Booking.com) & Beyang (Sourcegraph)"
video_id: "UXOLprPvr-0"
url: "https://www.youtube.com/watch?v=UXOLprPvr-0"
upload_date: "2025-04-08"
date_precision: "exact"
duration: "20:56"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3923
---

# Building AI Agents with Real ROI in the Enterprise SDLC: Bruno (Booking.com) & Beyang (Sourcegraph)

[Watch on YouTube](https://www.youtube.com/watch?v=UXOLprPvr-0) · uploaded 2025-04-08 · 20:56 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/UXOLprPvr-0-building-ai-agents-real-roi-in-enterprise))

## Transcript

**[00:00](https://www.youtube.com/watch?v=UXOLprPvr-0&t=0s)** [on hold music] Uh, so my name is Beyang.

**[00:18](https://www.youtube.com/watch?v=UXOLprPvr-0&t=18s)** Uh, I'm the CTO and co-founder of a company called Sourcegraph. We build dev tools for, uh, big, messy code bases.

**[00:24](https://www.youtube.com/watch?v=UXOLprPvr-0&t=24s)** Yeah. And I'm Bruno, Bruno Passos, and I lead, uh, the product side of developer experience at Booking.com. And, um, yeah, over the past year, I've been overseeing the, um, the GenAI innovation side of Booking as well.

**[00:38](https://www.youtube.com/watch?v=UXOLprPvr-0&t=38s)** Cool. And today we're here to talk about, uh, how we're partnering to build software development agents, uh, that automate a bunch of toil inside Booking that are actually having real ROI and impact.

**[00:51](https://www.youtube.com/watch?v=UXOLprPvr-0&t=51s)** So how many people have heard this before? You know, you're, you're the... You, you're working inside a large company, the CEO comes in and says like, "Hey, we need to adopt AI."

**[01:00](https://www.youtube.com/watch?v=UXOLprPvr-0&t=60s)** Uh, and then folks are like, "Okay. Uh, what does that mean?" You know, how do we measure it? You know, maybe you like FOMO purchase Copilot or something like that.

**[01:09](https://www.youtube.com/watch?v=UXOLprPvr-0&t=69s)** Uh, and then six months later, uh, someone else, maybe the CFO, is asking you, "Hey, so what's the ROI of, of that AI tool we just adopted?" Or, you know, "What's the measurable impact of the agents that, that we're building?"

**[01:20](https://www.youtube.com/watch?v=UXOLprPvr-0&t=80s)** Um, this is a question that I think a lot of people aren't quite sure how to answer right now, but Bruno and Booking have been sort of on the leading edge of answering this question, uh, and very proactive at, uh, acquiring and building the best tools, and also following through to demonstrate, uh, how they're actually impacting their

**[01:38](https://www.youtube.com/watch?v=UXOLprPvr-0&t=98s)** org.

**[01:41](https://www.youtube.com/watch?v=UXOLprPvr-0&t=101s)** It's very kind of you to say we are, we are leading this. I think we are, we are right at the beginning, and, uh, I feel couldn't be f- couldn't feel farther from, from actually the forefront of it.

**[01:51](https://www.youtube.com/watch?v=UXOLprPvr-0&t=111s)** Uh, but let me, let me start by talking a little bit about Booking. Um, I am sure, uh, that most of you would have heard about this company. Uh, our goal is to make easier for everyone to experience the world, and my team's goal is to make sure that our developers have their path cleared so that they

**[02:07](https://www.youtube.com/watch?v=UXOLprPvr-0&t=127s)** can do their best work. Now, are we close to that? In some parts of the company, yes. Other parts, we couldn't be, uh, farther away from it.

**[02:16](https://www.youtube.com/watch?v=UXOLprPvr-0&t=136s)** To get-- to set a little bit of context, uh, we are one of the largest, uh, online travel agencies in the planet. Um, and we serve about 1.5 million room, uh, nights, uh, um, with more than 3,000 developers.

**[02:30](https://www.youtube.com/watch?v=UXOLprPvr-0&t=150s)** Uh, can you raise your hands, uh, who work in a company that has more than 1,000 developers? Quick show of hands.

**[02:36](https://www.youtube.com/watch?v=UXOLprPvr-0&t=156s)** Good number of people.

**[02:37](https://www.youtube.com/watch?v=UXOLprPvr-0&t=157s)** Okay.

**[02:38](https://www.youtube.com/watch?v=UXOLprPvr-0&t=158s)** Wow.

**[02:38](https://www.youtube.com/watch?v=UXOLprPvr-0&t=158s)** Uh, on the-- more on the, on the dev side or on the technical side, um, we serve over 250 merge requests, uh, at a given year, uh, with 2.5 million CI jobs running at a given, uh, year as well.

**[02:52](https://www.youtube.com/watch?v=UXOLprPvr-0&t=172s)** And we are extremely data-driven. Um, our company has gotten to where it got to over experimentation and being obsessed about data. And the reason I'm going into this is because as we experiment and in the form of primarily AB tests, we start adding those experiments and ex- and feature flags into the code base.

**[03:15](https://www.youtube.com/watch?v=UXOLprPvr-0&t=195s)** And as we push forward to bring new features to our users, uh, most likely those experiment flags or dead code will stay in the code base. And now fast-forward decades, our code base became extremely bloated.

**[03:32](https://www.youtube.com/watch?v=UXOLprPvr-0&t=212s)** Uh, fun fact, I was-- uh, my kids were looking at me, uh, editing this slide, and they said, "What are feature flags?" And I said, "Well, um, you know, they stay in the code base, and they start po- po- polluting the code base."

**[03:43](https://www.youtube.com/watch?v=UXOLprPvr-0&t=223s)** And they were like, "Like code farts?" And I'm like- [laughs]

**[03:47](https://www.youtube.com/watch?v=UXOLprPvr-0&t=227s)** ... now you're going into code smells. It's a different topic. [laughs] But let's, uh, let, let's move forward. Um, and so as the, the code base starts to bloat up and become bigger and bigger, cycle times also become, uh, larger and longer, and they s- the time that developers spend to debug and to work on that code base

**[04:06](https://www.youtube.com/watch?v=UXOLprPvr-0&t=246s)** just becomes over 90% toil, right? Who here is familiar with this?

**[04:14](https://www.youtube.com/watch?v=UXOLprPvr-0&t=254s)** That's even more hands than a, than, than-

**[04:16](https://www.youtube.com/watch?v=UXOLprPvr-0&t=256s)** Yeah

**[04:16](https://www.youtube.com/watch?v=UXOLprPvr-0&t=256s)** ... than 1,000 developers. And so we survey our developers at least a quarter, uh, on how they're feeling, how they're, how they're, they're feeling about working on that particular code base, and it's, it just becomes harder and harder for them to do anything.

**[04:30](https://www.youtube.com/watch?v=UXOLprPvr-0&t=270s)** And so we had to do something about it.

**[04:33](https://www.youtube.com/watch?v=UXOLprPvr-0&t=273s)** So I've seen the best developer minds of my generation destroyed by decade-long dead feature flag migrations. [laughs] It's crazy.

**[04:43](https://www.youtube.com/watch?v=UXOLprPvr-0&t=283s)** Claude Shannon actually say that or? [laughs] But I mean, if-- seriously, though, like, there are probably, like, geniuses out there. Like, I was talking to someone from PWC, uh, the other night and described the system that they're building to, like, update, uh, all, all the kinda, like, legacy code in their system, and it was amazing.

**[05:02](https://www.youtube.com/watch?v=UXOLprPvr-0&t=302s)** Like, the guy was really smart, really brilliant, uh, really, like, interesting tech. But wouldn't it be great if, you know, those sorts of minds were unlocked to actually work on, like, you know, new features and thinking about, like, user problems rather than all this kinda, like, legacy cruft?

**[05:17](https://www.youtube.com/watch?v=UXOLprPvr-0&t=317s)** And so in a nutshell, that's why Sourcegraph exists, uh, as a company. So our mission is to make s- building software at scale tractable. Uh, and so you might be familiar with a couple of the, the products and tools we built, uh, along the years.

**[05:30](https://www.youtube.com/watch?v=UXOLprPvr-0&t=330s)** Uh, Code Search, it's kinda like a Google for your code. Allows any human developer to find in and, and build a working understanding of what's going on. We have a tool for large scale refactoring and code migrations.

**[05:40](https://www.youtube.com/watch?v=UXOLprPvr-0&t=340s)** Uh, you might have heard of our AI coding assistant, Cody. It's a context-aware, uh, code generator that's tuned to work well in large, messy code bases. Uh, and the topic of this talk is really about the agents that we're building to automate toil out of the software development life cycle.

**[05:56](https://www.youtube.com/watch?v=UXOLprPvr-0&t=356s)** So a bunch of different products that we've built over the years. The unifying theme really is to, uh, accelerate things in the developer inner loop, augment hu- human creativity there, and then to automate as much of the BS, uh, out of the outer loop as possible.

**[06:12](https://www.youtube.com/watch?v=UXOLprPvr-0&t=372s)** All right. So, um, as Beyang talked about, uh, Sourcegraph Search, just over two years ago, we started using their product, and it was a big success within our, uh, our community because they were able to search that bloated code base much, much easier and find small pieces of context lying here and there.

**[06:29](https://www.youtube.com/watch?v=UXOLprPvr-0&t=389s)** I, I totally encourage you to have a look at this, uh, particular product. It's awesome. Um, and so about a year ago, uh, January last year, we started experimenting with Cody.

**[06:39](https://www.youtube.com/watch?v=UXOLprPvr-0&t=399s)** Why? Because Cody also has Sou- uh, uh, has Sourcegraph Search as context, and so it became extremely useful for us to use a, uh, tool that had that context to be able to experiment with the, the GenAI topic.

**[06:52](https://www.youtube.com/watch?v=UXOLprPvr-0&t=412s)** And now we are hoping to reach the path of, uh, uh, building agents with Cody and, and Sourcegraph Search, uh, uh, built in.

**[07:03](https://www.youtube.com/watch?v=UXOLprPvr-0&t=423s)** All right. So, um, if I summarize very quickly, and hopefully this illustrates how fast things are moving, uh, uh, forward. In January, we started, um, with Cody. We gave everyone the ability to start using the tool in the company.

**[07:17](https://www.youtube.com/watch?v=UXOLprPvr-0&t=437s)** So all our three thousand developers, uh, um, had the, the opportunity to use it. Some started using it, some, uh, uh, uh, used it, didn't see any value with it and then stopped using it.

**[07:29](https://www.youtube.com/watch?v=UXOLprPvr-0&t=449s)** And that started intriguing us. And so back then, right in the beginning of the year, we had the choice of one LLM to use across the entire company and some token limits, uh, uh, um, uh, limiting what we could do with it.

**[07:42](https://www.youtube.com/watch?v=UXOLprPvr-0&t=462s)** And so the first thing that, that we, uh, started pairing with Sourcegraph, and we appreciate the partnership on that, was to remove all the, the, the guardrails that we had in order to be able to really, uh, give it a go.

**[07:53](https://www.youtube.com/watch?v=UXOLprPvr-0&t=473s)** And so Sourcegraph was very quickly to be able to give us multiple LLMs, per developers. We could choose that. And why that was important is because we found that LLMs had expertise, right?

**[08:03](https://www.youtube.com/watch?v=UXOLprPvr-0&t=483s)** And so if we were going to excavate our code base, our bloated code base, a particular LLM would do better than someone that was working on a completely new, uh, uh, piece of service and, and developing features there.

**[08:14](https://www.youtube.com/watch?v=UXOLprPvr-0&t=494s)** And so fast-forward to July, um, we started training developers, and that became incredibly important because the people that started using and didn't see the value, when they started getting trained, they started using it and falling in love and becoming what we call that now daily users.

**[08:30](https://www.youtube.com/watch?v=UXOLprPvr-0&t=510s)** And I'll explain how-- why that's important. Um, and then we started g- looking into more metrics. Back in January, the main metric was hours saved. And, um, I mentioned that we are a data-driven company, and hours saved wasn't the most statistically relevant metric that we could use.

**[08:46](https://www.youtube.com/watch?v=UXOLprPvr-0&t=526s)** It was based on research only over a couple of developers, a few developers, and, uh, that wasn't cut. Um, raise your hand here if you, uh, heard folks out there in the beginning of the hype talking about thousands or, or eighty, a hundred thousand hours they saved with GenAI.

**[09:03](https://www.youtube.com/watch?v=UXOLprPvr-0&t=543s)** Has anybody ever heard that? And then you go back to your company and say, "Why are we not doing this?" I call that semi-BS. Uh, uh, uh, and so we had to start going into other metrics, something that were more statistically relevant.

**[09:16](https://www.youtube.com/watch?v=UXOLprPvr-0&t=556s)** And so we started brainstorming with that. Come October, uh, October, we defined new KPIs, which I'll go deeper into it, and metrics to measure, uh, to measure GenAI. And fast-forward to November, end of last year, we then started finding traces that developers were thirty percent plus faster if they were using Cody on a daily basis, and that's

**[09:37](https://www.youtube.com/watch?v=UXOLprPvr-0&t=577s)** twelve plus day in a month to take a- away weekends and the times that they're, they were not coding. And most importantly, we were able to partner with Sourcegraph to be able to create an API layer in front of Cody, so we could be creative in using with some of the tooling that we use, like Slack, Jira,

**[09:54](https://www.youtube.com/watch?v=UXOLprPvr-0&t=594s)** and, and being able to extract some of that away from the IDE.

**[09:59](https://www.youtube.com/watch?v=UXOLprPvr-0&t=599s)** All right. So as we, as we, we finish around October, we started looking into so those KPIs. And what was important for me is that we defined something that we could measure within a year.

**[10:10](https://www.youtube.com/watch?v=UXOLprPvr-0&t=610s)** Why? Because things are moving so fast, and if we-- Uh, uh, it was really helpful to ground us to what can we measure within the next year. And so we defined four KPIs.

**[10:20](https://www.youtube.com/watch?v=UXOLprPvr-0&t=620s)** The lead time for change, quality, code base insights that would then go into how we could modernize some of our, uh, bloated code base. And so some of the metrics, uh, uh, when I say short, mid, and long term, these were metrics that we could see results in the short term, in the mid term, and in the

**[10:36](https://www.youtube.com/watch?v=UXOLprPvr-0&t=636s)** long term, and that long term is precisely a year. And so we started seeing results with time to review MRs. Developers that were using Cody on a daily basis would ship thirty percent more MRs than the ones that, that didn't.

**[10:49](https://www.youtube.com/watch?v=UXOLprPvr-0&t=649s)** And one very interesting piece is that their MRs, their MRs were lighter. They had less code in it, which I still don't know what to make out of it, but we are, we are working on it.

**[10:59](https://www.youtube.com/watch?v=UXOLprPvr-0&t=659s)** And then on the quality side of things, we are hoping to go into the vulnerability. Can we show some of the vulnerabilities we've had in the past? Give the context, the code base's context, and try to see where we can predict where the new vulnerabilities will, uh, will appear, or if they're still lingering in our code base.

**[11:15](https://www.youtube.com/watch?v=UXOLprPvr-0&t=675s)** And then we started, uh, the obvious one is test coverage. Can we increase test coverage? Can we create test coverage on the legacy so the new stuff, when we re-platform, passes that, that particular set of tests?

**[11:25](https://www.youtube.com/watch?v=UXOLprPvr-0&t=685s)** And then we went into code insights, which is more related to, like, can we track what parts of our code base are not being used, some feature flags that are still lingering but shouldn't be there, and the code that is not performant enough.

**[11:36](https://www.youtube.com/watch?v=UXOLprPvr-0&t=696s)** And all of this is to feed into our ultimate goal, which is can we bring the time to re-platform our code base from, from, yeah, years to months, right?

**[11:49](https://www.youtube.com/watch?v=UXOLprPvr-0&t=709s)** Okay. So while all this is going on, one of the things we noticed is that the same engineers that were using the, the, like, coding assistant to generate code were also playing around with the underlying APIs.

**[12:00](https://www.youtube.com/watch?v=UXOLprPvr-0&t=720s)** And so what we realized is that, like, asking people to customize prompts leads to them wanting to build and compose those calls into longer chain automations that we now call agents.

**[12:10](https://www.youtube.com/watch?v=UXOLprPvr-0&t=730s)** Um, there are a lot of pitfalls that we encountered, uh, uh, you know, in, in the early stages of this, like helping u- people understand what the expectations were with respect to what the, the LLM can do and what it can't do.

**[12:22](https://www.youtube.com/watch?v=UXOLprPvr-0&t=742s)** But the long story short is, at some point, we basically said, "All

**[12:25](https://www.youtube.com/watch?v=UXOLprPvr-0&t=745s)** F this, it's not really working. Let's just, like, put our brains together, you know, fly out to Amsterdam. We'll do, like, a week-long joint hackathon and build some agents together.

**[12:36](https://www.youtube.com/watch?v=UXOLprPvr-0&t=756s)** And so the first thing to come out of that hackathon was this thing that, uh, generates GraphQL. So Booking has a, a huge GraphQL API. We'll play the video.

**[12:47](https://www.youtube.com/watch?v=UXOLprPvr-0&t=767s)** It, uh, it's seriously, like, more than a million tokens long. [smacks lips]

**[12:51](https://www.youtube.com/watch?v=UXOLprPvr-0&t=771s)** Uh, so it does not fit into the context window of any of the existing, uh, LLMs. Even if you could shove it inside context, it's not gonna do a good job of, of integrating that context into something that's coherent.

**[13:02](https://www.youtube.com/watch?v=UXOLprPvr-0&t=782s)** There are a ton of hallucinations. And so what we did is we built this system that basically searches this very, very long GraphQL schema, finds the relevant, like, nodes wherever they are in this, like, schema tree, uh, and then, uh, agentically figures out which ones are relevant, and then walks up that tree to pull in the relevant

**[13:23](https://www.youtube.com/watch?v=UXOLprPvr-0&t=803s)** parent nodes. And so on the right-hand side, you can kinda see its, like, inner dialogue. This is, like, its thought process for, uh, reasoning about which nodes of the schema to pull in.

**[13:32](https://www.youtube.com/watch?v=UXOLprPvr-0&t=812s)** And then, uh, after it's done that reasoning, it generates a response. And so if you do this naively, you know, the UI looks very similar, but you just end up getting garbage, which is what we were seeing, you know, before we ran this hackathon.

**[13:44](https://www.youtube.com/watch?v=UXOLprPvr-0&t=824s)** After we sat down and, and, and actually worked through, like, the specific prompts and stuff, uh, to make this work well, we saw far better results.

**[13:54](https://www.youtube.com/watch?v=UXOLprPvr-0&t=834s)** All right. So, um, a pretty interesting one that, uh, uh, that we started, uh, uh, working through in terms of agents were the automated code migration. Could we go into that legacy piece,

**[14:08](https://www.youtube.com/watch?v=UXOLprPvr-0&t=848s)** functions with over 10,000 lines to give you context, and, uh, uh, and speed up that replatforming effort? And so, uh, code search, structure, structured meta- meta prompts, uh, and then the, the concept of dividing that particular code base to conquer the small bits were, were really, uh, really interesting. [smacks lips]

**[14:28](https://www.youtube.com/watch?v=UXOLprPvr-0&t=868s)** Um, one of the things that I totally recommend if you started to embark on, on, on a journey like this is pairing with some experts to bring that expertise into, into your offices was incredibly valuable to us.

**[14:41](https://www.youtube.com/watch?v=UXOLprPvr-0&t=881s)** And we started seeing, uh, back to when I mentioned that the developers were using Cody and stopping and feeding back, doesn't, doesn't add any value, was pure lack of knowledge.

**[14:51](https://www.youtube.com/watch?v=UXOLprPvr-0&t=891s)** Uh, folks didn't know how to work LLMs out. They didn't know how to pass the right prompt in the right context, and this was, uh, a, a pretty important piece for us to be able to, uh, to work on this particular, uh, agent.

**[15:04](https://www.youtube.com/watch?v=UXOLprPvr-0&t=904s)** And so when we go into this, we had developers working for months at this point to try to figure out the size of the problem that we had to then be able to divide and conquer.

**[15:14](https://www.youtube.com/watch?v=UXOLprPvr-0&t=914s)** And then we came within two days within a hackathon, we were able to really define, uh, and understand where the, the call sites were coming from. And then being able to define how big the problem is was important for us to be able to have a start point and then collect the low-hung-- low-hanging fruits that were a-available

**[15:32](https://www.youtube.com/watch?v=UXOLprPvr-0&t=932s)** for us. So, um, all of this is still in experimentation, uh, mode, uh, but we've seen a lot of values and a lot of, uh, uh, sort of like firing that smoke in t- going from months, uh, uh, of, of understanding the code base to days.

**[15:50](https://www.youtube.com/watch?v=UXOLprPvr-0&t=950s)** Cool. And so the, the last agent that really came out of this joint effort, uh, was targeted at code review. So this is something that we found is, is pretty universal across many different enterprises.

**[15:59](https://www.youtube.com/watch?v=UXOLprPvr-0&t=959s)** Like, everyone, who does not do code review here? [chuckles] One hand, okay. Uh, I'll talk to you later, sir. [laughs]

**[16:08](https://www.youtube.com/watch?v=UXOLprPvr-0&t=968s)** Um, so, like, everyone does code review. And what we found-- Like, originally, we didn't think this was a very interesting space 'cause there's, like, two dozen startups now that are popping up that do AI code review.

**[16:16](https://www.youtube.com/watch?v=UXOLprPvr-0&t=976s)** But when we talked to Booking, we talked to other enterprises, what we found is that, like, code review is kinda, like, very specific to your organization. There's a long tail of, like, rules and guidelines and other things that, uh, you wanna bake into your review process.

**[16:28](https://www.youtube.com/watch?v=UXOLprPvr-0&t=988s)** And a lot of the tools that are off the shelf there aren't super customizable. And so what we built is this interface, uh, where we're going through and productizing the, the process of building a review agent that's tailored to your team and your organization.

**[16:41](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1001s)** So the, the basic idea is that you define a set of rules that you wanna hold in the code, and then those are defined in kind of like a simple flat file format.

**[16:49](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1009s)** And then the agent will go and consume those rules, apply the relevant ones to the specific files that are modified in any given, uh, PR, and then, uh, very selectively post up comments, uh, that are tuned to those rules.

**[17:02](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1022s)** So it's very not noisy. Uh, we're trying to optimize for, you know, precision, uh, over recall here in, in the feedback that we're, we're giving, uh, the, the de- the developer. [smacks lips]

**[17:16](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1036s)** All right. So knowing what we know, in the beginning of this year, we've been working on this for a year together, uh, uh, with Sourcegraph. Then a few ideas started p- uh, popping into our minds of how we could go forward here.

**[17:28](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1048s)** And, uh, one of the things that I'd love to leave you with is the concept of declaring what are the rules of your service, right? So think, think of your CI pipelines today.

**[17:37](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1057s)** Uh, when they give you errors, could we anticipate and shift this left to the IDE so those errors appear there, and they appear in the form of, "Here is an error, and here is a fix," so hopefully the service gets to a point where it's self-healing, right?

**[17:52](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1072s)** And we started seeing that we could do that, that there are, there are, there are areas that we can start using, giving the-- all the context, all the prompts that the developers started creating via the prompt, uh, library that we created, and, uh, asking those questions, autom- uh, automate those questions to the server to see what comes

**[18:09](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1089s)** out in terms of knowledge, uh, um, uh, out of that code base. And so we think this is ultimately what we, we are trying to achieve within, I would say, a short, as short as the end of this year in terms of, uh, agents.

**[18:22](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1102s)** Um, but lots, um- Lots here to, to go

**[18:26](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1106s)** Can I... Sorry, can I just say-

**[18:27](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1107s)** Yeah, of course

**[18:28](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1108s)** ... one more thing about that last, uh, slide? Um, I think that we have the potential here to solve one of the problems that has plagued software development since its inception.

**[18:38](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1118s)** So, you know, i- who here has read The Mythical Man-Month before? So, yeah, oh, basically everyone. So, like, it's this problem of, like, any software that becomes successful eventually becomes a victim of its own success.

**[18:50](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1130s)** Because if you have revenue, if you have users, that's gonna generate feature requests, bug reports. Any business that's prioritizing that is gonna take on tech debt to, in order to compete, quite frankly.

**[19:01](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1141s)** And over time, as you add contributors to the code base, you lose this cohesion of vision. You lose the set of standards that you wanna maintain and hold. Uh, with declarative coding, now you can have, like, the senior engineers, the architects, the, the, the people in charge of the organization define constraints and rules that must hold through

**[19:20](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1160s)** the code base, and enforce those rules both at review time, as well as inside the editor for, you know, the code that's written by human or AI.

**[19:28](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1168s)** Yeah, for bigger organization, all your compliance rules, all the things that, that the developers need to work on, but it's not necessarily feeding new features to your, to your end users, I think those could...

**[19:38](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1178s)** Are, are perfect examples of, um, um, yeah, being declared into your service. But anyway, the main important thing so far in this past year that we've been, uh, um, you know, pairing to be able to figure this out has been education.

**[19:53](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1193s)** The more we educated the developer and handholding entire business units to be able to show them the value, but then have them experiment within two days of, like, workshops and hackathons, have them experiment with the tool, they were coming out the other side incredibly passionate about what it can do, but also becoming that daily users that we

**[20:12](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1212s)** are trying to transform them, so hopefully to defend that 30%-plus increase on speed. So educate your folks. If you take one thing from this, is education.

**[20:22](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1222s)** And if you wanna dive deeply into any of this, we got a booth downstairs. Feel free to stop by. We'll talk shop. Or, uh, also tomorrow, I'm giving an expo talk that covers some of the more nitty-gritty details of how some of those agents were implemented, so.

**[20:35](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1235s)** Thank you.

**[20:36](https://www.youtube.com/watch?v=UXOLprPvr-0&t=1236s)** Thank you all. [audience applauds] [upbeat music]
