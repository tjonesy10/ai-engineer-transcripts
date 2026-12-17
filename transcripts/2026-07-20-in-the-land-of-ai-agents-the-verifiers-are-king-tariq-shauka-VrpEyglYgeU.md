---
title: "In the Land of AI Agents, the Verifiers Are King — Tariq Shaukat, Sonar"
video_id: "VrpEyglYgeU"
url: "https://www.youtube.com/watch?v=VrpEyglYgeU"
upload_date: "2026-07-20"
date_precision: "exact"
duration: "18:53"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3047
---

# In the Land of AI Agents, the Verifiers Are King — Tariq Shaukat, Sonar

[Watch on YouTube](https://www.youtube.com/watch?v=VrpEyglYgeU) · uploaded 2026-07-20 · 18:53 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/VrpEyglYgeU-in-land-ai-agents-verifiers-are-king))

## Transcript

**[00:00](https://www.youtube.com/watch?v=VrpEyglYgeU&t=0s)** [upbeat music] Please join me in welcoming the chief executive officer at Sonar, Tariq Shaukat. [upbeat music]

**[00:34](https://www.youtube.com/watch?v=VrpEyglYgeU&t=34s)** Morning, everyone. You enjoy that last talk? That was amazing. Um, I particularly loved the end, the being unreasonable part. I thought that was awesome. Um, I also wanna just...

**[00:46](https://www.youtube.com/watch?v=VrpEyglYgeU&t=46s)** I'm trying to calculate the odds of Tariq following Tariq as the first two sessions in the morning. Uh, [laughs] I think the odds are pretty low on this one, but, uh, thrilled to be here today.

**[00:56](https://www.youtube.com/watch?v=VrpEyglYgeU&t=56s)** Um, as, as was just mentioned, I am with Sonar. We are in the code verification space, and I'm here today to talk about verification. And I think we're all here, uh, in large part because we believe to some extent that AGI is here, it's coming.

**[01:12](https://www.youtube.com/watch?v=VrpEyglYgeU&t=72s)** The models, we just heard about Fable, it's really incredible what is going on in the, in the world today, and yet we work almost exclusively with enterprises around the world, and the conversation that we have more is the question mark version.

**[01:27](https://www.youtube.com/watch?v=VrpEyglYgeU&t=87s)** Is AGI here? And why are they asking these questions? It's because you can read the news every day, and I'm not trying to name and shame here, but if you look at KPMG putting out reports that they have to, uh, re- uh, retract because of hallucinations, uh, EY doing the same thing, law firms getting into lots and

**[01:50](https://www.youtube.com/watch?v=VrpEyglYgeU&t=110s)** lots of trouble because of made-up citations, made-up case law, things like this. I think we can really start to question, how do we get value out of AI? The models are amazing, as we just heard, but the hard part, as the other Tariq just said, is getting value out of it.

**[02:09](https://www.youtube.com/watch?v=VrpEyglYgeU&t=129s)** The struggle is that AI slop is everywhere. I'm sure you all see this inside of your organizations. I'm sure you see this in your everyday life, that AI is amazing.

**[02:21](https://www.youtube.com/watch?v=VrpEyglYgeU&t=141s)** The models are incredible at generating very plausible output. They're incredible at generating things that sound correct, but are they correct? And how do you know that they're correct is a big problem, and it's a big problem in professional services, as we saw.

**[02:36](https://www.youtube.com/watch?v=VrpEyglYgeU&t=156s)** It's a big problem in legal. But really, I think if we're honest, it's pr- it's a big problem in every sector, in every field, whether it's marketing or finance or you name it.

**[02:46](https://www.youtube.com/watch?v=VrpEyglYgeU&t=166s)** You have this question of, how do you actually know if it's true? How do you know if it's good or if it is slop? And the question that we ta-- uh, we deal in the coding space, in particular.

**[02:58](https://www.youtube.com/watch?v=VrpEyglYgeU&t=178s)** We deal with software development, and the question we get as we talk to, I'm sure, many of the people here in the room and a lot of our customers is, isn't software development different?

**[03:09](https://www.youtube.com/watch?v=VrpEyglYgeU&t=189s)** And we can look at the data on this and, uh, the Mythos models, um, this is data from, um, METR. Uh, you may have seen this, M-E-T-R. Um, the coding agents are getting better, uh, very quickly.

**[03:23](https://www.youtube.com/watch?v=VrpEyglYgeU&t=203s)** They're getting a lot better very quickly, and you can see, uh, the progression, the exponential curve here. What this shows on this chart is how capable are the models at completing tasks that humans would take.

**[03:36](https://www.youtube.com/watch?v=VrpEyglYgeU&t=216s)** So can they complete a task that takes one hour, two hours, whatever it is? The latest Mythos model, at least per the benchmarking which was done a month or so ago in the preview mode, was you're getting to sixteen to eighteen hours.

**[03:49](https://www.youtube.com/watch?v=VrpEyglYgeU&t=229s)** So they're actually able-- the agents are able to complete long-running tasks, and it really is starting to transform how work is happening. But the critical caveat when you read the data is this is at a fifty percent success rate.

**[04:05](https://www.youtube.com/watch?v=VrpEyglYgeU&t=245s)** Okay? So y- it is, again, able to complete tasks, but is it able to complete tasks correctly is the question. So if you start looking at, all right, let's dial up

**[04:16](https://www.youtube.com/watch?v=VrpEyglYgeU&t=256s)** the accuracy, right? You dial it up to eighty percent and there's still progress, but it is much slower progress. Instead of eighteen hours, you're at about three and a half hours or something along these lines.

**[04:27](https://www.youtube.com/watch?v=VrpEyglYgeU&t=267s)** And by the way, this is still at eighty percent accuracy, and as I was presenting this to the CTO of one of my, uh, large customers, his response was, "But Tariq, I would still put someone who gave me eighty percent accurate information on a performance review probably," right?

**[04:43](https://www.youtube.com/watch?v=VrpEyglYgeU&t=283s)** This isn't necessarily enterprise grade. The problem is that the models themselves, in full disclosure, we have not yet, uh, done this benchmarking on the Fable models, obviously 'cause they are just being released.

**[04:59](https://www.youtube.com/watch?v=VrpEyglYgeU&t=299s)** But as you look at the models, the models are getting smarter, but they still produce a lot of problem- problematic code. This is benchmarking that we do. We give the models a series of over four thousand problems, and we basically ask it to generate the response to the problems, and then we analyze both the functional correctness, which

**[05:20](https://www.youtube.com/watch?v=VrpEyglYgeU&t=320s)** is critical, and they all do extremely well on this notion of functional correctness, right? Um, but then we look at how complex is the code, how buggy is the code, how secure is the code.

**[05:32](https://www.youtube.com/watch?v=VrpEyglYgeU&t=332s)** And what you see with even the state-of-the-art models is that complexity is still high. It's actually quite variable, as you can see here. Um, GPT-5.5 has done particularly well on the complexity side of things.

**[05:45](https://www.youtube.com/watch?v=VrpEyglYgeU&t=345s)** It still generates bugs. It doesn't generate massive amounts of bugs, but it still generates bugs, and it still generates security issues. So this is the output of the models that are going into the agentic workflows.

**[05:59](https://www.youtube.com/watch?v=VrpEyglYgeU&t=359s)** And again, this is not... You know, I'm at the AI engineer conference. This is not me saying AI is fake or, or, um, incorrect, but it is-

**[06:08](https://www.youtube.com/watch?v=VrpEyglYgeU&t=368s)** Um, trying to address this question of how do you really get value in a production setting out of AI? This is a study that was done in Carnegie Mellon, uh, University, and it looked at what is the actual productivity benefit that you see from the use of AI coding agents.

**[06:30](https://www.youtube.com/watch?v=VrpEyglYgeU&t=390s)** And what you see, I think, really resonates with a lot of what I see firsthand in the market, which is you have a initial just amazing boost of productivity, of velocity in particular.

**[06:44](https://www.youtube.com/watch?v=VrpEyglYgeU&t=404s)** What you see is a three to five X boost in productivity or in, in velocity. Um, that dissipates in three months. At the end of three months, it starts to come back to the, the normal before you were using the agents.

**[06:57](https://www.youtube.com/watch?v=VrpEyglYgeU&t=417s)** And if you ask why, it is because of the two pieces in red here, that you start to see there's an increase in velocity, but there's an increase in security issues, there's an increase in maintainability issues, there's an increase in reliability issues, and there's an increase in complexity.

**[07:15](https://www.youtube.com/watch?v=VrpEyglYgeU&t=435s)** So essentially, you're building the technical debt as quickly as you are generating the code, or maybe even more quickly, and that creates a different set of work. It creates a different bottleneck.

**[07:28](https://www.youtube.com/watch?v=VrpEyglYgeU&t=448s)** And so to us, this is now the critical question in AI, which is in a world in which code is provable, and there's sessions that, um, uh, I'm actually very much looking forward to attending about formal methods and proofs and things like this.

**[07:44](https://www.youtube.com/watch?v=VrpEyglYgeU&t=464s)** Code is provable. But when you start dealing with large code bases, software is not. It's still very complex. It is still very messy. There's lots of, um, dependencies. There's lots of, uh, technical debt already in most code bases.

**[07:59](https://www.youtube.com/watch?v=VrpEyglYgeU&t=479s)** And so this question of verification is actually key. And what I'm going to be arguing is that you can treat verification as an afterthought, or you can bake verification into the process.

**[08:12](https://www.youtube.com/watch?v=VrpEyglYgeU&t=492s)** And if you bake it into the process of generating code, of doing software development, you can actually start to get materially better outcomes from the coding agents than if you view it as an afterthought, if you view it as just the old school code review.

**[08:28](https://www.youtube.com/watch?v=VrpEyglYgeU&t=508s)** So as we've been thinking through this, we basically have constructed a framework, and there's lots of competing frameworks around this, but I'll just talk you through, uh, ours. We call it the Agent Centric Development Cycle.

**[08:39](https://www.youtube.com/watch?v=VrpEyglYgeU&t=519s)** For shorthand, we call it ACDC sometimes. And the idea here is how do you get verification powered agentic loops? At the center, there's a lot of focus on the code generation piece.

**[08:52](https://www.youtube.com/watch?v=VrpEyglYgeU&t=532s)** Like, how do you actually get the models and the agents to generate the code that you need to solve the problem? And what we argue is that y- you should surround this with the right disciplines, the right tools, the right processes to do three things, to guide the agents.

**[09:08](https://www.youtube.com/watch?v=VrpEyglYgeU&t=548s)** And Tariq was talking a lot about different aspects of this, actually. Guide the agents, verify the outcomes, and then solve the problems. And you have to make this part of the discipline, part of the process, part of the new software development life cycle if you wanna be successful in the AI world.

**[09:27](https://www.youtube.com/watch?v=VrpEyglYgeU&t=567s)** So if I double click on some of these pieces, what do we mean by guide? We've done a lot of experimenting around guide. We've just launched a product, um, yesterday, I think, called Sonar Vortex, that starts to get into this area.

**[09:40](https://www.youtube.com/watch?v=VrpEyglYgeU&t=580s)** What we find is critically important is to think about guide as context and constraints. And we separate out context and constraints very deliberately because context is you have your code repositories.

**[09:53](https://www.youtube.com/watch?v=VrpEyglYgeU&t=593s)** How do we make it easier for the agents to understand, for the models to understand what is in your code base? If you have a million lines of code, if you have a, a hundred million lines of code, you have a billion lines of code, the agents work better if they understand your code base.

**[10:08](https://www.youtube.com/watch?v=VrpEyglYgeU&t=608s)** So how do you give it architectural awareness? How do you provide, uh, semantic navigation, uh, maps, um, and, uh, and help them understand the territory, to borrow what Tariq was just talking about?

**[10:19](https://www.youtube.com/watch?v=VrpEyglYgeU&t=619s)** And we find it equally valuable, and I don't think this part is talked enough about, to provide the constraints as well. You have guidelines that you want your code to follow.

**[10:31](https://www.youtube.com/watch?v=VrpEyglYgeU&t=631s)** You have dependencies you are okay using. You have dependencies that you are not okay having. You have coding standards. You have guardrails. You have intended architecture. We spend a lot of time talking about existing architecture, but what about where you want to go?

**[10:46](https://www.youtube.com/watch?v=VrpEyglYgeU&t=646s)** And so this idea of context and constraints, uh, we've found in our testing generates a massive improvement in agent effectiveness and a massive, uh, improvement in token consumption o- over thirty percent reduction in tokens being used to solve a given problem.

**[11:06](https://www.youtube.com/watch?v=VrpEyglYgeU&t=666s)** And, and if you ask why, it's because you're actually making the life of the agent easier. You're helping it navigate better.

**[11:13](https://www.youtube.com/watch?v=VrpEyglYgeU&t=673s)** So then we get into the heart of this, and we really think of guide as preemptive verification. How do you make sure there's less to verify, less to fix, this sort of thing?

**[11:21](https://www.youtube.com/watch?v=VrpEyglYgeU&t=681s)** Then you get to the heart of verification. And what we believe quite strongly, and what we've seen work in practice, is this idea of zero trust multilayered verification. Zero trust, every model has biases, every model produces, has a character, has a personality.

**[11:39](https://www.youtube.com/watch?v=VrpEyglYgeU&t=699s)** So let's make sure we use different models and different techniques to make sure your code is safe, to make sure it's reliable, to make sure it's secure. And multilayered really speaks to the earlier point that software is complex.

**[11:53](https://www.youtube.com/watch?v=VrpEyglYgeU&t=713s)** Software is very messy. Software has lots of, of, of intricacies involved with it. And so what we believe, uh, and again have found to be quite, um, impactful here is that a combination of algorithmic verification, looking at things like data flows, control flows, known patterns, secrets These areas combined with what is now possible with agentic

**[12:17](https://www.youtube.com/watch?v=VrpEyglYgeU&t=737s)** verification, looking at intent, business logic, the unknown unknowns, actually, again, to borrow from the last, uh, presentation. The fusion of these things, the, the deliberate multilayered fabric that you put in place can actually s- you can see the results of this in production.

**[12:36](https://www.youtube.com/watch?v=VrpEyglYgeU&t=756s)** So as we look at our partners and customers who use a multilayered verification approach, they are reporting AI-derived production outages being forty-four percent less frequent than the ones who do not.

**[12:51](https://www.youtube.com/watch?v=VrpEyglYgeU&t=771s)** So you can start seeing a material improvement in reliability, in security, and in maintainability.

**[12:58](https://www.youtube.com/watch?v=VrpEyglYgeU&t=778s)** And then the last point I mentioned is technical debt does explode, right? As you generate code, technical debt is also generated, and again, this is not stop doing it.

**[13:10](https://www.youtube.com/watch?v=VrpEyglYgeU&t=790s)** This is be aware and let's start controlling it. And so what we, um, have seen be super effective is to have an active process, to have an active discipline again around code maintenance and thinking about how you do verified code maintenance.

**[13:29](https://www.youtube.com/watch?v=VrpEyglYgeU&t=809s)** Um, I won't walk through every step of this, but a- the agents, whether that is a, uh, set of remediation agents, whether it's a strong discipline around verification, does keep your code base clean.

**[13:42](https://www.youtube.com/watch?v=VrpEyglYgeU&t=822s)** And a lot of people have asked me, "All right, but do agents care about clean code?" Hu- human developers care, care about clean code. Do agents care about clean code?

**[13:51](https://www.youtube.com/watch?v=VrpEyglYgeU&t=831s)** And what we find, again, is they absolutely do because the agents have to understand the code base if they're going to operate on it. So this is a one-shot view.

**[14:01](https://www.youtube.com/watch?v=VrpEyglYgeU&t=841s)** Um, we think this is something that compounds, but if you just do the exact same agentic tasks on a typical code base and then one that has been cleaned, you see a material reduction in the amount of tokens, reasoning energy, et cetera, needed for those cleaner, uh, code bases versus the typical code bases, right?

**[14:21](https://www.youtube.com/watch?v=VrpEyglYgeU&t=861s)** If you make the life of the, of the agent easier, if you maintain your code base, then you'll actually see compounding effects. Now, the important thing in our mind is to construct the system.

**[14:33](https://www.youtube.com/watch?v=VrpEyglYgeU&t=873s)** This is how I started, is saying, you know, I'm sure all of us do code reviews. You may use static analysis tools. You may use AI code, uh, review tools, a whole range of things, and we believe that you have to put this in a system.

**[14:46](https://www.youtube.com/watch?v=VrpEyglYgeU&t=886s)** And again, uh, we're happy to, in our booth downstairs, talk through what this looks like. But we really believe that the construction of the software development life cycle in an AI world, um, needs to embed this notion of guide, verify, and solve inside of it.

**[15:03](https://www.youtube.com/watch?v=VrpEyglYgeU&t=903s)** And you need to do it in three loops, and you need to think about these three loops. There's the agentic loop, which I think is the key buzzword of the conference, um, now, but how do you provide the agents as it's generating the code, as it's doing the work with the context and constraints,

**[15:20](https://www.youtube.com/watch?v=VrpEyglYgeU&t=920s)** with the in-loop verification so that the agent is getting verification as it's working, and how do you fix problems? That's, that's the blue loop here. What we, what we talk about is the inner loop verification piece.

**[15:32](https://www.youtube.com/watch?v=VrpEyglYgeU&t=932s)** There's a second, which is your continuous improvement process, and how do you really combine the power of algorithmic and agentic to generate your p- your pull request, review the code, and by the way, the velocity of this has to go up massively.

**[15:49](https://www.youtube.com/watch?v=VrpEyglYgeU&t=949s)** So to review the code using agents and to do this multilayered verification, and then you have your evals, and I think the opening speaker talked about how evals may be the buzzword of the, um, conference.

**[16:01](https://www.youtube.com/watch?v=VrpEyglYgeU&t=961s)** But you have your evals, and you have your quality gates to check are you actually passing. So you have your con- your code maintenance loop, agentic loop, CI verification loop, and deliberate design of these loops with verification at the center is a compounding system.

**[16:20](https://www.youtube.com/watch?v=VrpEyglYgeU&t=980s)** It's a system that reinforces itself, and it reinforces itself in the positive, and it reinforces itself in the negative. And we've seen customers who, uh, have kind of neglected, as they've rolled out AI coding tools, they've neglected verification.

**[16:35](https://www.youtube.com/watch?v=VrpEyglYgeU&t=995s)** They've neglected this idea of code quality, of code, um, maintenance, things like that, and you get into a downward spiral pretty quickly. This is what the Carnegie Mellon, uh, case study, uh, or, uh, study actually shows is that you actually have all the benefits start to dissipate.

**[16:53](https://www.youtube.com/watch?v=VrpEyglYgeU&t=1013s)** Or you can get into this self-reinforcing loop, and one of the tests we did with one of the large banks who are using some of the cutting-edge, the folks who are all around here today, um, cutting-edge a- agentic coding tools, they can get a ninety-two percent reduction in issues if you actually take this guide, verify, solve approach

**[17:13](https://www.youtube.com/watch?v=VrpEyglYgeU&t=1033s)** inside of those agentic loops. If, again, this compounds. It's not that each loop is ninety-two percent better. It's that as you go through solving the problem over minutes and hours, that you actually see a compounding benefit.

**[17:29](https://www.youtube.com/watch?v=VrpEyglYgeU&t=1049s)** So that is, uh, essentially how we see the benefit here. The... How we see the controlled, um, value-creating use of AI in enterprise settings. And when I say enterprises, people with existing code bases, people with, with, you know, millions of lines of code already.

**[17:49](https://www.youtube.com/watch?v=VrpEyglYgeU&t=1069s)** There's the agentic loop. There's the CI verification loop. There's the code maintenance loop. I am required by my marketing team to put up a version of this that has our products on here, so these are our products, and you can come and see us later.

**[18:02](https://www.youtube.com/watch?v=VrpEyglYgeU&t=1082s)** But the most important thing is really to say

**[18:06](https://www.youtube.com/watch?v=VrpEyglYgeU&t=1086s)** our recommendation is this agent, the ACDC, Agent Centric Development Cycle. The core part is deliberate verification built into the system. So if you'd like to learn more, um, we have a booth.

**[18:17](https://www.youtube.com/watch?v=VrpEyglYgeU&t=1097s)** It's the big red booth downstairs. We'd love to talk more. We have some d- double-click sessions coming up, so please do, uh, join those. And, uh, have a great conference.

**[18:26](https://www.youtube.com/watch?v=VrpEyglYgeU&t=1106s)** Thank you all. [audience applauding] [upbeat music]
