---
title: "Events are the Wrong Abstraction for Your AI Agents - Mason Egger, Temporal.io"
video_id: "KJ9eZYTWS1Y"
url: "https://www.youtube.com/watch?v=KJ9eZYTWS1Y"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "14:40"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3183
---

# Events are the Wrong Abstraction for Your AI Agents - Mason Egger, Temporal.io

[Watch on YouTube](https://www.youtube.com/watch?v=KJ9eZYTWS1Y) · uploaded 2025-06-27 · 14:40 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/KJ9eZYTWS1Y-events-are-wrong-abstraction-your-ai-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=0s)** [upbeat music] Welcome, everyone.

**[00:15](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=15s)** Uh, my name is Mason Egger. I work at Temporal, and today we're gonna talk about, uh, events are the wrong abstraction for your AI agents. So, uh, who here, raise of hands, kn- recognizes what this diagram is, out of curiosity?

**[00:28](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=28s)** Okay, so this is a map of our sol-solar system, um, in a geocentric projection. Uh, this is where we have Earth as the center of our solar system, and this is how celestial objects move around the Earth.

**[00:40](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=40s)** And this was used to kind of calculate, uh, celestial trajectories prior to, like, the sixteenth, seventeenth century. Um, it's really pretty. I really like it. Uh, complex, but really nice.

**[00:52](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=52s)** And then around the sixteenth century, uh, Copernicus decided to put the Sun at the center of the g- of the solar system, and it greatly simplified how we view our world and how we view the universe.

**[01:03](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=63s)** Um, this allowed people to start thinking about the laws of nature. We got the laws of gravity and a lo-lot of different things because of us being able to recenter our focus on how we look at the way that we're looking at things, uh, the way that we, uh, build things.

**[01:15](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=75s)** And basically, a whole series of new dev- uh, discoveries and de-developments were made simply by just focusing our shift on how we decide to look at things. Now, it's interesting to note that both of these are actually accurate.

**[01:26](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=86s)** They're both correct. Um, however, it's interesting that you have to take the right frame of mind and look at what do you need to use, what tools do you need to use, what software are you using, and dec-determine how do we want to use this as a reference.

**[01:41](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=101s)** So for example, if we're looking at something like a moon trajectory, it might be useful to use the Earth as the frame of reference here. But if you're thinking about something as, like, the planets and how planetary objects move, then it's probably more useful to put the Sun at the center of your ecosystem.

**[01:52](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=112s)** So you're probably wondering why I'm talking about this, and that's a pro- pretty valid question. We're all building software here. We're all building AI software. And ensuring that the software is available and scalable for our users is extremely challenging.

**[02:05](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=125s)** Um, scaling our AI agents is actually no different than scaling a microservice architecture. At the end of the day, this is all just distributed systems. Um, which is great because we're not solving any new problems here.

**[02:16](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=136s)** We're solving the same problem that we've been solving for the last twenty years. Um, nothing here is new. It's this, all we did is we added a different label to it.

**[02:23](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=143s)** Um, and we do have d- patterns for design, for solving this, which is event-driven architecture. So I asked Claude this morning to give me a definition of what is event-driven architecture, and this is what it came up with.

**[02:33](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=153s)** It said, "Event-driven architecture is a software design pattern where components communicate by producing and consuming events, allowing for loose coupling and asynchronous processing where systems react to state changes and/or occurrences rather than direct method calls."

**[02:46](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=166s)** Um, I mean, that's a pretty fair, pretty fair, uh, thing, and I expect Claude to get that right. So that's a pretty good explanation of it. Um, but let's look at, say, what an event-driven AI architecture would potentially look like.

**[02:57](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=177s)** So we have, mm, pretty fairly decent design, if I do say so myself. I didn't make this, so if, if it's great, I made it. If it's not, blame some, blame my colleague.

**[03:06](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=186s)** Um, so we have some cron jobs here to handle inactive chat sessions, basically acting as a garbage collector for a whole bunch of things. We, uh, have a message bus where events can be published and ingested by the various tools that we are using, different LLMs, all of those things.

**[03:18](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=198s)** Um, we have a dead-letter queue for handling tasks that have failed, and we just cannot possibly reprocess them. Um, this is pretty great. This is a pretty straightforward, uh, E-EDA-based eco, uh, architecture.

**[03:29](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=209s)** The question is though, how much of this in here is actually the core business logic of your application? How much of this is actually what we're trying to solve versus trying to make sure that the darn thing doesn't break?

**[03:41](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=221s)** Good question. So some of you might be going, "Hey, this is great. Ship it. Love it." Um, and you're right, that diagram does work. There are probably hundreds of thousands of agents deployed into production right now that use that exact same architecture.

**[03:53](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=233s)** I'm not gonna argue. It's a great, fine architecture. It works. But I wanna go back to our discussion that we were having earlier. Do we have the right thing at the center of our eco- of our, of our ecosystem?

**[04:03](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=243s)** Are we looking at this through the right same frame of mind? And I'm here to say that I don't think we do. Um, we have built all of our applications in the modern world with events as the center of our universe instead of the core logic, the core foundation of what we're trying to solve.

**[04:18](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=258s)** Um, and if you look at that diagram that I previously had, there are more parts about handling the events than there was the core logic of the actual application.

**[04:26](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=266s)** Uh, I was an SRE in a past life, uh, for a company, and I've seen applications with hundred lines of code, dead simple logic that have brought entire enterprises down, large traveling industries that begin with the letter E, um, because of mismanaged queues. [chuckles]

**[04:42](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=282s)** So find me after the talk. I'll tell you about my horror stories. So issues with this approach. So what do we have? Well, we don't get APIs in an EDA architecture.

**[04:52](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=292s)** We sacrifice clear, well-defined APIs, uh, because when we adopt events. Uh, the events lack documentation and structure that all of our APIs that we've spent all these years building have given us.

**[05:02](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=302s)** Um, and yes, there is an AsyncAPI spec, but that really discusses the formats of the messages. It's not really an API. It's just what is produced and what is consumed.

**[05:10](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=310s)** It doesn't really give us much more than that. And as we all know, developers are great at documentation. That's why there's so many of y'all working on documentation AI tooling right now.

**[05:19](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=319s)** Um, so this is great, right? Then we-- now we have scattered logic. Um, we have our business logic now becomes fragmented and s-spread out across thousands of different services.

**[05:28](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=328s)** Um, instead of having a bug and let me going, "Oh, let me open the file and see what that is," now I have to open multiple files. Now I have to grep across the code base for the event name to figure out who called what, when, and where, and how.

**[05:38](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=338s)** Um, and it, if it gets even worse, I have to run the thing to figure out how it failed. That's worst-case scenario, but I've seen it happen. It's like I have no idea what this is doing, but if I run it, I can figure it out.

**[05:47](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=347s)** I'm like, that's, that's like saying we don't know if the car's gonna break when we crash it, so let's just slam it into the wall and see what happens.

**[05:54](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=354s)** Not a great way to go about things. Um, and now every single one of our services [chuckles] is now an ad hoc state machine. Like, and I know that CS majors love implementing state machines, and I'll pr- tell you this, the only reason they love them so much is because they've never been paged for one.

**[06:08](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=368s)** Uh, once you get paged for one, you stop loving your state machines really quick. Um, services now have local databases and local caches to make sure that things aren't failing.

**[06:16](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=376s)** Um, in many cases, there's no transactions between the message and when you've updated your state, so you get into this really fun state where we've updated something, but we haven't quite actually updated it yet, and now we've got into this weird case.

**[06:28](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=388s)** And that leads us to the best case of all, race conditions. So now we don't know what's actually happening, um, and now we get paged at two AM in the morning to f- to deal with the hardest bugs of all.

**[06:39](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=399s)** Um, and we now either have to write logic to do this, or we can do what some companies do, and we can just push it off to customer success and be like, "Oh, they'll just reset the system whenever it crashes.

**[06:47](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=407s)** That'll work, right? We'll just roll back the database." Um, eh, I don't think that's a good, good thing. All in all, I could go on hours and hours about why this approach doesn't work, but it leads to one thing, and I'm gonna ruffle some feathers, so we'll do this lightly.

**[07:01](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=421s)** EDA is a tightly coupled system. Now, I know everyone's gonna go, "Tightly coupled? Whoa." We've been told that event-driven architectures are loosely coupled. It's what I'm taught in school.

**[07:10](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=430s)** It's what Claude told me this morning when I asked it. And it is true, they are, they are loosely coupled, but they're loosely coupled at runtime. They are not loosely coupled at design time.

**[07:20](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=440s)** We conflate the two. They think that because they're loosely coupled, because we can have a service go down, and that it-- the other services can keep running, that they are loosely coupled at runtime, that that, that translates into design time.

**[07:30](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=450s)** And that is not the case. That is not how this works. Um, so imagine that we had this re-- this discussion. Uh, engineer A comes up and says, "Hey, I've refactored all the code to make everything more loosely coupled."

**[07:40](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=460s)** And you go, "Wow, that's great. How did you do it?" "Well, I turned all of my local variables into global variables." [audience groans] "Oh, great. Uh, why on earth did you do that?"

**[07:48](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=468s)** "Well, now we can add new code, and everybody can just read from them, and we don't have to worry about telling anybody when we update it." [audience laughs]

**[07:55](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=475s)** That sounds insane, right? That's what we do with events. So I-- that's what's happening. So [laughs] it's just wild that we think that that's a good use case. And it sounds like it's the same logic, um, and we can just read from that event until somebody decides to change the format because you were reading from an event that

**[08:12](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=492s)** you didn't te-- somebody didn't know you were, and now somebody else downstream from you three services you didn't know were reading your event broke-- you broke their system because you updated the event, and I can hear people's pagers going off as I'm saying this.

**[08:24](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=504s)** Like, been there, done that. Um, and what it does is it leads to people not being willing to iterate on their architecture or their design because they're scared if they touch the magic event, everything will crumble to the ground.

**[08:35](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=515s)** So this is what basically happens. So, so now what? Where do we go? I propose we need to reorient ourselves. We need to fo- take a step back and go, "Is this the actual proper center?"

**[08:45](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=525s)** Take a step back and see what the frame is. So let's put the right thing at the center. I believe this is durable execution. So what is durable execution?

**[08:53](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=533s)** It's kind of a new category of software. It's called crash-proof execution. Um, and basically, it enables developers to write software with less effort. Um, it allows them to focus on the application, on what the application should achieve, instead of trying to anticipate or mitigate everything that could possibly go wrong.

**[09:08](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=548s)** This, in turn, will accelerate your development, and basically, it turns out that failures are inevitable, but durable execution makes them inconsequential. So here's the four characteristics that we've come up with to define durable execution.

**[09:20](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=560s)** Durable execution applications automatically preserve, preserve your application state. So in a typical application, uh, a crash causes, uh, causes the variable-- Like, a crash will cause you to lose all your variable state.

**[09:30](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=570s)** Everything is lost. And developers will typically make a cache, a Redis cache, a local database, something of that nature, to save all this backup to so that we can rebuild the state if it crashes.

**[09:40](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=580s)** In dur-- in a durable execution system, you automatically get the saving of the state, like, for, like, out of the box. Just automatically, all your local variables, all of your function calls, the inputs, outputs, returns, all of it is stored automatically for you.

**[09:52](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=592s)** Because of this, this allows us to virtualize the execution. So execution usually takes place in a single process on a single machine and will im- and basically will immediately end if that process crashes for any certain reason.

**[10:03](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=603s)** Um, durable execution can happen across a series of processes across multiple machines. If one of the current process fails, durable execution will basically take that state that it saved, restart the execution, and resume execution from the point of the last known g- last known save point and continue on very often without this ever even being aware-- the

**[10:21](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=621s)** developer being aware that this even happened. This is also not limited by time. Because durable execution can survive a crash, it enables it to run for as long as you like.

**[10:31](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=631s)** Um, so it's... You know, most people would never even think about putting sleep for thirty days inside your code. That's a totally valid and one hundred percent achievable goal within a durable execution system because it just comes back online whenever it's ready to be run.

**[10:44](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=644s)** It will survive that crash. I can sleep for thirty days. If it crashes, it doesn't matter. Bring it back online, resume the timer, continue forward. And it's hardware agnostic.

**[10:53](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=653s)** We, in the, in the past, have tried to solve some of these problems with fault-tolerant hardware. We pay a lot of money to be able to hot swap out our CPUs, to be able to hot swap out memory, all of that stuff.

**[11:03](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=663s)** Durable execution is completely hardware agnostic. It can run anywhere. We ran it on a Raspberry Pi and shipped it into outer space. Check out our YouTube channel. Um, you can run it wherever you wanna run it.

**[11:11](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=671s)** Uh, it's builds reliability into the software side, not the hardware side, and it requires no actual specific hardware. Um, and it runs natively anywhere. And it overcomes all of these issues.

**[11:22](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=682s)** So this is what a durable execution agent architecture would look like. We have... We still have our chat UI. We have a durable workflow. We automatically get retries. Whenever a failure happens, when we're, we're talking out to our LLMs, when we're talking out to our tools, if a, if, if the LLM goes down, we're getting rate limited,

**[11:37](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=697s)** automatic retries. You don't even have to develop that. You call a function call. That function will automatically retry until that thing becomes successful. Doesn't matter. If this thing crashes in the middle of it, automatically reconstructs the state, continues on as if this had never happened.

**[11:50](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=710s)** Uh, we can store our, our longer states for dur-- for storage for audit purposes at a, at a s- predefined time or whenever we decide we wanna close the execution.

**[11:58](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=718s)** Um, this is basically a much simpler diagram than what we had earlier, and now the developer doesn't have to focus at all about managing queues or events or any of those things.

**[12:08](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=728s)** They can focus solely on the business logic. So Temporal, uh, provides durable execution. It's an open source MIT licensed product. Um, we're here at the, at the booth today, uh, or in the hall, and you can come and visit us.

**[12:21](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=741s)** And it supports currently seven, uh, programming language SDKs. Uh, so Go, Python, TypeScript, Ruby, .NET, Java, and PHP. There will be another one coming later this year. If you looked into it, it's not that hard to figure out which one it is.

**[12:33](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=753s)** Um, and the interesting thing about durable execution is all of these are natively polyglot. So I can call a function written in Ruby, uh, from a code written in Go with basically just providing it the function name and the input parameters because, here's the dirty secret, it's still events under the hood. [laughs]

**[12:49](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=769s)** But what did we... Why, why is this a thing? We've abstracted the complexities away from the platform layer. Software engineering as a, as a vocation, as a history, if you look back over the fifty years, fifty, sixty, seventy years software engineering has existed, we go back to, uh, you know, 1950s.

**[13:03](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=783s)** We have made most of our advancements in programming languages, um, as we have abstracted away the complexities away from the programmer and into the, into, like, into the programming language.

**[13:13](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=793s)** None of us are sitting here writing assembly code anymore, thankfully. I mean, some of you might be, and good on you. I'm not. Um, FORTRAN gave us mathematical operations.

**[13:21](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=801s)** We don't have to write assembly language anymore and store things manually in registers. ALGOL, uh, 60 and Pascal gave us if-then-else structure and structured flow concepts. We're not writing go-tos and jumps in our code anymore.

**[13:31](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=811s)** Lisp gives us memory management and garbage collection. Simula and Smalltalk gave us object-oriented programming, and this just continues on and on. We've continually abstracted away complexity. Durable execution is the next, is the next foray into this.

**[13:43](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=823s)** We are abstracting away events and the complexity of events into the software layer and removing that from ha- from anyone having to worry about it. So you no longer have to worry about your queues or any of that stuff.

**[13:54](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=834s)** And I leave you with a meme. So

**[13:58](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=838s)** all AI is just distributed systems under the hood. [laughs] If you're, if you are calling out to, uh, if you are calling out across the network, you're a distributed system, and you basically need to, to, to handle that.

**[14:08](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=848s)** If you want to come and learn more, um, Temporal is in the hallway, or in the booth. Uh, sorry, in the expo hall. I will be there for literally as soon as this talk is over, so you're welcome to come by.

**[14:18](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=858s)** We have an a, uh, an, a durable agent running demo. Come by, try to break my demo. Try, try... Turn off my computer. Turn off my laptop. I guarantee you it'll still keep running when it's done, when it's done.

**[14:27](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=867s)** I'll show you how all of this works. You can also ch-chat with me in Slack. Uh, we have a community Slack channel, and we have a newsletter if you're interested.

**[14:33](https://www.youtube.com/watch?v=KJ9eZYTWS1Y&t=873s)** Uh, thank you very much. [outro music]
