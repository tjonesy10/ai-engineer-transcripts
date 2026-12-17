---
title: "\"I've never seen anything scarier than an LLM with tool calls.\" — Erik Meijer aka @HeadinTheBox"
video_id: "-CnA2lGfymY"
url: "https://www.youtube.com/watch?v=-CnA2lGfymY"
upload_date: "2026-07-13"
date_precision: "exact"
duration: "21:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3195
---

# "I've never seen anything scarier than an LLM with tool calls." — Erik Meijer aka @HeadinTheBox

[Watch on YouTube](https://www.youtube.com/watch?v=-CnA2lGfymY) · uploaded 2026-07-13 · 21:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/-CnA2lGfymY-ive-never-seen-anything-scarier-than-llm))

## Transcript

**[00:00](https://www.youtube.com/watch?v=-CnA2lGfymY&t=0s)** [upbeat music] Please welcome to the stage the research scholar at Leibniz Labs, Erik Meijer. [upbeat music]

**[00:37](https://www.youtube.com/watch?v=-CnA2lGfymY&t=37s)** Well, um, can you go back one slide?

**[00:42](https://www.youtube.com/watch?v=-CnA2lGfymY&t=42s)** Sorry. All right. Good afternoon, everybody. Thanks for being here after a long day of talks, exhibits, side effects. Oh, sorry, that was the side events. Um, I hope that, um, you have as much fun watching this talk as I had, uh, creating it.

**[01:04](https://www.youtube.com/watch?v=-CnA2lGfymY&t=64s)** Um, let me first get this out of the way. This is not a product pitch or announcement or anything. It's a twenty-minute tutorial of how you can use elementary type systems and compiler knowledge to make AI provably safe.

**[01:22](https://www.youtube.com/watch?v=-CnA2lGfymY&t=82s)** And I'm sharing all my secrets with you today, um, hopefully to kind of inspire some of you that next year you will have a booth downstairs where you have kind of like, you know, created a provably safe agentic harness.

**[01:39](https://www.youtube.com/watch?v=-CnA2lGfymY&t=99s)** Um, or who knows? Maybe some of you have already solved it. Let me know, and then, you know, we can grab a coffee instead of doing this talk. Um, with that out of the way, let's get going.

**[01:53](https://www.youtube.com/watch?v=-CnA2lGfymY&t=113s)** Um, while I was preparing these slides, and, uh, I'm sorry that I was multitasking, but I was side, um, vibe coding on the side. Um, and then when my attention waned for a second because I was trying to convince the model to draw some pictures that it didn't want to do, and you will see some of these

**[02:13](https://www.youtube.com/watch?v=-CnA2lGfymY&t=133s)** pictures later, you can guess which ones were, uh, rejected. Suddenly, wham, Claude Code deleted one of my files. And I'm sure this has happened to you before, um, or maybe not.

**[02:28](https://www.youtube.com/watch?v=-CnA2lGfymY&t=148s)** Maybe you always kind of like, you know, run everything with no permissions, and then you say yes, yes, yes. But I like to live dangerously.

**[02:38](https://www.youtube.com/watch?v=-CnA2lGfymY&t=158s)** Um, but I'm convinced that if there's anything between the model's goal and where the model currently is, it will do everything that it can to reach that goal, including killing us or deleting your files or deleting your database.

**[02:56](https://www.youtube.com/watch?v=-CnA2lGfymY&t=176s)** So I think that these models are intrinsically very, very dangerous, and we have to tame them. So that's what my talk is about. Um, so let's kind of like, you know, start this story.

**[03:08](https://www.youtube.com/watch?v=-CnA2lGfymY&t=188s)** Um, and it's, I think, a very, very sad story, but also a scary story of how we as an industry got to this point where we are about to let normal people, the general public, give control of their computers, their finances, their whole personal lives over to AI agents, and we don't have any protection in

**[03:33](https://www.youtube.com/watch?v=-CnA2lGfymY&t=213s)** place. Um, I think that's very sad and very scary. Um, so let me tell you the story how we got there, and I will kind of like have some characters, uh, like Claude, and we will see Dario, Daniela, Sam, Bernie, but, um,

**[03:52](https://www.youtube.com/watch?v=-CnA2lGfymY&t=232s)** the main character is, is our friendly pet Claude here. Um, I think you can all remember, um, November thirty, twenty twenty-two. This was kind of like a very special day in, in history because this was the first time that you could speak to your computer.

**[04:11](https://www.youtube.com/watch?v=-CnA2lGfymY&t=251s)** You could say, "Summarize my emails," and it would, you know, um, answer you in perfect English. Um, I think for me at least, that was magic, but I think most of us didn't realize that by introducing this innocent looking function here, LLM, that takes a question and returns an answer, that that would open Pandora's box

**[04:36](https://www.youtube.com/watch?v=-CnA2lGfymY&t=276s)** and that would change our history forever. Um, but before we go continue the story, this conference is called AI Engineer. All right? So we are engineers, and maybe we're the last generation of engineers that still understand what this is, what code is.

**[04:57](https://www.youtube.com/watch?v=-CnA2lGfymY&t=297s)** Um, or maybe most of you have already forgotten what code is because all your code is written by agents. But if we look at this signature here, it says it, the LLM takes a question, returns an answer.

**[05:09](https://www.youtube.com/watch?v=-CnA2lGfymY&t=309s)** The question and answers are not strings. They are very complicated JSON structures, and they get more complicated every day, every time a new release of APIs comes out. But for this talk, we can just assume that question and answer are just opaque types.

**[05:24](https://www.youtube.com/watch?v=-CnA2lGfymY&t=324s)** We, we don't care about how they look like. We do care about what they represent.

**[05:31](https://www.youtube.com/watch?v=-CnA2lGfymY&t=331s)** Um, now anyway, the euphoria of like these LLMs as being great tools didn't last very long. And just when we thought that we have eradicated the smallpox of computer science, SQL injection, it came back with a vengeance because the bad guys discovered that you can trick LLMs using prompt injection, and

**[05:56](https://www.youtube.com/watch?v=-CnA2lGfymY&t=356s)** LLMs have no distinction, make no distinction between code- And, and, and text, and so they are very, very easy to trick. And this, I think, is a bigger problem than SQL injection ever was.

**[06:11](https://www.youtube.com/watch?v=-CnA2lGfymY&t=371s)** Um, but it was not prompt injection only that made LLMs kind of like have a bad rep. LLMs are trained on the whole internet, and there's like a lot of good stuff on the internet, but also a lot of bad stuff like how do you create a bomb?

**[06:28](https://www.youtube.com/watch?v=-CnA2lGfymY&t=388s)** How do you synthesize drugs? How do you hack into people's systems? And the leaders of the big foundation labs, they got a little bit worried that the, that the government would interfere and regulated the industry.

**[06:41](https://www.youtube.com/watch?v=-CnA2lGfymY&t=401s)** So they told their PhD researchers, "Go find a solution for this problem right now and quick. Come on, solve it before, you know, the, the government steps in." Um, and here, the PhD types, since they're PhD types, they thought long and hard about the safety problem, and they came up with a new interface

**[07:06](https://www.youtube.com/watch?v=-CnA2lGfymY&t=426s)** for LLMs. That's this kind of scary shit on the right. Look at that. What does it say? There's like some Sigma Greek symbols. There's props, whatever. Well, that is Lean.

**[07:18](https://www.youtube.com/watch?v=-CnA2lGfymY&t=438s)** Probably you have heard of Lean. Anyone here heard of Lean? Lean is now like the hot thing, right? Like VCs are s-- are writing like multi-billion dollar checks if you just say that you're doing something with Lean.

**[07:32](https://www.youtube.com/watch?v=-CnA2lGfymY&t=452s)** And of course, these PhD types researchers are using Lean, and you have to suffer because of that. Um, now let's first look at the signature in a l-- a slightly simpler language called, um, Dafny.

**[07:47](https://www.youtube.com/watch?v=-CnA2lGfymY&t=467s)** And what this thing says is that the m-- uh, LLM takes a question, returns an answer. It requires this question to be proper, which means that it's not an offensive question, and then the model returns a safe, uh, answer.

**[08:03](https://www.youtube.com/watch?v=-CnA2lGfymY&t=483s)** And this thing is proved automatically. So if you give it a proper question, it gives you a safe answer. Um, now, I think there's too much attention for Lean.

**[08:15](https://www.youtube.com/watch?v=-CnA2lGfymY&t=495s)** I'm a recovering typoholic and math addict. Um, I love Lean, but there's many, many other theorem provers and model checkers out there like Isabelle, Rocq, PVS, TLA+, um, but Lean is the grease that kind like keeps the VC money pumps going, so I will use Lean, um, today.

**[08:39](https://www.youtube.com/watch?v=-CnA2lGfymY&t=519s)** So here, here's the kind like, you know, the, the, uh, interface again in Lean. And now in Lean, you don't do automatic theorem proving. If you're like a Lean expert, you will say, "Erik, well, we have grind in Lean," but let's kind like, you know, put that aside for a minute.

**[08:55](https://www.youtube.com/watch?v=-CnA2lGfymY&t=535s)** Um, but in Lean, you have to sh-- both show that the, how to compute the, the result type, and you have to do the proof by hand. Um, so it's, it's slightly different than, um, the Dafny e-example.

**[09:12](https://www.youtube.com/watch?v=-CnA2lGfymY&t=552s)** But if you think about this thing for, uh, just a single nanosecond, you will realize that it's impossible to write a formal proof that an answer is safe or a question is proper.

**[09:25](https://www.youtube.com/watch?v=-CnA2lGfymY&t=565s)** Um, and that is why there are at least a hundred startups down here in the exhibition hall that are using L-LLMs as a judge, because this is not something that you can formally specify.

**[09:35](https://www.youtube.com/watch?v=-CnA2lGfymY&t=575s)** What does it mean that an answer is safe? That's not a mathematical property. Um, and of course, if you own a foundation model like these guys, you don't need external LLMs as a judge.

**[09:47](https://www.youtube.com/watch?v=-CnA2lGfymY&t=587s)** You just, um, bake it into the weights, and you call it the model is aligned. Um, but unfortunately, trying to bake alignment into the model is not foolproof, and models get routinely jailbroken, so they had to go to the Pope and ask it to kind of like, you know, um, bless their model that it's safe.

**[10:08](https://www.youtube.com/watch?v=-CnA2lGfymY&t=608s)** Um, now, I think it's terrible if like a model says something offensive, but those are just words. And ultimately, the words are, are like, they just like, you know, they drip o-off your body.

**[10:21](https://www.youtube.com/watch?v=-CnA2lGfymY&t=621s)** They don't do anything. Some human has to act on words to make them dangerous. Um, and so maybe that is what they mean by broadly safe, um, when Anthropic, uh, uh, talks about safety, um, because it's still a human involved.

**[10:38](https://www.youtube.com/watch?v=-CnA2lGfymY&t=638s)** But then something terrible happened. Something really terrible happened that changed the world forever.

**[10:45](https://www.youtube.com/watch?v=-CnA2lGfymY&t=645s)** And that is in June twenty-twenty-three, OpenAI announced tool call support in GPT-4. And of course, all the other vendors rushed out to copy this. This is called the principle of minimum differentiation, and that is why all these APIs, uh, look the same.

**[11:05](https://www.youtube.com/watch?v=-CnA2lGfymY&t=665s)** Um, now, the act of adding tool calls changes AI safety from a philosophical debate to something that causes real danger. You could say tool calls give the model claws in addition to a mouth, or you can say tool calls is like handing a gun, a loaded gun to them.

**[11:25](https://www.youtube.com/watch?v=-CnA2lGfymY&t=685s)** But of course, nobody listens to me. Everybody ignores what I say, and these guys just went ahead and kind of shipped tool calls. They just, you know, just, just do it. [audience laughing]

**[11:41](https://www.youtube.com/watch?v=-CnA2lGfymY&t=701s)** Now, let's go back to like this is AI engineering conference, so let's look at what is the difference in the signature of LLMs when they add the tool calls.

**[11:50](https://www.youtube.com/watch?v=-CnA2lGfymY&t=710s)** And it's just that little IO there, and of course, it messes up the, the, uh, formatting of, of the, the, um,

**[11:59](https://www.youtube.com/watch?v=-CnA2lGfymY&t=719s)** uh, signature. But if you look at the picture, there what you show. Now suddenly Claude- Goes from like a nice puppy to a dangerous thing. Look, uh, it has all these dangerous tools, and now it's become scary, right?

**[12:12](https://www.youtube.com/watch?v=-CnA2lGfymY&t=732s)** I've never seen anything scarier than an LLM with tool calls. Um, now if you look at this, this is like a, like a small step for a type, but a giant leap for chaos.

**[12:24](https://www.youtube.com/watch?v=-CnA2lGfymY&t=744s)** Why is that? And that is because this IO says that in order to compute the answer, the agent has to go through the agentic loop, and it's doing side effects.

**[12:35](https://www.youtube.com/watch?v=-CnA2lGfymY&t=755s)** So while it's producing the answer, it might empty your bank account, it might delete your files, and then it gives you a safe answer. But who cares about the safe answer when all my files are gone, right?

**[12:47](https://www.youtube.com/watch?v=-CnA2lGfymY&t=767s)** So that's why I say it's a giant leap for, for chaos. Um, again, sorry, this is an engineer conference. Let's look at this type IO. And you don't have to understand it, but just see that there's a type there called RealWorld.

**[13:03](https://www.youtube.com/watch?v=-CnA2lGfymY&t=783s)** Yes, Lean, this esoteric thing, has a type called RealWorld. And why is that? Because something of type IO will mutate the real world, so it warns you, "Don't use this yet," because it can make irreversible side effects, um, like deleting your files.

**[13:22](https://www.youtube.com/watch?v=-CnA2lGfymY&t=802s)** So Solomon Hykes, um, last year at this conference, called an AI agent an LLM that's wrecking its environment in a loop, and I think he's a hero. I don't know if Solomon is here this year, um, but I think he should...

**[13:36](https://www.youtube.com/watch?v=-CnA2lGfymY&t=816s)** He deserves a, deserves a round of applause, um, because I think [clapping] this is the right definition of an AI agent. Um, by the way, this was one of the pictures that I had trouble to generate because it, it clearly depicts violence, and so it's kind of an unsafe thing, right?

**[13:55](https://www.youtube.com/watch?v=-CnA2lGfymY&t=835s)** I, I have a picture that dep-depicts violence. Um, so are we doomed? Well, our agents have access to private data. They have untrusted content, like the prompt injections, and now we give them tools.

**[14:08](https://www.youtube.com/watch?v=-CnA2lGfymY&t=848s)** Simon Willison calls this the lethal trifecta. And what can we do about this? Well, um, I don't know if you've seen the Dutch soccer fans. They have the famous march where they say, "To the left, left, left.

**[14:21](https://www.youtube.com/watch?v=-CnA2lGfymY&t=861s)** Or to the left, left, left. To the right, right, right." This is actually the secret to solving this problem. The Dutch team got eliminated yesterday, so you have to see me do the dance.

**[14:34](https://www.youtube.com/watch?v=-CnA2lGfymY&t=874s)** Um, but all that we're doing is we're pushing this IO to the right, to the right, and what you now see is that the tool belt of Claude goes to the left, to the left, and suddenly Claude is a nice puppy again.

**[14:49](https://www.youtube.com/watch?v=-CnA2lGfymY&t=889s)** Because instead of executing the agentic loop, it creates a plan and says, "Here is a plan to do the agentic loop," and now Bernie will take that plan and will execute it.

**[15:00](https://www.youtube.com/watch?v=-CnA2lGfymY&t=900s)** And we all trust Bernie, right? [laughing] Bernie is a good guy. All right. So just to kind of, like, show it here. So in some sense, what we're doing, we're air gapping the agentic loop from the agent.

**[15:14](https://www.youtube.com/watch?v=-CnA2lGfymY&t=914s)** So we don't let the agent run the agentic loop. Before the agent run it, we want to be able to check it.

**[15:22](https://www.youtube.com/watch?v=-CnA2lGfymY&t=922s)** All right. Now, the problem is that if you get the value of type IO of A,

**[15:29](https://www.youtube.com/watch?v=-CnA2lGfymY&t=929s)** um, that's a really a black box. And the Lean manual says that is a black box. You cannot reason about it. So even though Claude now gives us this plan, there's-- we cannot look into this plan.

**[15:40](https://www.youtube.com/watch?v=-CnA2lGfymY&t=940s)** Lean doesn't allow us to do it. By the way, this is another picture, right? That, that promotes drugs use, and the model let me do it. I'm a good hacker, you know.

**[15:50](https://www.youtube.com/watch?v=-CnA2lGfymY&t=950s)** I can just make it do forbidden pictures. Um, so if we look in the Lean again, what you see here is that the model now computes an answer, but it doesn't compute the answer, right?

**[16:03](https://www.youtube.com/watch?v=-CnA2lGfymY&t=963s)** It creates an, an IO of answer. So this is a plan to generate the answer, and then it creates a proof that this, um, that that plan is safe.

**[16:14](https://www.youtube.com/watch?v=-CnA2lGfymY&t=974s)** And the, the nice thing is here that you can get at that proof without having to run the agentic loop. But unfortunately, as I said, like, this proof, if it's, like, something of type IO, it's useless.

**[16:27](https://www.youtube.com/watch?v=-CnA2lGfymY&t=987s)** Ah, shit, what can we do about that? So I keep kind of, like, moving you guys forward, and then we never get to the final answer.

**[16:35](https://www.youtube.com/watch?v=-CnA2lGfymY&t=995s)** But there's one last trick, and you see the, the researchers here are becoming more, much more sophisticated. Instead of the flat 2D ones in the past, now they're like real people.

**[16:48](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1008s)** Um, and what is better than creating a plan of type IO of A is creating a program that represents an expression of type IO of A. Ooh, that sounds very meta, right?

**[17:01](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1021s)** Um, not meta in terms of Meta. I don't think they're very meta, but, um, meta in the terms of like, you know, like meta. You, you know, you know what I mean.

**[17:12](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1032s)** Um, and again, it's a small step for a signature, but a giant leap for safety, because now the model returns an expression, a program that re-represents a computation. If you know LINQ or C#, you will recognize that this is one of the tricks that I always use.

**[17:32](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1052s)** Um, if you know Lisp, this is of course second nature for you. Um, I cannot have like, you know, have a talk without talking about monads. So if you ask yourself, "What is this expression thing?"

**[17:44](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1064s)** Well, that's just a monad. But it's not just a monad, it's a free monad. What is a free monad? It's a monad that loves tie dyes.

**[17:53](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1073s)** Um, and now if you look at the, the signature of the, the, um, property to prove that something is safe, you see that it takes an expression of a computation that returns an answer.

**[18:07](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1087s)** Um, and if you have taken any compiler course in college, you know that it's trivial to do data flow analysis, type checking, and so on, on programs, right? So now we're safe, we're home safe.

**[18:19](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1099s)** And Geoff Huntley wanted to remind you that we can solve the trifecta problem just by doing taint analysis on these expression, on these programs. Okay, this is the last code I will show you because I'm running out of time, but just want to show you here that, you know, you now have a simple inductive recursive interpreter for

**[18:40](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1120s)** this language, and you have a simple inductive proof, and the models can generate these proofs. So to, um, recapitulate, like, uh, summarize, what we did is we went from unhinged LLMs that were s- like, you know, could give bad answers, to ones that were aligned.

**[19:00](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1140s)** Then we saw how tools wrecked it. Then we solved that by deferring execution, so by air-gapping the LLM from the tools. And then the real solution was to reify the plan into a program, and a program that we could prove to be safe.

**[19:17](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1157s)** Now, you would say, "Erik, oh, you're a genius." No, um, my brain is the size of a peanut. This is th- something that's called proof-carrying code, and it was invented by academics in the 1990s, and I'm just stealing it.

**[19:30](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1170s)** Um, all right. At the higher level, if you didn't understand the code, three points.

**[19:36](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1176s)** Agents are dangerous until proven safe, so you should never, ever let your agents do something unless you can absolutely prove that it's safe. Um, the language that this agent generated was not designed, like, normal users don't understand Free Monads.

**[19:53](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1193s)** Does it matter? It's a machine that consumes it. It's a machine that generates it. It's a machine that proves it, so we should stop designing languages for humans, and it's all basic, only requires programming 101.

**[20:05](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1205s)** Um, here we go. All right. That's it. Um, the end of the story, if you're curious to play with this, a bunch of academics, in particular, Nada Amin from Harvard, have implemented this.

**[20:19](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1219s)** It's, it's there on GitHub. It uses a slightly different language than what I use. It uses also a slightly different language than Free Monads, but the idea is the same.

**[20:30](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1230s)** The language doesn't matter. It's, it's the, um, the principle that matters. So hopefully you've learned tonight that it is actually possible to have mathematically proven safe agentic compute, and it only requires very elementary type systems and programming language machinery.

**[20:53](https://www.youtube.com/watch?v=-CnA2lGfymY&t=1253s)** Thank you so much. [audience applauding] [upbeat music]
