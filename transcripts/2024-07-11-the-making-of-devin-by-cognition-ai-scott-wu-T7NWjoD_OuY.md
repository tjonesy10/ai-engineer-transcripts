---
title: "The Making of Devin by Cognition AI: Scott Wu"
video_id: "T7NWjoD_OuY"
url: "https://www.youtube.com/watch?v=T7NWjoD_OuY"
upload_date: "2024-07-11"
date_precision: "exact"
duration: "20:04"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4623
---

# The Making of Devin by Cognition AI: Scott Wu

[Watch on YouTube](https://www.youtube.com/watch?v=T7NWjoD_OuY) · uploaded 2024-07-11 · 20:04 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/T7NWjoD_OuY-making-devin))

## Transcript

**[00:00](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=0s)** [upbeat music] I'm Scott from Cognition AI, and I'm gonna tell you guys a little bit about, um, you know, the, the, the early makings of Devin.

**[00:20](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=20s)** We're still super, super early on, and, and also a little bit about kind of the space as a whole and, and what's coming next. Um, and I thought it'd be nice to, to start with a demo first.

**[00:29](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=29s)** Um, uh, it sounds like some of you guys have, have already seen some of the videos, but I brought a nice custom one here for the World's Fair today.

**[00:35](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=35s)** Um, so I'll just show that quickly. And here, I basically said, "Hey, Devin..." This was this morning, by the way. This was a huge scramble. I, I said, "Hey, Devin, uh, I want you to build a mobile-friendly website to play the name game."

**[00:47](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=47s)** So I have a lot of trouble memorizing names and faces. I don't know about you guys. Um, but I basically just said, you know, "Here's a, here's a TSV file of a bunch of names and faces."

**[00:57](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=57s)** These are all the speakers, uh, here at the World's Fair this week. And I said, "Can you set up the game so that you show two different random faces and then show the names of one of them and have me guess which one is which," right?

**[01:08](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=68s)** And I gave kind of a few instructions on how the game should work.

**[01:12](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=72s)** And so Devin is a fully autonomous software engineer, and what that means is Devin has access to all the same tools that a human software engineer would have when it was building-- w-when, when they were building something like this.

**[01:23](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=83s)** And so the first thing that Devin's gonna do is Devin's gonna make a plan. Um, and you can see here, you know, kind of a basic plan coming out.

**[01:30](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=90s)** Um, one of the interesting things about this is the plan changes a lot over time, and so, you know, as you get new information or new feedback, you update your plan accordingly with that too.

**[01:40](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=100s)** After that, Devin's basically just running this the same way that a human would. And so if you can take a look, you know, Devin makes a new directory for the name game website, starts a new React app, you know, all, all the same primitives.

**[01:50](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=110s)** Um, works on building it out and building the code. You know, reads the TSV file to take a look, uh, at what's going on here. Um, and is just kinda generally working through it and jumping through.

**[02:00](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=120s)** Um, it comes out and deploys this first version after, after some minutes, and I'll just pull this up quickly. So that's what this looks like. Um, it's, it's close, but not quite there, right?

**[02:09](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=129s)** I mean, it shows the-- It's still showing the names, and I think maybe I didn't quite specify that exactly. Um, but, you know, you can click, uh, the name and it got that correct.

**[02:17](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=137s)** Um, and so I just went ahead and just gave it some more feen- feedback in plain English. And so I said, "Hey, you know, can you hide the two names until I click on the answer?

**[02:24](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=144s)** And also, can you properly restyle the Play Again button?" It's like, you know, somehow it's a, it's a little off on this page. Um, and I kept going, uh, and just, just kinda gave it more and more feedback over time.

**[02:34](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=154s)** And I also asked it, "Hey, can you add a streak counter as well? You know, can you, can you keep track of how many I got correct and, you know, reset to zero?"

**[02:41](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=161s)** Um, you know, a few of these other things. Um, and the website it ultimately deployed, uh, was this one right here. And so this is Justine, for example. Keeps track of my streak, and you can see it's kind of, uh, ramping it up.

**[02:53](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=173s)** And so, you know, if I were to, for example, um,

**[02:57](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=177s)** if I got this one wrong on purpose, then you would see the streak would reset to zero, you know, and it would go on. And so I actually played this game and, and learned the names of everyone, which was, which was super helpful, by the way. [laughs]

**[03:07](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=187s)** And, uh, you know, you guys can play it too. It's, uh, it's right here if you wanna try it out. This has all the speakers. I think it was something like a hundred and seventy speakers here at the, at the World's Fair, um, this week.

**[03:16](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=196s)** So, you know, this is kind of a cool example. Um, but, you know, I, I, I wanna highlight how different the world is if software engineering is just this easy, you know, if you can just explain exactly what you want in plain English, um, and, and get that out.

**[03:30](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=210s)** Um, and so, you know, this is obviously kind of a toy use case and it, it's, it's perhaps useful, but we use Devin all the time ourselves when we're building Devin, actually.

**[03:38](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=218s)** Um, and by the way, I, obviously, I, I didn't make this website myself. I just said, "Hey, can you g- build me this website with the QR code and whatever?"

**[03:45](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=225s)** Uh, and Devin built that too. But, um, you know, here, here's a, here's a quick example of Devin, uh, that we're using ourselves in production. And so, you know, if you take a quick look here, for example, there's this whole search bar and, um, there's all the sessions, and you can search across sessions, right?

**[04:00](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=240s)** Uh, Devin actually made that in the Devin repository. Um, you can see here Bryce is on our team, and Bryce was asking, "Hey, Devin, can you go into the Devin sessions list, create a search bar component?

**[04:09](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=249s)** Here's what I need you to do." Um, and so there's a few features about this in particular that are obviously, um, tuned for working in a production codebase. You can see here that Devin started from a snapshot, so th- we have a machine instance loaded where it's cloned from.

**[04:23](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=263s)** It has a playbook, so it knows, like, a lot of the details about our repositories. And then it's also just able to generally work within our Git environment. So you'll see it just make a PR and interact with all those same tools.

**[04:34](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=274s)** And so I'll just kinda go through this quickly. So yeah, Devin says, "Absolutely." You know, makes the first pull request. Bryce continues, and again, you're, you're just giving feedback in plain English, right?

**[04:42](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=282s)** And you say, "Hey, this is a great start. You know, now could you, could you add a magnifying glass, um, and make it idiomatic? You know, use Phosphor or luc- you know, it's up to you," right?

**[04:51](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=291s)** Uh, and Devin says, "Yeah, sure, I'll build that." Um, Bryce says, "Oh, by the way, no need to test, you know, I trust you." Um, mmm, and Devin says, "By the way, I'm dealing with a bit of an issue with the login process."

**[05:01](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=301s)** You know, it's just like you're working with, with another engineer, right? And Devin s- and Bryce says, uh, "Okay, bro." Uh, and you know, it kind of builds it all and gets the PR, and this PR was actually merged, and this is, you know, the search bar, right?

**[05:13](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=313s)** And similarly, you know, a lot of the API integrations that Devin has were built by Devin. You know, a lot of our own internal dashboards and metrics tracking within Devin were actually also built by Devin.

**[05:24](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=324s)** Um, and it's been kind of a, kind of a fun one to see, like, Devin building the company with the company as well. Um, so cool. Yeah. I, I wanna talk a little bit about, you know, our journey so far and, and about what's happening in the space as well.

**[05:36](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=336s)** And so, um, you know, we got started back in November, um, so it's been about seven months now. Um, it's kind of funny. We started in a hacker house in Burlingame, uh, and it was basically just a lot of us had already, like, lived together at that point.

**[05:49](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=349s)** You know, we'd all had our own journeys in AI, and we just knew that we wanted to build something together, and we obviously knew that we wanted to do something in code and build a coding agent.

**[05:57](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=357s)** Um, and then that hacker house in the [REDACTED:location]. After that, there was another hacker house in New York. Then there was another hacker house in the [REDACTED:location].

**[06:03](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=363s)** So we were actually-- we, we've been going back and forth between New York and the [REDACTED:location] for Basically the last seven months. I think at this point we are now gonna, like, settle in the [REDACTED:location], but it's been going back and forth and getting, like, a slightly bigger Airbnb each time because the team also gets a little

**[06:15](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=375s)** bit bigger. Um, but you know, why, why Devin in particular?

**[06:20](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=380s)** Um, and, you know, this is, this is a, um, particular question that I, that I'm really passionate about, which is, you know, language models have been pretty big. I, I think that's, that's fair to say.

**[06:30](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=390s)** Um, and you know, the first wave of generative AI is what I generally call these text completion products, right? And you know, that makes a lot of natural sense if you think about it, that obviously the interface of a language model is text completion, right?

**[06:42](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=402s)** You give it a prefix, and it completes the suffix from there. And so if you think about ChatGPT, if you think about a lot of these Q&A products, if you think about, you know, writing marketing copy or answering customer support or even GitHub Copilot and Cursor and, and products like that, you know, obviously very...

**[06:59](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=419s)** You know, a lot of these are really great products and, and, and very natural use case where you have the prefix so far and you're asking the models to complete what's next in the suffix, right?

**[07:06](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=426s)** And it does that for you, and that's a tool that's useful, right? And I think we're entering this new wave where, you know, we're going beyond that and actually introducing some amount of autonomous decision-making.

**[07:17](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=437s)** Um, and obviously, you know, that's typically referred to in our space as agents, right? And you know, there's, there's all sorts of new things that you unlock, right? There's a, there's a lot higher bar of consistency that you require, but there's new things that you unlock with that.

**[07:29](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=449s)** Um, and so it's, it's been an interesting one because it's, it's both a very deep core capabilities question of getting Devin to, to solve these, but also a pretty interesting product design problem because I think the, the UX of agents is, is something that's extremely new.

**[07:43](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=463s)** Um, and then why code in particular? You know, a few different things. Obviously, we're all coding nerds as well. You know, we're all engineers, and so the idea of teaching AI to code is, is, you know, one of the coolest things [chuckles] that we could think of.

**[07:55](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=475s)** But beyond that, I think there's a few particular reasons that code with agents works especially well. You know, one is that obviously there's so much more to being a software engineer than typing the code, right?

**[08:06](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=486s)** A, a lot of the work that you're gonna do is, you know, you're gonna be looking into a bug, you're gonna be looking at the different files of the codebase.

**[08:13](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=493s)** Maybe you're gonna be running this or that command. Maybe you're gonna be pulling up documentation. Maybe you're gonna run the front end yourself to, to reproduce the bug. You know, you look at this thing, you make it-- make this edit, you try it again.

**[08:23](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=503s)** Um, all, all of this work here obviously is... You know, that's what software engineering is, right? More so than just, uh, than just typing the code in the file, um, which leads very naturally to an agentic workflow.

**[08:34](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=514s)** You know, another part which I think is closely related is the ability to iterate with code feedback. Um, and so what I mean by that is, you know, if you were given an entire production codebase and you were told, "Hey, this has this one bug.

**[08:46](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=526s)** I need you to fix it. Here's the bug." Um, you know, and, and it's-- let's say it's, like, thousands of files and, you know, hundreds of thousands of lines of code.

**[08:55](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=535s)** I mean, it'd be pretty tough, honestly, for most humans. It's also gonna be quite tough for AIs as well. And obviously, the way that we do this in practice is, you know, you, you, you go and add print statements.

**[09:06](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=546s)** You pull up the logs. You check the monitoring. You know, you, you jump back and forth between different files. You try and diagnose it, right? Each of these things that you're doing, you know, you're, you're making a decision, and then you're running actual code to find out what happened.

**[09:18](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=558s)** And from that, you're, you're able to iterate, and it just gives you a much cleaner path to solve the problem in front of you. Um, and similarly, you know, that, that kind of lends very well to agents.

**[09:26](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=566s)** And the last thing I just wanna mention is, you know, how fast model agentic capabilities are improving. Um, and so, you know, two years ago, like, even something as simple as, as this name game demo, I think would've been almost unthinkable.

**[09:39](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=579s)** Um, and you know, you think about where things are going and where things are gonna be two years from now, I, I think there's a lot of, you know, the data, the, the, the right training and so on that's, that's really, really rapidly improving in the space.

**[09:53](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=593s)** Um, and then, you know, again, beyond the capabilities problem, there's actually a really deep UX problem as well. Uh, and at a high level, you know, I think what's kinda happening here is when we're building agents, and I think all of us in the space are quite new to agents, you know, the immediate first things I think

**[10:08](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=608s)** to map to are, you know, how we use software today and also how we talk with other humans, right? And so, you know, I mean, even a lot of the features in Devin are essentially looking over your own intern's shoulder.

**[10:19](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=619s)** You know, you can see their computer, and you can see what commands they're running and things like that. The thing is, I think an agent is actually pretty different from both.

**[10:26](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=626s)** You know, there's a lot of nuances and details of parallel work, information gathering, how it manages context, um, et cetera, et cetera, that are super, super different. And it's actually a quite deep problem from a product perspective as well.

**[10:39](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=639s)** And just to give you guys a bit of a sense of that, like, here's just a kind of, uh, a short list of some of the features that we've built into the product.

**[10:46](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=646s)** And so, you know, obviously there's Devin being able to use the shell, you know, edit code, browse the web, but there's all these other things, right? You know, being able to fork and roll back sessions.

**[10:55](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=655s)** You know, being able to handle integrations with Slack and GitHub. Being able to handle playbooks, to, to store machine snapshots, to keep track of secrets. You know, to be able to work with the right tools for verification.

**[11:05](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=665s)** You know, all of this is part of the actual product iteration, right? Which is, you know, on its own, I think already an incredibly, incredibly dense problem. And I think honestly, we're gonna see actually a lot more iteration with that over time, and I just wanted to show kind of, uh, a new feature which we just recently

**[11:21](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=681s)** shipped, which is the ability to use Devin's machine. Um, which is kind of-- a-again, it's, it's the kind of thing that's not always, uh... There, there's not necessarily a, a very close parallel in, uh, you know, in, in the software that we have today, right?

**[11:35](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=695s)** But the ability to just have a VS Code Live Share in Devin's machine and, you know, if you wanna collaborate with Devin and say, "Hey. Oh, there's this, these couple lines," like, you know, "You should make this edit.

**[11:44](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=704s)** I went ahead and did that edit for you," and you can just talk with Devin and do that, right? Um, so there's a lot more room to go and a lot to iterate on in the space.

**[11:52](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=712s)** Um- One of the thing, uh, of the things I wanted to mention too is just how much, you know, we've seen it changing our own workflow. Um, so you, you guys saw like a simple example of Devin building the search bar, but, you know, we actually handle tasks in a much more async way now.

**[12:05](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=725s)** Uh, one of the cool kind of features of Devin, I'd say, is, you know, if as an engineer you're, you're working on, let's say, four different tasks today, you know, you just give one to Devin number one, you give the second one to Devin number two, the third one to Devin number three.

**[12:17](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=737s)** You have four Devins that are all running in parallel, and it's kind of turning every engineer into an engineering manager is almost how I describe it. You know, I think the Devins are very, like, enthusiastic interns [laughs] is how...

**[12:28](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=748s)** What I'd say. I mean, they, they try very hard. You know, they're, they're... Obviously, they don't know everything. They get little things wrong. They ask a lot of questions, but, you know, you're kind of working with each of them and, and having them iterate.

**[12:37](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=757s)** And so here's just kind of a fun example. I mean, this is literally from, from earlier today. But, you know, we were talking about some particular feature and about what we wanted to build.

**[12:46](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=766s)** In this case, it was a pretty simple thing of changing the color, but it's just as simple as just saying in Slack, in the conversation, "Hey, [REDACTED:username], can you just change this thing?"

**[12:53](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=773s)** And then Devin goes and makes a PR, and then you hit merge, you know? And so, um, you know, we've had a lot of occasions where we're, you know, in the gym or in the car or something, and now you can actually write code 'cause, you know, you can tell Devin exactly what you want Devin to do.

**[13:05](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=785s)** Um, you just don't have your whole computer with you and can't type everything, but, you know, being able to just kind of describe what you want to Devin and then being able to review the code afterward, um, actually works really well.

**[13:16](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=796s)** So what's next? Um, you know, I, I, I think this is a really important question. Uh, and [laughs] obviously, I think the technology's extremely early today. Um, but, you know, where do these things go in a few years?

**[13:26](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=806s)** And also, what happens with software engineering? I think there's, there's been a lot of uncertainty about that question. And, you know, as we're using Devin more and more, I think one of the big things that we see actually is, this is kind of obvious perhaps, but Devin is not the one that decides what to do or what

**[13:42](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=822s)** to build, you know? And there's this core part of software engineering, the way I describe it is like software engineers everywhere, you know, are, are doing really two jobs at once, right?

**[13:50](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=830s)** And the first job is basically problem-solving with code. You know, you, you're, you're given a problem, and you're breaking down exactly what is the solution you're gonna build. You know, what is the architecture that you're gonna use?

**[14:01](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=841s)** What are all the flows and the details and the edge cases that might come up? And kind of architecting your exact solution. And then the second part is once you have that, you know, you're dealing with debugging or implementing different functions or writing unit tests or all of the other things that kind of go into this implementation

**[14:18](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=858s)** of something that you know you want to do, right? And, you know, I think right now the average software engineer is probably spending like 10 or 20% of the time on that first thinking part, and they're spending 80 or 90% of the time on that implementation part.

**[14:30](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=870s)** And, you know, what we really see is

**[14:33](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=873s)** Devin actually just frees you up to do more of the first part, you know? And I, I think the future of Devin, again, it's very, very early, but I think as Devin gets better, we're gonna see more of that, where Devin just frees up the implementation for you, where you don't have to go figure out how to

**[14:45](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=885s)** set up Kubernetes. You know, you don't have to go, like, debug all these, like, APIs that are broken. You know, you don't have to go, like, deal with version changes or migrations or all of these other things that, you know, take up a lot of time in software engineering, right?

**[14:57](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=897s)** But you actually are spending all your time on figuring out how to solve the problems in front of you. You know, it's, it's a little more like, um, a mix between, you know, a technical architect and a product manager almost, right?

**[15:07](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=907s)** And so, you know, I, I think software engineering, the job that we call software engineering, is gonna change. But I think practically, like, there's actually gonna be way more software engineers than ever, you know?

**[15:17](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=917s)** And, and I, I think there's a lot of precedent for that too, you know. Programming back then, you know, used to mean punch cards, and then after that, it used to mean assembly.

**[15:26](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=926s)** And, you know, and then after that, it used to mean C, right? And, you know, as these things have gone on, I mean, most people aren't using punch cards anymore.

**[15:33](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=933s)** But there's actually way more programmers than before, right? And, and I think one of the things that's, um, easy to underestimate is just how much more code there is to write.

**[15:42](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=942s)** Um, and you know, it's, it's, it's funny to think about, I think, because obviously we all love software here in this room. I would say I think software has been the number one driver of progress in the world in the last 40 or 50 years.

**[15:52](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=952s)** And yet despite that, I think, you know, our demand for software to be built is actually probably a lot more than 10X what we're currently getting. Um, and so, you know, I, I think what happens is we, we get to open up the power of software engineering to a lot more people, and every single software engineer gets

**[16:08](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=968s)** to be 5 or 10X more effective. But we actually do a lot more software engineering. Um, cool. Yeah, so, so that's all I had. Uh, but yeah, we'd love to open the floor if there's any questions. [audience applauds]

**[16:25](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=985s)** Yeah, right here in the front.

**[16:27](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=987s)** Oh, I'll shout out. Okay. Yeah. Well, thanks again. This is great. Uh, blew my mind, like, eight times. [laughs] So, um, how do we get access? Like, to me now [laughs]

**[16:36](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=996s)** Great question. Great question. So [laughs] so we've been ramping up access. Um, every, every week we've been letting on more and more people. We've also been sizing up with our enterprise customers.

**[16:45](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1005s)** We have a lot of wait lists to get through [laughs], so we're, we're, we're doing it as fast as we can. Um, but, but we, we'd love to get you guys access as soon as possible.

**[16:52](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1012s)** Thank you.

**[16:53](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1013s)** Yeah. Yeah. Um, all the way in the back over there. Yeah, in the red.

**[16:59](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1019s)** Hey. Uh, so I'm just wondering how much... Like, does Devin have access for running the code whilst in the back end? Like, how are you doing that analysis for correctness for the code in, like, the generation stage?

**[17:09](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1029s)** Yeah, exactly. So in our code base, for example, Devin has all the setup that it needs. It has a machine that's basically instantiated where it can run the dev environment, it can run the server, it can run the front end.

**[17:18](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1038s)** And so if it's... If you're asking it, "Hey, I need you to debug this particular thing," it'll just pull it up itself and then, you know, reproduce it, and then it'll debug it and try it again.

**[17:26](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1046s)** Yeah.

**[17:26](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1046s)** Cool. So it's, like, fully executable.

**[17:28](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1048s)** Exactly. Yeah. Yeah. Yeah. Any other questions? Right here.

**[17:34](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1054s)** So with all the simpler tasks potentially being solved by Devin software, how do we not forget about all the juniors, interns that don't know how to code yet? [laughs]

**[17:48](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1068s)** Yeah.

**[17:49](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1069s)** It would be good for you to repeat the question.

**[17:51](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1071s)** Oh, of course. Yeah. So, sorry. So, so someone asked, um, you know, with all of these simpler tasks getting solved, um, what happens to, you know, all the junior engineers or the interns who, who obviously need to learn how to code?

**[18:02](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1082s)** You know, I, I, I think- What happens honestly is I think that demand is going to just keep rising with supply, and I think the training process is gonna change a little bit.

**[18:11](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1091s)** But, you know, I think a lot of these core fundamentals of, you know, if you think of someone as when you say someone's a really great engineer, typically it do- you don't mean that they type really fast, although maybe they do that too, right?

**[18:21](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1101s)** You typically mean that they, they have a really great understanding of problems. You know, they know all the different architectures. They never miss an edge case, stuff like that, right?

**[18:28](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1108s)** And so those are the fundamentals that I think are always gonna matter, and I think, um, basically I think interns or junior engineers are going to get more exposed to getting to use those fundamentals earlier and earlier.

**[18:42](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1122s)** Yeah. What do you think are the biggest open technical challenges you have to realize this vision of a future SWE? Yeah. Okay. So someone asked what are, what are the, the biggest challenges to realizing the vision of a future SWE?

**[18:54](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1134s)** You know, there's a lot. [laughs] Um, I mean, it's, it's basically everything as you can ima- I mean, there's speed, there's consistency, there's access, there's integrations, there's the right product UX.

**[19:07](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1147s)** Um, you know, and I think all of these things ... W- one of the cool things I think is just how much of a rising tide there is everywhere.

**[19:13](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1153s)** And so, you know, o- obviously we're, we're gonna do our best work on it, but, you know, every, every new hardware release is, is amazing for it. You know, e- every, every new foundation model that comes out is amazing, you know, every new piece of agentic research.

**[19:25](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1165s)** And I think this is the kind of thing where, um, I think there will be a lot of different optimizations that come in different parts of the stack that make this agentic flow better and better and better.

**[19:35](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1175s)** Um, but, uh, yeah, it, it won't just be one small thing. But I, I think it'll be, it'll be pretty fast.

**[19:41](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1181s)** And that's all the time we had, so thank you so much.

**[19:44](https://www.youtube.com/watch?v=T7NWjoD_OuY&t=1184s)** Thank you guys so much. [outro music]
