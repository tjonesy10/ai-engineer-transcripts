---
title: "On Engineering AI Systems that Endure The Bitter Lesson - Omar Khattab, DSPy & Databricks"
video_id: "qdmxApz3EJI"
url: "https://www.youtube.com/watch?v=qdmxApz3EJI"
upload_date: "2025-08-06"
date_precision: "exact"
duration: "19:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4101
---

# On Engineering AI Systems that Endure The Bitter Lesson - Omar Khattab, DSPy & Databricks

[Watch on YouTube](https://www.youtube.com/watch?v=qdmxApz3EJI) · uploaded 2025-08-06 · 19:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/qdmxApz3EJI-on-engineering-ai-systems-that-endure-bitter))

## Transcript

**[00:00](https://www.youtube.com/watch?v=qdmxApz3EJI&t=0s)** [on hold music] So thanks everyone for showing up, and, uh, thanks to the organizers for inviting me and having me here.

**[00:21](https://www.youtube.com/watch?v=qdmxApz3EJI&t=21s)** Um, I'm excited to talk to you all about, uh, engineering AI systems that endure the bitter lesson. So I'm Omar. Uh, I guess the intro has already happened, so let's not repeat that.

**[00:33](https://www.youtube.com/watch?v=qdmxApz3EJI&t=33s)** So I mean, if you're here, I think it's probably because you engineer what we might call AI software or you m- maybe manage people or work with people that do.

**[00:42](https://www.youtube.com/watch?v=qdmxApz3EJI&t=42s)** Um, it's not really a term that's, like, been used as a very special thing this way for that long, so we're all kind of trying to figure out what are the right sort of, uh, basics and fundamentals here and what are the things that are fleeting.

**[00:56](https://www.youtube.com/watch?v=qdmxApz3EJI&t=56s)** So this is what the talk will be, uh, largely about.

**[00:59](https://www.youtube.com/watch?v=qdmxApz3EJI&t=59s)** And, you know, like, uh, the name of the game is, it's kind of a meme at this point, every week there's a new large language model, maybe every week is actually too slow at this point, um, that actually changes something, um, in terms of the trade-offs you can strike.

**[01:12](https://www.youtube.com/watch?v=qdmxApz3EJI&t=72s)** It might not be the state-of-the-art in terms of the best quality necessarily, although sometimes it is. Um, but maybe it's the best performance for certain costs, or it's the best performance for certain types of applications.

**[01:23](https://www.youtube.com/watch?v=qdmxApz3EJI&t=83s)** Or maybe it's the, you know, the speed that's really incredible. We've seen, like, things like, you know, diffusion now. Um, so every, every week there's a new LLM that you kind of have to think about if you're engineering software in this space, which is really unusual.

**[01:35](https://www.youtube.com/watch?v=qdmxApz3EJI&t=95s)** Like, if you think back to normal software engineering, you change your hardware every two, three years maybe, um, if that. So this is pretty unusual. Um, the other part that's actually also a little bit weirder is, if you're lucky, the LLM provider has recognized that they're not really building these LLMs.

**[01:54](https://www.youtube.com/watch?v=qdmxApz3EJI&t=114s)** They're training them. They're emerging based on a lot of nudging and data and iterating on a lot of evals and a lot of vibes as well. Um, and they have realized, you know, if you're lucky, that there are new quirks in their latest models that weren't there before.

**[02:09](https://www.youtube.com/watch?v=qdmxApz3EJI&t=129s)** And to the surprise of many people to these days, you know, you still get longer and longer prompting guides for the latest models that are supposed to be, you know, closer and closer to AGI.

**[02:18](https://www.youtube.com/watch?v=qdmxApz3EJI&t=138s)** Um, and if you're less lucky, you have to figure that out on your own, right? Um, if you're even less lucky, the prompting guides from the provider are not even that good, so you have to actually kind of figure out what, what the right thing is.

**[02:29](https://www.youtube.com/watch?v=qdmxApz3EJI&t=149s)** And every day, uh, maybe at an even faster pace, someone is releasing an arXiv paper or a tweet or something that introduces a new learning algorithm, maybe some reinforcement learning, uh, bells and whistles, maybe some prompting tricks, maybe a prompt optimization te- you know, technique, something or the other that promises to make your system learn better and

**[02:48](https://www.youtube.com/watch?v=qdmxApz3EJI&t=168s)** sort of fit your goals better. Someone else is introducing some search or scaling or inference strategies or agent frameworks or agent architectures that are promising to finally unlock levels of reliability or quality better than what you had before.

**[03:02](https://www.youtube.com/watch?v=qdmxApz3EJI&t=182s)** And I think if you're actually doing a reasonable job now, most likely you're scrambling every week. That's not if you're doing a bad job. That's if you're doing a good job, right?

**[03:09](https://www.youtube.com/watch?v=qdmxApz3EJI&t=189s)** 'Cause you're like, "You know, I've gotta stay on top of at least some of this stuff so that, like, I don't fall behind." Um, and in many cases, like, you know, model APIs actually change the model under the hood even though, you know, it-- you're, you're using the same name.

**[03:22](https://www.youtube.com/watch?v=qdmxApz3EJI&t=202s)** So it's actually you're forced to scramble. And actually, I would say maybe the question isn't whether you will scramble every week. Uh, maybe a, a different question is, will you even get to scramble for long if you think about the rate of progress of these LLMs?

**[03:35](https://www.youtube.com/watch?v=qdmxApz3EJI&t=215s)** Like, are they gonna eat your lunch? Right? So these are, I think, questions that are on a lot of people's minds, and this is what the talk is, is, is going to be addressing.

**[03:42](https://www.youtube.com/watch?v=qdmxApz3EJI&t=222s)** So the talk mentions The Bitter Lesson, which is-- which sounds like this, you know, really ancient, [REDACTED:age] kind of, um, AI lore, but it's just, you know, six years [REDACTED:age], uh, where the current year's, uh, Turing Award winner, uh, Rich Sutton, who's a pioneer of reinforcement learning, wrote this short essay, uh, on his website basically, that says

**[03:59](https://www.youtube.com/watch?v=qdmxApz3EJI&t=239s)** seventy years of AI has taught him and taught, you know, other people in the AI community from his perspective that when AI researchers leverage domain knowledge to solve problems like, I don't know, chess or something, we build complicated methods that essentially don't scale, and we get stuck, and we get beat by methods that leverage scale a lot

**[04:17](https://www.youtube.com/watch?v=qdmxApz3EJI&t=257s)** better. What seems to ha-- to work better, according to, uh, to Sutton, is general methods to scale, and he identifies search, which is not like retrieval, more of like, uh, you know, exploring large spaces and learning, um, so getting the system to kind of understand its environment maybe, for example, um, work best.

**[04:36](https://www.youtube.com/watch?v=qdmxApz3EJI&t=276s)** And search here is what we'd call in the LLM land maybe inference-time scaling or something. So I don't speak for Sutton, and I'm not, you know, uh, suggesting that I have the right understanding of what he's saying or that I necessarily agree or disagree, but I think this is just fundamental and important kind of, um, um, concept

**[04:50](https://www.youtube.com/watch?v=qdmxApz3EJI&t=290s)** in this space. So I think it's, it's-- it raises interesting questions for us as people who build, uh, you know, and engineer AI systems. Because if leveraging domain knowledge is bad, what exactly is AI engineering supposed to be about?

**[05:03](https://www.youtube.com/watch?v=qdmxApz3EJI&t=303s)** I mean, engineering is understanding your domain and working in it with a lot of human ingenuity in repeatable ways, let's say, or with principles. So, like, are we just doomed?

**[05:11](https://www.youtube.com/watch?v=qdmxApz3EJI&t=311s)** Like, are we just wasting our time? Why are we at an AI engineering, you know, fair? And I'll tell you, um, how to resolve this. I've not really seen a lot of people discuss that.

**[05:19](https://www.youtube.com/watch?v=qdmxApz3EJI&t=319s)** Sutton is talking about-- And a lot of people, you know, throw The Bitter Lesson around, so clearly somebody has to think about this, right? Sutton is talking about maximizing intelligence.

**[05:27](https://www.youtube.com/watch?v=qdmxApz3EJI&t=327s)** All of us probably care about that to some degree, but which is like something like the ability to figure things out in a new environment really fast, let's say.

**[05:34](https://www.youtube.com/watch?v=qdmxApz3EJI&t=334s)** Um, all of us kind of care about this to some degree. I'm also an AI researcher. Um, but when we're building AI systems, I think it's important to remember that the reason we build software is not that we lack AGI.

**[05:45](https://www.youtube.com/watch?v=qdmxApz3EJI&t=345s)** We build software, um, you know, and, and the reason for this and the way you kind of understand this is we already have

**[05:51](https://www.youtube.com/watch?v=qdmxApz3EJI&t=351s)** General intelligence everywhere. We have eight billions of them. Um, they're unreliable because that's what intelligence is. Um, and they've not solved the problems that we want to solve with software.

**[05:59](https://www.youtube.com/watch?v=qdmxApz3EJI&t=359s)** That's why we're building software. Um, so we program software not because we lack AGI, but because we want reliable, robust, controllable, uh, scalable systems. Um, and we want these things that-- to be things that we can reason about, understand at scale.

**[06:15](https://www.youtube.com/watch?v=qdmxApz3EJI&t=375s)** Um, and actually, if you think about engineering and reliable systems, if you think about checks and balances, in any case where you try to systematize stuff, it's about subtracting agency and subtracting intelligence in exactly the right places, uh, carefully, uh, and not restricting the intelligence otherwise.

**[06:29](https://www.youtube.com/watch?v=qdmxApz3EJI&t=389s)** So, this is a very different axis from the kinds of lessons that you would draw on from The Bitter Lesson. Now, that does not mean The Bitter Lesson is irrelevant.

**[06:36](https://www.youtube.com/watch?v=qdmxApz3EJI&t=396s)** Let me tell you the precise way in which it's relevant. Um, so the first takeaway here is that scaling search and learning works best for intelligence. This is the right thing to do if you're an AI researcher interested in building, you know, agents that learn really well, really fast in new environments, right?

**[06:50](https://www.youtube.com/watch?v=qdmxApz3EJI&t=410s)** Don't hard code stuff at all, um, or unless you really have to. But in building AI systems, it's helpful to think about, well, sure, search and learning, but searching for what, right?

**[07:01](https://www.youtube.com/watch?v=qdmxApz3EJI&t=421s)** Like, what is your AI system even supposed to be doing? What is the, the, the fundamental problem that you're solving? It's not intelligence. It's something else. Um, and what are you learning for, right?

**[07:10](https://www.youtube.com/watch?v=qdmxApz3EJI&t=430s)** Like, what is the system learning in order to do well? And that is what you need to be engineering, um, not the specifics of search and not the specifics of learning, as I'll talk about in the rest of this talk.

**[07:20](https://www.youtube.com/watch?v=qdmxApz3EJI&t=440s)** So he's saying, um, uh, Sutton is saying complicated methods get in the way of scaling, uh, especially if you do it early, uh, like before you know what you're doing, essentially.

**[07:30](https://www.youtube.com/watch?v=qdmxApz3EJI&t=450s)** Did we hear that before? I feel like I heard that back in the 1970s, although I wasn't around. This is, you know, the notion of structured programming, uh, with, with Knuth saying his popular s- you know, uh, uh, phrase in a paper, "Premature optimization is the root of all evil."

**[07:45](https://www.youtube.com/watch?v=qdmxApz3EJI&t=465s)** I think this is The Bitter Lesson for software and thereby also for AI software. So it's human ingenuity and human knowledge of the domain. It's not that it's harmful.

**[07:56](https://www.youtube.com/watch?v=qdmxApz3EJI&t=476s)** It's that when you do it prematurely in ways that constrain your system, in ways that reflect poor understanding, they're bad. But you can't get away in an engineering field with not engineering your system.

**[08:06](https://www.youtube.com/watch?v=qdmxApz3EJI&t=486s)** Like, you're just quitting or something, right? So here's a little piece of code. Um, if you follow me on X, on Twitter, you might recognize it, but otherwise, it-- I think it looks pretty opaque to me in, like, uh, three seconds.

**[08:18](https://www.youtube.com/watch?v=qdmxApz3EJI&t=498s)** And I can't really look at this and tell exactly what it's doing, and I als-also honestly don't really care. Um, so lo and behold, um, this is computing a square root in a certain floating point representation on an [REDACTED:age] machine.

**[08:28](https://www.youtube.com/watch?v=qdmxApz3EJI&t=508s)** And I think the thing that jumps at me immediately is this is not the most future-proof program possible. If you change the machine architecture, different floating point representations, better CPUs.

**[08:38](https://www.youtube.com/watch?v=qdmxApz3EJI&t=518s)** First of all, it would be wrong because, you know, like, it's just hard coding some values here. Um, and second of all, it'll probably be slower than a normal, you know, square root, like maybe is a single instruction or maybe the compiler has a really smart way of doing it or, you know, a lot of other things

**[08:52](https://www.youtube.com/watch?v=qdmxApz3EJI&t=532s)** that could be optimized for you, right? So someone who wrote this, maybe they had a good reason, maybe they didn't. But certainly, if you're writing this kind of thing often, you're probably messing up as an engineer.

**[09:03](https://www.youtube.com/watch?v=qdmxApz3EJI&t=543s)** So premature optimization is maybe the, um, square root of all evil or something, but what counts as, uh, premature?

**[09:12](https://www.youtube.com/watch?v=qdmxApz3EJI&t=552s)** Like, I mean, that's kind of the name of the game, right? Like, if we could just say that, but it doesn't mean anything. Um, so I don't think any strategy will work in tech.

**[09:19](https://www.youtube.com/watch?v=qdmxApz3EJI&t=559s)** Nobody can anticipate what will happen in three years, five years, ten years. But I think you still have to have a conceptual model that you're working off of. And I happen to have built two things that are, you know, on the order of several years [REDACTED:age] that have fundamentally stayed the same over the years from the days

**[09:34](https://www.youtube.com/watch?v=qdmxApz3EJI&t=574s)** of BERT, text-davinci-002 up to 4-- uh, o4-mini, and they're bigger now than they ever were. And they're sort of like these, um, f-stable, fundamental kind of, um, abstractions or AI systems around, around LLMs.

**[09:46](https://www.youtube.com/watch?v=qdmxApz3EJI&t=586s)** So what gives? What happens, um, in order to get something like ColBERT or something like DSPy in this ecosystem, um, and sort of endure a few years, which is like, you know, centuries in AI land?

**[09:57](https://www.youtube.com/watch?v=qdmxApz3EJI&t=597s)** Um, I'll try to reflect on this and, you know, again, none of this is guaranteed to be something that lasts forever. So here's my hypothesis. Um, premature optimization is what is happening if and only if you're hard coding stuff at a lower level of abstraction that you can-- than you can justify.

**[10:13](https://www.youtube.com/watch?v=qdmxApz3EJI&t=613s)** Um, if you want a square root, please just say, "Give me a square root." Don't start doing random bit shifts and bit stuff like, you know, m-bit manipulation that happens to appease your particular machine today.

**[10:24](https://www.youtube.com/watch?v=qdmxApz3EJI&t=624s)** Um, but actually take a step back. Do you even want a square root, or are you computing something even more general? And is there a way you could express that thing that is more general, right?

**[10:32](https://www.youtube.com/watch?v=qdmxApz3EJI&t=632s)** And only s- you know, uh, stoop down or go down to the level of abstraction that's lower if you've demonstrated that a higher level of abstraction is not good enough.

**[10:42](https://www.youtube.com/watch?v=qdmxApz3EJI&t=642s)** So I think the bigger picture here is applied machine learning and definitely prompt engineering has a huge issue here. Tight coupling is known-- Tighter coupling than necessary is known to be bad in software, but it's not really something we talk about when we're building machine learning systems.

**[10:55](https://www.youtube.com/watch?v=qdmxApz3EJI&t=655s)** In fact, the name of the game in machine learning is usually like, "Hey, this latest thing came out. Let's rewrite everything so that we're working around that specific thing."

**[11:03](https://www.youtube.com/watch?v=qdmxApz3EJI&t=663s)** And I tweeted about this a year ago, thirteen months ago, last May in twenty twenty-four, saying, "The Bitter Lesson is just an artifact of lacking high-level-- good high-level ML abstractions."

**[11:13](https://www.youtube.com/watch?v=qdmxApz3EJI&t=673s)** Deep learning, uh, scaling deep learning helps predictably, but after every paradigm shift, the best systems always include modular specializations because we're trying to build software. We need those. Um, and every time they basically look the same, and they should have been reusable, but they're not because we're writing code bad.

**[11:27](https://www.youtube.com/watch?v=qdmxApz3EJI&t=687s)** But we're writing bad code. So here's a n-nice example just to demonstrate this. It's not special at all. Here's a two thousand and six paper. The title could have really been a paper of now, right?

**[11:36](https://www.youtube.com/watch?v=qdmxApz3EJI&t=696s)** "A modular approach for multilingual question answering." And here's the system architecture. It looks like your favorite multi-agent framework today, right? It has an execution manager. It has some question analyzers and retrieval strategy-- strategists from a bunch of corpora.

**[11:49](https://www.youtube.com/watch?v=qdmxApz3EJI&t=709s)** And it's like a figure, you know, if you color it, you would think it's a paper maybe from last year or something. Um, now here's the problem. It's a pretty figure.

**[11:56](https://www.youtube.com/watch?v=qdmxApz3EJI&t=716s)** The system architecturally is actually not that wrong. I'm not saying it's the perfect architecture, but in a normal software environment, you could actually just upgrade the machine, right? Put it on a new hardware, put it on a new operating system, and it would just work, and it would actually work reasonably well because the architecture is not that

**[12:11](https://www.youtube.com/watch?v=qdmxApz3EJI&t=731s)** bad. But we know that that's not the case for these ML sort of architectures because they're not expressed in the right way. So I think fundamentally, I can express this most, um, passionately against prompts.

**[12:24](https://www.youtube.com/watch?v=qdmxApz3EJI&t=744s)** A prompt is a horrible abstraction for programming, and this needs to be fixed ASAP. Um, I say for programming 'cause it's actually not a horrible one for management. If you wanna manage an employee or an agent, a prompt is a reasonably kind of like it's an, a Slack channel.

**[12:37](https://www.youtube.com/watch?v=qdmxApz3EJI&t=757s)** You have a remote employee. If you want to be a pet trainer, you know, working with tensors and, you know, objectives is a great way to iterate. That's how we build the models.

**[12:45](https://www.youtube.com/watch?v=qdmxApz3EJI&t=765s)** But I want us to be able to also engineer AI systems, and I think for engineering and programming, a prompt is a horrible abstraction. Here's why. It's a stringly typed canvas, just a big blurb, no structure whatsoever, even if structure actually exists in a latent way, um, that couples and entangles the fundamental task definition you want to

**[13:04](https://www.youtube.com/watch?v=qdmxApz3EJI&t=784s)** say, which is really important stuff. This is what you're engineering with some random over- uh, -fitted, half-baked decisions about, "Hey, this LLM responded to this language, you know, when I ta-talked to it this way," or, "I put this example to demonstrate my point, um, and it kind of clicked for this model, so I'll just keep it in."

**[13:22](https://www.youtube.com/watch?v=qdmxApz3EJI&t=802s)** And there's no way to really tell the difference. What was the fundamental thing you're solving and, like, you know, what was the random, uh, trick you applied? It's like a square root thing, except you don't call it a square root, and we just have to stare at it and be like, "Wait, why are we shifting to the

**[13:34](https://www.youtube.com/watch?v=qdmxApz3EJI&t=814s)** left five, you know, by five bits or something?" Um, you're also in-using the inference time strategy, which is, like, changing every few weeks or people are proposing stuff all the time, and you're baking it, literally entangling it into your system.

**[13:46](https://www.youtube.com/watch?v=qdmxApz3EJI&t=826s)** So if it's an agent, your prompt is telling it it's an agent. Your system has no big, like, deal knowing about the fact it's an agent or a ch- reasoning system or whatever.

**[13:54](https://www.youtube.com/watch?v=qdmxApz3EJI&t=834s)** What are you actually trying to solve, right? If it's like if you're writing a square root function, and then you're like, "Hey, here is the layout of the structs in memory or something."

**[14:02](https://www.youtube.com/watch?v=qdmxApz3EJI&t=842s)** Um, you're also talking about formatting and parsing things. You know, write in XML, produce JSON, whatever. Like, again, that's really none of your business most of the time. So you wanna write a human-readable spec, but you're saying things like, "Do not ignore this.

**[14:16](https://www.youtube.com/watch?v=qdmxApz3EJI&t=856s)** Uh, generate XML. Answer in JSON. You are Professor Einstein, a wise expert in the field. Uh, I'll tip you $1,000," right? Like, that is just not engineering, guys. Um, so what should we do?

**[14:28](https://www.youtube.com/watch?v=qdmxApz3EJI&t=868s)** Trusty [REDACTED:age] separation of concerns, I think, is the answer. Your job as an engineer is to invest in your actual system design and, you know, starting with the spec.

**[14:38](https://www.youtube.com/watch?v=qdmxApz3EJI&t=878s)** The spec, unfortunately or fortunately, cannot be reduced to one thing, and this is the time I'll talk about evals. I know everyone here is about evals, so this is the one line about evals that makes this talk about evals.

**[14:48](https://www.youtube.com/watch?v=qdmxApz3EJI&t=888s)** A lot of the time, um, you want to invest in natural language descriptions because that is the power of this new framework. Natural language definitions are not prompts. They are highly localized pieces of ambiguous stuff that could not have been said in any other way, right?

**[15:03](https://www.youtube.com/watch?v=qdmxApz3EJI&t=903s)** I can't tell the system certain things except in English, so I'll say it in English. But a lot of the time, I'm actually iterating to, uh, to appease a certain model and to make it perform well relative to some criteria I have, not telling it the criteria, just tinkering with things.

**[15:19](https://www.youtube.com/watch?v=qdmxApz3EJI&t=919s)** There, evals is the way to do this because evals say, "Here is what I actually care about. Change the model. The evals are still what I care about." It's a fundamental thing.

**[15:27](https://www.youtube.com/watch?v=qdmxApz3EJI&t=927s)** Now, evals are not for everything. If you try to use evals to define the core behavior of your system, you will not learn. Induction, learning from data, is a lot harder than following instructions, right?

**[15:36](https://www.youtube.com/watch?v=qdmxApz3EJI&t=936s)** So you need to have both. Code is another thing that you need. You know, a lot of people are like, "Oh, it's just like a, you know, just, just ask it to do the thing."

**[15:43](https://www.youtube.com/watch?v=qdmxApz3EJI&t=943s)** Well, w-who's gonna define the tools? Who's gonna define the structure? How do you handle information flow like, you know, like things that are private should not flow in the wrong places, right?

**[15:51](https://www.youtube.com/watch?v=qdmxApz3EJI&t=951s)** You need to control these things. Um, how do you apply function composition? LLMs are horrible at composition because neural networks kind of essentially don't learn things that reliably. Function composition in, in software is always perfectly reliable, basically, right?

**[16:04](https://www.youtube.com/watch?v=qdmxApz3EJI&t=964s)** By construction. So a lot of the things, um, are often best delegated to code, right? But it's, it's hard, and it's really important that you can actually juggle and combine these things, and you need a canvas that can allow, that can allow you to combine these things well.

**[16:18](https://www.youtube.com/watch?v=qdmxApz3EJI&t=978s)** When you do this, a good canvas, the definition here of a good canvas or a cam- uh, the, the, the criteria for a good canvas is that it should allow you to express those three in a way that's highly streamlined and in a way that is decoupled and not entangled with models that are changing.

**[16:32](https://www.youtube.com/watch?v=qdmxApz3EJI&t=992s)** I should just be able to hot-swap models. Uh, inference strategies that are changing. Hey, I wanna switch from a chain of thought to an agent. I wanna switch from an agent to a Monte Carlo tree search, whatever the latest thing that has come out is, right?

**[16:43](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1003s)** I should be able to just do that. Um, and new learning algorithms. This is really important. We talked about learning, but learning, uh, is, you know, always happening at the level of your entire system if you're engineering it, or at least you've gotta be thinking about it that way, where you're saying, "I want the whole thing to

**[16:57](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1017s)** work as a whole for my problem, not for some general default," right? So that's what the evals here are going to be doing. And you want a, a, a way of expressing this that allows you to do reinforcement learning but also allows you to do prompt optimization, but also allows you to do any of these things at

**[17:10](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1030s)** the level of abstraction that you're actually working with. So the second takeaway is that you should invest in defining things specific to your AI system and decouple from, uh, the lower-level swappable pieces 'cause they'll expire faster than ever.

**[17:23](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1043s)** Um, so I'll just conclude by telling you we've built and been building for three years this DSPy framework, which is the only framework that actually decouples, uh, your job from, which is writing the higher-level AI software from our job, which is giving you powerful evolving toolkits for learning and for search, which is scaling, um, and for swapping

**[17:43](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1063s)** LLMs through adapters. Um, so there's only one concept you have to learn. It is a new concept, which is, which we call signatures, a new first-class concept. If you learn it, you've learned DSPy.

**[17:54](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1074s)** Um, I'll have to unfortunately skip this 'cause of the, 'cause of the time for the other speakers, uh, but let me give you a summary. I can't predict the future.

**[18:01](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1081s)** I'm not telling you if you do this, you know, this, the code you write tomorrow will be there forever. But I'm telling you the least you can do, this is not like, uh, the, the, the kind of the top level.

**[18:09](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1089s)** It's just like a, the base, the baseline, I would say, is avoid hand engineering at lower levels than today allows you to do, right? That's the, that's the big lesson from The Bitter Lesson and from premature optimization being the root of all evil.

**[18:21](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1101s)** Um, among your safest bets, they could, uh, turn out to be wrong, I don't know, is, um, models are not anytime soon gonna read, uh, specs off of your mind.

**[18:30](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1110s)** I don't know if, like, we'll figure that out. Um, and they're not going to magically collect all the structure and tools specific to your application. So that's clearly stuff you should invest in, right?

**[18:39](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1119s)** When you're building a system. Invest in the signatures, which I, again, uh, you can learn about on the DSPy site, uh, dspy.ai. I-invest in essential control flow and tools, and invest in evals for things that you would otherwise be iterating on by hand.

**[18:53](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1133s)** And ride the wave of swappable models. Ride the wave of the modules we build. Um, you just swap them in and out. And ride the wave of optimizers, which can do things like reinforcement learning or prompt optimization for any application that it is that you've built.

**[19:04](https://www.youtube.com/watch?v=qdmxApz3EJI&t=1144s)** Uh, all right. Thank you, everyone. [upbeat music]
