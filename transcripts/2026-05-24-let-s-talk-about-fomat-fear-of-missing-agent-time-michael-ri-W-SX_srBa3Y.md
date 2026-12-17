---
title: "Let's Talk About FOMAT: Fear of Missing Agent Time — Michael Richman, Cmd+Ctrl"
video_id: "W-SX_srBa3Y"
url: "https://www.youtube.com/watch?v=W-SX_srBa3Y"
upload_date: "2026-05-24"
date_precision: "exact"
duration: "16:17"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2462
---

# Let's Talk About FOMAT: Fear of Missing Agent Time — Michael Richman, Cmd+Ctrl

[Watch on YouTube](https://www.youtube.com/watch?v=W-SX_srBa3Y) · uploaded 2026-05-24 · 16:17 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/W-SX_srBa3Y-lets-talk-about-fomat-fear-missing-agent))

## Transcript

**[00:00](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=0s)** [upbeat music] Thank you, everybody.

**[00:16](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=16s)** My name is Michael Richman. [lips smack] Um, I lead several teams at Bitly, the link shortener, but today I'm here to talk to you about FOMAT, uh, fear of missing agent time.

**[00:29](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=29s)** You know FOMO, fear of missing out. You also know FOMAT, you just didn't have a name for it.

**[00:35](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=35s)** Um, what is fear of missing agent time?

**[00:40](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=40s)** It's being out on a walk and having an idea that you want to task your agent with, [lips smack]

**[00:48](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=48s)** and having to wait to get back to your dev machine to actually do it.

**[00:52](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=52s)** It is when you get up from your desk and you had an agent working 30 minutes ago, chugging away, and you get back and you realize that after two minutes it actually stopped to ask you a question, and it's been waiting there blocked the entire time. [lips smack]

**[01:15](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=75s)** We all wanna believe that our agents are low touch-- or sorry, are low touch and high autonomy. But we all know the truth, right? It's back and forth, it's babysitting, and you cannot predict when you're going to be needed for input.

**[01:36](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=96s)** Right now, a coding task might typically take anywhere between five minutes or 45 minutes, and you kind of know when to check back.

**[01:45](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=105s)** There isn't that much time that's spent in agent idleness. [lips smack]

**[01:50](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=110s)** But that window is only gonna get longer, and the longer the agent waits for you, the more agent time that you have missed. If a task is running for five hours or eventually five days, you can't just check back in a bit.

**[02:05](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=125s)** You need to know when it needs you and you need to know when it's done, and that might be whenever you are, wherever you are. It might be whenever.

**[02:15](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=135s)** You can't predict it. You may not be at your dev machine.

**[02:19](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=139s)** Did I go back? I went back. Sorry. So like once I s- once I... Once again, my name is Michael Richman. I run several engineering teams at Bitly. I also co-lead our AI coding tools strategy.

**[02:31](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=151s)** Um, I'm a really hands-on engineering leader. I run teams and I also write code.

**[02:37](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=157s)** I co-wrote the Bitly MCP server, and I train our engineers on AI skills and best practices. I think about tools a lot, the tools that we use every day, how they work, whether they are effective for our workflows or not.

**[02:57](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=177s)** And agentic coding has really changed the world of software in the last year, and the road is very much being paved as we are driving on it. So I built a system called Command and Control in order to help me work with coding agents outside of the terminal or the IDE, because I really needed it and nothing

**[03:19](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=199s)** existed to solve it yet. Anthropic recently released some ways to address this with remote control and, uh, the teleportation mechanism, and I think it was just two days ago Cursor came out with a solution in the space. [lips smack]

**[03:34](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=214s)** So I wrote Command and Control. One of the things that is nice about Command and Control, and I'll show you it in a minute, is it is a way to get all of your coding agents in one place, uh, on your mobile device or really anywhere.

**[03:47](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=227s)** So this is what my setup looks like. I have multiple terminal windows. Each of these windows has multiple tabs. Here's Claude Code. Here's what Codex would look like here.

**[03:57](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=237s)** Here's Gemini. Here's the Cursor IDE. And at any given moment, I might have multiple sessions running multiple agents across all of these in various states of completion. And here's the thing, I don't know about you, but I cannot keep track of more than two or three sessions at a time.

**[04:17](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=257s)** As soon as I get to four or five, I don't know what session two is doing anymore. I don't know which one needs my attention, and I have no idea which states of completion things are in.

**[04:28](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=268s)** So how do you know when an agent is stuck and needs d- a decision from you? How do you know to check in on an agent mid-task, uh, and that, to find out that it's gone off the rails? [lips smack]

**[04:41](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=281s)** What if you wanna start a new session and you're not at your dev machine? That's exactly why I built this system.

**[04:49](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=289s)** So this is what it looks like on an iPhone app. It's on Android, it's on the web, and it lets you monitor and interact with agent sessions and launch new sessions from anywhere, from your phone, from the web, even from your watch.

**[05:08](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=308s)** I have a couple of video demos that I'm gonna play and show you a few of the features of it, and the point here really is like this is a solution to a workflow problem.

**[05:18](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=318s)** One solution. We saw this morning, uh, what was it called? AgentCraft, which is the gaming version, uh, uh, of something similar, which I thought was awesome. [lips smack] So here's the first demo slide.

**[05:28](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=328s)** Okay, here I am in the terminal. I'm gonna start a Claude Code session, and I'm gonna issue a command that's pretty run-of-the-mill. I'm not actually exercising Claude Code functionality.

**[05:40](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=340s)** I just wanna demonstrate Command and Control. So if I come over here to my phone simulator, you'll see that I've got a Command and Control app over here. And what I've got here is my sessions.

**[05:54](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=354s)** This is all of my sessions grouped by...

**[05:57](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=357s)** Ones I want notifications for and ones that I wanna keep my eye on and recent ones. And here you'll see the one we just issued here 27 seconds ago.

**[06:08](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=368s)** Let's get out of this session over here, and what you'll see here is the response I got from the agent is the same one because it is the same session.

**[06:17](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=377s)** Now, the beauty of Command & Control here is that let's say I wanna subscribe to this particular session for notifications, and I'm gonna issue a, um, response to this one.

**[06:29](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=389s)** I'm gonna say, "Sleep for one second and say hello." And as soon as I hit this, I'm gonna leave the agents working. I'm-- I left the app 'cause what I wanna demonstrate here is the push notification that I'm gonna get once it actually completes.

**[06:48](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=408s)** And there it is. So I can click right into that guy, and I got the hello. Now, if I come back over to my session and I resume this guy,

**[07:00](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=420s)** my response is right there with the agent response as well. The beauty of this is that I don't have to stay in my terminal. I can walk away with my phone, get notified when there are answers, and respond right from there.

**[07:19](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=439s)** So that's one basic feature of Command & Control, interacting with sessions from anywhere. Let's see another one. This is starting a new session in the mobile app.

**[07:31](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=451s)** I was gonna do a live demo after I recorded these videos backups, so I was like, "I'm gonna show the videos." So here's the next one.

**[07:39](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=459s)** I wanna demonstrate another important feature of Command & Control, and that is that I can start a new session right from the Command & Control UI. I can pick any configured agent that I've got here.

**[07:52](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=472s)** I'm gonna stick with Claude Code, but you see I've got Codex and GitHub Copilot and Cursor here. I'm gonna stick with Claude Code, and I'm gonna switch my directory to a testing directory, and I'm gonna just ask it what time is it.

**[08:10](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=490s)** Now, the reason I'm showing you a pretty simple prompt, the prompt doesn't matter 'cause the point is that I'm issuing a prompt to my agent, and I'm getting a response.

**[08:20](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=500s)** Now you can see I'm working late at night here. And the beauty is I can go over here and resume the session, and here's my session right here that I started from Command & Control.

**[08:31](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=511s)** I can go into it here and pick up where I left off. And if I issue a command here, what is the, hmm, date tomorrow, let's say.

**[08:45](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=525s)** What I will see over here is the same conversation, and that is the beauty of Command & Control. I often start my day

**[08:56](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=536s)** with prompts that I issue from bed, honestly, and start up a bunch of sessions and resume them either in the CLI, or I continue them right on my phone.

**[09:09](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=549s)** I hope you're starting to see the power of Command & Control here. And like I said, this applies to any of the coding agents that I've got configured on my machine.

**[09:24](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=564s)** Now, to the problem of keeping track of sessions. This third video, and then I'll talk a little bit more about the importance of this, is, uh,

**[09:34](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=574s)** session management. Now, I mentioned how hard it is to keep track of all the sessions you've got going. I mean, if you just look at the number of sessions I've got here, um, there are a lot.

**[09:49](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=589s)** And I wanted to revisit the different sections that are available in Command & Control. So, uh, as I mentioned, you can subscribe for push notifications. That's this top section here.

**[10:03](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=603s)** Uh, the on my radar section is ones that I just want to keep my eye on, but I might not want to have, um, be as chatty as push notifications for every message.

**[10:14](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=614s)** Uh, and then there's a recent section here, which is basically the last 24 hours, and then the rest. Now, you can see there are thousands of sessions here. I couldn't possibly keep track of them all, but here they all are organized for me.

**[10:27](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=627s)** Another useful feature in Command & Control is what is referred to as the overview dashboard. One of the really nice features of this one is you can get a kind of stand-up summary of the most recent sessions, and this is just using the last several messages to kind of give you an overview of what's been going on

**[10:50](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=650s)** for each of those. So I hope you can see the, the power here, and I think this is the kind of thing that we need in our new world of agent orchestration.

**[11:03](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=663s)** This is a number of things. This is interacting with your agent sessions or starting new sessions from wherever you are. It is session management. It is notifications, so you know when your agent needs you, and you don't have to guess.

**[11:21](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=681s)** And it's also all of the coding agents that you might be using in one place. It's all those things from wherever you are.

**[11:32](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=692s)** A little bit about the architecture of this, which you might be curious about. So the-- each agent platform, Claude Code, Cursor, Codex, Gemini, OpenCode, they have a command and control daemon that runs alongside.

**[11:44](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=704s)** They talk to a control plane layer. They monitor lifecycle of the agent. When things change, it's blocked, it needs your, uh, help, uh, it cont- communicates up to the control plane layer, and then the UI talks back to that API layer and notifies you of things

**[12:01](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=721s)** The control plane aggregates all of the agents, regardless of where they're running or what framework they're running on. And so this could be your dev machine, this could be a cloud VM, or it could be both.

**[12:14](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=734s)** And this is an important point that I wanna emphasize. I needed a system that is a single pane of glass into all of my agent sessions, regardless of which platform they're running on, regardless of what machine they are on.

**[12:31](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=751s)** I might have Claude Code running out of my Mac and Codex CLI running in a cloud VM, and all of the sessions from both of those are available via a single UI.

**[12:44](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=764s)** And like I said, it's coding tool agnostic. By design, it works with almost all of them. I will also add that the daemon layer is open source, so you could plug it into any of your agent frameworks that you're working on, and then access it through this, uh, the single UI today.

**[13:01](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=781s)** Uh, so whatever your agent, you can reach it and it can reach you.

**[13:06](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=786s)** And this brings me to the point of, like, we all want our agents to be maximally autonomous, right? And the honest truth is that they are not yet, as much as we hype it, and especially not if you're limited to how you can interact with them to their native environments.

**[13:22](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=802s)** This is one solution that addresses that problem. And I wanna talk about a little bit of a broader concept here that this is related to, and that is that r- just in the last year, the agentic coding workflow has completely transformed what software development is.

**[13:44](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=824s)** It has transformed how we work, and it has also transformed how we enjoy how we work. So you know the old c- the concept of flow, which is like being totally in the zone, locked into your code, hyperfocused on a single thing,

**[14:01](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=841s)** you and your code solving a problem. And I think that the new type of flow in the agentic world is more about agent choreography, multiple agents working

**[14:16](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=856s)** in parallel with you moving between them, unblocking one, redirecting another. And the new flow comes from the elegance of that choreography and the results on the other side.

**[14:33](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=873s)** So then maybe some of that fear of missing agent time can be alleviated. Another thing I really wanna note here is that this paradigm of the always available agent is actually highlighting the value and importance of time away from your agents.

**[14:53](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=893s)** Matt Pocock alluded to this yesterday. I don't know if you heard the Simon Willison interview on Lenny's podcast last week. The cognitive load of managing multiple agent sessions is really high, and it is exhausting, as you all probably are aware.

**[15:12](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=912s)** You need a break, and here's the thing. It is in those breaks that we often have our best ideas.

**[15:22](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=922s)** We need systems that make it possible to reach our agents during those breaks wherever we might be and whenever that happens. And that is how we truly alleviate the fear of missing agent time.

**[15:39](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=939s)** Once again, my name is Michael Richman. I'd love to hear about your workflows, your hacks, the pain points that you encounter. I invite you to give Command and Control a try if you're interested.

**[15:50](https://www.youtube.com/watch?v=W-SX_srBa3Y&t=950s)** Here's where to find it online, and here's where to find me on LinkedIn. I'd love to connect and continue the conversation. Thank you. [audience applauds] [upbeat electronic music]
