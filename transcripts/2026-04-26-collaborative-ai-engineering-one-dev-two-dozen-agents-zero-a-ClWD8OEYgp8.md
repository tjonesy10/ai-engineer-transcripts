---
title: "Collaborative AI Engineering: One Dev, Two Dozen Agents, Zero Alignment — Maggie Appleton, GitHub"
video_id: "ClWD8OEYgp8"
url: "https://www.youtube.com/watch?v=ClWD8OEYgp8"
upload_date: "2026-04-26"
date_precision: "exact"
duration: "17:43"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3512
---

# Collaborative AI Engineering: One Dev, Two Dozen Agents, Zero Alignment — Maggie Appleton, GitHub

[Watch on YouTube](https://www.youtube.com/watch?v=ClWD8OEYgp8) · uploaded 2026-04-26 · 17:43 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ClWD8OEYgp8-one-developer-two-dozen-agents-zero-alignment))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=0s)** [upbeat music] Okay.

**[00:15](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=15s)** Are we all good? Right. Uh, so yes, this talk, uh, is called, uh, One Developer, Two Dozen Agents, Zero Alignment. Uh, this is the case for why we need collaborative AI engineering.

**[00:25](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=25s)** So first, a very quick intro. I'm Maggie. I work, uh, at GitHub as a staff research engineer. Uh, at least that's my title. I'm actually a designer back when that was, like, a separate thing to engineer.

**[00:34](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=34s)** Um, and n- Next is the labs team within GitHub, so we work on kinda more experimental risky bets than the rest of the organization. We like to call it the department of fuck around and find out. [laughing]

**[00:44](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=44s)** Um, and like everyone else, we are, of course, trying to shape new developer agentic tools.

**[00:50](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=50s)** So I think this is what many people think peak developer productivity looks like right now, right? [laughing] This is, like, a wall of terminal-based coding agents all running in parallel on one person's machine.

**[01:03](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=63s)** I like to call this the one man, two dozen Claudes theory of the future. Uh, so the promise that we're given here is that one person with a fleet of agents will do the en- work of an entire team of developers.

**[01:16](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=76s)** The main problem with this dream is it assumes that software is made by one person. All of these tools are single player interfaces, and they focus on scaling up the work of the individual.

**[01:26](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=86s)** But there is limited value in scaling up one individual because software is not made by one person in a vacuum. It is a team sport, and everyone building it needs to agree on what they're building and why.

**[01:38](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=98s)** Believing individual productivity leads to great software is nine maybe-- nine women make a baby in one month logic. [laughing] Uh, more individual output doesn't solve problems that require communication and coordination.

**[01:50](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=110s)** It makes them worse. And implementation is rapidly becoming a solved problem, right? Probably everyone here believes that. Uh, writing code is now fast, it's getting cheaper, and quality is going up and to the right.

**[02:03](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=123s)** The hard question is no longer how to build it, it's should we build it? Agreeing on what to build is the new bottleneck, so everyone on your team needs to be involved in asking, are we making the right thing?

**[02:15](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=135s)** Are we spending our energy in the right place, and how do we have the most impact? When production is cheap, opportunity cost becomes the real cost. You can't build everything, and whatever you pick comes at the cost of everything else.

**[02:30](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=150s)** Anyone who ships software on a team knows that this isn't a new problem. Um, alignment has always been a bottleneck, but agents have made the cost of not being aligned as a team much, much higher.

**[02:42](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=162s)** What makes it worse is that all our coordination tools are still from another era. So GitHub, Slack, Jira, Linear, and the like are, as they currently stand, are not designed for the agentic development world.

**[02:55](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=175s)** We are funneling masses of agentic outputs into platforms that were built for an outdated way of building software. Um, he-- I know-- Like, I work at GitHub, so that might sound heretical for me to say, um, but I promise it's not controversial.

**[03:09](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=189s)** There are very few people internally who believe that the PR and the issue are the future of software development, and there are lots of us inside the machine trying to explore what comes next.

**[03:19](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=199s)** So this is how the development process used to look, right? We had a planning phase, a building phase, and a review phase, and we had all of these touch points of alignment along the way.

**[03:28](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=208s)** And it was slow enough that we had time for conversations in Slack and Zoom meetings, comments on issues and draft PRs so you could discuss the details, and everyone could give their two cents and get advice from expertise across your team and seniors, and catch mistakes, uh, and course-correct if things were going wrong.

**[03:44](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=224s)** But by the time the code was reviewed and merged, the whole team had seen the work, right, happening, and they were roughly on the same page.

**[03:52](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=232s)** But that implementation window has now collapsed. And because implementation is no longer as expensive and time-consuming, we think we don't need to plan as much, so most of those early touch points actually disappear.

**[04:05](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=245s)** And we know the review time for generated code is actually increased, so that creates more points of alignment, but they're actually on the wrong side of the implementation.

**[04:14](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=254s)** The time between logging an issue and an agent opening a PR is now a couple of minutes. The code is so cheap that we don't properly stop to think before we prompt it.

**[04:24](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=264s)** Unhelpfully, most coding agents also have this local plan mode that is completely unshared with other people, so you're not even checking with your team on whether the plan it made is good before you ship it, if you even read it, and so we lose even more alignment points.

**[04:38](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=278s)** This leaves the weight, uh, of all that alignment, um, to sit on the pull request. All those checkpoints now come after the implementation at the end of the process when it's too late, and it's never what PRs were really designed to do in the first place, so they perform poorly at it.

**[04:53](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=293s)** None of our current tools give teams a shared space to discuss plans, gather the right context, and work with agents as a collective.

**[05:02](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=302s)** We're all experiencing the repercussions of this. Going fast without good alignment leads to wasted work, so this is, like, features no one asked for and that don't actually solve real problems, and receiving critical feedback after you finish something that ends up meaning you have to toss the whole thing out, and also coordination debt.

**[05:19](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=319s)** This is when you get really hairy merge conflicts because agents are all touching the same files, or developers even doing duplicated work 'cause they both picked up a thing and tried to finish it in one day.

**[05:28](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=328s)** Um, or as we all know, we all have giant stacks of PRs to review that nobody has any context for and don't even know what's in them. So how do we solve this?

**[05:38](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=338s)** We need tools that help everyone on the team align before the agents start working, not after. That alignment needs to happen constantly alongside the implementation. Planning and building are no longer separate phases, they are now a cycle.

**[05:52](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=352s)** The tools of the future need to bring planning, context gathering, and decision-making and development underneath one roof.

**[06:01](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=361s)** This is especially true because most of the context that you need for alignment and to build the right thing is not in the code base. It's in people's heads.

**[06:09](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=369s)** The business context and the financial resources determine what the correct thing to build is, the political dynamics of who's in charge and who gets to make decisions, the product vision from leaders, the user research insight from designers, and the organization's history and what you've built before.

**[06:25](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=385s)** These all matter immensely when you're deciding what the right thing for your team to build is, and the agents can never discover this context on their own. You need a way to get humans to share it early and naturally without adding process and overhead.

**[06:40](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=400s)** So all of this has been very clear to us on the Next team, um, and we've been building a new research prototype that explores how we might solve some of these problems.

**[06:49](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=409s)** It's called Ace. It stands for Agent Collaboration Environment. Uh, it's not a prime time product yet, so, like, if it looks pretty rough around the edges, it's because it is.

**[06:57](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=417s)** Um, we're about to go into technical preview, and we're going to user test it with a few thousand people. Um, but then we're gonna learn how people collaborate in it and iterate from there.

**[07:07](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=427s)** So here we are in Ace. It probably looks pretty familiar. We're not reinventing any more wheels than we have to. Uh, it looks a bit like Slack, GitHub Copilot, and a bunch of cloud computers had a baby.

**[07:18](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=438s)** So we have our sessions list here on the left, and sessions are where you do work, right? It's a multiplayer chat. It's like a Slack channel. I have team- teammates in here, and I can talk to them about the work we're doing, but I also have my coding agents in here.

**[07:32](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=452s)** Each session is more than a chat channel, though. It is also backed by a microVM, so a sandboxed computer in the cloud on its own Git branch. The changes we make in each session are isolated, so we can work on parallel tasks and instantly switch between them.

**[07:47](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=467s)** If I want to tap one of my teammates on the shoulder and get their thoughts on a feature I'm building, nobody has to stash their Git changes and, like, pull down a new branch or, like, wrestle with local worktrees.

**[07:57](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=477s)** I just jump into their session, and I see what they're doing in a click, and this includes their entire prompting history with the agent, so I have the context about how they got to the current outputs.

**[08:07](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=487s)** Just like a local machine, I can run terminal commands in this session. Here, I'm gonna run bun install and bun dev to get my current project running. And you're gonna see in a minute, uh, my live preview in the browser on the side is gonna pop up when I open the port.

**[08:21](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=501s)** Um, the demo project we have here is a calm version of Hacker News, so it only shows you the top three stories from the last-- or top stories from the last three months, which is a bit more chill than every day.

**[08:30](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=510s)** Um, and I'm going to ask the agent to change the color theme to purple here, and you'll see in a second it instantly appears in my preview, right? It's just running the code.

**[08:38](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=518s)** Uh, and the agent has also made, uh, an automatic commit for me with a nice commit message, and I can open the diffs and see the diffs, all kind of standard things you would expect from coding agents.

**[08:47](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=527s)** So let's say we wanna do some real work. Uh, I have my teammates here in this session with me, uh, and I'm gonna ask Ace to add some additional color themes to my app.

**[08:55](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=535s)** We're going to, um, pick which model we want to use, and obviously it's Opus 4.6, and then Ace is gonna get started. Um, we also have this handy summary brock-- block in the top right-hand corner.

**[09:06](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=546s)** Uh, this keeps me up to date with the latest changes in this session, whether they're from me or someone else, which means I can switch between lots of people's sessions that are running in parallel and always stay oriented about what's happening so that you don't get overwhelmed with the amount of noise and activity.

**[09:21](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=561s)** But the more important thing is I want to talk to my teammates, right? I wanna discuss what changes we're making, so I can ask them what they think of the current changes.

**[09:28](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=568s)** They can spin up the dev server themselves because, remember, we're all working on the same computer in the cloud. This is no problem. We can all see the same preview.

**[09:36](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=576s)** We can all write terminal commands and see the shared outputs. No one is going to say, "This doesn't work on my machine."

**[09:44](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=584s)** So my teammates, Nate and Adan, they're jumping in here. They've taken some screenshots. They're suggesting some alternative features, asking questions. And now what we're about to see is that A, um, Nate is going to ask the Ace agent to make changes in a minute.

**[09:59](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=599s)** Where's Nate? There's Nate. [chuckles] So he said, "Ace, let's add a teal theme too." Um, so I actually kicked off this session, but Nate is now prompting the agent, so this is truly multiplayer.

**[10:08](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=608s)** Both of us are sharing this, uh, coding session. Uh, the agent can also read our whole conversation. That is all input to the prompt, so we can talk about things up ahead and just say, "@Ace, do it."

**[10:17](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=617s)** It'll go do it. This kind of accessible Slack-like interface means that, um, access to a coding agent is, um, brings everyone in who's creating software. So not just developers, but designers and PMs and customer support people can all be in the same conversation, seeing what's happening in real time as a feature gets built.

**[10:36](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=636s)** Because if you're thinking, you know, like, "Why wouldn't we just use Slack for this?" I think it's because Slack is never going to become a fully featured software development tool unless they sincerely pivot from their current business.

**[10:46](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=646s)** Um, so it's never going to have the right primitives, and I really doubt it's going to add them. You know, diffs and terminal commands and that sort of thing is not Slack's business.

**[10:54](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=654s)** Um, we wanted Ace because it's explicitly designed for software development, but it's much more welcoming to other team members than your terminal.

**[11:02](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=662s)** Anyway, we're back to shipping our changes here. We like how this looks, so we're gonna create a PR, um, because eventually all this code does have to go back to GitHub, right?

**[11:10](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=670s)** So we create this PR from directly inside Ace. Uh, we give it a minute, and it's gonna show us the preview of the PR, and then we can click a link that goes to it over here.

**[11:20](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=680s)** In a second, Adan's gonna click. There we go. So there's our PR. All works, right? This is backwards compatible. It has a link back to the Ace session within the description.

**[11:28](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=688s)** Like, people don't all have to be in Ace to use this. You could have a few members of your team in Ace, and the rest stay on whatever else they're using.

**[11:35](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=695s)** And sometimes, you know, you still need to touch code. Like, I do a lot of front-end, and agents are shit at CSS. They never do what I want. So we can of course open our project in VS Code here, um, and we have real-time multiplayer editing because, again, this is just a microVM cloud computer.

**[11:50](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=710s)** Everyone's on the same computer. I can close my laptop on this, and work can continue. Um, my session doesn't die. My teammates can keep prompting Ace, um, and making progress.

**[12:00](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=720s)** We don't have a mobile interface yet, but we're building it. But this microVM architecture means that that will work seamlessly. Like, I don't have to use my phone to somehow SSH into a terminal on my computer.

**[12:10](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=730s)** Computer doesn't need to be alive, and I don't need to go buy a Mac mini to keep things available. I just talk to my always-on agent in the cloud.

**[12:18](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=738s)** For bigger, more complex features, you'll of course want your agent to write a plan. That's a very standard workflow at this point. So here we're chatting about adding, uh, variable timeframes to our Hacker News calm app, and then I've gone ahead and asked Ace to make a plan, which it's gonna do quite quickly.

**[12:35](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=755s)** And so we can go open that plan, right? And here we all are in our plan. I can see my teammates' cursors. We can collaboratively edit it together. We can decide if we like this plan, if it's any good at all, if it achieves our intent.

**[12:47](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=767s)** Um, my teammate Na-Nate here is making suggestions about maybe using a dropdown for the interface instead of a segmented control, and then Idan's come in and updated the requirements, so the agent knows to do that.

**[13:00](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=780s)** Uh, and once we're all happy with the details, we go back to the chat, and we can just say, "@Ace, do this," and it knows what the context is.

**[13:07](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=787s)** So I'm now gonna jump over to our dashboard in Ace. Uh, a lot of the planning and discussion that would otherwise happen in Slack or GitHub or Linear is now happening in our Ace sessions, so we have a lot of access to rich context on what work is underway and can helpfully summarize it for you.

**[13:24](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=804s)** So here it's Monday morning, and I've been trying to remember what I left unfinished last Friday, and Ace is prompting me to keep working on some React hooks I was making as part of a big refactor, which is helpful since I have very crappy human memory after a long weekend.

**[13:38](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=818s)** And from here, I can start a new session, or in this Pick back up section, I, in one click, I can open the session to keep going on my unmerged PR.

**[13:46](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=826s)** I can also see a list of my recently completed PRs and issues to stroke my ego and make me feel productive.

**[13:53](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=833s)** And on the right here, we have a Team pulse section, so this summarizes what my coworkers have been up to for the last couple of days. I can see Nate has been shipping a lobby channel, and David has been fixing access token issues.

**[14:05](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=845s)** Um, there's also a raw feed of recent issues and PRs on this repo, but I personally find the summary much more helpful. Um, one of the biggest challenges of agentic development is that the speed and volume of work makes it really hard to keep up with what your coworkers are doing.

**[14:19](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=859s)** They're now shipping five features a day instead of half of one. This dashboard is our first pass at trying to make agents proactive in bringing that social context to you.

**[14:29](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=869s)** If all your conversations around the code are available to agents, it gives them access to a social information fabric where they can help get you oriented every morning and stay aligned with your team.

**[14:39](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=879s)** They could notify you about decisions being made or pull you into a conversation where someone is about to extend a feature that you originally built.

**[14:47](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=887s)** So this is no longer a bunch of solo, disconnected terminal instances on individual computers. This becomes a living, intelligent environment where everyone sha-shares the same workspace and context.

**[15:00](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=900s)** So all of this is actually about reclaiming time, right? Before coding agents came along, none of us had enough time and energy to make our products the way we wanted to.

**[15:09](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=909s)** I guarantee everyone in this room has shipped software they're not proud of. Maybe you didn't have enough time to do user research or consider design details or think through the implications of your architecture choices.

**[15:21](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=921s)** Um, not because you didn't want to, but because there simply wasn't enough time because implementation took up so much of that time and effort. But we've been gifted a lot of that time back.

**[15:32](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=932s)** We have an opportunity to not just go faster and build a giant pile of the same crappy software, but instead to make much better software through much more rigorous critical thinking and better alignment in the planning stage, by doing more exploration, more research, and thinking through problems more deeply than we could have before.

**[15:52](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=952s)** Agents allow us to scale up ourselves and our teams in a way that, if done right, should lead to better quality software.

**[16:01](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=961s)** I think many people are now realizing that in a world of fast, cheap software, quality becomes the new differentiator. The bar is being set much higher, and craftsmanship is what set you a- what will set you apart from vibe-coded slop.

**[16:16](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=976s)** Um, but craft still costs time and energy. It's not free, and in order to buy the time and energy you need for it, you need to do fewer things better, which requires lots of strong alignment.

**[16:26](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=986s)** There are also more distractions than ever. It's very easy to prompt your way to the wrong thing or to add lots of unnecessary, unhelpful features to your product. I think the dream for me is that we end up with tools, whether it's Ace or others, that create environments where teams can think rigorously together about hard problems.

**[16:45](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=1005s)** Our agentic tools should help us do higher quality work, get aligned faster, and build a few exceptional things rather than a thousand crappy ones.

**[16:55](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=1015s)** Thank you very much for listening. Um, [applause] if you want... Uh, if you do want early access to Ace, we should have it out within a couple of months at the very latest.

**[17:09](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=1029s)** Uh, this QR code will take you to a form where you put in your GitHub username, and then it will give you early access as soon as it comes out.

**[17:15](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=1035s)** Um, you can read more about the GitHub Next team and their research on githubnext.com, and all my work and writing is on maggieappleton.com, and I'll have the slides and notes for this up there in a day or two.

**[17:26](https://www.youtube.com/watch?v=ClWD8OEYgp8&t=1046s)** Thanks. [outro music]
