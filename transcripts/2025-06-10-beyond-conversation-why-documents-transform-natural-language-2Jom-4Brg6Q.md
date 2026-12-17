---
title: "Beyond Conversation: Why Documents Transform Natural Language into Code - Filip Kozera"
video_id: "2Jom-4Brg6Q"
url: "https://www.youtube.com/watch?v=2Jom-4Brg6Q"
upload_date: "2025-06-10"
date_precision: "exact"
duration: "10:57"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1752
---

# Beyond Conversation: Why Documents Transform Natural Language into Code - Filip Kozera

[Watch on YouTube](https://www.youtube.com/watch?v=2Jom-4Brg6Q) · uploaded 2025-06-10 · 10:57 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/2Jom-4Brg6Q-beyond-conversation-why-documents-transform))

## Transcript

**[00:00](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=0s)** Hi, I'm Filip, and I'm the CEO at Wordware. Today, I want to talk to you about what sucks about chat-based interfaces, how documents can actually solve those issues, and how do they lead to, um, background agents that do tasks for you in the, uh, or in the background.

**[00:19](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=19s)** So firstly, let's start with what are the problems with chat-based systems? When I interact with, um, Claude or OpenAI, it all seems very ephemeral. Um, I end up often creating workflows for myself using projects or just copy-pasting stuff.

**[00:36](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=36s)** And in that way, when I'm kind of having these long conversations that I populate the context window, I realize that a lot of these, uh, things in the context window are just like

**[00:48](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=48s)** gibberish and garbage, and so we get context pollution. I also don't get to iterate in a structured manner. If I'm working with artifacts, it ends up that I basically make the context window dirty enough with not being able to, you know, change one sentence that I really want, wanted to make sure that it's precise.

**[01:10](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=70s)** I also sometimes lack another level of forced clarity. ChatGPT often asks me that one particular question around, "Oh, in deep research, what would you like to actually find?" But it never actually asks me in the right way when it's not actually certain about some things, and therefore not forcing me to clarity.

**[01:35](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=95s)** Also, there's a couple more issues about poor version con-control, limited reusability, model laziness. The more the context grows, the less, uh, you know, the, the worse response I'm getting.

**[01:50](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=110s)** Also, chat interfaces don't support any logical grouping or nesting, um, in any way. And we also are interacting with a single abstraction layer. We don't get to see and choose whether we want to specify every small detail of a particular task or just set it up in some way.

**[02:08](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=128s)** Hence documents. Documents are actually the original way of specifying more complex systems. The first, um, product requirements doc that dates, uh, probably to Noah's Ark around three and a half thousand years ago.

**[02:25](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=145s)** Uh, don't check me on that one, however. Uh, and, um, it's the first kind of take, um, on someone explaining a more complex system, uh, to somebody who is not aware of how to build it.

**[02:40](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=160s)** Um, and therefore, um, documents are actually the ultimate way of humans communicating these more complex ideas. And so in that way, we get forced clarity, uh, which is great.

**[02:52](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=172s)** But next problem with chat, and one of the biggest problems with chat is, um, concurrency. Um, we have concurrency of one with all chat-based systems. We need to be sitting there, and we are getting like the, um, inklings of how the future will look like when, um, Manus or Deep Research, uh, are running in the background and

**[03:13](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=193s)** actually, you know, doing things for us. It feels great. It feels great that there's something in the background that's happening.

**[03:20](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=200s)** So now, you know, let's riff off this idea of the background, um, agents that I'm gonna introduce. So we've been doing work and s- computers have been doing work for us, uh, in the background for quite a while.

**[03:35](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=215s)** And, you know, we've kind of created workflows which are kind of handcrafted. You can think of the Zapier of this world. And then we're just barely starting to create specialized, um, agents.

**[03:47](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=227s)** That basically means that at some stage, it k- kind of had an if/else statement that was somewhat fuzzy and it made one or two decisions. And as we can see on this diagram, when the importance of some workflow is high and the occurrence is high, we actually end up using handcrafted workflows.

**[04:06](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=246s)** We're only now entering an area where the general agents, um, are starting to take some decisions, but whenever we have kind of higher importance, we don't let that general agent to, um, kind of enter our life.

**[04:20](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=260s)** So how can we remedy this? Um, we remedy this by introducing a human in the loop. Um, so essentially now, uh, with the human in the loop, the agent can do a bunch of work and we get to approve, reject it, change the way that it's created the end output, or even fix its logic entirely.

**[04:42](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=282s)** Um, they normally react to some kind of implicit or explicit user intent or trigger. So you can think of, of these background agents as being activated by a sent email, sent Slack message, maybe your meeting.

**[04:56](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=296s)** That could be an implicit trigger that you had a meeting with a named, um, party and that party with investors, and that could prompt you to update your CRM.

**[05:07](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=307s)** And with having a bunch of these ambient agents, you end up cr- having to create protocols of how humans and the AIs communicate between themselves. And that basically means that, you know, both humans can control their agents and its outputs, but also different agents can communicate with each other to educate themselves around, you know, sources of

**[05:31](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=331s)** data. An agent, one agent could be communicating with a more general agent around what is in your Notion. And in that way, we'll probably start with a prosumer first, where a bunch of agents are working in the background, but very soon that starts to be about an organization.

**[05:49](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=349s)** And we'll start having organizations which have their own agents and also external agents. And in that way, we might even get agents which manage other humans, which sounds ridiculous at the beginning, but actually, you know, that could be just an agent which creates Jira tickets for all of your engineers.

**[06:07](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=367s)** And in that way, we basically create the graph of the enterprise of the future. I think when I think about these background agents, firstly, kind of working for the prosumer, maybe managing your emails and just making sure that you have more time for yourself.

**[06:23](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=383s)** I think this idea like so naturally represents a bottom-up movement to enterprises, which will be more slow-moving and trying to make sure that all of their agentic tools that these agents need to be using are verified and have the right authority, and they have the right permissions, and they don't mess things up.

**[06:43](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=403s)** So as I am thinking about the future of the agent economy, I think that the stochastic mindset of, like, we need to adopt that because we essentially need to lead with leverage over uncen-uncertainty.

**[06:57](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=417s)** If something that you don't fully get how it works closes you clients and delivers on business value, um, ninety-nine point nine percent of the time, we not gonna care about the fact that we don't understand what's happening in that zero point one percent of the time.

**[07:12](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=432s)** We're just gonna make sure that the impact of the zero point one percent of the time is not catastrophic. Um,

**[07:21](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=441s)** I also think humans will manage a bunch of agents, and that's why taste and intent is so important. Um, you will need to imbue your own personal brand onto agents and take responsibility for their actions.

**[07:34](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=454s)** We'll also need a lot more communication protocols between humans and AI, and also in between agents. The MCP is a first protocol that kind of sets it up, but I think it l-lacks more information about what are the constraints of a particular agent, what are the authority that it needs to, uh, have in order to act, whether

**[07:54](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=474s)** it needs approval from human in the loop, et cetera. Um,

**[07:59](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=479s)** right now, when I think about like kind of humans managing agents, we only see this properly in coding. And in coding, we basically see people who are good engineers, who are good both at IC work and at managing a team of interns really, really, really being able to take the benefit of the AI revolution.

**[08:21](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=501s)** Um, a lot of excellent IC engineers end up saying, "Oh, I d- I don't want to use AI. It's, um, it's actually not that good as people are saying."

**[08:31](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=511s)** And it probably isn't for them, but their bar for, uh, code might be too high. They want-- might want to have everything optimized in the right manner. And in this way, you know, this is the first time where, um, engineers are kind of managing the swarm of agents, and they need to be good at managing in order

**[08:50](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=530s)** to actually distill, um, leverage and distill benefit for their organization.

**[08:58](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=538s)** Um, so just to, just to wrap up, um, I think the concurrency of one of chat-based systems and the pollution you get for playing with them, it almost is like brainstorming.

**[09:11](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=551s)** But after brainstorming, you need to sit down and create a right document to explain what an agent should be doing. This is only needed for repeatable processes. Once you have a repeatable process that you trust and you think will be very useful, you can hook, hook it up to a trigger.

**[09:28](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=568s)** That can be either, you know, a cron job, or it could be, uh, a Gmail trigger, or it could be an implicit trigger. Then that agent is then able to act in the background.

**[09:39](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=579s)** The latency matters a little bit less there and only surface issues to you once it is struggling with something or needs your approval. Therefore, your work is mostly around creating these assignments for the, um, for the agents, making sure that your taste is imbued there, and then approving the results of the work, making sure you trust it

**[10:01](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=601s)** more and more and more as you keep going. In that way, we are creating swarms of agents which are working in the background, and our main job is to swipe left and right as if it's Tinder and approve and edit the results of the work of the agents.

**[10:17](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=617s)** I think from there, the prosumer, um, market is gonna adopt this much more widely, and we're gonna see, um, it slowly entering the enterprise market. And I'm super excited about the enterprises creating most incredible tools, uh, that are gonna be agentic, and they are gonna be used by the state-of-the-art newest models, but the tools are gonna be

**[10:40](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=640s)** the moat. So a very clear progression, uh, for the future. Let's see if it's true. Thank you so much. I'm Filip, the co-founder and CEO of Wordware, and at Wordware, we actually enable these background agents to work.

**[10:55](https://www.youtube.com/watch?v=2Jom-4Brg6Q&t=655s)** Come build yours.
