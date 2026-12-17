---
title: "Breaking the Chain: Agent Continuations for Resumable AI Workflows - Greg Benson"
video_id: "ZB7l4uxW3Yo"
url: "https://www.youtube.com/watch?v=ZB7l4uxW3Yo"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "27:02"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3797
---

# Breaking the Chain: Agent Continuations for Resumable AI Workflows - Greg Benson

[Watch on YouTube](https://www.youtube.com/watch?v=ZB7l4uxW3Yo) · uploaded 2025-06-03 · 27:02 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ZB7l4uxW3Yo-breaking-chain-agent-continuations-resumable-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=0s)** So you've built some agents, and they're working. Actually, they may be working really well, doing amazing things. And now you want to put these agents into a production setting.

**[00:10](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=10s)** What are the other things you have to worry about? For example, do your agents need some form of human approval during their processing steps? Will your agents be running for long periods of time in the presence of failure?

**[00:21](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=21s)** How do you address these issues? Today, we're going to be learning about a new mechanism that addresses both these issues, and I'm really excited to talk about it. So let's get started. [upbeat music]

**[00:36](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=36s)** Hi, I'm Greg Benson. I'm a professor of computer science at the University of San Francisco, and I'm chief scientist at SnapLogic. And today, I'm excited to talk about a new mechanism that we've developed at SnapLogic called Agent Continuations.

**[00:50](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=50s)** Agent Continuations allow you to capture the full state of complex agents that can be used both to do arbitrary human-in-the-loop processing and also be the basis for reliable agent continuation through taking snapshots.

**[01:07](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=67s)** This work came out of the Agent Creator research group at SnapLogic. First, let's talk about the general challenges that we face with agents today. First of all, there's a lot of concern about where the human sits relative to agent processing.

**[01:22](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=82s)** That is, for people to get comfortable with agent automation, key aspects of agent execution require some amount of human oversight. And so there's been lots of work and lots of techniques for including human-in-the-loop.

**[01:40](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=100s)** I'm not going to go over all of those, but essentially, the agent will get to a point where there's a designated tool or task that might be a high-value, high-risk task, like transferring a lot of money or deleting an account.

**[01:57](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=117s)** And we need a way to ensure that when the agent gets to that point, that in some manner it gets to the human, the human can provide the final determ-determination or decision.

**[02:10](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=130s)** Another problem with agents is that many of them will be long-running. Um, there's lots of steps in agentic processing, and the longer that any process runs, the greater chance that there may be a failure.

**[02:24](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=144s)** And we'd like some way to not lose all the work that an agent has done and be able to potentially, uh, checkpoint our agent state to be able to resume from a point that is not the beginning.

**[02:39](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=159s)** And finally, uh, increasingly, agents are going to be operating in a distributed environment and not just on your desktop, for example. And so what are the considerations for running agents in a scalable distributed environment?

**[02:53](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=173s)** Let's talk about basic agent execution just so we can level set for the rest of the talk today.

**[03:01](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=181s)** An agent is essentially a loop that involves calls to an LLM that specify potential tools for that LLM to use, and if the LLM determines that it needs to use those tools, it will come back to the agent loop, which will then call the tools on behalf of the LLM request and collect the tool results and send

**[03:20](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=200s)** them back to the LLM. And it does this in a progressive loop, LLM, tool call, LLM, tool call, and so on. Now, it's also possible that a tool can be an agent itself, and that's illustrated in the picture here.

**[03:37](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=217s)** We have a sub-agent. So this is the basic agent processing setup, pretty standard across agent frameworks today. Clearly, there's a lot more going on. There's a lot of interaction, and this gives us a detailed view of the interactions I just mentioned.

**[03:50](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=230s)** The mo-main point of this is to, to indicate that even simple agents have quite a bit of interaction with the LLM and with the tools. So what are some of the agent execution scenarios that we're concerned with addressing?

**[04:07](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=247s)** I've mentioned tool calls that require human approval. This is a common idiom; that is, uh, a tool call is an access to something in the environment, something that may require, uh, human approval for the access itself, or it may be an action in the environment, like, like a deleting account, transferring money, um, doing something of consequence.

**[04:30](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=270s)** And in those situations, it's desirable to allow the human an opportunity to approve that request. Another situation that can happen, it happens to me all the time with coding assistants, is the landscape of LLMs and the LLM APIs is changing rapidly, and their use is, is dynamic.

**[04:54](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=294s)** And often new models come out, they get used heavily, and you might encounter rate limiting. And there's other reasons you might encounter rate limiting. Uh, but

**[05:06](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=306s)** there are different ways to handle this situation, and we should seek mechanisms in the presence of this. And finally, I mentioned long-running agents, uh, especially agents that have to do very complicated tasks or extensive research to, to multiple systems, either external to your organization or internal to your organization.

**[05:28](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=328s)** Um, the longer that the agent runs, the more susceptible it is to some potential failure, either some sort of network failure or hardware failure. Um, and as these sophisticated agents run longer, we would like a way to not lose all of the work that the agent has done.

**[05:48](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=348s)** So, so we want to also tolerate failures in the presence of long-running agents.

**[05:57](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=357s)** Another thing I want to elaborate on is

**[06:01](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=361s)** The fact that increasingly agents are becoming more sophisticated in the sense that not only will you have, say, a single level agent that has its access to an LLM and its tool calls, but you may have an agent configuration in which you have a main agent or an orchestrator agent, and then several sub-agents.

**[06:23](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=383s)** In fact, those sub-agents could have their own sub-agents. This is... This pattern is, is becoming quite common. So then the question is, in the presence of these more sophisticated multi-level agents, how are we going to deal with those two primary, uh, primary tasks that I mentioned earlier, human approval and state saving in the presence of failure?

**[06:47](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=407s)** The last concept I want to talk about is what I'm calling agent loop persistence. And this is the idea of if you have an agent running, there is this loop.

**[06:57](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=417s)** That code that actually is doing the loop has to run somewhere. It has to be on a physical machine running. It might be in the cloud, it might be in your desktop.

**[07:06](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=426s)** It, it could be in, in many locations. That agent loop is going to be interacting with the user in some manner. Maybe you're doing it from the command line, maybe you have a web app, um, maybe it's interacting through some sort of third-party communication channel like Slack.

**[07:22](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=442s)** Most of the frameworks today to support things like human-in-the-loop require that that agent loop be running continuously, even if it's waiting for something, like waiting for a human response from Slack, it requires, they require this, this agent loop to, to persist.

**[07:45](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=465s)** And this is something that we wanted to address in our agent continuations work. That is, we wanted to develop a mechanism that would re- would allow us to fully shut down the agent loop, or multiple agent loops in some cases, and then restart them at a later point, say, when the human has provided their approval.

**[08:08](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=488s)** So what are agent continuations? So first off, agent continuations are inspired from the programming language theory concept of continuations. This is a long-standing concept in programming languages in which you can, at any point in time during program execution, you can say, "Hey, I want to stop the program execution at this

**[08:33](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=513s)** particular point," and sort of bundle that up so that I could resume or continue the execution from that point going forward at some later time. In effect, what that lets you do is it lets you take a snapshot of the program's execution so far so that later it could be continued.

**[08:57](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=537s)** Um, it's a powerful me- mechanism that doesn't exist in, in all programming languages, um, because it requires fairly sophisticated runtime support.

**[09:08](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=548s)** But this mechanism, this language continuations mechanism, was the inspiration for what we're calling agent continuations, in which we want to do the same thing. We want to be able to say at some point during agent ex-execution, which again might be through multiple tool calls, multiple LLM calls, and maybe even calls to sub-agents and their tool calls and

**[09:31](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=571s)** LLM calls. At any point in time, we want to be able to say, "Let me pause what the agent is doing. Let me be able to save that state, and then return it back, say, to the application layer so it can, for example, process a human approval, or perhaps persist the state of the agent at that moment

**[09:52](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=592s)** in time to be resumed later." So now let's go into the details of agent continuations. First, let's make some observations about why this may even be possible. The way we work with LLMs and agents today is we maintain the messages array.

**[10:09](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=609s)** The messages array is really almost a log of all the interactions that you've had with the agent or with the LLMs. The... And if you, if you look at it, right, it records a history which is actually replayed back to the LLM to make its next inference.

**[10:29](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=629s)** And so in a sense, uh, agent interactions with LLMs are already doing a lot of the bookkeeping to keep track of everything that's been done so far so that that past history can be sent back to the LLM for the next action, say, for the next tool call response or the next decision that the

**[10:54](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=654s)** LLM has made. So one of our, one of the key insights is that we're building on top of this or this messages array, which already is saving quite a bit of the state of the agent.

**[11:07](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=667s)** Now, it's not quite enough, but it's pretty close. Before we get into the details of how agent continuations are implemented, let's look at how you use the prototype framework.

**[11:22](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=682s)** First, I'm gonna show you how to use the framework like other agent frameworks, that is without continuation support, and this should look pretty familiar.

**[11:34](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=694s)** We have tools, and we use a decorator

**[11:38](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=698s)** to indicate that these Python functions are tools. Uh, and then when we go to create the agent, right, we just send the tool list to the agent so the agent knows to use those tools in processing a user request.

**[11:54](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=714s)** Now, one thing I'm not showing you here for brevity is you can also include instructions or a system prompt to the agent. Now, once you've instantiated your agent, then you can make a request and give a user prompt And the agent will go off and do its LLM request and its tool calling, and eventually come back with

**[12:13](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=733s)** a response. Let's look at our continuation extension to this standard approach. There's only a couple of differences. So now let's look at using the framework with continuation support.

**[12:30](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=750s)** And you'll notice there's only a couple of differences. Let me point those out.

**[12:35](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=755s)** First off, now with continuations, we can designate a tool as needing approval. So here we've said that this tool will need approval. In addition, instead of creating an agent from the agent class, we're gonna use the continuation agent class.

**[12:57](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=777s)** And other than that, it's pretty identical to the standard agent usage. Now, in terms of execution, it's a little bit different. The response

**[13:08](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=788s)** may be the complete response of the agent if the agent was able to complete its task. But if the agent for some reason needs to suspend,

**[13:19](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=799s)** then the response will be a continuation object.

**[13:23](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=803s)** This continuagent, uh, continuation object has metadata that can be inspected so that you can understand the reason for suspension. In this example here, we're assuming that because we know we built the agent with the tool call that needed approval, that that continuation object is going to need a human approval response, which could be

**[13:48](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=828s)** true or false, depending on what the human ultimately decides. But let's say in this case that we decide to approve this tool call request. So we update the continuation object appropriately with the positive human approval, and then you can send the continuation back to the agent using the same request method.

**[14:11](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=851s)** And the agent will know, because this is a continuation object, that it needs to resume from the place that it suspended in the first place. That is, in this case, just before the tool call so that we can get the human approval.

**[14:30](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=870s)** Then the agent can continue to completion and get the final response. So let's go into a little more detail about the implementation.

**[14:43](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=883s)** So with continuations, the forward processing of the agent remains the same. You're gonna do LLM calls. The LLMs are going to come back with a tool call request. We'll perform the tool call request as long as they don't necessarily need human approval.

**[15:04](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=904s)** Uh, but if the human approval o- isn't needed, it's standard agent processing.

**[15:10](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=910s)** If we get to a point where we determine that we need to suspend, like for human approval, or if we've reached some other suspension condition, that's when we create the continuation object.

**[15:21](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=921s)** The continuation object embeds the standard messages array with some additional metadata. That metadata provides the continuation enough information of how to resume when we want to send the continuation back to the agent.

**[15:37](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=937s)** Ultimately, this continuation object will be sent back to the top level agent, which we do some final

**[15:46](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=946s)** processing of to make the application layer, to make it easier for the application layer to understand why the continuation was suspended, and also to allow it to provide human approval updates if required.

**[16:04](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=964s)** So essentially what we do is we take this fairly potentially complicated nested continuation object and extract the core information that the application layer needs to act on to make it easy for that application layer to make those approvals.

**[16:23](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=983s)** Then once the application layer has updated the continuation object, we send it back to the agent. The agent knows that it's a continuation and has the logic in order to reconstruct the agent back to its state so that we can continue the execution.

**[16:44](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1004s)** Now, one really important point of all this is that

**[16:49](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1009s)** once you've suspended the agent and you've created the continuation object, you actually don't need to keep any of the agent loops running in your system. That is, they can be shut down because we've captured enough information to restart everything back to where it was, and this is a really powerful aspect of agent continuation.

**[17:14](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1034s)** So going into a little bit of the detail just to get a sense of what this continuation object actually looks like. I've sh- I'm showing two versions. First is a single level continuation.

**[17:29](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1049s)** Uh, you can see that we've wrapped it. We have the top level continuation, the messages array, which is the normal messages array, and the two other pieces of metadata are this resume request, which indicates exactly which tool call, for example, we need to resume at.

**[17:49](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1069s)** And also processed is going to be populated with whether we approved or, say, disapproved in the case of human approval. And I mentioned that before the continuation is returned is that we extract to the top level of this object the metadata that allows the application layer to easily update the continuation, um, pr- So that it can

**[18:14](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1094s)** proceed after we send it back to the agent. On the right, a slightly more complicated continuation object in which we have an agent that calls a sub-agent, and the main point here is that our format is recursive, and it can handle arbitrary layers of nesting.

**[18:32](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1112s)** And you can see that here in the fact that we have a resume request that now has its own continuations object with its own messages, and that's the messages of the sub-agent, and its own resume request and processed.

**[18:46](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1126s)** So let's look at a full example. Here we have a multi-level HR agent. And so the top-level agent has an email tool, and it has access to a sub-agent, the account agent tool, which is responsible for creating an account and setting account privileges.

**[19:07](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1147s)** I have a abbreviated system prompt up here, and we construct our continuation agent for the HR agent here. Now let's take a look at the account agent for a moment.

**[19:19](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1159s)** It's its own agent with its own tools, create account, and authorize account. In this case here, authorize account needs approval. But you can see it uses the same basic setup.

**[19:31](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1171s)** Uh, we give it its system prompt up here and its tools. And this sub-agent is going to be used by the top-level HR agent.

**[19:43](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1183s)** Here I have an example prompt to create a new account, and that prompt will be sent to the agent to be processed. Now, in this example here, it's set up, right, such that eventually the account agent sub-agent will need human approval for the authorize account tool, which will cause the agent to suspend,

**[20:08](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1208s)** create a continuation, return that back to the application lay-layer for processing. Here is an illustrated diagram of the steps that I mentioned. In this diagram, we have the application layer that's interacting with the user.

**[20:24](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1224s)** We have our HR agent and its tool call send mail, and then it's using the account agent as a tool, and that account agent has its create account tool and its authorize account tool.

**[20:41](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1241s)** Now, in the scenario I just described, we'll get down to the point where

**[20:47](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1247s)** we know we need approval for authorize account. So that's the point at which we need to suspend and start creating or building up our continuation object. And that's what happens here.

**[21:03](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1263s)** So the approval propagates a continuation object, object that gets expanded at each level as it's propagating back to the application layer until finally we have the full continuation object for the application to inspect and then act on.

**[21:20](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1280s)** Now, once the application layer has done that, then that continuation object can be sent back into the HR agent, and the framework will know that we need to restore the agent state and the sub-agent state back to where it was when we needed the approval in the first place,

**[21:40](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1300s)** and that will be handled all by the framework. So let's do a quick demo.

**[21:46](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1306s)** So let's look at our prompt. So we have the prompt here as a JSON, and

**[21:56](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1316s)** I'm going to run this prompt here. So I'm just giving that prompt as the first prompt to the agent starting off, and I'm going to send this out to

**[22:16](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1336s)** a response file. And the whole point of this is to show that these things are fully decoupled and that these objects contain all of the state that we need.

**[22:25](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1345s)** So let's look at the response object, and this has the things that you could imagine. There's the continuation, there's the top-level messages, and if you go down, right, here is the sub-agent messages with its system prompt.

**[22:44](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1364s)** And finally, if we go down to the bottom of this object, this is that top level approval object that the application layer can then present to the user and then update.

**[22:57](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1377s)** So here I'm just doing it manually. Obviously, you would do this in application code. So I'm gonna save that, and now what I'm gonna do is I'm gonna send that edited response back to the agent.

**[23:11](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1391s)** And the point of this is that now the agent will reconstruct its state, but with the information that the tool has been approved so that the agent can continue processing.

**[23:26](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1406s)** And there you go. If you look here, right, we-- agent has indicated that the account has been successfully created, uh, and that a security level has been granted, and that we now have the end reason of completed.

**[23:45](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1425s)** The other thing I'll note in this output here is that

**[23:50](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1430s)** everything above now is normal, a normal messages array. That is, uh, there's no sign of continuation in the final result object.

**[24:03](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1443s)** The continuation is just introduced when we need to suspend. Okay. So let me go over just a few details, um-

**[24:13](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1453s)** Our prototype is built up on top of the OpenAI Python API. There's no other dependencies. We have the prototype implementation. Here's the link that you can go to on GitHub, and it should be in the channel notes as well.

**[24:26](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1466s)** Where do we want to take this? We've already implemented a version with more general agent suspension that is beyond just human approval, is that setting up arbitrary suspension points like after a certain amount of time, a certain number of turns, even asynchronous requests for suspension.

**[24:45](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1485s)** And what we're looking at is not just, not necessarily developing, uh, this prototype into a full separate agent framework, um, because there's lots of good frameworks out there, but rather looking at ways to extend existing frameworks, something like Strands or Pydantic AI.

**[25:02](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1502s)** Now, I should also mention that, um, we're not the first framework to consider state management. Some of the other frameworks do have forms of state management. However, uh,

**[25:16](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1516s)** in our investigation of the state management, they either sort of lack the human approval element or the, um, the sophistication of having arbitrary depths of nesting into sub-agents.

**[25:33](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1533s)** And so we think our approach is novel in the sense that it combines both those, both a human approval mechanism and also this arbitrary nesting, uh, of complex agent.

**[25:48](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1548s)** This work came out of the Agent Creator team at SnapLogic. Agent Creator is SnapLogic's visual agent building interface and platform. Not only did we build it out in Python, but we built it out in Agent Creator itself, and you can see here that we allow our users to create sophisticated agents using a more visual approach, and you

**[26:11](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1571s)** can also visualize in the platform agent execution. We prototyped continuations in the SnapLogic Agent Creator environment as well. Uh, so we, we did it both at the Python layer, and we also did it at our higher level, uh, layer in, in the SnapLogic platform.

**[26:33](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1593s)** In conclusion, Agent Continuations are a new mechanism for managing agent state and human-in-the-loop processing. We have a prototype implementation that you can access on GitHub from the link on this page.

**[26:49](https://www.youtube.com/watch?v=ZB7l4uxW3Yo&t=1609s)** And if you want to learn more about building agents visually with SnapLogic Agent Creator, go to agentcreator.com. [upbeat music]
