---
title: "Understanding is the new bottleneck — Geoffrey Litt, Notion"
video_id: "WkBPX-oDMnA"
url: "https://www.youtube.com/watch?v=WkBPX-oDMnA"
upload_date: "2026-07-10"
date_precision: "exact"
duration: "19:33"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3777
---

# Understanding is the new bottleneck — Geoffrey Litt, Notion

[Watch on YouTube](https://www.youtube.com/watch?v=WkBPX-oDMnA) · uploaded 2026-07-10 · 19:33 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/WkBPX-oDMnA-understanding-is-new-bottleneck))

## Transcript

**[00:00](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=0s)** [upbeat music] What's up? Yeah. Thank you for coming to the Design Engineering track at AI.

**[00:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=16s)** Is everyone having fun? [audience cheering]

**[00:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=18s)** Yeah.

**[00:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=18s)** Yeah, I think this is gonna be a great track, so get excited.

**[00:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=22s)** All right, let's get going. Um, my name's Geoffrey Litt. I'm a design engineer at Notion currently, and I'm here to drop a hot take for this room maybe.

**[00:35](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=35s)** I think it is still important for people to understand how code works. [audience cheering] [chuckles]

**[00:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=42s)** Now, some of you might agree, some of you might disagree. Let's actually, let's do-- let's try a poll. I'm curious for this room. Raise your hand if you agree with that opinion.

**[00:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=50s)** Okay, maybe some selection bias. Any brave-- Okay, raise your hand if you disagree with this opinion.

**[00:55](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=55s)** Get out!

**[00:55](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=55s)** Wow, okay. We, uh, [chuckles] maybe we'll do a debate later. Yeah. I was hoping we'd be at the AI Engineer conference, so we'd have more bo-- Okay. I might be preaching to the choir here.

**[01:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=66s)** You know, I think we-- the reality is, though, we are entering an era where this is a legitimate question that people are debating, right?

**[01:13](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=73s)** Agents are writing tons of code for us. They're landing fifty thousand line PRs, and it is getting harder to keep up. We all feel this.

**[01:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=82s)** Now, I think the good news is, there are lots of ways to understand.

**[01:27](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=87s)** The, you know, the days of just reading code line by line, that's not the only way anymore. And what the point of this talk is about is, I want to share with you a bunch of the practices that I use to understand the code that my agents are writing for me.

**[01:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=102s)** This includes things like explainer docs teaching me about how my code works.

**[01:47](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=107s)** My agents write quizzes for me to, to test my understanding. Am I still really in the loop? Am I keeping up?

**[01:55](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=115s)** I have agents build me microworlds that I can inhabit to get this intuitive sense of how my code works that's deeper and richer than just a written document. And I think all of these are really exciting new possibilities that are open-- opening up for AI to help us understand better, not worse.

**[02:13](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=133s)** And so that's what the point of this talk is gonna be about, and I hope I can leave you with some techniques that you can take home and use yourself.

**[02:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=142s)** By the way, my timer isn't running. If you could get that running, that'd be great, so I know if I'm blabbering.

**[02:28](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=148s)** Okay, but let's start-- Let's back up for a sec. Before we talk about how, let's talk about why. Why bother understanding? This is, again, it's a question now, right?

**[02:37](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=157s)** And I think a lot of people get this subtly wrong.

**[02:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=162s)** So what a lot of people think of why do humans still have to understand, they think we understand to verify. The agents do dumb stuff. We've all seen it, and your job as the human is to keep them in line, right?

**[02:53](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=173s)** Make sure they don't screw up. When people say things like, "Code review is the new bottleneck," I think that's the first thing that pops into people's heads is correctness, checking.

**[03:05](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=185s)** There's this mental model that's like, "Hey, the agent's gonna give you something, and what's your job? It's to ask, 'Is this correct?'" Now, correctness can have lots of definitions.

**[03:15](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=195s)** Does it match the spec doc you gave it? Does it take down production? Is it well-architected? But fundamentally, those are all kind of thumbs up, thumbs down decisions, right?

**[03:26](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=206s)** And the thing is, over time, we've all seen it, the agents are also able to ask these questions, and they're getting better at it. You give it the right verification loop, and over time, this is the reality.

**[03:38](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=218s)** The, the role of humans in correctness checking is decreasing. And you know what? I actually don't hate that. If I have a clear idea of what I want to do and the agent does it correctly, instead of coming back to me with an incorrect thing, that's great.

**[03:52](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=232s)** I'm, I'm into it. So then I think people extend this and say, "You know what? That means as the agents get smarter and smarter and smarter, we, we don't have to understand at all, right?

**[04:02](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=242s)** Get out of the loop, man. Run the loop." And that's where I think people miss something really important.

**[04:08](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=248s)** There is a deeper reason to understand what's going on, and that's understanding to participate

**[04:15](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=255s)** because here's the thing, it's not just one loop.

**[04:19](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=259s)** When you review what's happening and get in the loop, you come away changed. You understand something, and that understanding is what you take to the next loop, and the next, and the next.

**[04:32](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=272s)** Your understanding of what's going on is the foundation for you having that next idea and being an active creative participant in a project. I think probably you've all, you've all felt even before AI, you know, the difference of the kinds of ideas that someone can have when they really understand what's going on versus when they're a

**[04:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=290s)** few layers removed are different. Because when you have rich conceptual structures in your head that you can fluently recombine really fast without going out to, like, ask some, some agent or some human how it works, that gives you the ability to fluidly take creative leaps, and that's the human part of the work, coming up with the next

**[05:08](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=308s)** idea and the next idea. So this is actually the real reason I think understanding matters, and this is not something that we can just wash away with better agents because if we wanna be active participants, you still gotta do this.

**[05:23](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=323s)** There's a great term maybe some of you have heard called cognitive debt that I think really captures this spirit well. It's an analogy to technical debt popularized by the scholar Margaret Storey.

**[05:31](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=331s)** Simon Willison also blogged about it. And I love this idea because similarly to tech debt, you might get away with it for a little bit, but at some point you get burned if your understanding degrades.

**[05:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=342s)** And maybe you've felt this. I know I've felt it. You're vibe coding, things are going well, and then at some point you realize, "Wait, I have no idea what's going on.

**[05:49](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=349s)** I basically can't participate anymore," right? You've built up too much cognitive debt.

**[05:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=356s)** Okay, so maybe it sounds like all of you were already convinced. We agree. We need to understand.

**[06:02](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=362s)** But how, right? We don't wanna live in 2023. We are using agents to move fast, and it is harder and harder to keep up. How do we do it?

**[06:13](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=373s)** I think to answer this question, we should actually take a step back and a-ask a more fundamental question, which is: how do we understand stuff in general?

**[06:25](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=385s)** Plot twist, this is not the first time that any human has asked this question. [laughs] There is a field. It's called education. [laughs] Now, when you think education, you might think of bad memories from sitting in lectures or whatever, but I think we can do better.

**[06:37](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=397s)** We can take inspiration from the best ideas that have ever been invented in education and use them to stay in the loop and understand. So that's what this talk is about.

**[06:46](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=406s)** We're gonna talk about three techniques. First, explanations.

**[06:53](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=413s)** So when an agent writes some code, it's an opportunity for it to explain the work to you, right? And the most naive explanation is, "Hey, here's the code diff."

**[07:00](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=420s)** That's the raw change, the material of what happened. But we can do, I think, much, much better.

**[07:07](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=427s)** What would the best possible explanation be? Like, if you sent a team away for a year to come up with a personalized curriculum just to explain this one code change to you, what would that look like?

**[07:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=436s)** I think this is a very generative question to ask.

**[07:20](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=440s)** So I've done a bunch of attempts at this. One is this skill I wrote called Explain Diff, which I use every day, and a lot of my coworkers do as well, and I wanna walk you through it.

**[07:30](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=450s)** So we're gonna go through a little example here. I'm working on a video game where you draw zen gardens, kinda de-stress. You know, could all use it these days.

**[07:39](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=459s)** And we made a code change to change the perspective of the game from top-down to isometric. And I-- when I run my skill, it produces a code explainer doc.

**[07:48](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=468s)** This can be an HTML file. It can be Markdown. I like to put them in Notion because I work there, but also because it's then collaborative, so my team can comment on it and talk about it.

**[07:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=476s)** And here's how it looks. We start with background. We do not start with what happened in this change. It starts by teaching me, "Hey, here's how this system works.

**[08:07](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=487s)** Here's the game engine we're using. Here's the coordinate system, right? Here's the subsystems." It makes sure that I'm sort of being led up to the point where I can even begin to understand what's going on here.

**[08:17](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=497s)** Obviously, you can skip this if you already know. You can personalize it to what you already know.

**[08:23](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=503s)** Second important principle is intuition before details. So before we start, you know, looking at code and stuff, it says, "Hey, the goal of this commit is to make the garden feel three-dimensional using only 2D drawing tricks."

**[08:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=516s)** You can think of this sort of as like a well-written commit message, a little deeper. Give me examples. Give me a feel for the essence before, you know, you throw a bunch of code at me, right?

**[08:45](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=525s)** This-- By the way, this is good teaching. This is what, like, good math teachers do.

**[08:51](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=531s)** Third, interactive figures. So where it makes sense, give me things to fiddle with and try. So with this change, it was, like, changing how we draw rocks. So I can drag around rocks in this little simulation, and it shows me the coordinates that are happening, how the Z layers of the painting are changing.

**[09:07](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=547s)** This, by the way, is actually using a new feature that Notion literally launched this morning of HTML blocks in Notion pages so agents can put interactive simulations into your Notion pages.

**[09:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=556s)** Pretty cool. I think you have to be careful with interactivity. It can just be a crutch, and it can be kind of slop, to be honest. But used tastefully, it can provide an understanding that's hard to achieve with just static pictures.

**[09:30](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=570s)** Okay, then we finally get to the code, right? Show me the code. But we don't just throw a list of files in order. We do what we-- what I call literate code diffs.

**[09:39](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=579s)** Give me prose. Explain it to me in the right order. Tell me before each file what's going on. And when you accumulate all this stuff, it's much, much easier to follow than just a raw diff.

**[09:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=590s)** Whoops. In fact, I print these out and take them to the coffee shop sometimes and just read them.

**[09:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=596s)** I find it really beautifully ironic that AI is actually taking this process where I was-- used to be, like, glued to my computer and my IDE, and now I can go to the café, and it's like I'm reading a textbook about this PR.

**[10:05](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=605s)** It's really cool. Okay, so there is one problem, which is that reading is hard, and I am lazy. [laughs] People are lazy. You know, there was this one time when I sent a PR to my coworker that I thought I had read the thing, I thought I understood, and she asked me the most basic question.

**[10:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=622s)** And I was like, "Oh, no. [laughs] I don't know." I clearly hadn't understood, right? I had fooled myself. So I thought, "How can I create a system where that never happens again?"

**[10:32](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=632s)** For inspiration, I look to the work of the researcher Andy Matuschak, who has this great line: "Books don't work." What he means by that is, it's really easy to read a book and not realize you didn't understand it.

**[10:43](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=643s)** So the-- so he and his collaborator, Nielsen, tried this thing where in an essay, there are interactive spaced repetition quizzes that test whether you actually remember what you just read.

**[10:52](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=652s)** And this is cool. It'll actually keep emailing you the quiz to make sure you remember it forever. But this is nice because you cannot get through this essay without understanding it [laughs] or at least without remembering it.

**[11:03](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=663s)** That's what I do with my code explainers. At the very bottom, there's a quiz, five questions, medium difficulty. And my rule is I don't send code to, uh, others on my team to review unless I can pass the quiz about what my agents wrote.

**[11:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=678s)** And it might sound kind of silly, but you should try it. It really is shocking the number of times this has caught me and made, and made me realize I didn't understand.

**[11:27](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=687s)** I think of it as sort of a speed regulator. Everything AI is speed up, speed up, speed up. There's all these incentives to go faster. How do we make sure we're not just moving at the speed of correctness but also of understanding?

**[11:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=696s)** And the quiz is that speed regulator. That's a system I can use for that.

**[11:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=702s)** I did, uh, just put this skill on the internet, so yeah, photo moment. If you want the Explain Diff skill, uh, take that QR code, try it out, make it your own.

**[11:49](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=709s)** It's really simple, actually. There's two versions of that QR code, one that outputs HTML, one that outputs Notion.

**[11:57](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=717s)** Okay. Second technique, microworlds. What does that mean? So this takes inspiration from the educator Seymour Papert.[laughs]

**[12:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=726s)** real visionary who had this idea of living in Mathland. And what that meant was, hey, kids learn French from living in France. Where do they go to learn math?

**[12:15](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=735s)** Is there a Mathland where you can learn intuitively math just by being there? So he did these great things with, this is a, a robot called The Turtle that kids programmed to draw stuff.

**[12:25](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=745s)** But the point isn't making robots, the point is they actually learn math by doing that programming. The, the point isn't the robot, it's the kids that are changed.

**[12:34](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=754s)** So how could we apply this to understanding code?

**[12:38](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=758s)** Here's one example. Last year, I was trying to implement, um, for my own learning, this interpreter for a programming language, Prolog, which is, think of it a little bit like a database query language.

**[12:47](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=767s)** And there's all these parts of it that look like this, where when you read them on Wikipedia, they seem really complicated. And then when you actually get what's going on, it's like, wait a second, that wasn't that hard to understand.

**[12:56](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=776s)** It just felt hard when I read it that way, right? How could we make it click more for my brain?

**[13:02](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=782s)** So I had Claude make me a microworld. This is a debugger, ephemeral UI that was built specifically to visualize the internal implementation of my programming language. What's happening here is that I'm scrubbing through a timeline that's running step by step, what's my interpreter doing?

**[13:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=798s)** It's visualizing all the state at every step. So I can kind of open the hood and see what's going on and start feeling it, you know?

**[13:25](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=805s)** And yes, I can u- I use this to fix bugs. I even added a little, um, [smacks lips] hard to see here, but there's a commenting feature where I can leave comments for myself on the timeline so I remember what I was thinking.

**[13:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=816s)** And I use this to fix, fix narrow bugs, but also, as I was fixing the bugs, I was getting a feel for the machine, right? That's something that if you just have an agent to go fix the bug, you don't get that peripheral vision.

**[13:46](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=826s)** If you live in a microworld, you do.

**[13:50](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=830s)** Another example, um, I was migrating my personal website from one framework to another, and first thing I did, I had-- I said, "Claude, write me a script to do it."

**[13:58](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=838s)** It did this. It seemed like it worked, and I read the script and I was like, "Ah, I don't know." Like, I, I just don't have a feel for what it's doing.

**[14:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=846s)** A bunch of files went a bunch of places it seems, right?

**[14:10](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=850s)** So what I did is I said, "Hey Claude, make me essentially a video game where I do the port myself." And the way this works is old website on the left, new website on the right.

**[14:18](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=858s)** I just click a button, next, next, next, and at each step it says, "Here's the commands I'm running." Your new website's coming to life step by step. You see it.

**[14:26](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=866s)** There's actually file trees down there where you can see files moving. And it's-- the, the result is it's kind of like if I did it manually, but I'm just clicking a button.

**[14:35](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=875s)** So I'm getting some of the benefit of doing it iteratively without the pain.

**[14:42](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=882s)** And I think the big takeaway here is agents can write code to help us understand code, where the point isn't building software to ship, it's building these little microworlds for us.

**[14:51](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=891s)** It's the Mathland, right? It's, it's a, it's a simulation of just this thing.

**[14:58](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=898s)** Okay. Quickly, the last topic, shared spaces. So far we've-- this has all been about me, solo understanding. But a lot of the time, I think the challenge is actually you're working on a team, and your whole team needs to understand together so you can actually jam and have creative ideas together.

**[15:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=916s)** We think a ton about this at Notion.

**[15:19](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=919s)** We believe that, you know, the shared understanding that exists between you and someone else is what lets you communicate effectively, whether that's names for parts of a system. It could be names for UI elements or concepts, right?

**[15:33](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=933s)** So we, we think a lot at Notion about how do you make tools that enable collective understanding.

**[15:38](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=938s)** Some things we're exploring, can you have multiplayer chat threads between multiple humans and agents together? So here, you know, I might ask a product manager on my team, "Hey, you know,

**[15:49](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=949s)** what, what are users asking for with this feature?" And she might say, "Hey, I don't know. Let's ask a different agent." And that agent comes in and talks to us.

**[15:57](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=957s)** And what's happening here is that instead of me and my PM both talking to our own agents, we're in a shared space. We can see each other's communication. It's kind of like, you know, going from one-on-one conversations to Slack channels, you know?

**[16:09](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=969s)** You see more of the behavior happening together, and you understand together.

**[16:14](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=974s)** Also, having documents that you can talk about together is a really powerful primitive. Here, you know, Claude made us a plan.

**[16:21](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=981s)** What if I have a question about that that I wanna discuss with my team? I can just leave a comment because this is in a collaborative space, not on my computer locally.

**[16:29](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=989s)** And then I can ask, "Hey, you know, what do you think about this?" And my teammate can chime in and, and we can talk about it right there, right?

**[16:35](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=995s)** I think having these spaces for shared discussion around ideas with our agents is really powerful for building up that collective understanding.

**[16:44](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1004s)** This, by the way, um, we just launched last week, the ability to bring coding agents into Notion, so Claude and Cursor can now live in Notion. And our team actually builds a lot of our code in Notion itself, mainly because of these benefits, because having it in a shared space is just so valuable.

**[17:01](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1021s)** Okay, so we've talked about these three techniques, and I wanna bring it back to the beginning.

**[17:06](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1026s)** You know, I think at the beginning I said it's important for humans to still understand how the code works, right? But I actually think it's much bigger than that.

**[17:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1036s)** I kinda think it's just important for humans to still understand how everything works. [laughs]

**[17:22](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1042s)** And maybe, you know, you all agree it sounds like. But this, I think, is being called into question now and is something we actually have to actively fight for.

**[17:30](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1050s)** The thing is, this is not a new battle. It actually hearkens back to the very origins of our field.

**[17:36](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1056s)** Alan Kay is one of the pioneers of personal computing, co-inventor of the modern GUI. And literally fifty years ago, he wrote this essay that I find very prescient, called "A Personal Computer for Children of All Ages."

**[17:48](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1068s)** It looks like two kids on iPads watching YouTube or something, [laughs] right? It's kinda crazy. This is fifty years ago, his vision. But that's not YouTube on the iPads. What he envisioned is, hey, these kids, they're playing a video game and they're modifying the code as they play it to learn physics.

**[18:03](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1083s)** So the point isn't the computer, it's the kids. The, the point of computers was to level us up as humans, right? And Alan has talked a lot about how it kinda feels like at some point computers detoured a bit from that vision.

**[18:16](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1096s)** But I think the exciting thing is maybe now's the time to bring that back.

**[18:20](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1100s)** Here's kind of the meme version of that. [laughs]

**[18:23](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1103s)** I think with AI, a lot of people are waking up to, oh my gosh, code is free. We can make ephemeral UIs, dynamic simulations to understand concepts. We can make debuggers, playgrounds.

**[18:34](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1114s)** And it's like, yes, that's great, and it's actually not a new idea. Like, this was the goal all along. And so I think the optimistic thing that I find really exciting is,

**[18:45](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1125s)** hey, it's still really important to understand how things work.

**[18:48](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1128s)** And with the right tools and the right mindset and the right creativity, we can actually understand better than ever before, not less. With AI, we can kind of empower ourselves more, not just taking ourselves out of loops, but actually putting ourselves more deeply in loops than we ever have before.

**[19:05](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1145s)** And I think that's a really exciting prospect, and I hope it's something that we all together as an industry figure out.

**[19:12](https://www.youtube.com/watch?v=WkBPX-oDMnA&t=1152s)** That's all I have for you today. Thank you so much. [audience applauding] [upbeat music]
