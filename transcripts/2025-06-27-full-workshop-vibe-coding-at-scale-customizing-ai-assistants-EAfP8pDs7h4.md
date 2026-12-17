---
title: "[Full Workshop] Vibe Coding at Scale: Customizing AI Assistants for Enterprise Environments"
video_id: "EAfP8pDs7h4"
url: "https://www.youtube.com/watch?v=EAfP8pDs7h4"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "1:20:38"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 13284
---

# [Full Workshop] Vibe Coding at Scale: Customizing AI Assistants for Enterprise Environments

[Watch on YouTube](https://www.youtube.com/watch?v=EAfP8pDs7h4) · uploaded 2025-06-27 · 1:20:38 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/EAfP8pDs7h4-vibe-coding-at-scale-customizing-ai-assistants))

## Transcript

**[00:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=0s)** [upbeat music] Okay.

**[00:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=15s)** Uh, thank you. We have, um, Vibe Coding at Scale. It's a talk. I'm gonna give you the expo in a very short version without all the hands-on stuff. So this is whatever, how long this will take.

**[00:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=25s)** And it's all about vibe coding, so we're gonna give fully into the vibes, embrace exponential, and forget that code exists. It is about focusing on the output and not actually on the code, and that's where, where people disagree, like, if I don't look at my code as an engineer, what am I?

**[00:43](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=43s)** Um, and then if... What does even embracing exponentials mean in this case? So, and that's, we're gonna get into that, and, but we're definitely gonna forget that code exists.

**[00:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=55s)** And I think, uh, the, at the Anthropic Conference two weeks ago was a great chart of how exponentially agents run longer and longer and generate more and more code.

**[01:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=65s)** So slowly forgetting that code exists and you wanna review every piece of code, but building trust and adding guardrails to the AI w- is what this talk is about.

**[01:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=77s)** And this vibe coding journey starts kinda initially what pe- most people saw of just like, "I build an app in just one day and I put it online and I made money and I..."

**[01:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=87s)** Then things happened to the app and things got leaked and things were no longer fun. And that c- that's that fun chaos state of vibe coding. And we're trying to move to professional zen, and that initial state is what I'm now terming YOLO vibes.

**[01:43](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=103s)** It's the unofficial wording, but it's all about creativity and speed. And it's a good place to be. It's being, it's, it is instant gratification, it's getting things up. It's about learning.

**[01:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=115s)** It's not about shipping products. But, and so we need to get there.

**[02:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=120s)** Second stage is structured vibes. It's all about balance and sustainability. Like, how do you bring maintain- maintainability, more readable code? Like, things you might actually, somebody in the end might wanna read that code, and you have a handover to somebody else.

**[02:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=136s)** And you wanna have some quality control that what you built is maintainable and not just a throwaway project.

**[02:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=145s)** And lastly, we get to spec-driven vibes. And if you have done anything on Reddit or on blogs in the, in the past, then you, past few weeks, you've probably seen people sharing their kind of best practices.

**[02:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=155s)** "This is how I finally got good value out of AI." And those are, those best practices are emerging, but they bring you that scale, reliability, and velocity that, that comes with that, while still hopefully giving you some speed and gratification along the way.

**[02:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=171s)** But reducing that chaos, while maybe keeping the fun.

**[02:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=176s)** So v- vibe coding initially where we see this outcome first, as I said, it's all about not, you not, don't even wanna look at the code. Like, if you're in an editor, and I see actually people framing their experience in AI editors of a low-code mode.

**[03:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=192s)** So they, they just look at a chat panel and look at whatever comes out of it, and that's the outcome first. It's all about natural language. It's all about just staying in the flow and doing, working with the AI.

**[03:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=205s)** And it's about auto-accepting changes. So until it maybe no longer works, we might wanna undo, but otherwise we just keep talking to the AI. "No, you did this wrong.

**[03:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=214s)** Try again." Um, "Fix it or go to jail" is a very popular one. So you can do, try all kind of... But stay in natural language. Don't, don't be too specific.

**[03:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=226s)** So there is a use case for that, though. You wanna get a sense for YOLO vibe coding for rapid prototyping, for proof of concepts where you just wanna get something out.

**[03:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=236s)** And that's why I actually have a ton of conversations with larger companies who wanna, who start a conversation like, "How can we do vibe coding?" And for them, it's all about getting people who are non-technical to be able to communicate ideas.

**[04:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=250s)** It's about UX people just making a mockup and being able to bring that to a meeting and being able to communicate what they wanna do in the mockup. It's all about learning.

**[04:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=260s)** Like I, we had last, uh, two weeks ago at Build, we ha- they had one hour of vibe coding on stage live. And people build games, and I use Three.js, which I have tried many years ago, but I haven't used Three.js in a while.

**[04:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=275s)** But once I got the code running, I could start getting into, like, how is it structured, how does it make shapes? And I could actually understand technology because I have something working.

**[04:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=285s)** And that's, that's really the power of getting something up and running that, that gives you the technology something hands-on to actually try out. And of course, personal projects. So, um, unsure how many of you had sit, sit down with somebody who's non-technical and showed them vibe coding and just build a wa- your water tracking app, or you

**[05:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=302s)** build something with your kids. There's all kind of personal projects you can now finally solve over the weekend thanks to YOLO vibe coding.

**[05:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=312s)** So let's do some YOLO vibe coding. This is, uh, AI generated, so the, the images do reflect the vibe. So this is really about voice input, relaxing. I guess coffee is in there as well.

**[05:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=323s)** But let's get it going. Um, okay. So in VS Code for YOLO vibe coding, we're gonna start with an empty VS Code. So hit Command, Shift, N.

**[05:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=339s)** Insiders. Sorry? Are we supposed to use Insiders in VS? I might show off Insider stuff, but all of what I'm showing is also in Stable. If you have Insiders, use Insiders.

**[05:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=347s)** Insiders is the pre-release version of VS Code that ships on a daily basis, like Firefox Nightly, uh, Chrome Canary, Dev, where it ships nightly.

**[05:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=359s)** So on your left side, you will have no folder open. On your right side, you will have Copilot open. Everybody got this?

**[06:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=369s)** Raise your hand. Cool. Awesome. [laughs] So, um, who has used agent mode? Just checking so I not have to explain everything. Okay, cool. So agent mode, uh, the probably the default you wanna have set, and default with setting.

**[06:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=385s)** Um, Claude Sonnet 4 is great at front-end stuff, so for me personally, my, my favorite. Is it big enough? Yeah.

**[06:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=393s)** And now what's interesting, so just one, one quick tour of how we're gonna do vibe coding is, there's actually this interesting setting here. Is this zooming? Yeah. Is New Workspace in VS Code.

**[06:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=406s)** And for this first round of vibe coding, I want you to go into this tools picker down here and actually disable scaffold new workspace. 'Cause it will help you scaffold your workspace, but it will lower the vibes if you're just trying to do HTML coolness.

**[07:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=425s)** So how do you get to that menu? Oh, yes. Uh, tools picker down here.

**[07:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=430s)** That's the little one. Uh, how to get into this menu, there's a tool- Ah. This tools picker. Okay. [speaking faintly]

**[07:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=439s)** Uh-oh. [laughs] Yes. It might be in a dif-- it was in a different spot before. Um, if you don't see, check that you're in agent mode. Otherwise, you don't have tools.

**[07:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=449s)** Oh, okay. [speaking faintly] Yes. That's right. Yeah. Okay. First step, into the panel is switch to agent mode down here. It should-- might be in Ask by default. Yes, it is.

**[07:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=460s)** Cool. And then second step, go into the tools menu, which only appears in agent mode. Soon, agent mode's gonna be default and this whole "Where is my, my tools picker?"

**[07:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=473s)** is less of a problem. Okay, so n- and then what you wanna uncheck is this new section.

**[08:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=482s)** And we're gonna check out new- MCP server and install extension. Yes. Do you see nothing? And I see those two items and nothing else. That's not enough. I, I see more, more of you see.

**[08:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=493s)** Um, you might be... Yes, I think that's fine. Let me just-

**[08:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=499s)** Let me check Insiders ahead. Shoot. Or it's not Insiders. Okay. Good. Insiders. [laughs]

**[08:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=505s)** Yes, uh, anyway, this is actually... It's very recent and we're actively working on that, so keep it, keep it checked. It's fine. So let, let's actually use it. Um, let's start with our first vibe coding using New because it's so hard to disable.

**[08:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=516s)** And the way we're gonna do this is, um, create a, uh, let's do React Vite. And that first lesson for vibe coding, use stacks that are kind of popular in front-end where the AI doesn't have to reason too much and make wild guesses.

**[08:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=531s)** So React and Vite are good ways to run a project. Um, website that for what do we do? Um, hydration tracking.

**[09:04](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=544s)** Water hydration, water consumption app. Simple and big accessible UI following, uh, what do we tell the AI to make it really beautiful?

**[09:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=559s)** We tell it, uh, I like to tell it Apple design principles.

**[09:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=567s)** You can infuse it with whatever design sense you have. Mine is just make it look pretty, which always helps somehow adding, adding that extra. So Vite water tracking hydration, and that's really it.

**[09:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=579s)** So we don't give it any constraints. We don't tell it how many buttons, like is it mobile friendly, is it not mobile friendly, is it, um, what CSS language to use.

**[09:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=589s)** Uh, I might actually not do React Vite, but might-- Oh, yeah, let's do that with Material then. With Material,

**[09:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=596s)** Material design. So yeah, now we got the stack, we got a design direction, and we tell- told it to make it pretty. Okay.

**[10:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=608s)** And then hit Run. So we're now in, in a no folder state. So what's first happening, it's gonna tell us to empty-- to open an empty folder. E-everybody got that in their flow?

**[10:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=619s)** Okay. Just gonna hit Continue. Now it's gonna actually ask me to open a folder. We're gonna make a new folder, vibing at

**[10:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=630s)** AI Engineering. Put that anywhere where you put your stuff, where you put your code. And now it's actually opening a new folder, and it's gonna continue to set up.

**[10:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=644s)** And to explain a bit what's happening here, so this is using the new command. A new command is, is optimized for creating projects from scratch, which if you look at the internet of how people evaluate [laughs] AI coding tools is what every second person does.

**[11:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=660s)** Can it make me a water tracking app? Can it make me a movie database app? And so we optimize for this flow, but also it makes for this nice vibe coding from scratch, because everybody struggles with what is the right stack, how do I get started, and this is what this is here for.

**[11:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=677s)** Uh, we got the latest, so we c- we can now review the commands. And this is maybe where we do the first tweak of our settings. So if you go into Settings and search for Approve, you will find the Auto Approve.

**[11:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=691s)** And that's the first rule of vibe coding. As we said, we, we don't wanna look at code, and we just wanna have the AI do stuff. So

**[11:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=701s)** what you can do, in my, my case, I'm gonna actually go to-- over to Workspace, from User to Workspace, and that means that setting is only set for this workspace, which is the safest way to use this setting.

**[11:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=712s)** So use with caution. I'm gonna auto-approve, which means all of these Continue buttons won't happen anymore, and we're just gonna get results. So check that box, close it again, and we can hit Continue here.

**[12:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=728s)** This is using Vite. This is fine. Now, now we're gonna stop worrying about the code, uh, but I can still read the plan. So install Material UI dependencies, create hydration tracking, Apple-inspired design, and project structure.

**[12:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=742s)** So it's running commands. Um, why are there still files already in here?

**[12:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=749s)** Okay, cool. Skips. What did it create? Oh.

**[12:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=766s)** Where's the music coming from? Because I already did something. Cool. Okay, we're on... Yes, keep going.

**[12:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=775s)** In this case, it tried to create something, and then it ran another terminal command. Keep going. That's fine.

**[13:04](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=784s)** Is it doing stuff for you? Do you see things popping up?

**[13:07](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=787s)** Where was the auto-approve setting?

**[13:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=789s)** I can't find auto-approve.

**[13:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=791s)** Oh, the auto-approve?

**[13:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=792s)** It d- it doesn't look like it's in the-

**[13:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=795s)** Under Code Insiders settings.

**[13:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=798s)** It's not Insiders. I'm not using Insiders. I guess I could be.

**[13:21](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=801s)** Oh, wait. Did we-- I thought it was in the last version.

**[13:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=803s)** Well, Insiders could-

**[13:24](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=804s)** I have Insiders. I just haven't switched back to it.

**[13:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=806s)** Okay. Okay.

**[13:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=808s)** Well, I couldn't find it either, and I even went into Code Insiders, the dropdown.

**[13:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=813s)** Okay.

**[13:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=814s)** It wasn't in non-Insiders, though. Was it?

**[13:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=817s)** Uh-

**[13:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=817s)** Let me, let me check in VS Code Stable.

**[13:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=819s)** Here, wait. On here? This should-

**[13:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=820s)** Uh, show Status Bar. Yeah, that's my, my problem of not being enough in Stable. I shouldn't run workshops. [laughs]

**[13:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=830s)** Then-

**[13:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=830s)** There you go.

**[13:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=833s)** Where is it? Wait. Why is that different than what came from Jesus?

**[13:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=838s)** So you found it in-

**[14:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=840s)** Yeah.

**[14:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=840s)** Inside-

**[14:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=841s)** Thank you so much. It-- There's two ways to get to the same thing, but it's a different menu. But it looks the same.

**[14:06](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=846s)** Oh, just-

**[14:07](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=847s)** Anyway. Yeah.

**[14:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=848s)** The settings?

**[14:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=849s)** There's settings from the bottom and settings from the top, and they're not the same.

**[14:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=853s)** Wow.

**[14:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=855s)** Okay.

**[14:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=856s)** I'm happy to go figure that out later.

**[14:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=858s)** There's settings up here.

**[14:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=859s)** The one, the one-

**[14:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=860s)** I used the gear, I used the gear symbol from the bottom.

**[14:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=863s)** Yeah.

**[14:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=863s)** It didn't work. But anyway.

**[14:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=865s)** The settings from the-

**[14:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=866s)** He, he got in the top bar.

**[14:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=868s)** If you hit-

**[14:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=868s)** Okay. Where's the other one?

**[14:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=871s)** Like the one in the-

**[14:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=873s)** Oh, in the other setting? Yeah. Yeah, I have customized my UI too much as well. [laughs] Cool. Question.

**[14:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=880s)** Is there a way for this to run... I know it keeps telling you to run this main terminal, but like Cursor, it, it gives you the capability to actually have it run.

**[14:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=893s)** Yes, that's, that's what we... I think I should have said auto-approve before, so it's active for the chat session. But this is the setting I just showed is the, is the auto-approve.

**[15:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=900s)** So you, you... All the Continue buttons are basically gone, and it just auto-approves.

**[15:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=905s)** So it's running code from a session then, is that correct?

**[15:07](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=907s)** Yeah. Yeah. And for MCP tools, we actually do have dropdowns to allow, always allow for session and always allow for workspace and/or not always allow. So there's some more fine-grained things we're rolling out to more tools.

**[15:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=922s)** But for-- Yep.

**[15:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=923s)** It still prompts you to continue when it currently-

**[15:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=925s)** Yeah, I think it's the auto-approve is not applied to the current session. That's... I, I showed it too late. I should've done it the other way around.

**[15:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=934s)** Okay. We got some material design coming in,

**[15:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=937s)** and this is where you need to get your coffee and just wait. Hopefully. Mm. That's a good idea. Let's do that. Okay, uh, open your window. [laughs]

**[15:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=951s)** Um, okay. What, what prompt did we use? Create a Vite. So okay, now do, in the new window, gonna do auto-approve first.

**[16:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=961s)** Um, ap-approve. [laughs] Auto-approve is already on. That's good. Um, this is another window now, and we're gonna do the same thing, and we're actually gonna use material design. I guess Ant is still out there, right?

**[16:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=974s)** Ant? Or Fluid. Fluent. That's the Microsoft one.

**[16:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=980s)** Let's see what that looks like. Again, it's gonna prompt me for a folder.

**[16:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=986s)** Um, vibing at AIE two. And this is, I think, one of the key takeaways, like trying out different ways to get to the same result is where vibe coding really shines, is...

**[16:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1004s)** Continue. It's just trying... I, I had really big success of just like what are different sign-up flows that we can create? Like create three different versions of this design to explore what this could look like.

**[16:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1017s)** Okay, it installed. It's updating the next in the, in the One Script, and that's where it gets confusing. If you have multiple open now at the same time, you gotta figure out what's running what.

**[17:07](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1027s)** And now this flow actually over here runs without any confirmation. So we, we set auto-approve in a correct order.

**[17:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1034s)** Then it's now just creating Vite, installing, installing Fluent.

**[17:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1043s)** You notice that it got the wrong Fluent because there's a, there's a dependency. Now it's fixing those.

**[17:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1049s)** Can you show one more time how to get to that auto-approve setting?

**[17:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1055s)** Yes. So the way, um, I, I do Command comma is the quick way, so I don't use menus. I should use menus. Um, so you go up here. I have my settings up here.

**[17:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1067s)** Most probably have them on the other lower side. And you go in here and go into Settings, and this sh- is what it should look like.

**[17:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1076s)** Do your settings look like this?

**[17:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1079s)** Yeah.

**[17:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1079s)** And then if you look for Approve... Sorry, can't type. Auto-approve.

**[18:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1088s)** Do you see it? It might be Insiders.

**[18:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1094s)** It's all a blur. We're shipping on a monthly basis, and I thought we tweeted about it end of last month, so.

**[18:24](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1104s)** So you found it? Okay.

**[18:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1110s)** I guess the future of... Sorry. What I was... To me, this is a little slightly scary because auto-approval, basically, like I'm just gonna run it-

**[18:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1118s)** Yeah

**[18:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1118s)** ... where... I, I'm not trying to compare products. I, I, I'm just used to, I really wanna use this and I wanna stop paying for GitHub. Um, but the challenge is that auto-approve is like, "I'm just gonna do this."

**[18:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1131s)** Yeah, yeah, yeah.

**[18:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1132s)** And this one's like, "Hey, would you like me to run this?" And then you say yes, and it does that work for you, right? So-

**[18:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1136s)** Yeah

**[18:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1137s)** ... I'm looking for that in between, but right now it's like quite binary.

**[19:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1141s)** Yeah.

**[19:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1141s)** It's gonna either run it or it's not.

**[19:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1142s)** Yeah. The good thing, the person who owns the AI terminal integration just came back from paternity leave, so we're back on the game to work on it. [laughs] But the, um...

**[19:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1152s)** There is definitely... W- we've been looking at how to allow specific terminal commands, and that's how most tools do it. But if you think about the scary parts of chaining and running multiple commands in one command, so terminals are not as predictive as you would think in how you can easily allow list things.

**[19:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1170s)** So if you're mostly thinking about the how to do it right, right.

**[19:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1177s)** Okay, now we've got two vibe coding sessions going on here. Hide this one. This is not, this is for tomorrow.

**[19:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1184s)** This vibing is happening. So you see it, it creates an App.tsx, it creates an App.css. It also creates Copilot instructions. Uh, who's been using Copilot instructions before? Yeah, so that's, that's one way this out-of-the-box experience just does things for you.

**[20:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1201s)** It, uh, comes with instructions baked in, which is nice. It understands which stack you're using that's mostly bounded. It already captured my design principles that I eloquently put in, "Please make it look like Apple."

**[20:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1214s)** And now it's actually, there's a clean, minimal, intuitive interface, consistent UI, and everything else.

**[20:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1222s)** Uh, it broke down the technical stack, even things I haven't mentioned like CSS and responsive design. So it calls out some of the assumptions that AI will fill in if you give it a high level task.

**[20:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1236s)** Okay, this is still working on the index.css and the other one is working on the HTML file.

**[20:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1246s)** Yeah.

**[20:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1246s)** How do you get it to create the instructions file for that?

**[20:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1249s)** It would just do it for you. It would usually do it as it creates the project. I haven't typed anything else so far, and we're just, we're just vibing. [laughs]

**[20:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1259s)** There should be a file called instructions.

**[21:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1261s)** It, um, here created one.

**[21:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1265s)** Or a page.

**[21:06](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1266s)** Let me see if it created one both.

**[21:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1268s)** I didn't see that.

**[21:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1269s)** Okay, there we go.

**[21:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1270s)** Oh, each rep.

**[21:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1270s)** Our first app is done. [laughs] Hydration Tracker. Stay healthy, stay hydrated. Today's progress, we're on a quick add, five hundred milliliters. And it went with metrics. Isn't that beautiful? [laughs]

**[21:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1285s)** Just how I wanted it. Maybe it got my accent, I don't know. Um, we can do plus, minus.

**[21:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1291s)** It's interesting how mine looks different.

**[21:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1293s)** Yeah, I know. So does, does everybody looks as nice as mine?

**[21:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1298s)** Do you already see yours? [laughs] Okay. [laughs] Yeah. Yours better? [laughs]

**[21:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1305s)** Yeah. That's... This is like a very wide open vibe coding workshop. Um, I ran these a few times, and this is probably one of the nicer ones, so. Um, but it's also, I like actually running these with different models and getting a sense of how good each model is at design and having design sense without me telling

**[22:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1323s)** it how to do everything. And Claude is definitely usually rocking the, the icons. It got the colors really nicely. So, uh, that's been great. This is a really nice app.

**[22:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1336s)** So now next on, because we're visual, like we haven't even checked the code. We haven't read the CSS. We haven't looked at the TSX. Like is this still doing, which is doing functional programming.

**[22:24](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1344s)** Like how does it handle state? I, I don't, I don't care. It works. So now you can actually do a new feature we landed. You can now say,

**[22:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1355s)** "Work visually." So I can now say this header up here, I don't know what it's called, like whatever progress indicator. Um, let's make this,

**[22:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1366s)** uh, more animated. Adding particles maybe. That's good. So mui-paper. So this is all... Is this material design? This is material design, yeah.

**[23:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1382s)** So did you copy the component name?

**[23:04](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1384s)** I didn't. I hit Start down here. Uh, if you have the browser preview open.

**[23:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1388s)** Yeah.

**[23:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1389s)** Did it open for you all? Cool. So this is, um, to point out two features. So one is in this flow, at some point, it basically started the task.

**[23:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1400s)** It did npm run dev. And then the next step it did, it opened Simple Browser. And Simple Browser is this VS Code in-browser preview we have.

**[23:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1412s)** And it will just, um, what we're injecting here, what just went away, is a little toggle you can now use to select specific elements that we then attach as a visual referents, reference and as CSS into the current chat.

**[23:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1426s)** So if I scroll back down here, I see what's being attached. I actually, I actually click it. So everything you see under Message is in the context. The element screenshot somehow didn't, didn't make it through.

**[23:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1439s)** Uh, but this one made it in, and that's basically the, the CSS description and HTML of the element we attached. So I didn't have to describe the element where it sits, it just did it for me.

**[24:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1452s)** Okay. Ran into snags. We don't care about that. Let's check the other one. Ooh. [laughs]

**[24:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1459s)** Number two, fluent design. Uh, this is what it came up with.

**[24:24](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1464s)** It's a little bit plain. Um, this is sad.

**[24:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1470s)** Okay. At least it has a goal reached, that's nice. Um, and it has recent entries too. It, it made similar assumptions on what we want. So feature-wise, it somehow got to the same conclusion, but design-wise, uh, this is definitely more corporate.

**[24:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1486s)** Um, yeah. So that's the simplicity of vibe coding and using the new tool out of the box. Uh, if you are an Insider, so you can disable new tool, it's easier to do, like, a single file HTML thing, 'cause new tool is definitely biased towards using npm and installing packages, so it always ends up a little bit

**[25:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1505s)** more, um, complex.

**[25:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1509s)** Do you work with, do you work with the Insiders too at all?

**[25:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1513s)** Yes. Basically the team I work on. So I-

**[25:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1515s)** Okay.

**[25:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1515s)** Hi, I'm Harald, I work on VS Code. [laughs]

**[25:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1518s)** Sorry.

**[25:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1519s)** Yeah.

**[25:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1519s)** It'd be really cool to understand when you open up a new Insiders, what are the new things that just changed different? Like, like a, like a quick diff somehow.

**[25:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1527s)** Like, someone could show me, like-

**[25:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1528s)** Yeah

**[25:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1528s)** ... I have them both on my machine.

**[25:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1530s)** Right.

**[25:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1530s)** And I use them both, but then I, like, fall behind a couple days back. It's like, what are the new things and why it should be used in Insiders?

**[25:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1537s)** What's-

**[25:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1537s)** Yes. So the, the best way to stay on top of what's new is, so we, we do... Actually right now, this week, it's testing week and we're writing our release notes.

**[25:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1545s)** So the release notes are usually capturing everything that's new. But for Insiders it's hard because it's coming out every day, so it's hard to s- point-

**[25:54](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1554s)** So we should make an AI summarize it.

**[25:54](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1554s)** That's a great idea. We're gonna make an MCP server that summarizes what landed.

**[25:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1558s)** Just summarize it.

**[25:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1558s)** Yeah. Yes, I like that. I like that. I like that.

**[26:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1560s)** Yeah, yeah. Tell people what's new in the day, every day.

**[26:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1562s)** Let's, let's do it for the next, [laughs] next demo.

**[26:04](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1564s)** Yeah, the next vibe coding.

**[26:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1565s)** Next demo. Okay. So what do we have in our YOLO vibing toolbox? We have the agent, um, which sometimes is hard to find. Now you're all on the agent, so that's great.

**[26:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1575s)** It's all about, um... Actually didn't show that. But I could have shown that. It's different panel styles. So if I go back here, um, you can actually move this into the editor,

**[26:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1590s)** which is nice. So some people like that, more space for your chat. Um, you can also...

**[26:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1598s)** If I go back into my panel.

**[26:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1600s)** What did you do to-

**[26:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1601s)** Oh, uh, I moved int- in- into a dropdown here, and you can move your chats into here. So you can have multiple chats, and they actually have names, so it's easy to go back and forth.

**[26:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1610s)** You can put them in parallel to your code, so you can use all the, like, window management things.

**[26:54](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1614s)** Can you run them in separate windows?

**[26:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1615s)** Yes. Wait. How did you know? Um. [laughs]

**[27:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1620s)** I'm gonna test.

**[27:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1620s)** Okay, where do we go? A new window.

**[27:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1622s)** Monitor people.

**[27:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1623s)** There you go. Now you have a chat in its own window. You can put it on your own monitor. So feature request accepted. And you can actually pin it on to be top.

**[27:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1633s)** So now if I run this, and I can close this, uh... Oop. Let's move that away first. So I can accept this. This we are gonna keep. And I close it,

**[27:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1647s)** and then close the other one. [laughs] And now we have the output, and we can just move our chat across and fully focus on the exponentials

**[27:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1657s)** that are happening in this window. Yeah. So that's one way you, you can really manage

**[27:42](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1662s)** the space how you want it. Uh, new workspace flow we showed, so it's really this optimized CLI first. You have a question?

**[27:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1672s)** About the voice dictation part.

**[27:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1672s)** Okay. Okay. Yeah. And then voice dictation I haven't shown. Uh, who has tried voice dictation in GitHub Copilot already? Okay, magic moment of,

**[28:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1682s)** um... Add a dark mode, please. And maybe give it a cool name that works with a younger audience who needs to drink be- more... Or maybe my kids.

**[28:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1698s)** Make it for kids. So a little more kids friendly. Thank you. Bye. [laughs]

**[28:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1707s)** Okay. So, um, Command + I is actually the default shortcut. Um, it's, it's a local model, which is great for privacy, and it's really fast, uh, it's accurate. And there's an option as well if you, when you use command, uh, voice input, that it also reads back the text, which is great for accessibility.

**[28:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1727s)** And yeah, by using just your voice, you can now finally don't put that coffee down and just keep, keep vibing. Uh, there's a Hey Copilot as well [laughs] I think we did at some point, which I haven't used in a while.

**[29:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1742s)** Okay. Uh, I said all that. Keyboard shortcuts. There's a keyboard shortcut if you wanna customize it to actually hold down while you talk and then let go.

**[29:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1752s)** Uh, visual context I showed, attaching, it's great for wireframes. The editor preview gets hot reload, it just works. And you can attach the elements using that little send button.

**[29:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1763s)** And then auto-accept. I showed the auto-approve tool. There's also an auto... Or tool, a auto-approve tool setting. And there's also an auto-accept after delay. If you don't have that on, I love auto save.

**[29:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1775s)** That's a great VS Code feature that's already working. Um, basically after delay or after focus change, it will just save it for you. And what I haven't showed, let's see if this, this works here, is the undo button.

**[29:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1789s)** Is this still going? What is this one doing? I forgot. Um, oh, this is adding the particles. Cool. It still worked on that. Good for Copilot.

**[30:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1801s)** Okay. Got stunning animations. That's great. That's what I wanted.

**[30:06](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1806s)** Is it doing it now? So let's keep. [gasps]

**[30:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1811s)** It does animate. Nice. Particle. [gasps] Nice. Look at, bubbles. Okay. Um, I don't like it.

**[30:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1820s)** Oh.

**[30:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1820s)** Undo, up here. Uh, those are basically our, our checkpoints. Uh, there's a new checkpoint UX coming, but... Because I have many people saying to me, "Oh, you don't have checkpoints, I can't undo stuff."

**[30:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1830s)** But if you already accepted stuff, or if you wanna go back to something, like this is... I li- like these particles, but for, for v zero... Oh, this is beautiful.

**[30:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1839s)** I love it. Uh, we don't need that, then you can also bring that back. Just need to see that again. That was really nice. [gasps]

**[30:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1847s)** Okay, so [chuckles] for people who don't like particles, we can now undo, and it's now back to the original version. So it, it has stages for each of the,

**[30:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1857s)** of the work it did, and you can easily go back and forth to see the before and after as well.

**[31:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1862s)** Yeah. But in vibe code, you don't wanna look at the code because we don't look at the output. [laughs]

**[31:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1869s)** Okay, um, that's the YOLO toolbox. And I think as I mentioned before, you wanna try it out just to get an idea of the AI. Like in my case, I mentioned I like getting a sense of how good AI is at design.

**[31:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1882s)** Like, can I just give it wide tasks to explore a space, and it'll, like, come up with something interesting, or do you need to... How detailed do I n- do I need to be?

**[31:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1889s)** When does it make mistakes? If I give it a general task, maybe about Java, where it's, uh, not as good at, like, what will it do? Um, next one is known frameworks.

**[31:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1899s)** We went with Vite, Material Design, things that are kinda off the shelf and haven't changed in a long time, uh, f- in, in a large scale. So you wanna use something that's popular and have- has been consistent.

**[31:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1912s)** And lastly, we use it as a whiteboard. Um, we show it as just attaching a visual element, change this, add some particles. Um, it's really about not being-- becoming too attached with whatever you're working on, but being, um, able and willing to throw it out and start from scratch if things go wrong.

**[32:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1933s)** Structured vibe coding is this middle stage. Tries to balance the YOLO, the fun and chaos, with a more structured approach. And there it's, um, I think it's the biggest impact I see from talking to customers on, like, "This is, this is how vibe coding can work for us.

**[32:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1952s)** This is where we can bring somebody te- non-technical in, give them a good starter template that has a consistent tech stack, that comes with clear instructions for the LLM and how to work on it and keeps it in its actual guardrails, and already brings in some custom tools that bring in expert domain knowledge or internal knowledge that

**[32:54](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1974s)** you would need to work on this code base."

**[32:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1977s)** And that's really kinda YOLO on, on guardrails. Uh, it's faster and gives you more consistent results, so you don't end up with something, "Oh, it used Material Design, but it should have used Fluent," or, "It used-- should have added dark mode and should have been responsive."

**[33:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1991s)** All of that can already be baked into the instructions.

**[33:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=1996s)** So I see a lot of companies bring that into their bootstrapping for greenfield projects. So we have something, and you can-- oftentimes it's, uh, you go into a meeting, and you have a product that looks already finished because you vibe coded it with your go-to stack.

**[33:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2009s)** It uses your internal design system, so it already looks way more polished.

**[33:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2015s)** And the last piece, I think, out of mainstream workloads is where YOLO, by default, will always bias towards whatever is, like, top of the training stack. With this one, you can then customize it further down to internal stacks, internal workloads, internal deployment infrastructure that makes it work better.

**[33:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2036s)** So let's do structured vibe coding. This is now-- The image, as I, I explained, it now has wireframes and, uh, more charts, so that's what makes it more structured.

**[34:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2049s)** There we go. It's open. So what I'm gonna do now, I think I'm gonna push this...

**[34:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2057s)** Oh, is this still running? Let's see if this runs. I did create this vibe coding, so I do have another one that I can share. Just look at this one, and I'm gonna push it

**[34:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2074s)** to GitHub. This goes through. It can be fine. Um, cool. Front end vibes. Perfect. Um,

**[34:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2085s)** this is all vibes, so we're gonna make this live. Um, this is commit.

**[34:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2091s)** And then-

**[34:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2092s)** Commit

**[34:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2092s)** ... uh, yeah. Oh, yeah, mi- missed this one. Who has been using this commit button here?

**[34:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2099s)** So Copilot will write your commit message. Done. This looks good. And now sync changes, and I'll share the repository.

**[35:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2113s)** This repository might still be an old name. Let me see.

**[35:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2120s)** Do you think time for us to pull this from files directly?

**[35:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2122s)** Yeah, probably. Uh, let me just check where it sits [laughs] 'cause I forgot where it sits.

**[35:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2132s)** Oh, this is perfect. Sleep vibes. So that's one of my vibe exercises. Okay, this-

**[35:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2138s)** What's the command for browser window in VS Code?

**[35:42](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2142s)** For browser window?

**[35:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2144s)** Like, uh, viewing your...

**[35:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2149s)** Which-

**[35:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2150s)** It-

**[35:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2150s)** The-

**[35:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2151s)** It just opens sometimes, but I don't remember.

**[35:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2153s)** Oh, yes. Yes. Um-

**[35:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2155s)** Simple browser

**[35:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2155s)** ... yes, the simple browser. Sim-- So if you go into

**[35:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2159s)** Simple Browser: Show. That's it. Okay, the repo we're pulling down is... Oop. Whoa. [laughs]

**[36:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2169s)** This one. Sleep vibes. Doesn't have a dev container, but it's only node, Node.js, though, so it shouldn't be too gnarly.

**[36:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2190s)** Do we want to get the agent to do some special magic to pull this, or should we just- [laughs]

**[36:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2198s)** Should I try it? Uh, [laughs] it's a, it's a git clone.

**[36:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2204s)** You can ask the agent to git clone it for you. Yes. [laughs]

**[36:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2210s)** More than that.

**[36:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2213s)** The user Oh, sorry. [REDACTED:username], that's me. [laughs] Yes.

**[37:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2231s)** Okay, and then npm install on it, and then,

**[37:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2238s)** yeah. If it would've prepared better, it would've been a codespace and a dev container, and you just click open in codespaces and things work. Um, come to my next show and then we'll get that fixed.

**[37:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2253s)** You got it.

**[37:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2254s)** Yeah. [laughs] Let me actually just open the codespace to see. [laughs]

**[37:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2260s)** Now I'm curious if it just works. Anybody's been using codespaces on GitHub?

**[37:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2269s)** Not many, okay. Occasionally.

**[37:54](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2274s)** The complexity lies in all the different versions of each paradigm between Insiders, the regular version, all of the plugins, and some of them don't work in-

**[38:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2282s)** Oh, no bug, yeah, yeah

**[38:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2283s)** ... in-

**[38:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2285s)** Yeah.

**[38:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2285s)** But if everything just worked the same, it would be amazing.

**[38:07](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2287s)** Yes. It mostly does, right? But mostly, right?

**[38:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2290s)** Yeah. It-

**[38:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2290s)** Yeah

**[38:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2290s)** ... it's ninety-

**[38:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2291s)** Yeah

**[38:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2291s)** ... five percent there.

**[38:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2292s)** Yeah.

**[38:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2292s)** But it's the five percent where when something doesn't work, you just go back to the other tool.

**[38:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2296s)** Yeah.

**[38:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2299s)** So VS Code, the ability to clone, is offering me to reopen it in a container. It's a .devcontainer configuration.

**[38:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2305s)** You can try. I haven't-- I'm actually not running it in a container, but if you wanna...

**[38:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2310s)** That's all right.

**[38:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2310s)** The container is just a Node.js one, and it should work too. I did add a container, see?

**[38:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2317s)** Yeah, it's still going.

**[38:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2318s)** I vibe coded my container too. [laughs] Wait, I c- I can now check. So if you ever wonder what, what you did on a project, um, so this is where I created my container.

**[38:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2330s)** This is where I just asked, uh, GitHub Copilot to update my dev container. Just look at my code base and update my dev container, so it did a, a good job here.

**[39:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2340s)** Should have maybe remembered that I did that as well.

**[39:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2349s)** Okay. If, if you're ready, uh, w- meanwhile, while you clone, while you npm install, anybody got it working already?

**[39:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2356s)** Still cloning? Okay, cool. I'll give the tour of what we have. So one is we again start with good Copilot instructions, and they live in .github/copilot-instructions.md. It's a s- markdown file that's included with all your agent requests, all your chat requests, all your inline chat requests.

**[39:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2379s)** Just Copilot basically gives, like, grounding foundation knowledge about your code base. And sometimes they feel a bit repetitive, like, um,

**[39:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2391s)** depending on... I, I saw some demos of, like, use basically repeats linting rules that you expect the AI to just follow anyways. But I, I like, um, my go-to is just a one-liner on what, what, what's your stack.

**[40:04](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2404s)** That's, that's a good starting point. Just point it to what frameworks, what version, and that's one way to just keep it on rails with what, what it uses. Question.

**[40:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2417s)** I was experimenting with this and figuring out what would be the best way to have that be a standard that gets included in, but, like, let people not, not mess with that.

**[40:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2428s)** Like, give people some coding structure.

**[40:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2430s)** Yeah.

**[40:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2431s)** If you have a whole team of vibe coders, like, you probably don't want them touching that.

**[40:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2436s)** So this is in your repo, so I think it's a good team exercise to iterate on it. Like, this shouldn't be a stale document.

**[40:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2444s)** Yeah.

**[40:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2444s)** You can put this in your user settings as well. But-

**[40:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2447s)** You probably don't want it with each app. You probably want it as a different repo, right? Like a-

**[40:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2451s)** You could do that, yeah

**[40:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2452s)** ... like a set of a way that you code and then each app codes.

**[40:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2455s)** I've been thinking about that too. Yes. I've been really thinking about that. So I've been trying to convince on, uh, my peers on the GitHub side this should be an organizational setting that people can set easier on, like, a organizational level and, like, something as a, as a team you can select which ones you wanna use.

**[41:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2472s)** So working on that dis- discovery sharing.

**[41:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2475s)** Is there always one file or can you opt in for like... 'Cause, like, you have different languages, different-

**[41:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2478s)** Yes

**[41:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2478s)** ... settings, different things you're building, like a-

**[41:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2480s)** Good question

**[41:21](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2481s)** ... certain APIs and...

**[41:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2482s)** Yeah. So we have this one now. These, these are new instructions. So they-- These, these are-- These become rather monolith and large and unwieldy. And now, uh, just to point out here before I go to new ones, I do also guide which tools to use.

**[41:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2499s)** I do have my first MCPs in here and I already tell it for frontend QA review, use the browser tools that come from Playwright. Research, I use Perplexity. I have, uh, Context7 in here which has library docs and it keeps using this ID tool to look up IDs, but I just gave it these are the IDs

**[41:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2517s)** you should use. Don't, don't use the other tool. So there's ways you can already guide it to specific tools you want it to apply when needed.

**[42:07](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2527s)** Um, the rest is just syntax formatting, optimizations, um,

**[42:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2531s)** key conventions. Yeah. And then the other format we have is .github/instructions/name.instructions.md, and those have this front matter syntax that's becoming more popular for rules of what, what files it should apply to.

**[42:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2549s)** So they start to be scoped with a glob pattern, and then right now they're limited to being applied. You actually have to have the file in context, so a TypeScript file would only be applied if I actually do have a TypeScript file in here, or I do have one open and then I e-enable this context, then, then

**[42:48](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2568s)** it would be applied. But if I only have this right now, which means this isn't included, it wouldn't actually apply the rule. We're, we're fixing that and it's gonna be more

**[42:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2579s)** Working as expected, probably. Um, but that's, that's right now... That's, like, the biggest question I get. Like, it didn't include my rule because right now it really wants to see that file.

**[43:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2591s)** Um, yeah, so those, those are new. Uh, those shipped, I think, in the last version, so they should be also in Stable, and we're actively working on those. So...

**[43:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2600s)** And then the, the new, new thing is plans, uh, or prompts. And then we have the first kinda reusable tasks for, as a team, how do you think about ingraining like, oh, we now have finally a way to tell GitHub Copilot to write tests.

**[43:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2616s)** And your AI champion on the team handcrafts this, this perfect prompt which one-shots your test consistently. And now everybody's shared it in Slack, copies it around. Once you wanna write tests, you go back to Slack, copy it back, and that's what you wanna use prompts for.

**[43:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2633s)** You can finally put these prompts into a place where they can just be used by everybody. And how can they be used? So I showed these can actually be, be attached, so you can also go in here

**[44:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2645s)** and attach instructions. So you can, you can do it manually too, so that's one way. But I can also now go in here, um, in the chat window, and hit slash, and I can now actually run user prompts that are my own, that I create for myself, and I can u- use my plan and spec prompt you

**[44:24](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2664s)** see over here on the left.

**[44:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2666s)** Can you make up a custom one?

**[44:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2667s)** Yes. These are custom ones. So the ones I have here, these are already custom in the workspace.

**[44:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2674s)** And then the other ones I don't have, I'm not showing, so...

**[44:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2679s)** I think we do. Wait, there's a new menu.

**[44:42](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2682s)** You can come up with a ridiculous name like dance or something.

**[44:43](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2683s)** Yes. Yeah, yeah. You can name them free. So let's make it here. Um,

**[44:48](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2688s)** so these, this one actually just landed yesterday. Because insiders [laughs], we can now finally have an entry point. Because everybody kept asking, "How do I create prompts?" And then I have to tell them which command to find it in.

**[44:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2698s)** So this is the new prompt co- co- configuration file, and I have some already here. So as you mentioned, like, this is one that's interesting for, um... If I open this one, this is like defining how I wanna write custom instructions.

**[45:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2711s)** So whenever I'm in a new project that doesn't have custom instructions yet, I do run this prompt to, to bootstrap them for me.

**[45:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2720s)** And yes, there should be a prompt sharing website where you can find these amazing prompts that I create, and next week we're gonna [laughs] ...

**[45:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2730s)** E- each, so each prompt is like a separate... It's like separate from each other?

**[45:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2735s)** Yes.

**[45:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2735s)** Okay.

**[45:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2735s)** So that's the main difference between instructions. Instructions are, you can have multiple. If you work on, for example, if you have one for TypeScript and one for your front-end folder, they do combine because there's multiple instructions that hopefully don't conflict with each other.

**[45:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2752s)** Um, but they, they allow you to be attaching multiple instructions, and they're really more about code. Whereas prompts are basically, uh, easy ways to inject something in this prompt field, and they stay in the conversation.

**[46:06](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2766s)** But they, um, they're mostly around a task and maybe giving the AI something, like, specific to do. Instructions you wouldn't necessarily give it, like, what to do, but more how to do it.

**[46:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2780s)** What about if you wanted to, for example, teach it to, um, always do TDD when it's writing code? That... Where would you put that?

**[46:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2790s)** Yeah, yeah. So TDD, um, good point. Uh, that would be a good way to use custom modes. So if we go into here, custom, uh, mo- sorry. So this is only insiders 'cause it just landed, so you can't follow along or if you're not insiders.

**[46:48](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2808s)** So custom modes will show up, um, in the dropdown. So this is like gonna... It, now, it just c- went into the menu, created a custom mode, and now I can pick where it shows up.

**[46:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2819s)** So it got .github/chatmodes which put it into the repository, or I just wanna keep it for myself. So a good pattern if you just wanna experiment, put it in your user folder.

**[47:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2831s)** If you wanna make everybody's life better in your team and you have high confidence that your mode does that, then you put it into the project.

**[47:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2839s)** And then, uh, we're gonna do name this one TDD.

**[47:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2845s)** And then we're gonna ask AI to fill it in, right? Uh, prompt,

**[47:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2854s)** um, expert, expert prompt. Uh, for [laughs] ... Wait, ah, it's just typing.

**[47:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2861s)** Wait. Hi there, AI. We need a prompt that enforces test-driven development, uh, for GitHub Copilot. So it should probably first make sure it understands the problem, then write tests first, and only after tests are done maybe get confirmation from the user to then write the implementation, and then keep running the tests against implementation.

**[48:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2883s)** Cool. Thanks. It's important. And it didn't know, it didn't necessarily actually... I'm now worried because I didn't actually activate my files context. Let's see if it... [clicks tongue]

**[48:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2903s)** I figure it should have a tool to just create modes for you if you ask it, so it's gonna, gonna make that an MCP server next.

**[48:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2911s)** Okay. Oh, it got it. Okay. Oh, wonderful. So we have a test-driven development assistance. Uh, it's, this is my code. We don't wanna read the code. Test development, assistant, core principles, understand,

**[48:42](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2922s)** RED. Write failing tests first. Beautiful. I would have not... Green. Wow, it does follow. Refactor, improve code quality, strict rules, no implementation without tests. Beautiful. Beautiful. So this our new TDD mode.

**[48:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2937s)** Um-

**[48:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2939s)** We're starting at four.

**[49:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2940s)** We're starting at four. Looks pretty good. It has emojis, example. Should we try it out? [laughs]

**[49:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2949s)** Okay, we have-

**[49:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2950s)** Framework for now. Did it say, didn't it say there was a framework in that?

**[49:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2954s)** Um-

**[49:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2955s)** If you scroll back up, there was something that said... I thought it said framework.

**[49:21](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2961s)** Use a framework. It's framework independent, it looks like.

**[49:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2963s)** Is it? I thought there was something...

**[49:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2966s)** Oh, just... Yeah, I think it does some.

**[49:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2967s)** Oh, there it is.

**[49:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2968s)** Yeah.

**[49:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2968s)** Oh, okay. So it has it right there.

**[49:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2969s)** It does make some stuff up. Yeah, wouldn't need to do that. I can take this out. I already have my... So,

**[49:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2979s)** um, cool. Test-driven design. Wonderful. Okay, let's do it. So we have this project, which doesn't do anything. If we just run this, um,

**[49:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=2990s)** npm run dev, probably doesn't... I think I already did this before. So this is just a basic plain landing page. So let's do the, um... What feature do we have?

**[50:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3002s)** I want a dashboard for GitHub issues. Just use mock data because I don't wanna wire it up to GitHub. So wanna have maybe some interesting contribution metrics and... But first, actually, let's make a plan.

**[50:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3016s)** Meanwhile, while I type this in, let's p- stop it. Um, TDD.

**[50:24](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3024s)** So a dashboard for GitHub. Um, don't worry about...

**[50:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3030s)** So now, again, we give it a very broad task, but we can now put it into TDD mode,

**[50:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3037s)** which is our new amazing test-driven development mode that follows all the best practices. I assume that the AI knows about TDD.

**[50:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3045s)** And let's see.

**[50:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3049s)** So you... Wait, that's like you created a new mode there.

**[50:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3052s)** Yeah, because we... So we went, previously went into configure chat modes. We created a new mode. This mode is now enforcing the technique. We can actually, in a mode, you can say which tools it's supposed to use.

**[51:04](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3064s)** So-

**[51:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3065s)** Is, is the mode that, that's got me confused. Is the mode in agent mode, but based on-

**[51:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3071s)** Yeah

**[51:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3071s)** ... the other markdown file? So it's a-

**[51:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3072s)** Yes

**[51:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3072s)** ... it's a custom agent mode.

**[51:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3074s)** Yes. Yeah.

**[51:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3075s)** When is that gonna be live?

**[51:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3077s)** Uh, it's in Insiders now. It's, so it's gonna ship next week on, on the 11th.

**[51:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3082s)** Yeah.

**[51:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3082s)** How often does Insider ship?

**[51:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3086s)** Insiders ships daily, but it only releases monthly. Yeah. And we're one, one week late, uh, because there was a short, short week, so we adjusted our schedule.

**[51:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3098s)** Does that mean coming back to just loading?

**[51:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3101s)** Yes. Um, so for most of you, this menu will just have these entries. And the-- In Insiders only,

**[51:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3111s)** if you look for modes in the command palette. So command palette, you can also click up here, show run commands, and then modes, and that's, that's the place.

**[52:06](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3126s)** During development, if I ask you to deploy the application-

**[52:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3133s)** Yeah

**[52:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3134s)** ... there's errors in the console. There, there's gotta be a way for instead of me copying and pasting that error into-

**[52:24](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3144s)** Yeah. Are they in, in the output or in the problems view?

**[52:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3148s)** It's in the output. It's in the console, right? So just think about it-

**[52:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3151s)** Okay. Yeah, yeah

**[52:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3152s)** ... like this. I, I purposely did something wrong, and I wanted to see, like, the error code is in chat in the, in the terminal.

**[52:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3161s)** Yeah.

**[52:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3161s)** In order for... And it goes, "Tell me if you need anything else."

**[52:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3164s)** Yeah.

**[52:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3165s)** Um, I want you to look at my pro- I want you to look at my terminal when there's an error, right? And right now it's only copy and paste.

**[52:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3172s)** Yeah.

**[52:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3172s)** Is there a mode where it just constantly is looking at the terminal?

**[52:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3176s)** It-- If it runs the commands itself, it will start looking at the terminal. So the easiest way if you, if you run the deployment and the scripts itself through Copilot itself.

**[53:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3188s)** But otherwise, there's also context, actually. If you look here, we have, um,

**[53:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3194s)** the-

**[53:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3197s)** Yeah, try terminal. Let's see.

**[53:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3198s)** There is actually terminal last. There's terminal last command, which includes the output as well, and terminal selection. Now, if you ask me why they're not in the add context, I, I couldn't tell you right now.

**[53:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3210s)** Yeah. But that's working. I think I did this thing wrong, though. TDD. Let's just see.

**[53:43](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3223s)** Oh, the tools. It configured... It made up tools. So it did... That's, that's a part it made up. That's actually, those are not the right tools.

**[53:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3232s)** Um, this is why it didn't do anything, was when I-- It just basically acted like chat and gave me the code, 'cause all the tools it tried were,

**[54:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3241s)** uh, it didn't have any write access. So let's try this again.

**[54:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3249s)** So this is probably a good, good, good point to, good thing to point out. So in now prompts as well. Let me open plan prompt. So this one can actually now set tools.

**[54:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3260s)** And if you just make a tools entry here to tools, [chuckles]

**[54:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3265s)** you can now actually click here and say which tools. In this case, this is a planning prompt. So mostly you probably wanted to look at Perplexity to come up with anything it needs to find on the internet.

**[54:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3277s)** Uh, I can select that. So that's the way you can now have tools constrained for a specific prompt,

**[54:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3287s)** which, which always helps with high, kinda higher quality. Because if you have many tools, which as you install more MCP servers, you always have this tooling explosion, and they might solve all different problems you're having throughout the day, but now you can configure it more specifically for domain.

**[55:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3301s)** And also Insiders only, we have tool Groups, uh, tool sets, I should call them. So tool sets I can... H-how do I get here?

**[55:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3316s)** Um, down here in the tool dropdown, configure tool sets and add more tools. This, I think, sends you to add server. But configure tool sets, open this,

**[55:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3327s)** opens this one here, and that's only for- MCP servers, right? Anything. Both built-in and MCP. Actually, a lot of the tools you see here, we cleaned this list up.

**[55:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3339s)** If you use Insiders, you see them. [laughs] Then these are actually tool sets already. So we use tool sets internally because edit files has multiple ways to edit files. We give the AI a few ways.

**[55:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3349s)** Uh, code base search has grep, has file search, has different searches as well depending on what you're looking for. So all of these actually are tool sets in our own backend, and we expose this now as something you can create yourself.

**[56:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3363s)** So my research tool, for example, has the Perplexity tool to ask deep research questions, and it also has Fetch.

**[56:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3376s)** Before you talk about other open MCP SSE servers.

**[56:21](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3381s)** No, I didn't. No. We can show... Can you talk about that today? Yes, I can. Wouldn't be a talk without MCP. It's just... [laughs]

**[56:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3391s)** Also, there's a talk tomorrow about MCP, a whole talk track where I'll be talking about MCP, if I can finish my slides.

**[56:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3399s)** Um, okay, there we go. So let's talk about MCP. This is doing

**[56:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3405s)** something. Let's see. Not understanding requirement. It created mock data. Red phase, writing tests. It wrote tests. It... Oh, it found it. There's a no package library. That's, that's sad.

**[56:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3418s)** Um, and it created the test utility, and then it tried to run the tests.

**[57:07](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3427s)** Um, and then it asked to proceed. So that's cool. So it did the first stage of that mode, um, but I don't need to go too deep. But that's modes, TDD.

**[57:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3436s)** It will ask now for con- 'cause we ask it to ask actually for confirmation, so that's why it's now pausing. It wrote tests. Uh, they're all red, so that's good.

**[57:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3447s)** Okay, we accepted, and let's go into MCP. So MCP servers-- Who has already MCP servers set up in their VS Code?

**[57:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3457s)** Good. [laughs] Two. Okay, um, one way to get MCP servers is editing JSON, and that's really, um... There's a few other ways, but let me show you another way. Um, Playwright MCP.

**[57:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3470s)** Who's been using Playwright MCP? It's probably one of the coolest ones. Um,

**[57:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3476s)** so Playwright MCP is a browser testing framework, and it allows people to access the browser locally and just take screenshots, run websites, get accessibility audits, a whole bunch of utility in there.

**[58:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3488s)** And how to get it for VS Code, there's a JSON blob that you can all ignore and just hit Install Server.

**[58:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3497s)** So Install Server is a, just a VS Code protocol that we use to just wire things up into VS Code. You see the same if you go to the extensions marketplace for VS Code.

**[58:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3507s)** You can hit Install Extension. That powers the same process. So now I can ins- um, don't hit Show Configuration. We need to move this down. But Install Server actually puts this now into my user settings.

**[58:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3520s)** And as you can see, you can have MCP servers both for yourself, and I have the one for GitHub and for GistPad, which is a cool one. I can recommend this one.

**[58:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3531s)** And then, yeah, Playwright now. So you can already see how many, um, tools it provided. You can see if anything fails. You can get to the output.

**[59:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3543s)** If there would be configuration, I can show that here. There's actually GistPad needs a GitHub token, so it's a local MCP. And what-- Have you ever seen that one?

**[59:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3555s)** So, yay, no tokens in my configuration. So you can use inputs in VS Code configuration, both in the mcp.json and your settings. And inputs, you might have already seen those in tasks.json.

**[59:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3568s)** It's how you configure your tests and your build steps in VS Code. It's the same system. Um, they're defined up here. So inputs are just an ID, a type, description, a default value, and the password true means it's encrypted at rest after you put it in.

**[59:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3587s)** So it doesn't ask me more. That's gonna prompt you then?

**[59:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3590s)** It would if it... But this, this shows basically that it already has a token. Okay. But if you enter it the first time, and we can actually try that.

**[59:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3598s)** If I- Where does it actually keep it? Uh, in VS Code's key storage. So if I... On Mac, it actually uses Keychain. Oh, okay. Yeah. So...

**[1:00:09](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3609s)** What other MCP servers do you use? Do you have any- Yeah, so I can show, um, GistPad is fun. It's done by actually, um, somebody at GitHub, so gistpad.dev, gistpad MCP.

**[1:00:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3620s)** That's mostly-- I'm gonna show it off tomorrow as well in my talk. Um, but it's a fun one that uses, uh, Gists as a knowledge base and also for prompts.

**[1:00:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3631s)** So I really like this one. Uh, it adopts a ton of, like, recent M-MCP stuff. But I think the main ones we usually see is GitHub MCP server.

**[1:00:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3641s)** GistPad. GistPad. From? lostintangent. Okay, yeah. Yeah. So this, uh, if you just wanna play around with a, with a really well-done MCP server, then that's, that's one.

**[1:00:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3653s)** Um, not saying the GitHub one isn't as good, but it's, um...

**[1:01:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3660s)** There's a lot more coming here as well. So they're all in, like, really active development to figure out what the best way for MCP is. Yeah. And so, um, just a couple steps you went through that also

**[1:01:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3672s)** Yeah. So if we're using SSE, like let's say Python-

**[1:01:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3675s)** Yeah

**[1:01:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3675s)** ... so, so how many-- of course, where did the-- oh my God. You had the MCP JSON.

**[1:01:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3680s)** Yeah.

**[1:01:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3682s)** Okay. Where-- how did you connect to the... Let's say I have a Python, custom Python MCP server on SSE port one two three four.

**[1:01:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3689s)** Yeah.

**[1:01:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3689s)** Which is exactly what I put. I don't understand how you just did that.

**[1:01:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3693s)** Okay.

**[1:01:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3695s)** How do I hook it up?

**[1:01:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3695s)** To SSE?

**[1:01:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3696s)** Yeah.

**[1:01:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3697s)** Yeah. Okay.

**[1:01:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3698s)** Right now this is new for us.

**[1:01:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3699s)** Okay. And, and-

**[1:01:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3700s)** An example

**[1:01:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3700s)** Right. And in your case, that server's already running. So how, how to hook up-

**[1:01:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3704s)** I have one already.

**[1:01:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3705s)** Okay, cool.

**[1:01:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3706s)** Let's do this.

**[1:01:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3706s)** Yeah, let's do that. So SSE, um, same way basically. So what-- Just finding my... Oh, uh, max, max it out. So go back to my mcp.json. And down here-

**[1:02:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3721s)** Talk about MCP. So one thing is it per workspace?

**[1:02:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3722s)** Yes. So just kind of clarification. mcp.json sits in .vscode right now, and it's per workspace, and that's shared across everybody. So hopefully it puts up... Either you work on it alone, and it's just for you, or everybody is happy to have those MCP servers.

**[1:02:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3737s)** Okay, that's awesome.

**[1:02:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3738s)** Yeah.

**[1:02:21](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3741s)** That knowledgeable

**[1:02:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3742s)** Yeah.

**[1:02:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3742s)** That's per workspace. And now maybe, maybe the SSE, the SSE part.

**[1:02:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3746s)** Yeah. Yeah. Okay, and then the-- what's now, if you hit Add Server, you will find what you're looking for.

**[1:02:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3754s)** And then from Add Server, you can hit down on HTTP. So we actually do support both SSE, which is actually deprecated, and Streamable HTTP, which is, uh, the, the new fangled, easier to scale, better for your cloud.

**[1:02:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3769s)** SSE is deprecated?

**[1:02:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3771s)** It, it's no longer in the spec, yes, and we do fall back to it on a client side. But it's, it's the SSE is really hard on, on hosting, right?

**[1:03:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3781s)** Because they have these long-running connections.

**[1:03:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3783s)** Long poll.

**[1:03:04](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3784s)** Long, long poll. Yeah.

**[1:03:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3788s)** Yeah, yeah.

**[1:03:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3788s)** Yeah. So... Yeah. So that's, that's where you put in your, yeah, MCP SSE server. And if you wanna do it manually, it's really just, um,

**[1:03:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3796s)** you get a nice autocomplete too. So if you, if pick a name.

**[1:03:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3806s)** Example, and, um, this would be the type would be

**[1:03:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3813s)** not stdio. Actually, it's HTTP. Yeah, you already would, would use HTTP. And it would already yell at you that you don't have a URL, so I'm gonna put a URL.

**[1:03:43](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3823s)** So this, this is how, uh, everything is by default as stdio. Once you have a URL, I think I can take this out. Yeah, so it would, would be just that entry.

**[1:03:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3831s)** So in order to leverage this, are you just starting your chat in ask? Is it agent chat, and then it's leveraging the MCP

**[1:04:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3841s)** server?

**[1:04:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3843s)** Yes. So to get... Yes. Um, you see many pe-- demos I see people hit start here as well just to see that it's working. It's a nice configuration to just make sure it's working.

**[1:04:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3854s)** We actually do cache the tools once we saw them the first time. So how MCP works is that on the first init-initialization from the client to the server, it shares its tools back, and that's what you see here, the one tool.

**[1:04:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3869s)** So if you would do it right, you would never know the tools unless you start the server. We actually cache them, so you don't have to-- we don't have to start all the servers proactively once you open the Copilot just to get the tools.

**[1:04:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3881s)** Okay, I just make sure. So that plus symbol on top of chat, we would be just... It, it, it would-- it now recognizes the server.

**[1:04:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3889s)** Yes. Yeah.

**[1:04:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3890s)** You need to get out of agent mode, right? You go into the-

**[1:04:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3893s)** No, actually, you wanna be in agent mode. Agent mode, uh, ask mode will not run MCPs for you. Uh, you can, you can go,

**[1:05:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3901s)** uh, because ask mode is not, uh, it's not actually-- There's, there's no function calling inherently, right? The func-- ask mode is really this traditional ask ChatGPT question, uh, will answer based on its training data or its context.

**[1:05:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3912s)** Um...

**[1:05:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3913s)** Variable training data.

**[1:05:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3915s)** Yes. So there is also an ask mode, you don't have tools. You would see it. Um, but I can do actually... Does this still work?

**[1:05:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3923s)** Um, let's do that more quickly. I think we actually do this still.

**[1:05:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3934s)** Yes. So we're actually blurring the line a bit now. So if you do... That's not working. Okay.

**[1:05:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3941s)** Yeah, but the-- If you actually reference specific tools in ask mode, it will invoke them for you. But by default, the, the way where you wanna execute tools is in agent mode.

**[1:05:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3953s)** Oh, I am-- These, these, uh, models as well, you're using, um, Claude 4-

**[1:05:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3958s)** Yeah

**[1:05:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3958s)** ... Claude model. Um, I'm interested in finding configuration as to, like, how does it know that that Claude model or the GPT model, what subscription are they?

**[1:06:13](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3973s)** Uh, they're all coming through GitHub Copilot. So they're all using your paid, uh... You can add your own models. Anybody has tried it? Managing a model? So, um, so I have Gemma 3 through Ollama, which runs locally, and I have OpenRouter's Perplexity R1, uh, which is actually a fine-tuned model from-- of DeepSeek-R1 from Perplexity.

**[1:06:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=3996s)** So if you haven't tried it yet, uh, basically go into the model picker and hit Manage models, and then we, we can actually custom configure your own API keys from Anthropic, Azure, Cerebras, Gemini, Groq.

**[1:06:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4007s)** All of these, um, Ollama is the local one. So if you have a beefy M4 Pro, I'm still sad how many models I can actually run on this, [chuckles] but, but eventually, it's gonna be small, powerful models, um, that make sense.

**[1:07:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4020s)** So-

**[1:07:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4021s)** Is there a reason that when I do that, I don't see Claude 4 Opus in Anthropic, and it only shows, like, three, five things that I don't know what it is?

**[1:07:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4028s)** Uh, it might because of your Anthropic tier, right? That's-

**[1:07:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4034s)** Um, or is it-

**[1:07:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4036s)** I have Sonnet 4.

**[1:07:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4037s)** You have Sonnet 4? Oh, oh, uh, the other one... Yeah, you might be in agent mode. So we do actually have filtering down. So that's an on-ongoing improvement we're doing, that's why it's not-- It's right now a preview feature only, because we're still having to connectly-- correctly wire up which model allows tool calling.

**[1:07:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4053s)** So there's some, some... Every provider has different indicators of how tool calling works, and that's, that's one of the matching things we're doing right now. So you might not see it because it's not on our, our list yet.

**[1:07:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4065s)** Um, is it, uh, the verbosity of when you go into profiling, let's say you have four tools. Is, is it verbose enough to say, like, what tool is it calling within MCP?

**[1:07:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4075s)** Yes. Yeah. You, you, you, you will see that. So if I do just, um... We'll want an example here.

**[1:08:02](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4082s)** Uh, so just pa- So, so A, you can disable them. If you already-- If you wanna be faster, you can do Command down and just go through. So Context7 is the one I wanna keep.

**[1:08:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4092s)** Playwright I can disable right now. But once you start using them-

**[1:08:16](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4096s)** Well, how, how did you disable them?

**[1:08:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4097s)** This is Command up and down, the power user way of navigating

**[1:08:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4103s)** those. So these are all built-in MCP servers, and once you start, you can actually now-- If I wanna be very explicit and I know which tools I want, I can use my tool sets, or I can mention the specific tools that are, um, in, in my list.

**[1:08:38](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4118s)** But I can also now just go in and say, what do we wanna do here? Um,

**[1:08:43](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4123s)** research, uh, GitHub metrics. Let's actually use the research one 'cause we created

**[1:08:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4135s)** it. Sounds better when I use research here. Use it in a sentence [laughs]

**[1:09:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4140s)** for productivity. And what's happens now is, uh, this one has now, is in agent mode. We have the research group set or tool set, so we'll either use Perplexity or Fetch.

**[1:09:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4155s)** And I wonder if my Perplexity key is actually outdated 'cause it failed before. Let's see. Okay. So you see, I already actually approved this before. So you see, A, that it runs the server, and you actually click the server to see where it comes from.

**[1:09:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4170s)** Um, if it would have not auto, auto-approved this, because auto-approve is still on from our previous session [laughs] you can actually go in here and edit what it's sending.

**[1:09:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4181s)** Um, which now doesn't make sense 'cause it's, it's already sent.

**[1:09:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4184s)** And then it writes up, uh, what it found in this case.

**[1:09:48](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4188s)** Does that underscore ask have anything to do with which mode it's in?

**[1:09:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4191s)** Uh, no, that's just the odd name for the Perplexity tool.

**[1:09:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4195s)** Okay. It happens to coincide with-

**[1:09:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4197s)** Yes. Yeah, yeah. It's just, um, the verb should be before it, so it's their, their naming. Yeah.

**[1:10:06](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4206s)** Yeah. So that's now run two. It actually did a follow-up query as well and explained it. And now I could put this in, into a spec as well. It's actually-- I did this before, so I wrote a spec using-- for a community dashboard.

**[1:10:21](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4221s)** So I did the research using Perplexity, and then asked it to write a spec from it using a little query I have here for the spec. Um,

**[1:10:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4231s)** so that's one way you can quickly get things done.

**[1:10:35](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4235s)** And just to point out this one, it's, uh, pointing it to a spec. So these are actually resolved by the AI. So if you point it to specific files, we do, do actually validate those as well.

**[1:10:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4245s)** So if you get them wrong, I think they're underlined. Um, you can also click them, so you get all the markdown

**[1:10:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4252s)** goodies. Um, and then you just ask it to write on the spec, do nothing else. Uh, use Perplexity to look up stuff.

**[1:11:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4261s)** Don't lose details. Keep updating the spec. So that, that's one way to work on specs. There's probably more, more tools we'll-- we're gonna add here. Yeah. So that's MCP.

**[1:11:11](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4271s)** Any other MCP questions? Thank you.

**[1:11:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4274s)** Is there a way you can specify which model to use or...

**[1:11:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4279s)** Uh, per MCP. So the MCP itself doesn't run anything, except when you support sampling,

**[1:11:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4286s)** which we do on Insiders. Sneak preview for tomorrow [laughs]. So, but yeah, but if you use sampling, actually... I guess I have to explain sampling. So sampling is a way for MCP to reach back out from the server to the client to use the LLM on the client.

**[1:11:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4304s)** And it's-- You can often think the best use case, case are to summarize. Use cases are if you wanna, um, reduce the amount of tokens you send to the-- back to the client to explain something.

**[1:11:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4317s)** So there's a few ways, but, um, overall, there's not enough integration of sampling. Um, but so we're the first ones to, to get it out there because we already have the LLM exposed, so that's cool.

**[1:12:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4334s)** So one more thing. So like it is more like some of these tools just run better certain LLM. Is there a way-- Is there a, a deterministic way-

**[1:12:25](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4345s)** Yeah. To pick the model, kind of?

**[1:12:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4347s)** No.

**[1:12:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4347s)** What-

**[1:12:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4347s)** To pick the darn tool. So you, you, you clearly have multiple tools here.

**[1:12:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4352s)** Yeah.

**[1:12:33](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4353s)** And Claude is deciding what tool to pick.

**[1:12:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4356s)** Yeah.

**[1:12:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4357s)** And you can prompt your way through it-

**[1:12:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4359s)** Right

**[1:12:39](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4359s)** ... but it's still highly non-deterministic.

**[1:12:42](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4362s)** Right. So-

**[1:12:44](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4364s)** Is there a way-

**[1:12:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4366s)** So-

**[1:12:46](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4366s)** To remove that-

**[1:12:47](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4367s)** Yeah. So what I recommend is, A, in, in your modes, boil down the tools to what you actually need. So reducing the tools manually, either deterministically already in, in your prompt.

**[1:12:59](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4379s)** So this prompt could have tools for, like what it should actually do, right? That would be one way. And then I can configure what I actually wanna have here.

**[1:13:07](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4387s)** Like, this should be only doing Perplexity because I-- it, it needs to do research, and that's all it should do.

**[1:13:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4392s)** With custom modes, that would be-

**[1:13:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4394s)** Custom mode? Yeah.

**[1:13:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4395s)** Different pockets of like code like this, code like this, and-

**[1:13:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4398s)** Right

**[1:13:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4398s)** ... then you kind of pick your pockets of tools.

**[1:13:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4400s)** Yes. So custom mode is one way, and then the other one is you can actually mention specific tools. So if you go in here into add context, and then you can actually point it to specific tools.

**[1:13:30](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4410s)** So you're not doing like the look up things on GitHub, and you try to find the right verbiage that it gets the right tool. You can just actually mention the tool of it should, um, for example, resolve-library-id.

**[1:13:42](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4422s)** So, so you can just add these here, and then it will be handed to the AI of, like, these are the tools the user wants to use.

**[1:13:49](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4429s)** Yeah, but if you do select... It seems like you

**[1:13:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4433s)** programmatically select the tool-

**[1:13:54](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4434s)** It's, it's still, it-- Yeah.

**[1:13:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4436s)** Application.

**[1:13:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4436s)** Right.

**[1:13:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4438s)** No one... No end user is not gonna say here they don't care about tools. The end user is working with the chatbot. What tool it needs to use-

**[1:14:06](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4446s)** Yeah

**[1:14:06](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4446s)** ... is still not determined.

**[1:14:08](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4448s)** Yes. Yes. Tool calling is inherently always... E- even in this case, we're telling the AI it should use it, but it might not use it. Yeah.

**[1:14:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4455s)** Yeah. But there's... The dude in the GCP session was like, "Yeah, this could be determined." It's not. There is no defined tool there, so I'm just trying to understand if there's-

**[1:14:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4463s)** Yeah

**[1:14:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4463s)** ... something here that's like, "I like the instructions."

**[1:14:26](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4466s)** Yeah.

**[1:14:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4468s)** Close to that, but still not.

**[1:14:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4469s)** Yeah. So my t- timer's down to zero. Maybe just go back to the slides to wrap it up.

**[1:14:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4476s)** We have more.

**[1:14:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4476s)** We have more, right? Um, vibe coding. So we showed workspace instructions, we showed dynamic instructions which only apply to parts of the tool set. Uh, we showed custom tools, a little Playwright, deep research.

**[1:14:52](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4492s)** Uh, I haven't showed using web docs. Like, actually, one of my favorites, just point it to an existing repo and say, "Read this repo if you have questions." MCP works great for that.

**[1:15:01](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4501s)** When I work in MCP server, I just tell it, "Look in the TypeScript SDK server for Model Context Protocol if you have questions," because we have cross-repo search. It just works.

**[1:15:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4510s)** Um, the a- agent actually has access to problems and tasks. So if you have tasks set up and you have linting set up, things will just work. So make sure those are set up in your template.

**[1:15:20](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4520s)** Um, generated commits I showed, and then fine-grained review. You can pause at any time. If it asks you questions, you can always type something in and keep steering it into the right direction, and you can trust read-only in specific tools.

**[1:15:34](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4534s)** And I showed you also editing. So yeah, uh, instructions, keep refining them as it makes mistakes. One of the key ones is commit often. I didn't show commits now, but any time you g- have a working state, just make sure you commit it so AI can continue making mistakes and be creative.

**[1:15:53](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4553s)** And then last one, there's a clear pause button in the lower end if AI goes off and you're like, "What is it doing?" Like, is it doing, doing the right thing?

**[1:16:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4560s)** Just, just pause and review, and that's possible as well. Uh, I showed a bunch of this for spec development already, but it's really about having a spec, having a, like, done a plan and doing more custom prompts and tools, which I showed.

**[1:16:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4574s)** Um, showed reusable prompts. Um, there's more MCPs for database access and logging and project tracking, like the GitHub MCP. And there's also access to actually tests and do debugging within the agent as well.

**[1:16:29](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4589s)** So if you ask it to test-driven development like we did, it will actually start running the tests if they're set up in VS Code correctly. And then we talked briefly about models as well.

**[1:16:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4597s)** So if you wanna use o3 for any of the cool stuff, the, the deeper thinking, you can do that as well.

**[1:16:45](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4605s)** Um, spec-driven is really about focusing on the spec, and I think a great way to do that is just create the spec from all the conversations you had about the spec.

**[1:16:57](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4617s)** So one way, if you have a transcript from a meeting about the project you wanna do, just feed that in and make sure you call out what the final decision is.

**[1:17:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4625s)** It's a great way to have meetings, [laughs] but it's also a great way to not write the spec yourself in the end.

**[1:17:10](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4630s)** Are there any tools to determine whether a spec is good or not?

**[1:17:15](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4635s)** Like, on the opposite side of that, like if-

**[1:17:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4637s)** Right

**[1:17:17](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4637s)** ... somebody writes a spec or a project requirements document-

**[1:17:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4639s)** Right

**[1:17:19](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4639s)** ... is like a... One of the, one of the guys-

**[1:17:22](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4642s)** I would ask AI [laughs]

**[1:17:24](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4644s)** On, on, uh, Twitter, he merely asked what people say about this. Says what he does is he has it generate a spec, and then he has it critique the spec-

**[1:17:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4652s)** Yeah

**[1:17:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4652s)** ... and say what are things that it's missing and how could it be better and stuff like that. And he basically-

**[1:17:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4656s)** Yeah

**[1:17:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4657s)** ... argues with the LLM about the spec until he gets it to a state that he wants.

**[1:17:41](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4661s)** Yes. Ar- arguing with AI is one great way. So if I... I, I have focused on one run prompt, um, or prompt

**[1:17:48](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4668s)** is... Where is one critique idea is one I like of just ask me three questions about my idea, right? Just have AI go into thinking mode, like what would you ask somebody for feedback, um, and have it critically analyze your stuff.

**[1:18:05](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4685s)** So these prompts, like those are basically the next level of prompt crafting where you don't just ask it to code, but pull it in as a thought partner, as a design partner, as somebody who can poke, um, holes in your idea along the way.

**[1:18:18](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4698s)** So yeah. Um, further review steps is-

**[1:18:23](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4703s)** Is there anything of a similar mode?

**[1:18:27](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4707s)** You, you now can create one. So we haven't-- don't have a plan mode built in, but we also know ask edit agent will not be there forever. So it's, it's a, like, series of evolutions.

**[1:18:37](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4717s)** Roo has way more modes that you can customize.

**[1:18:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4720s)** Right.

**[1:18:40](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4720s)** So I think we wanna allow de- developers to create their own, um, because I even see very few demos of people in Cline using Plan. They just give it a thing and then it runs, right?

**[1:18:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4730s)** Yeah.

**[1:18:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4730s)** So.

**[1:18:51](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4731s)** 'Cause I find, like, when I was using plan, it was so... It was clapped, but it was so much better using plan.

**[1:18:55](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4735s)** Yeah.

**[1:18:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4736s)** I should assume it would become a general pattern, but maybe not.

**[1:18:58](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4738s)** It is. Yeah. When planning in, in vibe coding, you even do planning and then writing the implementation plan. So you will spend way more time on that initial just what and how we're doing things, and then you let it implement.

**[1:19:12](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4752s)** So that would be even plan, write the implementation plan or like write the spec, write the plan, and then implement. So you would even have three modes if, if you do it correctly.

**[1:19:21](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4761s)** And then, yeah. So that's really the last one. So takeaways. You gotta experiment. You gotta figure out what works for you. Like, at what point can you just give it a task and it runs with it?

**[1:19:31](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4771s)** At what point do you wanna give it a task and write a spec first?

**[1:19:36](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4776s)** And then implement, um, keep giving it feedback and iterate. So never just accept a bad answer. And then really work on your process, like what, what works best for you, what works best for your team, and use modes and prompts and instructions to ingrain that.

**[1:19:50](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4790s)** Um, there's some bonus mistakes you can screenshot. [laughs]

**[1:19:54](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4794s)** I'll make sure I make them all.

**[1:19:56](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4796s)** Yeah, please. One more. There's one more. One more screenshot. [laughs]

**[1:20:00](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4800s)** It's gonna end up like Emacs where it has major modes and you can have multiple minor modes.

**[1:20:03](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4803s)** Minor modes, yes. That's how you end up with prompts and custom modes right now. So gotta clean this up too. And then, yeah, lastly, I mean, there is, there is a sweet spot for how you define your code bases for AI.

**[1:20:14](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4814s)** So you wanna have well-structured, self-explaining code. You wanna have the instructions set up. You wanna have examples in your instructions. You wanna keep instructions updated. So that's it.

**[1:20:28](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4828s)** That was my unplanned workshop. Thank you for coming. [laughs]

**[1:20:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4832s)** That was really good.

**[1:20:32](https://www.youtube.com/watch?v=EAfP8pDs7h4&t=4832s)** Was kind of planned. I learned about it Monday. [outro music]
