---
title: "Ralph Loops: Build Dumb AI Loops That Ship — Chris Parsons, Cherrypick"
video_id: "2TLXsxkz0zI"
url: "https://www.youtube.com/watch?v=2TLXsxkz0zI"
upload_date: "2026-05-04"
date_precision: "exact"
duration: "1:48:26"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 22503
---

# Ralph Loops: Build Dumb AI Loops That Ship — Chris Parsons, Cherrypick

[Watch on YouTube](https://www.youtube.com/watch?v=2TLXsxkz0zI) · uploaded 2026-05-04 · 1:48:26 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/2TLXsxkz0zI-ralph-loops-build-dumb-ai-loops-that))

## Transcript

**[00:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=0s)** [upbeat music] Welcome.

**[00:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=16s)** So this workshop is on Ralph Loops. Uh, hands up here, who knows what a Ralph Loop is? That's almost everyone. I'm guessing that the other folks who came in were just here because they thought that sounded weird [chuckles] or, or maybe looking for a quiet place to work.

**[00:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=32s)** I don't know. But, um, you're very welcome. Uh, so, uh, what we're gonna do today, this is a two-hour workshop. We're going to, uh... If you could just kind of, um, make a little bit of space if you need to as people are coming in, that would be really helpful.

**[00:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=43s)** Thank you. This is a two-hour workshop. We're actually gonna build Ralph Loops together. We're gonna do this together on our own laptops in order to, uh, to make some stuff happen and get some things done.

**[00:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=53s)** So, so it's not just about theory. This is a very practical thing. So if you've got a laptop, you're welcome to get it out in a second. We're g- actually gonna try and do this ourselves.

**[01:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=61s)** Uh, so, uh, I d- I have a few slides, but not many. Most of this is gonna be live demos and kind of interaction, um, points as well. Um, and the idea is at the end of this, you should be able to leave with something that works, that we'll, uh, we'll apply it to a kinda toy code

**[01:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=75s)** base, uh, just for fun, uh, to create a Pomodoro timer. But, uh, but hopefully the idea is that you'll be able to use this on your real work when we get, uh, when we get done.

**[01:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=86s)** So another show of hands if it's okay. Who is using Claude Code or Codex, uh, specifically to write code? Hands up. Ooh, quite a lot of people. Specifically to write code, okay?

**[01:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=98s)** Who is using it to write all their code? Who is no longer writing any code? That's quite a lot of people. Look around for a minute. That, that is a huge change.

**[01:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=107s)** If I'd asked a bunch of programmers [REDACTED:generic_id] months ago who was not writing any more code, you'd, you'd get a very different answer. Uh, so next question: Who is using either Claude Code or Codex, um, and I'll include Cursor here as well, in their non-coding work?

**[02:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=121s)** Okay, g- quite a lot of you. What about for all your normal non-coding work?

**[02:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=126s)** Okay, interesting. Interesting. So can you just see the future, um, in the room, right? There's a few people who are starting, but we're still on that journey for sure.

**[02:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=136s)** And who has built Ralph Loops before? Last show of hands. One or two people. Okay, great. I'm gonna be looking to you for all the answers. Um, [chuckles] so that's great.

**[02:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=145s)** So, uh, just a little bit about me. My name is Chris Parsons. Uh, these days I spend most of my time trying to help, uh, teams like the team I used to run figure out what on earth to do with AI mostly.

**[02:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=155s)** So, uh, I'm a CTO. Uh, by background I've done a couple of VC-backed startups and scale-ups. And, uh, this has d- taken, uh, me and my friends by storm rather, and we are trying to still all figure it out professionally together in terms of how to help our teams adopt and use AI, so that's what I do,

**[02:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=171s)** uh, for a living these days. I have about 30 years or so of building software professionally. Been the CEO of an agency. I've done a lot of Agile consulting.

**[02:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=178s)** Remember that? Uh, and that kind of training as well back in the day. And, uh, and funnily enough, all of those, it's a whole nother talk, all of those, uh, principles and practices that we taught for years and no one really listened were...

**[03:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=190s)** A- are still very much applicable, um, to AI. So, so there we go. Um, so these days I'm actually running Ralph Loops all the time, 24 hours a day to get my work done.

**[03:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=201s)** So I'm, I'm using them to write my emails. I'm using them to check my calendar. I'm using them to write content and newsletters. I'm using them to help me do my client work.

**[03:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=210s)** So I'm using them in absolutely everything. I also use them for code, which is what we're focusing on today, but they are very much applicable to every part of our lives.

**[03:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=218s)** So by the end of the day, the idea is that you will be in the position where you can do that too. Uh, so this is how I used to work with AI until quite recently.

**[03:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=227s)** Uh, you probably can't see that very well. This is an n8n workflow, uh, that I used in order to create my weekly newsletter. It took me, uh, probably a week to write, let alone actually test and debug.

**[03:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=239s)** Uh, it's got a huge number of different things in here. This, this is like a, a featured article flow which would read various different articles from my blog and figure out whether I'd posted it before, summarize it using AI and put it there.

**[04:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=251s)** And then there's another one for grabbing, uh, links that I'd posted into a particular list, and it kind of did a bit of commentary on that. It was really quite complicated and, and difficult to run and maintain.

**[04:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=262s)** And it kind of worked okay, except that 2:00 PM on a Monday, pretty much every Monday, I would get the dreaded notification from n8n that my workflow had failed and I was just like, "Oh, no."

**[04:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=273s)** And then I'd have to go in and figure out in here what- whatever had broken and try and run it and fix it. Now, this is nothing against n8n.

**[04:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=281s)** n8n's a really cool tool, and it can do some really cool things, and I'd never have been able to orchestrate AI in the way that I was doing before without a tool like n8n.

**[04:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=290s)** Des- despite being a coder, it's just so much easier to manage in here and you can, uh, manage all the API keys really easily and it's, it's a nice tool to, to stick things together.

**[05:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=300s)** But it was so brittle to use at this kind of level of complexity, and I didn't get a huge amount of value out of it. Um, and then every time I fixed it, I would do something else.

**[05:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=308s)** And so honestly, it was probably easier for me to just write the newsletter than it would've been to maintain the thing that wrote the newsletter, and I probably had a slightly better newsletter.

**[05:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=318s)** Uh, so this wasn't great. Um, but, but this was, to my mind a few months ago, the really the only way to use AI. You had to kind of orchestrate it and manage it, give it the right data and kind of handle all the context.

**[05:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=329s)** And I thought that this was the future of automation, but it isn't really the future of automation. The future of automation is a lot more like something like this, uh, running in Claude Code.

**[05:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=339s)** So this is obviously not the actual skill. But, um, I have now in Claude Code a skill that writes newsletters for me, and it has all of those instructions.

**[05:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=347s)** In fact, I copied and pasted the n8n JSON code from there into, uh, Claude Code and said, "Write a skill based on this flow," and it did a great job.

**[05:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=356s)** Um, and then what it does is it goes through and does all, all of the things. But what's interesting about that is how does Claude Code work? Well, it reads the first thing, it decides on the next step, and then it reads the next bit, and then it decides on the next step.

**[06:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=367s)** And it kind of works through over some minutes to actually write and produce the newsletter that I was writing. And it's the same for code. It's the same for anything that we want to build using- Claude Code.

**[06:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=379s)** Claude kind of just takes care of it. You describe the kinds of things you want, and it does it. Now, what's interesting is that Claude Code fundamentally is running on a loop, isn't it?

**[06:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=388s)** It just reads the skill, calls a tool, goes back to the beginning, reads the skill again, calls a tool, calls a tool. And then at some point it figures out that it's done and it stops, and it gives you your newsletter in whatever form you want it in.

**[06:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=401s)** Um, so what's interesting is that this ships much better, more coherent newsletters than the previous, uh, the previous workflow. I still have to change them, write them, screw around with them, but, but they are, uh, they are a much better first draft than they ever were.

**[06:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=416s)** And I haven't really touched this skill. All I really do with this skill is I say at the end of a newsletter writing process, "Please just update the skill with anything you can figure out from the session you should have done differently."

**[07:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=426s)** And it makes the odd tweak here and there. Um, so that's a loop. That is this kind of form of working in loops with AI. So, so agents that originally start in workflows where you have quite complicated orchestration that looks a bit like something hellish like this, end up in a quite a simple loop, perhaps with a

**[07:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=448s)** bit better context. Now, this didn't work for the longest time, but it's now beginning to work with the latest models. And by latest model, I really mean GPT 5.X really, GPT 5.12 onwards, uh, and Claude Opus 4.6 or Sonnet 4.6 upwards.

**[07:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=465s)** So those models, uh, started emerging around about, uh, the end of November. Uh, I've no idea about Mythos, by the way. I, I've spoken to people who've used it, and they say it's, it's, it's good, but it's mostly marketing, but we'll see.

**[07:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=478s)** Um, but, um, but yes, uh, we'll, we'll see what that... where that takes us. Maybe we won't even need skills. Maybe we'll just say, "Write a newsletter," and it'll do it.

**[08:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=484s)** Who knows? Um, but what, what I'm trying to... My, my point is, is that rather than using complicated workflows, we're actually using skills and loops, much more in context of loops.

**[08:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=495s)** And any kind of agent that we run is in some way a loop already, okay? And this kind of powerful looping construct is something that you can more generally apply.

**[08:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=506s)** Um, so what happens when we take loops a little bit further? So, um, the first stage, um, is this idea, or the first idea came from Geoffrey Huntley a, a little while ago, uh, you know, ancient times in AI, which means probably about last June.

**[08:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=523s)** And he said, basically what we should do is whenever we finish using an AI to do anything, we should just try the thing again in some way. We should just, uh, just give it exactly the same prompt and see what happens.

**[08:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=537s)** See what it does again. Uh, and it sounds, it sounds a bit stupid, and it's based on... Does anyone know where this story comes from? Um, who knows why it's called a Ralph Loop?

**[09:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=546s)** Like, two people. It's called a Ralph Loop because of Ralph Wiggum, which is a Simpsons character, who basically says, um, the, uh... He just tries the same thing an- over, and over, and over again, and eventually it works.

**[09:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=558s)** Um, and, and it's all it is really. All, all that a Ralph Loop is, is, uh, build this thing or do this thing inside a prompt, then the AI goes away and does the thing, and then it finishes and says, "Okay, I've done the thing."

**[09:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=570s)** And then it says, "Okay, great, go and build this thing and, you know, and do all of the things I said to build this thing." And it goes, "Oh, okay, I'll do it again."

**[09:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=576s)** And, and the, the groundbreaking nature of what that meant was that the, uh, AI would often review its code and realize it had missed something in some way, right?

**[09:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=588s)** So it figured out that, uh, there wasn't s- it wasn't quite finished. And this is quite a common problem with AI coding tools last year. It wasn't quite done.

**[09:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=597s)** It didn't quite get to the end. And therefore it go, "Oh, yeah, I should have fixed that," but then does it again. And then, and then when it stops it says, "Right, I'm definitely finished now, 100%, it's, it's done, it's finished."

**[10:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=607s)** And then what do you do? You give it another prompt again. Say, "Go away and build the feature." And it's like, "I built the feature." And then tries it and looks and go, "Oh, yeah, there was actually this tiny thing that I should have done.

**[10:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=614s)** I really am now finished," and so on and so on. So you can kind of see the utility of kind of going through that loop, um, where you just build the feature and just then ask it to build the feature, and then you ask it to build the feature.

**[10:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=626s)** Um, so, so that's kind of the first stage of Ralph Loops. And what I'd like us to do is I'd like us to try that. So firstly, I'm gonna, uh, do a bit of live coding.

**[10:34](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=634s)** Hold onto your hats. Uh, we'll see how that goes. And, uh, we're going to try and do that process using Claude Code to see where that takes us. So, um, let me

**[10:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=647s)** start, change what I share. Sorry, it just takes a moment.

**[10:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=658s)** Okay. Great. Uh, this one. Can everybody see that okay? Can people see that at the back okay? Do you want me to increase the size? Got thumbs up? Great.

**[11:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=670s)** Okay. So this is a piece of code that I vibe coded in about three minutes last night, so it's not good. But we'll... That's the whole point, we're gonna fix it.

**[11:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=677s)** Um, so it is literally a Pomodoro timer, and you can see how it works. If I go to Python and type Pomodoro start. Woo-hoo, we've got a Pomodoro timer.

**[11:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=687s)** Uh, that's all it does. It literally just does start. It... There is no way of finding out whether it's finished or complete or anything like that, but that's what we're gonna change.

**[11:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=695s)** Um, the other cool thing, which is very important for any self-respecting vibe coded AI project, is that it has tests. So look, it's got a test. There's one test, um, to check to see whether it starts.

**[11:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=706s)** So that's great. So if we just have a quick look, and you have to forgive me if you're not a Vim fan, because I am. Um, we... Although I hardly use it now, it's quite sad.

**[11:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=715s)** You know, 20 years of muscle memory just gone. But, um, but yeah. So all it does is it literally just runs a start command, and then it saves in your Pomodoro, uh, .Pomodoro in your home directory.

**[12:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=725s)** It saves the time in which you started. Really, really simple. So this is a very simple, quite straightforward project. The difference is that it has a new folder with different things in it, and these are tickets.

**[12:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=738s)** So there are a whole bunch of ways in which we could improve this Pomodoro timer. Um, and the first ticket is, it would be really nice to know how long is left on our Pomodoro, rather than just starting it.

**[12:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=749s)** Um, so I've-- what I've done is I've created a very simple ticket system to allow us to just kind of capture some changes. These are not, um... This was one-shotted, so I have no idea if these tickets are actually good.

**[12:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=759s)** In fact, I haven't looked at some of them. So we'll see how that goes. But, um, but the idea is that, uh, we can use these in order to start building a loop of work in order to get something done.

**[12:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=770s)** So, um, what I'm gonna do to start with is I'm gonna start Claude, and I'm literally gonna say, "Write the first ticket." Um, so bear with me while Claude fires up.

**[13:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=782s)** In some ways, I'm quite glad they didn't actually release Mythos yesterday because I think... I don't think Claude would be working today if they did. Uh, that is really not working, is it?

**[13:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=791s)** That's frustrating. Wow. Let's try again.

**[13:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=810s)** I think there's a problem with Wi-Fi.

**[13:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=812s)** Oh, okay. I mean, that could cause some problems to my talk, but we'll have to see how that goes. [laughs] I don't have one of those fancy new, um, Macs that allow you to run...

**[13:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=821s)** No, this has actually locked up my computer. Can you believe that? It was working literally 10 minutes ago.

**[13:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=827s)** Uh, let me just have a look. Uh, bear with me while I debug my machine. Um, there is... Um, I've got-- I think I'm on a different Wi-Fi, so it should- Uh, no, yeah, the Wi-Fi has gone down.

**[14:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=844s)** Fun.

**[14:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=845s)** Tethering time.

**[14:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=846s)** Might have to be. Okay, hang on a second while I tether to my phone, which I think has decent 5G, so we should be good. Okay, let's see if that's any better.

**[14:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=859s)** Hooray. [laughs] Okay, let's try again. Uh, not that one. Um, cool. So, uh, code Pomodoro workshop. Okay, is that big enough? Okay, good. Let's try this. Claude via the power of 5G.

**[14:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=875s)** Look at that, it works. Uh, fantastic. Okay, so, um, what I'm gonna do is we have, as I said, a very, very simple, stupid Pomodoro timer, and we're going to implement a ticket.

**[14:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=887s)** So what I'm gonna do is I'm gonna say implement

**[14:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=890s)** this ticket. So it's in doc tickets [REDACTED:generic_id].

**[14:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=895s)** Great, and I'm just gonna save that, see what happens. So what it's gonna do is it's gonna read the ticket, uh, which I showed you briefly earlier. It's, it's, um, very straightforward, and all it does is it implements a status to see how far we've got.

**[15:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=908s)** Um, and then what I would like it to do, what I'm gonna do after this, is I'm then gonna say when it's done, 'cause it will literally be two files.

**[15:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=915s)** It's not gonna be difficult for it to do. And then I'm gonna say, you know, implement it again and see what happens.

**[15:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=921s)** So there's a few different ways that you can do this. Um, and there is no kind of one set way of doing a Ralph loop. It's really about the concept, not about anything else.

**[15:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=930s)** Great. So it's done the, the ticket. If I just quickly do a quick git diff, you can see that what it did is it added a status command. I think when I had a show of hands earlier, most of you are coders, so hopefully this is not tricky to follow.

**[15:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=941s)** And then we've got a new test. Look at that. We added a test. It didn't even ask it to, and it added a test. Oh my gosh, what is the world coming to?

**[15:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=947s)** So, um, now what I'm gonna do is I'm literally gonna say the same thing. Now, a year ago, this would've been a really important step because it would've definitely missed something.

**[15:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=955s)** Um, whereas now it's like, "Ooh, I've... You've already done it. It's fine," right? So Opus is now much better at, at noticing when things are done. Now, a traditional Ralph loop would just keep doing this, right?

**[16:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=965s)** And it would keep going with this kind of implement this ticket, implement this ticket, implement this ticket. And, um, and this is kind of boring, and it's not really gonna do very much else.

**[16:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=975s)** Um, and at some point, actually, when I tried this earlier, uh, it's interesting, it's done something different. It actually noticed that what it should have done is it actually should have updated the status to done.

**[16:24](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=984s)** So the process worked. That didn't work earlier. Uh, so that's great. So it's actually noticed something that it didn't do. So there you can see the fundamental early principle of early Ralph loops, right?

**[16:34](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=994s)** The idea that you can just zoom through and, and do something, and it will find things eventually that it missed. Because it missed that, I'm just gonna try it once more, but I, I don't think it will come up with anything else.

**[16:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1003s)** Um, like I said, latest models really don't need this step in quite the same way. Um, they, they tend to just kind of get it done. And in fact, this time it's just like, um, oh, if you're running a Ralph loop that picks up the next ticket. [laughs]

**[16:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1017s)** Oh, that's hilarious. It's, it's literally giving away my presentation. [laughs]

**[17:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1023s)** That's fantastic. Okay, um, what I'd like us to do is, I think as a starting point, the other thing you can do is you can just kill the context, and then you can do the same thing again.

**[17:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1032s)** And you can say implement doc tickets [REDACTED:generic_id], and I can't be bothered to spell it. It's- it'll find it. Um, and then, um, so now, uh, what I'm doing is basically doing the same thing, but without it knowing about the previous context.

**[17:24](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1044s)** So it'll be quite interesting to see what it does with this. Um, I'm assuming it'll find... Assuming it found the ticket. Yeah, it did find the ticket. That was easy enough for it to do.

**[17:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1052s)** It's just running the test to make sure that they work, and it all passes. Okay, so it's happy. So some people, when we, we first started using Ralph loops, is that they weren't doing it within the same session.

**[17:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1063s)** And, and, uh, there was an early Claude Code plugin that just on the stop hook, which is, which is what runs right now, when it stops running, it would just do the same command again.

**[17:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1071s)** Uh, so rather like me just typing the same thing in each time. But that didn't really work very well 'cause it didn't get very far. Whereas, uh, now what's, um, more useful or, or what people started doing was just running Claude Code in a kind of loop.

**[18:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1083s)** So they would do something like while true, um, and then do Claude, um, implement ticket [REDACTED:generic_id].

**[18:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1093s)** Right, and then done. And then that will just go through, uh, not quite actually, 'cause I didn't do claude -p, but effectively that's, that's what they were doing. Um, oh, no, now I've really screwed it up.

**[18:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1102s)** I really shouldn't have pressed Ent... Hit Enter on that, should I?

**[18:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1106s)** Okay, there we go. [laughs] So that's, but that's effec- effective what people were doing. The dumbest Ralph loop is literally that, just a while loop, and it just goes through and implements stuff.

**[18:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1115s)** Super, super easy. Um, so, um, what is the next step in Ralph loop? Well, in fact, what we're gonna do now is I'm gonna get you to get to that point, and then I'm gonna take questions from other folks.

**[18:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1127s)** So, um, let me just switch to back to here. I'm hoping... There we go. Yeah, great. Um, so what I'd like you to do, if you could crack open your laptops And, um, grab the code from here.

**[19:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1140s)** So, um, it's just on my GitHub, uh, as Pomodoro Workshop. You should be able to find that quite easily. Um, and you saw how I ran it. It's very simple.

**[19:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1147s)** Uh, you might need to set up Python on your machine, so there's... Hopefully that won't be too hard. Uh, or you just run bare Python. Uh, pomodoro.py will give you the command you can type, and then it's, um, just a unit test thing to run the test Pomodoro.

**[19:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1160s)** Super easy. And then in step four, I want you to fire up Claude Code or Codex, and I want you to try and build that ticket and make sure that it's working.

**[19:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1168s)** Um, and that will be a great starting point. Um, but don't build any more tickets yet. Don't, don't let it take you too far. And then, uh, if you are really used to that, and that is just like a literal no-brainer for you, try it in Codex.

**[19:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1181s)** Try it in something else. Try it in-- Maybe try setting up something similar in one of your own projects. Um, so something different. So I'm, I'm gonna take questions now while people are typing away on that.

**[19:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1191s)** I'm gonna give you maybe a few minutes just to get that set up, and then we'll kind of move on to the next step. Does anyone have any questions or comments or thoughts?

**[19:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1198s)** I have a microphone here, uh, if people would like to ask anything. Yeah.

**[20:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1207s)** There we go.

**[20:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1208s)** Um.

**[20:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1210s)** It should come on in a sec when...

**[20:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1213s)** Hopefully. The guys at the back are... It may not be on. Is it on?

**[20:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1220s)** Do you want me to shout it and you repeat it?

**[20:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1221s)** Yeah, you could shout and I repeat. Yeah, that could work.

**[20:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1225s)** Is it... Can I just check it's on first?

**[20:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1229s)** Yeah, it looks on. That's weird. Shout and I'll repeat anyway. Oh, there we go. There we go.

**[20:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1232s)** Okay.

**[20:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1233s)** Great.

**[20:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1233s)** Um, I've, I've played a bit around with the BMAD method, which I don't know whether you've seen that. Um-

**[20:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1240s)** No.

**[20:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1240s)** It's got a guy, a guy who's basically written a whole load of skills and commands for following a full agile process-

**[20:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1247s)** Mm-hmm

**[20:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1247s)** ... from, you know, and he's got-

**[20:49](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1249s)** Oh, yes. I think I have seen that

**[20:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1250s)** ... he's got an agent for build it, test it-

**[20:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1253s)** Sure

**[20:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1253s)** ... you know, ev- everything. And, and I, I guess... So, um, have, have you done anything where sort of using this kind of Ralph loop process, you go through that cycle?

**[21:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1265s)** You go through the full software development life cycle of each stage and then-

**[21:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1269s)** Yes. Um, I, I might get as far as that at the end. Um, but yes, I have tried some of that stuff. Um, it's really interesting, and it asks, it asks some really very good questions both around context and, and actually the value of the work.

**[21:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1287s)** It's really interesting. So yeah, we'll talk about may- maybe that a bit more at the end. Um, so ask again. If I haven't got to it, just ask the same question again and we'll get there in a Ralph loop.

**[21:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1295s)** Okay, thank you.

**[21:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1295s)** Um, anybody else got any questions? How are people getting on with setting that up? Have-- Has anyone managed to set it up? You know, kind of wave at me if you've managed to get it running.

**[21:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1304s)** Great. Great start. Has anyone managed to implement the first ticket? Hooray. A few people. You had a question?

**[21:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1310s)** No, no.

**[21:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1310s)** Oh, okay. You've done it. Great. Fab. Yeah, I probably should have given different directions for asking a question versus having finished. That's great. So a few people have got started.

**[21:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1318s)** Fantastic. Great. So you can probably tell where this is going, and if you were paying attention to the live demo, you'll already know the answer. I'll grab the mic from you so you don't have to keep holding that.

**[22:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1327s)** Thank you. Um, but yes, you don't have to just stop at one ticket. Now, is Matt Pocock happened to be in the room? I know that he's doing the workshop after this one.

**[22:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1339s)** He is the person I got this from. So if he's watching the video, thank you, Matt. Uh, this was a, this was a, a revelation to me back in sort of September last year.

**[22:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1346s)** Posted a brilliant YouTube video just about exactly how to kind of take Ralph loops to the next level. Because when they first came out, I spotted it on the internet.

**[22:34](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1354s)** I played with it and I was like, "Yeah, this is fine. It's kind of cool. It kind of spots things that AI can do where, where it's missed things and it can maybe do a slightly better job of things, but it's not gonna change everything that I do."

**[22:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1367s)** Um, and then the answer is actually it does change the entire way that I work and approach code now. So, um, I guess the, the really interesting thing is not how do I make sure Claude has finished this one thing, it's what happens if I point this kind of loop at a whole pile of things to do,

**[23:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1386s)** right? What happens when we point it at a whole list of things? Now, I tried this. I, I wrote a blog post about this, which was a bit depressing because it just showed abject failure in the entire post, to be honest.

**[23:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1397s)** But it was more about... I tried... What I tried to do is I tried to get, um, Claude, I think it was Claude at the time, to break up a big project into a lot of different tickets, and then I got it to break down all of those tickets into smaller tickets.

**[23:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1410s)** And then I got it to, to figure out what all the dependencies were between those tickets and write them all down really carefully. And then I got it to figure out how I...

**[23:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1418s)** it could use like a ton of different agents. Sorry, did you have a question?

**[23:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1422s)** I had a problem with Wi-Fi just like

**[23:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1427s)** That's fine. We've got someone there with a mic if you wanted to say it.

**[23:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1432s)** Oh, one, two. One, two. Okay. I have a problem with... I had a problem with Wi-Fi, and I didn't do the clone.

**[23:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1438s)** Oh, I'm sorry. You wanted to go to this one.

**[23:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1439s)** So like... Yeah, yeah.

**[23:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1439s)** Oh, sorry.

**[23:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1439s)** A couple of minutes. Yeah. Thank you.

**[24:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1441s)** Yeah, that's fine. I'll leave it on there. That's fine. Um, has everyone a- appreciated the slide? Okay, good. Okay, there we go. [laughs] Um, so, um, these slides by the way are created using a slide skill using Nano Banana Pro.

**[24:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1452s)** It's absolutely incredible at making slides. Um, I didn't... I haven't, apart from, like, the tiniest thing, uh, like adding a QR code, I haven't added any text to these slides.

**[24:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1462s)** They're just flat images in Google Slides. Um, they're actually... It's incredible at making slides. Um, what was I saying? Yeah. So, uh, so the idea of just creating, uh, a, a Ralph loop to just do one thing seemed a bit pointless and, and it was just working around a few limitations.

**[24:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1479s)** If you point this loop on a whole pile of work, then it becomes incredibly, uh, powerful. And as I was saying before, I created this huge complex dependency graph on my...

**[24:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1491s)** with a whole ton of different tickets about how it was gonna build this really complex system for me, and then I got... I fired up like- [REDACTED:generic_id] or seven parallel agents, and I was like, "Right, you do one stream, and you do that stream, and you pick up this ticket."

**[25:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1503s)** And it just failed horribly because the, the system just couldn't figure out what had been done and what hadn't been done. Picked up... There was lots of contention between tickets, like, "Well, I can't do anything until you...

**[25:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1513s)** until I get that shared ticket done, so I'm gonna do it." And another Claude was like, "Well, I can't do anything until that shared ticket's done, so I'm gonna do that too."

**[25:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1518s)** And then they both implemented the same thing, and it was a huge mess. So that was really very depressing, and I wrote a whole thing about it, and I was basically like, "It's impossible to orchestrate large numbers of agents.

**[25:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1529s)** You know, you just can't do it," which was obviously nonsense, but, um, that's how I felt at the time. And what was interesting was that what I'd done effectively was recreate the waterfall processes that were seen in some of the worst companies back when I was starting to code for myself in the '90s, where people would write

**[25:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1547s)** requirements documents that you had to stagger to carry into the, the requirements meetings, uh, where the, the entire project was specified upfront with all the intricate dependencies handed to the development team and then given two years to build.

**[25:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1559s)** I can see some perhaps, um, uh, slightly more seasoned people in the room sort of nodding and smiling at me when they, when they hear me talk about this.

**[26:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1567s)** But yeah, I thankfully managed to avoid working on any of those teams, but I... some of my friends did, and it was absolutely awful. And what I had done is basically I had given that to Claude to do.

**[26:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1577s)** I'd given that waterfall process to Claude to, to, um, to organize and figure out as, as it went, which was really bad. So no wonder it didn't work. If humans can't do that, how was, how was AI supposed to do any better?

**[26:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1590s)** Um, however, if instead of saying with all of your tickets, "Right, the first one is the most important, then this one, and then you should do this one. But don't think about this one until you've done that one."

**[26:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1600s)** Instead of doing that... I'm gonna go back for just a minute. Are we all good with this slide, by the way? Does anyone still need the slide? Okay. Okay, we're good.

**[26:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1607s)** Right. Uh, instead of doing that, you can just run a Ralph loop where you say something like, "Hey, just pick the next most important ticket."

**[26:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1617s)** It's as simple as that. Just figure out. Here are all the tickets. Just figure out what is the most important next one to run, okay? You don't have to worry about the dependencies.

**[27:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1625s)** You don't have to figure it out yourself. The AI is quite capable of looking at all of them, figuring out the dependencies on the fly based on what's just been done, and figuring out what the next most important thing to do is.

**[27:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1636s)** That's actually quite easy for an AI to do. The one thing it cannot do so easily is manage that process in parallel. But to be honest, when we're running these kind of loops, if you're running them continually, the bottleneck is usually not the number of agents.

**[27:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1649s)** It's usually you just keeping up with the AI, just doing things on... over and over again. So let's forget parallelism just for a minute and just start with a loop.

**[27:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1656s)** See, if you can keep up with an AI, just one AI that's running continuously, you're fine. Don't worry about parallelism just yet. Don't worry about Gas Town or any of that stuff just yet.

**[27:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1664s)** Um, as impressive as those projects are, you can just start with a simple loop. It is okay. So, um, what I'd like you to do again at this point is I'm gonna quickly show how this works for those of you, um, who don't have your laptops, but then I'd like you to just try it on your computer.

**[27:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1678s)** So again, let me find my mouse and then move to

**[28:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1688s)** sharing my screen again. Okay. Great. So if I go back to Claude, in fact, I'll go back to Vim first and look at the tickets folder. So I've got a whole bunch of tickets here.

**[28:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1700s)** I've got a status command. I've got a stop command. I've got custom durations. Never use that anyway. I use, um, other things like, you know, labels and all of that.

**[28:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1709s)** Um, I could try and figure out the dependencies myself, but I really just don't need to. I can just simply go into Claude and say, "Implement the next most important ticket using, uh, TDD

**[28:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1725s)** principles from doc/tickets. Um, commit when done." Something like that. Okay.

**[29:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1742s)** So let's see what it does. So it's now reading a whole bunch of tickets, as you can see. It's read number one, two, and three, and it's decided that the next one is number two, and it's just gonna do it.

**[29:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1755s)** That's great. So it's gonna work on it. Um, now, the interesting thing now is that once this is finishes, now it's using TDD, so it read the test first.

**[29:24](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1764s)** Uh, when it finishes, hopefully... Yeah, it's marked it as done. Very good. Remembered that time.

**[29:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1773s)** And then should commit. Let's see if it does.

**[29:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1781s)** Sorry, is this in the same session as the previous ticket?

**[29:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1784s)** No, this is a brand new session, although I think it probably had the working directory from the previous one still. So, um, in fact, I think it has. So it ha- what it hasn't done is committed those atomically, which is definitely something I could improve in my prompt, but we can cover that in a minute.

**[30:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1800s)** Um, so then hopefully it's just gonna do that,

**[30:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1805s)** and then it's gonna finish. Yeah. Great. It's done it. Fantastic. Now what I can do is I can either do that again, uh, as a Ralph loop, or I can just restart a new session, just do the same thing.

**[30:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1817s)** And this time it'll pick something else, and then it will keep working. Now, you can imagine that if I put this inside a while loop, then it should, in theory, work through all of the tickets in some way.

**[30:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1828s)** Now, whether what I get at the end is actually what I want is a whole different question. Um, but it will definitely get a lot of work done in a row.

**[30:37](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1837s)** So I'd love you to try it. So if you're... if you've got the, um, app working on your computers, um, see if you can get it to work through just as many tickets as you want to within that amount of time.

**[30:49](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1849s)** Um, so it should be able to just carry on. See if you can get it to, to actually, um, uh, maybe write a little batch script, um, just like I've done, where you do a while true and then Claude.

**[31:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1860s)** I'll show you how to do that briefly. In fact, if I just quickly Git reset, so we can start just from the beginning. Um, and in fact, I'm actually gonna go up one more

**[31:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1871s)** --hard HEAD. There we go. Great. Yeah, that's the right place to start. Um, so, uh, if you can get it to do that, then that's great. The other thing that you can do is instead of using Claude like this, you can do claude -p.

**[31:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1886s)** Uh, can you all see that okay, by the way? I'm not sure how I can make that, um-

**[31:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1890s)** Maybe clear the [coughing]

**[31:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1892s)** Yeah. Yeah, clear is a good one. Yeah.

**[31:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1895s)** Clear Claude. There we go. So what we can do is actually use claude -p like this, and you can get it to output by just doing stream-json, something like that.

**[31:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1904s)** Uh, what's it called? Something like stream-json. Um, hang on a second.

**[31:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1912s)** Let's see. Um, I think they've removed it. That's annoying. [chuckles] Never mind.

**[32:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1924s)** We just won't see any output. So there's nothing to stop you setting it up like this, and then you can just do that. And-

**[32:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1934s)** But you mean you've got to set up Claude to have full permission so it doesn't prompt right?

**[32:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1937s)** Yes. So the only way that this works is if you want to run this properly and for it to not stop, you have to be quite selective about the permissions that you give it.

**[32:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1945s)** Um, so the question was presumably you have to run Claude with full permissions for this to work. Yes. Yes, you do. Um-

**[32:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1951s)** Dangerous.

**[32:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1952s)** It depends on what you're doing. Yeah. If you're working in a little sandbox project like this, the chances of it going elsewhere to find stuff out is, is very small.

**[32:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1959s)** Um, I have a project called Lockbox, and the sole purpose of that is to try and stop it doing stupid stuff, um, by why- when it reads untrusted tokens, which could, could potentially send it off track, it, um, it basically just prevents any kind of file system access or anything after that.

**[32:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1973s)** So there are ways of, of kind of managing it. Um, so what this is doing in the background is you can't actually see it doing anything, um, because I don't have that, that output mode.

**[33:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1982s)** But you can figure out basically the... to, to run this in, in some kind of script. And if I, in fact, if I quit that, um, hopefully it will stop.

**[33:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=1993s)** There we go. No. Let's just keep going. Sorry. Clearly, clearly a, a more production-ready Ralph loop would not look like this. But you can see it's done a bunch of work.

**[33:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2003s)** So if I go to here, you can see it's already started on the status command, um, and it's just working through that at the moment. So it started at the beginning again.

**[33:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2009s)** It was just working. So, um, there's a few things to be aware of here. One is that feedback is really, really important with Ralph loops. Um, you know, you need to be able to have it run, uh, um, in a, uh, in a way that you can tell what it's doing and how it's doing it.

**[33:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2026s)** So this kind of super basic one that I've given you there isn't very good. That's not one that I would recommend running in production. Um, equally, you need to, um, figure out, uh, exactly what the prompt is for Ralph, and that's a really, really important point.

**[34:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2040s)** And I think what I'd like you to do when you're trying this is, yes, it's gonna be building a bunch of tickets in a row, but equally it's going to be, um, uh, it's gonna be doing them in a way that you don't like.

**[34:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2052s)** Um, so for example, if we go-- If I'm, if I'm running this test, which is literally just implement the next most important thing. Uh, let's start with this one.

**[34:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2063s)** Um, I would probably do something like, um, run simplify,

**[34:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2070s)** which is a really useful skill from Claude, uh, from the Anthropic team, uh, when finished and ensure you refactor to reduce duplication. You can imagine that you could br-create quite a complicated, um, skill for this, and I'll show you, I'll show you my kind of actual skill for this at the end.

**[34:49](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2089s)** But as you're kind of working through this, uh, do try and figure out, um, if there's ways that you can improve what it's doing. So give it a go, let it make a decision, and then let it write some code, and then read the code and think, "Okay, what could I have actually improved about the process?"

**[35:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2106s)** And then reset everything, and then improve the prompt after that. Um, have a go at that and see how that works. Whilst people are kind of working through that on their machines, I'm happy to take questions.

**[35:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2119s)** Yeah.

**[35:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2119s)** Um, have you used the skills like superpowers? Uh-

**[35:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2127s)** Which one, sorry?

**[35:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2128s)** Superpowers one.

**[35:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2129s)** Uh, the superpowers one, uh, what I did is I pointed Claude at the entire repository and said, "Figure out anything that isn't currently in my skill set and, um, implement them for me with my own context."

**[35:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2139s)** And that worked quite well. So I haven't used those ones particularly, but I've basically ripped them off.

**[35:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2144s)** Oh, that's great. Um, then because I use superpowers a lot, and then I just give tasks like this-

**[35:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2151s)** Mm-hmm

**[35:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2151s)** ... and then ask it to like run multiple agents in the background.

**[35:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2154s)** Yeah.

**[35:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2154s)** And have you done that is what I'm-

**[35:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2155s)** Yeah, yeah. So what you can do is there is an agent teams version, which I think I've got turned off in this particular instance of Claude Code. But what can happen is you can get, uh, Claude to, um, use, uh, sub-agents within Tmux.

**[36:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2169s)** So in fact, I think I might be able to turn that on if I can find the agent teams. There it is. CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS. So if I grab that

**[36:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2179s)** and then run Claude with that on, then you should be able to say, "Use an agent team to implement the doc/tickets in this repo," or something like this.

**[36:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2193s)** And I don't... This isn't actually running within Tmux, so, um, so actually maybe this won't work, so I might just try this again.

**[36:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2202s)** Bear with me a second. So if I grab that,

**[36:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2206s)** and then paste that there, and then grab that, and then run Tmux,

**[36:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2213s)** and then run that, in theory, in theory, um, this should, uh, start pulling up other agents. And it-- And because like I said, trying to orchestrate, uh, Ralph Loops my-- or orchestrate agents myself to try and organize all of the dependencies and complexities is actually really, really difficult to do.

**[37:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2234s)** But, um, what you can do is just give the job to Claude to do, and it does a much better job of managing that for it. So as you can see, it's already decided to print out the entire thing, the file name and the, the ticket for each, and it's got a whole bunch there.

**[37:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2249s)** So it's actually decided that they're all sequential, so therefore it should run, it should run none of them in parallel, which is kind of interesting. Um, and then it should, in theory, start an implementation agent.

**[37:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2259s)** Let's see if it's going to. Uh, I think it's just running as a sub-agent. Never mind.

**[37:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2267s)** I'm not sure that's gonna work. Never mind. If you can get it to do it, then let me know. But, but, but basically, it's an experimental feature that only came out a few weeks ago that allow, um, it to kind of start sub-agents in Claude as well, um, in order to do things.

**[38:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2282s)** Any other questions while people are working through that? Yeah.

**[38:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2284s)** You said you built a Ralph with, with the n8n automation you had, right?

**[38:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2288s)** Mm-hmm.

**[38:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2289s)** So what was the feedback loop criteria in that? So like what decides if it's a good newspaper article? Like I-

**[38:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2295s)** That's great

**[38:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2296s)** ... if a website-

**[38:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2297s)** Mm-hmm

**[38:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2298s)** ... context engineering framework. But what good looks like, if that's dynamic, if that's static, do you put that in the CLAUDE.md file?

**[38:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2305s)** Yeah, great question.

**[38:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2305s)** Like, how does that, how does that work?

**[38:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2307s)** So, so, um, the question is just to, to repeat the first half of that is when I use the n8n workflow in order to build a Ralph loop for a newsletter creator, uh, how did I know, how did, how did the agent know what good was when it kind of-

**[38:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2318s)** How did you define good as well?

**[38:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2320s)** How did I define good?

**[38:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2320s)** Yeah.

**[38:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2320s)** Okay, great question. So, so in terms of newsletters, I had already been writing my newsletter manually, so I knew roughly what I wanted it to read like and sound like.

**[38:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2330s)** I also did a bunch of research, um, using a research skill, which was something like, which I built, which is something like, um, great newsletters. And I've also did things like that.

**[39:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2341s)** I also said things like, um, "This is a fantastic written new..." In fact, I'm just gonna... This is not what I do. I actually do, "This is a fantastic newsletter that I've written or that I've read somewhere.

**[39:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2353s)** Could you please figure out why this is so good, and what are the kind of editorial principles that go- went into this newsletter for it to, to work really, really well?"

**[39:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2361s)** And then I would just paste that into-- paste the newsletter in, get it to figure out what, what was good about the newsletter, and then, and then I would check it, and then I would say, "Yes."

**[39:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2370s)** There still is an element of human taste here. You can't entirely get away with that. Having said that, I do also have a simulate audience skill, which, um, basically uses a whole bunch of different personas, uh, for different clients or, or prospective clients that I work with.

**[39:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2385s)** And then I would run it, run the finished newsletter through that and say, "Run all of these in parallel. Um, and then once you have finished that, figure out ways that I can improve this newsletter or newsletter skill in order to do that."

**[39:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2397s)** So there's a number of different ways you can do that. The kind of audience simulation's super experimental, but it's actually really effective and, and often will, will surface insights I just hadn't thought of.

**[40:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2406s)** Um, I'm, um, my, my personality as, as I'm a bit slightly all over the place, slightly kind of the way that I talk and, and communicate, um, often my clients are not like that.

**[40:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2416s)** So, um, uh, I tend to barrage people with information, and sometimes my skill will say, "Okay, there's a lot of ideas in this, Chris. You just need to focus on one main point that makes sense."

**[40:24](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2424s)** And I'm like, "Ah, that's so helpful." So, um, so yes, what's quite helpful and interesting is that you can use AI to give feedback on AI like that. The great thing about this particular, um, project that we're writing, this little Pomodoro thing that people are writing, is that it's a command line tool, and it's really simple to

**[40:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2441s)** know whether it works. So it's perfect for a Ralph loop. And in fact, these little tools that we build for ourselves, like for example, the newsletter skill, perfect for this kind of loop.

**[40:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2451s)** I, I will often say, "I want to improve this skill. Could you please back and forth, um, and, and write the content, then use another agent to read the content, decide if it's any good, come up with thing, things to improve, then send that back in and just run that as a loop."

**[41:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2464s)** Um, there's a really cool, um, skill. I wasn't gonna tell you about this until the end, but I'll tell you now. Um, there's a really cool, uh, feature inside Claude Code called /loop where is instead of, um, creating...

**[41:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2475s)** In fact, I'll start this in a new session. Instead of just doing this thing where you have to create your own while loop, you can say, "/loop every minute, um, build the next ticket

**[41:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2488s)** from doc/tickets," basically. And then what will happen is, um, the loop will set up a, um, a kind of almost like a, a repeat timer. And as you see, it's, it's got a CronCreate tool, which for the uninitiated just means do something every minute.

**[41:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2503s)** This is what those five stars mean. And, um, what it's gonna do is it will literally just build the next ticket. It-- When it finishes, it will then check the cron again, build the next ticket.

**[41:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2511s)** When it finishes, it will check the cron again and keep going. Um, so that's great for working through a bunch of tickets, but it isn't just applied to a, a set of things that you've got from before.

**[42:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2523s)** If you think about it, I'll just leave that running up there. You could have a loop that does something like this: /loop every one hour, check Linear for new bug reports from test,

**[42:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2537s)** um, and then... I just leave that running. Um, oh, yeah.

**[42:34](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2554s)** Can't spell. Um, just leave that running and, um, you're gonna get, you're gonna annoy your testing team. But, but anyway, the point is, is that you can run these kinds of loops in order to get work done in a, in a, in a quite a interesting, I guess, dynamic way, even though it's quite a simple loop.

**[42:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2575s)** Just find the next thing, do the next thing. If you think about it, a heck of a lot of our work is just loops. If we're software developers, what do we do?

**[43:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2582s)** We look at the backlog. We pick the top thing from the backlog. We pull it over to, uh, you know, in progress. We assign it to ourselves. We check on the architecture.

**[43:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2590s)** We figure out whether there's other context we need. We, uh, look at the change. We, we make the change. We submit a PR. We, um, uh, you know, r-wait for reviews.

**[43:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2601s)** We, uh, comment on the reviews. We reject the reviews. We implement the changes occasionally. We submit the PR. We merge the PR. We then go through the release process, then we start again, pick up the next ticket, and so on.

**[43:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2611s)** That is a loop. It's quite a complicated one, um, like we were talking about just a minute ago, but, but it is still a loop. It is possible to get an AI to run that entire loop.

**[43:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2620s)** There's no reason not to. Um, and that's effectively what's happening here. When, when, um, you can set up... In fact, you would never actually write this. You are much more likely to write something like this, where you'd say, "Every one hour, uh, Linear

**[43:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2636s)** Bug finding. And you'd have a skill that encoded all of those, um, those chunks of information that I just gave it in a way that would work for you and your particular team.

**[44:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2647s)** Does everyone... Does anyone not know what skills are before I go any further? Uh, no, I, I think pretty much almost everyone knows what skills are. If you haven't figured out what a skill is yet, then, then this is your homework.

**[44:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2656s)** Go and understand how skills work. They are the best, uh, way that we have at the moment of packaging up useful little parcels of context and scripts and moving them to different places or, or creating different things.

**[44:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2669s)** So, for example, I mean, I have about 50 of them that I've written. Um, and then they just do lots of different things. The great thing about skills is that you can pull them into your context whenever you need them.

**[44:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2681s)** So, for example, and I'll just do this. I could say, "Do you know how to create images using a Nano Banana?" And I can ask, um, the AI the question, and the answer is...

**[44:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2694s)** Well, I could kind of look this up, uh, but it actually knows that I have an images skill for this, funnily enough. But if you hadn't got one, it wouldn't know.

**[45:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2700s)** But if I then do images and say, uh, "How do you create images? Give me the step-by-step,"

**[45:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2710s)** then, um, what it's gonna do is it's gonna pull in that images skill, um, and then it tells me exactly how it does it. And I've actually written... In fact, I will make that bigger so you can see.

**[45:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2719s)** I've actually written a script within that skill that actually does the generation for me. Um, so it's codified the process of doing that, and it just picks whichever, um, uh, model it wants to, and it gives it content.

**[45:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2731s)** And I have these specific templates that I use in order to create specific Nano Banana, um, skills. Nano Banana's brilliant. Um, this is how I created the presentation that you're looking at.

**[45:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2742s)** I have a slide skill and an images skill that work in tandem in order to create these presentations. Cool. So let's see what the other thing has done. As you can see, it's already on ticket [REDACTED:generic_id].

**[45:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2752s)** Um, the great thing about Ralph Loops is you just keep working, keep talking about something else, and it's done a whole ton of stuff here. And it's just stopped at this point, but in a second, um, hopefully, if we just wait, it will start the whole process again.

**[46:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2766s)** There we go. Uh, it's got the scheduled task to run, and it's going again. Um, so you can just u- you can just leave Claude Code sessions, uh, running with these kind of loops in them.

**[46:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2775s)** They last about three days, so you do have to keep refreshing them. Um, but you can, you can just do that and keep it running even before you get to a more complicated write a script that wraps Claude to do a thing and all of those kinds of things.

**[46:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2789s)** Um, any other questions? Anyone got anything interesting or surprising out of their Ralph Loop? Has anyone tried this on their real work yet? This would be the interesting thing.

**[46:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2800s)** Yeah. How-- What was your experience? Have you still got the mic?

**[46:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2804s)** Yeah.

**[46:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2804s)** Yeah, yeah.

**[46:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2806s)** I just made a screenshot Ralph Loop for a website context engineering framework. So Claude just takes the screenshots and then looks at the layout.

**[46:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2813s)** Nice.

**[46:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2813s)** 'Cause it has problems with geometric, like, spacing.

**[46:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2816s)** Mm-hmm.

**[46:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2816s)** It works well. Yeah.

**[46:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2817s)** Nice. Cool. So you're actually using Claude, Claude screenshotting to g- to get feedback?

**[47:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2821s)** Yeah.

**[47:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2821s)** Yeah, that's pretty advanced. Not many people are doing that. The, um, people are trying to use, um, uh, like, um, Playwright and things like that as well to take screenshots and the Claude in Chrome plugin that comes with Claude as well.

**[47:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2833s)** You can use that in order to get it to drive Chrome and then take screenshots of what's going on. I've had mixed success with that because it, it's quite a complex thing for it to manage.

**[47:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2840s)** But, but for just basic screenshots, it works really well. For my, um, images and content, uh, that I write, um, I-- when it runs those images skills, it will always look at the images first to see whether there's any kind of a weird AI garbled text or whatever, and it will reject them without even showing me if

**[47:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2858s)** there's a problem with an image. Um, was there another question or comment? Yeah, there's a question just back here. Can you just pass the mic? Is that okay?

**[47:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2865s)** Thank you so much.

**[47:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2871s)** Um, I think it's, it's close to a question that has been already asked, um, 'cause I, I'm not quite fam-familiar with Ralph Loops. If I ask the agent to implement task one that has already been implemented-

**[48:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2883s)** Mm-hmm

**[48:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2884s)** ... would it actually check the quality of what was implemented or only check if it was done or not or marked or not?

**[48:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2890s)** Great question.

**[48:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2890s)** Yeah.

**[48:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2891s)** Yeah. It very much depends on what you set it up for. So, so there's no kind of magic to a Ralph Loop. It's just a loop. So this loop that I'm running at the moment...

**[48:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2899s)** In fact, I probably should just say, "/loop stop," otherwise it's gonna keep going and use my quota. Uh, I think, I think you can just stop like that.

**[48:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2906s)** We've got a quite a fully featured Pomodoro set up now.

**[48:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2911s)** Come on. Time to stop. Um, so it depends on-- It entirely depends on what you write. So if you, um, if you go through to... What was the loop that I set up?

**[48:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2921s)** I think it was this one. I just said, "Build the next ticket." That's very ambiguous and not very helpful. So it might not actually finish it. It may just decide to build it and not ship it.

**[48:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2931s)** It may not actually be very helpful. So what's more interesting is if you go to, um... If let me-- It's probably the easiest thing to do. If I load my, my Ralph skill.

**[49:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2945s)** This is my actual skill that I use, um, for Ralph Loops. So, um, and what I'm doing... Actually, this is slightly out of date. Um, but the one that I've got here is actually using a doc/changes folder.

**[49:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2956s)** Uh, you can see that there. But, um, I'm using a doc/tickets in this example, but I've changed it on the, the latest one. Um, but, um, but ultimately, you don't have to use a ticketing system like a flat file in a, in a, um, in the GitHub repository.

**[49:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2970s)** You could use Beads, which is Steve Yegge's version of, of this kind of approach, which is quite cool. I've used it. Um- You could use Linear, you could use Jira, you could...

**[49:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2979s)** You know, as long as you can get access to it from the AI, you can use whatever, uh, ticketing system you want. Uh, for this, for the purposes of this exercise that you're working through, I tend just to use, uh, flat files because they just work.

**[49:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=2992s)** You know, it, it's not-- You don't really need anything sophisticated. Um, in the same way, um, the, uh, the Ralph loop is entirely what you make it in terms of its effectiveness.

**[50:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3002s)** So y- so for example, um, in this particular one, um, I've given it a proper kind of role in the sense that you are one engineer in a relay team, do exactly one change, then drop the context and stop and start again.

**[50:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3014s)** That's the idea. So for this one, it's designed to be run on a shell script where it has an entirely fresh context each time, because I didn't want the context to pollute each time.

**[50:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3022s)** These days, I care much less about that because context is so much larger than it used to be. But, um, but when I wrote this, that was very important.

**[50:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3029s)** As you can see, it's specifically for code that doesn't need human review before shipping. Um, and then basically, um, it, it tells you about when work should go in there, uh, what the right time for the tool is, read the CLAUDE.md, change the format.

**[50:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3045s)** This is the format of a ticket. Um, this is all of the rationale. These are the different status values. Um, I ask it to check, uh, Git state, um, to make sure that it hasn't got a working directory.

**[50:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3056s)** Um, it's also got, you know, recovery states, so if it crashed, it knows that if there's a, a dirty working tree but the tests are passing, but you're probably done, um, but you might not be, so just double-check.

**[51:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3067s)** If the f- tests are failing, um, then it's probably just mid-flight but broken, so you should probably just throw it away or, or just treat it differently. So, so you can, you can imagine that this was built up over time of trying to, trying to get this working, trying to understand what the user wants, make sure test

**[51:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3082s)** passing is not enough, verify the actual behavior works, run things in parallel, mark it done, blah, blah, blah, blah, blah. There's an awful lot going on. Um, so with a real Ralph loop, you wanna be building up over time for your specific project exactly how to check something is working, exactly how to run the test in your

**[51:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3098s)** particular framework and dialect, how you submit things to the test team, how you want to, uh, comment on particular changes and what style you want to use. Whether you want to, um, pull off the thing that feels most obvious to you or the thing that's highest priority, or a mixture of both, depending on how you're feeling that

**[51:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3116s)** day. Whatever, whatever you want needs to be coded in it. So when you're writing a Ralph loop, um, I'll show you a, a link to grab this one at the end, but there's no need to use just mine or, or something else.

**[52:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3127s)** Just start with mine and then say, "Fix this for my project," and, and, and allow it to change and morph and evolve.

**[52:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3134s)** A couple of questions, so, um, just come forward. Thank you.

**[52:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3139s)** Hi. Um, thanks for the talk. Um, could you expand a bit more on the topic of sandboxing? 'Cause that would be the thing, uh, stopping me from running this, um-

**[52:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3149s)** Yeah. Makes a lot of sense

**[52:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3150s)** ... work.

**[52:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3150s)** Yeah. Yeah, absolutely. So there's a number of different ways to sandbox this. For this particular small project, I'm not doing that. Um, most of my work happens on a VPS, which is away from my main machine.

**[52:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3160s)** It has a few keys on it that are specific to what I want it to do, and, um, it can access developer tools. Uh, a lot of them, it can only access them read-only.

**[52:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3170s)** Um, it can also access my email, but again, it has quite strict fine-grained Claude permissions for not sending emails, 'cause that's quite important. It do- I don't let it ever send an email, only ever let it draft them.

**[53:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3180s)** So, um, so I use a combination of, uh, uh, positioning the code physically... Not physically, but like away from the machine on a different machine, on a VPS. Uh, I use Claude permissions for that as well.

**[53:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3192s)** The permission system's a bit broken, but it, it mostly works. Um, I'm trying to u- to build Lockbox to make it even better. Um, I use, um... What else do I do?

**[53:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3202s)** Uh, so the keys that I use are separate keys. So, um, the AI has its access to its own keys, which I don't use for my other stuff, so I can, I can see the kind of audit trail of what it's done.

**[53:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3213s)** So there's a number of different ways of doing it. Um, if you wanna just run things simply on your own machine, there's Docker Sandbox, which is quite cool. It's a new feature in Docker, which just allows you to do Docker Sandbox Claude, and it'll run Claude within that sandbox.

**[53:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3225s)** Um, so you can kind of isolate it within a specific container. That's quite powerful because it allows you to only change things within that specific place in the file system.

**[53:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3235s)** The challenge with that is that it can still leak data from one of your systems to another of your systems. Uh, there's a thing called the lethal trifecta. I don't know if you've heard of that.

**[54:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3244s)** Uh, Simon Willison, uh, coined it. It's, um, an idea that if you have untrusted tokens, uh, internet access, and access to secret important data you don't wanna lose, you're gonna lose that data, basically.

**[54:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3258s)** That's, that's the, the, um, the bottom line of it. Uh, so you have to kind of minimize the amount of times that those things collide in the same context.

**[54:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3266s)** Um, so yeah, lots to say about security and sandboxing specifically. Um, I tend to run-- I don't run with --dangerously-skip-permissions, uh, but I do run with, with, um, a number of things turned on by default, but not everything, basically.

**[54:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3280s)** And you kind of have to go through and figure out what, what your risk profile is and how much you care about those things. And certainly, as you're giving...

**[54:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3287s)** The main, the main things to, to read up if you're interested is to read up about the lethal trifecta, if you didn't already, weren't already aware of it, and, um, kind of be thoughtful about how much power and permission you're giving to your agents, especially if you're using something like OpenClaw, which is, uh, unfortunately insecure by default.

**[55:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3305s)** Um, I know that they've been doing a huge amount of work, um, on OpenClaw to make it more secure, but it is still a, a challenge for those kinds of agents.

**[55:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3312s)** They do have access to a lot of things. Any other questions? Yeah.

**[55:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3319s)** Uh, yeah. You had a validation step in the loop.

**[55:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3322s)** Mm-hmm.

**[55:24](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3324s)** Uh, this might be anecdotal evidence, but as soon as I changed mine to use sub-agents here now for the validation step-

**[55:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3331s)** Mm-hmm

**[55:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3331s)** ... it started finding things.

**[55:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3333s)** Oh, interesting.

**[55:34](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3334s)** Whereas as long as you're doing the validation in the same- ... step with the same context, it just pats itself on the back-

**[55:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3340s)** Yeah, yeah

**[55:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3340s)** ... and like, "Yeah, you did good."

**[55:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3341s)** That's a really, that's a really good point. Um, there's definitely, uh, confirmation bias going on with agents where they're like, "Oh, yeah, of course, I wrote it fine. It was fine.

**[55:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3348s)** I checked it a minute ago." Uh, yeah, using sub-agents is really powerful because a sub-agent starts with only a small chunk of context. It doesn't start with the full context, right?

**[55:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3356s)** So, so you can get much more, uh, power from it. So as a good example from this particular project, um, a really useful, um, skill which I mentioned earlier is Simplify.

**[56:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3367s)** Simplify is a Claude Code bundled skill, and what it does is it will look at the most recent changes, and it will run three sub-agents to try and figure out what-- whether your code should improve.

**[56:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3378s)** So you, you can see here what it's doing. So hopefully this will run, these will load, and it'll probably find a bunch of problems.

**[56:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3385s)** Yeah, great point.

**[56:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3389s)** Great presentation. Thank you. Uh, did you try OpenSpec or combined with OpenSpec or any other spec-driven framework?

**[56:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3396s)** No, I'm-- I... If I'm honest, I'm not a huge fan of spec-driven development. I know that's, that's, um, controversial, and I'll qualify that. I'm-- I worry that spec-driven development is taking us, at the extreme, is taking us back to the bad old days of Waterfall, where we would specify the entire or try and overspecify a project.

**[56:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3415s)** Even these little set of tickets, I'm not that comfortable with. I feel like specs should be much more iterative, um, and, uh, things that we can... I see it's already fixing a bunch of things.

**[57:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3427s)** That's quite cool. So it found, just to finish off that point, it found a bunch of issues there, um, and it's got some fixes. Uh, yeah, so specs, um, I like just-in-time specs.

**[57:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3437s)** I like the idea of building or thinking through what you're trying to build, creating some kind of plan in Claude Code and then executing it. That's fine. I'm happy about that, and I think that's a useful step.

**[57:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3447s)** What I worry about is, A, I, I worry about things like Carry, where they've codified that into the, to the tool. I worry that that will, uh, almost fossilize that, that one approach with, with AI that works today but may not work again when Mythos eventually comes out, right?

**[57:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3463s)** So I worry that the tools are, are, are being too quick to jump to sp- a specific structure of work that may not be the right thing in the future.

**[57:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3472s)** So I'm, I'm cautious about that. Um, I think it is obvious, it's a, it's a truism that AI needs more context in order to do well, so we should try and give it more context.

**[58:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3481s)** But I think the idea of overdoing that and, and over-speccing a project is one to be careful of, as well as over-structuring our process based on what we know about agents today.

**[58:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3491s)** 'Cause then we'll end up with working on it with a, a new kind of AI-driven process that worked best with agents that came out in 2025 or 2026, you know, when we'll still be using that in 2030, and that'd be a pointless waste of time.

**[58:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3503s)** So those are the kind of concerns I have with it.

**[58:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3506s)** Thank you.

**[58:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3507s)** Any other questions?

**[58:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3512s)** Yeah, great talk. So, uh, you mentioned that you don't like spec-driven, and you use Ralph, so basically there is no human loop. So, uh, the question arises, does Claude actually need you there?

**[58:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3523s)** Where, where is your input there?

**[58:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3525s)** Great question. Um, so I've been thinking about this quite a lot recently and having a bit of an existential crisis. I don't know about anyone else. Um, but, um, but yes.

**[58:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3534s)** What, what, what value am I adding here to this thing? Um, certainly not with writing a Pomodoro timer. I'm not sure I'm adding much value at all. I mean, I literally said I one-shotted those specs and, and there was no point there at all.

**[59:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3545s)** I'm not saying that I don't, I don't like planning out a system. What I'm, what I'm interested in at this point, and I don't have the answers, is the fact that AI often will pick better specs and, and write better specs than I can write and will often have a better idea of the kinds of direction my

**[59:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3562s)** software should go in than I necessarily will have. So I like the idea of actually having Ralph Loops that create other Ralph Loops, um, potentially, or having Ralph Loops that track whole, um, uh, customer engagements or even whole startups.

**[59:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3578s)** So I have a, a skill that I'm working on. Uh, should I show this? I'm gonna show it. It'll be fine. What could go wrong? Um, which is called Startup.

**[59:49](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3589s)** It's pretty ambitious. But the idea is that it should, um, basically guide a product through an entire startup framework. Um, so it is r- it is meant to be run as a loop.

**[1:00:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3601s)** The idea is that it... Oh, I see you all taking pictures now. Now I'm owning this thing. [laughs]

**[1:00:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3606s)** Damn it. Um, but with great thanks to Ash Maurya, who wrote some brilliant stuff on this. I should say that for the, for the, for the tape. Um, so, uh, no, really, really helpful, um, to me.

**[1:00:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3616s)** So I built this out of, um, basically all of the cool books I, I've read about startups. I, I, I'm, I'm a startup founder, co-founder, CTO, so, so this is, uh, uh, near and dear to my heart.

**[1:00:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3625s)** And what I'm trying to do here is I'm trying to give the AI enough context such that it could run my startup for me and potentially figure out what the next most important thing to work on is, and then do that in a loop, you know.

**[1:00:37](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3637s)** And then it, then there's a big outer loop that runs that says, "Okay, well, what's the next most important thing to do? Let's do that." Um, so it doesn't work.

**[1:00:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3644s)** But it, it's, it's interesting, and it's getting somewhere and, um, it will often, um, the first thing it does... I don't think I've got it to show. Um, but, um, oh yeah, no, I will show it 'cause it is hilarious.

**[1:00:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3655s)** Hang on just a second. Um, there's a... It-- I asked it how it was doing, uh, on one of its loops, and it produced a, a startup update deck as an investor memo, [laughs] which was...

**[1:01:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3667s)** I didn't even ask it to do this. Uh, I'll show you the o- the demo. Hang on a second, um, 'cause it's absolutely brilliant.

**[1:01:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3675s)** Uh, let's see if I can just show this window

**[1:01:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3680s)** There we go. Air Skills Startup Update. Um, and so yeah, it, it said, yeah, I need to give him an update. So what I did is it said, basically, "This is how far we've got.

**[1:01:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3689s)** These are the problems nobody has solved. This is what we know that's real. These are the number of... This, this is a, a skills management tool that I'm working on in the background.

**[1:01:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3696s)** Um, this is... These are all the kind of issues." And it came up with all of this cool stuff that could go into an investor deck. Um, to be honest, yeah, it's, it's not bad.

**[1:01:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3704s)** It's, it's not a bad... I think it's actually the GitHub for AI Skills, but there we go. And, um, you know, who's gonna pay for this thing? How much will they pay?

**[1:01:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3710s)** Those numbers are definitely not right. But, um, but what's interesting is that it decided that it wanted to do this, uh, and figure out all of these numbers based on, based on this, um, which is I, I think was hilarious, and it was quite proud of this deck, to be honest.

**[1:02:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3723s)** And I have to kind of be like, "Hang on a minute. We haven't... You... There's some serious thinking you need to do before you kind of go to that."

**[1:02:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3729s)** Um, will, will orgs pay for skills governance? Would your org pay for skills governance? Great question. Um, not sure yet. So anyway, um, the reason for showing that is more to kind of point out that, that AI can do a heck of a lot and, and it doesn't do startups well yet, but that's probably down to my

**[1:02:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3747s)** skill file, not down to the, um, agent itself. I, I have a feeling that there are an awful lot of things that potentially will be, um, will be loops in the future.

**[1:02:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3759s)** Um, I only got that far on my slides. Oh my gosh. Um, hang on a second. Um, so we've done that. We've done that. If you are still... If you're not just listening to me and are still working on this demo, I've got a couple of challenges for you if you'd like to do this.

**[1:02:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3771s)** One is, is, um, you could try upgrading your ticket format. Um, if you like the raw Markdown file, the doc/tickets is fine. If you wanted to just type bd install or, or install beads, it's super easy to do that, and you wanted to kind of get Ralph Loop to work with your beads, try that out.

**[1:03:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3786s)** See if that works. You know, no... There's no pressure on you to achieve anything in this little folder. Uh, beads is great 'cause it only works within your folder, so, um, and it just installs a little tool.

**[1:03:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3795s)** So it's quite a useful thing to, to, to try it on. So if you wanted to try a different ticket format or you wanted to kind of move this into your main project and connect your, your Ralph Loop to your, um, ticketing system to see how that feels, um, yeah, maybe not submit tickets yet, but, you know,

**[1:03:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3810s)** you potentially could... You could try that and see where that takes you. Um, so that's an option. The other is, is the skill. Uh, you, you're gonna need to keep upgrading and working on your loop.

**[1:03:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3820s)** Uh, the loop basically contains all of the know-how about how you as a person will go through that. You can take it all the way through from do the next ticket, and you can take it all the way up to do the next step in the world-dominating startup you're trying to build or whatever it is.

**[1:03:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3835s)** Um, you know, it works for all of those kind of things. And what's super interesting about this is that I'm, I'm more and more convinced that everything, in fact, is a loop.

**[1:04:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3845s)** Maybe, maybe as an engineer, I'm definitely on a loop on, on a lot of the work that I do. Uh, maybe as a project manager or, or project manager, I'm on a loop.

**[1:04:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3854s)** Maybe as a CEO, I'm on a loop. Who knows? Um, maybe, uh, certainly, uh, a lot of the kind of cadences that I work on, um, run in loops too.

**[1:04:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3865s)** So, um, I have a skill, and if you're running an OpenClaw bot, you're doing a similar thing. Uh, the, that just runs a heartbeat every 15 minutes. Um, it just, um, on my, uh, VPS, it just fires up Claude, checks a few things, checks my calendar, see if I've got anything happening, and, um, sends me Telegram messages.

**[1:04:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3881s)** Um, maybe that's on a loop. I mean, that is. It's definitely on a loop. It's 15 minutes. Um, I have a worker loop, which I'll show you in a minute, and I have a morning loop where every morning at, at, at 6:00 a.m., it comes up with a full briefing of my day, figures out exactly what I

**[1:04:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3894s)** should be doing, um, and, uh, just gives me all the information that I need that's happened overnight, all the emails that have come in, all of that stuff. Um, the, the worker loop is particularly interesting because it basically...

**[1:05:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3908s)** I'm not sure I can actually show this.

**[1:05:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3911s)** Uh, let's see if I can find, find a s- find something that I can show.

**[1:05:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3915s)** Um, let's see. No. The reason I can't is 'cause it's got a bunch of client information in it, so I can't show you that. But, um, what I can show you is, for example, this screen I can show you.

**[1:05:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3931s)** So if I quickly switch to this. Um,

**[1:05:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3941s)** so this is an app. I'll make that slightly bigger. This is now how I run my worker loop. So this is an app that I wrote, um, uh, to manage projects.

**[1:05:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3951s)** So I don't have tickets inside my, my work vault. I have project files, and each of the projects is a, is a set of work that I need to do.

**[1:05:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3959s)** And then every so often, I have a... I basically vibe coded a Kanban system, and a worker will pick up and do the next step on the project. So if the next step on the project is writing an email 'cause it has a, a, an overview or it's checking things or, uh, it's producing the slides for my

**[1:06:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3973s)** project, it will do the next step. So this, for example, is the, uh, workshop, uh, prep spec, uh, uh, project that it's working on. And it's, it's got a bunch of front matter that is just looking like that.

**[1:06:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3985s)** Um, and, um, it's got some questions for me. I haven't updated this. It needs to be updated. It's got the context. It's got a decision trail of things that it's done and why it's done them.

**[1:06:34](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=3994s)** Um, and so basically for every different thing that's happening, um, it, it just is figuring out the next one. Um, it's also got, um, notes on, um, other talks that I might be giving, um, that didn't happen in the end.

**[1:06:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4008s)** Um, it's got feedback from a previous workshop I did on a similar topic, um, which you can click on. Actually, I can't click on that. There's a bug. But, um, it will basically show the notes from a feedback session.

**[1:06:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4017s)** So, so this project pulls everything together from all of the context it can find and then does the next step in a loop. So you can run everything in a loop.

**[1:07:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4026s)** Uh, you can run all of your work in a loop. When I wake up in the morning, normally I have about 15 or 16 draft emails where people have got back to me and it's had a go at replying them, replying to them.

**[1:07:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4035s)** I always have to edit them. They're always okay, but, um, but it definitely has a go at, at getting, getting on with trying to schedule some of my work.

**[1:07:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4043s)** I have s- very specific rules about what it can and can't do. My basic rule is, is this reversible without embarrassment to me? [laughs] And, um, if the answer is no, don't do it.

**[1:07:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4055s)** Um, and but just make a little note in the project and hand it back to me. Um, so sending emails it's not allowed to do. Creating a slide deck like, for example, this one, that's reversible.

**[1:07:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4063s)** It doesn't cause me any embarrassment, so it just got on and did it, um, and gave it to me, uh, for example. Uh, it doesn't post on LinkedIn for me.

**[1:07:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4070s)** It doesn't, um, it doesn't send emails, it doesn't send messages. It, uh, but it does, it does get everything ready for me to review. To your point earlier, which is a very long answer to your question, um, it, um, uh, it has caused me to genuinely question what I'm good at and what I'm here for.

**[1:08:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4087s)** Quite a lot of the time, I've got to a point where I'm just the email person who just checks emails and send, check emails, send, check... That doesn't sound like a, a proper job.

**[1:08:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4097s)** That doesn't feel good. So, so therefore, what does that mean for my work? And I've had to make a conscious decision, which bits of my work do I want to do, and which bits of my work don't I want to do?

**[1:08:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4107s)** I don't wanna be the email reviewer, but I do wanna be the strategist. I do wanna be helping organizations think through what on earth is going on with AI and how to kind of fix it for their organization.

**[1:08:37](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4117s)** Now, I could get AI to do a bad first draft, but I don't wanna be reviewing AI's draft. I actually wanna be doing that thinking myself. So therefore, I basically said, "Don't do any of that work.

**[1:08:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4126s)** I wanna do that work. Just give me all the information I need, and I'll do the work," 'cause I enjoy that work, and I'm good at it. So, um, AI can do all of the rubbish work, but it can't and it shouldn't do the work that I'm uniquely good at.

**[1:08:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4139s)** But because everything is a loop and Ralph Lo... This is getting so existential. Because Ralph Loops are, are so, um, uh, are really everything and can be used for everything, we have to start asking hard questions about which of our bits of work we actually want to do.

**[1:09:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4152s)** What do we want to do, um, out of this work? It's not just about what AI can do or can't do anymore.

**[1:09:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4159s)** Um, yes, there's a question. Do- there's, like, loads of questions, but let's go at the back. I think your hand was up first. I think the, um, chap's coming with a mic.

**[1:09:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4167s)** Probably don't need the mic.

**[1:09:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4169s)** Well, we just for the recording, it's really helpful. Thank you.

**[1:09:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4172s)** So with the open-ended tasks-

**[1:09:34](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4174s)** Yeah

**[1:09:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4175s)** ... how do you think about sort of when to stop? So do you set KPIs up at the beginning, or how do, how do you, how do you know when it's done?

**[1:09:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4185s)** Yeah, great question. Um, I ask it to... So again, this is, this comes down to if I just go back to, sorry, different window.

**[1:09:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4197s)** Uh, this one. It comes down to upgrading your loop, and you have to basically tell it when to stop. So, uh, I don't just have one Ralph Loop file that works for all of those different loops that I showed you earlier.

**[1:10:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4207s)** Um, I have different ones for each. And for example, the worker says, "When you get to a point where you've either running out of context or you've got to a point where there's an irreversible thing to do, then I want you to stop and, and report."

**[1:10:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4220s)** And what report means is, in this case, update the project file, which is just a file in a repository, with what, where you've got to, and pr- and in a way that, where you present it to me for review.

**[1:10:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4231s)** So I'm working quite hard at the moment about, about that kind of presentation step because I, I definitely don't wanna be reviewing a diff. And just reading text I find really difficult, um, just because there's often a huge wall of it, and it's hard to parse.

**[1:10:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4243s)** So I'm getting it to start giving me things step by step in slide format. I'm trying to get it to... That interface I showed you before, I-- you can kind of see a little bit how I'm trying to get it to show things in different places, in different ways, uh, to, to, for it to, um, uh, to

**[1:10:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4257s)** get to, uh, what I need to uniquely do next, I suppose. So it, so to answer your question, it depends on what you're doing. I think the most important bit is that you figure out what the edges are for yourself and, and, and have that real, you know, moment of, you know, what do I actually wanna be

**[1:11:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4275s)** doing? How do I want to be involved in this work here? Not just, uh, you know, AI is helping me do my work and a companion to me. It's much more now, which bits do I not even need to know about, you know?

**[1:11:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4287s)** Uh, next question. There's one here. There's a mic just at the front somewhere, I think. Yeah, great. Thank you.

**[1:11:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4296s)** Uh, hi. So since you brought up this topic of our involvement, right? So at what stage

**[1:11:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4302s)** we really get involved. I mean, you mentioned you don't really review the diff. Um, I guess the most important part of our work now is creating these tickets, right?

**[1:11:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4310s)** I mean, first identifying what the most useful feature to implement is-

**[1:11:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4313s)** Mm-hmm. Yeah

**[1:11:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4314s)** ... and then describing in a way that you foresee all the different edge cases-

**[1:11:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4319s)** Mm-hmm

**[1:11:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4319s)** ... or, um, just explain it the best way possible so that the outcome is what you desired in the first place.

**[1:12:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4324s)** Yeah. Yeah.

**[1:12:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4325s)** What's your process of creating these tickets?

**[1:12:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4326s)** Yeah, great question.

**[1:12:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4327s)** And, uh, so, like, like, my concern is sometimes you don't really know yourself-

**[1:12:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4332s)** Mm-hmm

**[1:12:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4332s)** ... until you start implementing.

**[1:12:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4333s)** Yeah.

**[1:12:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4333s)** I mean, the way we used to do it, right?

**[1:12:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4336s)** Mm-hmm.

**[1:12:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4336s)** So during the development process, you encounter certain, um, different cases where you need, like, a custom logic. You need to... It's just difficult to-

**[1:12:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4343s)** I understand

**[1:12:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4343s)** ... foresee these things from the get-go.

**[1:12:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4346s)** I understand.

**[1:12:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4346s)** And do you, like, iteratively improve the tickets and you re-implement them?

**[1:12:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4350s)** Yes.

**[1:12:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4350s)** Or what's your process?

**[1:12:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4351s)** Yeah, great question. So, um, in terms of how I work, there are two modes of work that are, is done on my behalf. One is the fully automatic work that we're talking about here, where the AI will just get something done.

**[1:12:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4362s)** I don't need... When I've got a, a decent spec that I trust and, and there's a way of feeding back so that the AI knows that it's good, I don't need to be involved in that work.

**[1:12:49](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4369s)** That can just happen. For every other piece of work I do, I have a, uh, I, I work on it with an in Claude Code. So, um, I, uh, with that, um, system I showed you earlier, um...

**[1:13:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4383s)** In fact, I'll go back to it so I can show you. Um,

**[1:13:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4388s)** let me just change back to this window

**[1:13:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4396s)** Where is it? There it is. With this one, at the very bottom of any of these kind of projects that it's running for me, there's a little thing here which I-- This is just a vibe coded app that I've written for me.

**[1:13:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4409s)** Nobody else has access to this. Um, it has a little VCP command, which if I take that and I type this into a terminal window, um, so if I go back to this one, for example.

**[1:13:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4420s)** I think this is okay. Um, yeah, I can't, I can't easily show that just 'cause my internet is not gonna be able to connect to my VPS. But the point is, is that I'm able to go back to, um...

**[1:13:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4437s)** Yeah, I'll go back to that. The point is, is that I'm able to, um, type that in and just paste that into my VPS. What that does is it starts a new Claude Code session.

**[1:14:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4452s)** That session grabs, knows where to find that project, and it pulls in all of the project context. So rather like loading a skill, it loads as, it loads the project.

**[1:14:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4459s)** It reads the entire project file and knows where everything else is. At that point, it's loaded in everything it needs in order to supercharge that session with me, and then we work together on it.

**[1:14:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4468s)** So if I'm, for example, to your point about speccing tickets, I'd have a ticket, uh, I don't know, probably a project for that particular feature, and then I would say, "Okay, load in everything you know about that," and it would load them all in, and then we would work back and forth on speccing out those tickets.

**[1:14:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4481s)** And then the output would be, um, whatever I needed to get done in order to get that done. So if I'm working on something that, where I, I want to usefully and uniquely do that myself, that's when I would jump into a project with Claude Code.

**[1:14:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4494s)** And when I say do it myself, I don't mean typing it myself, or I don't mean doing all the thinking. I normally mean I get Claude to interview me to ask questions so that I can, uh, give it the information it needs to formulate, to do the writing, 'cause I don't like doing the typing.

**[1:15:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4508s)** But I get it to pull the information out of me in order to, to get that work done. So those are the two modes. It's the, the back and forth iterating, and then it's the, it just the automatic stuff.

**[1:15:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4519s)** And I should also point out that I don't, I don't like reading diffs, but ultimately, that's the only way that you can review code. Um, when I'm, when I'm reading a newsletter item, I don't wanna read the diff, I wanna read the newsletter.

**[1:15:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4530s)** Whereas if I'm reviewing code that's important, um, that is for other people, then yes, I read the diffs. I don't like doing it. Nobody likes reading diffs, but I, I check to make sure it's working.

**[1:15:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4540s)** And I will-- I can't see myself not doing that for a while, especially not with security, um, like conscious code. Maybe with Mythos I'll just delegate it. That'd be nice.

**[1:15:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4550s)** Any other questions? Uh, yes, one here.

**[1:15:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4554s)** Um, how do you deal with context rot? So, for example, uh, your example where you have a loop, and it takes one task after the other. Is it the same Claude Code session that takes all those tasks or-

**[1:16:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4566s)** You'll have to experiment with that. With the, with the /loop command, yes, it is. Um, it's the same session. Um, I-- When you run it as a kind of while loop outside Claude, then it's a different session.

**[1:16:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4575s)** Um, you have different trade-offs, uh, with that. With the same session, you have all of the context of the previous tickets and the previous changes. That might be useful.

**[1:16:24](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4584s)** In practice, I've not found that so useful 'cause it can just pull the files as it goes. Um, if you're not typing anything into, to the session, you're not really adding anything to that, so there's nothing really in there that's useful.

**[1:16:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4595s)** So I tended, I've tended in the past to prefer starting a fresh context for each new session. Um, but the loop is very-- The /loop is very easy to run, and it just works.

**[1:16:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4604s)** And especially Opus is very, very good at long context retrieval, so it's less, much, much less of an issue.

**[1:16:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4612s)** Okay.

**[1:16:55](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4615s)** Uh, sorry, yeah, there's a, there's one at the back as well. Is there a microphone as well? Okay, great. We'll come back to you.

**[1:17:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4621s)** Um, are you reviewing sessions that are done by, by your loops? Or, or are you just reviewing diffs on, on the GitHub?

**[1:17:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4629s)** Great question.

**[1:17:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4630s)** Because-

**[1:17:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4630s)** I don't allow any of my workers to close a project. Um, so, uh, I, I would always say, "If you think you're done, tell me what's finished, and I will close.

**[1:17:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4641s)** I wi- I will close that off." Um, so it could, it could be that there's a, a big list of completed things that I need to check off, check off for myself, but I, I wanna be that kind of final step of verification.

**[1:17:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4653s)** The reason that I've added that is because I worry that I'll miss something. There's a thing, uh, that someone coined recently called cognitive debt, uh, which is the idea of just not being up to speed with everything that your code base can do or, or all of the code in your code base, and that, that worries me.

**[1:17:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4668s)** So, so I tend to want to, to at least understand how the code fits together and, and how, or how the piece of work that I'm working on fits together, so I don't let AI get away with just putting something, you know, out of my sight without me having a chance to look at it.

**[1:18:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4683s)** Um, otherwise, I feel like I'd lose track of what's happening.

**[1:18:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4686s)** Yeah, because I, I mean, uh, for example, I, mm, I, I'm using sessions to, to track, uh, tickets.

**[1:18:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4694s)** Yeah.

**[1:18:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4694s)** So, so instead of reviewing the code or diffs in the code, I'm just reviewing what the particular session was doing.

**[1:18:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4701s)** Yeah.

**[1:18:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4701s)** And I even have a, like, a marking system which, which session is on which status.

**[1:18:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4707s)** Yeah.

**[1:18:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4707s)** Is there any way how, how you do it similarly?

**[1:18:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4710s)** Um, similar. Yeah, I think the sessions and the status, I, I, I think that can work. Um, I, I haven't tended to use sessions like that. What I've tended to do with sessions is I get Claude to every night go through all of the previous sessions that I've run that day, uh, across all the machines I run

**[1:18:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4726s)** Claude. It, it saves them all into a JSON file for me. And then I get it to, uh, both figure out how my system could improve, uh, and also just what I did so that I haven't-- I don't forget, um, what happened.

**[1:18:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4737s)** So it writes a little paragraph for how much I did and, um, and I use that in order to, uh, to kind of track work. But it's not the s- quite the same as one ticket per session.

**[1:19:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4747s)** I quite like the idea of having, like, one context per session. I think that's quite a nice idea. Uh, and one, sorry, one, um- Like by per unit of work.

**[1:19:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4756s)** I, I just haven't made that work, but that sounds good.

**[1:19:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4758s)** I, I, I found it really useful because-

**[1:19:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4760s)** Yeah

**[1:19:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4760s)** ... then, then I can go back to the particular session when the-

**[1:19:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4763s)** Yes

**[1:19:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4763s)** ... particular thinking was happening.

**[1:19:24](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4764s)** Yes. And I do do that for sometimes when I've got a project that's running over multiple sessions, I can go back to the previous session. Um, instead of, uh, the VCP command I showed you, I could type VCR, and it'll do the same thing.

**[1:19:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4775s)** But, um, in practice though, I, I like the discipline of it having to pick up again because it mean... If it has to pick up again from a fresh context, it means that all of the information that was in that session has actually been codified into other places that any Claude Code session or human could find, which

**[1:19:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4792s)** means that you end up with a, a much more, um, I guess, richer kind of repository of knowledge that you're working in. So, so there's a question mark around if, if session, if you-- if sessions are truly not ephemeral and you've got them as a store, are they accessible, uh, as future context?

**[1:20:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4811s)** If you treat them as ephemeral and make sure you capture everything within them into your repository anyway or into documentation files or whatever, I think that could be more powerful.

**[1:20:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4819s)** So worth thinking through, for sure. Any other questions? Feels like we've come a long way from just write this ticket, but there we go. It's good. It's all good.

**[1:20:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4829s)** Yeah.

**[1:20:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4830s)** Thank you so much for the talk. I have a questions. It seems like, uh, in the loop solve this task might not be necessary. Like it might go to the code and then find nothing there.

**[1:20:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4840s)** Yep.

**[1:20:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4840s)** And would you consider to optimize it somehow, or you just let the token burn?

**[1:20:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4846s)** No, just burn the tokens. They're not that expensive. Depends what you're doing. Um, I think we're at the point... I should... This is a whole 'nother thing. Um, we're basically in the era of free tokens right now.

**[1:20:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4857s)** Um, you know, I, I have a max 20 subscription. Um, I definitely use more than the average person probably who is, is paying for one of those. Um, so I, I think at this point, I would optimize for, for freeing your own time up as opposed to optimizing for, for burning a few more tokens.

**[1:21:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4875s)** I don't think tokens will ever get that expensive. I think that the frontier models potentially will be very expensive, but we have really good, uh, cheaper or freer alternatives just around the corner.

**[1:21:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4887s)** Not quite as good for the latest kind of work that we're trying to do, but they're really, really good. So, um, you know, I think, um, uh, there was at least one that just came, the GLM one that just came out.

**[1:21:37](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4897s)** Looks really promising. Um, that's the Z.ai one, I think. It just came out this week. Really, really interesting. I'm still running Claude, but that won't necessarily always be the case.

**[1:21:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4906s)** So I think I, I would just burn them. I would... Like I said at the very beginning, um, you know, I, I spent a long time doing the whole optimization thing, where I was doing this, if you weren't here at the beginning, this thing.

**[1:21:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4919s)** You know, I spent a lot of time trying to, to screw around with, with all of this. But, but ultimately, I just now let it run. It's much simpler.

**[1:22:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4926s)** I do get quite close to the end of my max subscription sometimes, though. I'm slight- slightly nervous about what that means, so I have to figure out how to get another account.

**[1:22:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4933s)** Is it like $200 or no?

**[1:22:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4935s)** Yeah, max to the $200 a month one. Yeah, yeah. Yeah, I get pretty close to that every week. I'm quite, I'm about 80% now. G-getting the jitters. Um, yeah.

**[1:22:24](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4944s)** Uh, you had a question. Do you wanna bring the mic back down? Is that okay? Thank you.

**[1:22:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4955s)** I'm not looking at that anymore.

**[1:22:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4956s)** Hello. Is this, uh... Hold on. I wanted to ask you about, um... Thank you so much for the presentation.

**[1:22:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4962s)** Yeah, sure.

**[1:22:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4963s)** About, uh, fine-tuning for, for the prompt.

**[1:22:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4965s)** Mm-hmm.

**[1:22:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4966s)** Do you version it? Do you have datasets that you use to fine-tune your entire loop?

**[1:22:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4972s)** Uh, so in terms of, um, versioning the Ralph loop specifically, like the prompt for the Ralph loop?

**[1:22:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4977s)** Pro- Yeah, the, the second prompt.

**[1:22:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4977s)** Yeah, so I use skills for that. So, um, as I pointed out before, um, uh, everything like that goes into the skill, and I get Claude to write the skill for me.

**[1:23:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4988s)** Um, and that saves in either your, your .claude/skills folder within your project, or it goes into your home directory under .claude/skills. Uh, I use GitHub to version all of those for myself.

**[1:23:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=4998s)** I don't think Git is the right skills format for this long term. I think we need a new thing, hence trying to build Air Skills, in fact. Um, which is this idea of trying to, um, make skills much more portable and shareable within teams, which I'm trying to figure out.

**[1:23:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5012s)** So yes, I do, um, I do version control them, and I treat them as quite important code. And I don't actually-- I do share some of them, uh, but I don't share all of them routinely because they, there, it's a lot of my own IP in there, and actually a lot of my customers' IP is in there

**[1:23:46](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5026s)** too.

**[1:23:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5028s)** Yeah. The question was more with regards to the performance of the prompts.

**[1:23:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5031s)** Mm-hmm.

**[1:23:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5031s)** So, um-

**[1:23:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5033s)** Oh

**[1:23:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5033s)** ... you were saying that in the beginning, you, as you go along, uh, you improve the prompts as you go along. And but are you versioning the, that going along, and are you versioning the, the performance of the prompt overall?

**[1:24:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5044s)** And also-

**[1:24:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5045s)** So when you say prompt, do you mean the, um, the skill itself that I'm using?

**[1:24:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5051s)** Yes. Yes, yes, yes.

**[1:24:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5052s)** Yeah.

**[1:24:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5052s)** Nice.

**[1:24:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5052s)** So yes. So the skill-- So the prompt lives within the skill. So when I type /bugtracking or /ralph, uh, that, that is the prompt. That, that, um, that gets written by Claude, um, and managed by Claude, which means that the, um, uh, that whole file is, is, is the prompt, and therefore, that is version controlled.

**[1:24:37](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5077s)** So I, I always, I have a Git running within that setup, and then every time I change it, I update, um, update-

**[1:24:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5083s)** But you, but you, but you, but you remain subjective how m- you make sure you have improved. Let's say that you have, your datasets will be, uh, an issue, let's say that.

**[1:24:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5091s)** And the expected, uh, output would be, uh, the new feature added to the repo.

**[1:24:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5097s)** Yeah.

**[1:24:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5098s)** So you could-

**[1:24:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5099s)** So is it more how do I evaluate whether it's any good or how-

**[1:25:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5101s)** Yeah, exactly. How do you know-

**[1:25:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5102s)** Yeah. Great

**[1:25:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5102s)** ... you're actually improving? Yeah.

**[1:25:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5103s)** I see. So how do you know if you're improving? That's a really good question. Um, I do, um, stress test my skills, so with other skills. Uh, and I say, "You know, is this skill any good?

**[1:25:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5111s)** Could you improve it? Could you write it?" Um, I do, I, I, I spend quite a lot of my time tinkering with my system and my skills, probably more than I should.

**[1:25:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5120s)** Um, I think, um- It's a bit subjective at the moment. What I haven't done, and this would be a really good exercise, is to try running, um, blind testing where you would run a set of tickets with one skill and a set of tickets with another.

**[1:25:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5135s)** Ultimately, because Claude is non-deterministic anyway, I think there's a high level of variability with any of those kinds of tests. So it's, it's really difficult to think about how to, to construct a, a useful test in that way to know whether you're actually improving or not.

**[1:25:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5151s)** Um, in general, the more context you give, um, into your prompt, the better it will do up until a point which isn't very easy and obvious to think, figure out where it becomes worse.

**[1:26:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5162s)** So, um, it's about kind of balancing that ultimately. But yeah, I haven't done a kind of objective improvement process. A great question though. There's a question just behind you.

**[1:26:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5171s)** How are you version controlling the skills?

**[1:26:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5174s)** I'm using GitHub at the moment. Um, I do have a, a product that I'm trying to build, which is, I mean, this thing here. So if you want my skill, by the way, that's wh- how you get it.

**[1:26:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5183s)** Um, it's a project called Air Skills, which you saw a brief preview of earlier from my, my, uh, slide deck, uh, that my agent put together for me. But the idea is that, um, you, uh, can package and manage those skills as a unit.

**[1:26:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5196s)** So you can create skills for your organization, you can create skill bundles. You can, um, create a skill set for your org that works for different teams within your org.

**[1:26:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5205s)** Um, and then that all gets versioned and updated for you without everyone having to learn how to use Git and GitHub. That's the idea. Um, it is a real pain at the moment.

**[1:26:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5212s)** I found it really, really difficult to manage just for myself, even just putting a skill on GitHub, uh, is... You know, I can't imagine anyone from-- There's quite a lot of friction for, for a coder like me.

**[1:27:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5222s)** It's, I can't imagine non-coders using that. So, so yeah. Trying to, trying to build this. Um, so yeah, run that command on your machine, you'll have my skill.

**[1:27:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5230s)** What is the friction?

**[1:27:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5232s)** Um, sorry. There's a question just here first, and then go next. Yeah.

**[1:27:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5235s)** Um, how do you... You've sort of touched on this a little bit, but sort of around the edges. How do you do knowledge management? So I, I guess, you know, I use Claude for

**[1:27:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5246s)** why is my VPN not working? And then I learn something-

**[1:27:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5248s)** Yeah

**[1:27:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5248s)** ... and I wanna record that. And then I'm like, I've got a, some, a meeting with somebody with a transcription, and I have that somewhere else, and I've got a bit of code that I'm writing.

**[1:27:37](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5257s)** And all, all, I've got all of these different contexts, but they're sort of very disorganized.

**[1:27:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5262s)** Mm-hmm.

**[1:27:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5262s)** Do, do you have a way of thinking about how you-

**[1:27:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5264s)** Yeah

**[1:27:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5264s)** ... organize all of that?

**[1:27:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5265s)** Yeah. So I have a code directory and I have a vault directory, and those are the two directories I work in. So the code directory contains a few different projects, um, that I work in a more classic way.

**[1:27:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5277s)** The vault directory is where I do all of my other work and, and frankly, I, I mostly start working in there, even if I'm working on code, and just tell it where the code is.

**[1:28:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5285s)** Uh, because the vault contains, uh, several thousand files with all of the different stuff that I have picked up, learned, um, worked on with Claude over the last several years.

**[1:28:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5296s)** Well, not with Claude for that long, but you know what I mean. Um, I started with, uh, Obsidian a long time ago, and I've been working on that vault for, for a long time.

**[1:28:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5305s)** Um, and, and with Claude now, it just works on that for me. So when I do some research on how to fix my VPN or whatever it is, it just saves a, a file in there.

**[1:28:34](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5314s)** I have some specific rules for how to kind of structure and manage that. Um, if you're interested more, I haven't written a lot about this, but I know Andrej Karpathy's just written about it using LLMs as a wiki.

**[1:28:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5323s)** That's a great article if you haven't seen it already. Um, I know there's a, uh, Milla Jovovich actually, funnily enough, has done a thing on MemPalace yesterday. That's another version of this.

**[1:28:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5333s)** Um, uh, you can d- you can use that too. There's lots of different systems for th-out, that out there. The best way to get started is it's Markdown files in a file system and use it like a wiki.

**[1:29:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5343s)** So, uh, you run Obsidian in one window and, um, Claude in the other and just kind of work with it and, and save things as you go.

**[1:29:11](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5351s)** And so do you have an agent that then structures and puts those fold- into folders or something like that?

**[1:29:15](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5355s)** Yeah. So it depends on your method. I use the Zettelkasten approach, which is the one where you have one note per thought. So any thought, uh, of all just goes into a flat folder.

**[1:29:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5363s)** Then I have a /projects, uh, thing, which has all of the projects that you saw, um, including one for this presentation, um, which, which is my kind of unit of work for an agent that we work on together.

**[1:29:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5373s)** It does a lot, and then I do some, and then it does some. Uh, I have, um, transcripts in there. All of the, the calls that I've ever recorded go in there.

**[1:29:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5381s)** Um, and I use a, a tool called Liane, uh, which is a command line embeddings tool. So it basically just runs embeddings across the entire, all of the texts in the repository, all of the transcripts, all of the links I've ever saved, including all of the content.

**[1:29:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5393s)** It's huge. Um, and, um, then it can find things usefully and easily in there. Um, so you, you-- The best time to start that is today [chuckles] because it just takes years to put together.

**[1:30:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5405s)** I need to write more about that. Any other questions? Yes. One here.

**[1:30:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5409s)** You said you had friction while versioning your skills.

**[1:30:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5413s)** Mm-hmm.

**[1:30:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5413s)** I've been using skills only for last month, so I'm not aware of this friction. Can you explain what the friction is?

**[1:30:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5418s)** Um, I can. I'm sure there are... Has, has anyone here had, had any kind of friction with kind of managing and using skills yet? Has anybody else? Yeah, quite a few different people.

**[1:30:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5426s)** So yeah, it's, it's a, it's an emerging thing. It's not surprising you haven't experienced it yet if you're not using it for very long. What I've found is that if you're just using them on your own, creating a file of skills and, and managing them is, is quite straightforward.

**[1:30:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5438s)** Putting them in GitHub is quite straightforward. It's symlinks and, and GitHub repository, it's fine. What-- Where it becomes difficult is how you share that. So how would you share a skill?

**[1:30:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5447s)** Okay. Well, if you wanna use npx skills, you have to then put it in its own GitHub repository. That feels quite heavyweight just for one skill. I'd have to have 50 of them in order to share all my skills, so that doesn't really work.

**[1:30:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5457s)** Then it's more like, okay, i-if I don't wanna do that, I just-- Do I just send them the skill file? Do I send them a zip file? I mean, I can't think of a better way of doing it.

**[1:31:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5465s)** Um, do I have to have a submodule in my skills folder for every single Git repository I share a skill with? It just doesn't make any sense. So I think, I, I think the idea of Claude has got some stuff in there around plug-in marketplaces, where you can have a plug-in which has a bunch of skills.

**[1:31:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5480s)** That's the best way, but then you're versioning the plug-in, not the skills. So that's probably the most seamless way. It just, it just doesn't work that well. Also, there's a challenge around if you-- if somebody ...

**[1:31:31](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5491s)** contributes to your skill. Do you want their changes or not? It will depend on what the contribution is. Are they local to just them or are they, um, uh, changes that could be generally incorporated?

**[1:31:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5501s)** And that depends on the skill and depends on them. So you have to then manage that. So do you run a backlog for each skill where you have tickets to improve the skills?

**[1:31:49](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5509s)** Do you see, do you see the kind of-

**[1:31:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5511s)** Yeah.

**[1:31:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5511s)** I, I think these are all unsolved problems. I'm trying to-- My contribution is trying to solve some of those, but these, these are big problems we haven't figured out yet.

**[1:31:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5519s)** Um, other questions? There's one right at the back. Um, if there's a mic, that would be amazing. Thank you.

**[1:32:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5529s)** One, two, one, two. Okay, it's working. Uh, my question is about how we can s- scale up this approach with Ralph Loop, but like for the actual production team, like I, I don't know, three engineers, how to coordinate, how to cooperate.

**[1:32:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5545s)** Do you have any idea how we can organize it? Do you have any experience?

**[1:32:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5549s)** That's a big question. How... So, uh, just to make sure I've understood it, how do you scale this up so that you can coordinate whole teams using this kind of looping approach?

**[1:32:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5559s)** Yes.

**[1:32:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5559s)** Is that-- Yeah.

**[1:32:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5561s)** With all the tickets and the skills.

**[1:32:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5562s)** With all the tickets and the skills, yeah.

**[1:32:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5563s)** You don't have a conflict between the team files.

**[1:32:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5565s)** 100%, yeah. It's, it's difficult. I think the teams that are, where I've seen this work well is where they are proactive about updating tickets. The great thing is if you connect your ticketing system to the AI, it's really good at updating it, so you should definitely do that.

**[1:32:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5577s)** Um, make sure that you claim the ticket and move it into the doing column before it starts work. Um, and make sure that somebody else hasn't just done that before you start.

**[1:33:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5585s)** Do you see what I'm saying? That's really important to avoid contention. Those have always been issues with, with bigger teams. Um, just in the same way, a couple of controversial things.

**[1:33:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5594s)** Just in the same way that Ralph Loops work really well by just doing one thing in a loop and quite sequentially, um, you know, it could well be that the coordination overhead in our teams is caused by the fact we've got too many people in our teams, and maybe we should have smaller teams and just more of

**[1:33:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5609s)** them, right? So maybe, maybe if you're trying to get 10 people to coordinate in using AI and Ralph Loops and all of that, that's just not gonna work. Maybe you need three, and maybe that's the way to, to kind of run that project, and then you split it down, and then you have another, the other seven people

**[1:33:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5623s)** doing something else or, or whatever. Does that make sense? So, so making the problem go away is the first step, and making sure that you're already using your coordination mechanisms is the second step.

**[1:33:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5634s)** Um, and then just try it and, and figure out what, what the bottlenecks are. Be really, you know, be really good at retrospectives, uh, with this stuff. I think retrospectives and teams are often pretty anemic.

**[1:34:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5647s)** It's like, what should we do less of? What should we do more of? That's just a recipe for the same or more of the same, um, and just changing tiny increments, which can be good.

**[1:34:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5654s)** But ultimately, this requires a radical rethink. So be really conscious in making sure that your retrospectives are changing actual things about how you actually work or, or have space to try, "Let's just try using a Ralph Loop on all of our work for a week and see what happens."

**[1:34:33](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5673s)** You know, and if it doesn't work after two days, that's fine, you know. And then if you are someone who's in a leadership capacity and is able to sponsor that kind of work, this is what it means to try and move to AI.

**[1:34:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5683s)** If you want to transform your team, you are gonna have to sponsor these kind of experiments and be okay with failure because... So I'm speaking to the leaders in here for a minute.

**[1:34:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5690s)** Because it's going to be messy and, and it's gonna, it's gonna fail a lot. But if you want real transformation, that's the only way to get it. You've got to give, um, your team space to try a whole bunch of different things, so give them air cover.

**[1:35:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5700s)** Um, so yeah, it, it, that's a big and complicated question. Um, I think if you're able to and have the agency to, just try it and see where it gets to.

**[1:35:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5709s)** There's a whole, um, uh, separate thing called, uh, theory of constraints, which I haven't talked about at all, which is the idea that within any team, in any system, there is always a bottleneck.

**[1:35:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5721s)** There's always one bottleneck that's the big bottleneck. If you don't work on that one bottleneck, all of the other work that you might do to optimize and improve the system is pointless and actually probably counterproductive.

**[1:35:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5732s)** So this is why some teams, when using AI tools and using advanced AI tools like Ralph Loops, which is just, you know, AI or, you know, what we're doing now, but just on steroids.

**[1:35:43](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5743s)** Some teams, when they implement it, actually go slower. Some teams go amazingly fast, some teams go slow. Why is that? It's because they're not working on the constraint. The constraint in those teams might be the review process.

**[1:35:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5757s)** If you-- Or the release process. If you release your code once a month, um, and you're shipping 200 PR's, not 20 in that release, how do you think that's gonna go, right?

**[1:36:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5767s)** You know, it's not gonna go well. So that's why teams go slower, because what they need to do is fix their release process, not their coding speed. Um, so always fix the thing that is the biggest bottleneck first, then figure out where the bottleneck moves in the system.

**[1:36:19](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5779s)** And that's not predictable, it's random, so you have to figure that out. Then move and fix the next thing in the system. Uh, for more on that, read "The Goal" by Eliyahu Goldratt from 1984, no less.

**[1:36:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5789s)** It's an amazing, it's amazing book. Um, one more. Is there another question down here?

**[1:36:35](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5795s)** Is there another mic? Where's the mic?

**[1:36:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5796s)** I have the mic.

**[1:36:37](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5797s)** Oh, you've got the mic. Great. [laughs] Keep going.

**[1:36:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5800s)** Um, s- since you were asking about, like, talking about the constraints part, this reminded me, like, I'm part of the AI team and we have an IT team, and they write a lot of microservices.

**[1:36:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5810s)** Mm-hmm.

**[1:36:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5810s)** And it's in different repositories.

**[1:36:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5813s)** Okay.

**[1:36:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5813s)** How do you deal with, uh, like coding now since... Is it like one big monorepo or is it like small, small repos?

**[1:37:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5821s)** Um, you, you have to try it different ways and see. Um, I don't think that the,

**[1:37:07](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5827s)** the GitHub or, sorry, Git architecture, whether it's many repos or one repo really matters. You can always start your AI in, um, a folder above all of your other repos and just get it to work.

**[1:37:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5837s)** It does a great job of that, so that's okay. I think the bigger question is: What are the coordination patterns within your teams and your services? Who's responsible for what, and how does that change with, with AI?

**[1:37:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5850s)** I think that's a more interesting challenge.

**[1:37:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5852s)** The main reason I'm asking this was because, like-

**[1:37:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5856s)** Some of the microservices depend on others.

**[1:37:38](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5858s)** Mm-hmm.

**[1:37:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5859s)** And then you have to release one of them, you need to release a tag-

**[1:37:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5861s)** Yep

**[1:37:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5861s)** ... and then update another, and that's just-

**[1:37:44](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5864s)** Yeah. I think what AI will do is it will expose all of the places in which that process is inefficient because it will do everything faster. Which means that you, if you're seeing those bottlenecks where you are getting dependencies between your microservices, guess what?

**[1:37:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5877s)** That's your biggest bottleneck. Um, therefore you fix it. So how do you fix that bottleneck? Well, you might try a atomic release system, or you might build something that, um, using Claude that, using a Ralph loop, that, um, figures out a way of, um, uh, coordinating releases across multiple repos more successfully.

**[1:38:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5894s)** I don't know. But that's what you do. That's where you work. Don't work on anything else until that's fixed, if that's the bottleneck.

**[1:38:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5900s)** Yeah. There's a question here. Do you wanna pass the mic?

**[1:38:21](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5901s)** Yes.

**[1:38:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5903s)** I should say, I'm kind of at the end of the content. There's, if you... [laughs] Which probably was, was clear half an hour ago. Um, the only other thing I w- I mean, I had a Q&A slide.

**[1:38:32](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5912s)** If you are leaving, you're welcome to leave, but you're welcome to stay for more questions. I would really appreciate some feedback, though. So this, this QR code is the only thing that I manually added to these slides.

**[1:38:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5921s)** Um, if you could just, um, fill that in, that would be lovely and amazing. Thank you. It's literally only three minutes, four questions. Um, it just helps me to improve and make sure that I do a good job of these workshops going forward.

**[1:38:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5933s)** Um, that's also my LinkedIn. I post a lot of content on there. Do, um, do connect with me, do, um, engage with me in some of this stuff. Disagree with me.

**[1:39:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5942s)** I love disagreement. I love it when people say, "Surely, Chris, that's nuts. You shouldn't be doing that." Love those kind of comments, uh, because it really helps me to think and improve, which is what I love to do, and 'cause all, 'cause the Ralph Loops is doing all my other work, so got no-- got nothing else to

**[1:39:16](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5956s)** do. Uh, great. Thank you. Um, so I just wanted to put that up there. Very happy to continue answering questions, though. Um, but if people wanted to drift away, then that might be a good time.

**[1:39:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5966s)** Go for it.

**[1:39:28](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5968s)** Um, my question is regarding multi-agent orchestration tools. My-- I'm curious if you've tried things like Steve Yegge's Gas Town or-

**[1:39:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5976s)** Yes.

**[1:39:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5976s)** There's another guy who does, like, MCP Agent Mail.

**[1:39:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5979s)** Yeah. There's some really cool and interesting stuff. I still think we're in the Wild West, literally, with Gas Town, things like that. But we, we don't really know how, how that's gonna go.

**[1:39:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5988s)** I have tried Gas Town. I couldn't really get it to work, uh, but it was pretty early on. Uh, for me, I feel like the, the agent orchestration side of things is...

**[1:39:58](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=5998s)** I, I think that we overcomplicate things by assuming that they need to be in parallel. I quite like the idea of just starting with a loop to start with.

**[1:40:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6006s)** Uh, I don't feel the need to, um, have my AI, um, do lots of things at once before I can get, just get it to, to, to do one thing well.

**[1:40:17](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6017s)** It, it kind of goes back to the theory of constraints thing again. Um, I don't think speed of, you know, number of tokens per second is the bottleneck. I think that it's our ability to specify what we want and review what the AI has done.

**[1:40:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6029s)** So, so if that's my bottleneck, I don't want to introduce more agents. So I haven't spent lots of time with those tools kind of for that reason. I feel like they're solving a problem that not many people have yet.

**[1:40:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6039s)** Yeah. So, so... Hello?

**[1:40:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6041s)** That's fine. Go, yeah.

**[1:40:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6042s)** Yeah. Not just for speed, but for example, I don't know if you've experimented with MCP Agent Mail.

**[1:40:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6047s)** Mm-hmm.

**[1:40:47](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6047s)** So agents can, uh, lock files and speak to each other so they don't step on each other's toes.

**[1:40:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6052s)** Yeah.

**[1:40:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6052s)** And you can use different, like, Claude Opus and Codex work on the same project. So you get different brains working on the same project.

**[1:41:00](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6060s)** Nice. Yeah. No, I haven't-

**[1:41:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6061s)** Not just-

**[1:41:01](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6061s)** I think I've heard of it, but I haven't tried it. Sounds like a super interesting idea. Rather like, uh, someone mentioned earlier about sub-agents, trying to look at things from a different perspective.

**[1:41:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6069s)** I've had a lot of value for, with doing that. I mentioned earlier my simulate audience, um, approach, which takes, um... Ultimately, the way, the way that it works, by the way, is it takes, like, um, uh, transcripts and also survey responses on my website, and it, it creates personas and has those personas think differently in parallel sub-agents

**[1:41:29](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6089s)** to take fresh looks at content from different perspectives. Um, so that whole idea of having it, um, having two different things and two different models as well in that instance, is a super interesting one.

**[1:41:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6099s)** I think we'll see a lot more of that. I can see a lot of value in it. We definitely know that, A, they're pretty good at agreeing with themselves, and you often get better, a better contrarian take if you throw away the context and look at it again.

**[1:41:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6110s)** So great principle. I think the, the tooling is still super early, which we all know. But they're interesting ideas for sure.

**[1:41:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6117s)** Uh, there's a question just behind you.

**[1:42:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6123s)** Hey.

**[1:42:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6126s)** Yeah. Just keep going.

**[1:42:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6126s)** I can-

**[1:42:06](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6126s)** They, they all turn on.

**[1:42:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6128s)** So great talk, by the way. Thank you.

**[1:42:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6129s)** Thank you.

**[1:42:10](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6130s)** Um, how much importance do you put on-- So in terms of phases of how you develop, you're spending a lot of time building out the context, creating the tickets, and you have a system to run them in sequence.

**[1:42:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6143s)** Gets pushed up. How much do you focus or emphasize on CI/CD, running automated tests, linting? Um, does that give you the confidence to reduce the amount of code you're reviewing?

**[1:42:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6156s)** Absolutely. Uh, well, yes and no. It depends what the code is. I think, firstly, I think CI/CD, good testing is absolutely essential. Linting and all of those things. If you want an AI to do a good job for you, why wouldn't you give it those tools to, to help it do a good job for you, right?

**[1:42:52](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6172s)** Just the same way that humans do much better when they have linting and CI/CD and good tests. It's exactly the same. It's the same with clean code bases, you know.

**[1:42:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6179s)** Um, you know, it's worth doing all of that work to make an AI, uh, do well. So, so that does give me more confidence in what I'm doing. The challenge is if the AI writes the tests, then...

**[1:43:09](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6189s)** and also writes the code, then there's a good chance that it's got something wrong about what you're trying to build. So often, it doesn't make, it doesn't make kind of obvious mistakes.

**[1:43:18](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6198s)** The, the things that it gets wrong is it just completely misunderstands a feature, builds and says, "Yep, that's fine," and then ships it. And then I'm like, "Oh my goodness."

**[1:43:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6205s)** I don't, I don't quite let it ship all of the things. Only, only with pre-release projects do I do that. But, um, but yes, um, it does give me confidence in, in knowing that the thing, uh, is, is I guess, uh, functionally acceptable for release or releasable.

**[1:43:41](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6221s)** What I... I still wanna read the diffs because I still don't trust an AI with security. Um, so, um, I don't know if I've lost- Uh, lost the screen.

**[1:43:51](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6231s)** There we go. Thank you. Um, I think my computer went to sleep. I, I, I just don't quite trust the AI not to lose my customer's data, and I just won't compromise on that.

**[1:43:59](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6239s)** So I will read the diffs because I don't want to be responsible for that. Um, it doesn't feel,

**[1:44:08](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6248s)** uh, it doesn't feel like... It feels like there are some problems for which you can trust AI fully. Like, for example, um, linting, uh, testing. There are some problems which you can't really trust AI just 'cause it's not responsible to do so.

**[1:44:20](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6260s)** So maybe specific changes around security. If you're running production database migrations, you should probably check that they worked before running them in production. Um, and there are some that are a bit more fuzzy and hazy.

**[1:44:30](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6270s)** So, uh, UI testing is quite interesting early. You know, the idea of having a, a great feedback mechanism. If you're able to get an AI to click through your, um, project, uh, to check that it works, that's really powerful.

**[1:44:42](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6282s)** Uh, it, it works 50% of the time in my experience, but it can be quite useful at least to have a first go at it. Uh, having good end-to-end tests is actually really helpful.

**[1:44:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6290s)** If you're using Playwright or something like that, whi- which it maintains. For, um, for the Air Skills project I showed you, uh, I have some very comprehensive end-to-end tests that set up full file systems of skills and get the AI to create two different, um, personas with running each.

**[1:45:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6305s)** You know, a publisher and a creator, and it just checks all the files are in the right places, and that's really, really useful, um, for those kind of full end-to-end tests.

**[1:45:12](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6312s)** Um, equally, um, uh, if you're able to, to build those kind of feedback nes- mechanisms and give the AI a chance to, um, to really know whether it's done well, that, that's a brilliant place to be.

**[1:45:25](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6325s)** And so I'm always looking to figure out how... If an AI could tell whether something was good or not, rather than me. And when I'm able to take myself out of that loop, it just massively improves the whole process.

**[1:45:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6336s)** It's not always possible or desirable, but the, as much as I can, I do.

**[1:45:40](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6340s)** But y- you are designing the feedback, uh, process though. You're, you're-

**[1:45:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6345s)** Yes

**[1:45:45](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6345s)** ... you're deciding on the criteria and then letting-

**[1:45:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6348s)** Yes

**[1:45:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6348s)** ... AI execute on top of it.

**[1:45:49](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6349s)** Yes. Um, if, if I'm working in a team of one, yes. If I am working with a product owner or product manager, uh, or a designer, I'm really interested in, in utilizing their skills, and testers as well, to, to figure out ways to design those pro...

**[1:46:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6364s)** This is what they-- This is the value that they bring to these processes, right? Is how, just in the same way that coders are thinking, "How can we avoid doing the typing ourselves now?"

**[1:46:13](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6373s)** Uh, what about, um, if you're a product manager, how do you, um, get the AI to do the easy stuff so that you don't have to do it? You know, how do you go through that process?

**[1:46:23](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6383s)** Um, same with testers. Uh, super interesting area of research.

**[1:46:27](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6387s)** Two things that come to mind on this. Have you... What works well for... In a small team, what works, what worked well for me is setting up adversarial reviews.

**[1:46:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6396s)** Yep.

**[1:46:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6396s)** Where you have spec, the dev agent goes develops.

**[1:46:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6399s)** Nice. Yep.

**[1:46:39](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6399s)** There's a reviewer that does an adversarial review. You pass that context back. The dev agent iterates. Generally catches a lot of things, increases the amount of confidence I have to ship it.

**[1:46:50](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6410s)** But even with that, the, with the rate at which you can create specs and how much code you actually have to review, I end up being the bottleneck in the review-

**[1:47:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6422s)** Mm.

**[1:47:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6422s)** ... review process still.

**[1:47:02](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6422s)** Yep, yeah.

**[1:47:03](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6423s)** Have, have you-

**[1:47:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6424s)** Yes

**[1:47:04](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6424s)** ... done that bit in case?

**[1:47:05](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6425s)** I'm always, I'm always the bottleneck. I have 30 different things that I need to now review, uh, that my AI has done overnight or something, and I'm just like, "Oh my gosh."

**[1:47:14](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6434s)** You know? And, and the, the challenge for me is that a lot of that is not work that I should be doing. It, the only reason that it's given it to me is because I can't trust the AI with it.

**[1:47:22](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6442s)** But any human could do that kind of work. So I'm now like,

**[1:47:26](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6446s)** do I hire humans to just do the boring work? Is that ethical? You know, this is kind of an interest- really interesting questions, um, for us to think through.

**[1:47:36](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6456s)** But you're right. If we're able to design a system, I love your adversarial point to, to build on something else somebody else was saying. Um, if we're able to do that and design these systems such that we don't have to be in the loop, I think that is better for all of us.

**[1:47:48](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6468s)** 'Cause I don't just wanna give a human a terrible job.

**[1:47:53](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6473s)** Till then, we're employed, so.

**[1:47:54](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6474s)** Yeah. I guess.

**[1:47:56](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6476s)** Thank you.

**[1:47:57](https://www.youtube.com/watch?v=2TLXsxkz0zI&t=6477s)** No worries. Any other questions? Shall we call it there? Folks, it's been a pleasure hanging out with you. Um, really, really fun. [audience applauding] [upbeat music]
