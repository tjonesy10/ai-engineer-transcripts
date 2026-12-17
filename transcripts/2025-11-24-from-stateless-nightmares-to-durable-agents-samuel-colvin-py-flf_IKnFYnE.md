---
title: "From Stateless Nightmares to Durable Agents — Samuel Colvin, Pydantic"
video_id: "flf_IKnFYnE"
url: "https://www.youtube.com/watch?v=flf_IKnFYnE"
upload_date: "2025-11-24"
date_precision: "exact"
duration: "22:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4472
---

# From Stateless Nightmares to Durable Agents — Samuel Colvin, Pydantic

[Watch on YouTube](https://www.youtube.com/watch?v=flf_IKnFYnE) · uploaded 2025-11-24 · 22:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/flf_IKnFYnE-from-stateless-nightmares-durable-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=flf_IKnFYnE&t=0s)** Hi, I'm Samuel from Pydantic, and today I'm gonna give a demo of Pydantic AI, Temporal, and Pydantic Logfire. I'll also cover Pydantic Evals. So we have in Pydantic AI support for Temporal and DBOS, two durable execution frameworks.

**[00:16](https://www.youtube.com/watch?v=flf_IKnFYnE&t=16s)** We're actually adding a bunch more. I think we've had something like five pull requests to add other durable execution or like workflow orchestration backends. But at the moment it's, it's these two, and I think it's fair to say Temporal are like the big incumbent in this space, and they're, they're kind of, I guess, leaders, leaders in how

**[00:33](https://www.youtube.com/watch?v=flf_IKnFYnE&t=33s)** you do this. To, to demonstrate this simple example of like I go ask an LLM a question, it replies, mostly just works, and we don't need the durable execution component.

**[00:43](https://www.youtube.com/watch?v=flf_IKnFYnE&t=43s)** So, but once we get into longer-running workflows, that's where it really becomes a problem. In particular, where we've done enough compute that we don't wanna lose it, or we've spent enough time on that compute that we really don't wanna have to start again for the user.

**[00:56](https://www.youtube.com/watch?v=flf_IKnFYnE&t=56s)** That's what, for example, I, I think OpenAI, it's-- I think it's public that OpenAI use Temporal for their, um, deep research, and I think some of the other LLM deep research do the same thing.

**[01:06](https://www.youtube.com/watch?v=flf_IKnFYnE&t=66s)** So I'll, I'll start with a kind of toy example, and then I'll move on to a more deep research type example. In fact, a deep research example. But before we get into that, let me, let me run this example without.

**[01:16](https://www.youtube.com/watch?v=flf_IKnFYnE&t=76s)** So this is a, uh, two agents that play, um, twenty questions. Um, so instead of just a yes/no answer, they get to give a little bit more detail like, yes, kind of, not really, no, completely wrong.

**[01:28](https://www.youtube.com/watch?v=flf_IKnFYnE&t=88s)** Um, that was because I was getting bored of waiting for them to take ages to succeed on the... with the just a yes/no. So we have an answerer agent, which is runs a relatively small model, Haiku 3.5, 'cause I didn't know 4.5 came out until about an hour ago.

**[01:41](https://www.youtube.com/watch?v=flf_IKnFYnE&t=101s)** And, and this basically takes a question and answers yes or well, with, with one of these answers, and it, it gets added into its context the, the, like, secret object that you're looking for, um, which in this example is a potato.

**[01:53](https://www.youtube.com/watch?v=flf_IKnFYnE&t=113s)** So and then we have the, um, questioner agent or the player agent has a bit more context on what it's gonna go and do. You don't need to read, read through all of this stuff.

**[02:03](https://www.youtube.com/watch?v=flf_IKnFYnE&t=123s)** This code is, i-is public now. It's a pull request, but I'll, I'll merge that afterwards, but you should get the idea. Um, and the way that the questioner agent gets to ask its questions is by calling a tool, ask_question.

**[02:17](https://www.youtube.com/watch?v=flf_IKnFYnE&t=137s)** Inside that tool, we run the other agent, the answer agent, to basically decide the answer to this question, and then we respond, and it takes a little bit of time to run.

**[02:26](https://www.youtube.com/watch?v=flf_IKnFYnE&t=146s)** You can see in this case it succeeded pretty quickly. Sometimes it's amazing how even these very simple questions, even very intelligent LLMs get themselves completely confused and go down some weird track and, and, like, get very confused.

**[02:39](https://www.youtube.com/watch?v=flf_IKnFYnE&t=159s)** But you can see in the last run that it asked a bunch of questions, got down to like, "Is this a ve... fruit or vegetable? Is it a fruit?"

**[02:46](https://www.youtube.com/watch?v=flf_IKnFYnE&t=166s)** No. So it knew it was a vegetable. Is it orange? And it worked out the answer was, was potato. But obviously, and here it is running again, I don't know how many steps it's gonna take.

**[02:56](https://www.youtube.com/watch?v=flf_IKnFYnE&t=176s)** Sometimes it can take up to like fifty steps to get this question right. And obviously the problem is if this dies, either because we have some unreliable, uh, endpoint within our system or because we're running in the cloud and Kubernetes decides it wants to scale or whatever it might be, if we run this again, we obviously have

**[03:16](https://www.youtube.com/watch?v=flf_IKnFYnE&t=196s)** to start from scratch. That is problematic in this case, uh, but you can imagine as the tasks get longer and longer, just restarting it gets more and more problematic.

**[03:26](https://www.youtube.com/watch?v=flf_IKnFYnE&t=206s)** So, uh, um, and I think the other thing to say about this, this like, um, twenty questions example is, although it's pretty simple to understand and it feels like a toy, it is actually directly equivalent to a deep research case where effectively the agent is, is like going off on a quest to go and find an answer

**[03:43](https://www.youtube.com/watch?v=flf_IKnFYnE&t=223s)** to a question where it needs to an-- ask the like, you know, troll at the bottom of the garden the, the other, like, uh, question to the next riddle to get to the next endpoint, right?

**[03:52](https://www.youtube.com/watch?v=flf_IKnFYnE&t=232s)** Like deep research is effectively this twenty questions just with like web, like web search or RAG or whatever it might be is your intermediate steps. So let's turn that twenty questions into a durable agent.

**[04:06](https://www.youtube.com/watch?v=flf_IKnFYnE&t=246s)** Um, so this is mostly the same code. For simplicity, I've actually copied it here, but you see we have our answerer agent. We need to wrap it in this TemporalAgent, which gives us another thing that behaves like an agent, uh, like a Pydantic AI agent, so it's also a subclass of AbstractAgent.

**[04:22](https://www.youtube.com/watch?v=flf_IKnFYnE&t=262s)** We do the same with our questioner agent. To keep things simple, we aren't doing the same, um, stuff about passing around the answer in context. We've just hard-coded the answer into the system prompt here for the, for the answer agent.

**[04:36](https://www.youtube.com/watch?v=flf_IKnFYnE&t=276s)** But apart from these, like adding the Temporal wrappers, you can, as I will show later, just, um, apply durable execution later. But here's where the, the Temporal bit comes in, and I'm not a salesperson for Temporal, and although the underlying stuff they do is am-amazing, I do think some of their Python abstractions are kind of ugly.

**[04:54](https://www.youtube.com/watch?v=flf_IKnFYnE&t=294s)** But anyway, the, the principle of Temporal is that you have workflows and activities, and workflows need to be entirely deterministic, and activities then need to do anything that is non-deterministic, like I/O in particular.

**[05:09](https://www.youtube.com/watch?v=flf_IKnFYnE&t=309s)** So you can basically do anything inside a workflow other than I/O and calling random. And if you're, if you, if that's the case, then you have a deterministic system.

**[05:18](https://www.youtube.com/watch?v=flf_IKnFYnE&t=318s)** And what you can think of what Temporal is doing in the background as it's running that workflow, and it's basically recording the every activity that runs and both the, the inputs to that and the outputs.

**[05:30](https://www.youtube.com/watch?v=flf_IKnFYnE&t=330s)** And so if you want to rerun it from like from the beginning to a certain point, it can basically plug in those answers. And I'll show what that looks like.

**[05:37](https://www.youtube.com/watch?v=flf_IKnFYnE&t=337s)** So this is how we define our workflow. The activities here are implicit. The point is that this TemporalAgent takes care of turning all of the I/O that you need to do to call an LLM into activities in the background, including tool calls.

**[05:52](https://www.youtube.com/watch?v=flf_IKnFYnE&t=352s)** So OpenAI claim to have Temporal support, but they don't support tool calls as activities, which to me makes it slightly a chocolate teapot. Like there's actually no point in having any of these things without, without tool calling or little, little point.

**[06:05](https://www.youtube.com/watch?v=flf_IKnFYnE&t=365s)** But We define our workflow like this. I think you can, for the most part, just copy-paste their, their definitions of how to do it. Here we have our play mechanism.

**[06:14](https://www.youtube.com/watch?v=flf_IKnFYnE&t=374s)** The point here is we're gonna, we're gonna connect to the Temporal server, which is what's gonna record the state of our task or our agent as it's executing and be able to resume and stuff.

**[06:24](https://www.youtube.com/watch?v=flf_IKnFYnE&t=384s)** I have Temporal running locally here. This is just the open source version of Temporal, which runs as a separate process, and I can restart that to kind of kill the state, and that's why we're connecting to localhost.

**[06:35](https://www.youtube.com/watch?v=flf_IKnFYnE&t=395s)** In production, you use Temporal's cloud. That's why they make so much money. Um, and here we, we run the worker. This is where we're actually gonna kick off our workflow.

**[06:44](https://www.youtube.com/watch?v=flf_IKnFYnE&t=404s)** In general, we just kick off our workflow with execute_workflow. We plu- pass in the, the workflow that we want to run. We pass the inputs. There aren't any inputs in this case because we just start, so there aren't any here, and it will then go and run.

**[06:58](https://www.youtube.com/watch?v=flf_IKnFYnE&t=418s)** And so if I run this, we will... You will see it start to, to execute.

**[07:06](https://www.youtube.com/watch?v=flf_IKnFYnE&t=426s)** You'll see it running. The only couple of things to note, there's a couple of log messages. Ah, and we immediately have this exception broken, and that was because to simulate some system that's unreliable inside the tool, I added 20% of the time it's gonna, it's gonna break.

**[07:22](https://www.youtube.com/watch?v=flf_IKnFYnE&t=442s)** What you will see is that Temporal has immediately taken care of continuing after that. So even though this broke, it will continue to run, and I may have set 20% to be too high, um, because it's now failing all the time, but it's actually gonna continue and deal with those runtime errors and just continue to operate absolutely

**[07:40](https://www.youtube.com/watch?v=flf_IKnFYnE&t=460s)** fine. Let me-- However, I think I dialed up 20% too high just before, so I'm going to... I'm going to actually see if this is gonna continue to operate.

**[07:49](https://www.youtube.com/watch?v=flf_IKnFYnE&t=469s)** Obviously, when you give a demo, everything suddenly grinds to a halt. Someone recently said they hate demos where everything goes to plan, and I said, "You never need to worry about that with me."

**[07:57](https://www.youtube.com/watch?v=flf_IKnFYnE&t=477s)** Um, I don't know why that has actually ground to a complete halt. I don't know whether that's it just repeatedly failing.

**[08:06](https://www.youtube.com/watch?v=flf_IKnFYnE&t=486s)** Let me-- I'm gonna kill Temporal server here and restart it so that we don't have the state stored, and I will clear this and run it again. And you should now see it succeeding most of the time and failing ten percent of the time.

**[08:19](https://www.youtube.com/watch?v=flf_IKnFYnE&t=499s)** So yeah, you see it now asking questions and occasionally breaking, good timing, but continuing. Um, so that's one of the things Temporal does. It just does the, like, retry logic that is like, well, you could implement without Temporal, but they do it very nicely.

**[08:33](https://www.youtube.com/watch?v=flf_IKnFYnE&t=513s)** But there are more powerful things. So let's say this process that's in the middle of running gets killed by Kubernetes. Now, so we go across here, and we, we just, like, kill it.

**[08:42](https://www.youtube.com/watch?v=flf_IKnFYnE&t=522s)** The process gets killed. Now, what I didn't show you is I also instrumented this with Logfire. So if we look at our, our workflow, we can see exactly what was going on here.

**[08:52](https://www.youtube.com/watch?v=flf_IKnFYnE&t=532s)** Um, and we, we can see what's going on here. We have the different calls to Claude, and then inside that we have-- we're running the activity, which is then running the, um, other agent.

**[09:02](https://www.youtube.com/watch?v=flf_IKnFYnE&t=542s)** But in particular, if we come to the top-level start for the workflow, I can take the, the workflow ID, and if we come back over to code here, you'll see I had some, some code in here to basically allow me to continue with a given, uh, resume ID and to continue a workflow.

**[09:17](https://www.youtube.com/watch?v=flf_IKnFYnE&t=557s)** Now, for the most part, you wouldn't have to do this. This is just for the sake of the demo. If I just reran the script again, it would kick off this workflow again, and it would run the two in parallel.

**[09:26](https://www.youtube.com/watch?v=flf_IKnFYnE&t=566s)** That would look really confusing. So instead of doing that, I'm, I'm specifically hanging on a particular workflow to finish so you can see what's going on. So if I r- if I run my script again, but I give it the workflow that was ongoing, now you see it's already whizzed forward to question six, and it's continuing to

**[09:44](https://www.youtube.com/watch?v=flf_IKnFYnE&t=584s)** operate. So we've got it to basically resume without having to add any resume code anywhere in our actual agent code. We just set up Temporal, and it works. And you can see exactly what's happened if you, um, look at Logfire.

**[09:57](https://www.youtube.com/watch?v=flf_IKnFYnE&t=597s)** What you will see is that, that whole, that first bunch of, um, calls to the LLM responded in like five milliseconds. So these were not actually sent to the LLM.

**[10:07](https://www.youtube.com/watch?v=flf_IKnFYnE&t=607s)** Temporal just returned the result, the kind of cached result that it already had for each of these cases. So we're able to effectively zoom forward to the point where it then continues to, to call the LLM.

**[10:19](https://www.youtube.com/watch?v=flf_IKnFYnE&t=619s)** It's, it's as if you've gone through everywhere that you're doing I/O, and you've set up, uh, caching on each individual call so that you can run your code. Uh, I see some people nodding, which is making me feel a bit better about explaining this.

**[10:30](https://www.youtube.com/watch?v=flf_IKnFYnE&t=630s)** But we don't have to do the inference. We don't have to wait the time. We can basically run our workflow codes. It's generally very fast because it's no I/O, it's just procedural, and it will just keep getting results instantly until it gets to the point where it needs to, needs to continue.

**[10:44](https://www.youtube.com/watch?v=flf_IKnFYnE&t=644s)** And you see in this case it's got itself completely confused, and it's off, um, wondering about whether this thing is a salad bowl. So you see how sometimes the LLM does well, sometimes it does, does terribly.

**[10:55](https://www.youtube.com/watch?v=flf_IKnFYnE&t=655s)** Um, I'm gonna... Actually I'll leave that running to see whether it... You see it's g- it knows it's related to food, but it's got itself really confused. Um, I will just say as, as it might interest you, just before this, I was k- wondering how the different models would perform.

**[11:08](https://www.youtube.com/watch?v=flf_IKnFYnE&t=668s)** And so I, I ran some evals with Pydantic Evals on these different cases, and you can see here we have... It's a bit hard to read on the screen, but, uh, GPT-4.1, Gemini, and Claude Sonnet 4.5.

**[11:23](https://www.youtube.com/watch?v=flf_IKnFYnE&t=683s)** And you can see the different assertion for each case, whether they passed or failed here. And you can see the, the average cost. You can see Gemini was way, way cheaper, way, way faster.

**[11:36](https://www.youtube.com/watch?v=flf_IKnFYnE&t=696s)** And somewhere we should have, if we look at an individual case, we have a, a, a metric for how many steps it took to succeed. I think maybe we have to scroll over.

**[11:45](https://www.youtube.com/watch?v=flf_IKnFYnE&t=705s)** Yeah, question count. You can see here Gemini was way quicker each time. I discovered subsequently having, having checked the results that actually the reason Gemini is way faster and answers much more quickly is it just invents an answer that's wrong, and I wasn't checking it.

**[11:58](https://www.youtube.com/watch?v=flf_IKnFYnE&t=718s)** So this is not perfect yet, but like, it's, uh, the, the ev-- There's, it's definitely an interesting case for evals and seeing and, like, working out which model is actually better because they're definitely not particularly good at it by default.

**[12:08](https://www.youtube.com/watch?v=flf_IKnFYnE&t=728s)** But yeah, in my naive case, Gemini did way better, but that's not representative. Anyway, I'm gonna leave that 'cause it's got forty-six steps in, and it's still failing to work out that that thing's a potato.

**[12:19](https://www.youtube.com/watch?v=flf_IKnFYnE&t=739s)** I, I can show the evals case if you want, but I think it might be more interesting to look at a Deep Research case, which is a kind of more meaningful example of where you would run durable execution, um, and also doing stuff in parallel, which is also one of the things that, like, just works out of

**[12:34](https://www.youtube.com/watch?v=flf_IKnFYnE&t=754s)** the box with Temporal without you having to write any, any code. So this is my very quick last night hours attempt at building Deep Research. I honestly think it's as good as lots of the actual Deep Research systems.

**[12:47](https://www.youtube.com/watch?v=flf_IKnFYnE&t=767s)** So we have-- We define our plan for Deep Research, and this is, this is effectively our Deep Research plan. So it has an executive summary, what you would effectively pump out to the user about what I'm gonna go and do.

**[13:00](https://www.youtube.com/watch?v=flf_IKnFYnE&t=780s)** Then we have a list of web search steps. We maximum-- We have a maximum of five here, so it doesn't take forever. And then we have analysis instructions. And the point is that, like, I mean, I think this is one of the big change in AI this year, answering a bit the question I had on the other

**[13:14](https://www.youtube.com/watch?v=flf_IKnFYnE&t=794s)** Zoom. I think we've moved from thinking that, like, agents in the sense that... So there were t-three definitions of agents. There is the, like, AI definition, which is LLMs to-calling tools in a loop.

**[13:26](https://www.youtube.com/watch?v=flf_IKnFYnE&t=806s)** There is the tech definition, which is a microservice. And then there is the business definition, which is something that can replace a human. Um, ignoring the business definition for a minute, if you think about the AI and the, like, engineering definitions, we thought at the beginning of this year you would have one AI agent, one, uh, LLM

**[13:44](https://www.youtube.com/watch?v=flf_IKnFYnE&t=824s)** calling tools in the loop within each microservice. I think we've moved more and more to think that the agents are actually the kind of quantum of development. They are the, the, the microtasks that are doing--

**[13:56](https://www.youtube.com/watch?v=flf_IKnFYnE&t=836s)** that you build up to, to form a, like, what most people would think of as an agent, something that actually goes and autonomously completes a task. And so our Deep Research agent is actually made up of multiple agents.

**[14:05](https://www.youtube.com/watch?v=flf_IKnFYnE&t=845s)** So we have this plan agent, which goes off with a prompt, and it returns an instance. Structured data extraction gives you an instance of this Pydantic model, which is your plan to run it.

**[14:15](https://www.youtube.com/watch?v=flf_IKnFYnE&t=855s)** Then you have the search agent, which has access, in this case, to search tool, or I'll show using Tavily in the other case, um, which is using a, a faster model, Gemini Flash, uh, in this case.

**[14:26](https://www.youtube.com/watch?v=flf_IKnFYnE&t=866s)** And then you're using, in this case, I'm using Claude Sonnet 4.5 for the final analysis stage. So I suppose this is a bit what people talk about when they're leaning towards graphs.

**[14:36](https://www.youtube.com/watch?v=flf_IKnFYnE&t=876s)** I haven't built this in a graph, although I could, because it doesn't need a graph. It's not complex enough to need a graph. And durable execution is a way better way of getting snapshotting, but, like, much more granular support for, for durable execution.

**[14:48](https://www.youtube.com/watch?v=flf_IKnFYnE&t=888s)** We added a tool that allowed the analysis agent to do a bit more web search if it really wanted to. I don't think it uses it. But this is the actual Deep Research code.

**[14:57](https://www.youtube.com/watch?v=flf_IKnFYnE&t=897s)** So you can see how concise it is. We run the plan agent. We get back our plan. We run in parallel all of the search agents. So we're just using a TaskGroup from Python to run all of these.

**[15:10](https://www.youtube.com/watch?v=flf_IKnFYnE&t=910s)** We get those results, which will all be the, the text results of the different bits of search. We use format_as_xml to basically smash all of that into a massive lump of reasonably readable data for the analysis agent.

**[15:21](https://www.youtube.com/watch?v=flf_IKnFYnE&t=921s)** And then we go off and run the agent. And we run the kind of question that I'm asking AI relatively re-regularly for sales, which is find me a list of hedge funds that write Python in London.

**[15:30](https://www.youtube.com/watch?v=flf_IKnFYnE&t=930s)** And if I go and run this, uh, uv run Deep Research,

**[15:39](https://www.youtube.com/watch?v=flf_IKnFYnE&t=939s)** we'll see it starting to churn away. We can see it in the terminal with Logfire, but we can also

**[15:48](https://www.youtube.com/watch?v=flf_IKnFYnE&t=948s)** come over here to Logfire. Let me clear that. Um, go to the bottom here, and we can see this, this run here. As it's going on, it's, it's run the plan step in nine seconds, and you can see all of the search steps going on in parallel.

**[16:04](https://www.youtube.com/watch?v=flf_IKnFYnE&t=964s)** Once they've finished, it will start. You can see the analysis agent has just started. We can look at the individual searches, so you get a pretty good idea of what happened, the question it got asked, uh, the queries it decided to run, bunch of data from Medium, different sites, structured data, and then, like, the agent also bangs

**[16:25](https://www.youtube.com/watch?v=flf_IKnFYnE&t=985s)** in quite a lot of context, right? So this is each individual one of our, like, ten parallel searches, and now the analysis is gonna go and run with all of that input.

**[16:35](https://www.youtube.com/watch?v=flf_IKnFYnE&t=995s)** You can see so far we've sent-spent eight cents on this particular run. We'll see what it gets to by the time it finishes. But obviously, the problem with this is if I kill this now, it's just gonna die, and I'd have to restart from the beginning if I wanted to, to run it again.

**[16:50](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1010s)** So while that churns away, let me start introducing you to the durable execution example. Spoiler, it's gonna be pretty similar. I discovered last night that there's a bug with the Vertex SDK that means that you can't use it with Temporal right now.

**[17:06](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1026s)** So I swapped out. Uh, I think we should fix that, or at least I'll be whinging at, uh, DeepMind today to go and fix that. So I've switched it out to OpenAI Responses here, and I'm using Tavily instead of the built-in search.

**[17:20](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1040s)** Yeah, but other than that, this is all pretty similar code. I could have probably imported the code from the other module. I just decided to duplicate it just to keep things easy.

**[17:30](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1050s)** But you see again, we do the same thing. We wrap, uh, our agents in TemporalAgent. This analysis one can take more than, I think, whatever the default activity duration is 'cause it's a long, basically build up a, a summary.

**[17:42](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1062s)** So I give it a, I think it was taking longer than two minutes or whatever the default is, so I just gave it an hour so it was not gonna fail.

**[17:49](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1069s)** Um, and then the, the-- for me, the most powerful bit is everything here inside my workflow looks exactly the same. I don't have to do any crazy stuff to do parallelism.

**[17:59](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1079s)** I just use a TaskGroup exactly the same. I could use asyncio.gather. It's all just imperative Python code as you would be used to. I could have a-- If I wanted to run this periodically, I could sleep for seven days in here.

**[18:13](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1093s)** Temporal would take care of pausing everything. Again, I'm not here to be a Temporal salesperson. I don't love everything about what they do, but it's a pretty powerful way of thinking about code, where you don't have to do all the infra stuff.

**[18:24](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1104s)** And then ultimately, again smash all my context into the last agent and run it. And again, there's a bit of plugin stuff. I have to plug in log... Have add some plugins, add the agents as plugins.

**[18:35](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1115s)** But again, my code to actually go and s- kick it off is just execute_workflow, simple as that. And I asked it here slightly more controversial question of what's the best Python agent framework to use for durable execution and type safety?

**[18:48](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1128s)** And we will pray to God it gives the right answer when we run it in front of everyone. If I go and kick that off and run this

**[18:56](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1136s)** again, we should see it. If we come over here, we should see it running in Logfire. You can see we have the stuff related to kicking off the agent.

**[19:05](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1145s)** It's kicking off the workflow, excuse me, here, and we have the searches beginning to happen, happen. But the, the powerful bit here is, again, imagine that we're halfway through running all these searches.

**[19:16](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1156s)** We're about to start the final step, and something comes along and kills the process. And by... In general, you'd have to go and completely restart this process and run your deep, deep research all over again.

**[19:29](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1169s)** With Temporal, it will just go and rerun that workflow automatically. In this case, I'm restarting it and just running that one workflow. But y- in general, it would just automatically go and be restarted, and on the, the next time the Kubernetes comes up, the workflow will run as it would've done before, but it will get answers to

**[19:47](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1187s)** each individual question basically instantly. And so if it's not gonna fail for me, which it seems to be... There we are. It's started again. You see our plan took twenty-four milliseconds.

**[20:01](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1201s)** Search all took no time at all in the grand scheme of things because it just got the result back from Temporal immediately. And then the analysis, that was the, the, the task we needed to, that we haven't run yet, obviously, that needs to go and start again 'cause that's an activity, and you can't...

**[20:16](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1216s)** Activities obviously have to run again from scratch. And so once that finishes, I think it does take quite a long time. Maybe I can show the previous output, or did we not get to displaying the previous output?

**[20:29](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1229s)** Did it ironically actually fail the time before? But hopefully once this finishes, we should be able to see, uh, its analysis, which, you know, I think is on a par with what I see from the other Deep Research things.

**[20:40](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1240s)** Obviously, there will be some, there's some UI work to do to display this in a nice deep, Deep Research interface. There we are. It's completed, and it has primary recommendation is Pydantic AI with Temporal.

**[20:51](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1251s)** So it, it, it did what I hoped it would do, and you see it's given a reasonable report here of like the relative trade-offs of the other inferior agent frameworks, and it should have done an executive summary at the beginning with, with links.

**[21:04](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1264s)** Yeah. So it said Pydantic AI, LangGraph, obviously if you love snapshotting or writing unsafe code, type unsafe code, Temporal on its own, which makes sense. Yeah. So there's a, there's the summary.

**[21:15](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1275s)** That is the main stuff I had to show. I will merge the, the durable execution stuff in here. So go here. And I just... Other thing I wanna just say quickly while I have, I can't work out how to post a comment, but like you'll find it on Pydantic if you, if you, if you look for it.

**[21:29](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1289s)** Um, oh, I have f- I can do that. If anyone wants to take a picture of that QR code. The other thing I just wanted to mention, we're about to announce, uh, Pydantic AI Gateway.

**[21:38](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1298s)** So if anyone wants to try it early, let us know. Um, but yeah, that platform will be landing soon. You'll be able to use Pydantic AI Gateway directly to buy inference from any of the big models or most of the open source models and self-hosting for enterprise, all the observability stuff.

**[21:54](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1314s)** But I, I'll, I'll save you the full spiel, but that's coming soon. I think some of you will find it interesting. That's it. Thanks so much for watching. If you wanna learn more about Pydantic AI, Pydantic AI Gateway, or Pydantic Logfire, please scan these QR codes.

**[22:07](https://www.youtube.com/watch?v=flf_IKnFYnE&t=1327s)** If you have any feedback, uh, please come and talk to us. Thanks so much for listening.
