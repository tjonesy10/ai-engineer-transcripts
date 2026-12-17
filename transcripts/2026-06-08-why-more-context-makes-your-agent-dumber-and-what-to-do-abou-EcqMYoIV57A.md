---
title: "Why More Context Makes Your Agent Dumber and What to Do About It — Nupur Sharma, Qodo"
video_id: "EcqMYoIV57A"
url: "https://www.youtube.com/watch?v=EcqMYoIV57A"
upload_date: "2026-06-08"
date_precision: "exact"
duration: "26:27"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4384
---

# Why More Context Makes Your Agent Dumber and What to Do About It — Nupur Sharma, Qodo

[Watch on YouTube](https://www.youtube.com/watch?v=EcqMYoIV57A) · uploaded 2026-06-08 · 26:27 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/EcqMYoIV57A-why-more-context-makes-your-agent-dumber))

## Transcript

**[00:00](https://www.youtube.com/watch?v=EcqMYoIV57A&t=0s)** [upbeat music] I'm Nupur.

**[00:15](https://www.youtube.com/watch?v=EcqMYoIV57A&t=15s)** I work with Qodo. Uh, at Qodo, we do agentic reviews. Uh, I have a background in DevSecOps, so I'm coming from an industry where everything was deterministic. The pipelines, they run, they crash.

**[00:29](https://www.youtube.com/watch?v=EcqMYoIV57A&t=29s)** If they crash, we fix them. Uh, to a place where we are doing agents, where nothing is deterministic. So, in my last few years, I have learned where and how agents fail, what are the learnings, and today I'll be sharing some of my learnings with you.

**[00:52](https://www.youtube.com/watch?v=EcqMYoIV57A&t=52s)** So, um, if you see the evolution of agents, it started with static prompts where it was a four K context window, and we tried to put whatever was important or whatever we deemed important, and the AI models will process it and provide you with the results, right?

**[01:12](https://www.youtube.com/watch?v=EcqMYoIV57A&t=72s)** When we started with that, that means that it was on us to tell LLMs what do they should, uh, they should look into. That means if we provide wrong inputs, we might not get proper results.

**[01:24](https://www.youtube.com/watch?v=EcqMYoIV57A&t=84s)** And then we thought maybe if the context window grows, if the context size grows, we can do better, we can have more inputs. And, uh, we started with agentic workflows.

**[01:34](https://www.youtube.com/watch?v=EcqMYoIV57A&t=94s)** So we created an agent. We get that... get them tools like search tool to go into search into documents and do something, uh, as a command. Then again, look into the search and do something, which again created kind of a loop where the tool does not know where to stop.

**[01:51](https://www.youtube.com/watch?v=EcqMYoIV57A&t=111s)** It thinks like, "I need more inputs." Again, going back and back. It's a loop.

**[01:58](https://www.youtube.com/watch?v=EcqMYoIV57A&t=118s)** To improvise on that, uh, nowadays multi-agents is becoming more popular. Create multi-agents, do a lot of stuff together. When we see it like that, we have a lot of agents working for you.

**[02:11](https://www.youtube.com/watch?v=EcqMYoIV57A&t=131s)** So a security agent trying to figure security concerns, a review agent trying to review the code, a coding agent trying to fix things. Now, again, the more the tools, the more issues you have.

**[02:24](https://www.youtube.com/watch?v=EcqMYoIV57A&t=144s)** Not every agent understands, and they have clash in their understandings where you don't get into the results.

**[02:34](https://www.youtube.com/watch?v=EcqMYoIV57A&t=154s)** So, what do we learn from here? What, uh, we see is context is not a problem. Day by day, the models are coming where you can dump a lot of context, a lot of data.

**[02:47](https://www.youtube.com/watch?v=EcqMYoIV57A&t=167s)** But does that make sure that the results you are getting is smart enough to give you everything or smart enough to decide what's important? If you see the current LLM models, we see a pattern where it takes the f- initial inputs you provide, it takes the last inputs, but the in-between context is basically removed.

**[03:11](https://www.youtube.com/watch?v=EcqMYoIV57A&t=191s)** So they don't focus on the in-between context. Agents look at the starting point, end point, and try to provide you the results. This is like a U-curve, where some of the things from the start, some of the things from the end make sense, but whatever you are providing in between that, that is not taken up.

**[03:29](https://www.youtube.com/watch?v=EcqMYoIV57A&t=209s)** Yeah.

**[03:30](https://www.youtube.com/watch?v=EcqMYoIV57A&t=210s)** How do you know this?

**[03:32](https://www.youtube.com/watch?v=EcqMYoIV57A&t=212s)** This is something which we are working on, and we are actually benchmarking things. So when we create agents, we try to see this is the context we provide to the agents.

**[03:40](https://www.youtube.com/watch?v=EcqMYoIV57A&t=220s)** Does it take this context into effect and also give us the results? So, we are working with multi-agentic architecture, where for each of the tasks we do, do for code reviews, we give the task to an agent and say, "Okay, give us the result."

**[03:56](https://www.youtube.com/watch?v=EcqMYoIV57A&t=236s)** Now, every time we... for example, code reviews, we try to see can we give all the context? Can we give the whole code base, for example, and see if we can get the results.

**[04:05](https://www.youtube.com/watch?v=EcqMYoIV57A&t=245s)** But we see that, that whenever we start working with that, the initial prompt or the initial goal which we start with, that is in focus. If we give something at the end as an input, that is in focus.

**[04:16](https://www.youtube.com/watch?v=EcqMYoIV57A&t=256s)** But all between context, like I have Jira, I have MCPs, can you look into that? The LLMs try to get rid of those things and push them to give...

**[04:26](https://www.youtube.com/watch?v=EcqMYoIV57A&t=266s)** make sense by themself. So, to s- have this or to make a way out of this, how we deal with is creating strategic solution for context optimization.

**[04:42](https://www.youtube.com/watch?v=EcqMYoIV57A&t=282s)** Rather than dumping everything down to the models and asking them to be smart enough to find out what is more important, uh, we usually try to see, okay, what we can do to make it a better context for the model.

**[04:55](https://www.youtube.com/watch?v=EcqMYoIV57A&t=295s)** There are s- lots of solutions in place if you see currently, and context engine is a buzzword. Like, everybody wants to create context engine and everybody wants to, uh, provide that.

**[05:07](https://www.youtube.com/watch?v=EcqMYoIV57A&t=307s)** But context engine is like a bouncer, right? So your high-speed car is going, and it acts as a bouncer and tells you, "This is more important." Now, if you have a large messy code base, it makes sense to create a context engine because it creates a search pattern, it create a ranking logic, so that whenever you ask

**[05:28](https://www.youtube.com/watch?v=EcqMYoIV57A&t=328s)** for a task, it looks for those rankings and say, "This is more important for you. Take it and work with it." The problem is the indexing part takes moderate effort, but the scaling is a challenge.

**[05:41](https://www.youtube.com/watch?v=EcqMYoIV57A&t=341s)** Like, if you start talking about six hundred repositories or seven hundred repositories, the mapping and the indexing starts to slow down, and it becomes, again, unpredictable to find or create a context engine if you are not actually into making context engine only.

**[05:59](https://www.youtube.com/watch?v=EcqMYoIV57A&t=359s)** There are- Lots of areas where agent can get more context instead of investing highly on context engine. Hierarchical summarization, where instead of creating or going through everything, a summary is created for each file and folder, so that when the agents try to find, they can try to read the summary and see if that is more important to

**[06:22](https://www.youtube.com/watch?v=EcqMYoIV57A&t=382s)** us or not, can be a good one. The only thing is that you need a lot of LLM processing. So every time a file is created or changed, some of the agents need to go and create a mapping for that.

**[06:34](https://www.youtube.com/watch?v=EcqMYoIV57A&t=394s)** So it's a high upfront, um, cost on, uh, LLM processing that is needed. Another way is knowledge graph. Now, knowledge graph is complex, but it works wonder when you have logical dependencies.

**[06:49](https://www.youtube.com/watch?v=EcqMYoIV57A&t=409s)** For example, you have one file which impacts another file, which again impacts other file. You can create a graph DB hosting. It is the initial input needed by the developer is very high.

**[07:02](https://www.youtube.com/watch?v=EcqMYoIV57A&t=422s)** It takes a lot of time to create that. But if you have complex logics or you have mul- dependencies on multiple repos, that works wonder.

**[07:11](https://www.youtube.com/watch?v=EcqMYoIV57A&t=431s)** For me, I think for most of the task, if you're not a product company, but if you're building agents for yourself or your processes, iterative retrieval works really s- good.

**[07:22](https://www.youtube.com/watch?v=EcqMYoIV57A&t=442s)** Because instead of even creating a summary, it creates kind of an index. So it's like a library card, which you give to your agents and say, "This is the topic.

**[07:31](https://www.youtube.com/watch?v=EcqMYoIV57A&t=451s)** If that is relatable to you, you can look deep into the code, uh, and, uh, look for the results." Again, it has quite, uh, cost impacts, but, uh, you do not have to invest a lot of energy.

**[07:45](https://www.youtube.com/watch?v=EcqMYoIV57A&t=465s)** The, uh, input re- uh, required by the developers to provide to the LLMs is low, and it provides better results. There is also option of self-correction, where you ask, uh, the LLMs to do something, and there is a critic node which looks and say if that is relevant to your initial goal or not.

**[08:06](https://www.youtube.com/watch?v=EcqMYoIV57A&t=486s)** In that case, if the context is lost, uh, you can again ask the agent to do it again, retry it again, because the critic node said this is not the right way.

**[08:16](https://www.youtube.com/watch?v=EcqMYoIV57A&t=496s)** It takes a little bit more time because it ta- adds a latency of running the agents and again, but it does not require a lot of input initially from the developers to create something.

**[08:31](https://www.youtube.com/watch?v=EcqMYoIV57A&t=511s)** Another challenge, uh, which I have seen people getting into when they create, uh, these, um, agents is the Orchestration paradox. Now, what it does is that now LLMs are becoming more and more smart.

**[08:47](https://www.youtube.com/watch?v=EcqMYoIV57A&t=527s)** So when you give them the task, they think like, "Okay, I should use this tool. Uh, maybe I can do better. I should research more on what should I use."

**[08:54](https://www.youtube.com/watch?v=EcqMYoIV57A&t=534s)** It goes into a loop that instead of actually s- looking into solve the problem, they look for the method to solve the problem. They hop on from one method to one...

**[09:04](https://www.youtube.com/watch?v=EcqMYoIV57A&t=544s)** another method, and most of the API tokens are wasted on finding a way to do it rather than doing it. So you will just go on the research mode.

**[09:15](https://www.youtube.com/watch?v=EcqMYoIV57A&t=555s)** For example, if you use Opus latest and greatest, they will try to see what is the best method to do it and challenging themself again and again, maybe not this, another way, another way, and it just goes into a loop of doing s- trying to do something rather than doing something.

**[09:34](https://www.youtube.com/watch?v=EcqMYoIV57A&t=574s)** To s- resolve this, uh, we worked with 80/20 hybrid approach. I think this is one of the most interesting, uh, outcomes I have seen or the way to en- resolve this infinite loop.

**[09:49](https://www.youtube.com/watch?v=EcqMYoIV57A&t=589s)** What our teams are doing is giving the latest and the greatest models or giving the agents power to research 80% of the time. So you give them the goal and say, "Okay, try to do whatever you can."

**[10:02](https://www.youtube.com/watch?v=EcqMYoIV57A&t=602s)** But the 20% of the task where you need final validation, you want summarization, that are not something which is free-flowing. That is more restricted. Those are more hard gates.

**[10:14](https://www.youtube.com/watch?v=EcqMYoIV57A&t=614s)** For example, if I get X results, I want Y. It's more deterministic so that the research which is coming from the 80% can be lowered down. Now, when you see, you can always say that the 80% tool can still go on and go into infinite loops.

**[10:32](https://www.youtube.com/watch?v=EcqMYoIV57A&t=632s)** We have mechanisms to work on that. For some organization do, they c- they do counter mechanism, where after four or five counters, you have to work with whatever was the last results.

**[10:45](https://www.youtube.com/watch?v=EcqMYoIV57A&t=645s)** For some of them, they have timeout counters, and after five minutes, whatever is the last tool or whatever is the last decision, you work with that and then go back if the results are not good.

**[10:55](https://www.youtube.com/watch?v=EcqMYoIV57A&t=655s)** But you can restrict that 80%. But in short, if you are using anything like discovery or you're trying to see which tool to use, you're trying to plan, those 80%, uh, research models are really good.

**[11:10](https://www.youtube.com/watch?v=EcqMYoIV57A&t=670s)** But if you are again trying to create a summarization, you're trying to see, okay, this is the research I have got, now I have to make a result out of it, the 20% works really well.

**[11:21](https://www.youtube.com/watch?v=EcqMYoIV57A&t=681s)** Now, for 80%, usually you use, uh, high reasoning models, latest and the greatest, but you don't need a, a high reasoning model for the 20% because those 20% things are doing deterministic.

**[11:34](https://www.youtube.com/watch?v=EcqMYoIV57A&t=694s)** They are-- You are actually telling them what is needed. For example, the critic node which we talked about. They don't need to research. They don't need to find out what is the best thing to do.

**[11:44](https://www.youtube.com/watch?v=EcqMYoIV57A&t=704s)** They just need to see what was your goal, what was the result you are trying to achieve, and, uh, how to provide or how to summarize that for that.

**[11:52](https://www.youtube.com/watch?v=EcqMYoIV57A&t=712s)** Also, things like if you think about what would be the next possible action. I have this result. What should I go and look for? That are things can be done by the 80% uh, dynamic models.

**[12:04](https://www.youtube.com/watch?v=EcqMYoIV57A&t=724s)** Whereas I have all the results from the 80% models, but what is the proper way or what is the proper, uh, results the g- uh, the user is looking into?

**[12:15](https://www.youtube.com/watch?v=EcqMYoIV57A&t=735s)** Those kind of decisions can be taken by the 20% model.

**[12:22](https://www.youtube.com/watch?v=EcqMYoIV57A&t=742s)** Finally, uh, this is again an interesting failure which we have seen, where as the context grows, teams think, "Okay, we can do everything with one agent because the context window is quite great, right?

**[12:35](https://www.youtube.com/watch?v=EcqMYoIV57A&t=755s)** We can put everything. We can ask an agent to, uh, do, uh, the testing part. We can ask the da- agent to do review part. We can ask the agent all the kind of things because the context is same, and they can provide us the results."

**[12:48](https://www.youtube.com/watch?v=EcqMYoIV57A&t=768s)** That make sure that the... when the agent is going forward, it get overwhelmed with the inputs. And again, it tries to start losing, uh, what was the original task.

**[12:59](https://www.youtube.com/watch?v=EcqMYoIV57A&t=779s)** So maybe you give four tasks to the agent and somewhere down the line, it focuses on two tasks, so you get great results for the two tasks, but the other two just, just get lost in the middle.

**[13:10](https://www.youtube.com/watch?v=EcqMYoIV57A&t=790s)** For those particular purpose, we have something called mixture of agents, and that's, that's where you hear a lot of buzz about multiple agents or multi-agentic architecture, where you create instead of one big agent, we create issue expert agents.

**[13:28](https://www.youtube.com/watch?v=EcqMYoIV57A&t=808s)** We create small, small agents which are doing great in a, a specific task which they have provided. Now, to build on top of that, each of the agent come up with their own interesting ideas or results.

**[13:42](https://www.youtube.com/watch?v=EcqMYoIV57A&t=822s)** How to make sure those results combine and make sense together? Because, for example, I am trying to search for a vacation. I give an agent to find the best hotel, another agent to find the best location, another agent try to find best flights.

**[13:59](https://www.youtube.com/watch?v=EcqMYoIV57A&t=839s)** But all three of them gives me different result. The, uh, hotel is in Greece. Uh, the flight is from Amsterdam to, um, maybe Portugal, and everything just doesn't make sense, right?

**[14:12](https://www.youtube.com/watch?v=EcqMYoIV57A&t=852s)** So for that particular purpose, there's a concept called a judge agent. What it does it, it tries to get all the results and see if they can make sense together.

**[14:22](https://www.youtube.com/watch?v=EcqMYoIV57A&t=862s)** So now you are doing all the greatest things from different agent, getting the best results from their part. But a judge agent help us to combine these and make one sense out of it instead of getting so many things which doesn't make sense together.

**[14:41](https://www.youtube.com/watch?v=EcqMYoIV57A&t=881s)** Something similar is implemented by us. So this is our architecture, uh, Qodo's architecture, where for the code reviews, we are using the same, uh, formula. So as part of a PR review, we have a context collector which actually goes and collect context from the PRs.

**[15:01](https://www.youtube.com/watch?v=EcqMYoIV57A&t=901s)** It go collect context from the context engine. It, uh, co-collect context from the tools. But then it does not start working and, uh, giving you the reviews. It actually bifurcates all the context it has provided and pass it on to different agents.

**[15:17](https://www.youtube.com/watch?v=EcqMYoIV57A&t=917s)** Now, what these agents do is basically specializing in what they are supposed to. For example, there will be a security agent trying to find security flaws. There might be a agent try to code.

**[15:29](https://www.youtube.com/watch?v=EcqMYoIV57A&t=929s)** There might, uh, code differences. There might be an agent trying to find the Jira issues. Once all these ir- agents give us back, a judge agent actually looks for the results and say, "Okay, these are interesting enough, but is it relevant to you?"

**[15:44](https://www.youtube.com/watch?v=EcqMYoIV57A&t=944s)** We can again go back in the context engine, look into the PRs and see out of the 10 things which is provided by you, how many of them actually make sense for your thing.

**[15:54](https://www.youtube.com/watch?v=EcqMYoIV57A&t=954s)** So again, refining the results, uh, to make sense to you.

**[16:01](https://www.youtube.com/watch?v=EcqMYoIV57A&t=961s)** Yeah, I think that was it from my side. Uh. [clapping] [laughs]

**[16:08](https://www.youtube.com/watch?v=EcqMYoIV57A&t=968s)** Any questions?

**[16:10](https://www.youtube.com/watch?v=EcqMYoIV57A&t=970s)** Yes. Um, in practice-

**[16:13](https://www.youtube.com/watch?v=EcqMYoIV57A&t=973s)** Mm-hmm

**[16:13](https://www.youtube.com/watch?v=EcqMYoIV57A&t=973s)** ... how do you let the swarm communicate with each other?

**[16:17](https://www.youtube.com/watch?v=EcqMYoIV57A&t=977s)** Uh, you are talking about the agents?

**[16:20](https://www.youtube.com/watch?v=EcqMYoIV57A&t=980s)** So you have agent A and agent B and the judge. I can imagine they write to a file system, or do you have some kind of tool proprietary or?

**[16:28](https://www.youtube.com/watch?v=EcqMYoIV57A&t=988s)** Uh, we ch- we use, uh, LangChain at the bottom, uh, and that is being used to communicate and build infrastructure for, uh, different agents.

**[16:38](https://www.youtube.com/watch?v=EcqMYoIV57A&t=998s)** Do you know what LangChain uses for that? Like, just collects the responses and then shoves it back into the prompt of the next agent?

**[16:47](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1007s)** Yes. Yes. Yes. Yes. That- that's what. So what we do is we try to cr- uh, get the results and create a prompt for the next agent. And if it's multiple things, again, there is an agent just to collect the results and create a better prompt, uh, which is refined for the next agent.

**[17:05](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1025s)** Okay.

**[17:06](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1026s)** Have you thought about a calibration step for each agent?

**[17:10](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1030s)** When you say the calibration, can you t- tell me more-

**[17:12](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1032s)** The calibration, right? So you... When you do a code review with an agent, right? You need at least, what I heard today multiple times is doing some kind of calibration, right?

**[17:25](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1045s)** That you actually tell that what is good and what is bad.

**[17:28](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1048s)** Yes. So when you say it like that, uh, and let me know if that makes sense for your question or not. We do calibration in a form. We check what we have as a context.

**[17:40](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1060s)** So for example, uh, when we get the code reviews, LLM does not know what is important for you or how do you work. So for example, an LLM when they gets input, they get input from healthcare industry, they get from retail industry, they get from finance industry.

**[17:57](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1077s)** And all of them can use same Java framework in different ways. Uh, different, uh, things are important for them. The rest of them doesn't make sense. So what we do is we give you two different options to tell the agents how to perform or what to work on.

**[18:15](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1095s)** One, uh, part is we give them the PR history. So we index all your PR and see when was the last time something like this was identified and compare the current submission, if that is-

**[18:30](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1110s)** Yes, yes, yes, yes. We do the... So the changes we, uh, you make to the code, we look into if we can see something similar in the past. That again is, uh, transferred to the context twice.

**[18:42](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1122s)** First is when we are actually giving context to the sub-agents to find things for you, and another time to the judge agent, so that when I get fifteen different recommendations for your code review, my judge agent can look into what was there before, how did your reviewer commented, how your developers commented, and based upon that decide if

**[19:03](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1143s)** that is worth providing to your developers or not. And the other part is-

**[19:07](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1147s)** And this happens for every agent?

**[19:09](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1149s)** For every agent, yes.

**[19:10](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1150s)** Okay. And, and if I understood you right, you don't share the context between the agents, right? So you have the, the co- a specific context for every agent.

**[19:22](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1162s)** Yes. We are trying to resolve that new part that instead of dumping everything to the LLM, we, uh, take the part which is more important. We use a context engine for that.

**[19:33](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1173s)** We take the part which is more important and only provide that particular part to that particular agent.

**[19:39](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1179s)** Sorry, one more follow-up.

**[19:40](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1180s)** Yeah, sure.

**[19:41](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1181s)** Um, but I... But then for me it's not clear how you bridge the gap, right? Let's say you have an, uh, code quality agent, and you have a, I don't know, uh, um, what else agent, um, uh, uh, framework-specific coding review agent, right?

**[20:03](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1203s)** And then you basically, you only, as I understood-

**[20:08](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1208s)** Mm-hmm

**[20:09](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1209s)** ... um, you only share the specific information to each agent, right? And then basically each agent runs atomic, autonomously-

**[20:18](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1218s)** Yeah

**[20:18](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1218s)** ... right? Um, and doesn't have the full picture, right? And at least when, let's say as a human, right, and if you do code reviews, it's always good if you have a full perspective, right?

**[20:33](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1233s)** I, I would say, like, that kind of methodology would... it works for simple things like does it use linting? Does it use, I don't know, i- are tests implemented?

**[20:43](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1243s)** But when you think about, or at least I think when you think about the overall architecture, for example, to make architecture decisions, um, that covers security because everything is a balance and a, and a-

**[20:57](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1257s)** Yeah

**[20:57](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1257s)** ... and you have to weigh that somehow. So how, how do you solve that then?

**[21:02](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1262s)** Yes. So I think if you look into the older v- version of code reviews, you should ha- you used to have a senior engineer who knows your code, who knows what kind of packages you are using, and they can, uh, comment on if the developer has done something, uh, similar to what you're used to or did something,

**[21:20](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1280s)** uh, totally weird, right? Then you used to have a, a security person who used to see if you are providing all kinds of security. You are not hard coding your API keys, or you are not, uh, putting any SQL injections.

**[21:33](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1293s)** So all those kind of things the security experts know. On the other hand, if you are working with ISO compliance or SOC 2 compliance, there might be an auditor who might ask the, uh, team lead or the senior engineer, "Is your code, uh, being, um, you know, logged?

**[21:50](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1310s)** I-Is it logging the changes?" and so on. So previously as well, there were lots of people having specialized knowledge looking into those kind of areas specifically. Now, when the context is provided, it's always like, these are my security concerns which I always have to look into.

**[22:05](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1325s)** These are my architectural concerns. An architect might look from the architecture per- perspective. We can do that something similar, uh, with the agents as well because, for example, architecture security concerns, we have a web portal where architects can provide their guidelines for, uh, co- compliance people can provide their guidelines, and an agent can look into all those

**[22:25](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1345s)** guidelines and say, "Is it validated or not?" So if you see the

**[22:31](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1351s)** initial, uh, picture, the context collector knows everything, and then it provides relevant context to the agents.

**[22:39](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1359s)** So you, you enforce basically your customer to upload that, these kind of documents, right? Is that a kind of a requirement then? Or-

**[22:48](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1368s)** It-

**[22:49](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1369s)** Because, I mean, the system will have completely, let's say, different result, right, if you don't share them.

**[22:55](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1375s)** Exactly. So that's something which depends upon organization. There are some people who say, "We don't work with any rules or regulations, so just give me out of the box."

**[23:04](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1384s)** That also means that don't expect the agents to find something very specific to your working until and unless we have certain PR history. Because then again, the PR history kicks in and tells you what is relevant even then when you don't provide.

**[23:19](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1399s)** I'm not sure if the, if the PR history is really the best source, right? It-- I think it-

**[23:26](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1406s)** It can be one. It can be one of... It can-

**[23:29](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1409s)** Yeah.

**[23:29](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1409s)** So that's why there are various, uh, sources, right? So it's PR history, it's your reso- it's your... [phone message alert]

**[23:35](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1415s)** And somebody's cooking food at my home. [laughs] Yeah. But it, it can be, uh, one of the source. And that's why-

**[23:42](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1422s)** Yeah. And my question is like... Yeah, I mean, of course it can, it can be, right?

**[23:45](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1425s)** Yeah.

**[23:46](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1426s)** But at the end you need to decide, let's say also with jury, right, how much you weight, right? So like the new documents for the, let's say, the engineering principles, architecture principles, and compare, compare them to, let's say, your, your merge request-

**[24:04](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1444s)** Yeah, yeah, yeah

**[24:05](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1445s)** ... right away, right? But they can be completely out of the balance, right?

**[24:09](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1449s)** Um, it depends. It depends. So again, uh, I think it's, if you look into from one perspective, it's difficult to decide. But if you're getting the context from many angles, for example, PR history, that's one part.

**[24:22](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1462s)** But when you do the compliance and you tell in the compliance portal, this is really important. So we have various, uh, segments of it. It's an error, it's an, uh, a recommendation.

**[24:32](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1472s)** All those kind of things adds weight to a feedback to say if it's good or not. And every time your developer expe- uh, accepts a suggestion, it gets more weighted for the next one.

**[24:44](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1484s)** If it does not, uh, uh, accept the suggestion, it gets a less weight. So it's all about indexing and making sure those weights are managed somewhere.

**[24:53](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1493s)** How do you weight them?

**[24:54](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1494s)** Uh, two ways. One is, uh, by when you, when you give your recommendations, does your developer actually accept it or not? We, uh, index that.

**[25:03](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1503s)** Right.

**[25:03](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1503s)** Another way is, uh, from the past PRs, we try to find out similar issues identified and if your developer actually implemented them. So for example, some people are used to hard coding their, uh, API keys, and I literally had a tough, um, argument with the developer.

**[25:21](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1521s)** But this is how we do it. No, this should, this should not be the way.

**[25:24](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1524s)** And then-

**[25:24](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1524s)** Yeah, but-

**[25:25](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1525s)** That's, uh, and I think [phone message alert] it nicely matches also what I meant, right? So if you look in the, in, in the history-

**[25:32](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1532s)** Yeah

**[25:32](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1532s)** ... that happened doesn't mean it's, it's good.

**[25:34](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1534s)** It's g- Yeah. A-and, and that's the way where the system tries to tell you, "This is not good. This is not good." And then it's up to you and-

**[25:41](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1541s)** But only if you provide the guidance, right? Or-

**[25:44](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1544s)** No. It, uh, so there is something called bug fixes, and there is something called rules. So if you provide them as a rule, it will get, uh, highlighted, doesn't matter if you want it or not.

**[25:55](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1555s)** And then there are bugs where agent try to tell you there's something wrong, and if the reviewer also disagrees with it and did not implement, uh, 10 times, the reviewer might get it less weighted and give you.

**[26:06](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1566s)** Okay. Yeah. Interesting. Cool. Thank you so much.

**[26:11](https://www.youtube.com/watch?v=EcqMYoIV57A&t=1571s)** Thank you. [outro music]
