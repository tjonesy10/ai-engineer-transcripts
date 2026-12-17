---
title: "Vibe Coding at Scale: Customizing AI Assistants for Enterprise Environments - Harald Kirshner,"
video_id: "i1uPAN6uW4s"
url: "https://www.youtube.com/watch?v=i1uPAN6uW4s"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "15:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2768
---

# Vibe Coding at Scale: Customizing AI Assistants for Enterprise Environments - Harald Kirshner,

[Watch on YouTube](https://www.youtube.com/watch?v=i1uPAN6uW4s) · uploaded 2025-06-27 · 15:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/i1uPAN6uW4s-vibe-coding-at-scale-customizing-ai-assistants))

## Transcript

**[00:00](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=0s)** [upbeat music] Uh, gonna dive right in, no introductions.

**[00:17](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=17s)** Um, if you wanna follow along, get out your VS Code. Uh, some of the things I'm showing are VS Code Insiders. Who's an Insiders user? Anybody? Oh, I gotta explain that.

**[00:26](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=26s)** So Insiders is our pre-release that's built basically by whatever the build- the team landed the day before. It's gonna release actually twice a day, um, and it has all the latest things we're working on.

**[00:39](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=39s)** Uh, VS Code otherwise releases on a monthly basis. The next release is coming up next week on the 11th. So,

**[00:46](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=46s)** uh, who has done vibe coding? Anybody? Some, some. Who has negative feelings about vibe coding?

**[00:57](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=57s)** Okay, some. Uh, so yeah, it's, it's... We wanna fully give into the vibes in this presentation. Uh, it's gonna be a lot of screenshot-able slides to bring home to your team, so get your phones out now.

**[01:08](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=68s)** We're gonna embrace exponentials and forget that code even exists, how Andrej Karpathy created that vibe coding idea.

**[01:16](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=76s)** So vibe coding in itself and why it, well, it has these negative connotations. It starts in this fun chaos mode. I think it's part of the journey, what I'm presenting, looking at the clock and 13 minutes and 40 seconds, is how we get to this other side of professional zen vibes.

**[01:33](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=93s)** And to break it down a bit, this initial vibe coding, what you see most people do on YouTube when they sh- work on websites and ship them to production and then wonder why everything is slowly falling apart and their, their bills go up, that's the YOLO vibe coding and not meant to ship to production.

**[01:52](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=112s)** It's about speed and simplification. There's creativity in there. And it's really about this fast learning. Hopefully, I can highlight that.

**[02:01](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=121s)** Then next, uh, and these are all made-up terms. This is a [laughs] ever-evolving space. You can find-- If you have better words, please bring them to me. But structured vibes br- brings guardrails to how these things actually act.

**[02:13](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=133s)** And if you have an LM in this first space, it will just do creative things. Guardrails add it to, uh, br- en- enter this state of maintainability and balance it to bring you some more sustainable code in the end.

**[02:26](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=146s)** YOLO vibes are not meant to be used in a long term. Structured vibes are what, where you bring actually the, the enterprise state in, in the end that somebody, you feel comfortable handing it over.

**[02:38](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=158s)** And lastly, we have the spec-driven vibes, where I think most of you probably wanna end up with. And that's where vibes, the idea of vibe coding, scales up to large code bases with scale and reliability and really that, that velocity of everybody feeling the vibes and generating code, but in a-- generating code in a way that, that

**[02:57](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=177s)** fits into the code base. So quick YOLO, uh, outline. Um, as Karpathy termed it, it's all about the outcomes. You don't look at code. You iterate using language. Best even talk to the AI.

**[03:12](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=192s)** Then auto-accepting is really part of it. You don't wanna-- You talk to the AI, you look at what it creates, and all the rest just lands. Um, if it ever goes wrong, you just reset everything completely.

**[03:23](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=203s)** You throw out the code or you undo, and you keep going. And there is a place for YOLO vibe coding. It's not just weird weekend things. It's rapid prototyping and proof of concept.

**[03:34](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=214s)** You just wanna explore. It's where creativity really shines, and you can focus on the outcome, and that's, that's a thing where vibe coding really shines. And while you do it, you can learn.

**[03:44](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=224s)** You can try something in a Rust code base. Make a Rust game. Make a Rust Frogger. Try a different stack. Make a neon flickering Rust Frogger. Just-- And then look at the code in the end, like how do games work actually in Rust?

**[03:59](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=239s)** Have AI explain the code back to you. And lastly, personal projects is, uh, where we see it most. Just over the weekend, my kids needed an app to do X, and we build it together, and now we have an app to do X.

**[04:11](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=251s)** And I'm not shipping it to production, but it's my app.

**[04:16](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=256s)** So we can do some demos. I think the easiest way to show it off, um, just open a new VS Code window. This is my Insiders. Uh, if you haven't done it-- Oh, I have an update pending.

**[04:24](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=264s)** Oh, this is Insiders, so it's every day something new. I'm excited. But not updating now. Okay, um, in--

**[04:31](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=271s)** So make sure you're in agent mode, which right now isn't yet the default. We're working on that. Uh- We don't see it. Oh, shoot. Dun, dun, dun. Same problem, I guess.

**[04:43](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=283s)** Auto sharing to... Don't monitor. Change. W- Entire screen.

**[04:55](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=295s)** Ta-da. Okay. Thank you. Um, yeah. So let's start with the don't care about the code, and one way to do this is Auto Approve. If you look at chat Auto Approve, it's a, with caveats, cool option.

**[05:10](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=310s)** Um, and you can enable it also for, for example, your workspace only. Uh, but Auto Approve allows you to avoid all these confirmation buttons that the chat otherwise annoyingly throws at you while you're trying to vibe.

**[05:23](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=323s)** So while we're here, let's start this. Um, you see this little microphone button down here, and that is built in to VS Code. It's actually a local model. Nothing leaves your machine, and it's really, uh, it's, it's a great way to just chat with the AI.

**[05:38](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=338s)** I-- You can actually set it back that it responds everything back to you. Let's try the, uh, let's make our first app and then go back to the slides 'cause we wanna just make Copilot vibe what we ask for.

**[05:50](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=350s)** So, um, actually, the shortcut is, for me, is Command+I. Like that one.

**[05:56](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=356s)** Let's make an app for, uh, water hydration tracking in React and Vite. It should use Material UI and follow nice Apple-esque design principles. So yeah. Thank you.

**[06:10](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=370s)** Okay, and off it goes. So what, what you see now first is actually we have a create new workspace tool which lets you vibe code, um, a little bit easier.

**[06:20](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=380s)** It's... Let's do my-

**[06:22](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=382s)** Is this, uh, just Copilot or is this something else?

**[06:25](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=385s)** Just Copilot.

**[06:26](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=386s)** Okay.

**[06:26](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=386s)** Yeah, the Copilot agent mode. It comes with, with that tool. So demo one two, whatever. [laughs] It's vibe coding, so we don't care about the code,

**[06:36](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=396s)** but it has to be somewhere. Okay. Um, now because we have the repo, or workspace, it will just continue. And now it will actually just see how it starts it off.

**[06:47](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=407s)** Create a React workspace, water hydration tracking app, Material UI, Apple-esque design. It made a plan in the background, and now it shares the high-level plan with us, and it goes off.

**[06:57](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=417s)** So we can go back to the slides and not care about the code.

**[07:02](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=422s)** Uh, npm install, npm dev. So I trust it. It will do stuff. [laughs]

**[07:06](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=426s)** And the model used is the one that was at the bottom?

**[07:09](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=429s)** Yes. Yeah. So this is using Claude Sonnet 4, which I, I found really good at, um, UI. I, I actually ran the same demo with different models. 4.1 makes it look very wireframey.

**[07:18](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=438s)** Uh, 2.5 Pro has a interesting design sense where it always looks somewhat different. And Claude Sonnet makes it always look like a blockchain landing page, uh, if you make it wrong. [laughs]

**[07:29](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=449s)** So, so lots of gradients and dark and big letters.

**[07:34](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=454s)** So to kind of as we... Seven minutes. So we have, uh, YOLO Toolbox is agent mode. Um, there's a new workspace flow that's really interesting, so if you wa- haven't tried it out yet.

**[07:43](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=463s)** Um, it can also trip you off if you ask for something, a new app in an existing project. Make sure sh- make sure you... if you hit that. Voice dictation built in.

**[07:51](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=471s)** Visual context I might get to showing around. So once it actually, it starts finishing, it will open up the page in browser preview in VS Code, and I can actually select specific elements.

**[08:01](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=481s)** And then the auto-accept, uh, option, there's another auto-accept after delay if you don't have that on in VS Code. There's an auto-save that I really like to drive any live updates in the background that are running.

**[08:12](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=492s)** And the undo and revert I quickly show up here. If anything goes wrong, there's always these buttons up here for undo and going back. So see where it is.

**[08:22](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=502s)** Still installing. Our beautiful Wi-Fi making demos easier. Um-

**[08:29](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=509s)** It's working. With this approach, so how do you get console errors and things like that? Are you able to-

**[08:34](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=514s)** Yes. Actually, when it-

**[08:35](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=515s)** Yeah

**[08:35](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=515s)** ... when this is runs, and it runs in the terminal commands, and the terminal commands fail, it will actually look at the output.

**[08:40](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=520s)** Okay.

**[08:40](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=520s)** So if there's any, any dependencies missing, it will go off and install them. It's still like shadcn had some changes in how you install it, for example. It will figure out because the error message is, "Use this package instead," and the next command will use it right.

**[08:52](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=532s)** Yeah, but for example, there are console errors that do not show up in the terminal.

**[08:56](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=536s)** Terminal. Sometimes it run things in the background terminal, but there's on- ongoing fixes to make it basically always find it. Okay, let's keep going. Um,

**[09:05](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=545s)** next one, while runs. Um, it's use vibe co- use a little vibe code. So I really tried out, uh, embrace the exponentials to build that AI intuition. Like what is AI good at?

**[09:17](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=557s)** What AI can't do yet? And find that for yourself, just baseline what AI can do. And that's where YOLO vibe coding with like a very open canvas and being able to steer AI is this extremely powerful skill to inform all of other AI usage.

**[09:33](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=573s)** Then the second one is use known frameworks. I picked React and Vite in my demo because it gives a nice grounding, and it's something that hasn't changed in a while.

**[09:40](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=580s)** So that's a good way. If you use any, any new ones, you wanna be more explicit about how to read the docs and where to find information. And lastly, it's all about it- iteration.

**[09:50](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=590s)** So it's a whiteboard. You wanna, uh, wipe things off completely. You wanna start from scratch. You wanna work on specific items. But really about like having this, this iterative workflow outlined.

**[10:01](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=601s)** Quick check-in. Still working on some files. Okay, we keep going. So structured vibe coding, and that's where we bring in a template, and that template comes with a consistent tech stack, and that could be your internal stack.

**[10:14](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=614s)** It could be a container that you give to developers. So if, if you wanna work on UX, um, bring this template in, and you can just start vibing. That could be even for non-technical people.

**[10:24](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=624s)** Just check out this repo or work from this template on GitHub, open in VS Code, engage agent mode and voice mode, and start vibing. But because it's a template, it comes with this consistent tech stack, and it comes with instructions to guide, uh, the Copilot flow onto specific conventions that you're already running with.

**[10:46](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=646s)** And then lastly, we want, like, custom tools using MCP and other things to make sure, like, if it needs information or needs more context, that it can get that. And that's really more high-- more reliable and more consistent than Yolo mode.

**[10:58](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=658s)** If you ask YOLO mode, and if it wouldn't have given it Material UI, it might have picked any other design framework. It might have went with Tailwind. So and that allows you to internally we use Fluent UI.

**[11:08](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=668s)** So you're gonna use Fluent UI. This is where you get the package, and just it, it's outlined, and it's clear. And so it's really great for bootstrapping these greenfield projects because you end up with something people can hand over to engineering, and engineering doesn't say like, "This is totally not what we're doing."

**[11:23](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=683s)** Um, and this thing also, it's, it's better at the off mainstream, like anything that's non- not popular, like Spring Boot, whatever latest version you have that the AI struggles with.

**[11:32](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=692s)** You can add more instructions on top that it gets it right more often.

**[11:38](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=698s)** Gonna show a quick how does it look like. Still vibing.

**[11:44](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=704s)** Yeah, I think it's mostly internet speed here making it slow. So let's figure out, um... This is a nice repo. It's actually on the, on the internet. Um, if you go to [REDACTED:url],

**[11:58](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=718s)** and then I put it up. I think it's still on there.

**[12:02](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=722s)** Frontend Vibes Template. So let's zoom in if you want to take a screenshot for later.

**[12:07](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=727s)** I-- Well, now you know this is-

**[12:08](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=728s)** Again?

**[12:09](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=729s)** Yeah

**[12:11](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=731s)** How's this screen sharing working? I don't know. I'm not technical. Um, is this entire screen, right? So- It says you're on Desktop 2. Okay. Yeah, I think e- each time I switch back to PowerPoint, it, it tries to do the mode screen again.

**[12:25](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=745s)** Okay. So, uh- Where's the GitHub again? GitHub again.

**[12:33](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=753s)** Sharing the vibes here. Two minutes. Okay. We got it good. Um, yeah, so that's the nice template. Just gonna do a quick roundup. So one, we have chat modes.

**[12:41](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=761s)** That's what I'm highlighted here on the left, .github/chatmodes, and you can define already tools. You define what, what tools are in the mode, and what's the system prompt, and then they show up down here.

**[12:53](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=773s)** Actually, you can switch out agent. It's a new agent that's now doing test-driven development for you. And that description here I wrote in another demo [laughs] earlier about how to do test-driven development.

**[13:04](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=784s)** I didn't know there's a red, green, and, and, uh, refactor or anything else. So that's up to you how you define that mode. But this basically now guides it. You have to write tests first, and then you write code, and then it has to pass.

**[13:16](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=796s)** And only as- only move to writing code after I confirm, because I wanna review the test, and that's much easier for review to me. Um, you can also create prompts, and that's a way for your team to create these reusable tasks that are then used across different iterations.

**[13:29](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=809s)** It could be a new landing page for your design team. Like, we need a new micro-landing page. This is how you structure it, and then they can just, just create it.

**[13:37](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=817s)** And lastly, instructions. Those are new. Those are in .github/instructions, and those can outline what specific parts of the code base do.

**[13:46](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=826s)** So to go back to the slides. Yeah. The, the thing again. So you wanna bring in workspace instructions. There's a good document on VS Code documentation on customization. If you wanna go deeper, there's, um, the instructions files I showed and prompts.

**[14:02](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=842s)** You wanna make them dynamic for specific parts of the code base, and you wanna start bringing MCP. Couldn't show off MCP right now because we've run out of time.

**[14:09](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=849s)** Um, check out my MCP talk from the MCP track if you wanna see some of those demos. Um, also VS Code has access to problems and tasks, so if you have your task runner set up in VS Code and your linters properly, it will actually start fixing code as it makes mistakes, which is a really powerful context

**[14:27](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=867s)** to have for the AI. And lastly, if you haven't found that little spark like in any commit, it's really important once you start working and having workable code to keep committing the, that workable code so you don't get into weird areas where it worked before and now my vibe coding broke it, and that's always sad.

**[14:45](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=885s)** So review's important. Um, always says on these, instructions are important. Start with errors. Committing is important, so commit often. Pause the agent to inspect.

**[14:57](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=897s)** Lastly, in ten seconds, spec-driven really brings this often repeated idea, which you'll see here as well. You start with a spec, you make a plan, and then you implement the plan.

**[15:07](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=907s)** And that really brings it up to the large scale. And the features we have here I showed off, prompts, more MCPs, and more task-specific tools that you can bring in.

**[15:17](https://www.youtube.com/watch?v=i1uPAN6uW4s&t=917s)** And we're out. Happy to chat more outside. [outro music]
