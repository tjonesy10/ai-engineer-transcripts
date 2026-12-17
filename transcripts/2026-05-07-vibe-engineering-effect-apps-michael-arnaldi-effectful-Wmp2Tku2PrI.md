---
title: "Vibe Engineering Effect Apps — Michael Arnaldi, Effectful"
video_id: "Wmp2Tku2PrI"
url: "https://www.youtube.com/watch?v=Wmp2Tku2PrI"
upload_date: "2026-05-07"
date_precision: "exact"
duration: "1:43:04"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 10383
---

# Vibe Engineering Effect Apps — Michael Arnaldi, Effectful

[Watch on YouTube](https://www.youtube.com/watch?v=Wmp2Tku2PrI) · uploaded 2026-05-07 · 1:43:04 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Wmp2Tku2PrI-vibe-engineering-effect-apps))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=0s)** [upbeat music] So welcome everybody.

**[00:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=17s)** Um, just setting up the context for this workshop.

**[00:22](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=22s)** I had a lot of ideas to potentially prepare, but at the end, I thought, we are Vibe Engineering. For this to be authentic, it has to be from scratch.

**[00:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=35s)** So I actually pre-pre-prepared absolutely nothing. That means we can take any path that we want,

**[00:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=44s)** and let's hope this is real enough. First of all, I'd like to know from the crowd,

**[00:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=51s)** do you already know Effect? Do you know Zero? Like, what's your level of familiarity with AI tooling and some kind of questions like that. Lucky enough, we're not too many, so I hope this can be as interactive as possible.

**[01:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=67s)** Maybe let's just start. I know Chris. Hey, guys. Hello. Hello. Hi. I'm Chris Di Paola. Nice to meet you. Familiarity with AI and with Effect? Decent. Some? Decent. Okay, good.

**[01:22](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=82s)** Running v4 in production. Running v4 in production. Against advice, by the way.

**[01:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=89s)** Hi, I'm Conor. Um, I've never actually used Effect, but I like, you know-

**[01:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=94s)** Good

**[01:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=94s)** ... functional programming like F# and things like this, but I've not actually used Effect, but.

**[01:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=100s)** Good.

**[01:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=100s)** I'm starting with the VibeCon.

**[01:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=106s)** Yeah. I'm pretty familiar with the agentic workflows. I think I've been... I haven't been, like, writing code by hand since the beginning of this year, like, uh, doing everything in with the agents.

**[01:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=119s)** And the reason I'm particularly interested with the Effect is like, it's, I don't know, encouraging so much safety, um, so my agents cannot become loose cannons. And the reason, uh, I, I wanted to use Effect is, was to, like...

**[02:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=136s)** We had one API client. I transferred that API client from regular, like, promise client to Effect, then built a CLI on top of it.

**[02:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=146s)** Mm-hmm.

**[02:27](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=147s)** And now I'm more interested how you, uh, make the Effect more, uh, discoverable by the agents.

**[02:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=153s)** Okay.

**[02:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=154s)** I saw the idea about having the repo cloned as a subtree. It's, like, not pretty convinced with that, so I'm curious how it's-

**[02:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=165s)** Good

**[02:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=165s)** ... gonna go at the end.

**[02:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=166s)** Good. What about you?

**[02:48](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=168s)** Yeah. I'm quite familiar with like Claude Code and building stuff, but I've not heard much about Effect yet, so this will be my learning.

**[02:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=177s)** Sounds good. Sounds good.

**[03:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=181s)** And hello, everyone. My name is Mirela, and I help with community and design at Effect and Effectful company behind Effect.

**[03:12](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=192s)** Good. So pretty heterogeneous crowd, all interested in some sort of how to use agents effectively with Effect, pun intended.

**[03:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=204s)** You pointed out at a, at a very good thing, which is cloning, uh, giving the repository access to... giving the agent access to the, to the repository. And in reality, this session should just be called, "Just clone the fucking repo"

**[03:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=220s)** and get... and be done with it. And really,

**[03:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=226s)** like, I've, I've also have not been coding by hand since about late this summer, so it's been quite a while. I started programming when I was [REDACTED:age], so it's quite an odd feeling to get to the point where, you know, you're no longer writing code by hand.

**[04:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=247s)** And most of what I do is library level coding. So it's pretty low level, usually fairly complex type machinery stuff that used to require

**[04:22](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=262s)** a very good understanding of the language, of how the user interacts with your software, and so on and so forth. Not diminishing in any way app-level development, just that the way you treat a language if you have to build a library versus the way you treat the language if you are building an app on top of it

**[04:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=280s)** is usually very different. Now, sometimes in app land, you have the same requirements as library land, especially when you need to, you know, generalize, abstract over some patterns, make them, uh, repeatable.

**[04:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=294s)** Well, um, remove the verbosity from the repetitions, and so on and so forth. So there's some crossing there, but I definitely thought that, uh, AI would be more useful in app land, and I didn't see much usage at library level land, and I was dead wrong 'cause I'm not writing code by hand.

**[05:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=314s)** I have not wrote any line of code by hand for a while. And I've done that in TypeScript, I've done that in Rust.

**[05:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=325s)** And the funny element is, given I mostly write libraries,

**[05:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=330s)** I usually interact with code bases that have zero documentation, that have zero best practices available online.

**[05:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=341s)** And so I couldn't really use the usual, let's just add an MCP server to get access to the documentation or hoping that the models have been trained on the documentation enough to be directly useful.

**[05:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=359s)** And the reality is, with LLMs, like people treat them like a human brain, but they are very different

**[06:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=369s)** We learn continuously. This is a learning experience. Once we get out of this room, hopefully, you're gonna know a little bit more

**[06:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=381s)** s- from the starting point on, on when you come in, and your brain will keep going and will internalize more and more patterns over time.

**[06:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=393s)** Then you go to sleep, your brain cleans up a little bit of the mess of irrelevant information that you got during the day, and there's this whole process of transforming experience, so the, the world that we experience every day, into long-term memory.

**[06:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=410s)** With LLMs, this does not happen. W- with LLMs, you get a pre-training phase where LLMs are trained on all the world of existence, uh, o- of existing knowledge. Usually, they, they get trained on the whole internet, [smacks lips] then they get specialized in some tasks, and then there's the whole post-training phase where models

**[07:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=434s)** are fine-tuned to act on specific things. For example, coding agents are generic models that have been reinforced, uh, that have had passes of reinforcement learning to operate on code bases.

**[07:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=450s)** The whole post-training phase of a, of a large language model dedicated to coding is letting the model read through code bases and having evaluations that tells the training phase how is the model performing.

**[07:48](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=468s)** Is it doing good? Is it doing bad? Does the code compile after this change? Does the code fail to compile after this change? And so on and so forth.

**[07:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=475s)** But once that is done, it's done. There's no more knowledge that comes into the model every day. So

**[08:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=485s)** if you interact with a model today, and you tell, you tell something to the model, and you say, "Hey,

**[08:10](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=490s)** I want you to do this in a very specific way," tomorrow, it's not gonna remember.

**[08:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=497s)** So how do you make it remember? That is the, that is the big question. And

**[08:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=504s)** models, you have to think of them like

**[08:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=511s)** you're chatting with them, but the reality is you are basically appending messages onto a fixed size array, which is called the context window, and context window is limited.

**[08:47](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=527s)** Now there are models with a one million tokens context window, and that's not necessarily a good idea because

**[08:56](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=536s)** the context window of the model is what is pushed to the neural network, and the neural network's gonna try to predict what's coming next. So if you push more information, there's a very good chance you're gonna confuse the model, which is why a one million context window is not necessarily helpful, especially if you're doing multiple things in

**[09:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=556s)** the same context. That really means we have to architect around

**[09:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=565s)** a dumb process. We have to architect around some machine that had knowledge of six months ago at best, that it's not gonna remember everything because even if you have one trillion parameters in the model, or even if you have ten trillion parameters in the model, that's not enough to store the, all the human knowledge.

**[09:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=589s)** So you're always gonna get compressed knowledge. And in the best case scenario, you have some ability of generalization in the model so that the model can say, "Hey, I know A, B.

**[10:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=601s)** Maybe I can do C because it's similar to A and B," and you have some form

**[10:08](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=608s)** of this emergent behavior and, and capability of reasoning on new problems.

**[10:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=615s)** But models have become very good. I've said it by myself, I'm not writing code by hand since, at a minimum, six to eight months.

**[10:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=625s)** So that means even if the machine is dumb, it's already at the point where we can leverage it to do good. But how do we do it?

**[10:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=635s)** Now, if the assumption is the model has outdated knowledge, we need a way for the model to get new knowledge.

**[10:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=645s)** And we said that those models that we use for coding have been reinforced, have went through re- reinforcement learning to be able to understand your own code base, make changes in your own code base, and replicate patterns that exist in your own code base.

**[11:08](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=668s)** They haven't really been trained on reading human documentation. They haven't been trained on using an MCP server that they never seen. They've been trained primarily to consume and produce code.

**[11:27](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=687s)** So eight months ago, I was thinking, "What if

**[11:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=691s)** I just give the model access to code?" That means if I wanna use Effect,

**[11:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=697s)** I'm gonna add the Effect repository in my directory, just masquerading the Effect code base as my own code base, and maybe I can trick the model into thinking that it's just one big code base and that it, it would explore it and would progressively use it to build up the, the required knowledge and to sort of

**[12:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=721s)** clone the patterns. And there's various ways of doing that. One could argue the model already has access to library code by having it in npm, in node_modules.

**[12:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=737s)** But coding agents have been trained to focus on your own code, not on the code that is on node_modules. So if you have it in node_modules, the model is de-optimized.

**[12:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=748s)** It's not gonna look at it with the same frequency as it look at your own code.

**[12:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=755s)** If you have it in a gitignored directory, the models have been trained not to look at files that are gitignored. For example, Cursor does not index stuff that is gitignored.

**[12:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=770s)** So there are all of those sort of random restrictions that we figure out while, while developing,

**[12:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=779s)** and the only way I found the models to be good, regardless of the language, regardless of what you use, is if you just clone the fucking repo, which is the point of this workshop.

**[13:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=793s)** So this is a completely empty project. I have some ideas of where we could take this. My idea would be to set up, um, a Bun repository, use Vitest for testing, uh, use...

**[13:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=810s)** build up some kind of HTTP server, ideally providing an OpenAPI documentation for consumption, build kind of type safe client to interact with the backend. Uh, hopefully, if we have enough time, I'm not sure, um, tap into the world of workflows and, and clustering for persistent operations in the, in the backend.

**[13:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=833s)** And really, I have nothing set it up. So how do I usually start? Well, I would like you to... So I start nice with the model, but as soon as it derails, you're gonna see I'm gonna start to insult the model.

**[14:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=851s)** And it's fun because it cannot really answer you back. If you don't like the answer, you can just shut it down. It's not like a human that gets offended.

**[14:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=860s)** Maybe. So I would like to set up a project using Bun.

**[14:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=870s)** The project should also include setup of Vitest and,

**[14:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=881s)** uh, TypeScript check script. I'm using GPT-5.4.

**[14:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=898s)** When I started this journey, I was using Sonnet 4. There's many difference between Sonnet 4 and GPT-5.4, namely Sonnet 4 felt like a kid with a knife running through the house.

**[15:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=916s)** That's, that's an example that comes from Geoffrey Huntley, the, the author of the Ralph Loops. But even as a kid running through the house with a knife, it was still enough to do coding.

**[15:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=932s)** And GP... Now we have models like Opus 4.5, GPT-5.4 that are much, much better.

**[15:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=944s)** But a very interesting element to, to think about is

**[15:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=953s)** open weights models are kind of lagging behind by three to six months compared to frontier models,

**[16:02](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=962s)** which means now we already have models in the open that are smarter compared to Sonnet 4, which I already used in library level development.

**[16:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=977s)** How long will it take for those open weight models to become good enough to be used in our daily operations? I don't know.

**[16:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=988s)** It's just one thought that lately I have more and more, especially because, well, Anthropic is putting arbitrary restrictions on how we use their models, so I don't really wanna use Anthropic models.

**[16:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1002s)** OpenAI is good for now. Who knows what are, what they're gonna do in a, in a year or two.

**[16:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1011s)** And I like open source, of course. Okay. I don't have a Git repo created. Create an empty

**[17:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1021s)** Git repo. And by the way, if you have questions, if you wanna interrupt me, this is supposed to be interactive. I'm, I'm here to entertain you for another hour and a half.

**[17:12](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1032s)** Initialize Git repo. Okay, this is done. It's amazing that using GPT-5.4 with OpenCode would create by default a CLAUDE.md. [laughs]

**[17:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1049s)** I think, like, this is, this is from, from Bun. Yeah, let's trash this.

**[17:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1055s)** It absolutely has nothing to do with this recent leak [laughs] of Claude. [laughs]

**[17:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1062s)** Perfect marketing strategy. Plus they, they've said it was an Ap- April Fool, and two days after they announce Mythos as the new model.

**[17:56](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1076s)** Okay. Uh, create a src and test directory.

**[18:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1087s)** Let's see what created. Yeah, @types/bun.

**[18:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1094s)** Bundler mode noEmit. That's fine. Strict skipLibCheck, that's fine. noImplicitOverride.

**[18:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1106s)** That's good. Yes. Uh, also actually move the

**[18:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1116s)** files in the proper directory. Moving the entry file.

**[18:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1134s)** Good. Seems smart enough. Runs a basic smoke test. Okay.

**[19:04](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1144s)** Okay, so now that's a good starting point.

**[19:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1149s)** We verified with bun run test, bun run typecheck. Good. Uh, we want to add Effect beta.

**[19:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1161s)** We're gonna use Effect v4. It's not yet released for production usage, except he uses in production already. So if I have any problem, I'm gonna ask you. It's fine.

**[19:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1175s)** It's the small library?

**[19:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1177s)** Yes.

**[19:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1178s)** It's small.

**[19:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1178s)** It's effect-smol. Small because it used to be small and evolved to become bigger.

**[19:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1186s)** Still very, uh, very thin in bundle size.

**[19:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1193s)** Okay, one percent, fourteen K. There's plenty of context left.

**[19:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1199s)** Uh, want to add Effect beta, and we want to use

**[20:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1207s)** @effect/vitest to write the tests.

**[20:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1213s)** Trust the LSP and-

**[20:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1215s)** I will, I will. That's next. That's next.

**[20:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1219s)** And speaking of that, I wanna try to use the TSGo version of it.

**[20:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1230s)** Now, I never used this, so...

**[20:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1233s)** I use it. It's totally ready for production.

**[20:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1240s)** Well, the point is I haven't used it, so I don't know how to use it.

**[20:47](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1247s)** Uh, let's set up as the compiler for... As the type checker. Check the README

**[21:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1265s)** and set it up. Not sure if this is gonna work or not.

**[21:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1275s)** I'm not sure how it works with VS Code, but you might want to install the

**[21:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1280s)** TSGo TypeScript preview extension if you want-

**[21:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1285s)** Oh, the, the actual base compiler

**[21:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1288s)** ... 'cause you can use the package repository, uh, and you can use o- only TSGo version for both the VS Code plus the language service and-

**[21:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1298s)** Yes. I, I don't know if Mattia-

**[21:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1301s)** Effectful Technologies Inc.

**[21:47](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1307s)** Allowed-

**[21:48](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1308s)** TypeScript, but it doesn't really use it anymore.

**[21:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1311s)** Yeah, it does... The, the point is it does not use it, and

**[21:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1317s)** we could just do an alias install, so install TypeScript as something else, but I'm not sure if

**[22:08](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1328s)** he did it. Maybe let's follow the normal, the normal practice. Let's install TypeScript Go instead of

**[22:22](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1342s)** TypeScript. Would it be able to do this? Who knows.

**[22:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1357s)** Usually using the TypeScript Go normal one is that it had a difficulty to use the language service together with

**[22:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1366s)** the original TSGo I think. Well, we will find out.

**[22:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1373s)** We will find out. Is this the package?

**[23:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1391s)** No, I don't think this is the package.

**[23:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1398s)** No.

**[23:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1398s)** No. I think they just stole my crypto wallet. [laughs] Except I do not have one, so...

**[23:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1415s)** Check from here. Oh, [laughs] the NPM, the NPM package name typescript-go is only a placeholder security package,

**[23:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1431s)** so I use the real preview compiler that provides the tsgo binary. Well, that, that was probably a good idea.

**[23:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1438s)** Uh, script tsgo --noEmit. Uh, let's see.

**[24:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1445s)** bun exec. tsgo not found. Okay. Uh,

**[24:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1456s)** okay, type, type check. Uh, bun run typecheck

**[24:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1466s)** Okay. Set up VS Code to use TSGo,

**[24:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1474s)** vtsgo-lsp. Will it work? Maybe.

**[24:43](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1483s)** Let's see. So there's two settings it needs to set. It has to set it to TSGo enabled and also to the local. I mean, the local only if you want to use, uh, the native service.

**[25:02](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1502s)** That's all you need, just the configuration.

**[25:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1505s)** Yes, that, that I need.

**[25:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1509s)** It's probably not installing it.

**[25:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1515s)** There we go. Native preview. That's it. Okay, I did install that.

**[25:27](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1527s)** Do I need to reload the window? Most likely.

**[25:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1536s)** TSGo.

**[25:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1540s)** Okay.

**[25:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1541s)** Okay, maybe it worked. Then let's go here and...

**[25:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1549s)** You can use AI. I think you can just tell it to point it to the repo and tell it to set this up.

**[25:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1555s)** Yeah, I should be able to do that.

**[25:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1559s)** Yeah.

**[26:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1561s)** But also there is a nice, uh... "Will not be loaded if files are specified in command line.

**[26:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1586s)** No config to skip this error." What?

**[26:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1589s)** Feed it, feed it to the agent. Using the market.

**[26:43](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1603s)** I'm gonna feed it to the agent in a minute.

**[26:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1615s)** It's

**[27:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1645s)** Bun that gives issues. Probably, maybe not. Yes, it is Bun.

**[27:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1656s)** Then let me stop this. Uh, select the tsconfig to configure this one. This other is a package.json. Installing dev dependencies.

**[27:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1671s)** Select all. What is this? Uh.

**[28:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1696s)** That's VS Code. That's fine. Okay, this needs a lot of work.

**[28:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1718s)** Uh, do we have the Effect plugin installed? Oh, gosh.

**[28:52](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1732s)** Where is this coming from? Who knows? [clears throat] Okay, okay, okay. Uh,

**[29:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1741s)** bun install. Okay, that's installed. Uh, let's see if it catches anything. Import Effect from effect.

**[29:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1760s)** From effect. 100. No, that's a dangling effect. That should be...

**[29:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1775s)** You need to do the post install for the language service to be connected.

**[29:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1782s)** I think I've done that. You mean the prepare one?

**[29:47](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1787s)** Yeah, that's the one. Mm-hmm.

**[29:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1790s)** Yeah, I did. Um, maybe I need to reload-

**[29:56](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1796s)** Yeah

**[29:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1798s)** ... reload after that. Yes, that was easy. The Windows solution just restart it.

**[30:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1807s)** Okay, so we have it. Uh, and now,

**[30:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1817s)** now we want to... We have some diagnostic severity to suggestion, warning, uh, and so on and so forth For AI, we would like to turn everything into an error so that the, um,

**[30:39](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1839s)** the LLM cannot, cannot pass, cannot accept code that has any remote resemblance of an error. So this is,

**[30:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1853s)** uh, project where we will use AI a lot. We want all diagnostics available for--

**[31:08](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1868s)** to be set to error. [door squeaking]

**[31:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1911s)** I said I should switch from tsconfig. Whatever, fine.

**[32:03](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1923s)** What is the model doing? Wow.

**[32:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1957s)** So it did update the tsconfig. It did not.

**[32:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1965s)** Oh, I'm updating the tsconfig. Okay.

**[32:56](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1976s)** Do you want to use the Effect Solutions?

**[33:00](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1980s)** No. No. No. Uh, and that, that's another interesting point. Uh, the Effect Solutions, uh, there is a website called effect.solutions.

**[33:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=1994s)** It's a really nice website. Uh, Kit Langton did this.

**[33:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2001s)** And it's kind of a quick start to use Effect in an, in an AI project, and it does install the language service and strict policy defaults and so on and so forth.

**[33:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2013s)** But then it uses, uh, a CLI to give the model access to the Effect repo,

**[33:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2021s)** and the model needs to know how to use the CLI.

**[33:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2025s)** Mm-hmm.

**[33:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2026s)** So it's kind of a dog biting its tail.

**[33:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2030s)** I think the CLI, it uses more for the... to access basically what is in this documentation. For what's in the website that is exposed for CLI for Effect Solutions, not the repo.

**[34:00](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2040s)** Yes.

**[34:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2041s)** They use this, uh, link.

**[34:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2045s)** Yes, but-

**[34:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2046s)** Links or something

**[34:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2046s)** ... there, there are some markdown files, but it, it doesn't work as well.

**[34:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2055s)** Mm-hmm.

**[34:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2055s)** And if you actually read at some point, it says you should actually just clone the repository.

**[34:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2064s)** Okay. This, this looks exactly what I had in mind. So we have all the diagnostics set to error,

**[34:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2072s)** which is good. It's exactly what we want.

**[34:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2077s)** Reload window. Okay. I also want to-

**[34:47](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2087s)** Format on save

**[34:52](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2092s)** ... format on save to true just because it's annoying otherwise. Okay. We're at a good point. Uh, commit

**[35:03](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2103s)** current. Commit current. Oh. Before I forget. Now I wanna add effect-smol as a subtree.

**[35:27](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2127s)** Okay. It's committed. Good. Now create a .repos folder and add as a git subtree without history,

**[35:43](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2143s)** squashed, uh, in .repos/effect. Who knows if it's gonna be able to do it.

**[36:04](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2164s)** Repos. At least it did okay here. Why is it trying to...

**[36:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2174s)** Okay. Okay. We have it. Let's just check git log. Yep. It did add it.

**[36:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2192s)** Okay. And now we are at the point where we can start to do our research. For example, we said we want to create an HTTP API.

**[36:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2204s)** I would clean up this, open a new session to avoid context pollution.

**[36:52](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2212s)** You have access to the Effect .repository at repos. Actually, let's do something else before we want...

**[37:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2226s)** We wanna set up an AGENTS.md. Set up an AGENTS.md listing the commands available, like bun run typecheck,

**[37:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2241s)** and specify that you have access to the Effect repository at .repos/effect, and you should use that to extract

**[37:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2256s)** best practices, look at how things works, et cetera.

**[37:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2271s)** Now, the AGENTS.md, now we're gonna get an initial prototype. As you work in the project, you're gonna evolve that. You're gonna add more commands to it. You're gonna add rules when you spot that some bad patterns are created in code.

**[38:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2291s)** One thing we have not set it up yet is a linter. Uh, linter is gonna be an essential piece of the back pressure loop that helps the model drive in the right direction.

**[38:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2305s)** If you want a, a kind of fully working setup, uh, I have a repository of mine that I use for fun, which is called Accountability. Uh, in this repository, you can find, um, a lot of things, but for example, I have an ESLint config with a lot of

**[38:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2330s)** custom rules, and those are, like, arbitrary. For example, I don't want the model to do an explicit type assertion on things. I want the model to use schema to check for the shape.

**[39:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2346s)** I have rules prohibiting the usage of X as Z.

**[39:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2351s)** I have rules prohibiting the usage of any, of unknown.

**[39:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2356s)** Basically, I'm trying to avoid the model to do dumb stuff that I realized it was doing in my code.

**[39:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2364s)** Any is, like, easy to disable, but type assertions, I think no, right? Like, you can't tell TypeScript config to-

**[39:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2370s)** No

**[39:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2371s)** ... ban as, yeah.

**[39:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2372s)** Yeah. The same for unknown.

**[39:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2374s)** Yeah. Unknown, yeah. As unknown or something, yeah.

**[39:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2377s)** And the funny thing is, initially, I banned unknown because I wanted the model to not do as unknown as X. It found that never is a bottom type, so you can do as never as X. [chuckles]

**[39:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2390s)** I was like, "Okay, then I, I'm gonna ban as," and, and now it's doing better.

**[39:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2397s)** Uh, okay. Let's see what it created. Okay. This is... Sure.

**[40:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2405s)** Use Bun. Okay. Available project commands. That's fine. Test watch. Hmm. This is gonna create issues, I already know,

**[40:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2417s)** 'cause the model is gonna try to run this and get stuck. Same with dev servers.

**[40:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2425s)** Effect reference repositories, good. Look at the... for repository-specific guidance. Okay, that's enough of a start. Mention in the AGENTS.md that you should never, ever try to run commands,

**[40:48](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2448s)** commands in watch mode. For example, you are not allowed to run

**[41:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2461s)** or a dev server. Otherwise, it's gonna try to run the dev server as the first thing and get stuck.

**[41:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2478s)** Okay. What I like about OpenAI models is that they are way more concise compared to Anthropic models. The same task with Opus would have probably wrote two hundred lines of AGENTS.md.

**[41:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2494s)** But that's good. It's enough for... It's enough as a start.

**[41:39](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2499s)** So we are back to square zero. We said we wanna create an HTTP API. I know nothing about Effect,

**[41:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2509s)** so I would like to create an HTTP API that should

**[41:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2519s)** have OpenAPI documentation and typesafe client generated by default. Explore the Effect repo for patterns on how

**[42:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2541s)** to do this. Save your research into patterns/httpapi.md

**[42:39](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2559s)** Ask me any question you need. Again, I'm, I'm starting from the perspective that

**[42:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2573s)** I have no idea how to do this in Effect

**[42:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2579s)** Do you tend to use, uh, plan mode in OpenCode, uh, or not really?

**[43:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2585s)** No, I, I find plan mode to be...

**[43:10](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2590s)** Like, the issue with plan mode is that the, the model has crippled access to tools,

**[43:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2598s)** so it cannot easily do the same things that it does outside of plan mode.

**[43:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2604s)** Um, so not... I don't make heavy usage of it. I usually do what's called spec-driven development, in the sense that the first task I do with the model is I discuss with the model how to create a spec for something.

**[43:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2620s)** Then the spec is persisted as a markdown file, which is effectively my plan,

**[43:47](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2627s)** and I tell the model then to implement, uh, that. Usually, the, the second step I do in a Ralph loop, 'cause you've seen I already restarted OpenCode a few times to clean up the context window.

**[44:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2641s)** Doing this manually is boring, and you u-usually end up reusing the same context window for multiple things, and it's gonna just deoptimize the model at some point 'cause the context window is limited.

**[44:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2656s)** You're gonna push a lot of information in, and the earlier information is gonna confuse the, the model for the later information. So I use a very simple bash script that

**[44:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2669s)** tells the model, pick up a small task, implement a small task, and then exit, and I run that in a loop.

**[44:39](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2679s)** It's funny how with, with AI, many times less is more.

**[44:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2684s)** You can have very complex architectures around context management and so on and so forth. At the end, the dumbest thing ever ends up working better.

**[44:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2695s)** And we are doing research by ourselves, and it, it looks like

**[45:02](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2702s)** there's actually very good margins of improvement, uh, by reducing the number of tools that the model has access to. For example, we have been experimenting with a coding agent that has a single tool call, which is called execute, and it can execute arbitrary TypeScript code, including calling bash through TypeScript.

**[45:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2726s)** And in that scenario, the model doesn't even have access to a patch. It cannot change files directly. It has to write a TypeScript file that changes the f- the code, and then it ends up doing TypeScript transformers, AST-based transformations.

**[45:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2744s)** It's like, it's fantastic how you reduce the things that the model can do, and it, it does better. So let's see. Save the research to HTTP API. Good. Main conclusion.

**[45:56](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2756s)** For this repo, the strongest default Effect pattern is to define the shared HTTP API. You're absolutely right.

**[46:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2765s)** Derive OpenAPI from it. Mount the docs. Okay.

**[46:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2778s)** OpenAPI generation only when you need generated client artifacted. We don't know. We don't, we don't need that. One question before I implement anything further. Do you want the primary pattern here to be shared HTTP API with HttpApiClient.make?

**[46:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2798s)** No. Uh, I am fine with a shared HTTP API.

**[46:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2810s)** I don't need a committed client in the repo itself.

**[47:00](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2820s)** Let's see what it did here. For this workshop repo, the best part... Okay. This give you relevant upstream files.

**[47:12](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2832s)** Good. It looked at tests. Nice. Okay, this looks like a decent

**[47:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2851s)** enough. We should probably tell it what we want

**[47:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2856s)** to do. Um, but this is just generic patterns that we're gonna use as reference.

**[47:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2864s)** So list the files in patterns in the AGENTS.md so the agent has context of their

**[48:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2881s)** existence. Model does not care about grammar. And I feel like w-

**[48:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2891s)** many people, uh, raise the point that a model is not good at something if it d- if it doesn't do good by default.

**[48:22](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2902s)** I don't think there's anything more wrong with that statement. The model is good when it can operate a large scale code base using patterns, and it doesn't fail at scale.

**[48:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2916s)** The zero to one problem is not really... It's a problem for the first ten days or ten hours, depending on what you're building.

**[48:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2925s)** And Us programmers, if our job is not to write code,

**[48:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2934s)** our job should be to set up the repositories in ways that the models can act good on it. So what I'm doing now is like most of what I do when I operate a coding agent at scale in a code base, even if the code base has no concept of AI.

**[49:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2957s)** Like if I start in a project that is brownfield, code base existing from five to 10 years, no context, set it up, the first thing I do is let the model explore the code.

**[49:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2968s)** Clone the main libraries that are used. If you're using a framework like TanStack or so on and so forth, clone the code of TanStack Router. If you're using Svelte, clone the code base of Svelte.

**[49:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2984s)** Ask the model to generate best practice files and so on and so forth. Once you have all of it, the model is gonna be much more, uh, efficient.

**[49:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=2994s)** So now that we have a little bit of context on HTTP APIs, we can start implementing one. Uh, I do wanna check something quickly 'cause I'm using Bun and I'm using Vitest.

**[50:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3009s)** Uh, there's a Vitest run. Does Vitest run actually uses Bun as the runtime, or does it use Node?

**[50:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3028s)** 'Cause if I recall, there was a flag that I had to pass to Vitest to let it use Bun, and I don't want our test setup to differ from our, uh...

**[50:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3046s)** What is it doing? Uh, no. Add to Vitest [laughs] that it should ignore anything in .repos. It was running the Effect tests that it found.

**[51:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3071s)** Yeah, there was no Vitest config whatsoever. Good.

**[51:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3089s)** Add to the test something that uses a Bun API.

**[51:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3102s)** I feel like I did it here, so I should have

**[51:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3111s)** test Vitest run. No? Okay. Was I using Node? Probably.

**[52:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3133s)** No, it... You should expect it to be defined.

**[52:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3141s)** 'Cause now it did one of the classical mistakes. It had to make the test pass. It changed the test to make it pass.

**[52:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3161s)** No.

**[53:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3194s)** Wow.

**[53:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3221s)** Okay. Okay, it did it. Let's now begin our HTTP API implementation.

**[53:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3237s)** So we want to implement an HTTP API following the patterns at

**[54:10](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3250s)** patterns/httpapi.md. We want the API to,

**[54:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3259s)** um, expose a to-do functionality where you can,

**[54:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3271s)** one, create to-dos. Description. Title, description. Ah Two, update todos.

**[54:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3294s)** Change title, et cetera. Three, flag a todo as done or not. Four, list todos.

**[55:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3313s)** Uh, should have done something else. Discuss the plan with me and create a plans/todo-api.md.

**[55:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3329s)** So here I'm telling the LLM to read the pattern file that we created before, where it's gonna gather generic knowledge about the Effect ways of doing things.

**[55:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3344s)** It still has access to the original code base of Effect if it wants to, but now I'm creating a specific plan

**[55:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3354s)** to implement the API that I would like to, uh, that I would like to implement.

**[56:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3390s)** Drafting a plan. Okay. Creating a todo shape.

**[56:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3415s)** That's fine. Initial storage strategy. Okay, let's do something different. For storage, use Effect SQL and, um, SQLite

**[57:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3438s)** store. Uh, explore the Effect repo for how to do that and create patterns,

**[57:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3453s)** uh, patterns/sql.md. Okay, I realize we need a persistent strategy, and I don't have a persistent strategy.

**[57:52](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3472s)** I know that Effect has some SQL thing,

**[57:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3477s)** and again, I'm using the same process where I first generate some patterns for it.

**[58:08](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3488s)** And this is also useful because you may wanna use something from Effect, but you may not wanna use everything from Effect. So if we were to push all the patterns in your repository by default, you would end up using everything from Effect even if you don't want to.

**[58:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3505s)** This is kind of self-select, uh, so you can pick and choose whatever you wanna use.

**[58:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3514s)** Especially in brownfield projects, this is very important because you don't wanna refactor everything you already have.

**[58:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3525s)** For example, here I could have picked Drizzle to do the persistence just as well.

**[58:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3535s)** What are your thoughts on potentially, uh, using GitHub trees or something for patterns and, uh, other reusable components, even the AGENTS.md maybe, so that we can use when we start with a project immediately and don't-

**[59:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3549s)** Most likely we're gonna develop some kind of CLI where

**[59:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3555s)** you can prefetch some patterns that are already available and still let you pick and choose. And we also want to automate this kind of process of exploring something, create patterns out of it, 'cause the patterns that we have as best practices might not exactly fit your needs.

**[59:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3577s)** So you would still maybe update them as a, as a second step.

**[59:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3582s)** Also, the model I use may not be as good as the one that you use, like it also happens. Uh, for example, like the PRs that are submitted to OpenClaw, you go and you read the code, like some of them are just like use the free version or, or like the box version of any model.

**[59:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3598s)** And the code it generates, all of the documentation, everything it generates is not as good as the one that you use. So it's... I was also going to ask like, like what if the, the framework library authors are providing not like skills like or like solver mode, but this kind of like pattern libraries like Effect solutions, but

**[1:00:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3615s)** officially like, uh, distributed by the package co-located?

**[1:00:22](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3622s)** I feel like generally it's a good idea, but there are some caveats to that. For example, even the AGENTS.md standard-

**[1:00:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3630s)** Yeah

**[1:00:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3631s)** ... is kind of not a standard because the way you prompt Claude and the way you prompt GPT is different. For example, you've noticed I never wrote anything in uppercase.

**[1:00:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3645s)** Uh-huh.

**[1:00:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3646s)** If I were, if I, if I was using Claude, I would write a lot of stuff in uppercase The reason is GPT gets scared if you scream at them, uh, at it.

**[1:00:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3657s)** I don't even know how to call the model. And, uh, if you scream at it, it's gonna de-optimize and then be passive and, like, agree on everything. That is not what you want.

**[1:01:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3671s)** Uh, with Claude, if you scream at it, it's gonna pay attention to that specific sentence.

**[1:01:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3678s)** So that comes also in these shared patterns. I feel like the patterns should be almost generated with the model you use versus being off the shelf. Now, we can do that for, like, the top three frontier models.

**[1:01:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3695s)** All the GPT family is very similar, 5.3, 5.4, 5.2. There are-- There are not so many differences. Opus, Sonnet, and Haiku are also very similar. So ideally, we can

**[1:01:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3710s)** have the CLI where it, where it says, "Which model do you use? Okay, I'm gonna optimize the context for this versus the context for that." And it's annoying because you would obviously like to have a standard. [laughs]

**[1:02:03](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3723s)** I wouldn't want to maintain it, uh, as well. So yeah.

**[1:02:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3726s)** Yes. Yes. [laughs] It's very painful to, to maintain this stuff.

**[1:02:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3731s)** Maybe you can treat it a, as a derivative so that you have, like, the curated patterns for certain things in a non-specific way, and then by each model, you turn them into useful patterns.

**[1:02:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3744s)** Our approach is to make the code as good and self-explanatory with examples and everything that any model you use can generate those.

**[1:02:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3754s)** Mm-hmm.

**[1:02:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3754s)** And then the CLI would generate them on the spot-

**[1:02:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3757s)** Right

**[1:02:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3757s)** ... for the model you use. That's one approach. It may fail, and in six months we provide patterns for everything and just tell you, "Please use either one or two."

**[1:02:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3770s)** Another very interesting argument is fine-tune an open source model to use Effect patterns by default.

**[1:02:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3777s)** We thought of that.

**[1:02:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3779s)** It's like a sub-agent to audit and, like, make your code base ready for Effect v4.

**[1:03:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3786s)** Kinda. Okay, let's see. Uh, update the HTTP. No.

**[1:03:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3798s)** If you want the next step for me to update... Yes,

**[1:03:23](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3803s)** do that. This is the annoying part of GPT models. They are gonna ask constantly for input from you to continue. Opus would have just done it.

**[1:03:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3816s)** But sometimes it does it wrong, and you have to, like, do it three times, and then your session will be-

**[1:03:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3821s)** That's why I use GPT-5.4. [laughs] Well, I'd like some sort of fusion and, you know, an inbred fusion of Anthropic models and OpenAI models so that it doesn't ask me all the time.

**[1:03:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3835s)** 'Cause GPT usually, especially in complex tasks, takes its time, but at the end, the output is good. Uh, with Opus is right. Sometimes it, it likes to take these shortcuts, and the funny thing is, if you let one slip,

**[1:04:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3855s)** it's gonna repeat. Like, if you let one any slip in your code base, and if you have Opus, it's gonna do as any all the time. It's like, "Oh, I can do this.

**[1:04:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3864s)** Let me do that for everything. I need this to compile. Let's remove the code."

**[1:04:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3869s)** And you can then do the linter.

**[1:04:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3871s)** Yes. That's why in, in this project and in accountability, I was using Opus, and I have a lint file of thousands of lines of code to prohibit any shortcut.

**[1:04:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3884s)** I can start implementing this next? Yes, please.

**[1:04:48](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3888s)** I feel like we've spent enough time. Yeah, let's see what it does.

**[1:05:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3907s)** See, it's, it, it's correctly looking up in the Effect repo

**[1:05:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3916s)** in the AI docs for, uh, ideas. This most likely is gonna take a little bit,

**[1:05:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3937s)** which is positive.

**[1:05:39](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3939s)** Do you use anything for schemas so, so to support target schema generation, uh, when you use AI

**[1:05:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3951s)** to model your domain?

**[1:05:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3953s)** Kind of.

**[1:05:56](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3956s)** It's a bit more...

**[1:05:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3957s)** In some projects, it was using schema by default, and I didn't need a lot of, uh, back pressure for it.

**[1:06:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3969s)** Sometimes... Yes, one example is the, is, is the rule in...

**[1:06:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3984s)** In accountability, I have this, yes, lint rule,

**[1:06:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=3991s)** SQL. Custom ESLint rule to ban SQL type because it would write an SQL query. It would write an interface, and it would just...

**[1:06:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4009s)** This is the exam- exact same thing as casting.

**[1:06:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4015s)** And I had to ban this pattern fully.

**[1:07:00](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4020s)** And it's using type parameters with SQL template literal provides no runtime validation. Use SqlSchema.findOne. And you see that the,

**[1:07:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4029s)** the rule ends up suggesting to use SqlSchema.

**[1:07:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4038s)** So I'm more or less just watching what the model produces, and if there's something I don't like,

**[1:07:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4048s)** I end up writing lint rules to prohibit that specific pattern.

**[1:07:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4053s)** For example, in, in schema, many times it would, for example, have a user ID as a string,

**[1:07:43](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4063s)** and then it would have an- another ID as a string, and you would, of course, have no type safety whatsoever, and the code would try to pass one into the other.

**[1:07:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4073s)** So I would force all identifiers to be branded types, and I would then prohibit the usage of typecasting 'cause otherwise it would do, like, this requires a user ID.

**[1:08:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4086s)** Let me do as UserId. And it's like, eh, it's pointless. [laughs] You should validate the data. So I would ban, uh, the usage of as and force them to use, um, constructors.

**[1:08:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4099s)** So instead of doing 100 as UserId, UserId.make

**[1:08:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4105s)** or prohibit usage of constructors in places where you should do validation. For example,

**[1:08:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4113s)** one case where-- that, that I found was it would do the, the API layer as plain strings

**[1:08:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4121s)** and then use constructors inside the handler to create the objects, defeating the purpose. Then I would write rules for the model to write validation directly in the schemas so that I was basically saying, "If you use a constructor inside the handler, most likely you're, you're wrong.

**[1:09:03](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4143s)** You should improve the starting schema to provide the validation at the edge." It's kind of babysitting a junior developer, uh, with a knife running through the kitchen

**[1:09:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4156s)** instead of a kid running through the kitchen with a knife.

**[1:09:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4160s)** Okay, this is still going.

**[1:09:23](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4163s)** Michael, you said that you usually use both, uh, Codex and, uh, Claude. How do you, like, decide, like, when I should use Codex and when I should use Claude?

**[1:09:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4175s)** I... Both models are exceptional. Sometimes one model drives you nuts,

**[1:09:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4184s)** and you try the other. There's not much of a rule. Uh, lately, I tend to use more OpenAI models because I don't really like to be restricted on the harness that I can use.

**[1:09:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4199s)** What do you mean by harness?

**[1:10:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4201s)** Uh, the CLI itself. Uh, I wanna use OpenCode. I wanna use my own TypeScript files that interact with the AI SDK natively, and I'm prohibited from doing that from Anthropic.

**[1:10:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4219s)** So up until a few months ago, when this was allowed, I would use mostly Opus.

**[1:10:27](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4227s)** When they enforced their policies against, uh, OpenCode, I switched to OpenAI models, and now I'm most of the time just using OpenAI model- models.

**[1:10:39](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4239s)** There are some small edge cases. For example, when you do UI, Opus is much better than Codex.

**[1:10:48](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4248s)** So for... There are some specific things where one is clearly better than the other, but for most of the tasks, they are, they are the same. I just had some experience, for example, where GPT

**[1:11:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4266s)** thought for half a day on a, on a, on a bug that I had and went nowhere, and Opus one-shotted the solution. But I had the opposite experience too.

**[1:11:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4275s)** So [chuckles] it's very hard to know, uh, which one is which.

**[1:11:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4281s)** You can fall back, you know, like, uh, start with one, and if it fails or takes too much time, then kill it and, uh-

**[1:11:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4288s)** You could

**[1:11:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4289s)** ... dramatically try. [laughs]

**[1:11:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4290s)** You could. You could. You definitely could. Okay, let's see what, what, what is this creating. Uh, okay. It created an SQL client.

**[1:11:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4302s)** The layer looks correct. Uh, has migrations. It decided to

**[1:11:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4317s)** inline the migrations. Okay, that's a valid choice.

**[1:12:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4335s)** Okay. It correctly provided the SQL live layer

**[1:12:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4344s)** to the migration layers. This feels like duplicated.

**[1:12:39](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4359s)** There is clear duplication between these two.

**[1:12:43](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4363s)** I use, uh, Knip for this stuff, like when it creates multiple things that are doing the same thing, and it's not importing it to another thing. It's also a way to fight with the slop

**[1:12:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4378s)** Sometimes you refactor and it leaves one code in place, and it's like never exported, never used in the same file. It catches it up quite well.

**[1:13:08](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4388s)** Okay, good to know. Uh, we are... In our experimentation, another thing we're doing is we're using semantic code search.

**[1:13:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4398s)** Oh, yeah, yeah.

**[1:13:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4399s)** 'Cause we've noticed that a lot of times the model re-implements the same features because it doesn't find it.

**[1:13:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4405s)** Yes.

**[1:13:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4406s)** And with semantic code search, it finds it.

**[1:13:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4413s)** But okay, here's there's a duplication here. I'll probably tell it that there is a duplication at some point.

**[1:13:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4422s)** Wanna check the API. Exactly, you see it's using plain strings for identifiers.

**[1:13:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4430s)** So one of the future things that we might wanna, uh, that we might wanna do is to tell it to use branded stuff.

**[1:14:04](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4444s)** Okay, TodoNotFound, it added a schema annotation to flag that TodoNotFound should be a 404.

**[1:14:22](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4462s)** This looks decent. Uh, I don't understand why it sometimes creates

**[1:14:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4469s)** structs instead of classes. I personally prefer to use classes.

**[1:14:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4476s)** So I would, in the future, um, either create a best practice to prefer classes or, depending on how strict I want, create a lint rule to prohibit usage of Schema.Struct in specific files and stuff like that.

**[1:14:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4495s)** For now, it's obviously, it's fine. Doesn't need to...

**[1:15:00](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4500s)** Is it not something already part of the LSP, uh, to prefer classes for schema?

**[1:15:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4507s)** Not sure. There might be, but it's not flagging anything here, so... And the LSP is on.

**[1:15:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4519s)** Lint all the files. Lint with what? We don't have a linter in place.

**[1:15:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4532s)** Good point. We also do not have, um, formatter in place.

**[1:15:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4538s)** Uh, let's ignore for now. Uh, let's see.

**[1:15:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4558s)** Okay. Client with a base URL. That's good.

**[1:16:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4567s)** We have the live handler. Server. Index is just exporting everything.

**[1:16:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4585s)** The index.ts should probably run the server instead of exporting everything.

**[1:16:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4600s)** Do that in a condition checking that the file is main, so it doesn't

**[1:16:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4615s)** run when you import the file. I also created some tests.

**[1:17:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4633s)** Do you have some global AGENTS.md file?

**[1:17:16](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4636s)** No. No. What is, what is doing here?

**[1:17:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4653s)** It created an arbitrary withHttp to run an effect.

**[1:17:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4664s)** makeTestHttpLive. Okay, it's one way.

**[1:18:00](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4680s)** Do the test actually pass? bun run test. I'd be surprised. Wow.

**[1:18:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4689s)** Uh, is there a start command? Add a start command to start the API server, and tell me where to find

**[1:18:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4706s)** the OpenAPI docs. Okay.

**[1:18:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4721s)** It really likes this pattern. As a future thing, I would probably just tell it to use it.layer instead of

**[1:18:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4731s)** using the withRepository and with thing. But let's see if, if at least it works

**[1:19:03](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4743s)** bun run start. Good. Way of listing todos.

**[1:19:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4772s)** Let's check the OpenAPI. Good. There is an OpenAPI

**[1:19:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4777s)** spec created. This looks decent as a first.

**[1:19:48](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4788s)** It shows the schemas properly. Good. Okay, then let's... Let me...

**[1:20:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4801s)** It did create a database here. Let me maybe gitignore

**[1:20:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4809s)** the full DB. DB, todos.db-wal, todos.db.

**[1:20:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4820s)** Todo, I guess, because-

**[1:20:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4826s)** Todo, you're right.

**[1:20:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4836s)** It won't save it like that.

**[1:20:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4838s)** Yeah. No longer able to write anything by hand.

**[1:20:51](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4851s)** Yes. Okay, let's actually clean up the tests a little bit.

**[1:21:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4867s)** So clean, uh... You see, I'm fooling myself in wanting to use the same session over and over again.

**[1:21:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4878s)** That's when Ralph loops are really useful. We created a lot of mess.

**[1:21:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4889s)** You.

**[1:21:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4890s)** You created a lot of mess in tests.

**[1:21:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4895s)** Clean up everything. This should be the cleanest code you've ever seen, not like the crappy Python code you've been trained on.

**[1:21:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4918s)** Do not use patterns like... Simply use it.layer with layer.

**[1:22:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4940s)** And put utilities in their own folder. No offense to Python developers, of course.

**[1:22:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4950s)** Probably a better approach is to create patterns for it.

**[1:22:36](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4956s)** Probably. Now, now I'm winging it. I'm gonna see if it's able to do it. Uh, if it does, once it's done, I'm gonna create a pattern from it. But yes, that would have been a good idea,

**[1:22:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4970s)** which is why automating the process is very important, 'cause we are lazy. Like now, I was so lazy that I didn't wanna create

**[1:23:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4981s)** a pattern for it. Maybe I'll use test utils layers. Maybe, maybe.

**[1:23:12](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4992s)** So c- can you, can you explain what's bad, the, so bad pattern there? Is the... Yeah, I'm not very familiar with the-

**[1:23:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4997s)** Oh, the bad pattern?

**[1:23:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4998s)** Mm-hmm. Yeah.

**[1:23:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=4999s)** It basically created a, a function to provide a layer

**[1:23:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5006s)** to an effect. It built the layer manually.

**[1:23:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5012s)** It wrapped everything in Effect.scoped, which is gonna close the layer once this is done.

**[1:23:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5021s)** And my guess is that it did this because this pattern is actually used to test some layer internals in the code base, but it's completely unnecessary here.

**[1:23:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5035s)** But if you look at the file, even without knowing

**[1:23:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5039s)** details of Effect, it stinks. There's... Something's not right. Now it cleaned it up, so

**[1:24:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5053s)** when you see something that isn't e- doesn't look right, usually just ask the model, "Why you did that? Is there any alternative?"

**[1:24:23](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5063s)** And in this case, I knew that to provide a layer in tests, we should just use it.layer,

**[1:24:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5069s)** so I kind of skipped that. But in reality, I would have... If I didn't know this, I would have d- discussed with the model that I didn't like to see that repeated thing all over.

**[1:24:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5084s)** And sometimes it's necessary. Sometimes you're wrong and the model is right. That's the way to do it.

**[1:24:52](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5092s)** In this case, it was completely unnecessary.

**[1:24:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5095s)** Do we have describe.layer as well or not really?

**[1:25:00](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5100s)** Um-

**[1:25:02](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5102s)** It's [inaudible]

**[1:25:03](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5103s)** ... no, I think we have it. the... We have it.describe

**[1:25:09](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5109s)** So you would, you would do it.layer as a top

**[1:25:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5114s)** thing, pass the layer, like layer, whatever. Then

**[1:25:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5124s)** in the closure, do it.describe. Could probably also add an it.describe as a short.

**[1:25:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5137s)** Models don't care about verbose code. Why should we make it less verbose?

**[1:25:43](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5143s)** But does it help do any cleanups between tests?

**[1:25:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5146s)** Yes.

**[1:25:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5146s)** So if we do it in the top level, it will poison the other tests.

**[1:25:53](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5153s)** Yes. Yes. But you can do it per test still.

**[1:26:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5161s)** Now, it does poison the other tests.

**[1:26:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5171s)** I mean, the other alternative is that you just, uh, provide-

**[1:26:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5173s)** The other alternative is you provide it.layer at every test.

**[1:26:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5179s)** The reality is whenever you're using a database, in this case it's SQLite, so the argument is kind of moot. But if I were to use a Postgres in a project where you have hundreds of file or hundreds of tests, spinning up a Postgres instance per test is gonna make your test runtime-

**[1:26:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5200s)** Two days

**[1:26:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5200s)** ... two days maybe. So usually what I end up doing

**[1:26:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5205s)** is I end up making tests that are... that can run, that do self-cleanup. Like for example, I run a test within a transaction, and I roll back the transaction as soon as the test finishes so that they are kind of atomic by the fact that they don't leak that.

**[1:27:07](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5227s)** It would be another pattern that we can tell the, tell the model to, to do. It would be a matter of creating the transaction and the rollback.

**[1:27:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5237s)** But there's, there's alternatives and...

**[1:27:23](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5243s)** So, and how, how does the model know about the, the Effect library, I mean, related to... Is it using Context7 or something like this? Or is it, are you just relying on the model's knowledge about the library?

**[1:27:33](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5253s)** No. We added the re- the Effect code base-

**[1:27:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5257s)** Ah, I see

**[1:27:37](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5257s)** ... in a repository folder. We created an AGENTS.md-

**[1:27:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5262s)** Yes

**[1:27:43](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5263s)** ... that references the, the Effect repo. And then for the features we wanted to use, we asked the model to create patterns by looking at the repo, investigating how things are done in the repo

**[1:28:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5281s)** as kind of general knowledge. In this case, we did one for SQL, we did one for API. Now the good point is in this session we have best practices about testing, so let's create patterns/testing.md.

**[1:28:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5301s)** It should include all the best practices of testing Effect-based code, including usage of it.layer,

**[1:28:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5321s)** year, et cetera. And also update... I'm gonna queue that AGENTS.md to reference all the patterns in patterns.

**[1:29:02](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5342s)** And the next thing that you would do to automate the flow is, for example, OpenCode allows you to create slash commands. Claude Code allows you to do the same.

**[1:29:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5354s)** You optimize for slash new pattern, whatever you want, and, um-

**[1:29:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5361s)** Would a skill, for example, can discover it on its own or-

**[1:29:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5364s)** You can create skills and tag the skills.

**[1:29:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5368s)** Uh, skills are very useful for these kind of things. Uh,

**[1:29:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5374s)** I'm kind of against skills in general, not... For these things, they are ideal, but many people think that just by adding a skill, you're gonna make the model good at React.

**[1:29:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5386s)** You're gonna make the model good at Next.js. The reality is if you put a skill for every single Next.js internal, you're gonna pollute the context and not get anywhere.

**[1:29:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5397s)** So skills have a very good use case, which is this kind of use case, and I guess they are more general than slash commands. So I tend to do slash commands because I tend to use a single coding agent.

**[1:30:12](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5412s)** But definitely if you are, for example, in a team where everybody's free to use their own agent, maybe some people use Cursor, some people use OpenCode, some people use Claude Code, skills are a good baseline.

**[1:30:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5429s)** Let's see, patterns testing. Use @effect/vitest for all Effect-based tests.

**[1:30:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5438s)** Use it.effect. Use it.layer. Avoid custom wrappers

**[1:30:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5445s)** that call Layer.build. This is a very specific rule. Now, a friend of mine told me whenever you, you, you read a rule book, a legal rule book, or you find those specific rules that are just like when you enter a pub and it's like, "Don't do skateboarding on top of..."

**[1:31:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5465s)** And you ask yourself, "Why does this rule exist?" Because somebody did that.

**[1:31:10](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5470s)** Why does this rule exist? Because the model did that.

**[1:31:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5475s)** Why this pattern? Okay. You see relevant files. They're all linked.

**[1:31:22](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5482s)** Yeah, they need to be, like, maintained. That's the file references that you store?

**[1:31:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5488s)** Yes, and there's a friend of mine who's writing, um, a linter plugin that checks for existing references.

**[1:31:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5498s)** Oh, yeah.

**[1:31:39](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5499s)** So whe-when you add, uh, when you change code, it runs the, in the CI and says, "Hey, this reference is broken."

**[1:31:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5509s)** Yes. Also sometimes because of relative path, they give this absolute path-

**[1:31:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5514s)** Yes

**[1:31:55](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5515s)** ... to the file, and this is your name. [laughs]

**[1:31:56](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5516s)** Yes.

**[1:31:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5518s)** So you just-

**[1:31:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5518s)** The full-

**[1:31:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5518s)** Yeah, yeah

**[1:31:58](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5518s)** ... [laughs] /home/, whatever. Yeah, yeah.

**[1:32:03](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5523s)** I guess another approach you can use is that you actually write tests for your patterns,

**[1:32:10](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5530s)** if you treat them as their own artifacts, and then you can keep evaluating them.

**[1:32:15](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5535s)** How would you write a test for a pattern?

**[1:32:18](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5538s)** With a program. Like, you, you have the pattern and then a test.

**[1:32:23](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5543s)** Oh, you mean actually write a file?

**[1:32:25](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5545s)** You use it. You use the pattern in the test and then evaluate the results of what you expect to be it work and compile and...

**[1:32:35](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5555s)** Feel like that could be a way. Sometimes the code that is inside the patterns is not really executable.

**[1:32:44](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5564s)** Mm-hmm.

**[1:32:47](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5567s)** I guess it, it has pros and cons.

**[1:32:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5569s)** Mm-hmm.

**[1:32:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5569s)** It's definitely an interesting idea. For example, maybe with a, with an additional tag like TS execute these

**[1:32:59](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5579s)** to flag which of the patterns you actually want executed or, like, references which files you want to be referenced. 'Cause sometimes it mentions files as examples. For example, if you write this feature, use the file called ABC, and that's not a concrete reference,

**[1:33:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5600s)** so you don't want your program to fail because it read that, um-

**[1:33:24](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5604s)** Maybe you can use it in just by

**[1:33:28](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5608s)** triggering, uh, have a command using your pattern then to actually write code as part of the test, and then you evaluate the output that it is exactly what you expect.

**[1:33:38](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5618s)** So the models, if they change, it can also-

**[1:33:42](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5622s)** That's more, more in the direction of evaluations, so evals.

**[1:33:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5625s)** You can do all kind of testing for, uh, patterns and skills and that sort of thing.

**[1:33:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5629s)** Yes. That's, at scale, that's very good. I found doing it on a per project basis ends up-

**[1:33:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5637s)** Yeah. Not on per project. If it's more like your domain, because you spend more time curating these things than actually writing code or eventually reviewing code. So maybe a same sort of quality controls as you would do for code would be useful to do.

**[1:34:12](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5652s)** What we are thinking of doing in the Effect repo is, for example, to have evals running once per day

**[1:34:21](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5661s)** and generating reports. So any time we do library changes or we add more docs, we add more examples, we see exactly if the outputs are, are better or are, are worse.

**[1:34:34](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5674s)** Sometimes in evals it's very hard. Like, even Anthropic a while ago wrote a blog post where the summary of the blog post is, "We don't really know when code is good or bad," because is, is more terse code better?

**[1:34:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5694s)** Depends. Is more verbose code better? Depends. There are some properties where you can say this is definitely better than not, like code that type check is better than code that doesn't.

**[1:35:08](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5708s)** Probably true. But when it comes to style, when it comes to, like, i- is this file

**[1:35:17](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5717s)** structure better than another file structure and they both convey meaning? You kind of need a human at the end to say, [laughs] "Yeah, I prefer this." And if you take hundred humans, you're gonna have an eighty-twenty split.

**[1:35:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5731s)** So we have the same problem now with defining Effect patterns 'cause we are running evals, and evals are kind of our opinion of what's good, and it's not really

**[1:35:45](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5745s)** an absolute truth. Uh, let's put it in, let's put it this way.

**[1:35:49](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5749s)** So, so, so do you have an LLM check that, that check, check for certain patterns? Like, how, how do you run these evals?

**[1:35:57](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5757s)** We have humanly written best practice code. [laughs] We have generated code, and then we have an LLM that matches and says, "Is this too different or not? Give it, give us a score."

**[1:36:11](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5771s)** And that's pretty much how you run the eval. Not very... Not a very nice way, uh, to run. But we're trying to figure this out because we are thinking of fine-tuning a model on top of Effect, and for the reinforcement learning part, we are gonna need to have good evals.

**[1:36:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5791s)** So it's part of what we are researching right now. Uh, there's no right or wrong answer.

**[1:36:41](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5801s)** If there was, all the models would perform, would perform the same 'cause [laughs] everybody would have the same evals. Everybody would have the same thing. But now we have all the patterns for what we want, so I feel like we are at the point of saying commit this.

**[1:37:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5821s)** I'm gonna create a repository and push it

**[1:37:05](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5825s)** so that at least you have access to it.

**[1:37:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5833s)** Gosh, I'm too big. New repository. Is it public?

**[1:37:29](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5849s)** Please choose an owner. Sure. Add origin and push.

**[1:37:54](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5874s)** Pushing the final repository, so hopefully [laughs] So we haven't got to the point of doing clustering and workflows.

**[1:38:08](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5888s)** Just sharing a few words about why you would want those aspects in your code.

**[1:38:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5893s)** This is a very dumb to-do API. One thing I wanted to add

**[1:38:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5900s)** would be authentication and registration. For example, when you have a registration, your process is usually write something in the database and then send an email,

**[1:38:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5912s)** or send an email code and wait for confirmation. Anytime you do two unrelated operation, there is no transaction between them, no database transaction between them, and your server may fail at any random point within your code.

**[1:38:50](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5930s)** So it's very hard to guarantee that the email has actually been sent, which is why many time in a registration procedure you see the sentence,

**[1:39:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5941s)** "If the email did not arrive in thirty minutes, please retry."

**[1:39:06](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5946s)** You retry for me. Why should I retry if I haven't received the email? That's the s... That's a symptom of a, of a badly designed system that cannot guarantee that two operations happened.

**[1:39:19](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5959s)** Uh, to do that, you have various ways. One way is to implement queues and so on and so forth. The other way is to use something like workflows. You have solutions like Temporal, Inngest.

**[1:39:32](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5972s)** There's many workflow solution. Effect has one, uh, implemented on top of what, uh, what is called Effect Cluster, where basically you run a cluster of Bun, Node, whatever instances, and the system itself guarantees that once a procedure starts, it's gonna finish.

**[1:39:52](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=5992s)** Even if the server crashes, it's gonna move to a different, uh, location. How I would go about it? Same way as I did now. Uh, ask the model to explore the, the repository, extract the best...

**[1:40:04](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6004s)** the, the patterns around how to use Effect Cluster, how to use Effect Workflows, and, um, just

**[1:40:13](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6013s)** gone from, uh, from there. It's very interesting. Uh, it's still in the unstable part of Effect, but it's gonna be stable very soon. And, uh, we think especially with, um, if you do...

**[1:40:30](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6030s)** if you integrate AI in your app, it's gonna be even more important because with AI, every process becomes more long running. Like LLMs takes minutes to answer. There's a lot of things that can go wrong in a minute.

**[1:40:46](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6046s)** If the average response time is ten milliseconds, server is pretty much never gonna fail in that ten milliseconds. If that ten milliseconds becomes a minute, yes, you're pretty sure that server is gonna fail in that minute at some point.

**[1:41:01](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6061s)** And usually before the companies that would use workflows were larger scale companies, 'cause at scale every edge case happens twice per day. Uh, with longer response time, even, even if you have ten users, you're pretty much gonna have disruption if your average process takes a minute, and you're gonna have

**[1:41:26](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6086s)** failure, uh, all, all over the place. Which is why,

**[1:41:31](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6091s)** for example, Temporal became much more interesting in the, in the past twelve months, 'cause everybody's now implementing AI in their own products. Uh, so they have chatbots, they have, uh, any kind of AI, uh, AI-driven process.

**[1:41:47](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6107s)** And with Effect, you get workflows, you get clustering, you have AI integrations, you have Discord, Slack integrations, and so on and so forth. So it's system is really composable, and

**[1:42:03](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6123s)** the models are pretty decent at it. We have a working API. I've been

**[1:42:10](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6130s)** speaking for about an hour and a half, uh, and

**[1:42:14](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6134s)** I started with zero Effect knowledge. It was an empty repository,

**[1:42:20](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6140s)** and this is why I wanted to call this workshop Just Clone the Fucking Repo.

**[1:42:27](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6147s)** That's pretty much it. Uh, if you have any question or anything else, I'm happy to discuss, uh, with you at a later point. And let's get the next speaker set up.

**[1:42:40](https://www.youtube.com/watch?v=Wmp2Tku2PrI&t=6160s)** Thank you so much. [audience applauding] [upbeat music]
