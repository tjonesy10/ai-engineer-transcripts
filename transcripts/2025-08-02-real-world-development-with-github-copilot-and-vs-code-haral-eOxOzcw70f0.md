---
title: "Real World Development with GitHub Copilot and VS Code — Harald Kirschner, Christopher Harrison"
video_id: "eOxOzcw70f0"
url: "https://www.youtube.com/watch?v=eOxOzcw70f0"
upload_date: "2025-08-02"
date_precision: "exact"
duration: "1:19:33"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 13059
---

# Real World Development with GitHub Copilot and VS Code — Harald Kirschner, Christopher Harrison

[Watch on YouTube](https://www.youtube.com/watch?v=eOxOzcw70f0) · uploaded 2025-08-02 · 1:19:33 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/eOxOzcw70f0-real-world-development-github-copilot-vs-code))

## Transcript

**[00:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=0s)** [upbeat music] We have, um, Vibe Coding at Scale.

**[00:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=17s)** It's a talk. I'm gonna give you the expo in a very short version without all the hands-on stuff. So this is whatever, how long this will take. It's all about vibe coding, so we're gonna give fully into the vibes, embrace exponential, and forget that code exists.

**[00:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=32s)** It is about focusing on the output and not actually on the code, and that's where, where people disagree, like, if I don't look at my code as an engineer, what am I?

**[00:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=42s)** Um, and then if... What does even embracing exponentials mean in this case? So and that's... We're gonna get into that, and but we're definitely gonna forget that code exists.

**[00:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=53s)** And I think, uh, the, at the Anthropic Conference two weeks ago was a great chart of how exponentially agents run longer and longer and generate more and more code.

**[01:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=64s)** So slowly forgetting that code exists, and do you wanna review every piece of code, but building trust and adding guardrails to the AI is what this talk is about.

**[01:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=76s)** And this vibe coding journey starts kinda initially what pe- most people saw of just like, "I build an app in just one day, and I put it online, and I made money, and I...

**[01:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=86s)** Then things happened to the app, and things got leaked, and things were no longer fun." And that c- That's that fun, chaos state of vibe coding, and we're trying to move to professional zen.

**[01:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=97s)** And that initial state is what I'm now terming YOLO vibes. It's the unofficial wording, but it's all about creativity and speed. And it's a good place to be. It's being...

**[01:47](https://www.youtube.com/watch?v=eOxOzcw70f0&t=107s)** It s- is instant gratification. It's getting things up. It's about learning. It's not about shipping products, but... And so we need to get there.

**[01:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=119s)** Second stage is structured vibes. It's all about balance and sustainability. Like, how do you bring maintain- maintainability, more readable code? Like, things you might actually... Somebody in the end might wanna read that code, and you'll have a handover to somebody else.

**[02:15](https://www.youtube.com/watch?v=eOxOzcw70f0&t=135s)** And you wanna have some quality control that what you built is maintainable and not just a throwaway project.

**[02:23](https://www.youtube.com/watch?v=eOxOzcw70f0&t=143s)** And lastly, we get to spec-driven vibes. And if you have done anything on Reddit or on blogs in the, in the past, then you, past few weeks, you've probably seen people sharing their kind of best practices.

**[02:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=154s)** This is how I finally got good value out of AI, and those are, those best practices are emerging. But they bring you that scale, reliability, and velocity that, that comes with that, while still hopefully giving you some speed and gratification along the way.

**[02:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=170s)** But reducing that chaos, while maybe keeping the fun.

**[02:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=175s)** So v- vibe coding initially where we see this outcome first, as I said, it's all about not... You not, don't even wanna look at the code. Like, if you're in an editor, and I see actually people framing their experience in AI editors of a low-code mode.

**[03:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=191s)** So they, they just look at a chat panel and look at whatever comes out of it, and that's the outcome first. It's all about natural language. It's all about just staying in the flow and doing, working with the AI, and it's about auto-accepting changes.

**[03:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=206s)** So until it maybe no longer works, we might wanna undo, but otherwise, we just keep talking to the AI. "No, you did this wrong. Try again." Um, "Fix it or go to jail" is a very popular one.

**[03:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=219s)** So you can do, try all kind of... But stay in natural language. Don't, don't be too specific. So there is a use case for that, though. You wanna get a sense for YOLO vibe coding for rapid prototyping, for proof of concepts, where you just wanna get something out.

**[03:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=235s)** And that's why I actually have a ton of conversations with larger companies who wanna... who start a conversation like, "How can we do vibe coding?" And for them, it's all about getting people who are non-technical to be able to communicate ideas.

**[04:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=249s)** It's about UX people just making a mockup and being able to bring that to a meeting and being able to communicate what they wanna do in the mockup. It's all about learning.

**[04:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=258s)** Like, I had, we had, last, uh, two weeks ago at Build, we ha- they had one hour of vibe coding on stage live, and people build games. And I use Three.js which I have tried many years ago, but I haven't used Three.js in a while.

**[04:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=274s)** But once I got the code running, I could start getting into, like, how is it structured, how does it make shapes. Then I could actually understand technology because I have something working.

**[04:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=284s)** And that's, that's really the power of getting something up and running, that, that gives you the technology, something hands-on to actually try out. And of course, personal projects. So, um, I'm not sure how many of you had sit, sit down with somebody who's non-technical and showed them vibe coding and just build a wa- your water tracking app,

**[05:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=300s)** or you build something with your kids. There's all kind of personal projects you can now finally solve over the weekend, thanks to YOLO vibe coding.

**[05:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=311s)** So let's do some YOLO vibe coding. This is, uh, AI generated, so the images do reflect the vibe. So this is really about voice input, relaxing. I guess coffee is in there as well.

**[05:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=321s)** But let's get going. Um, okay. So in VS Code for YOLO vibe coding, we're gonna start with an empty VS Code. So hit Command+Shift+N.

**[05:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=337s)** Insiders. Sorry? Are we supposed to use Insiders in VS Code? I might show off Insider stuff, but all of what I'm showing is also in Stable. If you have Insiders, use Insiders.

**[05:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=345s)** Insiders is the pre-release version of VS Code that ships on a daily basis, like f- Firefox Nightly, uh, Chrome Canary, Dev where it ships nightly.

**[05:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=358s)** So on your left side, you will have no folder open. On your right side, you will have Copilot open. Everybody got this?

**[06:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=367s)** Raise your hand. Cool. Awesome. [laughs] So, um, who has used agent mode? Just checking so I'm not have to explain everything. Okay, cool. So agent mode, uh, the, probably the default you wanna have set, and default with setting.

**[06:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=384s)** Um, Claude Sonnet 4 is great at front-end stuff. So for me personally, my, my favorite. Is it big enough? Yeah.

**[06:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=392s)** And now what's interesting, so just one, one quick tour of how we're gonna do vibe coding is, there's actually this interesting setting here. Is this zooming? Yeah. Is New Workspace in VS Code.

**[06:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=405s)** And for this first round of vibe coding, I want you to go into this tools picker down here and actually disable scaffold new workspace. 'Cause it will help you scaffold your workspace, but it will lower the vibes if you're just trying to do HTML coolness.

**[07:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=423s)** Sorry, how do you get to that menu?

**[07:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=425s)** Oh, yes. Uh, tools picker down here. That's the little one. Uh, how to get into this menu? There's a tool-

**[07:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=432s)** Ah

**[07:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=432s)** ... this tools picker. Okay. [speaking] Uh-oh. [laughs] Yes. It might be in a diff- it was in a different spot before. Um, if you don't see, check that you're in agent mode.

**[07:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=444s)** Otherwise, you don't have tools.

**[07:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=450s)** Oh.

**[07:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=450s)** Yes. Ask mode. Yeah. Okay. First step, into the panel is switch to agent mode down here. It sh- might be in Ask by default.

**[07:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=458s)** Yeah, it is.

**[07:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=459s)** Cool. And then second step, go into the tools menu, which only appears in agent mode. Soon, agent mode's gonna be default, and this whole where is my, my tools picker is less of a problem.

**[07:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=475s)** Okay, so n- And then what you wanna uncheck is this new section.

**[08:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=480s)** And we're gonna check out new-

**[08:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=481s)** Add MCP server and install extension.

**[08:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=484s)** Yes. Do you see nothing?

**[08:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=485s)** And I see those two items and nothing else.

**[08:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=489s)** That's not enough. I, I see more, more of you see. Um, you might be... Yes, I think that's fine. Let me just-

**[08:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=498s)** VS Code Insiders channel.

**[08:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=498s)** Shoot.

**[08:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=498s)** Or it's not Insiders.

**[08:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=501s)** Okay, good. Insiders. Maybe that... [laughs] Yes. I, I think this is actually... It's very recent and we're actively working on that. So keep it, keep it checked. It's fine. So let, let's actually use it.

**[08:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=510s)** Um, let's start with our first vibe coding using new because it's so hard to disable. And the way we're gonna do this is, um, create a, uh, let's do React Vite.

**[08:41](https://www.youtube.com/watch?v=eOxOzcw70f0&t=521s)** And that first lesson for vibe coding, use stacks that are kind of popular in front-end where the AI doesn't have to reason too much and make wild guesses. So React and Vite are good ways to run a project.

**[08:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=533s)** Um, website that for, what do we do? Um, hydration tracking.

**[09:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=543s)** Water hydration, water consumption app. Simple and big accessible UI following, uh... What do we tell the AI to make it really beautiful?

**[09:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=558s)** We tell it, uh, I like to tell it Apple design principles.

**[09:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=565s)** You can infuse it with whatever design sense you have. Mine is just make it look pretty, which always helps somehow, adding, adding that extra. So Vite water tracking hydration.

**[09:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=577s)** And that's really it. So we don't give it any constraints. We don't tell it how many buttons. Like, is it mobile friendly? Is it not mobile friendly? Is it, um, what CSS language to use?

**[09:47](https://www.youtube.com/watch?v=eOxOzcw70f0&t=587s)** Uh, I might actually not do React Vite, but might-- Oh, yeah, let's do that with Material then. With Material,

**[09:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=595s)** Material design. So yeah, now we got the stack, we got a design direction, and we tell- told it to make it pretty. Okay.

**[10:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=607s)** And then hit Run. So we're now in, in a no folder state. So what's first happening, it's gonna tell us to empty-- to open an empty folder. E-everybody got that in their flow?

**[10:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=617s)** Okay. Just gonna hit Continue. Now it's gonna actually ask me to open a folder. We're gonna make a new folder, vibing-at-ai-engineering.

**[10:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=632s)** Put that anywhere where you put your stuff, where you put your code. And now it's actually opening a new folder, and it's gonna continue to set up.

**[10:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=642s)** And to explain a bit what's happening here, so this is using the new command. A new command is, is optimized for creating projects from scratch, which if you look at the internet of how people evaluate [laughs] AI coding tools, is what every second person does.

**[10:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=658s)** Can it make me a water tracking app? Can it make me a movie database app? And so we optimize for this flow, but also it makes for this nice vibe coding from scratch.

**[11:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=668s)** Because everybody struggles with what is the right stack, how do I get started, and this is what this is here for. Uh, we got the latest, so we c- we can now read the commands.

**[11:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=679s)** And this is maybe where we do the first tweak of our settings. So if you go into settings and search for approve, you will find the auto-approve. And that's the first rule of vibe coding.

**[11:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=692s)** As we said, we, we don't wanna look at code, and we just wanna have the AI do stuff. So

**[11:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=699s)** what you can do, in my, my case, I'm gonna actually go to, over to workspace, from user to workspace, and that means that setting is only set for this workspace, which is the safest way to use this setting.

**[11:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=711s)** So use with caution. I'm gonna auto-approve, which means all of these Continue buttons won't happen anymore, and we're just gonna get results. So check that box, close it again, and we can hit Continue here.

**[12:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=726s)** This is using Vite. This is fine. And now we're gonna stop worrying about the code. Uh, but I can still read the plan. So install Material UI dependencies, create hydration tracking, Apple-inspired design, and project structure.

**[12:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=740s)** So it's running commands. Um, why are there six files already in here?

**[12:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=748s)** Okay, cool. Skips. What did it create? Oh.

**[12:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=764s)** Where did this music come from? Okay, so it already did something. Cool. Okay, we're on... Yes, keep going.

**[12:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=773s)** In this case, it tried to create something, and then it ran another terminal command. Keep going. That's fine.

**[13:02](https://www.youtube.com/watch?v=eOxOzcw70f0&t=782s)** Is it doing stuff for you? Do you see things popping up?

**[13:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=786s)** Yeah, stuff. But I, I can't find auto-approve.

**[13:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=790s)** Oh, the auto-approve?

**[13:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=791s)** It d- it doesn't look like it's in the,

**[13:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=794s)** in the Code Insiders settings. It's not inside of search. I'm not using insiders. I guess I have to think about it.

**[13:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=799s)** Oh, wait. Did we-- That was in the last version.

**[13:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=802s)** Well, insiders. I have insiders. I just haven't switched back to it.

**[13:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=805s)** Okay. Okay.

**[13:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=807s)** Well, I couldn't find it either, and I didn't want to input, like, the drop-down.

**[13:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=811s)** Okay.

**[13:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=812s)** It was in a non-insider setting. Was it? Oh.

**[13:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=815s)** Let me, let me check in VS Code Stable.

**[13:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=818s)** Here, wait. On here? Just show us.

**[13:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=819s)** Uh, show stage code. Yeah, that's my, my problem of not being enough in Stable. I shouldn't run workshops. [laughs]

**[13:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=828s)** Yeah. There you go.

**[13:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=832s)** There we go.

**[13:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=833s)** Wait, is that-- Wait. Why is that different than what came up? Jesus.

**[13:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=837s)** So you found it in-

**[13:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=838s)** Yeah

**[13:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=839s)** ... Insider?

**[13:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=839s)** Thank you so much. It-- There's two ways to get to the same thing, but it's a different menu. But it was-

**[14:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=845s)** Oh, just-

**[14:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=845s)** Anyway, yeah

**[14:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=847s)** ... the settings?

**[14:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=848s)** There's settings from the bottom and settings from the top, and they're not the same.

**[14:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=851s)** Oh. Okay.

**[14:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=854s)** I'm happy to go figure that out later.

**[14:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=857s)** There's settings up here.

**[14:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=858s)** The one, the one- I used the gear, I used the gear setting from the bottom.

**[14:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=861s)** Yeah.

**[14:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=862s)** It didn't work. But anyway.

**[14:23](https://www.youtube.com/watch?v=eOxOzcw70f0&t=863s)** The settings from the-

**[14:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=864s)** He, he got me-

**[14:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=865s)** ... the top bar. If you hit- Okay. Where's the other one?

**[14:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=870s)** Like, the one that- Oh, in- The other one ... the other setting? Yeah. Yeah, I have customized my UI too much as well. [laughs] Cool. Question?

**[14:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=878s)** Is there a way, uh, for this to run-- I know it keeps telling you to run this command in terminal, but, like, Cursor, it, it gives you those cases where you actually have it run.

**[14:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=891s)** Yes. That's, that's why we-- I think I should have said auto-approve before, so it's active for the chat session. But this is the setting I just showed is the, is the auto-approve.

**[14:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=899s)** So you, you... All the Continue buttons are basically gone, and it just auto-approves.

**[15:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=903s)** So it's running for the session then?

**[15:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=905s)** Yeah. Yeah. And for MCP tools, we actually do have drop-downs to allow, always allow for session and always allow for workspace and/or not always allows. There are some more fine-grained things we're rolling out to more tools.

**[15:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=920s)** But for-- Yeah?

**[15:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=922s)** It's still prompting you to continue when it-

**[15:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=924s)** Yeah, I think it's the auto-approve is not applied to the current session. That's... I, I showed it too late. I should've done it the other way around.

**[15:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=932s)** Okay. We got some material design coming in,

**[15:36](https://www.youtube.com/watch?v=eOxOzcw70f0&t=936s)** and this is where you need to get your coffee and just wait, hopefully. Mm. That's a good idea. Let's do that. Okay, uh, open new window. [laughs]

**[15:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=950s)** Um, okay. What, what prompt did we use? Create a Vite. So okay, now do-- in the new window, gonna do auto-approve first.

**[15:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=959s)** Um, ap-approve. [laughs] Auto-approve is already on. That's good. Um, this is another window now, and we're gonna do the same thing, and we're actually gonna use material design. I guess & is still out there, right?

**[16:13](https://www.youtube.com/watch?v=eOxOzcw70f0&t=973s)** & or flu-fluent. That's the Microsoft one. Let's see what that looks like.

**[16:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=981s)** Again, it's gonna prompt me for a folder.

**[16:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=984s)** Um, vibing at AIE two. And this is, I think, one of the key takeaways, like, trying out different ways to get to the same result is where vibe coding really shines, is-- Continue.

**[16:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1005s)** Is just trying... I, I had really good success of just, like, what are different sign-up flows that we can create? Like, create three different versions of this design to explore what this could look like.

**[16:56](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1016s)** Okay, it installed. It's updating the next in the, in the one script, and that's where it gets confusing if you have multiple open now at the same time. You gotta figure out what's running what.

**[17:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1025s)** And now this flow actually over here runs without any confirmation. So we, we set auto-approve in a correct order,

**[17:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1032s)** and it's now just creating Vite, installing, installing Fluent.

**[17:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1041s)** You notice that it got the wrong Fluent because there's a, there's a dependency. Now it's fixing those.

**[17:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1047s)** Can you show one more time how to get to that auto-approve setting? [laughs] I'm sorry.

**[17:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1053s)** Yes. So the way, um, I, I do Command+, is the quick way. So I don't use menus. I should use menus. Um, so you go up here. I have my settings up here.

**[17:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1066s)** Most probably have them on the other lower side. And you go in here and go into Settings, and this sh- is what it should look like.

**[17:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1075s)** Do your settings look like this?

**[17:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1077s)** Yeah.

**[17:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1077s)** And then if you look for Approve... Sorry, can't type. Auto-approve.

**[18:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1086s)** Do you see it? It might be Insiders.

**[18:13](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1093s)** It's all blur. [laughs] We're shipping on a monthly basis, and I thought we tweeted about it end of last month, so.

**[18:23](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1103s)** So you found it? Okay.

**[18:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1110s)** What I was... To me, this is a little slightly scary because auto-approving, like I'm just gonna run it-

**[18:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1117s)** Yeah

**[18:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1117s)** ... where, uh, I'm not trying to compare files. I'm just used to... I really wanna use this and I wanna stop paying for the internet. Um, but the challenge is that auto-approve is like I'm just gonna do this.

**[18:49](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1129s)** Yeah, yeah, yeah.

**[18:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1130s)** It's like, "Hey, would you like me to run this?" And then you say, "Yes," and it does that work for you, right? So-

**[18:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1135s)** Yeah

**[18:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1135s)** ... I'm looking for that in between, where right now it's like quite binary.

**[18:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1139s)** Yeah.

**[18:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1139s)** It's gonna either run it or it's not.

**[19:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1141s)** Yeah. The good thing, the person who owns the AI terminal integration just came back from paternity leave, so we're back on the game [laughs] to work on it. But the, um...

**[19:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1151s)** There is definitely... W- We've been looking at how to allow specific terminal commands, and that's how most tools do it. But if you think about the scary parts of chaining and running multiple commands in one command.

**[19:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1162s)** So terminals are not as predictable as you would think in how you can easily allowlist things. So if you're mostly thinking about the how to do it right, right?

**[19:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1175s)** Okay, now we got two vibe coding sessions going on here. Hide this one. This is not, this is for tomorrow.

**[19:43](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1183s)** This vibing is happening. So what you see it, it creates an App.tsx, it creates an App.css. It also creates Copilot instructions. Uh, who's been using Copilot instructions before?

**[19:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1195s)** Yeah. So that's, that's one way this out of the box experience just does things for you. It, uh, comes with instructions baked in, which is nice. It understands which stack you're using that's mostly bounded.

**[20:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1206s)** It already captured my design principles that I eloquently put in, "Please make it look like Apple." And now it's actually, there's a clean, minimal, intuitive interface, consistent UI, and everything else.

**[20:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1221s)** Uh, it broke down the technical stack, even things I haven't mentioned like CSS and responsive design. So it calls out some of the assumptions that AI will fill in if you give it a high level task.

**[20:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1234s)** Okay, this is still working on the index.css, and

**[20:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1238s)** the other one is working on the HTML file.

**[20:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1244s)** Yeah.

**[20:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1245s)** How do you create the instructions file?

**[20:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1248s)** It would just do it for you. It would usually do it as it creates the project. I haven't typed anything else so far [laughs] and we're just, we're just vibing.

**[20:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1257s)** There should be a file called instructions.

**[20:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1259s)** It, um, here created one.

**[21:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1264s)** Or page.

**[21:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1264s)** Let me see if it created one both.

**[21:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1267s)** I didn't see it.

**[21:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1267s)** Okay, there we go.

**[21:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1268s)** Intro.

**[21:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1269s)** Our first app is done. [laughs] Hydration Tracker. Stay healthy. Stay hydrated. Today's progress, we're on a quick add, five hundred milliliters. And it went with metric. Isn't that beautiful? [laughs]

**[21:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1284s)** Just how I wanted it. Maybe it got my accent. I don't know. Um, it can do plus, minus.

**[21:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1290s)** It's interesting how mine looks different.

**[21:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1292s)** Yeah, I know. So does, does everybody looks as nice as mine?

**[21:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1297s)** Do you already see yours? [laughs] Okay. Yeah. Yours better? [laughs]

**[21:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1304s)** Yeah. Yeah. That's what I thought it. This is like a very wide open vibe coding workshop. Um, I ran these a few times, and this is probably one of the nicer ones.

**[21:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1311s)** So, um, but it's also, I like actually running these with different models and getting a sense of how good each model is at design and having design sense without me telling it how to do everything.

**[22:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1324s)** And Claude is definitely usually rocking the, the icons. It got the colors really nicely. So, uh, that's been great. This is a really nice app. So now next on, because we're visual, like we haven't even checked the code.

**[22:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1338s)** We haven't read the CSS. We haven't looked at the TSX. Like is this still doing, which is doing functional programming? Like how does it handle state? I, I don't, I don't care.

**[22:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1346s)** It works. So now you can actually do a new feature we landed. You can now say

**[22:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1353s)** work visually. So I can now say this header up here, I don't know what it's called, like whatever progress indicator. Um, let's make this,

**[22:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1365s)** uh, more animated. Adding particles maybe? That's good. So MUI Paper. So this is all... Is this material design? This is material design, yeah.

**[23:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1381s)** So did you copy the component name?

**[23:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1383s)** I didn't. I hit start down here. Uh, if you have the browser preview open-

**[23:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1387s)** Yeah

**[23:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1387s)** ... did it open for you? Cool. So this is, um, to point out two features. So one is in this flow at some point, it basically started the task.

**[23:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1399s)** It did npm run dev, and then the next step it did, it opens Simple Browser. And Simple Browser is this VS Code in browser preview we have.

**[23:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1410s)** And it will just, um, and what we're injecting here, what just went away, is a little toggle you can now use to select specific elements that we then attach as a visual referen- reference and as CSS into the current chat.

**[23:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1425s)** So if I scroll back down. Here I see what's being attached. I actually, I actually click it. So everything you see under message is in the context. The element screenshot somehow didn't, didn't make it through.

**[23:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1437s)** Uh, but this one made it in, and that's basically the, the CSS description and HTML of the element we attached. So I didn't have to describe the element where it sits, it just did it for me.

**[24:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1450s)** Okay. Ran into snags. We don't care about that. Let's check the other one. Ooh. [laughs]

**[24:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1457s)** Number two, fluent design. Uh, this is what it came up with.

**[24:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1462s)** It's a little bit plain. Um, this is sad.

**[24:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1468s)** Okay. At least it has a goal reached. That's nice. Um, and it has recent entries too. It made similar assumptions- On what we want. So feature-wise, it somehow got to the same conclusion, but design-wise, uh, this is definitely more corporate.

**[24:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1484s)** Um, yeah. So that's the simplicity of vibe coding and using the new tool out of the box. Uh, if you are an insider, so you can disable new tool, it's easier to do, like, a single file HTML thing 'cause new tool is definitely biased towards using npm and installing packages, so it always ends up a little bit

**[25:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1504s)** more, um, complex.

**[25:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1508s)** Do you work with, do you work with the insiders personal?

**[25:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1511s)** Yes.

**[25:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1512s)** Yeah.

**[25:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1512s)** It's basically the team I work on. So I-

**[25:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1514s)** Okay.

**[25:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1514s)** Hi, I'm Harald. I work on VS Code. [laughs]

**[25:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1516s)** Sorry.

**[25:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1518s)** Yeah.

**[25:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1518s)** It'd be really cool to understand when you open up within insiders, what are the new things that just changed different? Like, like a, like a quick diff somehow. Like, someone could show me, like-

**[25:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1527s)** Yeah

**[25:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1527s)** ... I have them both on my machine.

**[25:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1528s)** Right

**[25:29](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1529s)** And I use them both, but then I, like, fall behind a couple days back. It's like, what are the new things and why I should be using insiders? What's-

**[25:36](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1536s)** Yes. So the, the best way to stay on top of what's new is, so we, we do-- Actually right now, this week, it's testing week and we're writing our release notes.

**[25:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1544s)** So the release notes are usually capturing everything that's new. But for insiders it's hard because it's coming out every day, so it's hard to s- point-

**[25:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1552s)** We should make an AI summarize.

**[25:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1553s)** That's a great idea. We're gonna make an MCP server that summarizes what landed.

**[25:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1557s)** Just summarize it.

**[25:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1557s)** Yeah. Yes. I like that. I like that. I like that.

**[26:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1560s)** Yeah.

**[26:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1560s)** Let's, let's do it for the next, [laughs] next demo.

**[26:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1564s)** Next time.

**[26:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1564s)** Next demo. Okay. So what do we have in our YOLO vibing toolbox? We have the agent, um, which sometimes is hard to find. Now you're all on the agent, so that's great.

**[26:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1574s)** It's all about, um... I actually didn't show that. I could have shown that. It's different panel styles. So if I go back here, um, you can actually move this into the editor,

**[26:29](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1589s)** which is nice. So some people like that. More space for your chat. Um, you can also,

**[26:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1597s)** if I go back into my panel-

**[26:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1599s)** What page did you move to?

**[26:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1599s)** Oh, uh, I moved in- i- into the dropdown here, and you can move your chats into here. So you can have multiple chats, and they actually have names, so it's easy to go back and forth.

**[26:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1608s)** You can put them in parallel to your code. So you can use all the, like, window management things.

**[26:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1612s)** Can you run them in separate windows?

**[26:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1614s)** Yes. Wait. How did you know? Um... [laughs]

**[26:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1619s)** Yes.

**[26:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1619s)** Okay. Where do we go? A new window.

**[27:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1620s)** A lot of people.

**[27:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1621s)** There you go. Now you have a chat in its own window. You can put it on your own monitor. So feature request accepted. And you can actually pin it on to be top.

**[27:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1631s)** So now if I run this, and I can close this, uh... Oop.

**[27:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1638s)** Let's move that away first. So I can accept this. This we are gonna keep. And I close it,

**[27:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1645s)** and then close [chuckles] the other one. And now we have the output, and we can just move our chat across and fully focus on the exponentials

**[27:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1655s)** that are happening in this window. Yeah. So that's one way you, you can really manage

**[27:41](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1661s)** the space how you want it. Uh, new workspace flow we showed. So it's really this optimized CLI first. You have a question?

**[27:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1670s)** On the voice dictation.

**[27:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1671s)** Okay. Okay. Yeah. And then voice dictation I haven't shown. Uh, who has tried voice dictation in GitHub Copilot already? Okay. Magic moment of, um,

**[28:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1684s)** add a dark mode, please. And maybe give it a cool name that works with a younger audience who needs to drink be- more, or maybe my kids. Make it for kids.

**[28:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1698s)** So a little more kids friendly. Thank you. Bye.

**[28:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1706s)** Okay. So, um, Command I is actually the default shortcut. Um, it's, it's a local model, which is great for privacy, and it's really fast. Uh, it's accurate. And there's an option as well if you-- when you use command, uh, voice input, that it also reads back the text, which is great for accessibility.

**[28:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1726s)** And yeah, by using just your voice, you can now finally don't put that coffee down and just keep, keep vibing. Uh, there's a Hey Copilot as well [laughs] that I think we did at some point, which I haven't used in a while.

**[29:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1741s)** Okay. Uh, I said all that. Keyboard shortcuts. There's a keyboard shortcuts if you wanna customize it to actually hold down while you talk and then let go. Uh, visual context I showed.

**[29:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1752s)** Attaching, it's great for wireframes. The in-editor preview gets hot reload. It just works. And you can attach the elements using that little send button.

**[29:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1761s)** And then auto-accept. I showed you auto-approve tool. There's also an auto, uh, tool, a auto-approve tool setting. Uh, there's also an auto-accept after delay. If you don't have that on, I love auto save.

**[29:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1774s)** It's a great VS Code feature that's already working, um, basically after delay or after focus change. It will just save it for you. And what I haven't showed, let's see if this, this works here, is the undo button.

**[29:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1788s)** Is this still going? What is this one doing? I forgot. Um, oh, this is adding the particles. Cool. It still worked on that. Go to Copilot.

**[30:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1800s)** Okay. Got stunning animations. That's great. That's what I wanted.

**[30:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1805s)** Is it doing it now? So let's keep.

**[30:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1809s)** It does animate. Nice. Particle. Nice. Look at bubbles. Okay. Um, I don't like it. Undo. Up here. Uh, those are basically our, our checkpoints. Uh, there's a new checkpoint UX coming, but because I have many people saying, telling me, "Oh, you don't have checkpoints, I can't undo stuff."

**[30:29](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1829s)** But if you already accepted stuff, or if you wanna go back to something, like this is... I li-like these particles, but for, for V zero... Oh, that's just beautiful.

**[30:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1837s)** I love it. Uh, we don't need that. Then you can also bring that back. Just need to see that again. That was really nice.[gasps]

**[30:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1845s)** Okay. So, [laughs] for people who don't like particles, we can now undo, and it's now back to the original version. So it, it has stages for each of the,

**[30:56](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1856s)** of the work it did, and you can easily go back and forth to see the before and after as well.

**[31:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1861s)** Yeah. But in Vibe code, you don't wanna look at the code because we do look at the output. [laughs]

**[31:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1868s)** Okay, um, that's the YOLO toolbox. And I think as I mentioned before, you wanna try it out just to get into the AI. Like in my case, I mentioned I like getting a sense of how good AI is at design.

**[31:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1880s)** Like, can I just give it wide tasks to explore a space, and it'll, like, come up with something interesting? Or do you need to... How detailed do I n- need to be?

**[31:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1888s)** When does it make mistakes? If I give it a general task, maybe about Java, where it's, uh, not as good at, like what will it do? Um, next one is known frameworks.

**[31:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1897s)** We went with Vite, Material Design, things that are kind of off the shelf and haven't changed in a long time, uh, f- in a large scale. So you wanna use something that's popular and have, has been consistent.

**[31:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1911s)** And lastly, we use it as a whiteboard. Um, we show it as just attaching a visual element, change this, add some particles. Um, it's really about not being, becoming too attached with whatever you're working on, but being, um, able and willing to throw it out and start from scratch if things go wrong.

**[32:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1932s)** Structured Vibe coding is this middle stage. Tries to balance the YOLO, the fun and chaos, with a more structured approach. And there it's, um, think it's the biggest impact I see from talking to customers on, like this is, this is how Vibe coding can work for us.

**[32:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1951s)** This is where we can bring somebody te- non-technical in, give them a good starter template that has a consistent tech stack, that comes with clear instructions for the LLM and how to work on it, and keeps it in its actual guardrails, and already brings in some custom tools that bring in expert domain knowledge or internal knowledge that

**[32:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1973s)** you would need to work on this code base.

**[32:56](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1976s)** And that's really kind of YOLO on, on guardrails. Uh, it's faster and gives you more consistent results, so you don't end up with something, oh, it used material design, but it should have used fluent, or it used, should have added dark mode and should have been responsive.

**[33:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1990s)** All of that can already be baked into the instructions.

**[33:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=1994s)** So I see a lot of companies bring that into their bootstrapping for greenfield projects. So we have something-- And you can, oftentimes it's, uh, you go into a meeting, and you have a product that looks already finished because you Vibe coded it with your go-to stack.

**[33:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2008s)** It uses your internal design system, so it already looks way more polished.

**[33:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2014s)** And the last piece of in-- out of mainstream workloads is where YOLO, by default, will always bias towards whatever is, like, top of the training stack. With this one, you can then customize it further down to internal stacks, internal workloads, internal deployment infrastructure that makes it work better.

**[33:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2034s)** So let's do structured Vibe coding. This is now... The image, as I, I explained, it now has wireframes and, uh, more charts. So that's what makes it more structured.

**[34:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2047s)** There we go. It's open. So what I'm gonna do now, I think I'm gonna push this...

**[34:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2056s)** Oh, is this still running? Let's see if this runs. I did

**[34:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2065s)** create this Vibe coding, so I could do another one that I can share. Just look at this one, and I'm gonna push it

**[34:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2073s)** to GitHub. It's going through completely fine. Um, cool. Front end Vibes. Perfect. Um,

**[34:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2084s)** this is all Vibes, so we're gonna make this live. Um, this is commit.

**[34:49](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2089s)** And then... All right, yeah. Oh, yeah, mi- missed this one. Who has been using this commit button here?

**[34:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2097s)** So Copilot will write your commit message. Done. This looks good. And now sync changes. And I'll share the repository.

**[35:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2112s)** This repository might still be an old name. Let me see.

**[35:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2119s)** It would be a tech reference old repository. Yeah, probably. Uh, let me just check where it sits [laughs] 'cause I forgot where it sits.

**[35:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2131s)** Oh, this is perfect. Sleep Vibes. So that's one of my Vibe exercises. Okay. There's- What was your name for browser window in VS Code? For browser window? More like a viewing your...

**[35:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2148s)** Which- It- The- It just opens sometimes, but I don't- Oh, yes, yes. Um, yes. The simple browser. Sim-- So if you go into

**[35:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2158s)** Simple Browser: Show. That's it. Sleep Vibes. Okay, and then npm install on it, and then...

**[36:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2172s)** Yeah. If would've prepared better, it would've been a Codespace and a dev container, and you just click open in Codespaces and things work. Um, come to my next show, and then we'll get that fixed.

**[36:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2187s)** You got it. Yeah. [laughs] Let me actually just open the Codespace to see. [laughs] Now I'm curious if it just works.

**[36:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2199s)** Anybody that's been using Codespaces on GitHub?

**[36:43](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2203s)** How many? Okay. Occasionally

**[36:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2208s)** The complexity lies in all the different versions of the feature parity between insiders, the regular version, all of the plugins, and some of them don't work in-

**[36:56](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2216s)** Other plugin. Yeah, yeah.

**[36:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2219s)** If everything just worked the same, it would be amazing

**[37:02](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2222s)** Yes. It mostly does, right? Like, mostly, right?

**[37:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2224s)** Yeah.

**[37:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2224s)** Yeah.

**[37:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2224s)** It, it's 95%-

**[37:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2225s)** Yeah

**[37:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2226s)** -there.

**[37:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2226s)** Yeah.

**[37:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2227s)** But it's the 5% where when something doesn't work, you just go back to any other tool.

**[37:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2230s)** Yeah.

**[37:13](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2233s)** So VS Code, the other clone, is offering me to reopen it in a container. So the dev container configuration-

**[37:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2240s)** You can try. I haven't-- I'm actually not running it in a container, but if you wanna...

**[37:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2245s)** That's all right.

**[37:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2245s)** The container is just a Node.js one, and it should work too. I did add a container, see?

**[37:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2252s)** Yeah.

**[37:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2252s)** I vibe coded my container too. [laughs] Great. I can, I can now check. So if you ever wonder what, what you did on a project, um, so this is where I created my container.

**[37:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2265s)** This is where I just asked, uh, GitHub Copilot to update my dev container. Just look at my code base and update my dev container, so it did a, a good job here.

**[37:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2274s)** Should have maybe remembered that I did that as well.

**[38:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2283s)** Okay. If, if you're ready, uh, what-- meanwhile, while you clone, while you npm install, anybody got it working already?

**[38:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2290s)** Still cloning? Okay, cool. I'll give the tour of what we have. So one is we, again, start with good Copilot instructions, and they live in .github/copilot-instructions.md. It's a s- markdown file that's included with all your agent requests, all your chat requests, all your inline chat requests.

**[38:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2313s)** Just Copilot basically gives, like, grounding foundation knowledge about your code base. And sometimes they feel a bit repetitive, like, um,

**[38:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2325s)** depending on... I, I saw some demos of, like, use-- basic- it repeats linting rules that you expect the AI to just follow anyways. [laughs] But I, I like, um, my go-to is just a one-liner on what, what, what's your stack.

**[38:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2339s)** That's, that's a good starting point. Just point it to what frameworks, what version, and that's one way to just keep it on rails with what, what it uses. Question.

**[39:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2351s)** I was experimenting with this and figuring out what would be the best way to have that be a standard that gets included in. But, like, let people not, not mess with that.

**[39:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2362s)** Like, give people some coding structure.

**[39:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2364s)** Yeah.

**[39:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2365s)** If you have a whole team of vibe coders, like, you probably don't wanna touch any of that.

**[39:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2370s)** So this is in your repo, so I think it's a good team exercise to iterate on it. Like, it shouldn't be a stale document. You can put this in your user settings as well.

**[39:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2382s)** But-

**[39:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2382s)** You probably don't want it with each app. You probably want it as a different repo, right? Like a-

**[39:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2386s)** You could do that, yeah

**[39:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2386s)** ... like a set of a way that you code and then each app codes. I've been thinking about that too.

**[39:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2391s)** Yes.

**[39:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2392s)** I've been really thinking about that.

**[39:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2392s)** So I've been trying to convince on, uh, my peers on a GitHub side this should be an organizational setting that people can set easier on, like, a organizational level and, like, something as a, as a team you can select which ones you wanna use.

**[40:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2406s)** So working on that dis- discovery sharing.

**[40:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2409s)** Is there always one file, or can you opt in for like... 'Cause if you have different languages, different-

**[40:13](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2413s)** Yes

**[40:13](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2413s)** ... settings, different things you're building, like a-

**[40:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2414s)** Good question

**[40:15](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2415s)** ... specific API.

**[40:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2416s)** Yeah. So we have this one now. These, these are new instructions. So they-- These, these are-- These become rather monolith and large and unwieldy. And now, uh, just to point out here before I go to new ones, I do also guide which tools to use.

**[40:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2434s)** I do have my first MCPs in here, and I already tell it for frontend QA review, use the browser tools that come from Playwright. Research, I use Perplexity. I have, uh, Context7 in here, which has library docs, and it keeps using this ID tool to look up IDs, but I just gave it, these are the IDs

**[40:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2452s)** you should use. Don't, don't use the other tool. So there's ways you can already guide it to specific tools you want it to apply when needed. Um, the rest is just syntax formatting, optimizations, um,

**[41:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2465s)** key conventions. Yeah. And then the other format we have is .github/instructions/name.instructions.md. And those have this front matter syntax that's becoming more popular for rules of what, what files it should apply to.

**[41:23](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2483s)** So they start to be scoped with a glob pattern. And then right now they're limited to being applied. You actually have to have the file in context. So a TypeScript file would only be applied if I actually do have a TypeScript file in here, or I do have one open, and then I e-enable this context, then, then

**[41:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2502s)** it would be applied. But if I only have this right now, which means this isn't included, it wouldn't actually apply the rule. We're, we're fixing that, and it's gonna be more

**[41:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2514s)** working as expected probably. Um, but that's, that's right now. That's, like, the biggest question I get. Like, it didn't include my rule because right now it really wants to see that file.

**[42:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2526s)** Um, yeah. So those, those are new. Uh, those shipped, I think, in the last version, so they should be also in stable, and we're actively working on those. So and then the, the new, new thing is plans, uh, or prompts.

**[42:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2538s)** And then we have the first kind of reusable tasks for, as a team, how do you think about ingraining, like, oh, we now have finally a way to tell GitHub Copilot to write tests.

**[42:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2550s)** And your AI champion on the team handcrafts this, this perfect prompt which one-shots your test

**[42:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2558s)** consistently. And now everybody's shared it in Slack, copies it around. Once you run a write test, you go back to Slack, copy it back, and that's what you wanna use prompts for.

**[42:47](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2567s)** You can finally put these prompts into a place where they can just be used by everybody. And how can they be used? So I showed these can actually be, be attached, so it can also- Go in here

**[43:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2580s)** and attach instructions. So you can, you can do it manually too, so that's one way. But I can also now go in here, um, in the chat window, and hit slash, and I can now actually run user prompts that are my own, that I create for myself, and I can u- use my plan and spec prompt you

**[43:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2598s)** see over here on the left.

**[43:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2600s)** Can you make up custom ones?

**[43:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2602s)** Yes. These are custom ones. So the ones I have here, these are already custom in the workspace.

**[43:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2608s)** And then the other ones I don't have, I'm not showing, so

**[43:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2613s)** I think we do. Wait, there's a new menu.

**[43:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2617s)** You can come up with ridiculous names again.

**[43:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2618s)** Yes. Yeah, yeah. You can name them for you. So let's make it here. Um,

**[43:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2622s)** so these, this one actually just landed yesterday. Because insiders [laughs] we can now finally have an entry point because everybody kept asking, "How do I create prompts?" And then I have to tell them which command to find it in.

**[43:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2632s)** So this is the new prompt c- configuration file, and I have some already here. So as you mentioned, like this is one that's interesting for, um, if I open this one, this is like defining how I wanna write custom instructions.

**[44:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2646s)** So whenever I'm in a new project that doesn't have custom instructions yet, I do run this prompt to, to bootstrap them for me. And yes, there should be a prompt

**[44:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2657s)** sharing website where you can find these amazing prompts that I create, and next week we're gonna [laughs]...

**[44:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2664s)** E- each, so each prompt is like a separate... It's like separate from each other?

**[44:29](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2669s)** Yes.

**[44:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2670s)** Okay.

**[44:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2670s)** So that's the main difference between instructions. Instructions are, you can have multiple. If you work on, for example, if you have one for TypeScript and one for your front-end folder, they do combine because there's multiple instructions that hopefully don't conflict with each other.

**[44:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2686s)** Um, but they, they allow you to be attaching multiple instructions, and they're really more about code. Whereas prompts are basically, uh, easy ways to inject something in this prompt field, and they stay in the conversation.

**[45:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2700s)** But they, um, they're mostly around a task and maybe giving the AI something like specific to do. Instructions you wouldn't necessarily give it like what to do, but more how to do it.

**[45:15](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2715s)** What about if you wanted it, for example, teach it to, um, always do TDD when it's writing code? That... Where do you put that?

**[45:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2724s)** Yeah. Yeah. So TDD, um, good point. Uh, that would be a good way to use custom modes. So if we go into here, custom, uh, mo- sorry. So this is only insiders 'cause it just landed, so you can't follow along or if you're not insiders.

**[45:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2742s)** So custom modes will show up, um, in the dropdown. So this is like gonna... Now it just c- went into the menu, created a custom mode, and now I can pick where it shows up.

**[45:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2754s)** So it got .github/chatmodes which put it into the repository, or I just wanna keep it for myself. So a good pattern if you just wanna experiment, put it in your user folder.

**[46:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2765s)** If you wanna make everybody's life better in your team, and you have high confidence that your mode does that, then you put it into the project.

**[46:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2774s)** And then, uh, we're gonna do name this one TDD.

**[46:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2779s)** And then we're gonna ask AI to fill it in, right? Uh, prompt,

**[46:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2788s)** um, expert, expert prompt, uh, for [laughs] wait, ah, it's just typing.

**[46:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2795s)** Wait. Hi there, AI. We need a prompt that enforces test-driven development, uh, for GitHub Copilot, so it should probably first make sure it understands the problem, then write tests first, and only after tests are done maybe get confirmation from the user to then write implementation, and then keep running the tests against implementation.

**[46:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2818s)** Cool. Thanks. That's important. And I did know, I didn't necessarily actually... I'm now worried because I didn't actually activate my files context. Let's see if it... [keyboard clicking]

**[47:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2837s)** I think it should have a tool to just create modes for you if you ask it. So it's gonna, gonna make that an MCP server next.

**[47:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2845s)** Okay. Oh, it got it. Okay. Oh, wonderful. So we have a test-driven development assistant. Uh, this, this is my code, the one we, we decode. Test development, assistant, core principles, understand,

**[47:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2857s)** RED, write failing tests first. Beautiful. It wouldn't have not green. Wow, it does follow. Refactor, improve code quality, strict rules, no implementation without tests. Beautiful. Beautiful. So this our new TDD mode.

**[47:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2872s)** Um-

**[47:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2873s)** We're signing for.

**[47:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2874s)** We're signing for. Looks pretty good. It has emojis, example. Should we try it out? [laughs]

**[48:02](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2882s)** Yeah.

**[48:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2883s)** Okay. We have-

**[48:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2884s)** Is it a framework or no? It didn't say... Didn't it say there was a framework in that?

**[48:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2889s)** Um-

**[48:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2890s)** If you scroll back up. There was something that said, "Kind of framework."

**[48:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2896s)** Use a framework? It's framework independent it looks like.

**[48:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2898s)** Is it? Thought there was something.

**[48:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2900s)** Oh, just... Yeah, I think it does some.

**[48:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2902s)** Oh, up here.

**[48:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2902s)** Yeah.

**[48:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2902s)** Okay, so it has it right there.

**[48:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2904s)** It does make some stuff up. Yeah. Wouldn't need to do that. I can take this out. Already have my, so...

**[48:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2913s)** Um, cool. Tests drive the design. Wonderful. Okay, let's do it. So we have this project, which doesn't do anything. If we just run this, um,

**[48:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2924s)** npm run dev, probably doesn't... I think I already did this before. So this is just a basic plain landing page. So let's do the, um, what feature do we have?

**[48:56](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2936s)** I want a dashboard for GitHub issues. Just use mock data because I don't wanna wire it up to GitHub. So wanna have maybe some interesting contribution metrics and... But first actually let's make a plan.

**[49:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2950s)** Meanwhile, while I type this in, let's p- stop it. Um, TDD.

**[49:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2958s)** So a dashboard for GitHub. Um, don't worry about...

**[49:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2964s)** So now again, we give it a very broad task, but we can now put it into TDD mode,

**[49:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2971s)** which is our new amazing test-driven mode that follows all the best practices. I assume that the AI knows about TDD.

**[49:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2979s)** And let's see.

**[49:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2984s)** So you... Wait, that's it. You created a new mode there.

**[49:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2986s)** Yeah. Because we... So we went previously went into configure chat modes. We create a new mode. This mode is now enforcing the technique. We can actually, in a mode, you can say which tools it's supposed to use.

**[49:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2998s)** Sorry.

**[49:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=2999s)** Is the mode that this guy can use, is the mode in agent mode but based on-

**[50:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3005s)** Yeah

**[50:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3005s)** ... another markdown file? So it's a-

**[50:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3006s)** Yes

**[50:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3007s)** ... it's a custom agent mode.

**[50:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3008s)** Yes. Yeah.

**[50:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3009s)** When is that gonna be live?

**[50:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3011s)** Uh, it's in Insiders now. It's, it's gonna ship next week on, on the 11th.

**[50:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3016s)** Yeah.

**[50:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3016s)** So when does Insider ship?

**[50:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3020s)** Insiders ships daily, but it only releases monthly. Yeah. And we're one, one week late, uh, because there was a short, short week, so we adjusted our schedule. [background noise]

**[50:36](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3036s)** Yes. Um, so for most of you, this menu will just have these entries. And the in Insiders only,

**[50:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3045s)** if you look for modes in the command palette. So command palette, you can also click up here, show run commands, and then modes, and that's, that's the place. [background noise]

**[51:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3060s)** Can you build in, can I ask, into deploying the application?

**[51:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3068s)** Yeah.

**[51:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3068s)** There's errors in the console. There, there's gotta be a way for instead of me copying and pasting an error into-

**[51:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3078s)** Yeah. Are they in, in the output or in the problems view?

**[51:23](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3083s)** It's in the output. It's in the console, right? So just-

**[51:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3086s)** Okay. Yeah, yeah

**[51:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3087s)** ... like this one. I, I purposely did something wrong, and I wanted to see, like, the error code and the effect in the terminal.

**[51:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3095s)** Yeah.

**[51:36](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3096s)** The error for... And it goes, "Oh, you can do this and this."

**[51:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3098s)** Yeah.

**[51:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3099s)** Um, I want you to look at my pro- I want you to look at the terminal for the error, right? And right now it's in the copy and paste.

**[51:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3106s)** Yeah.

**[51:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3106s)** Is there a mode where it just constantly is looking at the terminal?

**[51:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3110s)** It-- If it runs the commands itself, it will start looking at the terminal. So the easiest way if you, if you run the deployment and the scripts itself through Copilot itself.

**[52:02](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3122s)** But otherwise, there's also context actually. If you look here, we have, um,

**[52:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3128s)** the-

**[52:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3129s)** That's my terminal open.

**[52:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3131s)** Ah. There is actually terminal last. There's terminal last command, which includes the output as well and terminal selection. Now, if you ask me why they're not in the add context, I, I couldn't tell you right now.

**[52:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3144s)** Yeah. But that's working. I think I did this thing wrong though. TDD. Let's just see.

**[52:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3158s)** Oh, the tools. It configured it made up tools. So it did... That's, that's a part it made up. That's actually, those are not the right tools.

**[52:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3166s)** Um, this is why it didn't do anything, was when I-- it just basically acted like chat and gave me the code 'cause all the tools it tried were,

**[52:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3175s)** uh, it didn't have any write access. So let's try this again.

**[53:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3184s)** So this is probably a good, good, good point to-- good thing to point out. So in now prompts as well. Let me open plan prompt. So this one can actually now set tools.

**[53:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3194s)** And if you just make a tools entry here to tools. [laughs]

**[53:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3199s)** You can now actually click here and say which tools. In this case, this is a planning prompt. So mostly you probably wanted to look at Perplexity to come up with anything it needs to find on the internet.

**[53:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3212s)** Uh, I can select that. So that's the way you can now have tools constrained for us to the prompt,

**[53:41](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3221s)** which, which always helps with high, kinda higher quality. Because if you have many tools which as you install more MCP servers, you always have this tooling explosion, and they might solve all different problems you're having throughout the day, but now you can configure it more specifically for domain.

**[53:56](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3236s)** And also Insiders only, we have tool groups, uh, tool sets as we call them. So tool sets I can... H-how do I get here?

**[54:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3251s)** Um, down here in the tool dropdown, configure tool sets and add more tools. This I think sends you to add server. But configure tool sets, open this,

**[54:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3262s)** opens this one here, and that's only for-

**[54:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3264s)** MCP servers, right?

**[54:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3265s)** Anything. Both built-in and MCP. Actually, a lot of the tools you see here, we cleaned this list up. If you use Insiders, you see them. [laughs] Then these are actually tool sets already.

**[54:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3277s)** So we use tool sets internally because edit files has multiple ways to edit files. We give the AI a few ways. Uh, code base search has grep, has file search, has different searches as well depending on what you're looking for.

**[54:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3290s)** So all of these actually are tool sets in our own backend, and we expose this now as something you can create yourself. So my research tool, for example, has the Perplexity tool to ask deep research questions, and it also has fetch. [background noise]

**[55:07](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3307s)** Before you jump, uh, over to the MCP SSE server please.

**[55:15](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3315s)** No, I didn't. No. We can show-

**[55:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3317s)** Can you jump over there please?

**[55:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3318s)** Yes. I can. Wouldn't be a talk without MCP is this. [laughs]

**[55:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3325s)** Also, there's a talk tomorrow about MCP, a whole talk track where I'll be talking about MCP, if I can finish my slides.

**[55:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3334s)** Um, okay, there we go. So let's talk about MCP. This is doing

**[55:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3339s)** something. Let's see. Not understanding requirement. It create mock data. Red phase, writing tests. It wrote tests. It... Oh, it found it as a no package library. That's, that's sad.

**[55:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3352s)** Um, and it created the test utility, and then it tried to run the tests.

**[56:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3361s)** Um, and then it asked to proceed. So that's cool. So it did the first stage of dev mode. Um, we don't need to go too deep. But, but that's modes, TDD.

**[56:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3371s)** It will ask now for con- 'cause we ask it to ask actually for confirmation, so that's why it's now pausing. It wrote tests. Uh, they're all red, so that's good.

**[56:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3381s)** Okay. We've accepted, and let's go into MCP. So MCP servers... Who has already MCP servers set up in their VS Code?

**[56:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3391s)** Good. [laughs] Two. Okay. Um, one way to get MCP servers is editing JSON, and that's really, um... There's a few other ways, but let me show you another way. Um, Playwright MCP.

**[56:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3404s)** Who's been using Playwright MCP? It's probably one of the, the coolest ones. Um, so Playwright MCP is a browser testing framework, and it allows people to access the browser locally and just take screenshots, run websites, get accessibility audits, a whole bunch of utility in there.

**[57:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3423s)** And how to get it for VS Code, there's a JSON blob that you can all ignore, and just hit install server.

**[57:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3432s)** So install server is, like, just a VS Code protocol that we use to just wire things up into VS Code. You see the same if you go to the extensions marketplace for VS Code.

**[57:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3441s)** You can hit install extension. That powers the same process. So now I can ins- um, don't hit show configuration. We need to move this down. But install server actually puts this now into my user settings.

**[57:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3454s)** And as you can see, you can have MCP servers both for yourself, and I have the one for GitHub and for GistPad, which is a cool one. I can recommend this one.

**[57:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3465s)** And then, yeah, Playwright now. So you can already see how many, um, tools it provided. You can see if anything fails, you can get to the output.

**[57:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3477s)** If there would be configuration, I can show that here. There's actually GistPad needs a GitHub token, so it's a local MCP. And what-- Have you ever seen that one?

**[58:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3489s)** So, yay, no tokens in my configuration. So you can use inputs in VS Code configuration, both in the mcp.json and your settings. And inputs, you might have already seen those in tasks.json.

**[58:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3502s)** It's how you configure your tests and your build steps in VS Code. It's the same system. Um, they're defined up here. So inputs are just an ID, a type, description, a default value, and the "password": true means it's encrypted at rest after you put it in, so it doesn't ask me anymore.

**[58:43](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3523s)** That's gonna prompt you then?

**[58:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3525s)** It would if it-- But this, this shows basically that it already has a token. But if you enter it the first time, and we can actually try that. If I-

**[58:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3533s)** Where does it actually keep it?

**[58:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3534s)** Uh, in VS Code's key storage. So if I... On Mac, it actually uses Keychain.

**[58:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3539s)** Oh, okay.

**[59:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3540s)** Yeah. So...

**[59:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3543s)** What other MCP servers do you use? Yeah.

**[59:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3546s)** Yeah. So I can show, um, GistPad is fun. It's done by actually, um, somebody at GitHub, so gistpad.dev or gistpad-mcp. That's mostly-- I'm gonna show it off tomorrow as well in my talk, um, but it's a fun one that uses, uh, Gists as a knowledge base [laughs] and also for prompts.

**[59:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3565s)** So I really like this one. Uh, it adopts a ton of, like, recent MC- MCP stuff. But I think the main ones we usually see is GitHub MCP server.

**[59:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3575s)** GistPad, just, you know.

**[59:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3579s)** Fun.

**[59:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3579s)** Lost in tangent.

**[59:40](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3580s)** Okay. Yeah.

**[59:41](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3581s)** Yeah. So this, uh, if you just wanna play around with a, with a really well-done MCP server, then that's, that's one. Um, not saying the GitHub one isn't as good, but it's, um...

**[59:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3595s)** There's a lot more coming here as well. So as they're all in, like, really active development to figure out what the best way for MCP is. Yeah.

**[1:00:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3601s)** So just a couple of steps. You're going pretty fast. So this is using npx. We're using SSE, like let's say Python.

**[1:00:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3609s)** Yeah.

**[1:00:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3609s)** So how... First, where did the, the MCP JSON-

**[1:00:15](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3615s)** Yeah

**[1:00:15](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3615s)** ... basically, where, how did you connect to the... Let's say I have a Python custom MCP server on SSE port one hundred and four.

**[1:00:23](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3623s)** Yeah.

**[1:00:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3624s)** Just example. I don't understand how you just did that.

**[1:00:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3627s)** Okay.

**[1:00:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3627s)** How do I

**[1:00:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3628s)** To SSE?

**[1:00:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3631s)** Yeah.

**[1:00:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3631s)** Okay.

**[1:00:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3631s)** Right now, I'm using npx.

**[1:00:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3633s)** Okay. And, and-

**[1:00:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3634s)** Example

**[1:00:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3635s)** Right. And in your case, that server's already running. So how, how to hook up?

**[1:00:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3639s)** Yeah, already.

**[1:00:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3639s)** Okay. Cool. Yeah, let's do that. So SSE, um, same way basically. So what-- Just finding my... Uh, max, max it out. So go back to my mcp.json, and down here-

**[1:00:56](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3656s)** JSON on this one, or workspace?

**[1:00:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3657s)** Yes. So to clear, clarification, mcp.json sits in .vscode right now, and it's per workspace, and that's shared across everybody. So hopefully it puts stuff... Either you work on it alone and it's just for you, or everybody is happy to have those MCP servers.

**[1:01:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3671s)** Oh, that's awesome.

**[1:01:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3672s)** Yeah.

**[1:01:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3676s)** That's a little tricky.

**[1:01:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3680s)** Yeah.

**[1:01:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3680s)** That's per workspace. And now npx, but the SSE part.

**[1:01:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3681s)** Yeah. Yeah. Okay. And then the-- What's now, if you hit add server, you will find what you're looking for

**[1:01:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3688s)** And then from add server, you can hit down on HTTP. So we actually do support both SSE, which is actually deprecated, and streamable HTTP, which is, uh, the, the new-fangled, easier to scale, better for your cloud.

**[1:01:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3704s)** SSE is deprecated?

**[1:01:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3706s)** It- it's no longer in the spec, yes. And we do fall back to it on a client side. But it's, it's the SSE is really hard on, on hosting, right?

**[1:01:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3715s)** Because they have these long-running connections.

**[1:01:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3718s)** Long poll.

**[1:01:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3718s)** Long, long poll. Yeah.

**[1:01:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3719s)** Yeah, yeah.

**[1:01:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3719s)** Yeah. So. Yeah. So that's, that's where you put in your, yeah, MCP SSE server. And if you wanna do it manually, it's really just, um,

**[1:02:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3731s)** you get a nice auto-complete too. So if you, you pick a name.

**[1:02:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3740s)** Example, and, um, this would be the type would be

**[1:02:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3747s)** not stdio. Actually, it's HTTP. Yeah, you already would, would use HTTP, and it would already yell at you that you don't have a URL, so I'm gonna put a URL.

**[1:02:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3757s)** So this, this is how, uh, everything is by default as stdio once you have a URL. I think I can take this out. Yeah. So it would, would be just that entry.

**[1:02:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3766s)** So in order to learn this, are you just starting your chat in Ask instead of agent chat, and then it will give you the MCP

**[1:02:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3775s)** server?

**[1:02:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3777s)** Yes. So to get... Yes. Um, you see many pe- demos I see people hit Start here as well just to see that it's working. It's a nice configuration to just make sure it's working.

**[1:03:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3788s)** We actually do cache the tools once we saw them the first time. So how MCP works is that on the first init- initialization from the client to the server, it shares its tools back, and that's what you see here, the one tool.

**[1:03:23](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3803s)** So if you would do it right, you would never know the tools unless you start the server. We actually cache them, so you don't have to-- we don't have to start all these servers proactively once you open Copilot just to get the tools.

**[1:03:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3815s)** Wait, I just make sure. So that plus symbol on top of chat, you would be just... It, it, it would now recognize the server?

**[1:03:43](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3823s)** Yes. Yeah.

**[1:03:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3824s)** You need to get out of agent mode, right? You go to-

**[1:03:47](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3827s)** No. Actually, you wanna be in agent mode. Agent mode, uh, Ask mode will not run MCPs for you. Uh, you can, you can go,

**[1:03:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3835s)** uh, because Ask mode is not, uh, it's not actually... There's, there's no function calling inherently, right? The func- Ask mode is really this traditional ask ChatGPT question, uh, will answer based on its training data or its context.

**[1:04:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3846s)** Um. [inaudible] Yes. So there is also in Ask mode, you don't have tools. You would see it. Um, but I can do actually... Does this still work?

**[1:04:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3857s)** Um, let's do that more quickly. I think we actually do this still.

**[1:04:29](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3869s)** Yes. So we're actually blurring the line a bit now. So if you do... That's not working. Okay.

**[1:04:36](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3876s)** Yeah. But the-- y- if you actually reference specific tools in Ask mode, it will invoke them for you. But by default, the, the way where you wanna execute tools is in agent mode.

**[1:04:47](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3887s)** Oh, hi, Ed. These, um, models you're using, uh, for-

**[1:04:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3892s)** Yeah

**[1:04:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3893s)** ... model. Um, I'm interested to find configuration as to, like, how does it know that that 4.0 model or the GPT model, what subscription?

**[1:05:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3908s)** Uh, they're all coming through GitHub Copilot. So they're all using your paid... Uh, you can add your own models. Anybody has tried it? Managing a model? So, um, so I have Gemma 3 through Ollama, which runs locally, and I have OpenRouter's Perplexity R1, uh, which is actually a fine-tuned model from, of DeepSeek R1 from Perplexity.

**[1:05:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3931s)** So if you haven't tried it yet, uh, basically go into the model picker and hit Manage Models, and then we, we can actually custom configure your own API keys from Anthropic, Azure, Cerebras, Gemini, Groq, all of these.

**[1:05:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3942s)** Um, Ollama is the local one. So if you have a beefy M4 Pro, I'm still sad how many s- models I can actually run on this. [laughs] But eventually, it's gonna be small, powerful models, um, that make sense.

**[1:05:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3955s)** So-

**[1:05:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3955s)** Is there a reason that when I do that I don't see model 4.0 show up? It only shows like three patterns. You know what that is?

**[1:06:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3963s)** Uh, it might be because of your Anthropic tier, right? That's,

**[1:06:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3968s)** um... Or is it-

**[1:06:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3971s)** I have Sonnet 4.

**[1:06:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3971s)** You have Sonnet 4? Oh, oh, uh, the other one. Yeah, you might be in agent mode. So we do actually have filtering that. So that's an ongoing improvement we're doing.

**[1:06:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3979s)** That's why it's not, it's right now a preview feature only because we're still having to correctly, correctly wire up which model allows tool calling. So there's some, some... Every provider has different indicators of how tool calling works, and that's, that's one of the matching things we're doing right now.

**[1:06:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3995s)** So you might not see it because it's not on our, our list yet.

**[1:06:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=3999s)** How do you get the verbosity of when you go into profiling, let's say you have four tools. Is, is it verbose enough to say like what tool is it calling

**[1:06:49](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4009s)** within MCP?

**[1:06:49](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4009s)** Yes. Yeah. You, you, you, you will see that. So if I do just, um, one example here.

**[1:06:56](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4016s)** Uh, so just pa- so, so A, you can disable them. If you already, if you wanna be faster, you can do Command Down and just go through. So Context7 is the one I wanna keep.

**[1:07:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4026s)** Playwright I can disable right now. But once you start using them-

**[1:07:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4030s)** How do you get that?

**[1:07:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4032s)** This is Command Up and Down, the power user way of navigating

**[1:07:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4037s)** those. So these are all built-in MCP servers, and once you start, you can actually now, if I wanna be very explicit and I know which tools I want, I can use my tool sets or I can mention specific tools that are, um, in, in my list.

**[1:07:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4052s)** But I can also now just go in and say, what do we wanna do here? Um.

**[1:07:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4057s)** Research, uh, GitHub metrics. Let's actually use the research one 'cause we created it.

**[1:07:49](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4069s)** Sounds better when I use research here. Use it in a sentence [laughs]

**[1:07:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4074s)** for productivity. And now what happens now is, uh, this one has now-- is in agent mode. We have the research group set or tool set, so we'll either use Perplexity or Fetch.

**[1:08:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4089s)** And wonder if my Perplexity key is actually outdated 'cause it failed before. Let's see. Okay. So you see, I already actually approved this before. So you see, A, that it runs the server, and you actually click the server to see where it comes from.

**[1:08:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4104s)** Um, if it would have not auto, auto-approved this, because auto prove is still on from our previous session, [laughs] you can actually go in here and edit what it's sending.

**[1:08:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4115s)** Um, which now doesn't make sense 'cause it's, it's already sent. And then it writes up, uh, what it found in this case.

**[1:08:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4122s)** Does that underscore ask have anything to do with which mode it's in?

**[1:08:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4126s)** Uh, no, that's just the odd name for the Perplexity tool.

**[1:08:49](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4129s)** Okay. It happens to coincide.

**[1:08:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4132s)** Yes. Yeah, yeah. It's just, um, the verb should be before, so it's their, their naming. Yeah.

**[1:09:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4141s)** Yeah. So that's now run two. It actually did a follow-up query as well and explained it. And now I could put this in, into a spec as well. It's actually-- [laughs] I did this before, so I wrote a spec using f- for community dashboard.

**[1:09:15](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4155s)** So I did the research using Perplexity and then asked it to write a spec from it using a little query I have here for the spec. Um,

**[1:09:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4166s)** so that's one way you can quickly get things done.

**[1:09:29](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4169s)** And just to point out this one, it's, uh,

**[1:09:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4172s)** pointing it to a spec. So these are actually resolved by the AI. So if you point it to specific files, we do actually validate those as well. So if you get them wrong, I think they're underlined.

**[1:09:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4182s)** Um, you can also click them so you get all the markdown

**[1:09:47](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4187s)** goodies. Um, and then you just ask it to write on the spec, do nothing else. Uh, use Perplexity to look up stuff.

**[1:09:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4195s)** Don't lose details. Keep updating the spec. So that, that's one way to work on specs. There's probably more, more tools we'll-- we're gonna add here. Yeah. So that's MCP.

**[1:10:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4205s)** Any other MCP questions? [background noise] Uh, per MCP. So the MCP itself doesn't run anything except when you support sampling,

**[1:10:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4220s)** which we do on Insiders. Sneak preview for tomorrow. [laughs] So, but yeah. But if you use sampling, actually... I guess I have to explain sampling. So sampling is a way for MCP to reach back out from the server to the client to use the LLM on the client.

**[1:10:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4239s)** And it's-- you can often think the best use case, case are to summarize. Use cases are if you wanna, um, reduce the amount of tokens you send to the-- back to the client to explain something.

**[1:10:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4251s)** So there's a few ways. But, um, overall, there's not enough integration of sampling. Um, but so we are the first ones to, to get it out there because we already have the LLM exposed.

**[1:11:03](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4263s)** So that's cool. [background noise]

**[1:11:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4270s)** So, like, it is important, like some of these tools just run better certain LLM. Is there a way-- is there a, a non-deterministic way-

**[1:11:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4279s)** Yeah. To pick the model kind of?

**[1:11:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4281s)** No.

**[1:11:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4282s)** What-

**[1:11:22](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4282s)** To pick the darn tool. So you, you, you clearly have multiple tools.

**[1:11:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4286s)** Yeah.

**[1:11:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4287s)** And one is deciding what tool to pick.

**[1:11:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4291s)** Yeah.

**[1:11:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4291s)** You can prompt your way to it.

**[1:11:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4293s)** Right.

**[1:11:33](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4293s)** But it's still highly non-deterministic.

**[1:11:36](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4296s)** Right. So-

**[1:11:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4299s)** Is there a way-

**[1:11:41](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4301s)** Yeah

**[1:11:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4302s)** ... to remove that?

**[1:11:42](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4302s)** Yeah. So what I recommend is, A, in, in your modes, boil down the tools to what you actually need. So reducing the tools manually, either deterministically already in, in your prompt.

**[1:11:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4314s)** So this prompt could have tools for, like, what it should actually do, right? That would be one way. And then I can configure what I actually wanna have here.

**[1:12:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4321s)** Like, this should be only doing Perplexity because I-- it needs to do research, and that's all it should do.

**[1:12:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4326s)** With custom modes, that would be so much better.

**[1:12:08](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4328s)** Yeah. Custom mode. Yeah.

**[1:12:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4329s)** You have different pockets of like, code like this, code like this.

**[1:12:12](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4332s)** Right.

**[1:12:13](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4333s)** And then you kind of pick your pockets of tools.

**[1:12:15](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4335s)** Yes. So custom mode is one way, and then the other one is you can actually mention specific tools. So if you go in here into add context, and then you can actually point it to specific tools.

**[1:12:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4344s)** So you're not doing like the look up things on GitHub, and you try to find the right verbiage that it gets the right tool. You can just actually mention the tool of it should, um, for example, resolve library ID.

**[1:12:37](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4357s)** So, so you can just add these here, and then it will be handed to the AI of, like, these are the tools the user wants to use.

**[1:12:43](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4363s)** Yeah, but you do select-- it seems like you deterministically select [background noise]

**[1:12:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4368s)** It's, it's still, it-- Yeah.

**[1:12:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4370s)** Application.

**[1:12:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4371s)** Right.

**[1:12:52](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4372s)** No one-- no end user is not gonna say here they are. The end user is working with the chatbot. What tool it needs to use-

**[1:13:00](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4380s)** Yeah

**[1:13:01](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4381s)** ... is still not deterministically.

**[1:13:02](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4382s)** Yes. Yes. Tool calling is inherently always-- E-even in this case, we're telling the AI it should use it, but it might not use it. Yeah.

**[1:13:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4389s)** Yeah, but if you do it in the TCP session, like, yeah, this could be determined. It's not. There's no dynamic tool there. So I'm just trying to understand if there's-

**[1:13:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4397s)** Yeah

**[1:13:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4397s)** ... something here that you want, but I like the instruction.

**[1:13:20](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4400s)** Yeah. [background noise] Yeah. So my t-timer's down to zero. Maybe just go back to the slides to wrap it up.

**[1:13:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4410s)** There are more, right? Um, vibe coding. So we showed workspace instructions. We showed dynamic instructions which only apply to parts of the tool set. Uh, we showed custom tools, a little Playwright, deep research.

**[1:13:46](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4426s)** Uh, I haven't showed using web docs. Like, actually, one of my favorites, just point it to an existing repo and say, "Read this repo if you have questions." MCP works great for that.

**[1:13:55](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4435s)** When I work in MCP server, I just tell it, "Look in the TypeScript SDK server for Model Context Protocol if you have questions." Because we have cross-repo search, it just works.

**[1:14:04](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4444s)** Um, the a- agent actually has access to problems and tasks. So if you have tasks set up and you have linting set up, things will just work, so make sure those are set up in your template.

**[1:14:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4454s)** Um, generated commits I showed, and then fine-grained review. You can pause at any time. If it asks you questions, you can always type something in and keep steering it into the right direction.

**[1:14:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4465s)** And you can trust read-only in specific tools. And I showed you also editing.

**[1:14:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4471s)** So yeah, uh, instructions, keep refining them as it makes mistakes. One of the key ones is commit often. I didn't show commits now, but any time you g- have a working state, just make sure you commit it so AI can continue making mistakes and be creative.

**[1:14:47](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4487s)** And then last one, there's a clear pause button in the lower end. So if AI goes off and you're like, "What is it doing?" Like, "Is it do- it's doing the right thing?"

**[1:14:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4494s)** Just, just pause and review, and that's possible as well. Uh, I showed a bunch of this for spec-driven development already, but it's really about having a spec, having a blank plan and doing more custom prompts and tools, which I showed.

**[1:15:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4509s)** Um, showed reusable prompts. Um, there's more MCPs for database access and logging and project tracking, like the GitHub MCP. And there's also access to actually tests and do debugging within the agent as well.

**[1:15:24](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4524s)** So if you ask it to do test-driven development like we did, it will actually start running the tests if they're set up in VS Code correctly. And then we talked briefly about models as well.

**[1:15:32](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4532s)** So if you wanna use o3 for any of the cool stuff, the, the deeper thinking, you can do that as well.

**[1:15:39](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4539s)** Um, spec-driven is really about focusing on the spec. And I think a great way to do that is just create the spec from all the conversations you had about the spec.

**[1:15:51](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4551s)** So one way, if you have a transcript from a meeting about the project you wanna do, just feed that in and make sure you call out what the final decision is.

**[1:15:59](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4559s)** It's a great way to have meetings [laughs] and, but it's also a great way to not write the spec yourself in the end.

**[1:16:05](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4565s)** Are there any tools to determine whether a spec is good or...

**[1:16:10](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4570s)** Like, on the opposite side of that, like if-

**[1:16:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4571s)** Right

**[1:16:11](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4571s)** ... writing good spec or project requirements document-

**[1:16:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4574s)** Right

**[1:16:14](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4574s)** ... is like a... One of the, one of the guys-

**[1:16:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4577s)** I would ask AI [laughs]

**[1:16:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4578s)** ... on, uh, on Twitter, he really has interesting thing about this, says what he does is he has it generate a spec, and then he has it critique the spec-

**[1:16:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4586s)** Yeah

**[1:16:26](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4586s)** ... and say, "What are things that it's missing, and how could it be better?" And stuff like that. And he-

**[1:16:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4591s)** Yeah

**[1:16:31](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4591s)** ... basically argues with the LLM about the spec until he gets it to a state that he wants.

**[1:16:35](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4595s)** Yes. Ar- arguing with AI is one great way. So if I... I, I have focused on one run prompt, um, or prompts is... Where's one? Critique idea is one I like of just ask me three questions about my idea, right?

**[1:16:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4608s)** Just have AI go into thinking mode. Like, what would you ask somebody for feedback? Um, and

**[1:16:57](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4617s)** have it critically analyze your stuff. So these prompts, like those are basically the next level of prompt crafting where you don't just ask it to code, but pull it in as a thought partner, as a design partner, as somebody who can poke, um, holes in your idea along the way.

**[1:17:13](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4633s)** So yeah. Um, further review steps is-

**[1:17:17](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4637s)** Plan mode. Is there anything similar?

**[1:17:18](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4638s)** Yeah. Good. Cline

**[1:17:19](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4639s)** Is there anything with similar modes?

**[1:17:21](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4641s)** A plan... You, you now can create one. So we haven't, don't have a plan mode built in, but we also know Ask, Edit, Agent will not be there forever.

**[1:17:28](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4648s)** So it's, it's a, like, series of evolutions. Roo has way more modes that you can customize.

**[1:17:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4654s)** Right.

**[1:17:34](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4654s)** So I think we wanna allow de- developers to create their own. Um, because I even see very few demos of people in Cline using plan. They just give it a thing, and then it runs.

**[1:17:44](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4664s)** Yeah.

**[1:17:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4665s)** So-

**[1:17:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4665s)** Because I find, like, when I was using plan, it was so... It was so much better using plan.

**[1:17:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4670s)** Yeah.

**[1:17:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4670s)** I sort of assumed it would become a general pattern. Maybe not.

**[1:17:53](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4673s)** It is. Yeah. I mean, planning in, in vibe coding, you even do planning and then writing the implementation plan. So you would spend way more time on an initial just what and how we're doing things, and then you let it implement.

**[1:18:06](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4686s)** So that would be even plan, write the implementation plan [laughs] or, like, write the spec, write the plan, and then implement. So you would even have three modes if, if you do it correctly.

**[1:18:16](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4696s)** And then, yeah. So that's already the last one. So takeaways. You gotta experiment. You gotta figure out what works for you. Like, at what point can you just give it a task and it runs with it?

**[1:18:25](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4705s)** At what point do you wanna give it a task and write a spec first?

**[1:18:30](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4710s)** And then implement, um, keep giving it feedback and iterate. So never just accept a bad answer. And then really work on your process. Like, what, what works best for you?

**[1:18:38](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4718s)** What works best for your team? And use modes and prompts and instructions to ingrain that.

**[1:18:45](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4725s)** Um, there's some bonus mistakes you can screenshot. [laughs]

**[1:18:48](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4728s)** I'll make sure I'm making them all.

**[1:18:50](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4730s)** Yeah, please. One more. There's one more. One more screenshot. [laughs]

**[1:18:54](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4734s)** You can end up like Emacs where it has major modes and you can have multiple minor modes.

**[1:18:58](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4738s)** Minor modes, yes. That's kind of how you end up with prompts and custom modes right now, so gotta clean this up too. And then, yeah, lastly, I think there is, there is a sweet spot for how you define your code bases for AI.

**[1:19:09](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4749s)** So you wanna have well-structured, self-explaining code. You wanna have the instructions set up. You wanna have examples in your instructions. You wanna keep instructions updated. So that's it.

**[1:19:23](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4763s)** That was my unplanned workshop. Thank you for having me. [laughs]

**[1:19:27](https://www.youtube.com/watch?v=eOxOzcw70f0&t=4767s)** Thanks. [upbeat music]
