---
title: "Your Agent Failed in Prod. Good Luck Reproducing It. - Tisha Chawla & Susheem Koul, Microsoft"
video_id: "Lc8zRh9muoY"
url: "https://www.youtube.com/watch?v=Lc8zRh9muoY"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "14:10"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2400
---

# Your Agent Failed in Prod. Good Luck Reproducing It. - Tisha Chawla & Susheem Koul, Microsoft

[Watch on YouTube](https://www.youtube.com/watch?v=Lc8zRh9muoY) · uploaded 2026-06-28 · 14:10 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Lc8zRh9muoY-your-agent-failed-in-prod-good-luck))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=0s)** Imagine something your agent did in prod was wrong. It called the wrong tool, it wrote the wrong thing, and now suddenly your team is on, on call rotation to figure out what actually went wrong.

**[00:14](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=14s)** Pretty common, right? Now, as per standard engineering response, your gut will tell you to pull the raw prompt from the telemetry logs, pass it to the same model using the same prompt, and run it locally to isolate the bug, which we'll all do.

**[00:31](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=31s)** And surprisingly, it will work as well. Run it again, it will work again. You run it ten more times, it will be just perfect every time. But now let's talk about that one run which costed you, and that will be gone.

**[00:46](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=46s)** You can't reproduce it, and if you can't reproduce it, you can't debug it. But if you can't debug it, you can't promise it won't happen to your next customer or user, right?

**[00:57](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=57s)** Now, I am Tisha. I have Susheem with me as my co-presenter. We both run agents against real production backends. You know, the kind of place where a bad write isn't, "Oh, well, run it again."

**[01:09](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=69s)** It's you on a call with a customer explaining where the data actually went. This whole talk is going to be about that one thing you lose the second an agent goes haywire in production, which is being able to reproduce it.

**[01:24](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=84s)** That will be our North Star for the next ten minutes to follow. Now let's look at how this actually blows up. You've got an agent hooked to a broker API, which is the scenario I'm taking.

**[01:37](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=97s)** The user says, "Hey, sell a thousand dollars of stock." Now comes the interesting part. Instead of doing the math, the agent sells the raw number one thousand and dumps it straight into the quantity field.

**[01:53](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=113s)** Guess what? It sells one thousand shares instead. Now, at a hundred and ninety bucks a share, a thousand dollar intent will become how much? A hundred and ninety thousand dollars disaster, right?

**[02:07](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=127s)** And the terrifying part is that the API on my end returned a clean two hundred OK in thirty milliseconds. We got zero exceptions, zero alerts. If you see the trade, it's completely wrong, but your dashboards are sitting there perfectly green, perfectly flawless.

**[02:26](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=146s)** When such a scenario as we last discussed comes up, what's the first thing which you will do to try and fix this? The reflex here is to, you know, just turn the model temperature down to absolute zero, assuming greedy decoding will make everything deterministic, right?

**[02:45](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=165s)** But that's a complete misconception. Setting the temperature to zero doesn't fix a broken reasoning path. It just means the model is going to make the exact same logical error, the exact same way, at the exact same time, and honestly, even worse than that.

**[03:05](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=185s)** To back up the scenario we just discussed, look at the engineering threads on Reddit and Hacker News. The hard data shows that temperature zero isn't even truly deterministic on a hardware level.

**[03:17](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=197s)** Running the same prompt a thousand times can still return dozens of completely different responses just due to the underlying GPU nondeterminism and the MoE architectures which are there.

**[03:32](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=212s)** So to understand why this actually happens, we'll have to look at it from first principles. It comes down to four simple things. One,

**[03:42](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=222s)** sampling determinism isn't system determinism. Temperature zero just means always take the argmax, but it doesn't guarantee that the underlying scores stay identical run to run. Two, floating point math isn't associative.

**[03:59](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=239s)** The order you add your decimal matters, right? But a timing shift in matrix operation alters the final logits, and which in turn will flip the winning token. Three, it's not a concurrency issue.

**[04:15](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=255s)** Run the same matrix multiplication alone on a GPU a thousand times, and I'll guarantee you'll get the exact same bits. So the real culprit is batch variance here, because your request gets grouped with whatever else hits the server that millisecond.

**[04:32](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=272s)** Four, mixture of experts routing has the exact same bottleneck. Experts have strict capacity limits. If a batch overflows a specific subnetwork, tokens get rerouted. Whether a to-token makes the cut depends entirely on the traffic you got batched with.

**[04:51](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=291s)** So the ultimate takeaway here is that chasing text output is a losing battle, completely. We don't need the model to return the exact same token back every time. We just need our system to execute the exact same state transition, which means we've been asking the wrong question all along, right?

**[05:13](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=313s)** The wrong question is, how do I make the model deterministic? And I've seen teams burning weeks on that and walk away deciding the system's just unknowable. The right question is, how do I debug and retest a run I can't reproduce?

**[05:29](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=329s)** Because determinism was never the North Star, debugging was. Two words we keep mixing up, which I'll talk about now, is bitwise determinism and replayability. Bitwise determinism is same input, same output.

**[05:44](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=344s)** That's controllability. You're not getting it from a hosted API, and you don't actually want it, because the randomness is what makes the model good. Once the model explores more, you'll get more creative answers.

**[05:56](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=356s)** The other one is replayability, which is rebuild a run that already happened well enough to debug it. That's observability. You don't need the model deterministic. You need the run recorded, and you don't freeze the model, you capture what it did.

**[06:14](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=374s)** Now the question which we are all thinking about is where do you record? For sure, not at the network layer because half your agent will never touch the network.

**[06:25](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=385s)** The local retrieval, the in-process tools, the memory, and the parts that do not shred under streaming and async.

**[06:33](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=393s)** Record at the boundary instead because you need to capture what enters each node and what leaves it, the meaning of each step and not the packets. What replay adds here is a deterministic CI where you stub the model, you'll rerun the exact failure offline with zero model calls.

**[06:57](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=417s)** Let's talk about the loop end-to-end now. It starts with annotation, recording, visualization, understanding, fixing, then the part we're working on, which is replaying, and finally verifying. All right. Let's now see how to bring the workflow we just discussed into action.

**[07:15](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=435s)** So we've established that replayability is a core tenet of productionizing any AI agent. But how do we build this in code? As a proof of concept for this, what we have done is we have built something called Chronicle.

**[07:27](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=447s)** At the heart of Chronicle lies the concept of a boundary. Think of a boundary as a bounding box around any node in your agentic workflow. A node can be a tool call, it can be a call to an LLM or a retrieval from a RAG.

**[07:40](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=460s)** It doesn't matter. As long as it's a method, it can be annotated with the boundary annotation. Now, what does this annotation do? It ensures that anything that goes into the method and comes out of the method gets recorded.

**[07:51](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=471s)** So any input and output pair will get recorded. On top of that, you can define parameters like your model version or the version of the code that is running, so that the entire state during which the agent run happened gets frozen and saved as a trace.

**[08:05](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=485s)** Now, let's see this in action. We've been talking about this stock selling agent, which went haywire in production. This is a representation of the same. You have your initial planning step, which takes into account the user input.

**[08:17](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=497s)** It can use the place order tool to do the actual selling and buying of the stocks. And then finally, it delegates to the finalize agent, which generates a succinct response for the end user.

**[08:27](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=507s)** We have annotated all three of these methods with the boundary annotation. The first one is a tool, and the second and the third one is an LLM. Let's run this.

**[08:40](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=520s)** So here's what happened. You gave a user request to sell about thousand dollars worth of Acme stocks. You have the three nodes, you have the input and the output recorded for every one of them.

**[08:49](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=529s)** You can see that the LLM mistook the thousand as the quantity and generated a tool call of place order with the symbol Acme and quantity thousand. And the place order tool obviously executed this input and sold thousand dollars or a thousand units of Acme stock at one ninety dollars per piece.

**[09:08](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=548s)** This is where the problem started. Now you have a trace for it, but is this all you can see? No. We record much more details than this. So you can go and see the hyper detailed JSON for each of the nodes that the call went into or went out of.

**[09:24](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=564s)** You can see the metadata, like the model version, the sampling versions that was there in the LLM call. You can see the input and the output. For example, this is for the place order tool.

**[09:32](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=572s)** You can see the input went in as a sell of thousand quantity on Acme, and the output was obviously that it sold that quantity. And if you go one step back, you can see the agent one node creating that tool call that caused this entire problem.

**[09:46](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=586s)** It created a tool call to place order with the symbol Acme and quantity thousand. Now, this is all good. You have a recording, you have a trace, you figured out what the problem is.

**[09:56](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=596s)** Now what do you do with it? You figured out that the problem is the LLM created a wrong tool call. You cannot control the LLM. That's what this entire discussion is about.

**[10:06](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=606s)** You cannot enforce bitwise determinism. What you can do is you can put guardrails on your tools to enforce some level of, uh, credibility on your production agent. But how do you test this?

**[10:18](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=618s)** Once you have built the guardrails, how do you test it? That is another tenet that Boundary offers. Since the boundary annotation is already providing a bounding box around your methods, it can be used to stub your methods in during testing.

**[10:32](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=632s)** So think of it like this. You have a run which is recorded. That run recorded every input and output for every node. Now, you have fixed your code at, let's say, the tool level, but you want the rest of the nodes to be stubbed so that the entire exact stack trace remains the same.

**[10:48](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=648s)** How do you do it? You run a test suite with the same trace that was recorded earlier. You stub every node other than the node that you changed, and you let Boundary handle the rest, right?

**[11:00](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=660s)** So let's see this one in action. This is your test case. You have loaded the trace, and you have enabled the replay mode on Boundary, which allows Boundary to stub every node that you want.

**[11:12](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=672s)** So, for example, in this case, you want to stub the first agent call, which generated the tool call, but you want the tool to be run live so that you can test out your code changes.

**[11:21](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=681s)** Once you do this, you run your agent. Now, another good thing about Boundary is that since it's already capturing the output of your tool as well, you can use it to run assertions.

**[11:30](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=690s)** So you can take the output and assert that this time around, the tool call got blocked. So let's run this once.

**[11:41](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=701s)** Perfect. So you can see that agent one, which was the LLM, was stubbed. You can see the same input/output as the recorded, uh, trace, but the tool and the LLM ran live.

**[11:52](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=712s)** And you can see that for the tool, this time the output is blocked, and your assertion on the tool has passed because the order is blocked. So this is the power of merging your, uh, replayability traces with auto-generated testing and stubbing and assertions.

**[12:08](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=728s)** Tool and the LLM. So we just saw how Chronicle not only records your agentic sessions, but it also uses those recordings as test cases. Now, when we talk about testing in AI agents, I want to draw a very clear distinction here.

**[12:20](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=740s)** There are two ways of testing AI agents, and both of them are equally important. There's the deterministic testing and then the behavioral testing. The deterministic testing applies to, obviously, the deterministic nodes of your agent graph.

**[12:32](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=752s)** This could be your guardrails or your tool calls. Now, this is exactly where Chronicle shines because, as we just saw, Chronicle freezes the entire agent run as a context.

**[12:42](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=762s)** So you can use the LLM nodes context to stub the LLM outputs. This essentially kicks the probability out of the window, and your entire agent run can become a test case.

**[12:53](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=773s)** This is re-runnable, and since it never calls the model, it is free. On the behavioral side of things, you measure things like the tone of the agent or whether the trajectory it took was right.

**[13:03](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=783s)** This is more subjective, and this is where techniques like LLM as a judge are better off. Now, at this point, I want to talk about the key takeaways. First, stop chasing bitwise determinism through the API.

**[13:14](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=794s)** The fundamental principles on which the APIs are built today do not make this possible. Second, know what are variables for your session. For example, your LLM version or your build ID or your RAG chunks, and make sure that you are logging these.

**[13:28](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=808s)** Third, capture the full envelope. Don't focus on just the prompt. There are, there are a lot more ingredients that go into that final response. Fourth, use the replays to debug.

**[13:38](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=818s)** Make sure that you find the issues, fix the failures, and then finally, use the same trace as a test case. Fifth and final, keep the generation time variation alive.

**[13:47](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=827s)** Don't try to pin the temperature to zero. After all, that is what brings the agency into your agent. So the QR on your screen, you can scan that to get access to the code for Chronicle and a bunch of nicely written articles.

**[13:59](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=839s)** And finally, thanks again for your time, and we hope that the traces that you put today in your agent make sure that your on-call cycle tomorrow is much better.

**[14:08](https://www.youtube.com/watch?v=Lc8zRh9muoY&t=848s)** Thank you.
