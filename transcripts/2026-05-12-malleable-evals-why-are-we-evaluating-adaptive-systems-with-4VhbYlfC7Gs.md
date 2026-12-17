---
title: "Malleable Evals: Why Are We Evaluating Adaptive Systems with Static Tests? — Vincent Koc, OpenClaw"
video_id: "4VhbYlfC7Gs"
url: "https://www.youtube.com/watch?v=4VhbYlfC7Gs"
upload_date: "2026-05-12"
date_precision: "exact"
duration: "15:05"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3056
---

# Malleable Evals: Why Are We Evaluating Adaptive Systems with Static Tests? — Vincent Koc, OpenClaw

[Watch on YouTube](https://www.youtube.com/watch?v=4VhbYlfC7Gs) · uploaded 2026-05-12 · 15:05 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/4VhbYlfC7Gs-malleable-evals-why-are-we-still-evaluating))

## Transcript

**[00:00](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=0s)** [upbeat music] Cool.

**[00:16](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=16s)** Hey, everyone. Uh, thanks for joining this session. Sorry if my sound's a little croaky. I've done three talks back to back. So one on Wednesday, one yesterday, keynote, and then a workshop style session today.

**[00:29](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=29s)** So I'm Vincent. I'm gonna be talking about malleable evals, um, from static AI measuring, uh, to adaptive systems. Now, let's jump into who I am, what I do. I call myself the friendly cancer.

**[00:43](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=43s)** I use AI, I use technology. I'm always on the edge. Um, for those of you that haven't seen my keynote, I do, um,

**[00:51](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=51s)** yeah, I just live on the edge and, and just do some fun stuff. So this is me using VR goggles in, um, like, back in twenty thirteen when, like, people hadn't even heard of VR.

**[00:59](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=59s)** It came with a warning label, said, "Only use it for five minutes." I used it for three hours, then I vomited for three hours after that. [laughs] So measurement, anything we do in technology, anything on the edge is gonna be janky, it's gonna be weird, and that's kind of fun in my opinion.

**[01:14](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=74s)** Now, whenever we talk about evals to people, and, and a little bit of pretext, like my, my role at, uh, Comet, um, work in evals, I do an eval research.

**[01:24](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=84s)** I work with universities. We benchmark and run evals for large set of companies and organizations, everything from like Uber to Netflix to, to banks even in the UK. Um, but the, the thing that's been going on right now is that, hey, like this kind of joke that like evals is a little bit dead.

**[01:40](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=100s)** Um, and it's a little bit of a joke, but there's a little bit of truth to it as well. And I'm gonna hopefully like kind of walk you through the mindset shift and hopefully explain a little bit less about evals, but like what's actually happening, um, in the sort of agentic AI space, and then how do we

**[01:54](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=114s)** then translate that back to evals. So when we think about like software engineering as a practice, when we're thinking about like how do we measure things, we kind of look at it from the sense that, you know, we're gonna start with like this thing is meant to do something.

**[02:07](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=127s)** Um, so we-we'd start with a set of examples and write some unit tests. Um, we might do like a manual regression suite which is like, hey, when we do A and B, sometimes C happens and C is unfavorable.

**[02:19](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=139s)** Like let's not do that. Let's not make people vomit when they put their VR goggles on. Um, we could do things like CI/CD pipelines to like make sure that like the thing ships out and works the way it's meant to and intended to.

**[02:33](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=153s)** But mostly like we do things in engineering known as chaos engineering and observability. Um, for those of you that are in-unfamiliar with the term chaos engineering, it's basically where you're like doing all kinds of random stuff and just breaking it and just having fun with the technology and just seeing where you can stretch it and where you

**[02:48](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=168s)** can go. Now, when we apply this to AI and data science space as you-- we traditionally know it in the last little while, twenty twenty five included, uh, we do things like static benchmarks.

**[03:00](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=180s)** Like we have these like evaluations. It's like, oh, um, I'll give you an example. It's like my, how, how compliant is my AI in like risk? I'm gonna ask it a bunch of questions and make sure it doesn't talk about, you know, selling me some financial services 'cause that's a big no-no.

**[03:17](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=197s)** Um, we will then handcraft like a set of questions and examples and sit there and like tune this thing up, make sure it's absolutely perfect. Um, before we deploy the, the AI system or the, the models, we'll do some like some sort of offline evaluation where we're just kind of cycling through those tests.

**[03:35](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=215s)** But we're missing that sort of chaos engineering space. We're missing that, you know, like what comes next and how do we mess up with it and how do we know where we can stretch this thing?

**[03:44](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=224s)** And I think that's like a, an honest gap that we see in this space. And that's why we're just so hyper-fixated on benchmarks and evaluations. If you go to any AI conference, uh, in the academic space, all people talk about is like benchmarks.

**[03:56](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=236s)** I created a benchmark for like, um, ad-adding numbers and what LLMs think about it. It's like well great, but like how is this actually helping me? So then you end up with like this huge humongous set of like data sets to try and somewhat explain what is happening with your agent until something goes wrong.

**[04:12](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=252s)** And it's a matter of time before something goes wrong, and it will, and you're kind of back to the drawing board and trying to figure out what's going on.

**[04:21](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=261s)** And the reason for that is that our AI applications are not static, but we're treating them like they're static software. Um, yes, when we ship software we might change unit tests.

**[04:30](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=270s)** They're a little bit quicker to do. But realistically speaking, even software is becoming malleable. Um, so flip to my keynote I gave, uh, yesterday where I'm one of the core contributors of something called OpenClaw.

**[04:42](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=282s)** The harness changes itself. Like the harness will shift. Like you wanna create skills, you wanna do other things, like it will adapt, right? So that adaption that we're seeing inside of things where software is being shipped at lightning speed, how does your benchmarks keep up with that?

**[04:55](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=295s)** Like how does your benchmarks adapt to that space? Um, this is one of many papers that are out there. Um, I don't remember when this one was published, but this concept of like adaptive testing for LLM evals.

**[05:08](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=308s)** This concept is like somewhat revolutionary maybe, but like what happens if our benchmarks would change with our, with our applications? Uh, I didn't write this, but you know, great that someone did.

**[05:18](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=318s)** But it just kind of poses the question that like why are sta-benchmarks static? Like why don't we test in a more sort of adaptive manner? So this could be great.

**[05:26](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=326s)** This is more like selectively testing and just being a bit more smart about how we test. But it's still like, you know, taking us in that journey. I think it's like a mindset shift.

**[05:36](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=336s)** Now rewind to like what we're seeing in the AI space for a minute. Um, we had prompt engineering if we like focused purely on LLM, uh, space. Um, we had this prompt engineering world where it's like, hey, I'm gonna like doom scroll, uh, wordsmith instructions.

**[05:50](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=350s)** I'm gonna just like bash random words into an AI and hope it improves. So if I'm building this like banking app or creative app, I'm like gonna stick all kinds of random words and see what comes out the other end and makes it creative.

**[06:02](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=362s)** It's a little bit akin, and I'm not trying to downplay medicine in any way, it's like, hey, I'm gonna make medication for like, uh, I don't know, liver disease, and turns out it cures pain.

**[06:13](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=373s)** Okay, these are painkillers now. That's great. And the same thing we're doing with, like, prompt engineering. We're just, like, bashing words into it and hope it changes. And for some reason, this died in like 2023, but peop-people still do it.

**[06:23](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=383s)** It's kind of in-in-in-intense. Um, and then we kind of went into this, like, world of context engineering, and I think this started making evals a little bit more relevant because it was a little bit more complicated.

**[06:34](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=394s)** You know, there were steps involved. There was, like, data coming in and search was, like, a thing. And we're starting to steer the agents in a direction, um, with things like RAG and tool calling.

**[06:47](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=407s)** And the beautiful part is there's like, well, okay, I'm a-- I'm an organization of this big agentic system. Maybe I can break this agent up into its parts. Maybe I can go, oh, I have this MCP tool that does like some sales agent thing.

**[06:59](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=419s)** I can test that thing is doing what it's meant to, right? I can just go off and like be sure that that thing is happening. So this come o-- this, this process of like, you know, tool calling and, and kind of breaking this larger agentic piece up into its, its sum of its parts, made evaluation somewhat steerable

**[07:16](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=436s)** and a little bit more un-understand, but it still didn't kind of hit the, the head on it, on its head. Um, but then in 2025, like, where are we going next?

**[07:25](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=445s)** I mean, if you look around, we, we can see that code is cheap. Um, that's not a changing thing. Like tokens are available. Debatable, uh, if you think tokens are cheap or not, but you know, they're, they're there, which makes tokens cheap.

**[07:37](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=457s)** And then tokens become fast food. Essentially, we can consume more tokens, therefore we generate more. We, we-- the velocity of creating software and applications increases, um, and models become really good.

**[07:48](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=468s)** And I think this is the thing that I think, I think a lot of people just have not yet comprehended that a lot of the AI applications that are now running, the models can do absolutely amazing things.

**[07:59](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=479s)** Um, I've been working on a lot of like optimization problems, and we can take these models that are somewhat like seen as like these generic systems and be able to do like amazing things like solve ARC-AGI-2, which is like puzzles.

**[08:12](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=492s)** And if-- I recommend anyone who's like interested in evals, look at the ARC-AGI-2 puzzles. I've tried the, uh, ARC-AGI-3. Some of these puzzles are like really hard for humans to solve, but like machines can like pattern recognize, and LLM can actually pattern recognize and, and start to solve those.

**[08:27](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=507s)** So what that brings us to is like intent engineering. Um, this kind of concept that like machines can self-optimize based on intent, right? And we're seeing this with the harnesses that we're seeing coming out where, you know, we've got this with like OpenClaw, but we're also getting this with like other types of harnesses inside of Claude and

**[08:44](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=524s)** Codex, where it's trying to understand you and it's trying to adapt to you and give you a better experience. Now, the problem with this is that when we have intentful machines, the evaluations become even more complicated because it's like, how do I know my experience is different from your experience and different from someone else's experience?

**[09:01](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=541s)** Like, how do we start to build testing around this sort of methodology and understanding? And I think the complicated part of this is that it, it just kind of exacerbates the, the, the kind of need for evaluation even more.

**[09:15](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=555s)** Um, there was this kind of joke, like I was saying earlier, like people saying, "Oh, evaluations are dead. They're gonna go away. Observability is dead, they're gonna go away."

**[09:21](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=561s)** But realistically, now more than ever, people wanna know what's happening inside of these agentic applications within their different layers because then it gives them some understanding of what's, what's going on.

**[09:31](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=571s)** Like we, we use words like, "Oh, these, these agents are insecure," or, um, "We're not sure what's happening." So how do we actually-- how do we actually turn that into something meaningful?

**[09:42](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=582s)** So going back to my earlier slides on kind of this concept, let me just, let me just recap where I was for everyone. You know, we said there was this like...

**[09:52](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=592s)** We had these static benchmarks. We hand-created evaluations. We would do like these offline evaluations, and we had this big gap.

**[10:00](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=600s)** Uh, what we're actually moving towards is like this intent-based outcome. So if you-- if we think about like there's this, this concept of like intent engineering that, that I'm, I'm mentioning, like how do we actually map that to something?

**[10:11](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=611s)** So instead of saying, you know, one plus one equals two, or users asking this very specific question and this is the answer and this is what we're gonna compare towards, it's like how do we deal with, uh, how do we define, uh, ambiguity in agent?

**[10:24](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=624s)** How do we define personality inside of an agent? And, and how does that look like for an organization? And some of the research is showing things like, oh, we can build rubric.

**[10:33](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=633s)** We can do it like how we, how we, you know, evaluate art pictures and, and things like that in, in, in schools. Uh, we can self-curate, uh, suites from traces, as in not me, but the agent can.

**[10:47](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=647s)** You know, once we start tracing these applications, let's just say eighty percent of the time it's the same stuff that's happened to my agent. But now suddenly my customer base has changed.

**[10:56](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=656s)** And because my customers have changed, they're gonna start looking at things, they're gonna start asking questions differently. Things are gonna start changing inside of my agent. But why are we not measuring this?

**[11:06](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=666s)** Like, why are we not taking these traces and feeding them into agents and going, "Something has changed," and then telling that to the user or telling that to the owners of these agents and changing the, the, the suites, the tests.

**[11:19](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=679s)** Uh, we can do online-- always-on evaluation optimization. So like to that point, once we start looking at the traces, once we have agents doing the evals, not static benchmarks, we can have this like as an always-on sort of service.

**[11:32](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=692s)** And then lastly, we can do this sort of like telemetry in the loop. Um, I have a paper that's been written on this, which is essentially when we, when we're writing software applications or MCPs or anything like that, agentic systems, if the harness is aware of the telemetry, it's aware of like what's breaking, it's aware of like

**[11:49](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=709s)** how much it's costing, and you can set some conditions around it, it can kind of self-correct itself. So, uh, we're starting to see this with harnesses where, you know, it's had an error, it's had an issue, and it's gonna fix itself, it's gonna continue on.

**[12:00](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=720s)** So I think this is a kind of a case of like instead of trying to predict what's gone wrong, like how can we be more smart about using that data back into the agent to be able to kind of make it heal itself, uh, to some degree.

**[12:12](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=732s)** So I'm kind of calling this like a calcification problem, like the-- or eval calcification. I'm, I'm still stewing it on my head. Sounds like a really nice paper title.

**[12:21](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=741s)** Um, but this idea that it's just gonna like become harder and harder unless we can get so-kind of smart about it. And I think one of the kind of concepts I want you to kind of stew on and think about, this is like one of the auto research, um, outputs that you can do if you haven't tried

**[12:34](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=754s)** it, like Karpathy's autoresearch. Like this really basic sort of au-auto optimization using, uh, Python. You set a goal, you set a target, and it kind of tunes itself and tweaks itself.

**[12:45](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=765s)** You could do this with absolutely anything, right? You could do this with like, I don't know, what's the best mix to, to, to... What's the tastiest barbecue or the cheapest barbecue mix that you, you wanna make?

**[12:55](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=775s)** It could be anything, right? You just set a reward signal. But the, the, the, the key here is that your users are gonna have a, a, a point of intent that you wanna sort of optimize towards.

**[13:04](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=784s)** And then how do we sort of get the machine to like correct itself and, and kind of loop towards that, uh, as an eval? So then our evals don't become the dataset or the starting point.

**[13:14](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=794s)** Our evals become like what is the end state that we wanna get to, and then we just let the machines do the work. We have evaluations where it's just the agent and we're just defining the end state.

**[13:23](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=803s)** So just one last thing to sort of bake into your minds before, and I'm gonna finish a little early, uh, so we can do questions or anything else, it's fine.

**[13:30](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=810s)** Is that you can imagine this space where you go like 80% is like the static stuff, like it's been defined in an intentful manner. But that 20% is always gonna keep changing, and it's that 20% that's gonna mess up your business.

**[13:42](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=822s)** It's gonna be someone who's gonna come and ask a weird question or use your agent in a really strange way, and it's gonna be absolute hell for you. So how do you kind of create agents to kind of ma-manage and maintain that 20% and keep an eye on it, and then adapt and change your evals?

**[13:56](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=836s)** So I think people need to start looking at their evals not as this like static dataset thing, but actually as like code, as like software, or as like a, a living agent.

**[14:04](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=844s)** Um, not as a point in time, but as like a self-optimizing growing solution. Um, that's more or less it. Um, I was gonna present more of like an in-depth demonstration of this where we've applied it at Comet, but like the, the end state is not quite finished yet, and it will be over the next coming weeks.

**[14:21](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=861s)** But I wanted to kind of give you guys something that's like not a sales pitch and something that you could kind of conceptually map to, to the problem space in your own worlds as well.

**[14:29](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=869s)** So if you're working with software, you're working with AI agents, I think you need to start realizing that like the agents will start to shift by themselves. The problem space, the datasets will change, and you also need to kind of treat this problem with an agentic mindset as well.

**[14:43](https://www.youtube.com/watch?v=4VhbYlfC7Gs&t=883s)** Thank you. [audience applauding] [upbeat music]
