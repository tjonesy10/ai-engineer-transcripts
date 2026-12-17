---
title: "RLM: Recursive Language Models for Large Codebases - Shashi, Superagentic AI"
video_id: "8oyalrfwgjw"
url: "https://www.youtube.com/watch?v=8oyalrfwgjw"
upload_date: "2026-07-12"
date_precision: "exact"
duration: "17:27"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2429
---

# RLM: Recursive Language Models for Large Codebases - Shashi, Superagentic AI

[Watch on YouTube](https://www.youtube.com/watch?v=8oyalrfwgjw) · uploaded 2026-07-12 · 17:27 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/8oyalrfwgjw-rlm-recursive-language-models-large-codebases))

## Transcript

**[00:00](https://www.youtube.com/watch?v=8oyalrfwgjw&t=0s)** Hello, and welcome to this online track talk for the AI Engineer World’s Fair 2026.

**[00:08](https://www.youtube.com/watch?v=8oyalrfwgjw&t=8s)** Today, we're going to explore the concept of RLM, also known as Recursive Language Models, and how we can use those concepts for larger code bases. My name is Shashi.

**[00:21](https://www.youtube.com/watch?v=8oyalrfwgjw&t=21s)** I'm a founder of Superagentic AI. First of all, let's be clear that RLM paper has been published by MIT & Friends. As you can see, there's a full paper.

**[00:32](https://www.youtube.com/watch?v=8oyalrfwgjw&t=32s)** You can read about it. But the purpose of this talk is how you can use the concepts of RLM, and you can use into your own workflow to implement your own harnesses.

**[00:43](https://www.youtube.com/watch?v=8oyalrfwgjw&t=43s)** So first of all, what's the problem? If you're using the coding agents for smaller repos or on monorepos, they works exceptionally well. But if you have ever tried it with the monorepos with the large context, you know there's a context problem.

**[00:58](https://www.youtube.com/watch?v=8oyalrfwgjw&t=58s)** As the context grows, the performance degrade. And if you're working with the monorepos, this problem get worse. In this talk, we will see we selected the code base and the concept of RLMs are relevant for the larger code bases.

**[01:15](https://www.youtube.com/watch?v=8oyalrfwgjw&t=75s)** If you use the coding agents, then you probably saw that there are different approaches that other coding-agent harnesses have been taken to solve this problem. Most common approach is searching using the tools like grep.

**[01:28](https://www.youtube.com/watch?v=8oyalrfwgjw&t=88s)** So basically, there's a file system and the coding-agent harnesses search using these tools.

**[01:34](https://www.youtube.com/watch?v=8oyalrfwgjw&t=94s)** The second approach, you've probably seen that the semantic search or the local search. So idea here is basically you can search through the code and curate the context. Another approach is the long context get compressed, and you can use the summarized version of the context.

**[01:54](https://www.youtube.com/watch?v=8oyalrfwgjw&t=114s)** And there are some memory solutions available in the market as well that you can use to persist the memory for the coding agent.

**[02:05](https://www.youtube.com/watch?v=8oyalrfwgjw&t=125s)** First of all, let's explore the RLM idea. The core thesis of the RLM is you need to externalize the context management into programmable execution environment, meaning you should have a separate dedicated environment, so that model can operate on that.

**[02:23](https://www.youtube.com/watch?v=8oyalrfwgjw&t=143s)** In this case, for example, your whole repository is treated as a data that model can operate on. Then model can write the code to inspect, slice, and compute the relevant chunks or values you can then feed into the main context window.

**[02:42](https://www.youtube.com/watch?v=8oyalrfwgjw&t=162s)** So basically, rather than putting everything into the model's context, create a separate dedicated environment, give them a coding agent or REPL, and then model write the code to curate the context that can be used into the main.

**[02:59](https://www.youtube.com/watch?v=8oyalrfwgjw&t=179s)** So it's another context management technique proved to be very effective. Could be also be used as a memory layer for your coding agents.

**[03:10](https://www.youtube.com/watch?v=8oyalrfwgjw&t=190s)** Let me summarize this, giving you a simple analogy. Imagine you are a lead software engineer and assigned to the new project with a huge code base.

**[03:22](https://www.youtube.com/watch?v=8oyalrfwgjw&t=202s)** Imagine that's monorepo. How does that lead engineer deals with the code? So rather than reading each line of code line by line, engineer probably inspect the code base, make some notes, see what are the project's dependencies, how it is structured.

**[03:42](https://www.youtube.com/watch?v=8oyalrfwgjw&t=222s)** If it's something else, uh, is not understood by the engineer, engineer probably ask to another engineer or expert to get some ideas. And the same concepts applied in RLM.

**[03:55](https://www.youtube.com/watch?v=8oyalrfwgjw&t=235s)** So large project like the files and docs and texts and configs because repository has a lot of things. And the programmable REPL, it's kind of a notebook that engineer makes a note about the code base that can be used.

**[04:08](https://www.youtube.com/watch?v=8oyalrfwgjw&t=248s)** Researching, he may be using other techniques, or maybe he's writing some script to search something from the repo.

**[04:16](https://www.youtube.com/watch?v=8oyalrfwgjw&t=256s)** And then if he's stuck, then he ask another engineer or specialist where it come to the LLM query. An LLM query is basically asking another model environment to get an answer from.

**[04:31](https://www.youtube.com/watch?v=8oyalrfwgjw&t=271s)** And once they get answer, then the loop continues. And at the end, it returns the clean note synthesis.

**[04:40](https://www.youtube.com/watch?v=8oyalrfwgjw&t=280s)** So the recursion part here is engineer ask another specialist using LLM query. That can be

**[04:48](https://www.youtube.com/watch?v=8oyalrfwgjw&t=288s)** one question or that can be number of questions. So this is where the recursion comes in picture.

**[04:54](https://www.youtube.com/watch?v=8oyalrfwgjw&t=294s)** Loop is basically you have repo, uh, as your context, and then the model writes the REPL code to get some relevant context

**[05:06](https://www.youtube.com/watch?v=8oyalrfwgjw&t=306s)** that returns the bounded observation. And if we-- if loop needs more information, it passes through the LLM query, where it asks another language model or another system to get the response,

**[05:21](https://www.youtube.com/watch?v=8oyalrfwgjw&t=321s)** return the value, and continue the loop. And the loop get terminated until we get a final results.

**[05:31](https://www.youtube.com/watch?v=8oyalrfwgjw&t=331s)** Why are we talking about the code base and not the big context in terms of like, uh, other things, for example, books or dictionaries? Code base is different. It has directories, it has test, it has some imports, it has dependencies, it has tests, it has pictures, it has configuration files.

**[05:50](https://www.youtube.com/watch?v=8oyalrfwgjw&t=350s)** So the code base is not only just, um, the text, it is a structured data. And the model need to understand and reason over the text. That's why I chose this scenario to use the code bases to prove these concepts of RLM.

**[06:09](https://www.youtube.com/watch?v=8oyalrfwgjw&t=369s)** Now let's switch the gear and talk about our own library that we created at Superagentic AI called rlm-code. You can see rlm-code's landing page here,

**[06:22](https://www.youtube.com/watch?v=8oyalrfwgjw&t=382s)** where this is just a research playground where you can implement the concepts of RLM.

**[06:29](https://www.youtube.com/watch?v=8oyalrfwgjw&t=389s)** We have, um, documentation that you can take a look, and there's a-- the GitHub repository. It is completely open source project that you can use it

**[06:43](https://www.youtube.com/watch?v=8oyalrfwgjw&t=403s)** and play with it. RLM itself is a concept

**[06:50](https://www.youtube.com/watch?v=8oyalrfwgjw&t=410s)** and a pattern, and you can implement that concept and pattern in your own way. There are official authors also wrote some implementation in their GitHub repos. It's called RLM and RLM Minim- Minimal.

**[07:07](https://www.youtube.com/watch?v=8oyalrfwgjw&t=427s)** You can refer that. Implementation of RLM in DSPy.RLM. So Omar is author of RLM, and he is also author of another popular framework called DSPy. So DSPy got RLM implementation inside it.

**[07:26](https://www.youtube.com/watch?v=8oyalrfwgjw&t=446s)** However, you should treat they are completely different. So RLM is a pattern, and you can implement in your own ways. You can find there are various other people implemented RLM in their own way, and

**[07:41](https://www.youtube.com/watch?v=8oyalrfwgjw&t=461s)** in the similar way, we implemented rlm-code as our own independent harness that we will be using in this live demo.

**[07:50](https://www.youtube.com/watch?v=8oyalrfwgjw&t=470s)** rlm-code is just a reference implementation to demonstrate how the RLM concepts works under the hood.

**[07:59](https://www.youtube.com/watch?v=8oyalrfwgjw&t=479s)** So we have implemented something called RLM mode. We are using RLM as it is. We are not adding anything on top of RLM's ideas and RLM's paper. We are using the same concept of recursive calls, REPL execution.

**[08:14](https://www.youtube.com/watch?v=8oyalrfwgjw&t=494s)** However, you can run it with a local model, you can run with-- run it with cloud-based model, you can plug into any observability framework of your choice, and that gives you, like, a lot of flexibility around RLM.

**[08:31](https://www.youtube.com/watch?v=8oyalrfwgjw&t=511s)** You can also plug it into the framework of your choice. For example, you can use Pydantic AI or

**[08:39](https://www.youtube.com/watch?v=8oyalrfwgjw&t=519s)** Google ADK or something similar framework and implement ideas of RLM over there. In order to demonstrate this, we have created a source code repository where you can try this concept by yourself using MIT's RLM paper and rlm-code.

**[08:57](https://www.youtube.com/watch?v=8oyalrfwgjw&t=537s)** And we will see how these things works in a, in a practice.

**[09:03](https://www.youtube.com/watch?v=8oyalrfwgjw&t=543s)** So basically, we will show you the loop. This, you will understand this once you-- once we see this live demo and what all these files are doing, where, where is the context is being created, where the Python REPL has written a code, and where it is passed to the llm_query, and how we get the final results.

**[09:27](https://www.youtube.com/watch?v=8oyalrfwgjw&t=567s)** So that will be covered as part of the live demo. So we can cover this everything here. So in nutshell, how it looks like is basically it creates the REPL, and then observation, and the final recursive language output.

**[09:43](https://www.youtube.com/watch?v=8oyalrfwgjw&t=583s)** So let me jump into the live demo now. Okay, let's do the live demo of these concepts of RLM and rlm-code and how it works in a, the larger codebases.

**[09:55](https://www.youtube.com/watch?v=8oyalrfwgjw&t=595s)** So I have a code repositories here I have checked out, and let's open it into the editor so that we can see what's inside it. So as you can see, there's a demo target, which is, um, we are using rlm-code source as a, as a demo here.

**[10:15](https://www.youtube.com/watch?v=8oyalrfwgjw&t=615s)** And then we have some instructions that you can follow along, um, yourself. So basically,

**[10:23](https://www.youtube.com/watch?v=8oyalrfwgjw&t=623s)** you have a README file that you can use to use with your local model or... So we are going to use with the Gemini. So we will try this script and see what happen.

**[10:37](https://www.youtube.com/watch?v=8oyalrfwgjw&t=637s)** So right now, you can see we're using the Docker as a sandbox. If you see,

**[10:46](https://www.youtube.com/watch?v=8oyalrfwgjw&t=646s)** the Docker container has been just started for this RLM.

**[10:50](https://www.youtube.com/watch?v=8oyalrfwgjw&t=650s)** And now coming back to our execution, you can see that execution had just finished.

**[11:00](https://www.youtube.com/watch?v=8oyalrfwgjw&t=660s)** And in this execution, what you have seen, basically in the first step, model has written the, the REPL code that you can see here, and then it's built the evidence.

**[11:12](https://www.youtube.com/watch?v=8oyalrfwgjw&t=672s)** And after that, it also made the calls to the llm_query

**[11:19](https://www.youtube.com/watch?v=8oyalrfwgjw&t=679s)** with some prompt and got the result back. And after that, it gives the, the final answer. And as you can see here, we can have all this,

**[11:31](https://www.youtube.com/watch?v=8oyalrfwgjw&t=691s)** all this step coming back to the, the final answer.

**[11:37](https://www.youtube.com/watch?v=8oyalrfwgjw&t=697s)** And here you can see the-- it made the two tool calls and how many-- the tokens is used, uh, for this model, that you can see it here.

**[11:48](https://www.youtube.com/watch?v=8oyalrfwgjw&t=708s)** And the good thing is that you can see all these traces in the rlm-code repositories. So for example, you can see all the runs. This is the run that we just did.

**[12:00](https://www.youtube.com/watch?v=8oyalrfwgjw&t=720s)** You can see all the sessions and all the observability that you can plug it into any of your observ-- favorite observability platform.

**[12:08](https://www.youtube.com/watch?v=8oyalrfwgjw&t=728s)** So this is the CLI path we just demonstrated, but we also have this, um,

**[12:17](https://www.youtube.com/watch?v=8oyalrfwgjw&t=737s)** Kind of coding agent style experimental, uh, harness where you can try the same thing. So first of all, let's connect with the Gemini model.

**[12:29](https://www.youtube.com/watch?v=8oyalrfwgjw&t=749s)** So you can connect with the Gemini model using the command

**[12:33](https://www.youtube.com/watch?v=8oyalrfwgjw&t=753s)** connect. You can, you can have a provider and the model name. Now you are connected. So you can also run

**[12:44](https://www.youtube.com/watch?v=8oyalrfwgjw&t=764s)** the doctor command and see if everything is okay.

**[12:55](https://www.youtube.com/watch?v=8oyalrfwgjw&t=775s)** Seems like doctor command found some warning, but this is related to Deep Agents, ADK and other frameworks which is not relevant to this demo. And the interesting part where we will be seeing is basically you are sending the prompt.

**[13:11](https://www.youtube.com/watch?v=8oyalrfwgjw&t=791s)** So for what we did now, we ran the command, and we asked the question. We specify the budget so that we don't-- not spending too much, uh, on this run.

**[13:21](https://www.youtube.com/watch?v=8oyalrfwgjw&t=801s)** But once we do that, as you can see, you have maximum steps, recursion depth, and it completed. It's this run,

**[13:32](https://www.youtube.com/watch?v=8oyalrfwgjw&t=812s)** and coming back with the results. We can also see that th-this thing into the, the research lab, where we can see the spin has been completed. We can see some rewards.

**[13:45](https://www.youtube.com/watch?v=8oyalrfwgjw&t=825s)** We can also see the trajectory, which is important part, where we can see the all the RLM loop. For example, the, the REPL and the code and the final output.

**[13:57](https://www.youtube.com/watch?v=8oyalrfwgjw&t=837s)** So-- And also we can see the, the events, when it started and when it ended. So you can play around with this rlm-code terminal user interface, which is kind of harness, and you can experiment your RLM ideas in here.

**[14:16](https://www.youtube.com/watch?v=8oyalrfwgjw&t=856s)** So I'm going to quit this for now,

**[14:18](https://www.youtube.com/watch?v=8oyalrfwgjw&t=858s)** and let's switch back to the slides. In a nutshell, what we just saw, basically our context has been loaded.

**[14:28](https://www.youtube.com/watch?v=8oyalrfwgjw&t=868s)** We have some REPL code written to extract some snippets. We also saw the llm_query has been called to get some more context from another model. This is where the recursion comes in picture, and we got the final result.

**[14:44](https://www.youtube.com/watch?v=8oyalrfwgjw&t=884s)** And we got the, the traces in JSONL format that you can import it into the any of the observability platform of your choice.

**[14:56](https://www.youtube.com/watch?v=8oyalrfwgjw&t=896s)** We also saw these results coming from different files. You can take a look at the source code that will be available, uh, for you. Let's talk about the real thing, how AI engineer

**[15:09](https://www.youtube.com/watch?v=8oyalrfwgjw&t=909s)** could use these concepts in the real life.

**[15:14](https://www.youtube.com/watch?v=8oyalrfwgjw&t=914s)** And there are few things. For example, if you're dealing with a large source code and you want to, for example, root cause analysis or onboarding of the repositories or some unfamiliar repos.

**[15:29](https://www.youtube.com/watch?v=8oyalrfwgjw&t=929s)** So there are few use cases you can from here and probably try to use RLM concepts over there.

**[15:37](https://www.youtube.com/watch?v=8oyalrfwgjw&t=937s)** Basically, you can design your own harness, um, based on your needs, so that should capture the whole trajectory. All these things like the planning, coding, observation, subcall, budget, and the final output.

**[15:51](https://www.youtube.com/watch?v=8oyalrfwgjw&t=951s)** Now, coming back to the final point about RLM concepts and where it's been used.

**[15:57](https://www.youtube.com/watch?v=8oyalrfwgjw&t=957s)** I have recently came across a lot of the post on X saying the RLM concepts have been being used into the some of the proprietary things like the managed agent, dynamic workflows, using the RLM concepts under the hood.

**[16:11](https://www.youtube.com/watch?v=8oyalrfwgjw&t=971s)** So they have implemented one or more forms of RLM inside their agent harnesses. Recently, I saw that the Codex harness is writing the Python, Python code in the REPL that you can see to curate the context.

**[16:26](https://www.youtube.com/watch?v=8oyalrfwgjw&t=986s)** That is the one form of RLM I have seen myself. And obviously, Claude's managed agents or Gemini managed agents, they're all kind of concepts of RLM. So basically, you can get the harness in the sandbox, and then you can do the stuff.

**[16:41](https://www.youtube.com/watch?v=8oyalrfwgjw&t=1001s)** And the recent things about the dynamic workflows where one agent, given the, given the task, you can spawn multiple agents that have their separate sandboxes. They can work together and give back the final results.

**[16:54](https://www.youtube.com/watch?v=8oyalrfwgjw&t=1014s)** And the idea is basically generally coming from the, um, RLMs. A lot of software factories concepts are probably using the RLMs, but we are not sure yet. However, some of the Claude Code engineers from Anthropic has accepted on X that they have used concepts of RLM.

**[17:14](https://www.youtube.com/watch?v=8oyalrfwgjw&t=1034s)** You can use this RLM concept on your large context repository, and if you have any questions, then feel free to reach out to me.

**[17:24](https://www.youtube.com/watch?v=8oyalrfwgjw&t=1044s)** And finally, thank you so much for listening to my talk.
