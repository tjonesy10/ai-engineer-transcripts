---
title: "Architecting and Testing Controllable Agents: Lance Martin"
video_id: "ib-wTAvCZqg"
url: "https://www.youtube.com/watch?v=ib-wTAvCZqg"
upload_date: "2024-10-11"
date_precision: "exact"
duration: "2:21:54"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 25435
---

# Architecting and Testing Controllable Agents: Lance Martin

[Watch on YouTube](https://www.youtube.com/watch?v=ib-wTAvCZqg) · uploaded 2024-10-11 · 2:21:54 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ib-wTAvCZqg-architecting-testing-controllable-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=0s)** [on hold music] Good to be here. Good to see a fair number of people.

**[00:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=16s)** It's early, so I wasn't sure if anyone would come, but thank you for coming. Um, one quick note, I just put my slides on Twitter. I wasn't sure of the best way to access everyone.

**[00:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=26s)** I'm [REDACTED:username]. Um, if there's another way I can get everyone slides, um, then... Yeah, I see some people opening. Um, so the slides will link to a few different, uh, it'll link to a Colab and other notebooks I'm providing, so all the code will be available for you.

**[00:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=44s)** Um, yeah, okay, good. As I see people finding it, that's fantastic. Um, may- if there's a better way, let me know, but, uh, figured this is somewhat easy. Um, well, it's great to be here.

**[00:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=54s)** We have a bit of time. So I think the format is I'll, like, lay out some slides to kind of set the preliminaries and, like, kind of give the big picture.

**[01:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=62s)** And then there'll be a bunch of time where I can just walk around, talk to people, and because we have, I guess, three hours. So I think the idea of this will be a hands-on workshop.

**[01:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=70s)** I provide a bunch of starter code. And also, one of my slide shows, it'll be kind of a g- choose your own adventure format. Um, so why don't I kick it off?

**[01:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=78s)** I think maybe one or two people are still coming in, but... So the, the theme here is building, uh, and testing reliable agents. And let me go to slideshow mode here.

**[01:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=89s)** Um, and maybe I'll just kind of start with, like, the very basics. You know, LLM applications follow a general control flow of some sort. You start, usually it's a user input, there's some set of steps, and then you end.

**[01:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=103s)** Um, and you've heard a lot about chains. You know, when you build applications, oftentimes we talk about this idea of chains, and chain is just basically, you know, it is some control flow set by the developer.

**[01:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=114s)** Uh, again, you start, proceed through some steps, and you end. So retrieval-augmented generation is a super popular application many-- some of you may be familiar with, um, basically refers to retrieving documents from an index and passing them to an LLM.

**[02:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=129s)** This is a good example of a chain. It's a control flow set by a user. The question's, you know, provided, um, vector store retrieves them, passed to an LLM, LLM produces an answer.

**[02:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=140s)** So this is kind of a classic chain.

**[02:23](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=143s)** Now, when you get into agents, there's a lot of different confusing interpretations. What is an agent? Here's the way I might think about it, which is just a really simple kind of framing, is agent is just one where the control flow is set by an LLM.

**[02:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=155s)** And so you can imagine we talked about this process of you start your app, step one, step two. In this case, I have an LLM in there. An LLM looks at the output of step one, makes a decision.

**[02:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=165s)** Do I go back or do I proceed? So that's, like, the way to-- simple way to think about an agent.

**[02:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=170s)** So again, chains, developer-defined control flow. I set it ahead of time. I follow some set of steps every time. An agent, an LLM kind of determines the control flow.

**[02:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=179s)** An LLM makes a decision about where to go inside my application. That's one simple way to think about it.

**[03:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=186s)** Now, you hear about function calling a lot, and this is kind of a confusing topic, so I wanna talk through it kinda carefully. Um, agents typically use function calling to kind of determine what step to go to.

**[03:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=198s)** So usually, the way this works is, what you do is you basically give the LLM awareness of some number of tools or steps that it can take. So in my little example here, I define this tool and this little decorator as a LangChain thing, but the point is, I have some step, it's some function.

**[03:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=215s)** I'm defining it as a tool, and I'm wanna-- I'm binding it to the LLM. So then the LLM has awareness of this tool, and here's the key point. When it sees an input, like what is the output of step two, it actually produces the payload needed to run that tool.

**[03:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=229s)** Now, this is often confusing. Remember, LLMs are just string to string. They don't have the ability to magically call some function. What they can do is produce the payload or arguments needed to run that function and the function name.

**[04:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=240s)** So really think about tool calling or function calling as just an LLM producing a structured output. Still, you know, obviously a string, but it's a structured output that then can be used to call a tool.

**[04:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=250s)** So that's all that function calling is. And you might have heard of re-ReAct agents. So the way to think about this is, it's just basically binding some set of tools to my LLM.

**[04:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=261s)** And again, we talked about tool calling. So LLM makes decisions about what step or what tool to use. And you have some node that will call that tool. So LLM says, "Okay, run step one."

**[04:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=272s)** I have some node that runs step one and passes the output of step one back to my agent. ReAct typically stands for, like, basically action. So the LLM chooses the action.

**[04:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=282s)** A tool is gen-- a tool is run. It observes the output. That's what goes back to the agent. Observe that tool response, thinks about what to do next, maybe runs another tool, and this runs in a loop until you end.

**[04:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=292s)** And usually, the end condition is the LLM just outputs a, a string response, not a tool call. So this is the way to think about a classic ReAct agent.

**[05:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=301s)** Um, and it's really flexible. That's the nice thing about a ReAct agent. So basically, it can implement many different control flows. It can do step one only, step two, one, two, two, one.

**[05:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=312s)** That's the beauty of, of these open-ended style ReAct agents.

**[05:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=316s)** And these have a lot of promise. These kind of flexible tool calling agents were really hyped last year. They're still really hyped. It's really exciting because they're flexible. They're open-ended.

**[05:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=325s)** You can give them a task, give them some tools, and they can just execute arbitrary control flows, given those tools, to solve open-ended problems. The catch is, and this is kinda the crux of what we're getting to with this workshop, is they do have poor reliability, or they can.

**[05:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=340s)** So you can get caught if you've played with agents. Sometimes you can see, they kinda get caught on one step, and they keep calling the same tool.

**[05:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=347s)** And, you know, really, this is often caused by LLM non-determinism. LLMs are not deterministic. And also errors in tool calling. So tool calling is kind of tricky. If you think about it, LLM has to basically pick the right tool given the input, and it has to pick the right payload.

**[06:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=363s)** So it has to produce the right inputs needed to run the tool. And these both can break. So here's a good example. The tool I'm passing is step two.

**[06:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=370s)** And the LLM is saying the tool name to run is step three, so that's obviously wrong. Or I'm passing what is step two of the input three, and the LLM says, "Okay, pass four."

**[06:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=381s)** So these-- both of these errors can happen. Tool calling is a tricky thing, and it's exacerbated. If you pass an LLM five tools, ten tools, it actually gets worse.

**[06:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=389s)** If you have very long dialogues, it gets worse. And so this idea of open-ended tool calling agents is really promising, it's really exciting, but it's really challenging because of these issues that we were mentioning here.

**[06:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=401s)** So this is kind of the build-up here. Like, so can we envision something in the middle? So again, we talked about chains. They are not flexible, but they're very reliable.

**[06:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=409s)** This chain will always run step one, two in order. We talked about, like, ReAct agents on the other extreme. They're extremely flexible. They can run any sequence of tool calls, you know, can run step one, two, step one only, two only, two, one, but they do have reliability issues.

**[07:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=423s)** So can we imagine something in the middle that's both flexible and reliable?

**[07:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=428s)** So here's kinda the setup, and it's, like, kinda the intuition. Like, a lot of times in many applications, you have some idea of what you want the thing to do, um, every time.

**[07:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=436s)** So some parts of the application may be fixed. Like, the developer can set, okay, I always wanna run step one, and I wanna end with step two.

**[07:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=444s)** And you can inject an LLM in certain places that you want there to be some kinda branching or kind of optionality in the control flow. Okay. So this is the motivation for what we call LangGraph.

**[07:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=455s)** So LangGraph is basically a, a library from the LangChain team that can be used to express control flows as graphs. And it is a very general tool, and I put out a bunch of videos on it, and we're gonna use it today.

**[07:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=468s)** And by the end of this, uh, you will all have an agent that runs reliably using LangGraph, hopefully. And then we'll, we'll, we'll see. So you could-- you should test me on that.

**[07:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=477s)** If it, if, if things don't work for you, then, then we'll work it out. But the idea is kind of this. This graph has some set of nodes and edges.

**[08:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=486s)** So nodes you can think about are basically... Well, maybe I should start with this. This graph has something called state, so it's like short-term memory that lives across the lifetime of this graph that contains things you wanna operate on.

**[08:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=499s)** Nodes modify the state in some way. So basically, each node can, like, call a tool and can modify the state. Edges just make decisions about what node to go to next, okay?

**[08:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=508s)** So you basically have this idea of memory, and this is the same as common agents, right? Me- agents are characterized by having tool calling, um, and, and short-term memory as well as planning.

**[08:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=517s)** Those same things are present in LangGraph. Memory is the state that lives across your graph. Tools exist within your nodes. And planning, uh, basically, you can w- incorporate LLM-dictated decision-making in the edges of your graph.

**[08:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=531s)** So, like, why is this interesting, and where has this been cropping up? We've actually been seeing this theme crop up a lot of places. Um, so there's a really interesting paper.

**[08:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=539s)** There's actually a few I really like. This one's called Corrective RAG. And the idea is pretty simple. Like, with a na- naive RAG pipeline, you're doing a retrieval, you're taking retrieved docs, and you're generating your answer.

**[09:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=549s)** Corrective RAG, like, is doing one step more where it's saying, "Well, why don't we reflect on the docs we retrieved and ask, are they actually relevant?" You can have lots of issues with retrieval.

**[09:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=557s)** You can reflect on the documents, see if they're relevant. If they're not relevant, you can do different things. You can kick out and do a web search. So it makes your application a lot more dynamic to poor quality retrieval.

**[09:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=566s)** So this is one of the first videos I put out on LangGraph back in February. It was, it was very popular, and I basically showed you can build Corrective RAG inside LangGraph, and it's super simple.

**[09:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=574s)** This is what the graph looks like. I do retrieval, I grade my documents, and we're gonna... Actually, we're gonna do this today, and I have a bunch of code for you that does exactly this.

**[09:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=582s)** So we're gonna go way in detail on this one. Um, but this is kinda the setup, and I showed this working. I showed it works locally with Ollama using, in that-- at that time, it was, um, Mistral 7B, um, and it works really well.

**[09:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=596s)** So this is like one simple illustration of how you can use LangGraph to build kind of a self-reflective or corrective RAG application. Now, another cool paper was called Self-RAG, which actually looked at the an- the generation.

**[10:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=607s)** So basically, we're all familiar with the idea of hallucinations. It's a real problem. Um, instead of just allowing hallucinations to propagate to the user, you can actually reflect on the answer relative to the documents and catch hallucinations.

**[10:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=619s)** If there's hallucinations, you can, like, basically do different things, and they sh- they propose a few ideas here. Um, I implemented this, and this is a, this is actually our most popular video of all time.

**[10:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=628s)** So this was showing LangGraph and Llama 3, um, implementing three different things: Corrective RAG, which we just talked about, the Self-RAG thing of hallucination checking, and this Adaptive RAG thing.

**[10:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=638s)** So I can kinda walk through it. This all runs in LangGraph locally, uh, and I have the notebook here. If you wanna test that today, you definitely could. Um, so that's the point.

**[10:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=647s)** It's reliable enough to run this whole thing locally. So what's happening here is I take a question, I route it either to my index or to web search. Um, I then retrieve documents.

**[10:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=656s)** I grade them for relevance. If any are not relevant, I kick out and do a web search to supplement my retrieval. If they're relevant, I generate my answer, I check it for hallucinations, and then I finally check it for answer relevance.

**[11:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=668s)** So basically, does it have hallucinations relative to my documents, and does it answer my question? If all that passes, I go-- I finish and return that to the user.

**[11:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=677s)** So this is kind of like a complex RAG flow, but with LangGraph, you can actually run this on your laptop. Um, it is reliable enough to run on a laptop with LangGraph.

**[11:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=685s)** And the intuition, again, is that you're constraining the control flow. You're allowing the LLM to make certain decisions but at very discrete points. If you implement this as a RAG agent, this could be very open-ended and a lot of opportunities for breakage.

**[11:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=697s)** And so that's the real intuition here. Um, now a final theme is Karpathy kind of mentioned this idea of flow engineering, uh, related to this AlphaCodium paper, a really nice paper on code generation.

**[11:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=708s)** And the intuition here is, um, produce a code solution. They tested this on a bunch of coding challenges. Produce a code solution and check it against a number of unit tests, auto-generated or pre-existing.

**[11:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=719s)** And basically, if it fails unit tests, feed back those errors to LLM and try again. Really simple idea Uh, I implemented this in LangGraph. Again, the code is here.

**[12:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=727s)** Um, and this works really well. So I basically, I share a blog post as well. I ran this on our internal, uh, coding. W-We have an internal application for RAG, uh, at LangChain, and we're actually working on implementing this right now in production, uh, because the performance is way better.

**[12:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=744s)** And a common thing this can fix with code generation and code solutions is hallucinations at import. So we see that a lot with our RAG app. Um, so what I did was I very simply implemented a unit test for import checks.

**[12:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=757s)** Just run that, it significantly improves performance, um, relative to without doing it. And so we're actually working on implementing this in our internal RAG system. So super simple idea that can really improve code generation.

**[12:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=770s)** So, you know, if, if I kinda like back up what, what did we talk about? I mean, we talked about chains. They are not flexible, which is fine in some cases.

**[12:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=778s)** But a lot of interesting newer papers with RAG, for example, this idea of self-reflection is really beneficial. Uh, the ability to kind of self-correct applications can be really beneficial, uh, not, beyond RAG as well for coding.

**[13:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=790s)** Um, so chains are very reliable, but they're not flexible. Now, if you go to the other end, like a classic ReAct agent is very flexible. It can implement any sequence control flows through your different tools, uh, but it does have reliability problems due to things we talked about, nondeterminism, tool calling errors.

**[13:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=806s)** And LangGraph kinda sits in the middle where you can actually implement these user-defined pl- slash LLM-gated control flows, um, and they can actually be extremely reliable because of that constraint.

**[13:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=818s)** Um, they are less flexible than a classic ReAct agent, so that is true. So for a very open-ended task, I do agree, maybe you do need, you know, a very open-ended, more like autonomous style ReAct agent.

**[13:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=829s)** But for a lot of applications that our customers are, are like, are working on and seeing, um, these kinds of like hybrid flows are sufficient and you gain a lot of reliability.

**[14:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=840s)** And so we've talked to a lot of companies that have implemented LangGraph successfully, um, for agentic flows for this reason, 'cause reliability is just incredibly important in a production setting.

**[14:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=849s)** Um, so this gets into, if you look at the slides, I have a few different notebooks. Um, and what I show is we talked about corrective RAG. These notebooks show how to build corrective RAG yourself, and I thought that's a fun starting application.

**[14:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=864s)** It's a really popular one. Um, it's super simple. There are not many dependencies. Um, you can use your own webs- whatever tool you wanna use for web search. You can use other things as well.

**[14:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=873s)** You sh- have a look at the notebooks and I'll kinda walk around. Um, and we're gonna, we're gonna keep going. I just wanna like, this is just like a placeholder here.

**[14:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=881s)** Um, but so if you wanna test this locally, if you have a laptop capable of running things locally, then we have a notebook to support that. I use Ollama.

**[14:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=889s)** I can talk a lot about that. That's a really cool thing. Um, if you don't, then I have two options for you. So one is a Colab, so that's probably the easiest.

**[15:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=900s)** Um, if there's issues, let me know, but I've tested it. Um, so if you have a Google account, you can spin up a Colab. All you need is a few API keys depending on what models you wanna use.

**[15:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=910s)** It's all kinda there. You can set those accordingly. And I also have a notebook. So this just kind of is like a, kind of a, gives you a roadmap of the different things you can try today since this is a workshop format.

**[15:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=921s)** And I'll, I'll just be walking around and we'll, we'll do questions for a while. But I wanna talk about the second half of this, of this, you know, story.

**[15:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=929s)** Um, so one of the themes we're seeing a lot, I think you're gonna hear a lot at, at this conference, is the challenge of testing and evaluation. And this is a real pain point.

**[15:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=939s)** Like for example, how do I actually know that my LangGraph agent is more reliable than the ReAct agent? Um, how do I know what LLM to use? How do I know what prompt to use, right?

**[15:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=949s)** So testing agents is, is-- Testing in general is really hard, and agents in particular is challenging.

**[15:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=956s)** So there's kinda three types of testing loops I like to think about. Uh, one is this in-app error correction, and that's actually what we just talked about. So LangGraph and LangGraph agents are really good for that.

**[16:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=967s)** So basically, in-app error handling, uh, where you can catch and fix errors is really useful for code generation, for RAG. We just talked about that, so that's like placeholder one.

**[16:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=976s)** Now we get into this idea of pre-production testing. Um, and then finally production monitoring, and I wanna introduce a few ideas on the latter two. Um, so we just talked through this.

**[16:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=986s)** W-we're, here we're gonna build Corrective RAG a few different ways, and I just showed the choose your own adventure stuff, and so this is just kind of reiterating that.

**[16:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=993s)** Um, but I wanna show you some other things. So LangSmith is a tool from the LangChain team that supports testing and evaluation as well as monitoring and tracing. And so we've seen a lot of interest in this, and it's, it's quite popular.

**[16:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1007s)** Um, it is really useful for doing these types of testings and evaluations. So the key idea behind LangSmith, and the notebooks actually have this, so this is totally optional.

**[16:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1017s)** If you just wanna build an agent, that's totally fine. If you wanna also test it, you can, you can use LangSmith. You don't have to, of course, but I have it all set up to use LangSmith if you want.

**[17:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1026s)** It's free to use, of course. Um, and so the idea is there's kind of four components that I like to think about when it comes to testing slash evaluation.

**[17:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1034s)** You have some datasets. That's some set of examples you wanna test on. So say you have a RAG app. That's like a set of ground truth question-answer pairs you've built.

**[17:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1041s)** Like you're testing your system. You have question-answer pairs that you know are correct. Can your system produce those answers? You know, how many will it actually get right? You have your application.

**[17:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1049s)** That's your agent, that's your RAG app, that's your code app, whatever that is. That's your application.

**[17:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1054s)** Now, the thing that's often the trickiest, you have this evaluator thing, and I'm gonna, I-- And the notebooks show you in detail, but this evaluator is something as simple as a, a user-defined function that can implement a few different things.

**[17:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1065s)** You can think about using an LLM to actually judge your output. So in that case, let's take RAG as an example. My application produces an answer. I have a ground truth answer.

**[17:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1073s)** You can actually have an LLM look at those two answers jointly and reason, is it correct? And this is often very effective. It requires some prompt engineering. I have some nice templates in the notebooks to show you.

**[18:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1083s)** But this is something that's very popular. This idea of LLM as judge evaluators is very interesting. A lot of peop- You actually, you'll probably hear about it this week.

**[18:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1089s)** Uh, it's a really good theme. It's still kind of in development, but that's like one placeholder to keep in mind. So for one option for kind of testing is this idea of using LLMs themselves.

**[18:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1100s)** The other is building your own heuristic evaluator, so a custom evaluator of some sort. And actually, the notebooks that I share have both. Um,

**[18:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1110s)** and so we're actually gonna-- The notebooks actually show how to evaluate an agent specifically. And there's a few different things you can look at with an agent. So one is, if you go to that far right in blue, the end-to-end performance.

**[18:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1121s)** So our notebooks are basically gonna be a RAG agent. The eval set has five questions. Um, and I basically have a set of question-answer pairs. So basically, I'm gonna compare my agent answers to reference answers, and we'll walk through that in the notebook.

**[18:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1135s)** But that's kinda one thing. I just wanna introduce the ideas. So one big idea is you can, you can evaluate the end-to-end performance of your agent, right? You don't care anything what's happening inside the end-to-end performance.

**[19:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1145s)** The other, which I actually like to look at a lot, is this thing on top. What are actually the tool calls that the agent executed? This is how you can actually test the agent's reasoning.

**[19:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1153s)** So what you see often with agents is they can make some weird trajectory of tool calls that's highly inefficient, but still gets to the right answer. You don't get that if you only look at the answer and say, "Okay, it's got the right answer."

**[19:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1162s)** But if you look at the trajectory, it's some crazy path, and so you wanna actually look at both, like how efficient, how correct is the trajectory, and does it get the right answer, right?

**[19:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1169s)** And so the notebooks I share actually do both. Um, now this is, uh, actually an evaluation that I ran, and this data set is public. This is on the agents that we actually just talked about.

**[19:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1181s)** So this is kinda what you see when you open LangSmith. So these are different experiment names. Um, this is just saying, like, I've run three rep-replicates of each experiment, and these are my aggregate scores.

**[19:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1192s)** So this first score is basically the answer correctness thing, and the second score is like the tool use trajectory or like does it doos-- use the right reasoning trace.

**[20:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1201s)** And I can go through my experiments. So this top one is actually... This is kinda cool. This is actually my local agent running on my laptop with LangGraph, okay?

**[20:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1210s)** It's a five-question eval set, small eval set, just a bunch of... It's some very small test examples. But basically, my local agent does not... does fine. It does 60% in terms of the ultimate answer, so that's not amazing.

**[20:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1222s)** Uh, but it does do very well in terms of the tool calling trajectory, so it's very reliable in terms of reasoning. Um, it's an eight billion parameter model, so I basically, I think the quality of its outputs are a little bit lower than you might see with larger models.

**[20:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1236s)** Um, now Firefunction-v2 is another option. It's, it's basically a fine-tuned Llama 70B from Fireworks. This one with LangGraph, so this is actually shown in this top, actually gets up to 80%.

**[20:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1247s)** So very strong performance in terms of answers and 100%, again, in terms of tool calling. So the key observation here is the tool calling or reasoning is consistent, whether you're using a local model or a 70 billion parameter model with LangGraph.

**[21:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1260s)** So you get very high consistency in your tool calling. The answer quality degrades. That's more an LLM capacity problem, but the reasoning of the agent is consistent. So that's the key point.

**[21:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1271s)** Now, here's where it gets interesting. Firefunction-v2, again, that's Llama 70B, this is with, uh, a ReAct agent. What you can see here is the answer quality is degraded, but here's the interesting thing.

**[21:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1282s)** The tool calling trajectories are really bad, and this again gets back to that problem with ReAct agents. They're open-ended. They can choose arbitrary sequences of tool calls, and you can deviate really quickly from your expected trajectory.

**[21:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1293s)** So that's the key intuition here. Now, the final two are GPT-4os. That's obviously a very flagship model. It's maybe number two now relative-- again, Sonnet on the Chatbot Arena at least.

**[21:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1304s)** You know, again, answers ultimately are, are strong. The tool calling though, even here, is degraded. So basically, it follows some weird trajectories to get to its answers that are unexpected.

**[21:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1314s)** So what's the high level point here? The high level point is LangGraph allows you to significantly constrain the control flow of your app and get higher reliability. And if you look at these tool calling scores, it's very kinda consistent going all the way down to local models.

**[22:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1327s)** It follows the same se-sequence every time. ReAct agents kinda go off the rails much more easily. The answer performance is really a function of the model capacity. So using an eight billion parameter model locally, the answer quality is lower than a 70 billion.

**[22:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1341s)** That's to be expected. But the reasoning of my app is consistent and strong, so that's the key thing that you kind of get with LangGraph, and this is all public.

**[22:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1350s)** And hopefully, some of you will actually, you know, implement this or, or reproduce this today. Um, and this is just walking through those same insights I just mentioned. Um, uh, and then deployment, we're gonna be talking later this week.

**[22:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1362s)** We have an announcement related to deployment of LangGraph. So this is actually a very good setup. Um, if you're playing with LangGraph, you enjoy working with it, we're gonna have some really nice options for deploying later this week.

**[22:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1371s)** And so Harrison will be here on Thursday to give a keynote on that one. Um, and if you've deployed, we also have some really nice tools in LangSmith to actually monitor deployment.

**[23:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1380s)** And this is not as relevant for this workshop. It's something just to be aware of, um, I can talk about if you're interested. Um, so maybe to, to close out, so this is a really nice write-up.

**[23:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1391s)** Um, these guys are actually gonna give a keynote later this week. It's, uh, Jason and company, um, Hamel and others. And they kinda made a really nice point that the model is not the moat.

**[23:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1401s)** Like, LLMs are always changing. The moat is really the systems you build around your application. That's what we talked about today. Like, do you have an orchestration framework, for example, like LangGraph?

**[23:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1410s)** Do you have an evaluation chassis like LangSmith? And again, you don't have to use LangGraph. You don't have to use LangSmith for these things, but this workshop will introduce these ideas to you.

**[23:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1418s)** And frankly, I think it's important just to understand the ideas rather than the implementation. Whether or not you use LangGraph, whether or not you use LangSmith, I think understanding these, these principles is still helpful.

**[23:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1428s)** Um, but you know, an evaluation chassis, guardrails, data flywheel, these are like the components that, that give you the ability to improve your app over time. That's the, that's really the big idea.

**[23:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1438s)** That's the goal. Um, and I think you'll hear more on that later this week. The, the goal here is how are you measuring improvement of your app and ensuring it always gets better?

**[24:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1445s)** That's what we're actually trying to achieve here. Um, and that's kinda what evaluation is giving you. And yeah, this, this is kinda my last slide, and then maybe we can just move into maybe some Q&A.

**[24:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1456s)** I can actually show the notebooks themselves if you wanna walk through them together. Um, I mean, I'll just do that, and I'll let you guys Kind of hack on them in parallel as I walk through them.

**[24:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1468s)** Um, and then I can just go walk around and talk to people, something like that. So, you know, the three types of feedback loops. You have this design phase feedback, some of it LangGraph.

**[24:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1478s)** In-app error handling, that's kind of step one we talked about. Cool examples there for coding, for RAG. A lot of nice papers, really promising. I'm very excited about anything you can do here with terms of kind of agentic self-correction, self-reflection in your app itself.

**[24:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1493s)** Pre-production testing, we just talked through that. Building evaluation sets, running evaluations, testing for an agent, like your tool use trajectory, your answer quality, all really interesting and important. And then in production phase, production monitoring, um, this gets into...

**[25:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1508s)** We didn't talk about it too much, but basically this stuff. So basically, you can have evaluators running on your app in production, looking at inputs, looking at outputs, tagging them accordingly, and they can go back and look, um, later.

**[25:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1520s)** So that's kind of the, the setup here. I know that's probably a lot, and we went about half an hour. So I-- if there's any questions, I can just open it up, um, and we can kind of talk through stuff.

**[25:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1531s)** I can also start ripping through some of the notebooks just to kind of give you an overview of the code itself. Uh, but if there's any questions here, maybe, um, you know, happy to take a few.

**[25:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1540s)** Give, give you a minute to digest all that.

**[25:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1543s)** Yeah.

**[25:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1544s)** Is there a non-Twitter link to your slides here?

**[25:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1547s)** Uh, that's a good point. Let's see. Um-

**[25:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1551s)** Question.

**[25:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1552s)** Uh, is there a non-Twitter link to the slides? Uh, let's see if the conference organizers give me some... I don't know if I have an email list for everyone in here.

**[26:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1562s)** Someone can just post to the general channel.

**[26:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1564s)** Is there a-- Okay. Is there a Slack? Yeah, if someone can put... I actually didn't know there's a Slack, so that's very helpful. Yeah, if there's a Slack or an app for this conference, then please someone post.

**[26:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1573s)** I appreciate that. I actually didn't know that.

**[26:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1577s)** Thank you for that question. Yes, sir.

**[26:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1581s)** So about the, uh, testing and the evaluation, uh, does it really scale to, uh, predict what, what, uh, the num- the exact sequence of these agents? Uh, really, if it's, uh, smart enough dealing with a complex problem, it's, uh, it's hard to, to say exactly how it is it achieved that task, right?

**[26:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1601s)** Okay. This is a very good point, so I'm gonna repeat the question now. Um, how do you evaluate an agent's, like, reasoning trajectory if it's a large and open-ended problem that can be solved in many different ways?

**[26:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1615s)** In that particular case, you are right. It is hard to enumerate a specific trajectory, uh, that is actually reasonable. For really open-ended, long, uh, running type problems, trajectory evaluation may not be appropriate.

**[27:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1629s)** So one, one thing I would think about is, can you define a few canonical trajectories of tool use through your application? So it, it depends on the task. If it's a very long-running agent, I think it's probably infeasible.

**[27:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1642s)** If it is a shorter run agent where it's like you expect something in the order of maybe five to ten steps, you can probably enumerate some set of reasonable trajectories and basically check does it follow any of these.

**[27:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1652s)** You can also do things... So you can do things like this. You can do things like check for the re-repeat of certain tool calls. You can be very flexible with this.

**[27:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1663s)** I mean, it's kind of open to you. So you can look for, like, is it repeating certain tool calls? Um, you can look at recall. Like, is it for sure calling this tool or not?

**[27:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1672s)** Um, so you can actually be very flexible. And actually, the way we set up Lang-LangSmith evaluator for this, it's just a simple function that you can define yourself. So it's a very good point.

**[28:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1681s)** You can be incred- you can be arbitrarily creative about how you evaluate that. But I would say for very long running, you're right. You can't really articulate step one, two, and three.

**[28:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1690s)** Um, but I would then think about more like evaluating is it repeating steps? Can you evaluate for clearly aberrant behaviors, excessive number of tool use repeats, excessive number of overall tool calls?

**[28:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1702s)** So kind of like guardrails related to, like, kind of clear aberrant behavior. If it's very short term, you can actually enumerate the trajectory specifically, but that's a good question.

**[28:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1710s)** So in the code, you can see we actually lay out a custom function. You can define that yourself. So that's a, that's a very good point, though. Yeah. Yep.

**[28:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1720s)** Can you also mention the cases with the human in the loop?

**[28:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1725s)** Yeah. Human in the loop is a good one. The workshop, uh, notebooks I shared do not have that, but LangGraph does have some good support for human in the loop, and I can share with you some notebooks that showcase that.

**[28:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1738s)** Also, what we have, uh, shipping on Thursday has very good support for human in the loop. So, um, I will share some notebooks with you for that and wait for Thursday for even more there. [sniffs]

**[29:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1751s)** So, um, if we're building a RAG-like application, right, pre-production, we can do this testing framework using a known set of this is the question, this is the proper answer it should have been to evaluate things end to end.

**[29:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1766s)** Um, what I've been struggling to figure out is, like, the right way to approach that in production where we don't know what the right answer is, and I'm wondering if there's like certain best materials.

**[29:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1778s)** Yeah. So the question was, this is actually a really good one. Um, for RAG, I'm just gonna go to our docs because I actually wrote a doc on this recently.

**[29:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1787s)** So, um, okay, you can still see my slides. For RAG, in a pre-production setting, it's easy to define, or may- not even easy, but you can define a set of question-answer pairs and evaluate them.

**[29:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1799s)** When you're in production, though, how do you evaluate your app 'cause you don't have a ground truth answer? So what are other things you can actually evaluate for a RAG app that don't require a reference?

**[30:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1807s)** Yeah. So there is a, a conceptual guide that I will share. So this is actually our RAG section. I have kind of a nice overview of this. Um, there's actually a few different things you can evaluate for RAG that don't require a reference, um, that are very useful.

**[30:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1826s)** Yeah. So it's this right here. So this is like a typical RAG flow.

**[30:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1834s)** So I have a question, I retrieve documents, I pass them to an LLM, I get an answer, right? What we just talked about and we showed is comparing your answer to some reference answer.

**[30:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1843s)** Now, this is, to be honest, pretty hard to do. You have to build an eval set of question-answer pairs. Very important to do, but it's not easy. So what else can you do?

**[30:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1852s)** So some of these we've seen that are really easy and actually pretty popular. There's three different types of grading you can do that don't require a reference, that are like internal checks you can run.

**[31:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1862s)** Y- I mean, you can run them online. So one is retrieval grading. So basically looking at the docu-- your retrieved documents relative to your question. So like an internal con- self-consistency check.

**[31:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1872s)** So this is actually a great check to run, and actually, the Corrective RAG paper that, or the Corrective RAG thing that is in the cookbooks that I share here does this.

**[31:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1881s)** So you can play with the prompt and all that. Um, but basically, this is just checking the consistency be- between your retrieved docs relative to your question. You can do that, and we have some really good prompts for that.

**[31:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1892s)** Another one I like is just comparing your answer to your question. Have an LLM look at, "Here's my answer, here's the question. Is this sane? Are they related?" And this is a really nice check, uh, just for like, you know, of course, you don't have a reference answer, but, like, you can still sanity check and say, "Does

**[31:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1906s)** this deviate significantly from what the questioner is asking?" The other, this is a great one, is hallucination, and this is, this is super intuitive. Compare your answer to the retrieved documents.

**[31:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1916s)** So if the LLM went off the rails and didn't ground the answer properly and you hallucinated, you can catch that really easily. Um, and so, um, I need to get on this Slack 'cause I wanna share this link with you.

**[32:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1929s)** Uh, I'll figure that out. I'll, I'll find you. But, uh,

**[32:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1933s)** this is in our LangSmith docs. If you search LangSmith evaluation concepts, we have-- I actually have a bunch of videos that showcase how to do this, and, um, I have a bunch of code as well.

**[32:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1942s)** So but those are three things you can do that don't require a reference, and we do run those in as online evaluation with our application. So-

**[32:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1951s)** Awesome.

**[32:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1951s)** Yeah. Yep.

**[32:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1953s)** Do you have any thoughts on unit testing with LangGraph or LangSmith?

**[32:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1957s)** Yeah, unit testing. So, um, y- yeah, okay. So do we have any thoughts on unit testing? So LangSmith supports pytest as a unit test, but basically

**[32:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1971s)** it depends what you mean by unit test. Typically, like conventional software engineering unit tests, um,

**[32:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1977s)** are, are very effectively done in things like pytest, and there's a lot of frameworks for that. What I like to think about in unit testing with respect to LLM apps is, um, kind of like what we show, um,

**[33:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=1989s)** in this, uh, code generation example. Um, here we use some really simple unit tests just for like imports and code execution. Um, simple unit tests like this can actually run in your app itself.

**[33:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2001s)** So basically one place you can think about putting unit tests are actually in your app itself within LangGraph for self, for kind of in-app error handling or self-correction. So that's like one place for unit tests that's kind of interesting and new with LLM applications.

**[33:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2013s)** They can live inside your app itself. Um, another good one for unit tests within app is, uh, if you're doing structured output anywhere in your application, which is like a really common thing people like, confirm the schema is correct.

**[33:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2025s)** That's another good use case for unit tests within your application. Though those also, both of those things could also be done independently, like in CI, outside of your application.

**[33:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2035s)** So we are going to have more integration support for CI with LangSmith soon. Uh, I will check with the team on that. Um, but I think the interesting idea for unit tests with LLM applications is this idea of inline within your app itself.

**[34:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2050s)** Because LLMs are so good at self-correcting, if you run unit testing in your application, they can often catch the error and then correct themself. And unit tests are fast and cheap to run, so it's actually a really nice kinda like piece of alpha that...

**[34:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2062s)** In fact, that's exactly what Karpathy was mentioning here, that, you know, running unit tests in line with your application is, is actually really quite nice, um, and produce significant improvement in performance in AlphaCodium.

**[34:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2077s)** Cool. Yep.

**[34:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2079s)** Is it, um, got to say that you can use a smaller LLM for unit test-

**[34:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2085s)** Okay

**[34:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2085s)** ... the ability to fine-tune can be fast.

**[34:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2088s)** Yeah, yeah. So what the question was, if I want to do some of this in-app error correction stuff, so let's take this example, the Corrective RAG thing. If I actually want this to run in my application, it obviously needs to be super fast.

**[35:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2102s)** So that's actually what we've seen. The tricks we've seen here are basically use very fast, smaller LLMs. So you mentioned, for example, even the ability to fine-tune. That's actually a good idea.

**[35:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2112s)** Uh, if you have a judging task that is very consistent, it's a very good use case for fine-tuning, actually. Fine-tune a small, low capacity, extremely fast, and effectively very cheap to deploy model.

**[35:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2124s)** That's a very good idea. We've seen people do that. Um, also use very simple grading criteria. Don't have some kind of arbitrary scale from zero to five with high cognitive load the LLM has to think about.

**[35:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2135s)** Yes/no. Very simple binary grading. E- even for some of the stuff, you can even be old school and fine-tune a classifier. But basically, really simple, lightweight, fast LLM as judge style classifier wouldn't be an LLM necessarily, but, but basically very simple, fast tests for in-app.

**[35:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2154s)** Anything like kind of in runtime you will need or want. Another cool use case for this or, or another like interesting option for this is Groq is very, very fast, kind of with their LPU stuff.

**[36:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2165s)** Um, and they actually would be a very interesting option. Uh, and we've done some work on that with Groq. Basically, for any of these kind of in-app LLM as judge error correction things, using something like Groq, which is extremely fast.

**[36:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2177s)** But it's a very good insight. Fine-tuning your own model is actually a really good i-- We've seen people do that for these types of any- anything with LangGraph in in-app error correction.

**[36:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2188s)** Cool. Yep.

**[36:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2189s)** Does it support multi-agent, um, and the communication-

**[36:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2195s)** Yeah. We have some good, uh, cookbooks talking about multi-agent, um, which I, again, will need to find a way to share with you. Um,

**[36:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2206s)** uh, yep. So we have this. If you go to LangGraph, LangGraph GitHub, examples, multi-agent, there's a few different notebooks here, uh, that are worth checking out.

**[37:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2222s)** Yep.

**[37:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2224s)** Uh, does LangGraph allow you to define, like, cyclical graphs? And if so, how do you prevent yourself from, like, getting stuck in a loop?

**[37:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2232s)** Yeah. Yeah. So actually, LangGraph is specifically designed for cycles. Um, so some of the exam- Like, what we're showing today is only a branch, so it's a simpler graph.

**[37:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2241s)** Um, but for example, the, uh, ReAct agent we'll show today is a cycle, so it's basically gonna f- gonna continue in a loop just like this. And what you do is you set a recursion limit in your LangGraph config.

**[37:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2254s)** So you basically tell it to only proceed for some number of cycles, and this is default set for you. I believe it's, like, 20 or something like that. Uh, but that's what you're gonna, that's what you're going to want to do.

**[37:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2270s)** Yep.

**[37:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2270s)** What about, like, timing of the responses? Is there, like, any way to control that?

**[37:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2276s)** Um, so the question was about timing of the responses. So do you mean, like, if you're implementing some kind of self-correction, how long that takes? Well, that's, that's kind of a-- That gets back to the question, uh, that, that this g- gentleman asked.

**[38:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2291s)** Um, it depends a lot on the LLM you choose to use for your judging and its latency. So that's kind of where

**[38:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2299s)** if you're... So maybe there's two s- sides of this. One side of it is choosing an LLM that's very, very fast, and that's very important to do. Could be something like Groq, could be a fine-tuned, like, deployment that you do yourself, could be a GPT-3.5.

**[38:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2313s)** So that's, like, one side of it. The other side of it is, um, how do you actually kinda monitor and measure that? And so, again, LangSmith actually does have very good support for tracing and observability, and we do have timings all.

**[38:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2327s)** In fact, I can go ahead and show you very quickly if you wanna see. Um, so this is my LangSmith dashboard. I'll zoom in a little bit. These are my experiments.

**[38:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2336s)** Um, now, if I, if I zoom in here, I can open up one. Um, the Wi-Fi's a little bit slow. These are my replicates. I can open up one of my traces, and what I can see here is over here, I get the timing.

**[39:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2349s)** So this is the timing of the entire graph, and I can go through my steps. So this is, like, the re- retrieval's really fast. That's good. You know, less than a second.

**[39:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2357s)** Okay, now here's what's interesting. My grading in this particular case is, like, four seconds, so that's, you know, not acceptable in a production setting most likely. Um, but again, this is just, like, a, this is a test case.

**[39:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2366s)** In fact, I'm using... What am I using to grade here? Uh, f- GPT-4o. So it is, um, you know, there's ways you could speed this up by using different models or different prompts or grading everything in bulk, so there's a lot of ideas.

**[39:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2379s)** I actually grade each document independently. Oh, actually, you know what? This is using ChatFireworks. Uh, so anyway, but you can look at your timings in LangSmith, but that's a really nice way I like to do it to kind of see, um, to kind of monitor the timing of my applications.

**[39:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2395s)** Um, yep.

**[39:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2398s)** Uh, so, uh, the case you showed, you showed it, like, passing it from scratch, like, when the agent is running, uh, from the beginning and trying to accomplish the task.

**[40:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2410s)** But in reality, usually we will have some context or history that's being passed to the agent. Do you have any suggestion in terms of how to pass that through?

**[40:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2421s)** Because, say, they don't have to do a function call because that's already in the history versus, like, doing it-

**[40:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2429s)** Um, let me make sure I got the question. So I-- The question was with agents you typically pass them a message history. That is absolutely true. Um, and in fact, the ReAct agent that we implement here, like, I can even open up one of the traces.

**[40:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2446s)** We can look at it together. So, um,

**[40:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2451s)** so here's a ReAct agent with, uh, GPT-4o.

**[40:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2456s)** Here's one of my traces. Let's open it up and actually see what's going on here. So what happens is, um, first my assistant is right here, so this is OpenAI, will...

**[41:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2468s)** You know, here's the system prompt, right? So you're a helpful assistant. You're answering questions. Um, here's the human question, right? So again, this is the start of our message history, okay?

**[41:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2477s)** So what the, what the... Uh, and also these are the tools that the LLM has, and this is pretty cool. We can see this is the one it called.

**[41:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2486s)** So what happened is our LLM, it looked at here's our system prompt, here's the human instruction, and it says, "Okay, I'm gonna retrieve documents." Great. So then it goes, and this is a tool call.

**[41:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2497s)** It goes and retrieves the documents. Now that goes... So you look here, we can actually open up the retriever. What do we get? Here's our documents. Cool. Now I go-- it goes back to the assistant, so back to...

**[41:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2507s)** This is a looping thing. It started with our assistant. It made the tool call. The tool ran. We got documents. Now we get them back. Now let's go back to our LLM.

**[41:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2515s)** So now our LLM, this is pretty cool, right? Here's the message history like you were saying. Instructions, question, document retrieval. The documents that are retrieved are right here.

**[42:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2528s)** And then now the LLM says, "Okay, I wanna grade them." It calls the grader tool, and this is its reasoning, and this is its grade. So anyway, you are right that as this goes through, you basically accumulate a message history, and the LLM will use the message history and the most recent instruction to reason about what tool

**[42:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2546s)** to call next. That's exactly how it works. Um, I think I answered the question. Is, is there anything that isn't clear about that? So it is true. Like, let's look at an example, right?

**[42:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2558s)** So in this particular case, right- The LLM sees the retrieved documents from the tool, and then it makes decisions as, "Okay, I have this tool response, it's retrieved documents.

**[42:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2569s)** What should I do next?" And it says, "Okay, well, why don't I go ahead and grade them?" And it calls the grade tool. So it looks at the message history and reasons about what tool it'll call next.

**[42:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2576s)** It's exactly how these ReAct-style agents work. The, and the whole issue is that's kind of a noisy process. Like, it can look at that whole trajectory, it can get confused, it can call the wrong tool, then it's on the wrong track, and that's exactly why these more open-ended tool-calling agents fail.

**[43:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2591s)** Um-

**[43:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2592s)** Let's say like in the second follow-up question, uh, to the agent-

**[43:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2596s)** Yep

**[43:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2597s)** ... that, that technically should follow similar pattern to tool calling, right? Because sometimes the data retrieved from the first,

**[43:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2609s)** um, tool, from the first batch of tool calling. Is there a different way to, like, kind of structure your, um, tasking so that you can get the same, uh, value as before, but multiple iterations of question, not just like a single question and then get an answer?

**[43:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2627s)** Okay. Right. So I think the, the question is, well, let's say there's a multi-turn conversation where I can-- the user can go ahead and ask a second question, of course, and that whole kind of message history will be, will be propagated.

**[43:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2639s)** Um, yes, that is, that is a common pattern, um, and that... Let's see. I mean, what's the question on that, though? Like, it,

**[44:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2654s)** it could use context from its initial trajectory to answer the second question, for sure. Um, it'll probably look at that jointly when it's deciding what tool to call. So for example, if it receives a question and in its message history it sees the context needed to answer the question, the agent could probably decide, "Okay, I don't need

**[44:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2673s)** to retrieve documents again. I have the documents needed to answer the question. I'll answer that question directly." So it is true that in a multi-turn conversation, the agent can look at its message history to inform what to do next.

**[44:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2684s)** That's definitely true. Here, I don't consider evaluation of multi-turn conversations, um, but that is-- it's a good topic, actually. Um, I don't quite have a tutorial for that yet, but

**[44:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2699s)** I could think about putting that together. Yeah, that's a good point. Uh, I'll make a note of that, actually.

**[45:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2708s)** Yeah. So multi-turn is a good one. Cool.

**[45:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2714s)** Um, okay. Yep. Yep.

**[45:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2717s)** Uh, so, uh, unit tests are cool because they reduce the hallucinations. You can actually run within the app and so on and so forth. But have you experimented with this?

**[45:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2726s)** Do you have a model like C4 though in writing tests, and then you're gonna do that for an open-ended large language model, uh, tasks?

**[45:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2733s)** Um, so the question is, I believe, um,

**[45:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2740s)** have I tested, like, the ability to kind of online auto-generate unit tests?

**[45:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2748s)** Yeah.

**[45:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2749s)** Yeah. Okay. So that's a big topic. So basically, the AlphaCodium paper, um,

**[45:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2756s)** that Karpathy references here does that. I have not tested that because it does ramp up the complexity because then you're relying on an, an... And I don't think-- I mean, that would be aggressive for a production setting because basically you'd be relying on an LLM to auto-generate you unit tests, testing against things that are auto-generated.

**[46:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2778s)** There's a lot of opportunity for error there. I think it's interesting, particularly in terms of, like, offline challenges like this, but in terms of, like, a production application, that feels pretty hard and risky, but it's an interesting theme.

**[46:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2790s)** The thing I've tested more on and I found to be very effective is super simple, crisp, lightweight, free, effectively unit tests. Like, again, the good use case I found was our, um...

**[46:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2803s)** So LangChain, we have an internal a- RAG application called ChatLangChain, and it indexes our documents and provides QA. It occasionally hallucinates the imports, and that's a really bad experience, right?

**[46:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2816s)** If you take a code block, copy it from this app, and then it, this import doesn't exist, it's like, "What the hell?" You know? That's really annoying. So I incorporate a really simple check where I have a unit test that just, it does a function call where it extracts the imports from the code block from the answer,

**[47:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2832s)** and it tests the imports in isolation. If they don't exist, there's an error. I feed it back to LLM and say, "Look, this isn't a real import. Try again."

**[47:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2839s)** And I can do-- you can do other tricks like then context stuff, relevant docum- documents or something like that. Anyway, you can handle that differently. But that, just that little alpha significantly improved our performance.

**[47:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2851s)** So I kind of like simple, lightweight, free unit tests. Um, the idea of online generated unit tests is interesting, but, like, opens up a lot more surface area for errors.

**[47:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2862s)** The idea is that, you know, if you think about how unit tests look like, they oftentimes can be easier to write than the code and, uh, you got a better structure.

**[47:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2871s)** So, um, we use that for, like, not reviewing the outputs of some things, but have the unit tests done and then reducing the hallucination. And when we write the code further and write the tests before we actually implement it, we get to a better implementation.

**[48:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2887s)** Yeah. Um, so I, the follow-up there was, um,

**[48:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2892s)** try, let's see. Trying to write the test before the app is implemented. Um, I see. Yes. So they also do that. So basically, for each question, they do have, they-- So the AlphaCodium work references, uh, existing unit tests for a given question as well as auto-generates.

**[48:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2912s)** So you are right. That'd be interesting to have a bunch of pre-generated unit tests that you know are good for certain questions and to run them. Absolutely. Hard to do in a production setting with an open-ended input, but potentially very useful in...

**[48:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2927s)** Well, okay, even in a production setting, you could maybe have some battery of unit tests and based upon the question type, pull related unit tests that you know are going to be relevant is a good idea.

**[48:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2939s)** Yeah, it's a good idea for sure. So basically using some battery of dynamically chosen pre-existing unit tests based upon the question type or the documentation, whatever documentation they're asking about, that's a good idea.

**[49:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2952s)** And for like larger projects, if you want to test for regressions, it's still very difficult to do otherwise.

**[49:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2959s)** Yeah. He was saying, so for larger projects, you can also use that to test for regressions. Yes, that is, that's definitely a good idea, and this paper does incorporate that idea as well as this auto-generated unit test thing, which is a little bit more aggressive.

**[49:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2974s)** Cool. Yep.

**[49:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2976s)** So how, like, some of the self-RAG, for instance, um, like LLM checking, LLM results and things like that. There are some, some frameworks that try to do this with different agents, agents helping with that, right?

**[49:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2992s)** Uh, Ora is one. Um, Microsoft have one too, but it's added complexity-

**[49:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2998s)** Yeah

**[49:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=2999s)** ... added latency. I was wondering if, um, you've seen those

**[50:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3006s)** frameworks give, uh, more, um, better, better results than would justify the latency and complexity, or whether in the use cases you've seen kind of this one checker, one reflection node is, uh-

**[50:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3022s)** Yep. So the question was, in some of these self-reflective applications, like let's say this one, the self-reflective RAG, right? We're doing a few different checks here. We're checking documents, we're checking hallucinations, we're checking answer quality.

**[50:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3035s)** Instead of having some hard-coded single prompt, uh, to do that, can you have another agent, like kind of a, a checker or a grader agent that's a bit more sophisticated?

**[50:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3046s)** Um, I have-- and he mentioned a few frameworks. I have not played with them. I think it's interesting. I think it's, it's one of these things where it's really good for kind of academic papers.

**[50:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3056s)** It's very interesting. It's really good for-- It could be good for offline testing. In an online or production setting or, you know, it's-- the latency and complexity is probably a bit much.

**[51:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3067s)** I think in, in a production setting, it goes back to what I think this guy was referencing. You probably would want something that's extremely fast, lightweight, um, and I would not think about like a multi-agent system in a production setting doing any kind of grading.

**[51:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3082s)** This whole idea of LLM as LLM graders is a kind of a new idea. So I think this idea of like more complex agen-agent graders is interesting, but we're kind of in the-- we're taking baby steps at this point, especially in a production setting.

**[51:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3097s)** So I'd probably shy away from that for now, particularly if you're thinking about production. But for something offline or experimentation, it's probably interesting.

**[51:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3106s)** Yeah.

**[51:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3107s)** What's the best practice that you've seen so far for performing tests or evaluations on those cycles? Because obviously you can end up with many, many different, uh, sort of types of input and that sort of thing.

**[52:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3121s)** And obviously, LangGraph like sugge- like provides some tracing there. But what about, hey, here's an interesting test case. What are kind of best practices you've seen for actually performing those routine evaluations?

**[52:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3132s)** Yeah, exactly. So actually, the notebooks shared here go into it a little bit. So the way I like to do it is, um, and I can even-- Why don't I just show you the one of the notebooks?

**[52:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3142s)** So basically, um, so at the bottom I have kind of all the different evaluations. So this goes back to a question that someone mentioned down here as well.

**[52:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3154s)** Sorry, which one is this?

**[52:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3155s)** So this is, uh, so there's a Colab, and then there's a notebook, and they are both the same. So they have the same, uh, evaluation section. Uh, this is, this is rag-agent-testing.ipynb.

**[52:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3170s)** Uh, and there's also a Colab, which is, uh, it's the same notebook basically. It's, it's in the slides. Just make sure you got those links. But, but to your question, so the way I did it, and you can be very flexible with this, is basically I define the expected trajectory through the nodes in my graph.

**[53:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3188s)** And in this particular simple case, the trajectories that I expect are basically retrieval, grading, web search, generate, or retrieval, grade, generate. Those are the two expected trajectories that I want it to take.

**[53:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3200s)** Now, in this case, I don't do cycles. If you did cycles, you could just incorporate more steps here to say, "Okay, here's kind of the expected number of steps I want or expect to see through that cycle."

**[53:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3211s)** And I think someone mentioned here, if you have a really open-ended challenging task, then it may be hard to enumerate exactly. But for a lot of like more production setting applications where these are not extremely long-running, you can enumerate, here's the steps I expect to take through the cycle.

**[53:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3225s)** And, and the way I do the evaluator, it's as simple as this. There's not much code. It's all in the notebooks. But basically, I compare the tool calls that the thing did to these trajectories.

**[53:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3235s)** That's it. Super simple. So that's how I would think about it. I keep it really simple. I would basically try to enumerate, here's the steps through the difference-- the cycle I want it to take.

**[54:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3246s)** And yeah, go ahead.

**[54:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3248s)** Just to make sure I understand.

**[54:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3249s)** Right.

**[54:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3249s)** Basically, you're using, so in the LangGraph concept-

**[54:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3253s)** Yep

**[54:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3254s)** ... basically using the nodes and saying, "Hey, I expect it to be calling these tools along the way."

**[54:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3258s)** That's it.

**[54:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3259s)** And that's how I'm performing my evaluation.

**[54:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3260s)** That's it. That's it. So it, it's actually really simple. In, in-- This is actually a good point. In the LangGraph case, for this custom agent you'll see all I do is for every node, and we could get into the code if we want, maybe people have already explored.

**[54:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3278s)** So, well, I'll just answer the question directly, then we can back up and go through all the code if we want. But basically-

**[54:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3286s)** Each node in my graph, I just append this step name, right? So like retrieve, I just say retrieve documents. This is my generate node. I just, you know, append this thing, generate answer, and I return that in my state as steps.

**[55:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3301s)** So then I have this record of the steps I took in my graph. That's it. And I can go ahead and fetch that at eval time and compare it to what I expect.

**[55:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3309s)** That's all you're doing. So that's how it would work with, like, the custom LangGraph thing. And now with the ReAct agent, actually, it's a little easier because the ReAct agent uses a message history.

**[55:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3320s)** So I can just go to my message history, and that's exactly what I show here. You can strip out, um, I, I guess I do it up above. But basically, I have this function in the notebook.

**[55:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3329s)** Um, let's see. Where is it? Yeah. It's find tool calls ReAct. So it's this little function that will, um, basically look at my message history and strip out all the tool calls.

**[55:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3342s)** So, um, yeah, it's a nice little, nice little thing. With a ReAct agent, it's really easy to get the tool calls out. With LangGraph, I just log them at every node, and then at, at eval time, I just can extract them.

**[56:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3361s)** Yep.

**[56:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3362s)** So can you elaborate on the multi-turn scenario with this context switching?

**[56:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3367s)** Where does it actually, the cognitive ability that say, "I don't have the answer" in a multi... It's called retrieve. Where is that cognitive ability? Is it in the, in the query router point in the graph?

**[56:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3385s)** Yeah. So the question was, with an agent in a multi-turn conversation setting, how does it know whether or not it has the answer to a, to a given question?

**[56:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3397s)** How does it know where to go?

**[56:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3399s)** Where to go, exactly.

**[56:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3401s)** It, it may be multiple places.

**[56:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3402s)** Yeah. That's right. So there's a couple different ways to kinda break this down. So with these agents,

**[56:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3411s)** there's a few levels of instruction you give it. First, you give it an overall agent prompt. So if I look at the notebook here, uh, we can go look at the ReAct agent as an example of this.

**[57:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3423s)** So the ReAct agent is defined, uh, right here. This is kinda like the planning step. Here's my, like, naive prompt, okay? So you're a helpful assistant that's tasked with answering tasks.

**[57:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3435s)** Use the provided vector store to retrieve documents, grade them, and go on. Now, let's take the case that's more complicated. Let's say I had two vector stores. So one thing I can do is I can explicitly put in the agent prompt, you have two vector stores, A, B.

**[57:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3450s)** A has this, B has this. And then you're implicitly having the LLM, uh, giving it the ability to kinda reason out which one to use. Now, this is where the second piece comes in.

**[57:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3462s)** You have to als- you also bind it to a set of tools. This is really where the decision-making comes in. When you create this tool... So here's retrieved documents, right?

**[57:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3471s)** This tool description is captured by the agent, so the agent knows what's in this tool. And this is really where that decision to use this retriever tool versus another one would be made.

**[58:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3483s)** It'd be a combination of the prompt you give to the agent and/or the tool description. So if you had two vector stores, you could basically say, like, retrieve documents one.

**[58:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3492s)** This vector store contains information about X, another one contains information about Y. Then the agent is deciding what tool to call based on that description and maybe based on its overall prompt.

**[58:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3504s)** But to your point, it's not easy. So actually, with custom agent, this is with the ReAct style agent. With the LangGraph custom agent, you can do it a little bit differently, where I actually don't have it in this notebook, but I have other cases where you c- actually can build a router node.

**[58:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3521s)** And I mean, I'll show you, actually. So this particular notebook, um, so this one, this self-RAG, it's in the slides. If you open this up, we did this with, uh, Llama folks.

**[58:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3533s)** So this is actually a trick I really like. If you go to, um, if you go to LangGraph RAG Agent Local here, um...

**[59:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3543s)** Let's see. This Wi-Fi's a little slow. What I define here is a very specific router at the start of my agent that decides where to send the query. And this is something I really like to do because, like we saw with the ReAct thing, it has to kinda decide the right tool to use, which can be kind

**[59:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3560s)** of noisy, versus right here. So here's my router, right?

**[59:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3569s)** This is reliable enough to run locally. And what I do here is I run this at the start of my graph, and I have the agent, or, and yeah, the agent explicitly take the question and decide what to use.

**[59:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3581s)** And based on what decision it makes, I can send it to either web search, or in this case, a vector store. So to answer your question, if I pull all the way back, I personally like to do explicit routing as a node at the start of my graph because it's, it's pretty clean.

**[59:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3596s)** And you can see in the flow of this overall graph, this router runs first, and it looks at my question, and it sends it to one of two places, and this can be more complex.

**[1:00:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3604s)** You can send it to one of N places. But I just do one of two here. This is with, like, a custom LangGraph agent. This is what I like to do.

**[1:00:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3610s)** If you're using a ReAct agent, it is then using a combination of the, the tool definitions and the overall agent prompt to decide what tool to call. But you can see it's more squishy because it has to call the right tool, and as opposed to giving it a router and saying, "Always run this router first," it has

**[1:00:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3630s)** to kind of make the right decision as to what tool to call based on the context question, which is harder. And that gets back to our h- get, that gets back to our overall story about these kind of LangGraph explicitly defined agents are more reliable because you can, like, lay out this routing step right up front and

**[1:00:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3645s)** have it always execute that step before going forward.

**[1:00:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3656s)** Here's like, hey, I actually have the answer based on previous... Uh, so this seems to be very deterministic. Everything's in a route and go retrieve document. But I actually in the graph would say, "Do I have a history of the answer?

**[1:01:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3672s)** Can I answer?" That's the thing that we just can't do is that you have not only look at the tree, but you also have to look at the cognitive history.

**[1:01:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3680s)** Can I answer the question? I'm just curious-

**[1:01:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3682s)** Yep

**[1:01:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3682s)** ... how do you orchestrate that flow?

**[1:01:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3684s)** Okay, got it. So the question was, how do I incorporate the idea of routing with history? So here's what you would do. It's actually, you know, kind of... It, it should be pretty straightforward.

**[1:01:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3697s)** You can define this router node in your graph, and that router node... Oh, I should go down to it. So basically, here's my graph, and here's the, the, uh, route question node, right?

**[1:01:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3710s)** Um, yeah, actually, in this particular case, it's, it's an edge. Uh, don't worry about those details. Basically, what you could do is you could have a node that takes in the state.

**[1:02:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3724s)** Now, that state could include your history. So what you could do is in that router prompt, you could really easily, um, here include another placeholder variable for, like, your, your message history or something.

**[1:02:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3741s)** And you-- what you could say then is make a decision about where to go next based upon the question and based upon something in our history. And so you actually would plumb in your message history here and use it to jointly decide what to do next.

**[1:02:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3754s)** So that's actually really easily handled in LangGraph using a node, and you can reference the history that can be passed-- you can pass into that node as state.

**[1:02:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3766s)** Uh, cool. Yep. [background chatter] The notion of state. Yeah, let's, let's talk about state in a little bit more detail. So let's actually go to the notebooks that we're working with here that I've shared.

**[1:03:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3783s)** Um, so here's this RAG Agent testing notebook. So if you go down to the custom LangGraph agent,

**[1:03:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3794s)** the way you do it is, um... Let me find the state. Yeah, so here is what I call graph state. So the graph state is basically something that lives across the lifetime of my graph.

**[1:03:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3808s)** I typically like to do something as simple as just a dictionary. So basically, this is a RAG graph. And here I'm basically gonna define a number of attributes in my state that are relevant to what I wanna do with RAG.

**[1:03:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3822s)** A question, my answer generated, whether or not to run search, some documents, my step list. And basically, the idea here is that I define my state up front

**[1:03:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3833s)** and then at every node I br- I basically accept state as the input, and then I operate on it in some way and write back out to state. So basically what's happening is I define state generally up front as like a dictionary or something like that.

**[1:04:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3849s)** It's a placeholder for things I wanna modify throughout my graph,

**[1:04:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3853s)** throughout my agent. And every node just takes in state, does something, and writes back out to state. That's really it.

**[1:04:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3862s)** So basically, it's a way... You can think of it as a really simple mechanism to persist information across the lifetime of my agent. And for this RAG agent, it's things that are really intuitive for RAG.

**[1:04:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3873s)** It's like question, it's documents. And so let's take an example. Like, um, okay, here's a fun one. So my grade documents node, right? What I'm doing here is I'm taking in state, and from my state, it's just a dictionary, so I'm extracting my question, I'm extracting my documents, um, and I'm appending my-- I'm, I'm appending a new

**[1:04:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3892s)** step 'cause I'm notifying, "Hey, here's my new step." And basically I'm doing some operation. I'm iterating through my documents. I'm grading each one. Uh, if the grade's yes, I, I, I keep it.

**[1:05:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3904s)** If, um, if the grade is no... So yes/no means like, is it relevant or not, basically. So if yes, it's relevant, I keep it, I put it in the filtered docs list.

**[1:05:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3914s)** If it's not, I set the search flag to yes, which means I'm gonna run web search because I wanna supplement, I have some docs that are irrelevant, and I write back to state at the end.

**[1:05:23](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3923s)** My filtered docs, my question, search, and steps. That's it. So state's a really convenient way to just pass information across my agent.

**[1:05:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3934s)** And I like using a dictionary, just like nice and clean to manage, uh, as opposed to a message history, which is like a little more confusing. Like in any node, if you use a message history, it's like a stack of messages.

**[1:05:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3945s)** So if you want the question, you have to like... It's like usually the first message, you need to just index it. Just kind of ugly. I like using a dict, where it's just like I just getting the question out as a, as a key in my dictionary.

**[1:05:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3957s)** Um, cool. Let's see. We're about, uh, an hour in. I can also, um, you know, let people just hack and walk around, talk to people,

**[1:06:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3972s)** stay up here, whatever's best. Uh, and you can keep asking questions if you want to. I think people are just working, doing their own thing now anyway. Um,

**[1:06:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3982s)** so I might ask one question just for fun. Is anyone interested in local agents? We didn't talk about that too much. Uh, it's a big theme. Yeah. So I shared a notebook for that.

**[1:06:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3993s)** Um, and by default I am using Llama 3.

**[1:06:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=3999s)** Uh, you can absolutely test other models. Um, so this is set up to test just Llama 3 with Ollama. Um, try other things. I have a M2 32 gig, so 8- 8B runs fine for me.

**[1:06:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4016s)** If you something bigger, um, you could actually bump that up a little bit. So that can be a nice idea.

**[1:07:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4024s)** I used 70B on my M1 and I don't recommend it.

**[1:07:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4027s)** Yeah, exactly. 70B is, uh, it's unfortunate that... Yeah, I've, um, I actually want a bigger machine so I can run that. 'Cause it-- I found for tool calling,

**[1:07:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4040s)** 8B is really at the edge of, of reliability. Um,

**[1:07:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4046s)** so that's actually why you really can't run the ReAct agent locally with an eight billion model reliably. You can run the LangGraph agent very reliably 'cause it doesn't actually need tool calling.

**[1:07:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4057s)** It only needs structured outputs. You'll see in the notebook. So that's actually a really nice thing. Um,

**[1:07:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4064s)** but ReAct agent won't, won't run locally, reliably at least.

**[1:07:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4070s)** Yep.

**[1:07:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4071s)** Uh, regarding RAG, what is, is there a typical way to

**[1:07:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4077s)** chunk documents?

**[1:07:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4077s)** Did you say chunk documents?

**[1:07:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4079s)** Yeah.

**[1:08:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4080s)** Okay. Yeah. So this, this question always comes up. With RAG, what is a typical chunk size? Yeah, if you ask 10 people, you'll get 10 answers. It's, uh, notoriously ad hoc.

**[1:08:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4093s)** You know what? To be honest, I did, um,

**[1:08:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4096s)** I did kind of a talk on the future of RAG with long context models. I'm kind of a fan of, um, trying to keep chunk size as large as possible.

**[1:08:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4105s)** Actually, I think-- This is a whole tangent, but I actually think one of the nicest tricks, uh, let me see if I have a good visual for it. Um,

**[1:08:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4116s)** basically... Uh, let me try to find something here.

**[1:08:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4121s)** Um, this is a whole separate talk. But basically, um, I think, uh... Yeah, this one, RAG and long context. So this is a whole different thing. But, um,

**[1:08:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4136s)** yeah, this idea. So I think for RAG, one of the ideas I like the most is

**[1:09:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4144s)** decoupling-- I'll explain this. I'll just say it and then I'll explain it. Decoupling what you actually index for retrieval from what you pass to the LLM, 'cause you have this weird tension, right?

**[1:09:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4154s)** Smaller semantic-related chunks are good for retrieval relative to a question, right? But LLMs can process huge amounts of context at this point, you know, up to, say, a million tokens.

**[1:09:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4166s)** So historically, what we would do is you would chunk really small, like very, very-- try to get it as tight as possible, all these tricks, semantic chunking, a lot of things to really compress down to just compress and group semantic-related chunks of contexts, right?

**[1:09:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4182s)** But the problem is then you're passing to the LLM very narrow chunks of information, which has problems in recall. So basically, it's more likely that you'll miss context necessary.

**[1:09:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4193s)** So it's good for retrieval, but bad for answer generation. So a nice trick is for retrieval, use some chunking strategy, whatever you want, like make it, you know, small.

**[1:10:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4205s)** But you can actually use like a doc store to store the full document. And what you can do is retrieve based on small chunks, but then reference the full document and pass the full document to the LLM for actual generation time.

**[1:10:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4217s)** So you decouple the problem of, like, are you sure you're passing sufficient context to the LLM itself? Now, I also understand if you have massive documents, it can be wasteful in terms of tokens to pass full documents through.

**[1:10:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4229s)** But, um, there's some Pareto optimum here where I think

**[1:10:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4234s)** in that being too strict with your indexing approach doesn't make sense anymore given that you can process very large context in your LLM. So you wanna avoid being overly restrictive with your chunk size.

**[1:10:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4246s)** So this is a nice way to get around it. Basically, to, to summarize, you can choose a chunking strategy, whatever one you want. But I like this idea of referencing full documents and then basically passing full documents to the LLM for the answer itself.

**[1:10:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4259s)** It gets around the problem of an overly aggressive chunking strategy that misses context needed to actually answer your question. And I think with long context LLMs getting cheaper and cheaper, this is starting to make more sense.

**[1:11:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4271s)** Um, I'm trying to think. I had a whole kinda like slide on, uh... Yeah, th-this one is kinda like balancing system complexity and latency. So it's kinda like on the left is like maybe the historical view.

**[1:11:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4282s)** You need the exact relevant chunk. You can get really complex chunking schemes, a lot of over-engineering, lower recall. Like if you're passing 100 token chunks to your LLM for the final answer, you might miss the exact n- you know, part of the document that's necessary.

**[1:11:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4297s)** Um, very sensitive chunk size, K, all these weird parameters, right? On the other extreme, just throw in everything, throw everything into context. Google actually I think this week will probably announce some interesting stuff with context caching.

**[1:11:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4311s)** Seems really cool. Maybe that actually could be a really good option for this. But higher latency, higher token usage, can't audit retrieval, security and authentication, like if you're passing 10 million tokens of context in for your answer generation.

**[1:12:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4325s)** So something in the middle is what I'm advocating for, and I think, uh, this kind of document-level, uh, decoupling, where basically you index and reference full documents and pass full documents through your LLM is like a nice trick.

**[1:12:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4342s)** Um, we've seen a lot of people use this pretty effectively. So... Yeah.

**[1:12:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4347s)** Yeah, kind of, uh, I think backing off of that, um, is there any way or any guarantees or tricks that you have to make sure that you're not, um, actually missing any of the relevance of the context throughout the entire window?

**[1:12:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4358s)** Like how do you measure that you're actually using all of the context as opposed to just beginning or end or anything like that?

**[1:12:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4365s)** Okay, that's interesting. So the question was, how can you evaluate the amount of context you're using? Okay.

**[1:12:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4376s)** Yeah, like does it definitely use the whole state? I don't wanna miss any-

**[1:13:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4381s)** Uh, okay. But I guess, so in a RAG context, you have a question, you have an answer. So you have a question, you have an answer, and you have some retrieved documents.

**[1:13:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4390s)** So you can evaluate- The question relative to your document, that's one way to get at this. Like, how much of the document is relevant to your question? So that's maybe one approach.

**[1:13:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4404s)** And actually, the notebooks show a few prompts to kinda get at that. Um, and actually, a good way to think about that is you can, you can think about document precision and document recall, and this is a little confusing maybe, so I should explain it.

**[1:13:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4419s)** Basically, document recall is, does a document contain the answer to my question anywhere? So let's say you have a 100-page document. On page 55 is my answer. Recall's one.

**[1:13:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4430s)** It's in there. Precision's the other f- side of that coin, which is, does it contain any information not relevant to my question? In that particular case, huge amount of in- irrelevant information, so recall would be one, precision would be very low.

**[1:14:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4441s)** So that's one thing you can do. You can actually look at your retrieved docs, measure precision and recall. That's, like, one thing I think I would probably like to do there, and that's probably the best way to get at this question of, like, how much of my documents am I actually using?

**[1:14:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4454s)** Now, with this approach, your recall will be high, your precision will be kind of low, and you would say, "I don't care. It's fine. If I have a model, it's super cheap to use large number of tokens, I'm okay."

**[1:14:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4467s)** Maybe I'll frame it another way. I care more about recall than precision. I wanna make sure I always-- I answer the question. If I pass a little bit more context than necessary, I'm okay with that.

**[1:14:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4476s)** Versus if you're a precision-gated system, then you would say, "Okay, I'm gonna miss the answer sometimes, but I'm okay with that 'cause I never want to pass more context than necessary."

**[1:14:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4485s)** I think a lot of people are moving towards higher recall because these LLMs are getting cheaper, and they can process more context. So that's kind of how I might think about it, and I think this approach is a nice idea of, you know, indexing, indexing full documents.

**[1:15:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4500s)** Or, or indexing chunks, but then referencing full documents, passing full documents to your LLM to actually generate answers.

**[1:15:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4507s)** So, yep.

**[1:15:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4509s)** I was wondering, it seems like there's a couple options for where exactly you inject the context into the conversation history. Like, just for one example, you could stick something into the system prompt and say, "Hey, this is your knowledge that you know."

**[1:15:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4525s)** And then the user just asks a question, and there's no prompting from the user. The other thing is you could completely modify what the u- what the quote unquote user is, and then say, "Answer this question with this context," and it goes in there.

**[1:15:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4540s)** And then, like, a, a further idea on top of that is you ask a question, then you ask a follow-up question. Maybe if you say, "Please elaborate," there's no need to actually retrieve anything, but you're just having a chat, a, a complete chat where you ask something else that needs retrieval.

**[1:15:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4559s)** Do you have any, like, observations as far as things that work well or haven't worked well for continually appending things into the system prompt or, like, adding another user?

**[1:16:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4569s)** Like, where do you stick that context? How much of it do you keep? Like history-

**[1:16:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4574s)** Yep. Yeah, okay. So this is a great question. The question was related to kind of like agentic RAG and where to actually put documents. So let's walk through the cases.

**[1:16:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4588s)** So case one is I have a fixed context for every question user's gonna ask. Let's say I have a, like a RAG bot against, like, one particular document, and that document is always gonna be referenced.

**[1:16:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4602s)** So that-- You make a very good point. In that case, what I would do is, let's go back to our, like, agent example. You can put that in the system prompt itself, like you said.

**[1:16:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4612s)** So, and actually, I'll, I'll mention something else about this. It'd be like, uh, right here. So here's your system prompt for your agent. You just plumb that whole document in, and you say, "Every question, you're going to reference this document."

**[1:17:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4625s)** You don't need retriever system. You're done. That's a very nice case. No retrieval complexity. You just context stuff your whole document.

**[1:17:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4633s)** The thing that Google is going to announce this week, I believe, this context caching, seems really interesting for this 'cause basically, what they're saying is, if I get it right, I think Logan will speak to this, but...

**[1:17:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4646s)** And I think they have a context window of a, a million to ten million tokens. It's huge, right? So basically, you can take a large set of documents and stuff them into this model effectively, and they house them for you somehow.

**[1:17:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4656s)** I think you have some minor data storage fee. But then for every inference call, they don't charge you for all those tokens that are cached, which is pretty nice.

**[1:17:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4667s)** So basically, here's the use case to your point exactly. I have some set of documentation. It's ten million tokens. That's a lot of pages, hundreds of pages. I have it cached with the model, and every time I user ask a question, I don't get charged, you know, ten millions of tokens to process the answer.

**[1:18:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4682s)** They just cache it for me. Really nice idea. So that's your point of, like, the first thing. That's, like, not quite in the system prompt. It's in, like, the cache, but that's the same idea.

**[1:18:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4691s)** So you have cached or system prompt fixed context. That's like case one. So case two is you have-- You want a dynamic retrieve, so you don't, you can't stuff your context.

**[1:18:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4701s)** Maybe you have a few different vector stores like we were talking about here with routing. In that case, yeah, you have to use a, you have to use an index of some sort, maybe a router, to choose which index to retrieve from.

**[1:18:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4712s)** So that's kinda case two. Um, yeah, I'm trying to remember, um, the... Oh, okay, yeah. So, like, in that particular case, for follow-up questions,

**[1:18:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4724s)** how do I kind of control whether or not I re-retrieve or not? So that's the nice thing about either one of these agents. It has some state. So the state lives across the lifetime of the agent.

**[1:18:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4735s)** So basically, the agent, and this actually gets exactly to what this, the, the other question was on.

**[1:19:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4741s)** Let's say I built my agent with, uh, I'll show you right here. So

**[1:19:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4746s)** let's say I have a router node at the start of my agent, okay? And that, that router has access to state. What I can do is then, given a question, this could be-- Let's say it's a multi-turn thing.

**[1:19:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4757s)** It's the second question in my, in my conversation. I have an appended state for the rest of my discussion here. Um, the agent knows it returned an answer. So, um, basically when a new question comes in, you could pass like the entire state back to that router and the router could know, okay, here's the docs I've already

**[1:19:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4775s)** retrieved and it can basically then decide to answer directly because I already have the answer to the question. So that's a long way of saying you can use state, either message history or explicitly defined in, in your LangGraph agent to preserve docs that you've retrieved already and then to just use them to answer a question without re-retrieving.

**[1:19:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4796s)** So that's kinda what these graph-- these, these RAG agents can be really good at. That was kind of like storing that in short-term memory and reasoning about, hey, do I need to retrieve or not?

**[1:20:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4807s)** So that's exactly the intuition behind why these RAG agents can be pretty nice. Yeah.

**[1:20:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4812s)** Yeah. Just a follow-up to that. Um, it seems like, you know, there's this idea like RAG is a hack, like, right, like we just kind of took some model that's designed to do chat and then we found some stuff.

**[1:20:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4825s)** Yeah.

**[1:20:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4825s)** It, it seems like there's a little bit of a back and forth going on where, um, the model is designed in this general purpose way- [clears throat] ... where coders hack something together and now, you know, you go back to people training the models and they say, "Oh, well we can actually fine-tune the model to specifically be good at

**[1:20:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4844s)** this." And it-- I'm, I'm curious, it almost seems like you're, you're gonna like propose all these ideas and then we're just gonna confirm whatever the people fine-tuning those models are doing because that's what's gonna work, right?

**[1:21:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4860s)** Like-

**[1:21:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4860s)** Yeah

**[1:21:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4860s)** ... do we see it-- like do you see the industry moving in a direction of like stuffing things into the user-

**[1:21:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4866s)** Yeah

**[1:21:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4866s)** ... context versus the system prompt and, and where are like the indications of which one's just gonna work better simply because that's what it ends up requiring?

**[1:21:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4875s)** Yeah. Yeah, exactly. Okay. This is a really good-- This is a really good discussion and whole debate. So the highest level framing of this is how do you want to, um, how do you want your model to learn?

**[1:21:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4889s)** So one option is you can modify the weights of the model itself with something like fine-tuning. Another is you can use what we call like in-context learning through your prompt.

**[1:21:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4897s)** So RAG is like a form of in-context learning. I'm basically giving it some documents, it's reasoning about those documents, producing answers, not touching the weights of my model. Fine-tune would be taking the knowledge I want to run RAG on, fine-tuning your model and updating the weights so that it has that knowledge.

**[1:21:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4912s)** There's a lot of debates on this and the w- and actually I think Hamel has a whole course on fine-tuning. Oh yeah, do you have a f-

**[1:22:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4920s)** I, I just wanna clarify. I don't mean fine-tuning information in. I just mean-

**[1:22:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4924s)** Okay

**[1:22:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4925s)** ... fine-tuning so that you have the idea like if you-- you could fine-tune it so that it knows, oh, I should always retrieve this information from my system prompt and use that when answering questions.

**[1:22:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4937s)** Or you could-

**[1:22:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4938s)** Okay

**[1:22:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4939s)** ... fine-tune the model to really use whatever extra context the, the user is providing. So, so just as a simple example of that, if you have the system prompt at the very beginning of the chat, you would be training the model to focus more on the information at the beginning of the chat.

**[1:22:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4955s)** Whereas if you were fine-tuning the model to be good at using the context from the u-- that the user provides, then it's focusing more of its attention on that end of the chat.

**[1:22:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4966s)** So it's not-

**[1:22:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4966s)** Yeah

**[1:22:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4967s)** ... putting the information in, it's just how do I use the information-

**[1:22:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4971s)** Yep

**[1:22:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4971s)** ... to hack some cool-

**[1:22:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4972s)** I got it. Okay. I'll, I'll repeat that. So the clarification was thinking about using fine-tuning more to kind of to, uh, govern the behavior of the agent rather than to kind of encode facts, which is a good-- it's a very good clarification 'cause I was gonna say using fine-tuning to encode facts, I think a lot of kind

**[1:23:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=4993s)** of literature has pointed to that being a bad idea for a lot of reasons. It's costly. You have to continually fine-tune as facts change. So let's dispatch that. I think that's a kind of a not a great idea.

**[1:23:23](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5003s)** But you make a very interesting point about fine-tuning to govern behavior. Now, there's a paper called RAFT that came out kind of recently and actually as far as my understanding is, I haven't played with it live, it's fine-tuning to kind of do what our notebooks show today of this kinda like

**[1:23:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5021s)** look at the documents that are retrieved, reason if they're relevant and then don't use them if they're irrelevant; automatically filter them. It's doing exactly what we're doing in this LangGraph thing, but it's kind of achieving that same outcome through a process of fine-tuning.

**[1:23:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5033s)** So that's a very good insight. You're right. It seems promising to have these like kind of fine-tuned RAG agents so to speak or, or it wouldn't be an agent, it'd be an LLM fine-tuned for RAG that incorporates this kind of logical reasoning or what you're saying like maybe some kind of reasoning about if you have a multi-turn

**[1:24:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5052s)** conversation like avoid recency bias, whatever it is. That seems like a very good trend and interesting. Um, the challenge is a little bit if you're fine-tuning yourself, fine-tuning is hard and somewhat advanced and all that.

**[1:24:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5068s)** Alternatively, if it's like a very niche use case like, like the RAFT system would basically it fine-tunes to kind of do this as models get changed or update all the time, you kinda need to keep your fine-tune model up to date if you see what I'm saying.

**[1:24:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5082s)** So I think I'm still a little bit queasy about using fine-tuning even in that context because of the challenge of keeping it kind of up to date with the state of the art.

**[1:24:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5091s)** But it's interesting. I think the RAFT paper is a good reference in this direction and does exactly what we do in this workshop, but I believe it fine-tunes this into the model or attempts to which is a very intuitive thing to think about.

**[1:25:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5103s)** Basically let the model reflect automatically on retrieved documents and like automatically filter them for you. Seems like it should be able to do that. Um, seems like a good idea so...

**[1:25:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5114s)** But my hesitation would still be like, well, if I wanna switch my models I need to like re-fine-tune. I wanna use Llama 3, I have to fine-tune Llama 3 on this task.

**[1:25:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5121s)** I can't use propri- maybe I can fine-tune, you know, GPT-4o might have fine-tuning now. I'm not even sure. I could fine-tune GB- you know, so again if you have fine-tune myself that's hard.

**[1:25:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5131s)** It still feels a little bit like I'd rather just set up a simple, like, orchestrated agent that does it rather than re-rely on fine-tuning is my sense. Yeah.

**[1:25:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5140s)** I, I guess I'm s- I'm not really imagining the person doing or implementing RAG doing that fine-tuning, 'cause I think it-

**[1:25:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5148s)** Yeah, the provider

**[1:25:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5149s)** ... an analogy, you know, like, like, uh, Tesla's data engine that Andrej Karpathy-

**[1:25:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5155s)** Right

**[1:25:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5156s)** ... years ago, you just keep adding into that long tail.

**[1:25:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5159s)** Right.

**[1:25:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5159s)** Right, like, like OpenAI is gonna have some kind of data engine.

**[1:26:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5163s)** Right.

**[1:26:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5163s)** They started with, you know, answer these questions usefully.

**[1:26:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5168s)** Yep.

**[1:26:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5168s)** But it's gonna start to become that data engine. There's sort of like a long tail to follow that analogy that's going to be answer this with this context or this with this tool.

**[1:26:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5178s)** Right.

**[1:26:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5178s)** And as, you know, we just tack things together-

**[1:26:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5182s)** Right

**[1:26:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5182s)** ... whoever's training the model with a separate entity, which is fine-tunes to that. But there, there's gotta be some kind of, like, back and forth.

**[1:26:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5191s)** Right.

**[1:26:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5192s)** Definitely there isn't quote-unquote, like, this is the right way to do it, but if that's the way that it's fine-tuned, then it has become the right way.

**[1:26:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5199s)** Yeah, okay, so that's a very good point. I think this is, this is also a very big debate. So OpenAI just did an acquisition this week on a, a retrieval company.

**[1:26:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5207s)** I forget the name. Roc- Rockset, I believe. So I think they are moving more in the direction of retrieval. I could absolutely see them offering, you know, an API that potentially does retrieval for you and incorporates some of these ideas for you.

**[1:27:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5221s)** So how much of this does get pushed behind APIs, and they take care of whatever's necessary behind the scenes for you, that could absolutely be the case. I would not be surprised if at all they move in that direction.

**[1:27:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5232s)** And I think there's always, you know, it's an interesting trade-off, like how much are you willing to kind of, um, you know, abstract behind an API versus not. I think there's always a lot of companies, developers that wanna kind of control everything themselves and build it themselves, have full transparency, and others that don't.

**[1:27:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5247s)** And so I, you know, it's an interesting question. But of course, for certain functionalities, multimodality, very few people are gonna stand that up themself. You are-- you kind of let that live behind an API.

**[1:27:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5257s)** So what do you allow to live behind an API or not? My only concern is, I think for some of these kind of things, they could be very domain specific.

**[1:27:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5266s)** Like what you consider relevant or not could be very relevant to you in your application. You kind of wanna be able to control that. So the only thing I can imagine,

**[1:27:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5274s)** it could be kind of hard to abstract that all behind an API, which I think is maybe why OpenAI hasn't done too much in retrieval yet. It's just a hard beast.

**[1:28:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5281s)** I know they've been trying for a while. Um, I don't know. It's a great debate though. Yeah, we, we can discuss more if, uh... Yeah, it's a good topic for sure.

**[1:28:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5293s)** Yep.

**[1:28:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5294s)** Uh, you mentioned about like long context windows LLMs, right?

**[1:28:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5298s)** Oh, yeah.

**[1:28:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5298s)** So there's a problem of like lost in the middle. For example, the precision, like if, uh, like for example, in the context, let's say 95% is relevant information, 5% is somewhere in the middle, and somehow LLM kind of makes a mistake at that point.

**[1:28:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5312s)** Like, do you have any directions over there?

**[1:28:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5314s)** Yeah. Yeah, so the question's on lost in the middle of long context. So I actually did a whole study on this with Greg Kamradt.

**[1:28:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5321s)** Yeah, it's a, a really interesting topic. Um, so the insight was basically that long context LLMs tend to have lower recall or like, you know, factual recall for things in the middle of the context, okay?

**[1:28:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5336s)** So that was one observation. At least that's what their paper reported. So I actually looked at this with Greg, and we did something a little bit even harder. We actually tested for multiple fact retrieval.

**[1:29:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5349s)** So we tested can you retrieve one, three, or ten different facts from the context, and this was using GPT-4, uh, GPT-4 Turbo, single turn. Um, and on the X-axis, you can see the fraction of, of the needles that it basically can get, and then on the Y is the number of needles.

**[1:29:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5368s)** So basically one needle, um, three needles, ten needles. Green versus red is basically just retrieving versus retrieving and reasoning. So it's like reasoning's a little bit harder than, than, than just retrieving.

**[1:29:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5382s)** Um, these needles were actually pizza ingredients. So basically the background was, you know, this was 120,000 tokens of Paul Graham essays and three secret pizza ingredients or however many, one, three, or ten, but I injected in that context.

**[1:29:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5397s)** And I basically asked the LLM, "What's the ingredients needed to build the secret pizza?" So it'd have to find them in there. And basically, as you ramp up the number of needles, go from one to ten, um, it gets worse.

**[1:30:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5408s)** So with ten, it's actually, retrieval itself was only like 60%.

**[1:30:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5414s)** So then I looked at, okay, well, where is it failing? And that's what I look at here in this heat map. So basically, this is telling you, like, how long the context is, so 1,000 tokens all the way up to 12-- uh, 120,000.

**[1:30:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5426s)** And then here's like the needle placement, so one to ten. So this red means you couldn't retrieve it, and what I found is actually it doesn't get them towards the start of the document.

**[1:30:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5436s)** So the retrieval gets worse if the needle's at the front. So it's like this. If r- I read a book, I ask you a question about the first chapter, you forgot 'cause like, "Oh, I read that a month ago," or something.

**[1:30:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5444s)** Same idea, and actually I put this on Twitter, and then someone said, "Oh yeah, it's probably recency bias." And that's a good point that basically the most informative tokens in next token prediction are often the more recent ones.

**[1:30:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5455s)** So, you know, basically these LLMs learn a bias to attend to recent tokens, and that's not good for RAG. So that is all to say I'm a little wary about long context retrieval.

**[1:31:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5468s)** I wouldn't quite trust basically high-quality RAG across a million tokens of context. You can see, look, if it's 1,000 tokens, no problem. If it's 120,000 tokens of context,

**[1:31:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5480s)** you know, it depends a lot on where those facts are. If they're towards the start, you actually can have much lower recall, and so that's a real risk, which is kinda why it goes back to this whole thing of, uh,

**[1:31:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5491s)** like I don't really buy just stuffing everything into context, that far right side. I think there's too many issues with bad recall, recency bias, like you said, um- And so I think until we have very-- And by the way, I also don't really trust...

**[1:31:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5506s)** You know when they show those needle in the haystack charts and it's, like, perfect? I don't trust any of that. I, I did my own study. I found there's, like, a lot of errors, and I think it depends a lot on, um, a couple different things.

**[1:31:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5517s)** One, how many needles? So in this case, you see with one, it's okay. With ten, it's really bad, right? So how many needles? And then I saw an interesting study saying that, like, the, the difference in the needles relative to your context makes it easier.

**[1:32:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5529s)** So, like, in these studies, it's like pizza ingredients and Paul Graham essay is really different. But if it's just, like, related slightly, it's actually harder still. So that is to say I don't really trust the needle in the haystack studies.

**[1:32:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5541s)** I don't particularly trust stuffing, you know, passing a million tokens of context and counting that, and counting on that to just work effectively. I'd be very wary about that.

**[1:32:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5553s)** That's kinda my thing. But, you know, in these studies, look, a thousand tokens of context, already, you know, that's, that is, uh, if you're stuffing a thousand tokens, eh, I mean, that's actually still pretty small.

**[1:32:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5562s)** So yeah. I, I'd just be wary about very, retrieval from very large contexts. Yeah.

**[1:32:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5569s)** Um, what about, uh, the number of tools? Is it better to have small unit tools versus-

**[1:32:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5574s)** Yeah

**[1:32:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5574s)** ... complex tools?

**[1:32:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5576s)** Okay. Yeah, that's a great question. With agents, the number of tools.

**[1:33:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5580s)** This is a really big issue I hear mentioned a lot. Um, so if you recall, if you go back to the agent stuff, um,

**[1:33:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5590s)** so you're basically binding some set of tools to your LLM, right? And that's what we show here, right?

**[1:33:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5597s)** Uh, I've seen a lot of issues with a large number of tools. So I don't know exactly know what the, the ki- exact cutoff is, but this is one of the big problems with open-ended tool calling agents, is if I am basically selecting from twenty different tools, I, I actually, I-- maybe the Berkeley leaderboard has r- data

**[1:33:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5620s)** on this. If someone knows, feel free to mention it. But, uh,

**[1:33:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5624s)** reliability of tool calling, even with a small number of tools, like on the order of five, is already challenging. If you're talking about hundreds of tools or dozens of tools, I don't think there's really, uh, yeah, I think it's quite challenging.

**[1:33:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5637s)** And which is why I've seen more success in, A, not using these open-ended style tool calling agents,

**[1:34:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5646s)** laying it out more explicitly as a LangGraph where, uh, the tool calls live inside nodes, and you're not relying on your agent to pick from, like, twenty different tools.

**[1:34:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5656s)** So you can lay out more of, like, a control flow where, um, you route to different tool nodes based upon the logic. So, so that's kinda one thing I've seen.

**[1:34:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5664s)** Another thing I've seen is maybe multi-agent type things where you have w- different agents with subtasks with each having, like, maybe a small number of tools. But basically, what I've seen is it seems to be that--

**[1:34:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5676s)** Okay, maybe it's two things. Selection from a large number of tools is definitely challenging. One of the most interesting things I saw is something like, um, you can use something like RAG, where basically you can take a description of your tools, create a natural language description, embed it, and then use basic, like, semantic similarity search, your query

**[1:34:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5694s)** versus the embedded summaries to select using semantics. That's actually not a bad idea. I would actually use that more than I would trust an LLM to just, like, do the tool selection from a list of a hundred.

**[1:35:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5703s)** That's not gonna work. So actually, I think that, like, RAG for tool selection's a cool idea. I was gonna do a little, like, test that out and do a little tutorial.

**[1:35:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5711s)** So actually, maybe I'll just make a note of that. Uh, that's a, that's a great, a great question. Uh, to do RAG for many tools.

**[1:35:23](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5723s)** That brings me to the follow-up question because I think the similar approaches you usually often use for data querying-

**[1:35:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5731s)** Right

**[1:35:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5732s)** ... like semantic similarity. Was it, yeah, were you thinking about something like that for the tool involved, like-

**[1:35:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5741s)** Yeah. Well, I, I think, I think using semantic similarity for tool selection is a, is a good idea. Definitely.

**[1:35:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5752s)** What about the data querying?

**[1:35:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5752s)** What do you mean by data querying, though?

**[1:35:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5753s)** Um, as well as the language. If, if you plug in, um, some tables as, as one of your tools or source of information.

**[1:36:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5765s)** Right. Um, let me make sure I understand. I think the way I would think about it is, so you know how in your, in the notebook, like in the code for all of our tools, right, you have this little tool description,

**[1:36:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5780s)** right? Like retrieve documents, grade them, run web search. I would actually write verbose descriptions for all my tools and then index those descriptions, right? Or embed them. And then I would do-- And I would probably create, like, very, very verbose, high-quality summaries of what the tool actually does, and then do semantic similarity search against those summaries.

**[1:36:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5803s)** I think that could actually-- I haven't done that yet, but I think that could work really well, um, because it's a very tall task to ask an LLM to differentiate between, like, twenty different tools.

**[1:36:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5813s)** Whereas if you could do something like semantic similarity, that would actually probably be very effective.

**[1:36:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5819s)** Yep.

**[1:37:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5821s)** Um, I just wanna go back to the multi-agent kind of problem where, like, it seems like it's, you know, pretty cool to want to orchestrate,

**[1:37:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5831s)** like, you can have, like, an agent provide tools, and one of the tools can call other tools.

**[1:37:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5836s)** Right.

**[1:37:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5836s)** Like, have you done any, like, experiments with that? Like, have you, or know any of the researchers who are doing, like, that problem?

**[1:37:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5845s)** Yeah.

**[1:37:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5848s)** You talked earlier about agents and, like, it might not be a good idea to, like, have tools-

**[1:37:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5851s)** Yeah, yeah. So the question was about, um, multi-agent context when you want to orchestrate a large number of tools, having sub-agents with specializations that manage some small set of tools each, and how do you kind of move between them.

**[1:37:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5867s)** So if you look at our LangGraph repo, we do have a subdirectory. It's under, um- It's under, uh, LangGraph examples multi-agent. We have a few different notebooks that have multi-agent style kind of layouts, which I would encourage you to look at.

**[1:38:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5881s)** I haven't personally done too much work on it. Um, it seems promising, but I haven't played with it. Um,

**[1:38:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5890s)** multi-agent in general-- A-and these all reference papers. You can also look at the papers. But multi-agent in general for production setting feels quite aggressive. Uh, although that said, as far as I understand, I remember looking at the code a while ago, Devin and some of the software agents do use, like, multi-agent style setups.

**[1:38:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5907s)** Um, so maybe have a look at the Devin repo or there's OpenDevin. Uh, have a look at these notebooks. Those could all be useful if you wanna learn more about multi-agent.

**[1:38:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5919s)** Yep.

**[1:38:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5921s)** Um, so, um, I'm wondering, like, and I stepped out for this so-

**[1:38:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5926s)** Yeah, sure

**[1:38:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5926s)** ... I'm gonna ask this. But I'm wondering, like, you've been talking a lot about kind of the variability and unpredictable nature of having the LLM decide which tool to call.

**[1:38:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5937s)** Right.

**[1:38:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5937s)** So given that, I'm wondering how do you think about when it makes sense to wrap RAG inside of an agent versus just making a chain on its own?

**[1:39:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5950s)** That's a classic question. Yeah. So the question was, when do I use a chain versus an agent? So that's very good. So we kind of touched on it a little bit, uh, kinda here.

**[1:39:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5961s)** So I think that the intuition behind why, where and why an agent can make sense is simply that sometimes you want your application control flow to be variable.

**[1:39:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5974s)** And if you want some flexibility within your application, an agent is a nice idea. And so all this self-corrective type stuff we're talking about, the corrective RAG thing, those are all kind of agentic flows where the control flow depends upon the grading of the documents.

**[1:39:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=5989s)** And so, um, you know, historically, people have largely been building chains, and chains are very reliable and they're easy to ship and all that. I think with n- things like LangGraph and of course, I work at LangChain, so I'll speak my book about LangGraph, but I've really used it quite a bit, and I found it to be

**[1:40:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6009s)** reliable. And I-- we are seeing a lot of people starting to deploy with it because you can actually ship and deploy a reliable agent with LangGraph. And so I think a blocker to the ability to kinda ship agents has been reliability.

**[1:40:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6019s)** And I think we're-- I would actually encourage you to play with the notebooks and look at LangGraph because, um, it does allow you to have that kind of reliability, whether it be necessary to, to, to ship something in production.

**[1:40:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6029s)** And we do have customers that have LangGraph in production. Whereas a ReAct agent production is n-not recommended.

**[1:40:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6035s)** But let's imagine my options aren't-

**[1:40:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6038s)** Yeah

**[1:40:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6038s)** ... LangGraph agent or ReAct agent-

**[1:40:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6040s)** Yep

**[1:40:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6040s)** ... but rather just traditional RAG-

**[1:40:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6042s)** Sure

**[1:40:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6042s)** ... versus LangGraph agent.

**[1:40:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6043s)** Hundred percent.

**[1:40:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6044s)** In that case, would it only make sense to go with a LangGraph if I wanted something like do retries or ranking of documents or something like that into it?

**[1:40:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6053s)** So, okay. So I, I think, yeah. So the different-- why would you ever want kind of like an agent, be it LangGraph, ReAct, or otherwise versus not? And I get-- again, I think it goes back to, do you want your application to have any kind of adaptability?

**[1:41:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6066s)** So okay, here's one we can talk about, routing. I have three different vector stores. I wanna be able to route between them. That is kind of a quote-unquote agentic use case because the control flow depends on the question.

**[1:41:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6076s)** So that's one. You might want routing. You may want self-correction. So that's kinda what we talked about here a whole bunch with the corrective RAG stuff. So you want routing, you want self-correction.

**[1:41:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6085s)** Um, I mean, those are two obvious ones in the context of RAG itself. Um, I mean, that's one thing I've often found problem with the RAG systems is, is the routing thing is a real issue.

**[1:41:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6097s)** Like, you want your system to be flexible enough to deal with questions that are out of domain for your vector store, and, uh, you need some, you need some kind of dynamism in your application to handle that.

**[1:41:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6106s)** So looking at the question saying, "Okay, just answer this directly. Don't, don't use the vector store."

**[1:41:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6112s)** So those are, like, the most popular ones, self-correction or routing.

**[1:41:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6116s)** Great. Thank you.

**[1:41:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6117s)** Yeah. Yep.

**[1:41:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6118s)** Uh, I'm wondering if there's anything to be said about building evaluation datasets. Like, question-answer pairs are so domain specific.

**[1:42:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6124s)** Yeah.

**[1:42:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6124s)** I'm wondering if there are, like, general best practices, mental models, like things to think about when sitting down to build an evaluation dataset.

**[1:42:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6131s)** Yeah. Yeah. Okay. So the question was about kind of building eval datasets. Oh, yeah, that's a great question. It's often ver- a very, very challenging part of app development.

**[1:42:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6140s)** Um, so if you're, if you have a RAG application that's domain specific, then oftentimes you have some set of canonical question-answer pairs you care about.

**[1:42:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6148s)** Uh, you know, it's hard to sign-- to find like, you know, very, very general rules for that. Y-I think it depends on your application. Um, I think there's kind of this, this hurdle,

**[1:42:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6159s)** any evaluation is better than no evaluation, so small scale eval sets that you can use and just work are already better than not doing any evaluation. So I mean, for this particular case, I just looked at the document.

**[1:42:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6173s)** Now, maybe, maybe I'll back up and, and answer. So, so one thing I've seen, and I've done this a little bit, is you can use LLM-assisted QA generation. So here's one thing you can do, and I've done this a little bit with LangChain docs.

**[1:43:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6189s)** I can build a prompt that says, "Given this document, produce three high quality question-answer pairs from it," right? And I can just basically load my documents and pass them into that LLM.

**[1:43:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6199s)** I use a high capacity model like Sonnet or 4o and have it generate QA pairs for me and then audit them. That's a nice trick. I've used that.

**[1:43:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6206s)** It actually kinda works. Now, you have to be careful with it. You only would pass it, like, usually one document at a time to keep it really, like, you know, restricted.

**[1:43:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6213s)** Um, and you audit them, but actually that's a nice way to bootstrap your eval sets. That's, like, idea one. And this-- that gets into the whole idea of synthetic datasets.

**[1:43:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6221s)** But if you're building, you know, domain-specific synthetic QA pair datasets, that's a nice trick. So basically use an LLM to help bootstrap. I think that's one idea that can help a lot.

**[1:43:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6229s)** Um- Yeah. And otherwise, I think that basically trying to stand up a small evaluation set, for example, for RAG is, even this case, five questions, but you can already see I can get some nice insights.

**[1:44:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6243s)** It's very simple to set these up. I have my little experiments all over here, and again, it's only five questions, but it gives me some immediate insights about the reliability of ReAct versus, versus LangGraph agent.

**[1:44:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6255s)** So keep it small, potentially use synthetic data, start with something, and then, like, kind of build it out over time. Now, a whole other thing here is we didn't talk about this too much, but if you have an app in production, then the way this whole thing kind of comes together is

**[1:44:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6271s)** you can actually have different types of evaluators that run on your app online. We call those online evaluators, okay? So this is with our internal app, and this gets back to the question I think he mentioned of you can have a bunch of evaluators for RAG that don't require a reference.

**[1:44:45](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6285s)** So like, um, oh, I don't show it here, but, but basically I can look at, like, document retrieval quality. I can look at my answer relevance or hallucinations. I can run that online.

**[1:44:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6294s)** I can flag cases where things did not work well, and I can actually roll those back into my eval set. So if I do that, uh, then I actually have this self-perpetuating loop like Karpathy talked about with the data flywheel, where actually I'm running my app in production, I'm collecting cases of bad behavior that I'm tagging with,

**[1:45:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6314s)** like, online evaluation, and I'm rolling those back into my offline eval set. So what you do there is look at the case that the app is doing poorly in production, audit them, correct them, so build, like, a canonical question-answer pair from that and put that back into your test set, and that's a good way to build, bootstrap

**[1:45:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6330s)** and build it up. So I'd start cold start, synthetic data, small scale examples, online evaluation or some system to check online where it's failing, loop those back in and build it up that way.

**[1:45:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6341s)** That's like your data flywheel. Yeah. And actually, I even had a slide on this in one of my older talks. I used to work in self-driving for many years, and I actually was a big fan of Karpathy's stuff at Tesla, and actually I've had his, his thing here of this is like the, the data engine thing of

**[1:45:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6357s)** like, you know, you ship your model, you do some kind of online evaluation. Where is it failing? Capture those failures, curate them, put them back in your test set, run that as a loop.

**[1:46:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6366s)** That's like-- He called it Operation Vacation 'cause you can go on vacation and the model keeps getting better. And this was more in the context of like training models 'cause basically all those, those failed examples, once they're labeled, they become part of your, your training set.

**[1:46:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6379s)** But the same thing applies here with LLM apps.

**[1:46:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6385s)** Cool. Yeah.

**[1:46:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6387s)** Yeah. So, uh, I, I just wanted to ask, uh, you, you just mentioned text-to-SQL, uh, generation, right?

**[1:46:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6394s)** Oh, yeah.

**[1:46:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6395s)** It creates the tables and everything. So, uh, I, I just had a question where like, for example, all that, uh, all that happens and we send tables schema, and it generates its SQL query, and then we run it on, uh, the database. [clears throat]

**[1:46:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6410s)** And if the result set is too, too large or something, so, uh, we cannot send it for another LLM to generate a user-friendly way or something, like user-friendly answer or something like...

**[1:47:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6421s)** How do we handle that? Like what you suggest on, like, the query, uh, result set is so big that we cannot fit it into the context. And we gen-- A-and I want to generate a user-friendly answer for that.

**[1:47:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6434s)** Yeah. So-

**[1:47:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6434s)** With the data. [clears throat]

**[1:47:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6436s)** Yeah, the question was on text-to-SQL. Um, we actually have a pretty nice text-to-SQL agent, uh, example here. Um, so it's in LangGraph examples. Um, I think it's in... Is it SQL?

**[1:47:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6451s)** Uh, where is it? Um, I'll find it here. Uh,

**[1:47:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6461s)** where is it? Um, uh, tutorials. Oh yeah, it's in tutorials. Um, so SQL agent here. Um, I think a lot's in the prompting. So basically in this particular case, I believe Ankush from our team set this up.

**[1:48:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6481s)** Um, you prompt your-- You can do a couple things. So you can prompt your SQL agent to, um... Where is it? It's somewhere where he tells it to... Yeah, it's based on all these instructions.

**[1:48:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6496s)** Um, be very careful about, uh... Let me just find the... But ba- in short, you basically instruct the SQL agent when it's writing its query to, um, ensure not to extract an excessive amount of context, and I can't remember exactly where it does that.

**[1:48:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6516s)** Uh, okay. Yeah, it's right here. Um, limit your-- Always use a limit statement on your query to restrict it to like whatever it is, five results, and that's the hard-coded thing here.

**[1:48:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6528s)** And then also in your SQL agent, you can incorporate a query check node, um, to actually look at the query before you execute it to sanity check for things like this.

**[1:48:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6538s)** So basically I would have a look at the, um, LangGraph examples tutorial SQL agent notebook to have... I've, I've actually, uh, I ran this and evaluated it, and I found it did work pretty well.

**[1:49:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6551s)** So that's one thing that I would look at.

**[1:49:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6555s)** Uh, yeah. One more question on text-to-SQL. So a lot of times, like with text-to-SQL, um, they do well on like group by kind of queries. But how do you handle like filtering questions like where clause like when you have a high cardinality column?

**[1:49:32](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6572s)** Like, like I have a question, right? Like if it's converted to SQL query and it needs to use a where, where clause in SQL, where is actually translates to like any column value, like any value from the column, right?

**[1:49:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6583s)** Like especially if you have some table with very high cardinality, like maybe five hundred values like that. Like how do you handle that? Like that's what I-

**[1:49:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6591s)** Hmm Yeah. So the question was related to, like, how do you handle high cardinality columns? And I guess that is related to restricting the output size. Um, I mean, I'm actually not really a SQL expert, so I'm probably not the right person to ask about very gory details of text-to-SQL.

**[1:50:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6611s)** Um, but in general, I would kind of consider can you prompt the LLM effectively? Like, okay, two different things. One, the general ideas here were basically upfront prompting of your LLM, uh, to kind of follow some general kind of query formulation criteria.

**[1:50:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6630s)** And then two, an actual query check explicitly to review and confirm it doesn't have some of the issues like ex-extracting excessive context. But for anything more detailed than that, um, I'm probably not the person for those insights.

**[1:50:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6646s)** But there might be a specific text-to-SQL deep dive at some other point in this conference, and you should definitely seek that out. But I haven't done that much with text-to-SQL.

**[1:50:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6657s)** Yeah.

**[1:50:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6658s)** Um, you've seen quite a lot of, you know, question answer RAG patterns, but one thing I'm quite interested in is more long-form document generation, so, you know, writing a report or something like that.

**[1:51:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6667s)** Yeah.

**[1:51:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6667s)** Um, have you seen any interesting patterns or, like, what you think about some smart different solutions, whether it be LangGraph or other types of things to achieve that type of output?

**[1:51:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6676s)** Yeah. Okay. So the question was related to kind of document generation. Uh, that is a really good theme. So we actually have kind of-- There was an interesting paper.

**[1:51:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6687s)** I did this a while ago. I need to find it. Um, where is it? So we have a notebook. If you look in LangGraph examples, um, STORM. So this was actually for wiki article generation.

**[1:51:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6701s)** Um, here's kind of the diagram for it. We actually have a video on this too. Um, I'm actually trying to refresh myself. I did this, like, three or four months ago.

**[1:51:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6709s)** Um, but it was basically a multi-agent style setup in LangGraph, uh, where if I recall correctly-- I'm just looking at the flow here myself. But basically, what it did was you give it a topic, and it'll kind of do initially this kind of, like, generation of related topics, um, and actually uses the multi-agent thing of, like, editors

**[1:52:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6731s)** and per-- and, um, experts. The experts go and do, like, web research. Don't worry too much about the details. So the point is it was an interesting paper in flow for wiki article generation using LangGraph in a multi-step process.

**[1:52:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6744s)** And actually, the wikis are, like, pretty good. I think at the bottom of the notebook, I have an example wiki, so you can see all the code here. Uh, that's the graph.

**[1:52:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6754s)** Yeah, and then here's the final wiki that you get out from this, this type of thing. So it's pretty good. Um, have a look at that notebook. Um, I think, yeah, Jason Liu also had a post on this recently, this idea of, like, report generation's a theme that, like, we're gonna see more and more of.

**[1:52:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6770s)** This was a-- this was one idea that was pretty sophisticated, though. You can probably simplify it a lot. I've done a lot of work just on, like, a simple kind of distillation prompt, like perform RAG and then have some generation prompt give a bunch of instructions for how I want the output to be formatted.

**[1:53:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6786s)** That also is really effective. Yeah.

**[1:53:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6790s)** Um, just for the user-facing chat interface, what is a suggested way to implement a clarification tactic also in the interface? Because during the reasoning process stage, you might, you know, or I might get to know, like, uh, whatever RAG information that you provided, like say node three or node four, you might understand that there is some information

**[1:53:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6811s)** that is very specific to the domain and that we do not have. Uh, what is a way to implement a pass back to the reviewers so that they can provide information that may be used subsequently?

**[1:53:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6822s)** Yeah. So the idea-- The question was related to user feedback. Uh, that's a really good one. So we do have-- I think I mentioned previously, if you look at LangGraph, um, where is it?

**[1:53:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6834s)** We-- I believe we have some user feedback examples. Um, Thursday, we're definitely gonna be announcing something that has a lot of support for user feedback, and I would encourage you to keep an eye out for that.

**[1:54:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6847s)** So Harrison's gonna launch that here on Thursday. Um,

**[1:54:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6852s)** I will look for-- I know we have some user feedback examples in LangGraph, but I will need to find them. Let me see. We probably...

**[1:54:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6866s)** Let's check Lang. We probably tweeted about it at some point. I haven't actually done anything with user feedback, though. Let's see.

**[1:54:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6876s)** Uh, yeah. Hmm. Yeah, maybe I'll-- I might have to get back to you on that. I thought we had some nice examples with LangGraph.

**[1:55:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6903s)** Hmm. Yeah, I'll have to get back to you on that one.

**[1:55:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6910s)** Hmm. Feedback. Customer support might be in here.

**[1:55:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6931s)** Hmm. Let's try something else. Look at LangGraph docs.

**[1:55:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6952s)** Uh Hmm. I'd poke around the LangGraph docs.

**[1:56:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6968s)** The-- We have a bunch of tutorials in the docs here. Um, just Google LangGraph documentation. Um, I'm just poking around here for user feedback.

**[1:56:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6980s)** Uh, ah, here we go. Look at this. So LangGraph how-tos human-in-the-loop. I would have a look at that. I have not played with that myself, but yeah. [background noise]

**[1:56:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=6994s)** Apart from, uh, you asking for user feedback, what would be a good way to judge whether there is missing information and then ask for the user feedback? Basically, looking at the information that is there and looking at what the user had asked you.

**[1:56:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7009s)** So basically trying to judge whether we have all the information that is required to answer the question, else put the human in the loop and-

**[1:56:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7017s)** Yeah, yeah, yeah. Okay. Right. So for like, um, mid to longer term problem-solving tasks, how do you incorporate user feedback to ask for more information? So, um, I would have a look at this documentation 'cause I would imagine it will, uh, cover examples along those lines.

**[1:57:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7036s)** I haven't personally done that. Um, I also believe that

**[1:57:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7044s)** I would have a look at the customer support bot, um, because that's an example of, of a kind of multi-turn interaction between a user and a support agent. Um, so I would look at the customer support bot, which Will and my team did, as well as the documentation on human-in-the-loop.

**[1:57:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7062s)** So those are two things I would check out there. Um.

**[1:57:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7072s)** Nice. Yep.

**[1:57:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7078s)** Is there any research into model architectures for training models for agentic reasoning, optimized

**[1:58:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7086s)** for agentic reasoning?

**[1:58:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7086s)** For agentic reasoning?

**[1:58:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7095s)** Yeah.

**[1:58:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7095s)** Um, yeah. So that's, that's kind of an interesting question. So the q- the question was related to training models specifically for agentic reasoning. Um, if anyone-- So I mean, there's a lot of,

**[1:58:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7107s)** there's a lot of work on prompting approaches for different types of reasoning, for sure. Um,

**[1:58:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7114s)** I'm a little bit less familiar with like efforts to fine-tune a model specifically for particular like agentic architecture or use case, but you could imagine it. Um, most of the work that I've encountered, though, is just using generalist, like high-capacity generalist models with tool calling and specific prompting techniques.

**[1:58:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7133s)** So re- like, ReAct is kind of a particular orchestration flow and prompting technique rather than, you know, and you can interchange the LLM accordingly. I think the main thing typically or historically for, for agents has been the ability to perform high quality and accurate tool calling because agents, that's one of the central components of agents.

**[1:59:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7158s)** And so, um, that's kind of been the gating thing, and I think model providers have been focused a lot on just high-quality tool calling, which helps kind of like all agent architectures.

**[1:59:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7167s)** So I haven't seen as much on like fine-tuning for one particular architecture. I think it's like high-capacity generalist models with tool calling and then prompting. So it's more like in-context learning.

**[1:59:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7177s)** That's kinda the, the trend I've seen at least.

**[1:59:42](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7182s)** Yeah.

**[1:59:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7183s)** Um, can you talk a little bit more about, uh, LangGraph checkpoint? 'Cause I just saw that in the notebook.

**[1:59:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7192s)** And, uh, am I right in saying that it's more about sort of production-friendly feature and then sort of saving the state?

**[2:00:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7200s)** Yeah.

**[2:00:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7200s)** How much else does this do you think? Can you just talk a little bit?

**[2:00:05](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7205s)** Yeah. So the checkpointing stuff, actually, this Thursday, that's gonna be a lot more relevant because we're launching some stuff to support, uh, deployments for LangGraph. In which case, you, you can do a d-- bunch of different things, but you can have a single state that persists across many different sessions.

**[2:00:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7222s)** You can also have checkpoints, or you can return to state and revisit an agent from a particular point. Um, don't worry about that too much for now. I think there'll be a lot more documentation and n- and kind of context for that on Thursday when the stuff for deployment comes in.

**[2:00:39](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7239s)** But it's good to be somewhat aware of. I would poke around the documentation, uh, for a little bit more on checkpointing, but it really becomes relevant on the stuff we're announcing on Thursday.

**[2:00:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7249s)** Um, so I would have a look then.

**[2:00:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7253s)** Uh, let's see if there's-- if we've updated our docs.

**[2:00:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7258s)** Yeah. Yeah. So there are s-- there is some documentation on it now, but it'll become a lot more interesting and relevant come Thursday when we have a lot more support for deployment.

**[2:01:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7269s)** Yep.

**[2:01:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7271s)** Um, how do you suggest we, we deal with the issue when the agent, uh, is not, is not able to, um, to call the right tool or makes small mistakes in, uh-

**[2:01:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7282s)** Yeah

**[2:01:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7282s)** ... choosing the tool? For instance, instead of YouTube video download, it says YouTube video upload.

**[2:01:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7288s)** Yeah.

**[2:01:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7288s)** Do you stop the process or do you try to-

**[2:01:31](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7291s)** Okay. Yeah. So that, that's a, that's a really good question. And so

**[2:01:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7298s)** the way it works with the existing, um-- So it depends on the architecture. So using the ReAct architecture, let's see if I can find an example of it. Um, so here's with ReAct agent.

**[2:01:51](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7311s)** Uh, let's look at one of the traces. Let's see if I have an example. So basically, the tool call itself will return like an error, and the LLM then is expected to self-correct from that error.

**[2:02:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7324s)** It has to kinda self-correct. So that, that's kind of one approach That at least we do with the ReAct agent. Um, so actually you can see it in the notebook, um, if you go to--

**[2:02:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7342s)** And if I can find some traces that have that example, I will pull them up. Um, but,

**[2:02:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7349s)** uh, I think it's in utilities somewhere. Yeah, so basically this tool node with fallbacks. Basically what happens is in this tool error, so this, if there's an error in the tool call itself, it'll return that error, and usually the agent will then, or the LLM assistant will look at that and, like, self-correct its tool call.

**[2:02:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7370s)** So that's, that's typically how it's done. And this actually is reasonably effective. But again, you know, the nice thing about the, the other implementation, the custom agent I called in the notebook, is you don't rely on tool calling in this way, and so you can get around this type of issue.

**[2:03:09](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7389s)** Um, but basically catching the errors in the tool call itself with this code is, is what's currently done. Let's see if I can actually find an example. Um,

**[2:03:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7400s)** yeah. I may have to-- I can look for one where it gets the answer wrong. Yeah, let's see. This one. Let's see if we can find a tool call failure.

**[2:03:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7409s)** Um, so here's the trace. Um, let's see.

**[2:03:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7416s)** Uh, okay. This didn't have a tool call error. Yeah. So basically you-- what you'll see in the message history is they'll-- like the tool itself will return this error message, and then the LLM will say, "Oh, okay, I need to re-retry," and then it'll retry and hopefully get it right.

**[2:03:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7432s)** Yeah. Yep.

**[2:03:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7434s)** So follow-up to that question is I use, uh, Python, Pydantic, and, uh, Jason Liu's Instructor-

**[2:03:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7439s)** Oh, yeah

**[2:04:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7440s)** ... uh, which is great for that exact problem right there.

**[2:04:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7442s)** Yep.

**[2:04:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7442s)** It does like the instant revalidation of like the output, especially for those simple little errors.

**[2:04:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7447s)** Yes.

**[2:04:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7447s)** Um, I'm wondering, well, first of all, that probably works, but does, um, LangChain, I haven't used it much, like could you use it with Instructor and Pydantic in a similar way?

**[2:04:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7456s)** Okay. So this is a very good point. So yeah, I'm a big fan of Instructor. Um, I haven't used it as much, but what you're saying is, is one particular type of tool call.

**[2:04:27](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7467s)** So basically that pertains, I believe, more to structured outputs, which is indeed a kind of tool call. And wh- when you're using something like a Pydantic schema, you're right, it's very easy to check and like correct errors.

**[2:04:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7478s)** So I've found catching errors like with schema validation, like using Instructor is, is really good and we have some other things you can use within LangChain to do the same thing.

**[2:04:49](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7489s)** So, so that's one type of error that's actually particularly easy to kind of detect and correct. What we show in this notebook here, and the code I showed is more for any general tool.

**[2:05:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7501s)** So, um, so this code here will operate on any tool you call regardless. So it doesn't have to do with structured outputs or anything. And so it's just a more general, uh, check for tool call errors.

**[2:05:16](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7516s)** Now, in terms of Instructor with LangChain, now maybe I'll just back up a little bit. So LangGraph does not require LangChain at all. So that's kind of point one, and neither does LangSmith.

**[2:05:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7528s)** So actually, everything we're doing here does not need to use LangChain. So actually,

**[2:05:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7536s)** that could be a pretty interesting thing to try for like kind of the choose your own adventure thing. But basically in the custom agent part, um, I use with structured outputs to do the grading.

**[2:05:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7550s)** So if you go to, um, yeah, if you look at the, um,

**[2:05:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7556s)** the retrieval grader here, so this is using LLM with structured output and here's my grade schema. Try that one in Instructor. That should work great. You don't need LangChain at all for this.

**[2:06:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7566s)** Um, and that'll fit right into LangGraph. So actually, I think it'd be great to use Instructor with LangGraph for this particular use case. And I do agree that Lang-- that Instructor is really nice for those kind of like schema validation error correction.

**[2:06:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7580s)** I th-

**[2:06:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7580s)** Plug and play.

**[2:06:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7582s)** Plug and play. That, that-- I'm gonna make a note of that. That's a really good kind of choose your own adventure case. Um, where should I put that?

**[2:06:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7593s)** Uh, try Instructor with LangGraph for grading. Yeah, I like that a lot. [keyboard clacking]

**[2:06:43](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7603s)** Yep. Yep.

**[2:06:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7608s)** Um, kind of more of a meta question, just, uh, it really aligns with what you guys are trying to tackle. Um, what's the-- what are the path forward, uh, to continue to make this technology better?

**[2:06:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7619s)** And specifically, where is the non-- uh, where is the RAG pipeline failing right now? Like, what are we still not good at? And you guys have been close to do so, like down and long term.

**[2:07:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7630s)** Yeah. So question was related to just RAG in general, and where is RAG?

**[2:07:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7635s)** Like, uh, RAG agents.

**[2:07:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7637s)** RAG agents. Yeah, sure. Well, to be honest, a lot of the problems with RAG, I think about our own internal application ChatLangChain.

**[2:07:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7648s)** A lot of the problems with RAG actually are retrieval problems. Retrieval is just hard. I'll give a good example. Like LangChain, we have, um, I'm trying to remember, five million tokens of context across all our docs, something like that.

**[2:07:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7664s)** We have all sorts of d-- We have a very long tail of integration docs. You want very high quality coverage and questions across all of that. There's a lot in how you index all that stuff to ensure that you

**[2:07:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7675s)** boost retrievals from more canonical how-to guides that are much better documented, but still having coverage over long tail content for like, you know, long tail questions. For example, if you're using raw semantic similarity search You could have relevance to, you know, say, your how-to guide, which is really well-developed, and three random long-tail documents that are not well-developed,

**[2:08:18](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7698s)** and they'll all get returned. And so how do you overlay different systems, it could be re-ranking, uh, to basically promote content, uh, that you believe to be more accurate or better based on some criteria?

**[2:08:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7713s)** So that is all to say, I think with RAG, the challenge is actually just domain-specific retrieval for your application. That's just a hard problem, and there's been a lot of work on this.

**[2:08:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7721s)** It's been around for a long time. I think that's really the limiter. And actually, there's kind of no, no silver bullet. Like in our case, we're having, having to look at the structure of our documents very carefully, design our retrieval strategy based on that doc structure.

**[2:08:56](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7736s)** Like in particular, we're thinking about applying certain re-- um, post-retrieval ranking to docs of certain types based upon their importance. We're thinking about retrieving a large, like a large initial number of docs and then boiling them down with, with kind of re-ranking based upon importance.

**[2:09:13](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7753s)** So I still think retrieval is very hard. It's very domain-specific. It depends on the structure of your documentation, and there's kind of no free lunch. And I think the things that are good about RAG is context windows are getting much larger for LLMs.

**[2:09:25](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7765s)** And so back to that point I was making before, I think we're seeing, and we're considering this ourselves,

**[2:09:33](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7773s)** less worry about the exact right chunk size. You can think more about chunking in, you know, different ways, um, and then passing full documents to your final model. So I think that part of it's really good.

**[2:09:46](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7786s)** Um, but still, even like, even in this particular case, you probably still need some, uh, re-ranking to promote the most important documents. Um, so I think retrieval is still quite hard.

**[2:10:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7803s)** In particular, um, like even looking at the LangChain docs, in particular, the overlay of document importance on top of raw semantic similarity search, right? Take a case of like I have a question, semantically it's similar to ten different documents.

**[2:10:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7822s)** Those documents, they'll vary widely in their quality and their relevant, like, uh, more like higher level relevance. Like maybe that passage is related, but like it might be a general question about how to build an agent, and then some random integration doc talks about building an agent for integration X.

**[2:10:38](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7838s)** And I wanna make sure that the more canonical, well-developed agent, you know, overview doc gets promoted and passed back in the end answer, stuff like that. Sorry, it's a long answer, but basically RAG is...

**[2:10:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7850s)** It's hard. I mean, I think retrieval is really the hard part.

**[2:10:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7854s)** The generation part is getting better and better as long contexts grow.

**[2:10:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7858s)** Uh, yep.

**[2:11:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7860s)** Lance, so, um, this re-ranking approach for your documents.

**[2:11:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7864s)** Yeah.

**[2:11:04](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7864s)** Um, what's, what's the metadata? Do you have a relevancy to a particular topic as well as numerical ranking?

**[2:11:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7871s)** Yeah. Okay, that's a great question. So the question was, when we talk about this re-ranking, how do you assign this relevance to your documents of what is that? So I'll just give you what we've been thinking about.

**[2:11:23](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7883s)** Uh, I actually think it is, for us, going to be a hand-tuned kind of relevance score based upon our doc structure. So if you look at the LangChain docs, like, um,

**[2:11:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7897s)** go to LangChain, uh, documents. Um, yeah, so LangChain documentation. We have these sections up here, tutorials, how-to guides, conceptual guides, which are like really well-developed, more recent, well-curated.

**[2:11:54](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7914s)** These, you can imagine, have some kind of relevance or importance ranking of one or highest. So these are documents that contain very high quality, well-curated answers that we wanna promote and serve to users in the generation phase.

**[2:12:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7926s)** However, let's say someone asks a question about one particular integration, right? If you go to Integrations, we have all these pages, right? Components, go to Retrievers, look at the, you know, Zep Cloud retriever.

**[2:12:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7939s)** This is some stuff related to Zep Cloud specifically. If someone asks about Zep Cloud, you do wanna be able to retrieve that doc, right? And so, um, some ability to differentiate between questions that need, you know, general answers, in which case you would promote your more canonical how-to guides, conceptual docs, versus questions that require retrieval from very

**[2:12:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7960s)** specific integration docs, in which case you would still promote this information. That's kind of the crux of it. And I think we'll probably use kind of manual or heuristic scoring to up, up weight or up rank, um, our core like how-to guides and conceptual guides, um, over longer tail integration docs.

**[2:13:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7980s)** And we might have a router that will indicate whether the question is general or specific. So those are the two things that I'd probably do. So routing on the question side, and then some kind of heuristic, uh, relevance or importance grading or quality grading on the document side.

**[2:13:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=7997s)** And that can be packed in the metadata that you pack along with your, your index chunks.

**[2:13:23](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8003s)** Yep. Uh, maybe not. Yeah. Oh, yeah.

**[2:13:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8010s)** So, uh, so let's say, uh, a typical RAG application where there's a question and answer pair, but we kind of maintain the multi-turn. Like, for example, we maintain the conversation history of the user to kind of create a conversation.

**[2:13:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8021s)** So the problem is, like, let's say, for example, a question is asked, and then the, the retrieved chunks are like, let's say, five-

**[2:13:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8028s)** Right

**[2:13:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8028s)** ... right? And then a subsequent question is asked. So let's say, uh, no, but it's related to the first question. But still, somehow in the first node, you transform the query, and then the retrieved chunks are still the same.

**[2:14:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8040s)** So like, I would just get an answer which is like more of the first answer. So like, how do you, uh... My question is like, how do you make sure that, let's say- He wanted to deep dive into the document, like, uh, into the more context.

**[2:14:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8057s)** How do you make that happen in like different-

**[2:14:20](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8060s)** Yeah. So the question I guess was like in a multi-turn RAG context, let's say you have a case where, um, a user asks like an initial question

**[2:14:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8070s)** and you retrieve some documents, you produce an answer, and they ask a follow-up that says, "Give me more information about this." Now, do you wanna re-retrieve or do you want to re-reference those same docs?

**[2:14:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8084s)** No. So, uh, what happened in my case is like-

**[2:14:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8087s)** Yeah

**[2:14:47](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8087s)** ... I kind of, I try to rewrite that question.

**[2:14:50](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8090s)** Okay. You do a rewriting. So you rewrite the question, okay.

**[2:14:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8093s)** And then go search the documents. So most often the document would be the same as the first-

**[2:14:58](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8098s)** The same as before.

**[2:14:59](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8099s)** Yeah.

**[2:15:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8100s)** Okay.

**[2:15:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8100s)** So the answers would be like mostly the same.

**[2:15:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8103s)** Okay. Okay, interesting. So the problem there is more of a retrieval problem. You're doing a rewrite. You're still retrieving the same set of documents, though. Now, what do you want to have happen?

**[2:15:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8115s)** You want to-- Do you actually want to retrieve different documents, or do you want to-

**[2:15:23](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8123s)** It's kind of like deep dive. Like for example-

**[2:15:26](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8126s)** Yeah. But that's the question. What do you mean by deep dive?

**[2:15:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8129s)** So, uh-

**[2:15:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8129s)** Like, you're retrieving, let's say it's a chapter of a book. You're retrieving only the first page and you wanna retrieve the whole chapter.

**[2:15:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8136s)** Yeah.

**[2:15:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8137s)** Okay.

**[2:15:37](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8137s)** It is, it gives you the next chapter.

**[2:15:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8140s)** Okay. Then I think actually a question rewrite would probably not sufficient. What I would think about more is for that second pass,

**[2:15:48](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8148s)** um, you could actually do something like metadata filtering on your chunks. If you have your data or your documents partitioned by like chapters or s- or some sections, I would just do a bulk retrieval of the whole section or something like that.

**[2:16:03](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8163s)** So it's more like a trick on the f- on the retrieval side rather than a w- rewrite of the query. 'Cause I hear, I see what you're saying. You rewrite the query, you might get the same docs back.

**[2:16:12](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8172s)** If you wanna guarantee that you actually get like a deeper dive in your docs, then maybe it's something in your retriever itself. You could increase K, so retrieve more docs.

**[2:16:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8179s)** You could use metadata filtering to, like, ensure you get all the docs in a given chapter. So I think it's more a retrieval thing.

**[2:16:28](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8188s)** But that's kind of an interesting point though, yeah.

**[2:16:36](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8196s)** Cool. Well, I know it's been two and a half hours almost. So there we go. It was good. Um-

**[2:16:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8204s)** Bye.

**[2:16:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8204s)** Yeah, yeah. Yeah. I'm, I'm, I'm hanging out for another, till noon, so. Okay. So I did the, um, local tutorial. Oh, cool. And, um, it's working fine. I was just wondering about the sports questions.

**[2:16:57](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8217s)** Is that like control group questions? Yeah, yeah. Okay, okay. This is good. So, um, see, the question was he's doing the, the local, the local, um, agent tutorial, and the question's on the eval set.

**[2:17:11](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8231s)** So actually, that's a fun one. Modify them any way you want. The key point was I wanted some questions that are definitely outside the vector store. So I asked something about like two things about sports 'cause I know it's not in my vector store about agents.

**[2:17:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8244s)** So I think I indexed three blog posts about like agents and prompting and adversarial examples. I just wanted some orthogonal questions that'll force web search. So that's the only thing there.

**[2:17:34](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8254s)** But you actually play with those, and you can modify them and all that. Um, yeah. But that's cool. It's work-- Are, are you using Llama 3? Yeah. Cool. Yeah.

**[2:17:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8264s)** I was doing the 70B. Oh, you've, you're, you have a laptop big enough for 70B. That's- Not really. Okay, okay. You're at the edge of- There's been one that it's taking like a minute.

**[2:17:53](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8273s)** Okay, okay. But then I switched to the, um, the 8B. Yeah, 8B, 8B's- Much faster. Yeah, exactly.

**[2:18:00](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8280s)** I mean, it's actually kinda nice you can even run the 70B, to be honest. I'm not sure I can even run it, but yeah, that's cool.

**[2:18:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8288s)** Uh, nice. Let's see. Yeah. Well, I can just hang out and, um... Oh, yeah.

**[2:18:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8301s)** I have a question.

**[2:18:21](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8301s)** Sure.

**[2:18:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8302s)** Um, what would be the best way to incorporate follow-up questions? Uh, is it prompting or...

**[2:18:30](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8310s)** Yeah. Well, if you have a chat application, so the question was related to how do you incorporate multi-turn.

**[2:18:41](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8321s)** So if you look at the ReAct agent, it uses a chat history as its state. In that case, follow-up questions will be captured just in the message history as part of chat.

**[2:18:55](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8335s)** The, I think the current layout of the custom LangGraph agent, though, is a little bit more single sh- single turn, so it'd be kinda question answer. Um,

**[2:19:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8346s)** that's... Oh, yeah.

**[2:19:08](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8348s)** I, I meant like that the agent actually has to come back with a question to-

**[2:19:14](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8354s)** Oh, okay

**[2:19:15](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8355s)** ... about details which were-

**[2:19:17](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8357s)** Okay, got it. So the... Okay, got it. So the question was how do you modify the agent so that it, it will actually return, like if it needs more clarification from the user?

**[2:19:29](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8369s)** Um, yeah. These particular agent examples, uh, don't do that. Um, but again, I think

**[2:19:40](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8380s)** that's what may be a good takeaway for me. I should add that to these tutorials, um, incorporate a simple example of multi-turn. Um,

**[2:19:52](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8392s)** I will, I will do that and, uh, get my contact and I will send that to you. Um-

**[2:20:01](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8401s)** For now, I-

**[2:20:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8402s)** Yes

**[2:20:02](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8402s)** ... I have like a simple eval, uh, or fo- follow-up questions.

**[2:20:06](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8406s)** Yes.

**[2:20:07](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8407s)** I think that should be a bit smarter than-

**[2:20:10](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8410s)** Yes, exactly. So you, you want... So I mentioned previously, if you look at LangGraph, um...

**[2:20:19](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8419s)** Let me find it. It's, it's one of our notebooks.

**[2:20:24](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8424s)** Um, the customer support agent, uh, this, so LangGraph examples customer support is an example of an agent that has like multi-turn dialogue, but it's complicated. So I'd like to maybe augment these tutorials with a simpler example.

**[2:20:44](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8444s)** Um, I will... Yeah, I will, I'll follow up on that if you give me, give me contact info, and I'll, I'll send you something. [sighs]

**[2:21:22](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8482s)** Cool. Well, I'll just, I'll sit up here. Anyone can just come and grab me. Uh, thanks for everything. Hopefully, the cookbooks are working. Um, yeah, it was good. [audience applauding] Made it two and a half hours, so.

**[2:21:35](https://www.youtube.com/watch?v=ib-wTAvCZqg&t=8495s)** Good. Thanks. [outro music]
