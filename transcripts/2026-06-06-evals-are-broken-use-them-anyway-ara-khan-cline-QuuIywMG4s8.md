---
title: "Evals Are Broken, Use Them Anyway — Ara Khan, Cline"
video_id: "QuuIywMG4s8"
url: "https://www.youtube.com/watch?v=QuuIywMG4s8"
upload_date: "2026-06-06"
date_precision: "exact"
duration: "19:04"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4051
---

# Evals Are Broken, Use Them Anyway — Ara Khan, Cline

[Watch on YouTube](https://www.youtube.com/watch?v=QuuIywMG4s8) · uploaded 2026-06-06 · 19:04 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/QuuIywMG4s8-evals-are-broken-use-them-anyway))

## Transcript

**[00:00](https://www.youtube.com/watch?v=QuuIywMG4s8&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=QuuIywMG4s8&t=15s)** All right. Um, first of all, thank you so much for, for coming. I'm actually rather surprised. Um, a lot of times, like, you're, you're working on this stuff and you're, like, cooped up in a room, and you're like, "No one cares."

**[00:27](https://www.youtube.com/watch?v=QuuIywMG4s8&t=27s)** And then it's like so many people showed up, so I suppose someone cares. Um, so anyway, so the, the title of my talk today is Evals are Broken and You Should Use Them Anyway.

**[00:37](https://www.youtube.com/watch?v=QuuIywMG4s8&t=37s)** And a lot of this talk is just, like, a straight-up critique of, like, the way we do evals these days. And I kinda wanna help you out. I kinda wanna give you a way out of this.

**[00:46](https://www.youtube.com/watch?v=QuuIywMG4s8&t=46s)** It's like you have this, like, interesting technology and you can use it, but there's, like, so many ways to, like, mess it up. So I'm gonna help you out.

**[00:53](https://www.youtube.com/watch?v=QuuIywMG4s8&t=53s)** So my first claim is that people are wrong about evals. Actually, let me, uh, let me correct myself. Most people are wrong about evals. And I want you to be right about evals.

**[01:06](https://www.youtube.com/watch?v=QuuIywMG4s8&t=66s)** I want you to, I want you to use them. I want you to, like, I want you to be able to build with them, interpret them, use evals in your own agentic flows.

**[01:14](https://www.youtube.com/watch?v=QuuIywMG4s8&t=74s)** Um, leverage them in any way sense that you can. Um, so that's, that's, that's basically the point of the conversation. So to be right, to be right about something that has, like, a lot of nuances that can go in, like, many different directions, the fundamental question is, like, how are people wrong about that thing?

**[01:32](https://www.youtube.com/watch?v=QuuIywMG4s8&t=92s)** Right? So there's basically two camps of people who are wrong about things, right? So there's two camps of wrong on eval. The first camp is a camp of objective metrics.

**[01:42](https://www.youtube.com/watch?v=QuuIywMG4s8&t=102s)** So the objective metrics camp is this: like, there are people who would, like, look at a list, this dashboard, right? And they will interpret this as something akin to, like, like it means something, as in, like, GPT-5.4 is effectively the same as, like, Gemini 3.1 Pro Preview.

**[02:01](https://www.youtube.com/watch?v=QuuIywMG4s8&t=121s)** Believe me, they're not the same. Uh, there's a lot of these models which will, like, show up, like, s- with similar numbers and these numbers at a certain point it's like, this is...

**[02:09](https://www.youtube.com/watch?v=QuuIywMG4s8&t=129s)** the whole thing is a hoax. Like, you, you won't believe it at all. So there was this tweet that came out, like, just this morning, and it was a critique of Meta, where Meta came out and it was just, like, classic benchmark maxing.

**[02:20](https://www.youtube.com/watch?v=QuuIywMG4s8&t=140s)** Just like, "We're doing best on the benchmark. Everything's great." And I, I assure you, if you try a lot of these models, like, it just, just wo-won't hold the, hold the test of, like, actual real world evidence.

**[02:32](https://www.youtube.com/watch?v=QuuIywMG4s8&t=152s)** The other one, the other camp, the other way where people are wrong is that they go too far the other way. So this is basically, like, the taste camp.

**[02:39](https://www.youtube.com/watch?v=QuuIywMG4s8&t=159s)** Um, so people in the taste camp are kind of like this. They just, like, they're, they're an archetype. They're... They just... They think that it's like, it's... everything's about, like, vibes and everything's about, like, you know.

**[02:54](https://www.youtube.com/watch?v=QuuIywMG4s8&t=174s)** Like, it's like if you ask them, like, "Why do you like Opus?" And they'll say things like, "I like talking to her." Like, they'll, they'll, like, anthropomorphize it. And, um, that's also not right either, right?

**[03:03](https://www.youtube.com/watch?v=QuuIywMG4s8&t=183s)** So I think the truth is somewhere in the middle, that the evals are not the end all be all. They're also not completely useless. There are right ways to use them.

**[03:09](https://www.youtube.com/watch?v=QuuIywMG4s8&t=189s)** There are wrong ways to use them. Um, so in order to do that, I'll give you, like, three stages that will help you, like, uh, use them really well.

**[03:16](https://www.youtube.com/watch?v=QuuIywMG4s8&t=196s)** So the first stage is, like, you can, like, leverage evals from other people. The second stage is to, like, use evals to improve your own agents. And then the third stage is, like, build, actually build your own eval for specific use cases.

**[03:28](https://www.youtube.com/watch?v=QuuIywMG4s8&t=208s)** In the interest of time, I could personally talk about evals for hours, but, like, I can only talk about level one and two, and I think those would be most helpful for most people in the audience.

**[03:37](https://www.youtube.com/watch?v=QuuIywMG4s8&t=217s)** Um, so I'm gonna give you, like, a few heuristics, uh, to interpret eval. So the first heuristic is that whenever a model lab comes out with, like, a number, just don't believe them.

**[03:46](https://www.youtube.com/watch?v=QuuIywMG4s8&t=226s)** Just don't. Just, like, these are approximations. Coming back to the tweet, like, just, like, just don't believe the model lab eval numbers. Like, they're somewhat of an approximation. Sometimes they're good, sometimes they're not.

**[03:56](https://www.youtube.com/watch?v=QuuIywMG4s8&t=236s)** Um, there was this tweet that's, like, a pretty cool one where, um, they couldn't say it, that, like, a lot of, like, AI researchers and engineers routinely dismiss evals.

**[04:06](https://www.youtube.com/watch?v=QuuIywMG4s8&t=246s)** They don't really, um, they don't really think of it as, like, something that's, like, the numbers to be taken that seriously. And it, uh, some- to some extent it's a matter of, like, actual trying and preferences, and I think, I think that is, like, somewhat more accurate.

**[04:19](https://www.youtube.com/watch?v=QuuIywMG4s8&t=259s)** Um, wait a second. Yeah. So the second heuristic is that, like, um, you wanna stay current, but you don't wanna be the earliest adopter. And why am I saying this?

**[04:29](https://www.youtube.com/watch?v=QuuIywMG4s8&t=269s)** So this is, like, a Epoch index, um, is basically like the aggregate, uh, score of, like, different models on, like, evals. And if you notice, like, in the last, like, two years, every single couple months, like, the frontier lab, the frontier model is changing, and it's changing so fast.

**[04:48](https://www.youtube.com/watch?v=QuuIywMG4s8&t=288s)** Like, it's just, like, it's so hard to keep up with this stuff. And I've worked for... I, I've worked on this. I've been doing this for a living for years at this point, and I, I...

**[04:55](https://www.youtube.com/watch?v=QuuIywMG4s8&t=295s)** even, even me, I have, like, preferences changing so fast. So, like, I think that, like, when, when you're, when you're working through these things, like, the way I would recommend is that, like, let the thing come out first.

**[05:05](https://www.youtube.com/watch?v=QuuIywMG4s8&t=305s)** Let things set, set on fire for, like, a couple weeks and then if the, if the thing still stands the test of time, I think at that point you should, like, do your model switch and, like, uh, try something rather than, like, always trying to be on the cutting edge.

**[05:16](https://www.youtube.com/watch?v=QuuIywMG4s8&t=316s)** Like, the, the people who have to always try the new model and try the new things, like, don't be me, but, like, I do this for a living and y-you don't have to.

**[05:24](https://www.youtube.com/watch?v=QuuIywMG4s8&t=324s)** Um, the third, the third heuristic for evals is that, like, you need to look for very, very new and very precise evals. And the reason this is necessary is that, like, a lot of evals are, like, at this point that have become, like, standardized, they're actually kind of old.

**[05:38](https://www.youtube.com/watch?v=QuuIywMG4s8&t=338s)** Like, they're, they're not useful for you. So, like, this is a, this is a blog post from OpenAI where they straight up said SWE-bench Verified no longer measures frontier coding capabilities.

**[05:48](https://www.youtube.com/watch?v=QuuIywMG4s8&t=348s)** Um, and I think, like, to a lot of people in the AI research community that was, like, very obvious. It was very obvious that SWE-bench doesn't measure frontier co- coding capabilities because it had, like...

**[06:00](https://www.youtube.com/watch?v=QuuIywMG4s8&t=360s)** it would have tr- problems like solve the Fibonacci sequence. It would have problems like, you know, do a matrix multiplication or something, and it's just, like, it doesn't apply to, like, real world software engineering.

**[06:10](https://www.youtube.com/watch?v=QuuIywMG4s8&t=370s)** So you wanna have something that's like very new, but also like actually legit. Uh, and it takes some discernment to figure that out. So that's like the first part, but the second part is like, okay, now that we know that like, okay, that we have a few heuristics of like how to like use evals, like how do

**[06:24](https://www.youtube.com/watch?v=QuuIywMG4s8&t=384s)** we use evals to improve your agent, uh, upon them? And I think this is the part where I kind of lean into like the, the core philosophy of this conversation where like you wanna think of evals as like an engineering problem, but also as a philosophy problem, right?

**[06:38](https://www.youtube.com/watch?v=QuuIywMG4s8&t=398s)** So the engineering problem is obviously hard, but the philosophy problem is also very hard. Uh, the philosophy problem is that you, you wanna, you wanna ... You have a problem, and you can't exactly approximate the, the search space of like where, where the problem could go, where the problems could fail.

**[06:56](https://www.youtube.com/watch?v=QuuIywMG4s8&t=416s)** Um, it's, it's sort of somewhat easier-ish to do it for coding problems, but even then, coding problems have like an infinite search space. They can go in any direction.

**[07:05](https://www.youtube.com/watch?v=QuuIywMG4s8&t=425s)** So you wanna, you wanna build evals that like are somewhat more approximate representation of the actual thing that you're dealing with. And, uh, for us, like to give some context in Cline's journey.

**[07:16](https://www.youtube.com/watch?v=QuuIywMG4s8&t=436s)** So I work at Cline. Cline is an open source coding, uh, agent company. We have a, we, we have a very interesting, uh, product. I encourage you to try it out.

**[07:23](https://www.youtube.com/watch?v=QuuIywMG4s8&t=443s)** So in Cline's journey, one of the things that we dealt with is like in the last year, o- one of the things we found is that like there were like a few evals available.

**[07:30](https://www.youtube.com/watch?v=QuuIywMG4s8&t=450s)** At the time, it was like we were very rudimentary. Every, every other company was very rudimentary as well. And our thinking was like, okay, like if, if there's like, if there's like so few, uh, standardized evals available, and also they're not a factor, like they really are not measuring what it is that you're trying to do in

**[07:49](https://www.youtube.com/watch?v=QuuIywMG4s8&t=469s)** your day-to-day programming job, like what do you do? So our stance was, and this was the stance of the Codex team and a lot of other teams that we've talked to, uh, vibes.

**[07:58](https://www.youtube.com/watch?v=QuuIywMG4s8&t=478s)** Vibes was our stand, just like this, this eval, just completely ignore them. They're completely unnecessary. You're probably, probably wasting your time, and it's just like I don't know who, who will be appeased by them.

**[08:08](https://www.youtube.com/watch?v=QuuIywMG4s8&t=488s)** And then last year, we, we, um, we came to this idea that like, okay, like listen, um, I think, I think, I think we, we gotta up the ante, and we gotta like, we gotta have some measure.

**[08:18](https://www.youtube.com/watch?v=QuuIywMG4s8&t=498s)** We gotta try evals, and if no one else is doing it, we'll do it ourselves. We'll build actual evals from scratch, um, that would like actually test real-world programming problems, uh, of users.

**[08:29](https://www.youtube.com/watch?v=QuuIywMG4s8&t=509s)** So we got like, uh, we went through a lot of like our massive datasets of like people who had opted in to share their coding usage of Cline with us, and we offered them money, and we, we got a lot of this dataset of like, okay, this is what the problems that people are actually doing.

**[08:43](https://www.youtube.com/watch?v=QuuIywMG4s8&t=523s)** Then spent a lot of time parsing through that, figured out like an actual dataset, like these are the problems that people are solving, and then just like completely cleaning it all up, like doing a lot of like really hard manual labor.

**[08:55](https://www.youtube.com/watch?v=QuuIywMG4s8&t=535s)** We're trying to make like very decent problems that can be solved with, say, uh, Cline or any other coding agent. Um, the hardest part for us when we were building, uh, evals is that like if you're building eval for anything that's like rudimentary, like if you're, if you're building eval for, say, an LLM model, you have a

**[09:13](https://www.youtube.com/watch?v=QuuIywMG4s8&t=553s)** very simple like one-shot use case of like how many toes does a cat have? And then the LLM can just be like, "I don't know, 11 or whatever." I don't, I don't know how many toes a cat has.

**[09:23](https://www.youtube.com/watch?v=QuuIywMG4s8&t=563s)** But, um, a single-turn eval is very easy to do because it has like a binary answer, and it has just like a very limited search space of what the answer could be.

**[09:32](https://www.youtube.com/watch?v=QuuIywMG4s8&t=572s)** But when you're working with an agent, that can't be the case. When you're working with an agent, you can give an agent a problem like, "Hey, uh, I have this new MCP server.

**[09:40](https://www.youtube.com/watch?v=QuuIywMG4s8&t=580s)** It's probably not working. Like, how do you, how do you, like, make it work for me?" And that's usually how a lot of you guys talk to, uh, Claude Code or whatever agent you're using, and myself as well.

**[09:50](https://www.youtube.com/watch?v=QuuIywMG4s8&t=590s)** So in this, like it's very hard to gauge because like the agent like reads through files, searches through docs, uh, installs environment, sets things up, runs Python scripts, does all of that, and then in the end, like runs some tests and then maybe the whole thing works.

**[10:03](https://www.youtube.com/watch?v=QuuIywMG4s8&t=603s)** Like so we're, we're trying to grade the second thing. We're trying to ge- grade like all these things that will take a lot of time, and then figure out like, oh, did it actually work or did it not?

**[10:11](https://www.youtube.com/watch?v=QuuIywMG4s8&t=611s)** Did it work but like broke other things? Like you... So that's why it was like harder. So in the same time, uh, some very, very awesome, smart, bright people from Stanford University came up with Terminal-Bench, which does the same thing, where they came up with like 89 coding problems, which are, which are just like very approximate,

**[10:30](https://www.youtube.com/watch?v=QuuIywMG4s8&t=630s)** decent representation of like real-world programming problems. So these could be things like, you know, um, race conditions, uh, database issues, um, like, um, uh, other stuff like it's like figure out this infra issue.

**[10:43](https://www.youtube.com/watch?v=QuuIywMG4s8&t=643s)** And I think that that was built, the Terminal-Bench was built to like use with any coding agent CLI, so you can like, you can actually test and run things, um, like, uh, really fast with like, uh, CLI, and then it will take like a couple minutes to run.

**[10:57](https://www.youtube.com/watch?v=QuuIywMG4s8&t=657s)** So some of these tasks would take up to like 30 to 40 minutes. Uh, and that's how you know they're legit because like you, the agent does a lot of things and just like runs in circles and sometimes just goes crazy and, and yeah.

**[11:07](https://www.youtube.com/watch?v=QuuIywMG4s8&t=667s)** Um, so, uh, so we started using that. And the way to use that, like the way to use Terminal-Bench is that like you think of an eval problem as like, uh, an evaluation suite which has a set of problems, and this one has 89 tasks.

**[11:20](https://www.youtube.com/watch?v=QuuIywMG4s8&t=680s)** Some others would have more. And what you wanna do is like you wanna give it an environment. You wanna give it an isolated environment where you just like you...

**[11:29](https://www.youtube.com/watch?v=QuuIywMG4s8&t=689s)** Let's say you have a task like, "Hey, figure out this race condition for me in this repo." And the race condition is that like this thing is not working.

**[11:37](https://www.youtube.com/watch?v=QuuIywMG4s8&t=697s)** So you wanna be able to give the, the eval run an isolated environment like a virtual machine. In that virtual machine, it has the whole setup. It has the repo.

**[11:46](https://www.youtube.com/watch?v=QuuIywMG4s8&t=706s)** It has everything. And then you install whatever agent you have, in our case, Cline, Claude Code, Codex, whatever you wanna use, you can do that. Um, to do that, it's, it's not that it's like hard, but it is also not trivial.

**[11:59](https://www.youtube.com/watch?v=QuuIywMG4s8&t=719s)** And Harbor is another software that came from Laude Institute, um, where they made this thing where, let's say we have 89 tasks. One way to do evals is that run like each of these tasks in sequence, and then like do all the setup.

**[12:10](https://www.youtube.com/watch?v=QuuIywMG4s8&t=730s)** Another way to do is like have a very standardized configuration defined in infrastructure where each of these eighty-nine tasks have like the proper Linux machine, uh, the proper RAM/CPU usage.

**[12:22](https://www.youtube.com/watch?v=QuuIywMG4s8&t=742s)** Um, and then like being able to like isolate those environments and then run those eighty-nine tasks in parallel on infrastructure. So you could use a couple different things for the infrastructure here.

**[12:31](https://www.youtube.com/watch?v=QuuIywMG4s8&t=751s)** Uh, you could use Daytona, you could run it on your Docker Machine if you have like very powerful machines. I'm sure if you can handle those-- that much compute, sure, but I wouldn't.

**[12:40](https://www.youtube.com/watch?v=QuuIywMG4s8&t=760s)** Uh, we use Modal. Um, Modal, we're very thankful to Modal. They've helped us a lot, um, so shout out to them. And uh, yeah, so in this case like Harbor basically lets you split up like the eighty-nine tasks, and then they all run in parallel.

**[12:52](https://www.youtube.com/watch?v=QuuIywMG4s8&t=772s)** So that way your limit, the limiting factor is basically the slowest task.

**[12:58](https://www.youtube.com/watch?v=QuuIywMG4s8&t=778s)** Um, yeah. So, um, yeah, so the slowest task is the limiting factor. So the process is this: you, you, you get a score, you first do a run, uh, on the eighty-nine task.

**[13:09](https://www.youtube.com/watch?v=QuuIywMG4s8&t=789s)** You get a score. You evaluate all the failures. So let's say you get like, say fifty failures, right, out of the eighty-nine tasks. What you wanna be able to do is you wanna portfolio allocate those failures.

**[13:21](https://www.youtube.com/watch?v=QuuIywMG4s8&t=801s)** So you wanna say, uh, you wanna run like a- another agent which goes through the traces of all the failures. So the trace would be like this massive file which has like every single LM call that the, that the e- that the agent did, and then be like, "Okay, this one, this specific problem failed because it didn't

**[13:37](https://www.youtube.com/watch?v=QuuIywMG4s8&t=817s)** run tests. This failed because the read file tool was broken." And once you portfolio allocate those failures, you figure out, "Okay, these are the small levers that I can pull.

**[13:46](https://www.youtube.com/watch?v=QuuIywMG4s8&t=826s)** If I pull those le- levers, like I can make like massive improvements to my AI agent." So what you're testing is like you're basically testing like, um, three things.

**[13:56](https://www.youtube.com/watch?v=QuuIywMG4s8&t=836s)** You are testing the model itself. Um, like if you have a very decent model, like somehow like you could have a horrible harness, you could have a horrible agent, but like the model just like overshoots so hard that just like you, you, you know, you, you get a great score.

**[14:09](https://www.youtube.com/watch?v=QuuIywMG4s8&t=849s)** You're testing the harness, you're testing your coding harness, so like you, you're testing, say, if you're using Claude Code, Codex. So sometimes you'll find ... I'm sure, I guarantee you, some of you have noticed that like, let's say Anthropic's models could potentially work with the Cursor, could potentially work with Droid, could work with other coding agents, but

**[14:26](https://www.youtube.com/watch?v=QuuIywMG4s8&t=866s)** for some reason it just seems to work so much better- Yeah ... with Claude Code, right? And I think that, that that is like the testing the harness, that like is the harness actually really leveraging the best, uh, best of the model.

**[14:38](https://www.youtube.com/watch?v=QuuIywMG4s8&t=878s)** And the third problem, whether a problem is sane. If you're solving stupid problems, it doesn't matter if you score 100% all the time. So you really gotta make sure that like, um, um, the, the problems are sane, which, um, the Laude Institute has done a pretty great job of.

**[14:51](https://www.youtube.com/watch?v=QuuIywMG4s8&t=891s)** So for us, it was a case like this. Like, um, we, we basically like, um, had like this original score which was like much lower, like 43%. Uh, we made changes to like CPU, we made changes to memory in front of the containers.

**[15:04](https://www.youtube.com/watch?v=QuuIywMG4s8&t=904s)** Uh, we raised timeouts. We improved the thinking behavior. Sometimes we would ask the model to think more. Sometimes th- asking model to think more actually interferes with the quality of the response because it goes in like, it gets like a stroke, and it just like goes in like circles. [laughs]

**[15:16](https://www.youtube.com/watch?v=QuuIywMG4s8&t=916s)** And it's like it'll just like, "I am a model. I am a model." It would just like keep doing it for like, uh, like, uh, 2,000 tokens. So yeah, so like you, you gotta think through all of that.

**[15:26](https://www.youtube.com/watch?v=QuuIywMG4s8&t=926s)** And uh, yeah, so for us, like we have like a huge, um, like internal benchmark for all kinds of models, open source models. So like we just like, uh, keep like a list of like trying different versions and stuff.

**[15:38](https://www.youtube.com/watch?v=QuuIywMG4s8&t=938s)** Um, we encourage other people to try that as well if you, um... Pretty helpful. So whenever, whenever you get like zones improvements, you get like basically three zones of improvements when you get an original score.

**[15:48](https://www.youtube.com/watch?v=QuuIywMG4s8&t=948s)** The first one is the obvious flaws. Like sometimes your harness really has like very obvious flaws of like there's this bug that ca- straight up crashes the harness. Um, and those obvious bugs you gotta fix, right?

**[15:59](https://www.youtube.com/watch?v=QuuIywMG4s8&t=959s)** Sometimes you are not, like you're getting rate limited or whatever. Fix those, that's fine. I think the zone two is the most critical one where you actually do nuanced improvements.

**[16:07](https://www.youtube.com/watch?v=QuuIywMG4s8&t=967s)** And these nuanced improvements are things like there are certain prompt engineering techniques that apply to Anthropic model families that just straight up would not apply to Codex model family, that would be very different from Gemini model family.

**[16:20](https://www.youtube.com/watch?v=QuuIywMG4s8&t=980s)** And those are the nuance of like, "Why is it that this is a model that's so good, that so many people are saying it's so good, but for some reason it just isn't working for me?"

**[16:29](https://www.youtube.com/watch?v=QuuIywMG4s8&t=989s)** I think those, that's, that i- is the essence of like working with agents and hill climbing. That like you figure out those nuanced improvements of like tweaking your prompt, making it larger, making it smaller.

**[16:39](https://www.youtube.com/watch?v=QuuIywMG4s8&t=999s)** Uh, and then zone three is the danger zone where it's like you're straight up overfitting. So you're overfitting in the sense that like you're just straight up cheating to get the highest score, and then you can like make a tweet about it.

**[16:47](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1007s)** Don't, don't ... like a lot of people have done it. Don't do it. Like I wouldn't do it. I mean, never mind. Anyway, so yeah. So anyway, so this was like, this was like basically the rough outline.

**[16:58](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1018s)** So the final, uh, the final wording for me would be like basically i- regardless of the kind of problem that you have, I want you to like find a benchmark and like, like build the eval and just like hill climb on it.

**[17:09](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1029s)** So hill climbing means that like you get a score, and then you improve the score of your harness on the eval. And you have to do both. Like you can't just like have like a good number and be happy with it.

**[17:19](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1039s)** Like you, you, you gotta both have the vibe check of like does it actually feel good to use this product and this model, and at the same time you also have like a very, very, very decent, uh, score hopefully.

**[17:30](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1050s)** Um, if a new thing comes out you, you, you do your absolute best to like give it the right judgment. Uh, for us, like one of the things that we learned was that like we were very decent on Anthropic model families, not so much on, say, Gemini model family, not so much on, say, uh, Q-mini model family,

**[17:45](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1065s)** which again are very decent models. Um, so when we, when we started hill climbing, we learned that like, oh, if we support these models, we have this like entire swaths of people who love these models, and they can start using us.

**[17:57](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1077s)** And I think that in some reflection of that would also apply with you. Um, so my final, my final note to you guys is that like, you know, I've, I've done some hot takes or whatever, and if you work for, for some of the companies that I've said not so nice things about, I still love you and

**[18:10](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1090s)** everything. And uh, it was, it was, um ... I work at Cline, so if you find these problems fascinating, if you wanna learn more about these, like, uh, this my Twitter.

**[18:18](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1098s)** So like you can feel free to reach out to me, DM me about like if you wanna work on problems like these, like by all means, like I can put a word for you.

**[18:25](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1105s)** If you wanna learn more about evals, if you wanna learn like how do like ... I have a problem that's like completely orthogonal to everything you're defining for coding agents, like how do we work on that?

**[18:36](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1116s)** Uh, so feel free to reach out to me and I'll, I'll respond to you. And, um, once again, it's very, very kind of you to give me your time.

**[18:42](https://www.youtube.com/watch?v=QuuIywMG4s8&t=1122s)** Thank you so much. [audience applauding] [upbeat music]
