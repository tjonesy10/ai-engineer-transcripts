---
title: "Develop at Idea Velocity - Jeffrey Lee-Chan, Snapchat"
video_id: "9arM9b7JgOo"
url: "https://www.youtube.com/watch?v=9arM9b7JgOo"
upload_date: "2026-07-11"
date_precision: "exact"
duration: "15:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2700
---

# Develop at Idea Velocity - Jeffrey Lee-Chan, Snapchat

[Watch on YouTube](https://www.youtube.com/watch?v=9arM9b7JgOo) · uploaded 2026-07-11 · 15:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/9arM9b7JgOo-develop-at-idea-velocity))

## Transcript

**[00:01](https://www.youtube.com/watch?v=9arM9b7JgOo&t=1s)** Workshop setup. So, um, [clears throat] there are some people who kind of have, like, never installed OpenClaw, and I wanna kinda get them set up. And then the other people, like, wanna try an experimental thing, which I haven't even fully gotten working, but I think for more advanced people, that'll be cool, um, to get, like, a sort of staging

**[00:19](https://www.youtube.com/watch?v=9arM9b7JgOo&t=19s)** environment and run two OpenClaws. So I think if I'm not, you know, too busy helping new people set up, then I'll try to help people, like, finish debugging the last part, or maybe someone else will get it.

**[00:32](https://www.youtube.com/watch?v=9arM9b7JgOo&t=32s)** Then I think, uh, ten minutes Q&A, ten minutes some more advanced topics, and then just more Q&A. And, uh, probably after every five minutes or so, we can do a bit of few minutes of discussion.

**[00:44](https://www.youtube.com/watch?v=9arM9b7JgOo&t=44s)** So I'll just set some timers to make sure I don't go off track.

**[00:49](https://www.youtube.com/watch?v=9arM9b7JgOo&t=49s)** All right. Let me start. All right, can everyone see this presentation?

**[01:07](https://www.youtube.com/watch?v=9arM9b7JgOo&t=67s)** Yes. All right, cool. Yep. So this kind of describes, like, my setup. Um, I'll just keep it really high level for this part where when everything works, you know, maybe, like, seventy percent of the time, you describe your task, and then what's nice is OpenClaw will have, like, context of memory about what you're talking about.

**[01:31](https://www.youtube.com/watch?v=9arM9b7JgOo&t=91s)** So for example, like, let's say I'm like, "All right, fix this thing."

**[01:35](https://www.youtube.com/watch?v=9arM9b7JgOo&t=95s)** It's a very brief Slack message, but OpenClaw can remember, like, what I've a-asked it to do before. So for example, I'm working on this thing I'm calling a skeptic agent, and it's a custom code review thing.

**[01:47](https://www.youtube.com/watch?v=9arM9b7JgOo&t=107s)** But if I'm like, "All right, fix the skeptic agent," or whatever, right, it kind of knows what that is, which is nice. You don't have to re-explain a lot.

**[01:55](https://www.youtube.com/watch?v=9arM9b7JgOo&t=115s)** Um, I use multiple agents with worktrees. That's very key for parallelization. Uh, CI co-

**[02:06](https://www.youtube.com/watch?v=9arM9b7JgOo&t=126s)** integration. But you can kind of see, you can talk to it and be pretty brief, and then, you know, usually get reasonable outcomes, but sometimes you'll have to debug it.

**[02:16](https://www.youtube.com/watch?v=9arM9b7JgOo&t=136s)** So then it's like, all right, there's some timeout thing. I'm like, "Give it a longer timeout," right?

**[02:24](https://www.youtube.com/watch?v=9arM9b7JgOo&t=144s)** And then I asked it here, like, like, uh, you know, what are the priorities and what we're working on, and I'm reading it here. And then I might have just said, like...

**[02:35](https://www.youtube.com/watch?v=9arM9b7JgOo&t=155s)** I just made code for it, right? So another interesting thing about this is you can kind of see from, like, um, [clears throat] the types of responses I give, they're not that, like, um, special.

**[02:48](https://www.youtube.com/watch?v=9arM9b7JgOo&t=168s)** As in I h- I actually think an agent could replace me. So that's kind of what I'm working on right now to, like, get things even more autonomous, you know.

**[02:57](https://www.youtube.com/watch?v=9arM9b7JgOo&t=177s)** And you, and you'll see this with LLMs, like you're working with them, and they'll be like, "Hey, I've got this thing ready." And I'm like, "Okay, well, run the test," right?

**[03:06](https://www.youtube.com/watch?v=9arM9b7JgOo&t=186s)** Uh, all right, so I'll show the next slide now. Oops.

**[03:17](https://www.youtube.com/watch?v=9arM9b7JgOo&t=197s)** Okay. We'll go into some concepts right now, like what is OpenClaw? So I think what's cool about OpenClaw is it's not just about a particular repo or the code, but more of the concept.

**[03:28](https://www.youtube.com/watch?v=9arM9b7JgOo&t=208s)** So, you know, I've got this cool super diagram, but first concept is frictionless communication. So I know we have other things like Claude Cowork or whatever, but I think they still have a similar concept where it's like, can you, like, easily talk to your AI versus, like, you've got to, um, remote desktop into your computer, or you

**[03:50](https://www.youtube.com/watch?v=9arM9b7JgOo&t=230s)** have to go sit down. So that kind of enables a certain really higher level of velocity. Um, then I think the central axis is very important. So, you know, there, there's a spectrum.

**[04:02](https://www.youtube.com/watch?v=9arM9b7JgOo&t=242s)** Like, I kind of go, like, a little more cowboy, and I give it ac-

**[04:11](https://www.youtube.com/watch?v=9arM9b7JgOo&t=251s)** OpenClaw has these agent orchestrator managers that manage your workers for you. Uh, or sometimes when I want more personal control, I use cmux terminals. So cmux is like a terminal program, but it's pretty good for parallelization and, um, AI development.

**[04:27](https://www.youtube.com/watch?v=9arM9b7JgOo&t=267s)** Then I use the open source framework that I forked, agent orchestrator, to do the workers. And then once it gets to here, this part is, like, not really controlled by me as much anymore.

**[04:37](https://www.youtube.com/watch?v=9arM9b7JgOo&t=277s)** Um, so I'm calling them managed agents, but basically, like, you have a worker that runs Claude Code, and Claude Code itself can run agents, so those can have sub-agents.

**[04:49](https://www.youtube.com/watch?v=9arM9b7JgOo&t=289s)** So once you get to this Claude Code part, right, this part is not exactly my stack, just stuff I use, but this part of the stack I'm changing a lot more.

**[04:59](https://www.youtube.com/watch?v=9arM9b7JgOo&t=299s)** Um, I'll, I'll pause here to see if anyone has any questions or thoughts.

**[05:06](https://www.youtube.com/watch?v=9arM9b7JgOo&t=306s)** Um, can you hear me? So I, I have a question. So- Go ahead, yeah. The, the, the real question is, you know, why, why use OpenClaw versus directly use Claude?

**[05:17](https://www.youtube.com/watch?v=9arM9b7JgOo&t=317s)** So yeah, that's, that's definitely a good question. Um, [clears throat]

**[05:21](https://www.youtube.com/watch?v=9arM9b7JgOo&t=321s)** the reason I use OpenClaw is specialization. So when OpenClaw makes a decision, I want that context to be more about, like, the spec or the goals or, like, the history of what I want in the task rather than the code.

**[05:37](https://www.youtube.com/watch?v=9arM9b7JgOo&t=337s)** And you can just imagine this, right? As soon as you open up Claude, it reads CLAUDE.md files, it reads skills, it reads, um,

**[05:45](https://www.youtube.com/watch?v=9arM9b7JgOo&t=345s)** MCPs. A lot of those things are sort of independent of, like, the actual task. That's more about how to do the task. Um, so imagine, like, twenty-five percent of your context already taken up by implementation versus, like, when you think about OpenClaw, you're like, "Okay-" I wanna think about exactly what I wanna do and how it relates

**[06:04](https://www.youtube.com/watch?v=9arM9b7JgOo&t=364s)** to all the other Slacks Jeffrey has sent me in the last two weeks, and put it all together and give me, like, a reasonable spec.

**[06:16](https://www.youtube.com/watch?v=9arM9b7JgOo&t=376s)** Does every single thing a player does, but it does it without a browser, right? So you could use MCP, which usually is JSON or whatever, or HTTP. Doesn't really matter, actually.

**[06:26](https://www.youtube.com/watch?v=9arM9b7JgOo&t=386s)** And then the final thing is the browser test. So some things, like, are visual. I mean, maybe you could even have CSS tests or JS tests, right? And that kind of goes here.

**[06:35](https://www.youtube.com/watch?v=9arM9b7JgOo&t=395s)** But then the final thing is visual. So I would recommend you, like, try, um, similar approaches to this and be like, "Okay," like, which problems truly needed that human or not.

**[06:45](https://www.youtube.com/watch?v=9arM9b7JgOo&t=405s)** Um, and I think what's kind of cool is, like, every quarter or maybe even every month, like, it improves. So before, like, I had to really manually test a lot because, like, you know, this worked fine, right?

**[06:58](https://www.youtube.com/watch?v=9arM9b7JgOo&t=418s)** But these things didn't work that well with agents, like, last year, like, like a year ago, even six months ago. But now, like, um, agents are pretty good at, like, nailing down a lot of browser tests for me, versus, like, when I started, my agent would have a lot of problems, you know, finding a pop-up and entering

**[07:14](https://www.youtube.com/watch?v=9arM9b7JgOo&t=434s)** a password. Now, no problem. Um, that was a little long, but does that kind of address the theme of your question? Yeah, I think this is good. Good. Thank you.

**[07:23](https://www.youtube.com/watch?v=9arM9b7JgOo&t=443s)** Okay. Keep going. Just, just remind me for all these slash commands. I'll put, um, links here instead. All right, cool. Anyone have any other questions related to some of that stuff?

**[07:37](https://www.youtube.com/watch?v=9arM9b7JgOo&t=457s)** All right. If not, I will go here.

**[07:43](https://www.youtube.com/watch?v=9arM9b7JgOo&t=463s)** All right, so here's, uh, two websites that I've built. [clears throat]

**[07:53](https://www.youtube.com/watch?v=9arM9b7JgOo&t=473s)** Yeah, while that loads, I'll show this one.

**[07:56](https://www.youtube.com/watch?v=9arM9b7JgOo&t=476s)** So this is, like, a AI RPG. Um, what's cool about this is you can... I've got a default campaign, for example. Um, [clears throat] you pick some options. You got a avatar.

**[08:09](https://www.youtube.com/watch?v=9arM9b7JgOo&t=489s)** And, uh, what's cool about this is it builds a custom world for you that reacts to you, so you can, like, kind of say whatever you want, do whatever you want, you'll get a story back.

**[08:19](https://www.youtube.com/watch?v=9arM9b7JgOo&t=499s)** Um, the main difference between playing this versus, like, um, you know, you could just always go into Gemini Chat or, or ChatGPT or whatever is that, um, I have, like, a D&D system.

**[08:30](https://www.youtube.com/watch?v=9arM9b7JgOo&t=510s)** So if you play your own, like, games or novels, like, you kind of just win too much versus, like, with this you'll actually do, like, dice rolls and be like, you know, did the person actually, um...

**[08:42](https://www.youtube.com/watch?v=9arM9b7JgOo&t=522s)** Did you actually succeed in your action or not?

**[08:45](https://www.youtube.com/watch?v=9arM9b7JgOo&t=525s)** All right, so while this is going, I'll also, um, show this thing. Yeah, so this is funny. Um, this website is, like, a multi-AI analysis website. Um, so what I found was, like, whenever I was doing research or, or whatever, I would go to multiple models and I would be like, "What's the answer?"

**[09:03](https://www.youtube.com/watch?v=9arM9b7JgOo&t=543s)** Then I copy and paste them all. I put them into one model. Um, so pretty simple concept, but this does it for you. So usually I like these answers better than, like, asking one model, and I'm like, "Okay, how do I do this workshop?"

**[09:22](https://www.youtube.com/watch?v=9arM9b7JgOo&t=562s)** So I can be like, okay, get the status.

**[09:31](https://www.youtube.com/watch?v=9arM9b7JgOo&t=571s)** Add on to the latest PR now. And, um, what I like about this is it has that sort of vertical tab type of thing, 'cause when you go horizontal, it's really easy to lose track of your tabs.

**[09:43](https://www.youtube.com/watch?v=9arM9b7JgOo&t=583s)** Um, but we've got notifications too. So when this thing is finished or this is finished and I need to look, it'll give me a notification, and I can just focus on clearing the notifications.

**[09:54](https://www.youtube.com/watch?v=9arM9b7JgOo&t=594s)** So here, um, the way I'm using these terminals, usually it's more like a manager rather than a coder. Um, and it's kind of interesting, but it gives you a certain benefit where I feel, I feel like the worker's not biased anymore.

**[10:08](https://www.youtube.com/watch?v=9arM9b7JgOo&t=608s)** So when I ha- when I code with these directly, um, I usually feel like there's a bias where it wants to say things are really working or whatever, right?

**[10:16](https://www.youtube.com/watch?v=9arM9b7JgOo&t=616s)** Versus, like, you know... Um, and I'll show this. One sec.

**[10:24](https://www.youtube.com/watch?v=9arM9b7JgOo&t=624s)** If this had been working in PR 294 by itself, I think it would've been like, "This PR is amazing," like, "We gotta merge it," right? But then this one was like, no, like, there's another PR that should supersede it, and probably we should just close this PR, right?

**[10:37](https://www.youtube.com/watch?v=9arM9b7JgOo&t=637s)** So that's kind of the benefit you get, where the manager has a different context, um, than the workers.

**[10:45](https://www.youtube.com/watch?v=9arM9b7JgOo&t=645s)** Uh, let's see. All right, so this is compacting whatever. So it'll take some time to complete. Don't wanna wait for it, but when it completes, you see these notifications, and I think my efficiency has improved a lot with cmux.

**[10:59](https://www.youtube.com/watch?v=9arM9b7JgOo&t=659s)** Um, I think... Is Austin or someone from cmux here?

**[11:05](https://www.youtube.com/watch?v=9arM9b7JgOo&t=665s)** Yeah, I'm here. What's up?

**[11:06](https://www.youtube.com/watch?v=9arM9b7JgOo&t=666s)** Cool. Yeah, so Austin is, uh, [clears throat] one of the guys behind cmux. Um, you know, big fan of it and I'm not, I'm not paid to say this or anything, but- [laughs] ...

**[11:17](https://www.youtube.com/watch?v=9arM9b7JgOo&t=677s)** big fan of cmux. Uh, I've been using it a lot. I know you can spend a minute if you wanna talk about anything cool about cmux.

**[11:24](https://www.youtube.com/watch?v=9arM9b7JgOo&t=684s)** Yeah. So yeah, one of the creators of cmux. Uh, really happy to have Jeff as one of our power users, um, and also, like, kind of endorsing it for free.

**[11:32](https://www.youtube.com/watch?v=9arM9b7JgOo&t=692s)** Um- [laughs] ... but yeah, lots of, uh, yeah, lots of things that we're shipping. We shipped a Claude Code Teams integration, so if anyone is using Claude Code Teams and wants to actually see what the sub-agents are doing, we'll automatically spawn terminals for that.

**[11:46](https://www.youtube.com/watch?v=9arM9b7JgOo&t=706s)** Uh, we also shipped, uh, cmux SSH. So if you do any SSH work, um, you can use our native cmux SSH to, you know, do your Tailscale, et cetera, um, to other computers.

**[11:57](https://www.youtube.com/watch?v=9arM9b7JgOo&t=717s)** You can even use it to run your own OpenClaw, um, in your Mac Minis. Um, but yeah, just, uh, one of the creators-

**[12:05](https://www.youtube.com/watch?v=9arM9b7JgOo&t=725s)** Please feel free to email me if you have anything that you think is a bug or any feedback, feature requests. Um, I'm always available, and yeah, I just love seeing people using cmux and always wanna take as much feedback as I can to, like, get them as, get them-

**[12:27](https://www.youtube.com/watch?v=9arM9b7JgOo&t=747s)** Okay, so just download that.

**[12:34](https://www.youtube.com/watch?v=9arM9b7JgOo&t=754s)** Yeah. They actually have an app too, so the app might be nice.

**[12:37](https://www.youtube.com/watch?v=9arM9b7JgOo&t=757s)** Yeah. Okay. And then use that to help me get back in and set-

**[12:43](https://www.youtube.com/watch?v=9arM9b7JgOo&t=763s)** Yeah

**[12:43](https://www.youtube.com/watch?v=9arM9b7JgOo&t=763s)** ... set up.

**[12:44](https://www.youtube.com/watch?v=9arM9b7JgOo&t=764s)** Yeah.

**[12:45](https://www.youtube.com/watch?v=9arM9b7JgOo&t=765s)** Okay. Okay, cool. Thanks.

**[12:47](https://www.youtube.com/watch?v=9arM9b7JgOo&t=767s)** All right. Does using the sandbox... It should not. Where would you, um... Have you had, have you run into any troubles, Aaron, about sandbox token usage?

**[12:57](https://www.youtube.com/watch?v=9arM9b7JgOo&t=777s)** Uh, no. I'm just, I'm not technical at all.

**[13:01](https://www.youtube.com/watch?v=9arM9b7JgOo&t=781s)** Oh, yeah, yeah.

**[13:01](https://www.youtube.com/watch?v=9arM9b7JgOo&t=781s)** I have an OpenClaw installed, so I'm just-

**[13:03](https://www.youtube.com/watch?v=9arM9b7JgOo&t=783s)** Okay

**[13:04](https://www.youtube.com/watch?v=9arM9b7JgOo&t=784s)** ... very newbie questions. [laughs]

**[13:06](https://www.youtube.com/watch?v=9arM9b7JgOo&t=786s)** No, no.

**[13:06](https://www.youtube.com/watch?v=9arM9b7JgOo&t=786s)** But I appreciate you-

**[13:07](https://www.youtube.com/watch?v=9arM9b7JgOo&t=787s)** No, no bad questions

**[13:08](https://www.youtube.com/watch?v=9arM9b7JgOo&t=788s)** ... pretty much, anyway.

**[13:08](https://www.youtube.com/watch?v=9arM9b7JgOo&t=788s)** It's all good. Um, yeah. Uh, no, the sandbox wouldn't do that. Um, I think if, if everything's working well for you, you know, keep using the sandbox. For me, I just, you know, don't use the sandbox and so, so far nothing bad has happened.

**[13:21](https://www.youtube.com/watch?v=9arM9b7JgOo&t=801s)** But I think if I had-

**[13:22](https://www.youtube.com/watch?v=9arM9b7JgOo&t=802s)** Yeah

**[13:22](https://www.youtube.com/watch?v=9arM9b7JgOo&t=802s)** ... an external bot, then I would use the sandbox too.

**[13:27](https://www.youtube.com/watch?v=9arM9b7JgOo&t=807s)** You changing the mo- testing a new model, like it'll go down, then I have to figure out how to get it back up again. So I think I want to set up the sandbox because-

**[13:35](https://www.youtube.com/watch?v=9arM9b7JgOo&t=815s)** Oh, sorry, sorry. Um, okay, wait. There's two kinds of things. Okay.

**[13:39](https://www.youtube.com/watch?v=9arM9b7JgOo&t=819s)** The sandbox that most people talk about means, like, they run it in Docker or they, like, have it running in-

**[13:45](https://www.youtube.com/watch?v=9arM9b7JgOo&t=825s)** Oh

**[13:45](https://www.youtube.com/watch?v=9arM9b7JgOo&t=825s)** ... an isolated part of their system.

**[13:46](https://www.youtube.com/watch?v=9arM9b7JgOo&t=826s)** Mm-hmm.

**[13:47](https://www.youtube.com/watch?v=9arM9b7JgOo&t=827s)** But the other one was the one where I made the staging instructions, where I was like, "Oh."

**[13:51](https://www.youtube.com/watch?v=9arM9b7JgOo&t=831s)** Yeah.

**[13:51](https://www.youtube.com/watch?v=9arM9b7JgOo&t=831s)** Okay. So-

**[13:52](https://www.youtube.com/watch?v=9arM9b7JgOo&t=832s)** That's what I'm looking for

**[13:53](https://www.youtube.com/watch?v=9arM9b7JgOo&t=833s)** ... that, that could double your token usage if you send the same work to both of them. If you have two-

**[13:58](https://www.youtube.com/watch?v=9arM9b7JgOo&t=838s)** Got it

**[13:58](https://www.youtube.com/watch?v=9arM9b7JgOo&t=838s)** ... right. Um, but I think the way I would use it is not like that. Like, I think I would do local development, and then I would run integration tests on the, um, sandbox or staging one, right?

**[14:09](https://www.youtube.com/watch?v=9arM9b7JgOo&t=849s)** So I have two of them, and then once, like, everything's good, then I would merge the code and deploy to the production one. Um-

**[14:16](https://www.youtube.com/watch?v=9arM9b7JgOo&t=856s)** I see

**[14:16](https://www.youtube.com/watch?v=9arM9b7JgOo&t=856s)** ... so it wouldn't double your usage, but it would definitely increase it, but then the benefit is you might have some more reliability. So-

**[14:22](https://www.youtube.com/watch?v=9arM9b7JgOo&t=862s)** Yeah. Got it

**[14:23](https://www.youtube.com/watch?v=9arM9b7JgOo&t=863s)** ... I, I made some instructions and I was kind of in the middle of setting it up, but then, you know, it's like competing with the other one, so I gotta debug it.

**[14:30](https://www.youtube.com/watch?v=9arM9b7JgOo&t=870s)** Yeah.

**[14:30](https://www.youtube.com/watch?v=9arM9b7JgOo&t=870s)** But I think, you know, it's, it's worth trying out though, so I add that for more advanced people to give it a, uh, give it a try.

**[14:37](https://www.youtube.com/watch?v=9arM9b7JgOo&t=877s)** Cool. Thanks. Well-

**[14:38](https://www.youtube.com/watch?v=9arM9b7JgOo&t=878s)** Or even if you're not as advanced, if you want it, you know, you can try. [laughs]

**[14:41](https://www.youtube.com/watch?v=9arM9b7JgOo&t=881s)** Yeah, I'm definitely gonna play around. But what, uh, what model do you use? Like, do you have a, something that, like a default orchestrator model and then you, like-

**[14:51](https://www.youtube.com/watch?v=9arM9b7JgOo&t=891s)** Yeah, so-

**[14:51](https://www.youtube.com/watch?v=9arM9b7JgOo&t=891s)** ... say for this, use that

**[14:52](https://www.youtube.com/watch?v=9arM9b7JgOo&t=892s)** ... I mostly use Codex 5.3. Um, I found, I found, uh, GPT-5.4 to just use more tokens. Um, and even 5.3, like, like I, I just get destroyed all the time, right?

**[15:06](https://www.youtube.com/watch?v=9arM9b7JgOo&t=906s)** So I might have to adjust that.

**[15:08](https://www.youtube.com/watch?v=9arM9b7JgOo&t=908s)** Yeah.

**[15:08](https://www.youtube.com/watch?v=9arM9b7JgOo&t=908s)** Um, so basically I use this until, like, this is getting low, and then I just switch to MiniMax, which is not as good, but it kind of gets the job done.

**[15:17](https://www.youtube.com/watch?v=9arM9b7JgOo&t=917s)** Yeah.

**[15:17](https://www.youtube.com/watch?v=9arM9b7JgOo&t=917s)** And then this is more about money than, like, preference, but

**[15:22](https://www.youtube.com/watch?v=9arM9b7JgOo&t=922s)** some, some work I can still kind of just do, um, here, so I don't always have to-
