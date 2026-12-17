---
title: "Claude plays Minecraft!"
video_id: "1B9i7FBsRVQ"
url: "https://www.youtube.com/watch?v=1B9i7FBsRVQ"
upload_date: "2025-02-15"
date_precision: "exact"
duration: "18:16"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2860
---

# Claude plays Minecraft!

[Watch on YouTube](https://www.youtube.com/watch?v=1B9i7FBsRVQ) · uploaded 2025-02-15 · 18:16 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1B9i7FBsRVQ-claude-plays-minecraft-introducing-real-world))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=0s)** [upbeat music] Today I'm going to, um, show you how I built an agent to play Minecraft, right?

**[00:21](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=21s)** So this talk, in a nutshell, if I could, um, sum it up, is all about agentic workflow. So I'm sure some of you here have, have built agents. You're in this track.

**[00:32](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=32s)** Maybe some of you have not. Um, so I'm gonna start with a bit of a, bit of a, um, level set on agent workflow and agentic workflow, and then I'll show you how that maps to the agent, uh, we built with, with Minecraft.

**[00:48](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=48s)** So this flow diagram is probably familiar to some of you, where an agent will take inputs, uh, like chat or some ins- ins-- unstructured data. Uh, it'll consume that, and then it will use a set of tools, one of many tools, to satisfy the request, uh, from the chat, so it can fulfill its destiny and its, um,

**[01:11](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=71s)** its actions. And also, it uses an LLM, and it may then orchestrate one or many times through the LLM, the tools, and then return, uh, a response.

**[01:23](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=83s)** Pretty well understood now, but very cool. So if we take that into a Minecraft world, where does the chat come from? Well, if anybody, anybody here played Minecraft? A few people, a few people.

**[01:38](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=98s)** Great. So if you've played Minecraft, you'll know there's a chat function where you can interact, uh, with the world and other people in the world. And so that's where the chat comes for this agent.

**[01:51](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=111s)** The tools in Minecraft are many, and that's why we built this. In Minecraft, you can do many things. You can build. You can dig. You can farm. You can slay a pig if you so desire.

**[02:07](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=127s)** Um, but you can do a few things.

**[02:12](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=132s)** And so the agent itself becomes the bot. So we tell it via chat what we want it to do. It uses the tools and hopefully fulfills our requests. Now, remembering that our requests are probably indeterminant, and the output is also indeterminant.

**[02:31](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=151s)** So today I'm gonna live demo, uh, what you should never do. So they say you should never live demo with kids, animals, and an LLM, so I'm gonna do that today. [laughing]

**[02:42](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=162s)** The LLM itself, of course, is magic. It is. It's magic.

**[02:49](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=169s)** And then the responses, the agent will, um, do one or many, um, thoughts and then return the response to Minecraft. So that's, that's the flow in a nutshell.

**[03:01](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=181s)** And of course, we have our friendly bot. And so our bot's name i- is Rocky, uh, in short for, uh, Bedrock. And, um, we'll see what Rocky-- if Rocky behaves today.

**[03:14](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=194s)** And the tools we're going to use with Rocky and the actions that those tools will, will, um, u- uh, jump on is jump, move to position, locate a player, and a few more, more actions that we, we've built.

**[03:28](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=208s)** And at this stage, I'll also mention that this demo that I'm going to show is open source, uh, and you can all have a play with it at the end.

**[03:36](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=216s)** All you need is a Minecraft client. So this is Rocky. I'm gonna give you a quick recording that I did yesterday at the booth. We're at the AWS booth if you wanna come and chat to me.

**[03:48](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=228s)** I am, I am not scary. Uh, I am from Australia, but I'm not scary. Um, so Rocky does a number of things. So this is what Rocky will look like.

**[03:56](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=236s)** At the minute, it's raining in Rocky land. Rocky is a very friendly bot. And so you can ask Rocky questions in the chat. I hope you can all see that.

**[04:05](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=245s)** So what's the weather? So, uh, Rocky being friendly will know my name, uh, and then also tell you what the weath-weather's like. So it's raining in your area. You might want to take some shelter.

**[04:18](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=258s)** Rocky can also do some actions. So this is how we send the actions to the agent via chat. So Rocky jumps for us.

**[04:26](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=266s)** Also, Rocky can do other things, so I'm gonna hide behind this Rocky-constructed building, and I'm going to ask Rocky, can he come and find me? Or can they come and find me, actually.

**[04:37](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=277s)** Rocky is neither male nor female. Um, Rocky says, "On my way," and there, there comes Rocky.

**[04:46](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=286s)** And Rocky's found us. But what else can Rocky do? So what else did I do here? [laughs] Oh, it can find things in the world. So Rocky here, I've asked it to find a pig.

**[04:58](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=298s)** So Rocky knows, based on, um, the plugin that we're using for Minecraft, where everything is, and it says, "Yep, I found a pig. This is the location." And I then ask it, "Go find-- Go, go to that pig."

**[05:10](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=310s)** So off Rocky runs to the pig and, uh, finds the pig. So we've made-- we've demonstrated this at a lot of conferences, and the biggest thing we've seen is people try to hit the pig.

**[05:23](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=323s)** So I asked it to hit the pig. And, uh, there it goes. Rocky hits the pig. Uh, you can do that multiple times, and lots of people I've observed do.

**[05:31](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=331s)** Don't know why, but hey, human behavior is even more fascinating than the LLMs.

**[05:37](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=337s)** Um, so now I am gonna get Rocky to come here, and I'll probably finish with the dig action. So I'll ask Rocky to dig a hole. Notice, um, when I say dig a hole, there's a parameter that I r- that I add.

**[05:52](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=352s)** So I think in this instance I... Yeah, a two-by-two hole. So this is a parameter that I'm sending to, to the action. I'll show you how all that works when I do a bit of a deep dive into the, into the, um, the back end.

**[06:04](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=364s)** So Rocky's, um, digging a hole.

**[06:07](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=367s)** And also, Rocky can come find us out of that hole and dig their way out of the hole. Uh, this is behavior that we didn't expect, and it just, just works, which is, um, really fascinating.

**[06:21](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=381s)** So that's, that's a bit of a three-minute, uh, demo of Rocky. I'm going to live demo Rocky once I go through how I built it. So the architecture. So we built this for a serverless conference.

**[06:32](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=392s)** So w- our, um, constraints were it needs to run in a managed environment, in a serverless environment, uh, and be cool. So we started off with running it in a container.

**[06:44](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=404s)** So Minecraft you can run on, in a container, and you can also run Mineflayer, which is the bot framework that works with Minecraft. And those two run side by side nicely on the container.

**[06:56](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=416s)** We can't run Mineflayer on Lambda, which is serverless, because we need state, right? So it's, the state is stored in Mineflayer.

**[07:05](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=425s)** We started off with LangChain on La- um, on Lambda to build this. Like most people, when they do start building agents, they probably start with LangChain. Uh, I'm not a big Python developer.

**[07:15](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=435s)** Uh, I am an engineer, but not really with Python. Um, but we, we got it working to a state. But then as we added complexity and more and more actions and, and tools for Rocky to use, uh, it, it got really, really, um, complex.

**[07:28](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=448s)** And then we also used Amazon SageMaker to host the LLM, which in this c- in this case, uh, we were using the Cohere LLMs.

**[07:37](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=457s)** And then we decided, okay, so that's not serverless enough. Uh, let's use, uh, Agents for Amazon Bedrock, keep the Minecraft server and client, which is, um, Mineflayer, on, uh, Amazon ECS, and build that agent up on Amazon Bedrock for...

**[07:57](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=477s)** And then for architecture, so what we're doing and what I'm demonstrating today, um, it is, it's running on my local machine, so both Minecraft and the Mineflayer client, and then it's into, uh, calling out to Agents for Amazon Bedrock.

**[08:12](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=492s)** And may the internet always be favorable over the next couple of minutes.

**[08:18](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=498s)** So if you haven't come across Agents for Amazon Bedrock, let me do a quick, uh, overview. Again, AWS booth is there. Come talk to me. I'll do a deep dive for you.

**[08:27](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=507s)** But in a nutshell, uh, Amazon Bedrock is all about façading, uh, one or more models. So what it does is it produces a common API that then you can use, uh, as an engineer to build out your application and add, add features.

**[08:42](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=522s)** So we host, as well as Amazon models, we host Anthropic models, we host Cohere models, as I mentioned, Llama models, um, and a whole host of other models. So when building out Rocky now using, uh, Agents for Amazon Bedrock, you'll see that I used the Claude, uh, models.

**[09:01](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=541s)** And I'll go through that as well, why I done, did that. Cla- in, in particular, Claude Haiku, because it's, it's fast.

**[09:09](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=549s)** And so as well as hosting models, not hosting models, but providing a façade into models, um, everything, you can also build, uh, additions to that. And one of those additions is agents, as well as knowledge bases where you can, uh, do RAG, and also guardrails and evals.

**[09:26](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=566s)** So all of these things are baked into Amazon, uh, Bedrock, and it's... Think of it more as a sort of a, a managed agentic workflow, right? So you can m-manage, um, RAG and manage a-agents as well.

**[09:40](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=580s)** So it, it's all in one spot. So it also helps you with prompt creation. It obviously, as it's an agent, orchestrates multiple tasks, and also allows you to trace through the chain of thought of the agent.

**[09:52](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=592s)** So you can either do that in the console or it'll spit it out to logs.

**[09:56](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=596s)** And of course, it also, and what was very key for this demo, it has return of control.

**[10:02](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=602s)** Okay, so that's the slides. Let's, uh, let's jump into what we've got.

**[10:09](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=609s)** So let me see if I can just instead of doing that,

**[10:14](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=614s)** uh... The mirror. No, not that. Oh, dear.

**[10:30](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=630s)** Stop mirroring. Okay. There's always... So main display.

**[10:44](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=644s)** Extend display. Main display. I want a mirror, and it's not, it's not letting me. Let me see.

**[10:54](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=654s)** Apologies. You got this. You got this. I got this. Let's do this re-refresh right here.

**[11:01](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=661s)** Refresh right here. This should do it. And mirror.

**[11:09](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=669s)** Mirror. There we go. Yay. Okay. So, okay, so this is, that's Mineflayer. So it's op- all open source. Let's first of all start with the good stuff. So open source, uh, Mineflayer you can use, and then this is, uh, the, um, what we've built.

**[11:29](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=689s)** Now I'll share this at the end, QR code, everything. Don't worry about it. So this is Amazon Bedrock. So this is agents, and this is the, um, the console page.

**[11:38](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=698s)** So what it'll do, um, you can go down here, uh, into agents. If you haven't seen Bedrock before, it'll show you the model access and what models you've got access to.

**[11:48](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=708s)** But I'm really talking about agents, which is down here on the left. So here I've got a Minecraft agent. Apologies if you can't see this too well. Let me see if I can make it a little bit better.

**[11:57](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=717s)** Um, you've got Minecraft, the Minecraft agent. So I've defined this in here. Now, for all the real engineers in the room, you don't have to build it via ClickOps.

**[12:06](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=726s)** So you can build it all as infrastructure as code, and if you check out the GitHub repo, you will see it all in CloudFormation and CDK. Um, so once I've gone into the agent, you can see that here I can select my model.

**[12:17](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=737s)** So at the minute, this agent is using Claude, Claude 3 Haiku, and here is the prompt. This is the system prompt for that agent. "You're a playful, friendly, and creative Minecraft agent called Rocky.

**[12:28](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=748s)** Uh, and your goal is to entertain players and collaborate with them in a fun gaming experience." And it goes on. So this prompt we, uh, built over, over time.

**[12:35](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=755s)** There's a bit of prompt engineering going on in this demo. Um, and then if I go into the actions, you can see all of the actions. So you notice all of the actions I've defined all have return control 'cause we, we want them to return, uh, the, the, their output.

**[12:52](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=772s)** So we've got jump, uh, we've got other actions. Dig. Dig, you'll see this is where the parameters come in. So I've got a depth and a width. So if you remember when I specified a hole, I said two by two.

**[13:04](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=784s)** Also, if I say small hole, it will go as a one by one hole. So it'll infer that, uh, using the model.

**[13:11](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=791s)** Uh, also, there's the action, is it raining? So all of these actions are defined in here.

**[13:17](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=797s)** And also, I've got another action set that I'm gonna share with you and gonna demo. It's called...

**[13:26](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=806s)** Do-do-do-do-do. It's called Minecraft experimental, right? And what this does, this has one action called build, which is a very complex thing to do in Minecraft, uh, believe it or not, because it's a 3D space.

**[13:40](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=820s)** And so the action for build, all I do is build a structure and, um, that returns back to the client, um, and I'll show you how that prompt's actually created, um, when I do the build.

**[13:52](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=832s)** So that's, that's how it's built, and the actual

**[13:55](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=835s)** source code itself is here, and the client is stopped, so I'm gonna...

**[14:01](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=841s)** So this is Rocky itself. So I'm gonna start Rocky.

**[14:06](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=846s)** Gonna start and bo-bot has spawned. Gonna go over to Minecraft we've got running here. Back to game. Rocky has joined the game. There's Rocky. Let me just go set

**[14:21](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=861s)** time. Time. It's time set. Time, set, uh, noon, so you can see it better.

**[14:29](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=869s)** Okay. Okay, so there's Rocky, so you can... Let's just test that Rocky's working. So T, please come here.

**[14:41](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=881s)** Uh, Rocky will make the first request, and there we go. So Rocky, Rocky is working for us. Um, so let's make sure that Rocky can do something. So we go, "Rocky, please, please dig a small, small

**[14:58](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=898s)** hole." Okay, so it'll-- Rocky will dig a small hole. So now I am going to use the experimental feature, which is build. What do you want Rocky to build?

**[15:10](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=910s)** Coliseum.

**[15:11](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=911s)** A, a, a what?

**[15:12](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=912s)** Coliseum.

**[15:13](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=913s)** A coloss- the Coliseum? Okay. I couldn't even spell that. [laughs] Um, some-something that I can spell, please. [laughs]

**[15:25](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=925s)** A double-decker couch.

**[15:25](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=925s)** A double-decker couch. Okay. The, uh, I like that. Um,

**[15:30](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=930s)** please come here. So yesterday I, I built, um, a rocket ship, which was quite interesting, but a double-decker couch. So let's, let's, um, get Rocky out of the hole.

**[15:39](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=939s)** So let's give it some space. Okay, Rocky.

**[15:45](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=945s)** Please build... Can I just say couch? [laughs] Double... Let's try it. [laughs]

**[15:53](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=953s)** Uh, never do live. Double-decker couch. Please build double-decker couch. A one, just one.

**[16:00](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=960s)** I'm just gonna, I'm just gonna make it as... So what happens, Rocky, then, that prompt goes off. And so if I look at the code, which I've lost...

**[16:10](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=970s)** Yeah. So there's the prompt. So what we've done, we've said to Rocky, "You're Claude, an expert Minecraft builder created by, by Ro- Anthropic when given a structured description," which will be the input, uh, "then output valid JSON."

**[16:24](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=984s)** So this JSON is how Mineflayer builds objects. So you give that as part of the prompt so that the model will understand how to build Minecraft objects. It, uh, then you'll go strictly adhere to the following rules because if you, we didn't do that, it goes bananas, uh, and builds just nonsense.

**[16:41](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=1001s)** Uh, and so all blocks are placed to each other. These are the blocks it can use, and it responds with the, what it thinks a couch looks like. So this is the X, Y coordinates.

**[16:50](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=1010s)** And so it's started the build. So let's see what Rocky's doing.

**[16:55](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=1015s)** And there Rocky has built- [laughs] -a double-decker couch. Thank you very much. Yeah. [laughs] [clapping]

**[17:03](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=1023s)** Um, I'm gonna sit on the couch. Um, so this obviously is the interpretation of what a double-decker couch looks like, uh, to Claude and in the 3D space, and then it's been interpreted into X, Y coordinates, and Rocky has built it.

**[17:21](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=1041s)** So that, that is, that is Rocky. Obviously, we are here, uh, at the AWS booth all day. Could you please... I also put a QR code I promised before.

**[17:31](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=1051s)** Let's fly to that. [laughs] Wee. So scan the QR code. Um, please fill in the session, um, feedback form. Also, if you fill it in, I'll give you AWS credit codes for everybody who fills it in and a link to the GitHub website.

**[17:47](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=1067s)** So please do that. And, uh, hopefully you enjoyed the session, hope, hanging out with Rocky, and come ask me any questions at the booth when you can. Thank you very much.

**[17:56](https://www.youtube.com/watch?v=1B9i7FBsRVQ&t=1076s)** Thank you. [upbeat music]
