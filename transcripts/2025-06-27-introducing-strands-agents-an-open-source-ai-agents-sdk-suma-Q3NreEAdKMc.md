---
title: "Introducing Strands Agents, an Open Source AI Agents SDK — Suman Debnath, AWS"
video_id: "Q3NreEAdKMc"
url: "https://www.youtube.com/watch?v=Q3NreEAdKMc"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "14:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2247
---

# Introducing Strands Agents, an Open Source AI Agents SDK — Suman Debnath, AWS

[Watch on YouTube](https://www.youtube.com/watch?v=Q3NreEAdKMc) · uploaded 2025-06-27 · 14:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Q3NreEAdKMc-introducing-strands-agents-open-source-ai-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=0s)** [upbeat music] All right. So what we are gonna do is I'll quickly go through, uh, couple of demos.

**[00:19](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=19s)** That's all. That's, that's, that's the plan. Uh, so Strands is an open source SDK, uh, which has only one motivation, is to make your agents as simple as possible without any scaffolding.

**[00:34](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=34s)** The only thing that is needed is tool and the model.

**[00:41](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=41s)** That's all. There is no scaffolding. You don't have to de- uh, dictate of what the agent should do. And the idea is

**[00:49](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=49s)** since the models are becoming more and more intelligent, we want the model to take, uh, the reasoning part of our agents. We don't want to scaffold with lot of prompts, lot of, uh, system prompts, uh, a lot of backgrounds and all that.

**[01:05](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=65s)** So that's, that's, that's all to it. And it is also integrated with, uh, various, uh,

**[01:12](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=72s)** third-party, uh, providers like, uh, Langfuse, uh, LiteLLM. You can use any model of your choice. You don't need to use Bedrock-hosted models, but, uh, you can go ahead with any of the model of your choice using LiteLLM.

**[01:27](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=87s)** And also, you can, uh, use Ollama if you want to test it out locally.

**[01:34](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=94s)** Now, this is the agentic loop that we have in Strands. As I mentioned, it's just the models and the tools. That's all. And that is actually the two strands in this, uh, logo of Strands denotes one is for model, one is for tool.

**[01:49](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=109s)** I just happened to know this yesterday, so yeah. Okay. So now let's see a demo, how, how you can create, uh, uh, a Strands agent. So the demo that we are gonna have now, it's very simple.

**[02:04](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=124s)** We are going to read one file from our disk, and then we will generate a summary of that. Then we will write that summary into our, uh, local drive.

**[02:14](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=134s)** And then we will also tell the agent to speak out the result. So basically, we are trying to add the voice aspect of this, okay? For now, there are three things we are doing: reading a file, writing a file, and generating a speak, uh, speech.

**[02:30](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=150s)** All of these three, we are doing it using the default tools from Strands. So you don't have to write any custom tool for this. You just have to install, uh, Strands tool, and boom, you can get started with this, okay?

**[02:44](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=164s)** So just remember this, uh, use case. Uh, I have recorded this because I heard that the Wi-Fi is pretty fantastic here, so. [laughs]

**[02:53](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=173s)** Uh, all right. So let's see how, how it goes.

**[03:00](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=180s)** So here, uh, the first thing we need, we need to do is we need to install Strands. So that is what we are doing here.

**[03:09](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=189s)** Uh, we are just installing the Strands agent, and then we are going to install Strands tools. So this is simple pip install. Nothing fancy here. And when you install the Strands tool, it gives you a lot of default tools.

**[03:23](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=203s)** You can always make your own custom tools, uh, but, uh, this is how you can create, uh, uh, use, uh, out-of-the-box tools. So these are the three tools that we are going to use.

**[03:34](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=214s)** Now, we are going to write the application.

**[03:44](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=224s)** So the first thing that we need to do is we need to import strands. And by default, it uses Bedrock model, which is, uh, Claude three point seven under the hood.

**[03:54](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=234s)** But if you don't want to use that, you can always use any model of your choice. But by default, it uses Bedrock. I'm trying to show you how you can define the model, but later on when we create agents, you will see that you don't have to give model ID.

**[04:09](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=249s)** By default only it should work. But I just wanted to show you, if you want to define your own model, how you can define, uh, the model. Uh, in, in case you want Ollama, you can use Ollama there.

**[04:20](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=260s)** And now this is a system prompt. When I share the GitHub repo, try to do this. Delete the system prompt. It should still work. But I just want to, wanted to give you an intuition of how things work under the hood.

**[04:31](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=271s)** And if you see here, all we are doing here, we are giving the model ID, system prompt, and the tools. That's all. And now we are asking the same question that read this, uh, chapter number ten, uh, summarize that, and, uh, write it in a markdown file and speak out.

**[04:46](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=286s)** Now, to listen to the speech, let me increase the volume. So now it is reading the file, then it is trying to write the file after creating the summary, and now it should s- speak out.

**[04:59](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=299s)** The human eye functions like a camera with light entering through the cornea.

**[05:03](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=303s)** Okay. So you get the idea, right? So how these things work. Now, there is one more, uh, demo I have, which is around MCP with Strands, because without MCP and agents, I was told that you cannot have any talk in this conference. [laughs]

**[05:20](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=320s)** So, all right. How many of you have heard of, um,

**[05:26](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=326s)** [REDACTED:username] YouTube channel? Oh, wow. So you know what we are talking about. So we are trying to build animations and videos like what we see in [REDACTED:username]. It is powered by one of the, uh, library called Manim.

**[05:41](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=341s)** So I've been working with this Manim for a couple of years, uh, uh, to, uh... If you are from, uh, science and, uh, mathematics background, eigenvalue, uh, uh, you know, eigenvectors, SVD, these are the concepts which are very easily we can explain, uh, using visualization.

**[05:56](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=356s)** So what we are going to do now is we are going to create a Strands agent

**[06:03](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=363s)** using

**[06:05](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=365s)** An MCP server which will help me to generate these videos using Manim.

**[06:11](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=371s)** With me so far? Yeah. So this is how we can do. Assume that we already have an MCP server which can generate this video, okay? Just assume that. It is not here, but it, it is, uh, uh, already there, okay?

**[06:27](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=387s)** So, so now what we are going to do is, using Strands, we are just going to

**[06:35](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=395s)** call the MCP client and make use of that server. So in this case, I'm importing the Strands Agent and the MCP client.

**[06:45](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=405s)** The next thing that we are going to do is we are going to create the MCP client. And if you see here,

**[06:51](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=411s)** the-- this is my MCP server path where I have written the code to execute that MC, uh, Manim, uh, code. So that-- this particular code I'm not showing, but after this I will show it to you what, uh, that code is doing.

**[07:07](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=427s)** But that's all. I don't have to do anything else. Now, when I create an agent... In the previous example, if you, if you remember, we mentioned that

**[07:18](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=438s)** agent, then tools equal to read file, write file, and speak. In this case, I'm not using any of the default tools. My tool is nothing but the MCP server.

**[07:30](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=450s)** And for that I'm just using tools equal to manim_mcp_client.list_tools_sync(). So this will, this will broadcast all the tools that the MCP server has to my client. So that is nothing but the Strands Agent.

**[07:46](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=466s)** With me so far? Yes? Perfect. And at the end, we are just going to give the prompt. So in this case, you can give any prompt of your choice.

**[07:54](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=474s)** Uh, but here we are just saying that create a, um, a visualization, uh, for this cubic equation within the range of x minus three to x equal to three.

**[08:04](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=484s)** If you want to try this with something else, you can always give like, um, "Explain me byte-pair encoding, uh, in a visual way." Or you can say, uh, "Explain SVD.

**[08:13](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=493s)** Explain how two, uh, two matrices of two by-- two cross two, um, uh, you know, perform a matrix multiplication," or whatever, right?

**[08:24](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=504s)** So now let's see this. So for this, before I start the MCP client or the Strands Agent, I have to make sure that server is up and running, right?

**[08:33](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=513s)** So in the-- here, I'm just making the MCP server up so, so that this is available in that, uh, localhost. And now I'm running this app.py, which contains the code which we have seen a while back.

**[08:47](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=527s)** So finally, we can just give the prompt. So this is the same prompt that we have seen in the previous slide, and let's see, uh, what it generates.

**[08:58](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=538s)** And if you notice, we have not mentioned any, um, uh, any scaffolding, kind of a like system prompt and all that. We want the model to reason about this and figure it out of its own.

**[09:14](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=554s)** So I have not done anything. This is-- and it is not photoshopped. It just came up like that.

**[09:25](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=565s)** And you can actually define the duration of the video, let's say thirty seconds, ten seconds, and all that.

**[09:32](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=572s)** And if you have worked in Manim to generate this code, it takes some time, right? So i-it's not that straightforward. Okay? So that's about the integration with, uh, MCP and Strands.

**[09:47](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=587s)** And before I show you a few of the resources, let me show you the code.

**[09:55](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=595s)** No one pings me while I am working, but everybody pings when... [laughing]

**[09:59](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=599s)** Okay. All right, so this is the... So this is the MCP server that I have. It just-- I have some, uh, I have imported, uh, FastMCP, and

**[10:22](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=622s)** this is the, this is couple of, couple of the, uh, um, tools that I have defined. And if you see this here, the way that you can create an MCP tool is just wrap it around with an mcp.tool, a decorator, right?

**[10:35](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=635s)** So this becomes-- these two are the tools for my MCP server. And when I come here...

**[10:44](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=644s)** Not this one. When I come here, and if you look at

**[10:49](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=649s)** the main function, so this is the function where I'm going to call that using Strands Agent and MCP client, right? Uh, so I-- what I've shown in the presentation is just few lines from this main function, but we are doing little bit more, uh, before ac- uh, before just calling, uh, the agent.

**[11:08](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=668s)** We are listing the tools. But before that, uh, we are also giving some examples. And if I show you this example...

**[11:19](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=679s)** I'm just giving one example of how to create, uh, you know, a, a, an, and a, and construct in-- using Manim. That's all. You can think of it like, uh, one-shot prompting.

**[11:31](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=691s)** Uh, it's like that. Uh, but my-- as far as the agent is concerned, it's just, uh, one line of code. Uh, you know, we just list the tools, and then here we are just calling the agents.

**[11:45](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=705s)** That's all. And then we have a while True loop so that we get an interactive, uh, chat kind of an experience. Okay? And in our first, uh, demo, um...

**[12:00](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=720s)** Uh, not first demo. I want to show you one quick thing, is, uh, how you can create-

**[12:06](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=726s)** A custom, uh, tool. Okay? This is, uh... I'm just jumping around a couple of things because we just have two, three minutes. It's, it, it's no less than a time bomb, trust me, when I see this.

**[12:18](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=738s)** Right. So, let's say you have any function. Okay. Uh, let me just quickly scroll down and show it to you.

**[12:32](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=752s)** Yeah. So if you have any function, and you want to c- uh, create that function, uh, you know, turn that function into a tool, all you have to do is this.

**[12:43](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=763s)** Uh, where is that? Yeah. All you... Let's say this is a function. Yeah, this is a different example. Uh, it's there in the GitHub, but I will not explain that.

**[12:54](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=774s)** But the idea is, let's say you have a function, you want to convert that into a tool. All you have to do is just import s- uh, tools from here and decorate it with tools.

**[13:03](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=783s)** Once that is done, this retrieve_from_quadrant will become

**[13:08](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=788s)** a, a tool for you. So next time when you create an agent, when you create an agent, we just give that as a tool. And now here, in this list of tools, you can give your custom tool as well as your default tools, whatever we have.

**[13:23](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=803s)** Read_file, write_file, speak, and so on and so forth. Okay? So that's, that's about it. Now, if you want to learn more about Strands,

**[13:33](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=813s)** uh, we have a GitHub repository. So this is the launch blog. Um, this is the documentation, which is nothing but strandsagents.com, and this is the GitHub link. Okay. And if you have any questions, uh, feel free to, uh, you, you know, ask me.

**[13:52](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=832s)** I, I'll be around. And we have a booth inside as well. Uh, there are plenty of demos, uh, with, uh, Strands, with Lambda, MCP and, uh, you know, to, do to get started.

**[14:03](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=843s)** This is an open source project. Feel free to raise a PR if you have something, if you have built something into the samples, uh, code repository within Strands, uh, GitHub.

**[14:12](https://www.youtube.com/watch?v=Q3NreEAdKMc&t=852s)** And, uh, yeah, uh, share what you built, and, uh, if you have any feedback, let us know. Thank you so much. [audience applauding] [upbeat music]
