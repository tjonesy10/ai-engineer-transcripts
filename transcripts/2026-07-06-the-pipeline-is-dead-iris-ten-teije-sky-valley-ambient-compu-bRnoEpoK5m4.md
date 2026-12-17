---
title: "The Pipeline Is Dead - Iris ten Teije, Sky Valley Ambient Computing"
video_id: "bRnoEpoK5m4"
url: "https://www.youtube.com/watch?v=bRnoEpoK5m4"
upload_date: "2026-07-06"
date_precision: "exact"
duration: "19:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2804
---

# The Pipeline Is Dead - Iris ten Teije, Sky Valley Ambient Computing

[Watch on YouTube](https://www.youtube.com/watch?v=bRnoEpoK5m4) · uploaded 2026-07-06 · 19:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/bRnoEpoK5m4-pipeline-is-dead))

## Transcript

**[00:00](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=0s)** As we're online today, you can't raise your hands, but show us a nod on your screen. How many of you have spent a significant part of your career making mo-- making software move from one computer to another?

**[00:12](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=12s)** CI pipelines, package re- registries, container images, app store reviews. That entire stack exists to solve exactly one problem. Get a frozen artifact, that code from the machine where it was built to the machine where it runs safely, reproducibly, once.

**[00:34](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=34s)** And here's what I think everyone is missing. That entire stack is built around one idea that it's so old-- that is so old that we stopped seeing it as a choice.

**[00:43](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=43s)** One version of your software for everyone. We've shipped it that way for so long that almost nobody asks why anymore. I'm Iris. I'm one of the co-founders of Differ.

**[00:55](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=55s)** My co-founder, Noam, was the first engineer at JFrog. He helped build the pipeline that I'm about to tell you is dying. I came at it from the other end.

**[01:04](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=64s)** I spent a decade in Fintech. I was early at a digital bank that we scaled and exited, shipping software in the environments least willing to tolerate what I'm about to propose.

**[01:15](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=75s)** So I totally get any reservations, and I've had them myself as well.

**[01:21](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=81s)** However, I'm telling you, it's coming anyway, and that's not a warning. It's the best thing that's happened to software in a long time.

**[01:30](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=90s)** Every piece of distribution infrastructure that you've touched encodes the same assumption.

**[01:36](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=96s)** Software is produced in one place, it runs in another, and the thing in the middle, the artifact, is frozen.

**[01:45](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=105s)** And that assumption was correct. For decades, it was just true.

**[01:50](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=110s)** Why? Because producing a correct change was expensive. It took skilled humans hours or days, so you did it rarely. It was a central event. You verified it and froze it,

**[02:03](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=123s)** and you shipped that frozen thing to everyone.

**[02:06](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=126s)** So the one-way pipeline isn't arbitrary. It's the direct consequence of production of software being expensive and risky.

**[02:15](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=135s)** And of course, the frozen artifact has some advantages. You get reproce-- re- reproducibility, reviewability, rollback,

**[02:25](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=145s)** and every guarantee that we lean on in production flows from one fact. There is one artifact, and it doesn't change after we ship it.

**[02:34](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=154s)** That's the deal. One version for everyone, frozen.

**[02:39](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=159s)** We got reliability, but the price was that the software couldn't really be for anyone in particular, and nobody ever made that decision. There was never a meeting where someone put one version for everyone versus a version for each person and picked the first one.

**[02:59](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=179s)** And it wasn't because the second option, if w-- a version for each person, was worse. It just wasn't an option. Giving two users different software meant forking the code base and hand-maintaining both.

**[03:12](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=192s)** A version per user at any real scale wasn't really a viable option, and one version for everyone never had to win an argument. It was just how it was.

**[03:23](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=203s)** It was the only shape software could take. And we started treating it as a fact about software, like gravity, like something that, that is just true. But it was never really a fact about software.

**[03:34](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=214s)** It was a fact about cost and budget and the economics, and that cost just changed. Now, you might, you, you might expect me to go into AI can code, but everyone has already said it.

**[03:45](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=225s)** Uh, and that's table stakes, and to me, that's not really the interesting part. The interesting part is where and how cheap the cost of producing a correct and scoped change is collapsing towards zero.

**[03:59](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=239s)** And just as importantly, the production of the software no longer has to happen in one place up front before anyone runs it. Part of it can be run on a server, part of it on a client, part in the user's live session.

**[04:16](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=256s)** And as each step stops being a decision you freeze at build time and, and now starts becoming more of a real-time one, that also means that each p- each, each p- piece can be placed wherever it makes most sense, including right in front of the user in their context.

**[04:35](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=275s)** And so this whole one-way pipeline existed because making software was the expensive, central, and rare event, and running it was cheap.

**[04:45](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=285s)** So you separated development from distribution. But now, as making a change becomes as cheap as running one, and it can happen in the same place as, um, as where you run it, the reason to separate them is dissolving.

**[05:00](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=300s)** So far, I've talked about the supply side. Producing code has become cheap, easy. We can now make a change on a per-user basis. But I also want to address the demand side.

**[05:14](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=314s)** People have always wanted software that fits them, and we have decades of proof for that.

**[05:21](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=321s)** It just wasn't really possible for most types of software because of cost.

**[05:26](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=326s)** To start with one example, the forward-deployed engineer. Enterprise software has always had a line item called professional services, and a whole industry exists around that.

**[05:38](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=338s)** If you're a big client of a company like Salesforce, you probably have consultants that are helping you implement custom setups, configurations. You have an engineer living in your Slack channel, and it's not that smaller customers

**[05:57](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=357s)** can't benefit from this type of customization. It just didn't make sense financially until today. To give another example that might resonate with you as engineers, think about your dotfiles, your editor config, key bindings.

**[06:15](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=375s)** You rebuild every tool you touch into your tool by hand on every machine. It's another example of a demand for personalized software.

**[06:26](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=386s)** And lastly, Excel, the most successful business software ever created. And Excel isn't really a static program.

**[06:38](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=398s)** It's millions of people that all built their own programs on top of it.

**[06:44](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=404s)** So as it's clear, give people the power to make software, to, to make their software theirs, and they take it. Seen on the social feed that per user wins on-- wins from one size fits all on every metric that mattered.

**[06:58](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=418s)** This is more of an example of content versus software. But now that we have, uh, better coding again-- Now that we have coding agents and better coding agents, we can move this also to the software layer.

**[07:09](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=429s)** So my point is none of this is really new demand. We've seen it for decades. There have been predecessors like feature flags, segmentation, A/B testing. There's an enormous industry around, uh, a-a-around this, and we've been trying to make software diverge for many years, but

**[07:31](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=451s)** we got forced into a specific shape, that of creating buckets and segments that you declare in advance.

**[07:39](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=459s)** And now, for the first time, we can make software truly adaptive. So to get back to the title of this talk, when the agent is the runtime,

**[07:50](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=470s)** when the thing that runs your software can also modify it, development and distribution stop being two phases. The boundary blurs, and it's gone.

**[08:02](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=482s)** And con-- the shape that we bet on at Differ is that instead of one code base gated by flags and shipped to everyone, you deploy one canonical stem, and every user runs their own divergence of it.

**[08:16](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=496s)** Same origin, but individually adapted live. It's going from the least worst version for everyone to the best version for anyone.

**[08:31](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=511s)** Now, if you're an infrastructure person, you might be a little worried. Your stomach might be turning because I have just deleted the frozen artifact, and the frozen artifact was what was holding up the entire, the, the, the entire building.

**[08:45](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=525s)** And I do-- we do get these objections, for example, from a call that I had with a CTO recently who is right to be skeptical. What he said roughly was, "I can already barely reason about one AI-generated code base, and you want me to run millions of these?

**[09:02](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=542s)** You're not describing a capability. You're describing my worst problem multiplied." And if that's your reaction, that's not surprising. It's the right instinct, but perhaps aimed at the wrong target.

**[09:13](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=553s)** Here's the distinction that we make. The brittleness that you are picturing is a specific type of failure mode. It's an unmanaged divergence inside a single artifact. Thousand-line files, everything can touch everything else, no boundaries.

**[09:28](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=568s)** And that's not nec-- no, that's not necessarily brittle because it's AI-generated. It's brittle because there's no structure separating things.

**[09:38](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=578s)** In our ver-- in our vision, uh, we've, we're thinking about per-user divergences and done right, that is the opposite of that. You've got a stem plus divergences. The divergences are bounded, isolated, and individually reversible.

**[09:52](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=592s)** A bad variant can't silently corrupt the stem or reach another user, which means that the blast radius of a change isn't the system, it's one context, and any single divergence can roll back live with no deploy.

**[10:07](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=607s)** So the answer to the previous objection isn't, "Trust us, AI is good at coordination or at coding." The honest answer is you're brittle because there's a tangled artifact with no boundaries.

**[10:22](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=622s)** In our case, we don't ship you a thousand tangled artifacts. We ship one stem and bounded divergences, each isolated, each reversible. The thing that you're afraid of is the thing that this architecture exists to prevent.

**[10:37](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=637s)** And as a developer, you can also set controls and boundaries, what can and cannot be adapted. To give a small example, um, we can, gonna have a scenario where we've got a form, and the form can be adapted in order to improve conversion rate, for example.

**[10:56](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=656s)** However, as a developer, you can always indicate that specific fields can never be dropped or parts of your app, like auth or payments should always be out of, um, uh, uh, should always be off-limits for any sort of adaptation.

**[11:14](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=674s)** To give another example to make adaptive software a bit more concrete,

**[11:20](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=680s)** h- Uh, think of, for example, um, a CRM.

**[11:24](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=684s)** In this case, uh, we've got an investor who's using a CRM, whereas the CRM was mostly built with a salesperson in mind. And as an investor, you might use it slightly differently.

**[11:36](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=696s)** So this investor, she often logs founder intros, and she's always logging who introed her to which deal. So the system observes that and creates a, um, cre-creates a intro path.

**[11:53](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=713s)** The system can also observe that she's always skipping specific fields. She never fills them out. So over time, the system learns and doesn't surface those fields, but instead it surfaces fields that she, that she cares about more.

**[12:10](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=730s)** Another example can be the fact that she is always, um, always checking specific types of deals or founders, and it doesn't exactly follow the prioritization that the system sets by default.

**[12:26](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=746s)** So again, can, can we learn and make that smarter so that the information that the user cares about is surfaced first? Not only can the system observe, the idea is also that the user can proactively request changes, and as long as these changes are within the boundaries that the developer sets, and as long as they are within

**[12:47](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=767s)** the spirit of the software, within the purpose of what the software was originally made for, it can be implemented without having to go back to the developer.

**[12:58](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=778s)** So you can imagine for a, for a horizontal SaaS like a CRM,

**[13:04](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=784s)** you can address a much wider number of customer personas without increasing your R&D spend.

**[13:13](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=793s)** Now, of course, there is... there are many hard parts when it comes to bringing this to life.

**[13:21](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=801s)** And I'm going to discuss a couple of hard challenges and prob-- and problems that we're, uh, that we're working on as we're making adaptive software real at scale. We haven't solved all of them, but we have a v- we have a point of view on each of them, and exa-- it's exactly what we're working on day in,

**[13:38](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=818s)** day out. So what changes when there's no single artifact?

**[13:45](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=825s)** Firstly, the source of truth. So wh-when there's no single artifact, you can wonder, what is the software?

**[13:54](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=834s)** In our case, we consider the software to be the stem plus the, plus all the immutable divergences.

**[14:02](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=842s)** But of course, that creates a lineage problem. What is this user running and why? That now becomes more of a graph query versus a version number.

**[14:14](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=854s)** A bug report describes a program that exists for that specific user. How do you de-debug or inspect that? The answer is, every divergence is immutable, inspectable, attributable. And

**[14:30](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=870s)** we also need to trace any version back to this signal led to this specific recommendation and this exact adaptation.

**[14:40](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=880s)** That's one of the parts that we're working on.

**[14:44](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=884s)** Second is correctness. Like, how do you test that the, um, how do you test that the code change that you've just implemented works, that the UI is correct? And yeah, testing at a much larger scale of users means that you need to reason about the stem and also every possible divergence of it.

**[15:09](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=909s)** And then desirability, because perhaps you made a code change, it's perfectly correct and working,

**[15:18](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=918s)** but you also need to know that whether, whether this was desirable, was it actually a good change? Because anyone can make a code change now, but the hard part is knowing whether you actually found

**[15:32](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=932s)** an improvement, an uplift. And yeah, that, that is something that is extremely important to, to keep track of and to measure and to consider what the goals for the company are.

**[15:45](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=945s)** And this is not going to be the same for every single piece of software. In some cases, it might be retention or less churn or lowering this number of support tickets.

**[15:57](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=957s)** So it's extremely important to keep track of what are, what are the goals that we're chasing of adaptive software, and do the adaptations reach to improve, improve, improve the metrics that matter?

**[16:11](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=971s)** Next is autonomy versus control. And the conservative answer here would be start with just recommendations and don't make any autonomous changes. And that's not a wrong strategy, but in our case, it's not really our vision.

**[16:29](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=989s)** The vision is a system that understands the user well enough to act without asking the developer for permission every time first.

**[16:38](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=998s)** So for us, the challenge isn't building more control, it's winning enough trust that you don't have to. And it's a hard problem, but also, uh, also a very interesting one.

**[16:49](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1009s)** And, you know, how do you make a system good enough, legible enough, reliable enough that humans in a loop choose to step back? And that's certainly what we are building towards.

**[17:06](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1026s)** And lastly, coordination. Everyone on their own version, how do you push new updates? How do, how do changes propagate to, like, a million different versions? And this is one of the challenges that we've been thinking hardest about.

**[17:22](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1042s)** The, uh... and the answer that we keep coming back to is, "Don't merge code, merge intent, merge outcome," which means not everyone has to run the same commit or the ex-exact same piece of code, but everyone converges on the same goal through their own path.

**[17:41](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1061s)** And if it wasn't already clear, the challenges that I just addre-a-addressed are the hard challenges. Generation has become easy, and I would say that's actually the easy eighty percent.

**[17:51](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1071s)** Calling a model to write some code is something that everyone can do. The other part, observability, validation, coordination, that is the entire business.

**[18:06](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1086s)** Anyone can call an LM, but the substrate, the stem plus diver- plus divergences, provenance, validation, that is really the hard part and something that we're working on every single day.

**[18:25](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1105s)** To close off with, when I started out in fintech, a bank with no branches sounded reckless.

**[18:33](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1113s)** A decade later, the, the branch is the weird part.

**[18:38](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1118s)** My co-founder, Noam, used to fight with engineers about why you need builds and CI.

**[18:47](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1127s)** We've seen this, we've seen these shifts before, and adaptive software is the same type of shift.

**[18:54](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1134s)** It doesn't feel obvious until it does. To go back to the start of the talk, the pipeline didn't fail because it didn't work anymore, but the constraint it was built for went away.

**[19:10](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1150s)** The assumption underneath it that software is expensive, so we need to freeze it and ship it once, that assumption stopped being true.

**[19:19](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1159s)** And when making software gets as cheap as running it, the line between distribution and development isn't a line anymore.

**[19:30](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1170s)** We spent twenty years getting good at shipping one version for everyone. The next twenty are about shipping the right version to anyone with the isolation and provenance that makes it safe instead of terrifying.

**[19:43](https://www.youtube.com/watch?v=bRnoEpoK5m4&t=1183s)** I'm Iris, this is Differ, and that's what we're building. Thank you for watching.
