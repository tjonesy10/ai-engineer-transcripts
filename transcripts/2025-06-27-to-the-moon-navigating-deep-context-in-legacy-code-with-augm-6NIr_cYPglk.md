---
title: "To the moon! Navigating deep context in legacy code with Augment Agent — Forrest Brazeal, Matt Ball"
video_id: "6NIr_cYPglk"
url: "https://www.youtube.com/watch?v=6NIr_cYPglk"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "15:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3320
---

# To the moon! Navigating deep context in legacy code with Augment Agent — Forrest Brazeal, Matt Ball

[Watch on YouTube](https://www.youtube.com/watch?v=6NIr_cYPglk) · uploaded 2025-06-27 · 15:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/6NIr_cYPglk-moon-navigating-deep-context-in-legacy-code))

## Transcript

**[00:00](https://www.youtube.com/watch?v=6NIr_cYPglk&t=0s)** [upbeat music] Welcome, everyone.

**[00:16](https://www.youtube.com/watch?v=6NIr_cYPglk&t=16s)** Thank you so much for coming. My name is Forrest, this is Matt, uh, and we're gonna be talking to you today about Augment Agent and specifically legacy code, how we get the most out of gnarly legacy code bases using an AI agent.

**[00:30](https://www.youtube.com/watch?v=6NIr_cYPglk&t=30s)** Uh, so I do not work for Augment Code. Um, I am a friend and partner of Augment Code, uh, so I helped to put this talk together. Matt is from Augment Code, so he's gonna be your best person to come to with your most detailed technical questions after the session.

**[00:42](https://www.youtube.com/watch?v=6NIr_cYPglk&t=42s)** Matt, anything you wanna, uh, say about yourself?

**[00:45](https://www.youtube.com/watch?v=6NIr_cYPglk&t=45s)** Yeah. Uh, I was once a software engineer and then got into the developer tool space. Um, I was at Postman for a number of years and then got really excited by the, the AI boom.

**[00:55](https://www.youtube.com/watch?v=6NIr_cYPglk&t=55s)** So I've been at Augment for the last two years or so. Um, I'm a solutions architect.

**[01:00](https://www.youtube.com/watch?v=6NIr_cYPglk&t=60s)** Fantastic. All right, so just a quick roadmap of where we're going. We're gonna talk a little bit about Augment Agent. Uh-oh. Do we not have, um...

**[01:08](https://www.youtube.com/watch?v=6NIr_cYPglk&t=68s)** I see someone pointing. We good now? Okay, fantastic. So we've got, uh, Augment Agent. We're gonna talk a little bit about the Apollo 11 guidance computer, and then we're gonna show you some really interesting things you can do with that code base, uh, and Augment Agent.

**[01:21](https://www.youtube.com/watch?v=6NIr_cYPglk&t=81s)** So Augment is the, uh, it's the product we're gonna be using today. Um, you do not need your laptop out to follow along with this session. We will do it all in front of your eyes.

**[01:29](https://www.youtube.com/watch?v=6NIr_cYPglk&t=89s)** But if you want, you can sign up. There's a free trial at augmentcode.com, and, uh, Matt will tell you a little bit about the most important features of Augment Code.

**[01:37](https://www.youtube.com/watch?v=6NIr_cYPglk&t=97s)** Yeah. Uh, number one is our context engine. So we really identified early on that in order to get high-quality outputs from any of the models, they require high-quality input.

**[01:49](https://www.youtube.com/watch?v=6NIr_cYPglk&t=109s)** Uh, doing that for, for code bases is not necessarily straightforward. It's not just like text. Um, so, uh, this is something that we've seen in the, in the market.

**[02:00](https://www.youtube.com/watch?v=6NIr_cYPglk&t=120s)** Uh, a lot of folks think that there's a, a way to do this. We spent two years building a proprietary system that can lift the right knowledge from a code base and pass it over to the models, and we think that results in higher quality outputs and more accurate understanding.

**[02:14](https://www.youtube.com/watch?v=6NIr_cYPglk&t=134s)** Uh, we're a plugin to existing IDEs. We see in a lot of enterprise that if you've got a ten-year-old Java code base, you're using IntelliJ, you don't wanna have to switch.

**[02:23](https://www.youtube.com/watch?v=6NIr_cYPglk&t=143s)** Um, and then from day zero, because we were targeting enterprise, we've focused a lot of security capabilities. So we have things that are unique to us versus any other vendor, like customer-managed encryption keys.

**[02:34](https://www.youtube.com/watch?v=6NIr_cYPglk&t=154s)** We have ISO 42001, which is a new AI ISO standard. Uh, so we really wanted to, to laser in on providing security over what is very important, uh, a very important asset in your code base.

**[02:49](https://www.youtube.com/watch?v=6NIr_cYPglk&t=169s)** Awesome. And then we've got a couple of tools we'll be referring to today, mainly the chat and agent modes of Augment Code, and when would you use each of those, Matt?

**[02:56](https://www.youtube.com/watch?v=6NIr_cYPglk&t=176s)** Yeah. Chat is great for kind of simple back-and-forth question and answer, uh, or when you want to leverage a little bit more control over the, the models and you just want to go one turn at a time.

**[03:07](https://www.youtube.com/watch?v=6NIr_cYPglk&t=187s)** Uh, obviously we see that agents can integrate into other tools, are much more capable of larger, more complex tasks. Um, and then remote agents are great when you actually wanna close the lid on your machine and allow them to continue, continue to run in the background and in parallel.

**[03:22](https://www.youtube.com/watch?v=6NIr_cYPglk&t=202s)** Yes. We did a workshop on Tuesday that involved a contest component, and I had someone come up to me afterwards, afterwards saying, "I don't understand how the winners were so fast at submitting their solutions," 'cause we had eight or nine problems we were doing.

**[03:33](https://www.youtube.com/watch?v=6NIr_cYPglk&t=213s)** Oh, okay.

**[03:34](https://www.youtube.com/watch?v=6NIr_cYPglk&t=214s)** And it's possible some of them were using a remote agent to do some of those tasks in parallel, so it can come in handy for that as well. All right.

**[03:40](https://www.youtube.com/watch?v=6NIr_cYPglk&t=220s)** So we're gonna be talking today about the Apollo 11, uh, mission in 1969. I think most of us are familiar with this, the first time humans landed on the Moon.

**[03:48](https://www.youtube.com/watch?v=6NIr_cYPglk&t=228s)** There were three astronauts in that capsule, Neil Armstrong, Buzz Aldrin, and Michael Collins. But sometimes people say there was a fourth astronaut on the Apollo 11 mission. Does anyone know what that astronaut was?

**[03:59](https://www.youtube.com/watch?v=6NIr_cYPglk&t=239s)** Computer.

**[04:00](https://www.youtube.com/watch?v=6NIr_cYPglk&t=240s)** Yeah, the, uh, the Apollo Guidance Computer, or the AGC. Uh, and the main things to know about the AGC, so this was used to land the lunar module. If you've ever seen that picture of Margaret Hamilton with, like, that giant stack of papers, uh, with the code on it, that was the source code for the Apollo Guidance

**[04:14](https://www.youtube.com/watch?v=6NIr_cYPglk&t=254s)** Computer. It was one giant monolithic source file developed over a period of several years at MIT in the 1960s. It was written in Assembly language. Who here has written Assembly at some point in their lives?

**[04:25](https://www.youtube.com/watch?v=6NIr_cYPglk&t=265s)** Who... Put your hand down if it was in college.

**[04:28](https://www.youtube.com/watch?v=6NIr_cYPglk&t=268s)** Me.

**[04:28](https://www.youtube.com/watch?v=6NIr_cYPglk&t=268s)** All right. So keep your hand up if it was in production in some capa-- Yeah, exactly. That's what I thought. Uh, so not a lot of us are gonna be able to look at Assembly code and be able to tell you confidently what it does on first glance.

**[04:38](https://www.youtube.com/watch?v=6NIr_cYPglk&t=278s)** I certainly can't. I haven't written much Assembly since I was in Computer Systems 201. All right. So in some ways, this is the ultimate legacy code base. It is on GitHub.

**[04:47](https://www.youtube.com/watch?v=6NIr_cYPglk&t=287s)** You can check it out yourself if you want. It's easy to find. We're gonna try to navigate it well enough to see if we can understand it and land the lunar module ourselves, and Augment Agent is going to help us do that.

**[04:57](https://www.youtube.com/watch?v=6NIr_cYPglk&t=297s)** So the first thing you wanna do anytime you pop open a large legacy code base is you wanna see if you can get your head around it, right? Someone put a lot of their time and mental energy into putting this code base together, and you've got to catch up with them.

**[05:08](https://www.youtube.com/watch?v=6NIr_cYPglk&t=308s)** That historically has been a long process. It's been a fraught process. It's been an imprecise process. And AI agents such as Augment Code can help a lot with that.

**[05:16](https://www.youtube.com/watch?v=6NIr_cYPglk&t=316s)** So let's look at, uh, a specific example, and I'm choosing the 1201 and 1202 program alarms. If you're an Apollo 11 history buff, you know about these because during the final descent onto the surface of the Moon, the astronauts called to Houston and said, "Hey, we're getting this alarm.

**[05:31](https://www.youtube.com/watch?v=6NIr_cYPglk&t=331s)** It's a 1202." Uh, the, uh, "Give us a reading on the 1202 program alarm." This alarm went off five times, uh, as the lunar module, the Eagle, was making its descent onto the lunar surface, and there was a question for a moment about whether the landing would need to be aborted.

**[05:45](https://www.youtube.com/watch?v=6NIr_cYPglk&t=345s)** And finally Houston said, "No, you're okay. You can continue." So our question is, could we determine that for ourselves, right? If you were given the Apollo Guidance Computer source code, would you be as confident as Houston was to say, "No, this is not a problem that's going to affect the success or stability of the mission"?

**[06:00](https://www.youtube.com/watch?v=6NIr_cYPglk&t=360s)** So the way I would do this is I'm gonna pop open... I've got VS Code up here, and I've got, uh, a slightly modified version of the Apollo 11 code base.

**[06:08](https://www.youtube.com/watch?v=6NIr_cYPglk&t=368s)** Just to orient you, it looks like this. All right, this is, uh, this is their version of Assembly code. It's truly just a bunch of two-word commands saying, "Move this piece of data into this register somewhere."

**[06:18](https://www.youtube.com/watch?v=6NIr_cYPglk&t=378s)** So it's, it's not fantastically readable. Uh, and even if you did a, like, a grep and looked for 1201 or 1202, it's not gonna tell you what the value of those alarms actually is.

**[06:28](https://www.youtube.com/watch?v=6NIr_cYPglk&t=388s)** So I can go to Augment Chat, and I can say, um, [keyboard clicking] "What does the 1202 program alarm do?"

**[06:37](https://www.youtube.com/watch?v=6NIr_cYPglk&t=397s)** And let's see what it tells me. It's generating our response. All right, and so it's gonna take a minute to churn on that. Uh, and it's gonna come back to me with a number of, uh, pieces of information, both from the code base itself, and it will also be able to call out to the web, and it'll

**[06:52](https://www.youtube.com/watch?v=6NIr_cYPglk&t=412s)** be able to look there. One of the things I think is interesting about using a chat mode like this is, uh, it's kind of similar to calling back to Mission Control in Houston.

**[07:00](https://www.youtube.com/watch?v=6NIr_cYPglk&t=420s)** Um, and if you were to plug in, like, you know, some MCP servers to this, right, there's a... It gives you an even, uh, an even larger Mission Control element to work with.

**[07:08](https://www.youtube.com/watch?v=6NIr_cYPglk&t=428s)** Okay, so, uh, it's, it's actually reading this file for us. Uh, uh, so the AGC executive scheduler system runs out of available core sets. All right? And it shows us where that happens.

**[07:18](https://www.youtube.com/watch?v=6NIr_cYPglk&t=438s)** Look, there's, uh, octal value 1202 right there. It explains the number of registers there are. Uh, it explains the, um, yeah, along with 1201, no VAC area, so it pulled both of these.

**[07:28](https://www.youtube.com/watch?v=6NIr_cYPglk&t=448s)** And, look, it went out to the web, and it's giving us the context of what actually caused the error. It was an external radar system being left on, and the Apollo 11 computer was smart enough then to offload some low-priority tasks so that it could continue executing mission contr- mission-critical components inside the computer.

**[07:44](https://www.youtube.com/watch?v=6NIr_cYPglk&t=464s)** That's why they were able to land. Uh, so, yeah, and then there's your little TLDR. 1202 means the computer's trying to do too many things at once and has run out of memory to track all the concurrent jobs.

**[07:54](https://www.youtube.com/watch?v=6NIr_cYPglk&t=474s)** How long would it have taken you to figure that out on your own reading through that code base, right? I can tell you it would've taken me more than the 30 seconds we've been talking here.

**[08:01](https://www.youtube.com/watch?v=6NIr_cYPglk&t=481s)** So that's pretty cool to see. All right. The second thing I wanna do is do a little bit of code modernization here. Now, when the lunar module actually landed on the surface, uh, Neil Armstrong used a routine in the lunar landing guidance equations file called P65, and that was kind of like a manual override mode.

**[08:20](https://www.youtube.com/watch?v=6NIr_cYPglk&t=500s)** They didn't really trust the computer enough to let it land the Eagle all by itself. Neil Armstrong kind of had a thumb on the controls throughout that process. There is also a routine in that file, as I discovered, called P66.

**[08:34](https://www.youtube.com/watch?v=6NIr_cYPglk&t=514s)** Uh, sorry, he used P66. We're gonna use P65. P65 is full automatic. That's where you just let the lunar module land by itself. It turns out that Augment Agent has a thing called auto mode.

**[08:43](https://www.youtube.com/watch?v=6NIr_cYPglk&t=523s)** Yes?

**[08:44](https://www.youtube.com/watch?v=6NIr_cYPglk&t=524s)** Yes.

**[08:44](https://www.youtube.com/watch?v=6NIr_cYPglk&t=524s)** Uh, I'm gonna show you what that looks like. Uh, so you see down in my chat here, um, I actually was on Augment, uh, on agent mode before. So we could have been in chat mode, but I can also be in agent mode, and this is going to...

**[08:56](https://www.youtube.com/watch?v=6NIr_cYPglk&t=536s)** If I ask it to write some code for me or to run some code, it's not gonna ask me for permission. It's not gonna wait and have me click on something.

**[09:02](https://www.youtube.com/watch?v=6NIr_cYPglk&t=542s)** It's just gonna go do it. I could go get a, you know, a cup of coffee, and I could let Augment Agent land on the Moon for me. So what I'm going to do, I've added a couple of files to this code base.

**[09:12](https://www.youtube.com/watch?v=6NIr_cYPglk&t=552s)** Uh, one is called simulator.py. I wrote a little simulator that expects a file to exist called descent, and it expects a class to exist in that file called LunarDescentGuidance that implements the P65 algorithm.

**[09:24](https://www.youtube.com/watch?v=6NIr_cYPglk&t=564s)** That file is not written. I'm going to see if Augment Agent can write that file, run the simulator, and land on the Moon without any human assistance whatsoever, just like the actual P65 would've run.

**[09:36](https://www.youtube.com/watch?v=6NIr_cYPglk&t=576s)** Should we give it a try?

**[09:37](https://www.youtube.com/watch?v=6NIr_cYPglk&t=577s)** Whoo. Yes.

**[09:37](https://www.youtube.com/watch?v=6NIr_cYPglk&t=577s)** All right. So this is my favorite prompt to do this. It's just, "Run simulator.py until it succeeds."

**[09:46](https://www.youtube.com/watch?v=6NIr_cYPglk&t=586s)** Nice.

**[09:47](https://www.youtube.com/watch?v=6NIr_cYPglk&t=587s)** "Do not change simulator.py." All right. See, that's, that's where it would try to get me, right? Okay, let's see what happens. All right. So what's Augment Agent doing here?

**[10:00](https://www.youtube.com/watch?v=6NIr_cYPglk&t=600s)** All right, it's gonna run the simulator.py file and work through any issues. So, uh, Matt, any comments you wanna make about, like, how Augment builds its plan for what it wants to run here?

**[10:08](https://www.youtube.com/watch?v=6NIr_cYPglk&t=608s)** Yeah, so it's gonna use code-based knowledge as a starting point to figure out-

**[10:13](https://www.youtube.com/watch?v=6NIr_cYPglk&t=613s)** Mm-hmm

**[10:13](https://www.youtube.com/watch?v=6NIr_cYPglk&t=613s)** ... you know, how it should... what tools it should run, what commands might be important. Um, and so from there, it can start to understand what might be missing.

**[10:22](https://www.youtube.com/watch?v=6NIr_cYPglk&t=622s)** Mm-hmm.

**[10:23](https://www.youtube.com/watch?v=6NIr_cYPglk&t=623s)** Um, and then typically, you'll see the agent start to put together the framework of a plan as to how to solve this. So it might go and read individual files and just start to gather a better sense of what it's gonna take to complete the, the task.

**[10:36](https://www.youtube.com/watch?v=6NIr_cYPglk&t=636s)** So here, it's realizing at this point that the file's missing, and then it's gonna start exploring the code base more generally with our context engine, so it can kind of grok some of that assembly code and start to think about what an implementation would look like.

**[10:49](https://www.youtube.com/watch?v=6NIr_cYPglk&t=649s)** That's right, and it's actually... Like, it's running little terminal commands for us, right? And it's not waiting for us to intervene here. It's just doing it. All right. So let's map things out.

**[10:58](https://www.youtube.com/watch?v=6NIr_cYPglk&t=658s)** Uh... Yes. All right. So look, based on... So there's a little test file in here. Oh, it already succeeded. Okay. It, it got ahead of me. So based on the test files, it can understand what the LunarDescentGuidance class should look like, so it created the missing descent.py file.

**[11:12](https://www.youtube.com/watch?v=6NIr_cYPglk&t=672s)** Let's take a look at that and see. So there you go. So it wrote descent.py. It's a, uh, implementation of the P65 vertical descent guidance. So Augment has indexed this entire code base.

**[11:21](https://www.youtube.com/watch?v=6NIr_cYPglk&t=681s)** It's able to go look at it. So it found, you know, where it is in the original source code. Uh, and then I gotta tell you, it's easier for me to read Python than it is to read Assembly code, right?

**[11:31](https://www.youtube.com/watch?v=6NIr_cYPglk&t=691s)** But it's actually laying this out for us. So here's where the position and velocity are. Uh, it's got the desired velocity. It's got the gravity fields. Uh, and then it pulls the routine together, and it, it should actually have a, yeah, an algorithm in here called P65 guidance, uh, that implements this in Python.

**[11:46](https://www.youtube.com/watch?v=6NIr_cYPglk&t=706s)** And so our final position as it ran this here... Let me go, let me catch up with my, uh, with my chat.

**[11:55](https://www.youtube.com/watch?v=6NIr_cYPglk&t=715s)** Yeah, and it ran the simulator. Final position, this number of meters, final vertical and horizontal velocity, uh, and you can see that it landed, you know, within our, uh, zero to one meters that we would expect for our final simulation values.

**[12:08](https://www.youtube.com/watch?v=6NIr_cYPglk&t=728s)** So yay, Augment Agent. [clapping] Good job. [laughs] It landed on the Moon for us. Okay, most of us are not landing on the Moon as part of our day job. So is this a parlor trick?

**[12:17](https://www.youtube.com/watch?v=6NIr_cYPglk&t=737s)** Is there something we can actually learn here? So this is what I would take back to a legacy code base of mine based on what we've seen today. There's three basic steps.

**[12:25](https://www.youtube.com/watch?v=6NIr_cYPglk&t=745s)** Number one, anytime you pull this open, you're gonna try to use the agent to help you understand on your own what's going on in that code base. So Augment Agent will index it for you.

**[12:33](https://www.youtube.com/watch?v=6NIr_cYPglk&t=753s)** You can ask questions in chat. You're gonna be asking questions like, "What does this code base actually do?" Right? "What does this piece of the code, what does file XYZ do for me?

**[12:41](https://www.youtube.com/watch?v=6NIr_cYPglk&t=761s)** Are there style or convention things going on here that I should be aware of?" Uh, and then you can start writing some tests. So sometimes people ask, like, you know, "If I am not sure I fully understand this code, am I gonna know if the new code that I create is actually correct?"

**[12:55](https://www.youtube.com/watch?v=6NIr_cYPglk&t=775s)** So I think a blend of agent and chat mode are gonna help you out a lot here. Use chat mode to predict what you think the code should do.

**[13:00](https://www.youtube.com/watch?v=6NIr_cYPglk&t=780s)** So in the case of the P65 algorithm, you know, tell me what I think should happen when I run this lunar descent given these input parameters, and then have the agent mode write some tests to check that behavior.

**[13:10](https://www.youtube.com/watch?v=6NIr_cYPglk&t=790s)** It's not always gonna get it right. I had a case where it was working with the scheduler, and it couldn't decide for itself whether priority level zero was the highest level or lowest level in the system, and you could convince it either way.

**[13:21](https://www.youtube.com/watch?v=6NIr_cYPglk&t=801s)** Like, it's a classic thing an agent would struggle with. So take the time to go, you know, read yourself, right? Have it surface those pieces of the code for you, and then, you know, you're an engineer.

**[13:30](https://www.youtube.com/watch?v=6NIr_cYPglk&t=810s)** You can in- apply your human ingenuity to it. And then modernize. Start converting small portions of the code in modular fashion to the desired language or, you know, style that you want and apply those same tests to make sure that you're not getting far afield from what the actual functionality of the code should be.

**[13:46](https://www.youtube.com/watch?v=6NIr_cYPglk&t=826s)** And that is not just a strategy for success landing the Apollo 11 guidance computer on the Moon, but for working with your code as well. All right. Once again, you can try Augment Agent yourself, uh, for free at augmentcode.com.

**[13:59](https://www.youtube.com/watch?v=6NIr_cYPglk&t=839s)** Uh, bring your gnarliest legacy code bases and refactoring projects. I forget how many lines of code are in the Apollo guidance computer repo. It's thousands. Um, I mean, that's reasonable for this, right?

**[14:10](https://www.youtube.com/watch?v=6NIr_cYPglk&t=850s)** Yeah. That's pretty small fry-

**[14:11](https://www.youtube.com/watch?v=6NIr_cYPglk&t=851s)** Yeah

**[14:11](https://www.youtube.com/watch?v=6NIr_cYPglk&t=851s)** ... when it comes to, like, enterprise projects these days. So, you know, the real world equivalent of this kind of thing might be, like, I've got a Java 8 project.

**[14:18](https://www.youtube.com/watch?v=6NIr_cYPglk&t=858s)** I wanna go to Java 17. Uh, it's really tedious, toilsome. How do I pass some of that over to, to AI?

**[14:25](https://www.youtube.com/watch?v=6NIr_cYPglk&t=865s)** Yep.

**[14:25](https://www.youtube.com/watch?v=6NIr_cYPglk&t=865s)** That's the, that's the, like, real world equivalent, yeah.

**[14:27](https://www.youtube.com/watch?v=6NIr_cYPglk&t=867s)** That's right. And as you can see, it's pretty fast too. Um, and you can bring your greenfield projects. There's no shame in that, but, uh, the legacy ones I think are a little bit more fun.

**[14:35](https://www.youtube.com/watch?v=6NIr_cYPglk&t=875s)** That's all we've got. Yes, sir. What about things like, uh, checking for dependencies across, like, a large code base? It loves to do that. Yeah. And it can actually go back in and- Yes, it can.

**[14:48](https://www.youtube.com/watch?v=6NIr_cYPglk&t=888s)** And you actually s- in 20 seconds, you actually saw a little bit of that here, right? Where it went through and, like, there were some missing files. It tried to run Python and said, "Oops, it's not installed.

**[14:56](https://www.youtube.com/watch?v=6NIr_cYPglk&t=896s)** I'm gonna use Python 3 instead," right? There's... It's happy to do that. In 12 seconds, go ahead, Drew. What you showed was test-driven development effectively. Yes. Like, did this move, move the needle on whether that's a recommended practice or...?

**[15:08](https://www.youtube.com/watch?v=6NIr_cYPglk&t=908s)** Yeah. Agents love to reason and iterate, so any way they, they can check their own result is very helpful. So tests are good for that.

**[15:15](https://www.youtube.com/watch?v=6NIr_cYPglk&t=915s)** That's a great question. We are out of time. Thanks, everyone. We appreciate you. [upbeat music]
