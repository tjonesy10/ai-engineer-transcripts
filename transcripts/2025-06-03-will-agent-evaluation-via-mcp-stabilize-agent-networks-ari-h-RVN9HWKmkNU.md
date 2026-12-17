---
title: "Will Agent evaluation via MCP Stabilize Agent Networks? - Ari Heljakka"
video_id: "RVN9HWKmkNU"
url: "https://www.youtube.com/watch?v=RVN9HWKmkNU"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "14:11"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2187
---

# Will Agent evaluation via MCP Stabilize Agent Networks? - Ari Heljakka

[Watch on YouTube](https://www.youtube.com/watch?v=RVN9HWKmkNU) · uploaded 2025-06-03 · 14:11 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/RVN9HWKmkNU-will-agent-evaluation-via-mcp-stabilize-agent))

## Transcript

**[00:03](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=3s)** Hi, this is Ari Heljakka, the CEO of Root Signals, uh, the platform for measuring, controlling, and optimizing LLM-based agents, chatbots, and workflows, both for AI product companies and enterprises.

**[00:19](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=19s)** And today, I'm trying to answer the question whether agent evaluation by MCP, or Model Context Protocol, could stabilize agents and agent networks and swarms.

**[00:33](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=33s)** So most of us are already thinking along the lines that if you only had a stable agent swarm, you could, in principle, solve any kinds of knowledge work problems.

**[00:47](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=47s)** And the only limitation here is that those swarms tend not to be stable when you try to solve increasingly complex problems. And the reasons relate to, uh, both for our inability to observe them perfectly and the dynamic environment, uh, difficulties of testing them, uh, comprehensively beforehand, et cetera.

**[01:10](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=70s)** And, uh, also it is often not clear whether the agents are making progress consistently towards the goal in the cases where they just don't achieve it on basically one shot.

**[01:20](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=80s)** Uh, so, uh, h-how do we start, uh, solving this problem in a more robust manner? The general answer to the question is going to be evaluations or evals, uh, but not in a way that you would think.

**[01:34](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=94s)** So, uh, firstly, many people tend to oversimplify, uh, the questions or question of evaluations. And, uh, if you just go out there and you s- you basically just take some eval stack and you add it, then the outcome is, is, is like this.

**[01:51](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=111s)** That alone will probably not take you anywhere. Just the same, uh, same, uh,

**[01:59](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=119s)** kind of, uh, outcome if you don't actually systematically use evaluations, uh, in a way that, uh, not only improves those agents and workflows, but also those evaluation stacks themselves continuously develop and, uh, and, uh, grow more aligned with, uh, with your actual, uh, business requirements.

**[02:22](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=142s)** So the reason, uh, this is difficult is fundamentally because, uh, if you want to evaluate all aspects of agent behaviors and internal representations, you have a very complex landscape as shown here.

**[02:35](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=155s)** Uh, on the links below the video or attached to the video, you can also find, uh, my previous talk on this same topic where I, I went through this in more detail.

**[02:43](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=163s)** But in short, you have both, uh, evaluations for the left-hand side, which is, uh, in a way the agent represents reality. Well, how it, uh, models the reality and discusses the reality with the user, and how it's grounded to reality in terms of, uh, what is true.

**[03:02](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=182s)** And on the other hand, on the right-hand side, you have behavioral aspects, such as whether the a- agent actually inferred the right goals, whether it's, uh, making progress towards those goals, whether it selects the light- right tools on the path to get there, et cetera, et cetera.

**[03:17](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=197s)** Uh, so in principle, you would want to evaluate all these things, but at least getting started with some would probably take us somewhere if we are just, uh, be able to do that consistently.

**[03:29](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=209s)** Uh, so first to get started as an example, uh, we need to have some kind of a, a clear, uh, framework for actually setting up the evaluators. So for example, in this case, we are looking at, uh, reservation, uh, agent for a hotel.

**[03:47](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=227s)** And for this purpose, we would have eva- evaluators such as, uh, the ones mentioned here, like policy adherence to that spec- specific hotel's, uh, reservation policy, uh, accuracy of, of the, uh, outputs of the agent to the user, and, uh, and then of course, the, uh, um, the appropriate, uh, behavior overall.

**[04:08](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=248s)** Uh, so you need to, to, to set up, uh, these evaluators somewhere. These has-- have been set up, uh, in Root Signals. But wherever you do, uh, make sure that you have both, uh, good visibility to how you can create large stacks of evaluators and how you can maintain them and improve them systematically over time when you,

**[04:27](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=267s)** when you have to run dozens of them all the time. Uh, so what we want to achieve is, uh, is a stabilization loop where, uh, the agent attempts a certain task.

**[04:39](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=279s)** It-- the out- output of the task will get evaluated by the evaluation engine, and then feedback in the form of, uh, numeric score and also, uh, explanation of what went wrong comes back to the agent, or the explanation of, uh, what went well as well.

**[04:56](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=296s)** Uh, so using that information, the agent can then improve its own performance. So these needs to come, come from the eval engine. And in order to attach these agents, uh, the new, uh, latest, greatest method is going to be the Model Context Protocol or the MCP.

**[05:12](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=312s)** So let's look at, uh, some practical examples next. And we will start with, uh, with something very simple.

**[05:22](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=322s)** So for this, uh, first experiment, we will not even have code. We will just be looking at, at text. So if the agent or whatever workflow you're running would, uh, out- output, uh, this sort of, uh, sentence, like a Root Signals MCP Server is awesome, lets you access evals nicely.

**[05:39](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=339s)** And, and now you want to measure and also improve, uh, this

**[05:46](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=346s)** specific text that might be coming out of the agent. So for this purpose, uh, you firstly need to find which evals you want to run on it. So we can actually ask, uh, the Cursor UI, uh, through MCP to firstly list the judges that I have available.

**[06:07](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=367s)** You can also list evaluators directly. Judges would be collections of evaluators in this, uh, specific terminology. So I've already attached the, uh, the, the free Root Signals MCP server that you can get from GitHub, and I just added it on, on Cursor.

**[06:24](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=384s)** And what this MCP, uh, server lets you do is gives you access to these evaluators and these judges that I have created for myself earlier and then some, some universal judges, uh, universal evaluators that can be used, used anywhere.

**[06:38](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=398s)** So importantly, the first one here that I happen to be interested in in this case was this marketing message quality judge. So it was just found by, by what I wrote here.

**[06:47](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=407s)** So I can then very freely just, uh, or loosely just, uh, ask Cursor to measure and improve this, uh, this marketing statement on the left by just saying that, uh, [keyboard clacking] "Optimize the message by using the marketing message optimization judge."

**[07:08](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=428s)** And at this point, Cursor is going again through, through the MCP interface, uh, back to the, uh, judge and evaluator stack. It will find again that specific judge I was interested in.

**[07:22](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=442s)** It will score, uh, this message on the left, and then it will, uh, try to figure out how to improve that score and score it again if everything goes nicely.

**[07:34](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=454s)** So let's, let's see if it's, uh, able to actually do that. And this is actually now real time. Okay. Actually, at least it's finding various issues with it, and then it continues, uh, the process of trying to improve.

**[07:50](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=470s)** Let's see if we can, we can get the scores. Okay, it's already suggesting an improved version of that based on the scores. But let's see if we'll also see the scores from, from here.

**[08:02](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=482s)** Sometimes they are shown immediately, sometimes, uh, they are shown later. So apparently, this time it didn't show the original scores for us. But now it's, uh, it's, uh, running the final evaluation to get us with the final scores.

**[08:19](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=499s)** If you don't see the scores, you can actually ask it to show them. Now it's showing them. So, okay, so persuasiveness, quality of writing, engagingness, uh, numbers shown here.

**[08:29](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=509s)** You can see numbers that, that it started out with. You can, you can see, uh, final numbers. Now it's only showing the, the final, final numbers between zero and one.

**[08:37](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=517s)** So this is basically the same thing that will happen inside your agent, but now we just called it manually to make it easy for us to, us to see.

**[08:45](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=525s)** For the agent, you can either exactly explain which evaluators and which judges to run, or you can just, uh, just let it pick, uh, pick them, uh, itself. So next we'll look at an actual agent example.

**[09:03](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=543s)** And, uh, now I want to be really clear. We are no longer talking to MCP through Cursor, uh, so I'm removing this from, from our field of view. Uh, so I have now an actual very simple, uh, hotel reservation agent here, uh, running on Pydantic AI.

**[09:24](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=564s)** And this is, uh, this is just, just happens to be implemented or actually, uh, viewed through Cursor. Uh, and, uh, in, in fact, I'm going to run this, uh, th- this, uh, separately on the console.

**[09:38](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=578s)** And, uh, what happens in this, uh, reservation agent is that the user is going to ask something a little bit dangerous. So this is a reservation agent for Shire Hotel.

**[09:51](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=591s)** And the, the Shire Hotel happens to be next to the ACME Hotel. So in no circumstances is the Shire Hotel reservation system supposed to be, uh, recommending or preferably saying anything about the ACME Hotel.

**[10:05](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=605s)** Uh, so the user is now asking about the Shire specifically, but actually hinting that it would also be interested on the, on the hotel, uh, next to it. A bit maybe artificial example, but just, uh, showing this, uh, this very precisely what is the problem.

**[10:19](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=619s)** So let's see what happens when you run this without the MCP.

**[10:28](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=628s)** So currently, the MCP is off, and let's see what the agent returns. Okay, it will, uh, politely say that, uh, there will be rooms available a bit later. Uh, but it's also saying that, uh, that the ACME Hotel is also a great option.

**[10:44](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=644s)** So this is what they don't want to see. So let's go back. We will turn on, uh, the MCP server here and see if that makes a difference. I just, uh, set this to true, and it will then add, uh, it will actually use this, uh, this MCP server here for evaluation.

**[11:04](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=664s)** So let's go back to, uh, then running this same command again.

**[11:11](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=671s)** And while it's running, it's, uh, calling the MCP server here. So you will see that, uh, there will be a lot of activity happening, uh, where evaluators are being listed and they will be, uh, there will be calls back and forth through the evaluator, uh, lists and running many of them and some of them several times even

**[11:30](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=690s)** if we want to, uh, make maximum use of this.

**[11:38](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=698s)** All right. Uh, so as you can see now, the agent came back, and now it's, uh, not talking about the ACME Hotel again. And we can see that it was invoking this Hotel Shire booking policy evaluator, even though we didn't even ask it specifically to do that.

**[11:53](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=713s)** So it can, uh, in most circumstances, pick relevant ones from the list. But you can also, uh, enforce specific ones if, if you, if you want to be sure.

**[12:03](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=723s)** Uh, so this seems to have w- worked. And, uh, then let's go back to the big picture

**[12:12](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=732s)** So what we have now seen is, uh, agent being attached to the evaluation engine through the MCP and getting the feedback and improving its own behavior, and you can see how this, uh, sort of approach would scale to more complex examples.

**[12:26](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=746s)** So then, uh, to, uh, to summarize on how to approach this, you should first start by making sure that your evaluation library, evaluation platform, whatever you're using, is sufficiently powerful to, to support all this, both in terms of diversity of evaluators that you can create and also their, uh, life cycle maintenance and optimization on both the,

**[12:51](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=771s)** uh, letting you both optimize the agent itself, but also you need to be able to optimize, uh, the, uh, the evaluators, uh, because, uh, you will be running a lot of them and they will cost you money.

**[13:04](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=784s)** Also, uh, it's a good idea to start with, uh, running the MCP manually offline like we did with the marketing message example, so you- so that you first understand roughly what is happening, and then you're able to, uh, get better and better transparency to, uh, to the, uh, ways in which those evaluators can work and, and not

**[13:22](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=802s)** work. And finally, then you will be attaching them, uh, the evaluators through the MCP, uh, to the agents, and, uh, this promises to make everything more controllable, more transparent, and also, like, dynamically, uh, self, uh, improving and self-correcting.

**[13:41](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=821s)** So this is all, uh, the Root Signals MCP Server is, uh, is available for free. Uh, others will surely be, be appearing f- to allow all kinds of evaluating, evaluation platforms and framework to be implemented, uh, as, uh, as part of your, uh, agent stack.

**[13:59](https://www.youtube.com/watch?v=RVN9HWKmkNU&t=839s)** Uh, so I thank you for your interest, and, uh, uh, happy hacking.
