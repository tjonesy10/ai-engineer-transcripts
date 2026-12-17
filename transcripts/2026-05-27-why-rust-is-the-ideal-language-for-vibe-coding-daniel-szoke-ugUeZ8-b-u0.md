---
title: "Why Rust is the Ideal Language for Vibe-Coding — Daniel Szoke, Sentry"
video_id: "ugUeZ8-b-u0"
url: "https://www.youtube.com/watch?v=ugUeZ8-b-u0"
upload_date: "2026-05-27"
date_precision: "exact"
duration: "16:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2262
---

# Why Rust is the Ideal Language for Vibe-Coding — Daniel Szoke, Sentry

[Watch on YouTube](https://www.youtube.com/watch?v=ugUeZ8-b-u0) · uploaded 2026-05-27 · 16:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ugUeZ8-b-u0-why-rust-is-ideal-language-vibe-coding))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=0s)** [upbeat music] My name is Daniel Szoke.

**[00:16](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=16s)** I'm, uh, the Rust SDK maintainer at Sentry, and I wanna tell you why I think Rust is the ideal language for vibe coding. So, the conventional wisdom on what language to use for agentic coding or vibe coding, however you refer to it, um, it's...

**[00:37](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=37s)** Rust is probably not one of the first things you think of. Um, you know, maybe you think, you know, probably ChatGPT has a good idea what's the best agentic coding language, given that it's also a- an agent of some sort.

**[00:53](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=53s)** And it would tell you that there's no single number one language, um, but that Python is probably the top language. Um, and as a strong number two, it said JavaScript and TypeScript when I asked it.

**[01:06](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=66s)** Um, and I think that this is, in at least my experience, pretty true, although I would flip the order because, um, TypeScript seems to have come out as, like, the top choice for agentic coding lately.

**[01:22](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=82s)** And, um, so there's even this article from GitHub that came out, uh, I guess late last year, and it says that AI... Like, they think that AI has pushed TypeScript to the number one, um, language on GitHub by contributor counts at least.

**[01:40](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=100s)** Um, so they know it's TypeScript is the number one language, and they, they strongly suspect that that's because of people using it for AI-assisted development. But why are these languages, Python, TypeScript, JavaScript, so ideal for vibe coding, um, at least in the, this sort of

**[02:04](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=124s)** conventional wisdom? So first of all, they're common and familiar languages. Um, so they're, they're, they're usually the languages you would learn if you were learning programming from scratch. So they're easy for humans, and they also seem to be easy for LLMs.

**[02:22](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=142s)** There's also a lot of frameworks, libraries, and examples out there, um, so that, that's helpful if you're building something new from scratch, of course, that you can build it on top of something.

**[02:35](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=155s)** And, you know, it's helpful for humans. It's also helpful for agents.

**[02:40](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=160s)** They're fast to scaffold and run. They're dynamic languages. They're interpreted, at least JavaScript and Python are. TypeScript, maybe there's some light compilation down to JavaScript or something. But it's pretty easy just to run it and see what it does, and then you iterate on that.

**[02:59](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=179s)** And, uh, particularly for agents, the typing support is helpful so that the agent doesn't misuse types. Um, but, uh, yeah, there's the any type that it kind of undermines that a little bit in, in TypeScript and, and typed Python.

**[03:16](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=196s)** But, you know, overall, these languages, LLMs, the models themselves are pretty good at outputting runnable code in the first try because these languages are simple, um, and they impose few constraints.

**[03:34](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=214s)** So I think because of this fact that LLMs just seem to be good at writing them, people jump to these languages. Um, but I think something that a lot of people, in my experience, don't question as much is whether this is even something we want to optimize for, right?

**[03:55](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=235s)** Um, the classic vibe coding languages are easy for the models to write, but is that even a good thing?

**[04:04](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=244s)** My argument is that the importance of it being easy for the model to write the language is overstated, and in fact, I would even say that in some cases it's a bad thing that these languages are easy for the models to write.

**[04:22](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=262s)** Um, the dynamic and flexible nature of the languages is what makes it easy for the agent, or for the LLM, I should say, to write JavaScript, Python, TypeScript. Um, but this same flexibility also makes it very easy to make mistakes, sometimes even obvious mistakes, sometimes less obvious mistakes.

**[04:45](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=285s)** Adding typing is a helpful constraint, but that only gets you so far, um, because it only gives you the type safety, and also it's not a very strong type safety, um, in TypeScript or Python.

**[04:59](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=299s)** And this is, of course, a problem because LLMs are fallible. They will always be fallible because they are, by design, non-deterministic systems. So hopefully in the future they get better at making mistakes less often.

**[05:15](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=315s)** But I don't think this is something that would ever disappear entirely. And so just like the smartest humans make mistakes and we need to guard against human error, we're also gonna need to guard against LLM error.

**[05:31](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=331s)** One way that folks often would do that, especially also in the conventional, uh, vibe coding languages, is adding tests. This is a huge help, but there are a lot of problems with only relying on having tests and, and code review agents.

**[05:51](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=351s)** Um, firstly, you know, if you don't prompt the agent skillfully, it'll often write the tests after the implementation, and then you just end up testing implementation details without actually testing the behavior properly.

**[06:06](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=366s)** Uh, even with that test-driven development, though- Tests usually can only prove incorrectness when they fail. Because it's impractical to test every single possible input combination, you can't prove that every input produces the correct output in a lot of cases.

**[06:29](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=389s)** And then, of course, if LLMs are the ones generating the tests, they may make mistakes when writing those tests, and the same thing applies to code review agents.

**[06:40](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=400s)** And then kind of more on a philosophical level, right? We all know AI stands for artificial intelligence, but there's this book called Nexus I recently read, and I can highly recommend it to anyone who hasn't read it yet.

**[06:54](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=414s)** It's from an author, Yuval Noah Harari. He's a historian, and he has kind of a unique perspective on artificial intelligence, so he's discussing human information networks all the way from Stone Ages to printing press, to internet, to now with LLMs, right?

**[07:16](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=436s)** Um, and he thinks LLMs are really unique because it's the first time we have something that's non-human that's able to produce human language. And, um, a point he makes that really stuck with me is that he doesn't like that the A in AI is artificial because it understates how different, um, LLMs and other AI

**[07:40](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=460s)** technologies are from how humans think, and he actually likes to call it alien intelligence instead. Um, because the internal workings of how they think at a low level is different from how we think.

**[07:55](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=475s)** LLMs predict tokens that come in streams, and it's a very powerful mechanism of thinking, but it's not how we think. And my point here is that the failure modes might be totally unexpected to us, and I'm sure if you've done any coding with AI, you might have had a situation where you got code that looked really nice.

**[08:17](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=497s)** It might have had sensible variable names, good comments, and whatever, but when you take a look, something might not be right. Like, there might be a subtle bug, or maybe it's relying on some heuristic when you could check the actual thing and more reliably and more easily in some cases.

**[08:36](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=516s)** So you really need to be careful with this, with, um, LLM and agentic-based development, right?

**[08:46](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=526s)** And then that brings me to Murphy's Law, which basically states that anything that can go wrong will go wrong eventually at some point, right? So if you are using a language without deterministic guardrails, even if you apply human review, uh, agentic review, test...

**[09:04](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=544s)** a good testing process, if you don't have something that is a absolute deterministic guard against this, eventually you're gonna have some failures. And in these languages like JavaScript, Python, TypeScript, where you lack these guardrails a lot of the times, you're gonna have failures more often, right?

**[09:26](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=566s)** Um, and this brings me to Rust, which is a language with many constraints. Um, and so for those of you who don't know anything about Rust or don't know that much about it, some basic background.

**[09:42](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=582s)** It's a compiled language. It's designed with safety and performance in mind. It wants to be as fast as C and C++, but it wants to be memory-safe, type-safe, um, and basically wants to be such...

**[09:58](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=598s)** Like, it wants to have such a strict compiler that if the code compiles, you can be reasonably confident that a lot of different types of bugs are not present in your code.

**[10:10](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=610s)** Um, and that, that happens because the compiler is enforcing invariants like type safety, memory safety, concurrency, et cetera.

**[10:21](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=621s)** Um, and the language tries to be very beginner-friendly. So Rust itself, I think people who haven't encountered it would kind of have the perception that it's very advanced, but they try to make the language easy to learn.

**[10:34](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=634s)** The compiler errors give you a lot of information on what went wrong and how to fix the problem. And so they provide a lot of context, and of course, this is really helpful when AI agents compile Rust code, hit an error, and then need to fix it.

**[10:53](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=653s)** So as I mentioned, there's a lot of safety guarantees in Rust, right? Um, first one worth mentioning is that the type safety is, is strict. You can't bypass it with some any type or an unchecked cast.

**[11:08](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=668s)** Null safety is another big one if you've come from other languages. There's no universal null value. If you want to have an option that... or an, a type that can be empty, you need to define it explicitly as an Option type, and the compiler will force you to always check that the value is there before you access

**[11:28](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=688s)** the inner value. And fearless concurrency, which is, I think, really powerful, and it basically means that the Rust compiler will check if you have a, any multi-threaded code, that any data shared between the threads is done, that that's all done in a thread-safe way.

**[11:49](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=709s)** And this is really just a small list. There's, there's so many more things that the Rust compiler enforces. But I just wanna give you all a quick example on fearless concurrency because I think it's, it's really powerful.

**[12:06](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=726s)** So here's a little code example. Basically, we have a counter here, which is gonna start with a value of zero, and we're gonna create 100 threads here, um-

**[12:19](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=739s)** And each time we're gonna take the counter and add one to this inner value. So once all these threads finish, you would expect this to have a value of 100.

**[12:33](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=753s)** Now, there's a problem here, which is that, um, these types here, they're designed for, um, sharing mutable data, but only within a single thread. They're not synchronized for, um, multi-threaded safe access.

**[12:51](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=771s)** Um, so in a language like TypeScript, something like this might compile, it might run, and then you would only notice the problem when every once in a while you would get a value other than 100 out of this, right?

**[13:06](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=786s)** And it might be, especially if this is a small s- part in a bigger application, it could be very difficult to debug where this data race is occurring. But in Rust, this just doesn't compile.

**[13:21](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=801s)** You're gonna get a compile error, and it will say, "Error: Future cannot be th- sent between threads safely." Um, this future, so this little async block in here, um, is not Send, and all Send means is safe to be sent between threads, and it's not.

**[13:41](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=821s)** So this error isn't that helpful, but if you scroll down in the error message, it'll explain further, and this is what's gonna be really helpful to your AI agent because it says, "Oh, the value here, this counter value that was captured, it's not Send.

**[13:59](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=839s)** It has type Rc<RefCell<i32>>, and that's not Send." And so if your AI agent, when it just compiles your project, it'll get this compiler error, and it can immediately go and change this to a thread safe type, of which there's, there's plenty in, in Rust.

**[14:22](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=862s)** Um, so of course, all these, uh, constraints come with a trade-off. Rust is harder for LLMs to ru- get right on the first try because there's so many rules they need to follow.

**[14:35](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=875s)** But I think this is a good thing. Um, that's because it's not just LLMs that write code. We put the LLM in an AI agent. It's in a loop.

**[14:45](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=885s)** It can do things autonomously. And AI agents are very well-suited to be able to compile their code, check any failures, and then go and fix them. And every compile error, um, is potentially a bug that you avoid in your production code.

**[15:03](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=903s)** So, um... And, and with the Rust compiler, like something I hear sometimes, people complain that compile times are slow. But I guarantee you that it's faster than letting an AI agent review your code, and it might not even find all the errors that the Rust compiler is guaranteed to find.

**[15:25](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=925s)** I still think you should use, use it, of course, but it's good to have this, um, additional element of safety, I guess.

**[15:36](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=936s)** And of course, this is a sponsored talk, and I'm from Sentry, so this is the little marketing slide. Um, you should try us out if you don't already. This QR code would give you three months for free of our business plan.

**[15:52](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=952s)** Um, we have agent monitoring features. We have a booth downstairs. Come by, feel free to ask questions about Sentry, or if you wanna talk to me about the talk, you can also come by and I'm happy to chat.

**[16:05](https://www.youtube.com/watch?v=ugUeZ8-b-u0&t=965s)** Thank you. [clapping] [outro music]
