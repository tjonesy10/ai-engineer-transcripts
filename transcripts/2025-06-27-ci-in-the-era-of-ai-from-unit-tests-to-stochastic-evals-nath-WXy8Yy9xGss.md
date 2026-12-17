---
title: "CI in the Era of AI: From Unit Tests to Stochastic Evals — Nathan Sobo, Zed"
video_id: "WXy8Yy9xGss"
url: "https://www.youtube.com/watch?v=WXy8Yy9xGss"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "14:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2537
---

# CI in the Era of AI: From Unit Tests to Stochastic Evals — Nathan Sobo, Zed

[Watch on YouTube](https://www.youtube.com/watch?v=WXy8Yy9xGss) · uploaded 2025-06-27 · 14:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/WXy8Yy9xGss-ci-in-era-ai-from-unit-tests))

## Transcript

**[00:00](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=0s)** [upbeat music] Hey, everybody.

**[00:15](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=15s)** Thanks for coming to my talk. Uh, I'm Nathan Sobo. I'm the co-founder of Zed. We are an AI-enabled code editor, and what sets us apart is we are not a fork of VS Code.

**[00:27](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=27s)** We are implemented from scratch. [laughs] [clapping] Uh, implemented from scratch in Rust. We literally engineered the entire system like a video game around about 1,200 lines of shader program that run on the GPU, and the rest of the system is organized to deliver frames at 120 frames per second really quickly.

**[00:47](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=47s)** And recently, I recorded a video because time is short, and I-- this is obviously sped up massively, but we launched agentic editing in Zed, and I wanted to talk about the approach that we took to test this, um, and be empirical ab-- and deliver a reliable product that does this effectively.

**[01:04](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=64s)** So here's what we're gonna be talking about. The rest of the talk is gonna be looking at code and just talking about our experience. Um, so

**[01:13](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=73s)** testing, evaluation, what's the difference? Um, first, I just wanna start by saying, like, without an empirical approach to the software that we've been building since twenty-eighteen, twenty twenty-one, depends on how long you measure it, Zed would crash every eight seconds.

**[01:29](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=89s)** Like, uh, we have probably tens of thousands of tests at this point. And here's an example of the extreme to which we take empirical software development. We literally are starting a server, creating two clients, and we have a simulated scheduler that gets passed in here, and we run fifty different iterations of this with every random interleaving of

**[01:48](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=108s)** anything that could possibly be concurrent. Um, so that if the three hundred and seventy-fifth thousandth, and this is only fifty, but, uh, iteration of this particular interleaving of network packets, um, goes wrong, we can replay that over and over again, freeze it, and have full control.

**[02:06](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=126s)** So we're very hardcore about testing and being empirical at Zed. But up until very recently, until shipping some of these AI-related features, we've been able to be fully deterministic.

**[02:17](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=137s)** Even with sort of non-deterministic things, we've been able to really lock things down and never have flaky tests on CI. But as soon as an LLM enters the picture, that's all out the window, right?

**[02:28](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=148s)** Because we could like, you know, assuming that [chuckles] we're using, you know, uh, frontier models, but s- even if we were to use our own model and to, like, control the sampling off the logits, you change one token in the input, and you're gonna get a completely different output.

**[02:43](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=163s)** So it's just a fundamentally different problem where we have to embrace stochastic behavior. And so as we built this system, our first eval that we really hammered on was something that if you've seen something like SWE-bench probably looks pretty familiar.

**[02:57](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=177s)** It's very data-driven, and it seems like in the machine learning world, like this is what an eval is, input, output. But in the programmatic software world, an eval is more like a test that passes or fails.

**[03:11](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=191s)** Like, we come from this very different perspective of automated testing. And so right away, you know, we had this traditional data-driven eval, and then backing that, you know, in the same program we als-- uh, that runs all these evals basically compiles a headless copy of Zed, checks out a repo, runs the agent, tries to make it do

**[03:30](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=210s)** things. Um, we right away got into, like, making the e- eval more programmatic. So you can see here the conversation is literally a function. And then our ability to sort of come in here and write code that performs assertions about what the agent did, even, you know, getting, uh, quite a bit more granular.

**[03:49](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=229s)** 'Cause the problem is when that big eval fails, it's like, what do we do? [chuckles] There's a million ways that that thing could go wrong. And so when we wrote this eval, we were able to drive out, uh, one really simple failure mode, which is when we run the grep tool, this is what our original, like, dumb implementation

**[04:06](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=246s)** of the grep tool looked like. So you can see in this case, we're saying we wanna add, uh, a window argument to this tool run trait method in this particular file name, right?

**[04:17](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=257s)** But if this is what the model sees, then we're in trouble, right? And so what we ended up, you know, driving from this stochastic test here is a more deterministic test, right?

**[04:31](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=271s)** Where I'm gonna go ahead and set up the project, uh, perform this search for fn run, and then, uh, we use Tree-sitter, which is, um, Max's parsing, uh, parser generator framework, to actually expand out the match to the syntactic boundaries.

**[04:48](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=288s)** Um, and so that was able to, you know, drive a sub-- a substantial improvement in the behavior of the agent. So right there, like, that was an interesting discovery of just being empirical and driving out what was ultimately an algorithmic problem with a stochastic test.

**[05:04](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=304s)** But then we g- moved on to the editing, and when we first implemented editing, it was just done with tool calls. But the problem with tool calls, if anybody's worked with them, is they don't really stream very well.

**[05:14](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=314s)** Like, you get key, value, key, value, and it all comes back at once. So we, what we ended up doing is deciding instead we perform a small tool call that just describes the edits, then we loop back around for the moment to just the same model because it has everything already loaded in its cache and ask it

**[05:33](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=333s)** to emit these old text, new text blocks. Um, but there's some challenges there. Like, now we have to parse that data is coming back and all kinds of weird stuff that the model's gonna be doing.

**[05:45](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=345s)** So I'll just dive in and show you, um, some of the examples. So here's like--

**[05:51](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=351s)** uh, there are a bunch of different, uh, tests. Like, these are part of our main regular old test suite, and we just added this eval function, and we say, "I wanna run this eval two hundred times."

**[06:02](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=362s)** And in this particular case-

**[06:04](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=364s)** Didn't start this way, [chuckles] but eventually we got this way. We want 100% of these 200 examples to pass, or this test should, like, literally fail to build. So we kind of set a watermark that way, and then here you can see I'm just, like, loading in a conversation with the LLM, um, and then ultimately, uh, in this

**[06:24](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=384s)** case, I'm using, uh, LLM as judge. But there are some cases you saw earlier where we do things more programmatically. This case, we're just, like, verifying this thing worked correctly.

**[06:34](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=394s)** Um, and so we go from a test like this, a stochastic test, into the particular problems, um, that drive this. So I mean... But it's funny, a lot of the things that went wrong here were really just, like, basic things, right?

**[06:48](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=408s)** Like, and so again, these are things that we can-- they're non-deterministic, but the non-determinism is b- non-determinism is sort of bounded. So in this case, we're gonna run 100 iterations of this very simple parsing test, where we're randomly chunking up the input into arbitrary boundaries and just making sure that the parser for this data, um, you know,

**[07:12](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=432s)** can handle arbitrary chunking o- of the text. Similarly here, fuzzy matching algorithm, that's a critical piece of, you know, if the model's fuzzy or, uh, generates something slightly wrong, being able to do this dynamic programming that gets us an, a, a, an approximate match really saved a lot of the tool calling failures for us.

**[07:34](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=454s)** But again, something that could be deterministically tested. And then finally, there's this idea of a streaming diff that as the model is emitting new text, we need to be care- comparing the new text it's emitting with the old text and then making a dynamic decision i- of if I don't see some text, is that in-- that was

**[07:53](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=473s)** present in the old text, is that because it was deleted or it just hasn't been streamed out yet? So that's another, you know, completely, uh, deterministic thing that still was critical to making this system work correctly.

**[08:06](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=486s)** So yet another, like, deterministic test. Um, but then we get into some of the fun stuff with, uh, uh, the behavior of the model itself. So one thing that we noticed right away was, um, the model when it was trying to insert at the top or the end of the document in some cases would just have an

**[08:27](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=507s)** empty old text tag, which like if you're doing old text, new text matching is not very useful. And so we found that we were able to just add this, you know, simple thing to the prompt and improve the eval.

**[08:39](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=519s)** But again, [chuckles] it would still do it, you know, one or two percent of the time. And so just being able to test that, uh, you know, we can handle that case robustly, um, you know, ended up being really helpful.

**[08:52](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=532s)** And this is just like, again, I'm in this case simulating the output of the LLM. Um,

**[08:59](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=539s)** uh, another case that we encountered a lot was that it would mismatch the XML tags, and so we would have old text, and then it would end like this with new text.

**[09:10](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=550s)** Um, and so again, we were able to get a certain distance with the prompt. We initially were sort of 40% of the time we were getting this mismatch and blowing up.

**[09:20](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=560s)** We were able to move that by saying, "Always close all tags properly," to like 95%, but we still have that last like five percent. What do we do with that?

**[09:30](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=570s)** And so again, it's just like driving it into a deterministic test where we have old text, new text, you know, and we need to just assert that even though we got...

**[09:40](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=580s)** You know, we just need to be robust and accept crazy stuff from the LLM, like, uh, in its output. Um, another interesting case was indentation. So here's an eval that, uh, that we wrote, which was this idea of having an outer function, and then inside here there's an inner function, and we have this todo macro here.

**[10:02](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=602s)** And we wanna say, "Replace this todo with return 42," and we would see the model doing things like this, right? Where the indentation level was completely flattened out, right?

**[10:13](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=613s)** It says, "Replace fn inner," but fn inner has like all this leading indentation on the front of it. Um, but otherwise, like it's perfectly fine. And so in this case, what we did is this strategy of like detecting this indent delta.

**[10:29](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=629s)** So we figure out basically sort of re-normalize the indent, if that makes sense. So if the text in the buffer is indented by a certain amount but we otherwise match, then we also detect the text in the, that the LLM emitted and compute this delta, and then again, driving it back to a deterministic test of, um, here

**[10:51](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=651s)** we build, uh, a buffer with lorem ipsum dolor sit with this very interesting indentation pattern. And then you can see here, we wanna replace ipsum dolor sit with ipsum dolor sit amet where it's out dented, right?

**[11:07](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=667s)** And you can see that when we actually do our, uh, indentation normalization, we're able to handle that correctly. Um, another tricky thing that we ran into was this weird escaping behavior where in these certain cases where we have weird constructs, like this is a Rust, um, sort of a raw string basically that can include, uh, things like

**[11:30](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=690s)** quotes inside of it due to this interesting escaping syntax. And doing something as simple as saying, just like, "Tweak this," we would notice this is the behavior we want.

**[11:40](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=700s)** We would notice, especially Gemini doing all kinds of crazy stuff like doing HTML escape codes, um, doing this sort of backslash escaping. Yeah, e- with new lines and stuff, we would see like, you know, uh, crazy escaping that it would do, [chuckles] uh, double escaping the new lines.

**[11:59](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=719s)** Um, and so in this case, like we-- that was just a pure prompt fix and didn't really... We didn't try yet, at least, to kind of detect- any of this escaping any further, although obviously, like, that's an opportunity, yeah, to keep going even further.

**[12:15](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=735s)** Um, so yeah, I mean from, from my perspective, like, the lessons we learned from this entire experience is that, like,

**[12:24](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=744s)** rigorous testing is fundamental to building reliable software, period. Uh, we have this new fancy parlance of, like, an eval, which comes, I think, out of the machine learning field of kind of input/output and having lots of examples of that.

**[12:38](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=758s)** But I think a lot of the techniques of just traditional, good old-fashioned software engineering are still really applicable. But we have to embrace this more statistical approach, where we're running it 100 times, 200 times, and asserting a threshold of pass versus fail.

**[12:54](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=774s)** Um, but I think, I mean, this is a real-world example of just the stuff that we saw trying to implement streaming edits or an agent that can go search and edit.

**[13:04](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=784s)** A lot of those problems are not, I don't know, they're not advanced [laughs] machine learning problems or anything. It's just stupid things that the model will try to do that we need to account for.

**[13:15](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=795s)** Um, and so this, I, I think this motion of sort of starting with the zoomed-out eval, then zooming into a sort of stochastic unit test that's still random and interacting with the model but is more focused in on a particular aspect of the experience, and then finally, like driving that even further to an actual good old-fashioned test,

**[13:35](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=815s)** that's been the process that we've discovered. But we so far haven't needed to use, like, special external tools, um, or eval frameworks or anything of like that. It's just in our test suite so far, and kind of using the same underlying infrastructure that's used to do any other kind of software testing.

**[13:54](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=834s)** And honestly, using just a lot of those same skills. Um, so for us, it was like just be empirical, just like we've always been, but it's this new X factor of the LLM doing all these crazy things.

**[14:09](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=849s)** Um, yeah, so that's, that's a little story of how we ... And this is all open source, so you can check it out. Uh, Zed is under the GPL license.

**[14:18](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=858s)** I'd love help improving it all, actually. Um, maybe some of you are like, "What are you doing? You could do better in the following five ways." I'd love, uh, contributions, if that's interesting to folks.

**[14:28](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=868s)** And, um, yeah, it's working. I'm, uh, with the Claude 4 models, I'm finally able to write Rust agentically really efficiently, and I'm just loving it. So, um, that's how we got there.

**[14:42](https://www.youtube.com/watch?v=WXy8Yy9xGss&t=882s)** I appreciate your attention. [audience applauds] [upbeat music]
