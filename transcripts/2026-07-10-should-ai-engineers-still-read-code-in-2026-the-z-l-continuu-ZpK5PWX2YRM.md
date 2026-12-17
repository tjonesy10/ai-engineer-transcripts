---
title: "Should AI Engineers Still Read Code in 2026? The Z/L Continuum — Alex Volkov, ThursdAI"
video_id: "ZpK5PWX2YRM"
url: "https://www.youtube.com/watch?v=ZpK5PWX2YRM"
upload_date: "2026-07-10"
date_precision: "exact"
duration: "21:35"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3990
---

# Should AI Engineers Still Read Code in 2026? The Z/L Continuum — Alex Volkov, ThursdAI

[Watch on YouTube](https://www.youtube.com/watch?v=ZpK5PWX2YRM) · uploaded 2026-07-10 · 21:35 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ZpK5PWX2YRM-z-l-continuum-should-ai-engineers-still))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=0s)** [on hold jingle] Two talks at AI Engineer Europe.

**[00:15](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=15s)** One guy is saying code is free and deleted his IDE, and the other one is saying, "Read every effing line of code." So should AI engineers still read code their agents output in twenty twenty-six?

**[00:31](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=31s)** I named this the Zechner-Lopopolo Continuum, and you guys probably have argued about this in Slack. You probably talked about this in the hallway track. So let's talk about this here because code got cheap, attention didn't.

**[00:46](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=46s)** As you may know, back in December twenty twenty-five, something big changed. AI engineering has changed forever, and it broke its own trend line. Actually, swyx, the organizer of AI Engineer, is collecting evidence to that single moment in time at the website called wtfhappened2025.com.

**[01:05](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=65s)** I recommend you go and check it out. It's really, really funny. Uh, this is just one example from METR, the Machine Evaluation Center, and it shows that models, for the first time, started completing tasks that would take engineers over sixteen hours to do.

**[01:21](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=81s)** And in fact, we've gone way up the curve, way up the trend line after that. This is the backdrop to everything that AI engineering is experiencing.

**[01:32](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=92s)** Because we don't write code anymore, most of us at least. I want to see one-- Can you guys, uh, give me a raise of hands if you still handcraft and write code, most of your code?

**[01:42](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=102s)** Anybody here, most of your code is written by hand? Amazing. This is the tokenmaxxing track after all. [laughs]

**[01:48](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=108s)** I, I think the one person here who still writes code is maybe a little shy of raising their hand. That's okay 'cause we don't type code anymore. We're not handcrafters.

**[01:55](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=115s)** We supervise. I like to say we babysit agents. And the greatest example for this, obviously, is Boris Cherny. You guys know Boris, the creator of Claude Code, uh, at Anthropic.

**[02:07](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=127s)** A hundred percent of his code is written and authored by Claude Code at this point. And he didn't stop being an engineer. He moved up the layer. He still ships twenty to thirty PRs, maybe more.

**[02:18](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=138s)** And recently, he talked about he deleted his IDE. [laughs] I found it really funny. Just, just no reason to just hand-type code anymore. And in fact, eighty percent of Anthropic's code is now AI-written, and this is-- this stat is at least a few months old.

**[02:32](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=152s)** It's likely more right now. And he's not the only one. Some of you have seen this chart from GitHub. [laughs] Some of you have maybe remembered this chart while GitHub was down for you.

**[02:44](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=164s)** Uh, the reason is GitHub is on track to, to, to get fourteen billion commits this year. All of twenty twenty-five, all of yester-ye-last year was one billion. They're fourteen x-ing the number of commits.

**[02:58](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=178s)** They're seeing fourteen x the number of commits, which is insane, and most of this is AI-assisted, and it's a lot of code.

**[03:06](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=186s)** And so the engineering has changed forever, and I want to tell you about AI Engineer World's Fair. I've been to every single one, and I'll tell you about this later.

**[03:15](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=195s)** And, uh, AI Engineer is a great place to get the zeitgeists of where our career is going and how is it changing. Okay? This one obviously is three x bigger than last year.

**[03:25](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=205s)** This is just one of the rooms. There's like a bunch of rooms. Seven thousand people I think we clocked in, thirty-six tracks. And if you wanna know what happens in AI engineering, you're gonna have to be here.

**[03:36](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=216s)** So this will be a little bit of a meta talk. So one of the guys at AI Engineer EU talked about code is cheap. The other one talked about, uh, we should read every line of code.

**[03:46](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=226s)** Let's listen to them for just a second, okay? This is Ryan Lopopolo from OpenAI. I don't think he's-- he made it here, but, uh, this is Ryan Lopopolo from OpenAI.

**[03:54](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=234s)** The models at this point are good enough where they're isomorphic to human eyes.

**[03:58](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=238s)** Can you guys-

**[04:00](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=240s)** Use code at high quality that solve real user problems in real code bases.

**[04:07](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=247s)** Code is free. It's free pro-to produce, free to refactor, and it is not a thing to get hung up on anymore. Humans no longer need to concern themselves with implementation.

**[04:20](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=260s)** The important thing is not the code, but the prompt and the guardrails that got you there. You can just simply say, "Do not produce slop." Don't accept slop. You won't get slop in your code base.

**[04:30](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=270s)** But to do that requires taking short-term velocity hits in order to back up or double-click into a task to figure out what it is the agents are struggling with.

**[04:42](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=282s)** So this is Ryan Lopopolo, okay? He came up on stage at the AI Engineer, and he opened with like, "Hey, I'm a token billionaire, and I want you to be as well."

**[04:50](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=290s)** In fact, the token billionaire lounge that's in front of the leadership track that you guys see, that's because of him. He came up with this concept, uh, and he got the golden card and everything.

**[04:57](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=297s)** Uh, on the other side, the same conference, the other side, Mario Zechner, creator of pi.

**[05:02](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=302s)** Slow the fuck down. [laughs] Everything's broken. And then there's people that say, "Our product's been a hundred percent built by agents." Yes, we know. It fucking sucks now. Congratulations. [laughs] [audience applauds]

**[05:21](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=321s)** Our agents are actually compounding booboos, which is my word for errors, with zero learning and no bottlenecks and, uh, delayed pain. The delayed pain is for you. Those are my most beloved people.

**[05:32](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=332s)** I don't even read the code anymore. Congratulations. Something is broken, and your users are screaming. So who you gonna call? Not yourself, because you haven't read the code. Non-critical code?

**[05:42](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=342s)** Sure. Write slop ahead. Critical code? Read every fucking line.

**[05:46](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=346s)** So two folks, same conference, day after day, talking about the one anxiety that we all feel. Should we all still be reading code in 2026? By the way, these two folks are the number six and number seven most watched YouTube videos from AI Engineer from all time.

**[06:00](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=360s)** So they're obviously representing something that we're feeling, we're talking about, and this is being the leadership track, something that folks that report to you are talking about, okay? Should they still be reading code, and what's the, what's the level of quality?

**[06:11](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=371s)** So they named the same anxiety from both ends. Uh, at this point, I probably should introduce myself. Uh, hi, I'm Alex Volkov. I'm the host of ThursdAI Podcast. It's a podcast and a newsletter.

**[06:20](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=380s)** We go live every week to talk about AI. For the past three and a half years, we've been tracking every change in AI engineering, every release from every lab, every model, and I'm also an AI evangelist with Weights & Biases and CoreWeave.

**[06:33](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=393s)** Um, what also should I tell you about myself? That I've been covering AI Engineers specifically since the first one in 2023, and oh boy, has it changed. And so you can treat this as a dispatch from the front line because all of these people now are my friends, and we constantly talk about this in the speakers room,

**[06:47](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=407s)** in the hallway track. I couldn't stop thinking about that tension. I couldn't stop thinking about that kind of disparity between the two folks, okay? And I put them both on the line, Zechner from one end, Lopopolo on the other end.

**[07:02](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=422s)** I called it a continuum, and I basically started asking people, "Hey, where are you on this line? Where... Are you a Zechner? Do you still read every line of code?

**[07:11](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=431s)** Are you a Lopopolo? Do you just YOLO and don't even look at code and think agents are good enough, et cetera?" And I [laughs] I, I got the framing wrong.

**[07:20](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=440s)** But I'll tell you about this in just a second, okay? So before this, I want you to be ki- honest with yourself. And again, if you don't write code, or let me say this, if you don't babysit your own agents, but you, you have reports that babysit agents for you, uh, think about them when you answer this,

**[07:33](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=453s)** okay? And be honest. On the Z/L Continuum,

**[07:37](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=457s)** where are you? And let's take, um, let's take by vote of hands, who here has committed code that they've never looked at before?

**[07:48](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=468s)** Amazing. Love that. Uh, who here still reads every line of code, of at least critical code? I see one cowboy over there. I love that, man. I'm gonna talk to you afterwards, okay?

**[07:57](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=477s)** I wanna understand exactly why you do this. Um,

**[08:02](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=482s)** and so who's right? Let's talk about who's right. Let's talk about where we are right now, and we start with Ryan Lopopolo. [laughs] If you get to meet Ryan over here, he is very AGI-pilled.

**[08:11](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=491s)** I think even within OpenAI, the AGI organization, Ryan is kind of like the more AGI-pilled person. Uh, if you had the chance to go downstairs and grab the AGI pills that swyx prescripted, I think Ryan had all of them. [laughs]

**[08:24](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=504s)** Uh, he works at OpenAI, where he says code is literally free.

**[08:28](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=508s)** So are tokens. Uh, it's really fun. We renamed Ryan, uh... Do you guys know the --yolo in Codex? It's kinda like the skip dangerous permissions in Claude Code.

**[08:36](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=516s)** So we renamed Ryan Lopopolo, [REDACTED:username]. He's okay with it, by the way, I asked him. So if we check his kinda side, the, the folks like him against the data, they're actually right.

**[08:48](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=528s)** The optimists are right, at least about output. This is from Faros AI. I think I'm not the only speaker at this conference who cites this essay. It's, uh, sorry, this survey.

**[08:57](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=537s)** It's new from April 2026. I think it's, uh, one of the best kinda evidence of where we're going that we can now cite, okay? Uh, 22,000 engineers were surveyed about code.

**[09:07](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=547s)** They call this the acceleration whiplash. And they're talking about, my favorite stat on here, and you can read this yourself, 861% increase in code deletion per PR. So us, together with, with AI agents, we love deleting code. [laughs]

**[09:22](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=562s)** Uh, Anthropic also said that they are shipping eight times more code per quarter than in 2025.

**[09:30](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=570s)** But is it all good code, okay? Let's play a game, and if you know the answer, you... Let me have my moment on here on stage, okay? But if you don't know the answer, let's guess.

**[09:41](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=581s)** Whose status page is this? Claude. I think [laughs] I, I hear a few answers. I think most of us guessed it. This is Claude. Uh, in fact, as you can see on the o- on the right, it was down when they took the screenshot.

**[09:55](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=595s)** It was really funny. Uh, uh, this-- Anthropic is the company that probably uses the most AI-generated code, and their status page looks like a Christmas tree. Now, I'm not here to dunk on Anthropic.

**[10:06](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=606s)** Thariq just did an incredible job back on stage, uh, talking about Claude and et cetera. Um, this may be due to scale. This may be due to the other factors.

**[10:13](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=613s)** Uh, I'm not here to dunk on them, but it just goes to show that they're not the only ones like this. Obviously, GitHub famously also suffers from a little bit of both.

**[10:20](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=620s)** Um, output does not mean stability, okay? So maybe this is a good example of what? Same essay, 31% increase in PRs merged with no review at all, human or agentic.

**[10:34](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=634s)** Don't do this. I beg of you. Don't. [laughs] It's, it... We'll talk about how to fix this in a second. So when you ship this fast and this much, something gives, and usually it's quality.

**[10:44](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=644s)** So maybe Mario's right, yeah? Maybe the bill does come due in production. Same study, 242% increase in incident per PR.

**[10:54](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=654s)** This is kind of scary. The second stat is also scary. Bugs per developer is up six times than 2025.

**[11:02](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=662s)** So even Anthropic concedes this. I don't know if you guys read the RSI essay they posted, the recursive self-improvement, where they talked about, "Hey, what does the future hold?"

**[11:14](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=674s)** They outlined two scenarios. One of them says, "Maybe the acceleration will stop, and we're gonna get used to this." They a- they say that's actually not likely to happen.

**[11:24](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=684s)** We just added this, uh, eventuality for clarity. We don't think that's likely to happen. What we think is going to happen is, uh, engineers and companies 10X-ing to 100X-ing to 1000X-ing their output and productivity, and then they say this.

**[11:38](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=698s)** "We, as we began to push more code around the organization, human code review has become a new bottleneck." They're citing Amdahl's law that shows that if you have an explosion of productivity in one area, another area g- gonna gets blocked.

**[11:53](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=713s)** And- Nobody removes the human in these organizations. In fact, careers in Anthropic and careers in OpenAI, they're still hiring humans. So nobody's removing the human, and they're both saying that human code review is still a concern.

**[12:08](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=728s)** And here's my mea culpa. I promise you I'll tell you where I got it wrong, the framing. My mea culpa is the continuum is real. The Z/L continuum is real, but it's not about the people.

**[12:17](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=737s)** It's about the tasks. The continuum is real. It's not about the people. It's about the task. Same engineer could be a Ryan Lopopolo on one piece of code and has to be Mario Zechner and read every line of other pieces of code.

**[12:35](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=755s)** Different tasks just need different proof. If we look at them closely, I obviously character- characterize them. [laughs] I've practiced this word multiple times, and I still get it wrong. Characterize them.

**[12:47](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=767s)** They're a caricature, uh, on both ends for the Z/L continuum. Uh, but if you look at them closely, what they're saying closely, they're actually not that different. Ryan's mechanism is moving attention up the layer.

**[12:58](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=778s)** He's saying humans are unreliable at catching repeated mistakes of the same type, repeatedly catching the mistakes of the same type. So when they... you do catch a mistake during the PR review, write the documentation, the linter, and the reviewer needs to remember this once, so the system will catch this type of bugs.

**[13:15](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=795s)** He's not saying don't inspect your code. He's saying inspect the system, not every line.

**[13:20](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=800s)** Mario, from the other end, is saying route by task. If it's not critical, let it rip. He said it. [laughs]

**[13:27](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=807s)** And if it's critical, you read every fucking line. How do you know what's critical? Well, his answer is easy. You read the effing code. Uh, my answer to add to this is also you ask your clankers.

**[13:38](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=818s)** They're great at looking at a large repository and telling you, and telling you, "Hey, this line is actually critical. [laughs] You should look at this area. These primitives over here are critical."

**[13:47](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=827s)** So you ask your clanker. So they agree more than I kind of gave him credit for.

**[13:53](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=833s)** And so I think at the beginning of this, the wrong question is should I still be reading code in 2026? I think the better question right now for all of us is what proof does this specific change need?

**[14:06](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=846s)** What proof does this specific change need? And so I took Mario on the left, obviously. I took Ryan on the right, and then I took a bunch of other, uh, great AI engineers, friends, some friends, uh, many of them speakers at this conference, and kind of distilled their advice down to a routing table.

**[14:22](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=862s)** And, uh, they told me, I think swyx told me on, on, on Twitter, there's gonna be one slide that I will... that people need to take a screenshot of.

**[14:29](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=869s)** It's gonna be this slide. You don't have to read it with me, but at the end, you're welcome to take a, a, a picture of this. This is the, your Monday artifact.

**[14:36](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=876s)** Routing the change where the proof needs it. Routing the change to the proof that it needs. You read every line of authentication, money movement, permissions, and irreversible data. You inspect the critical paths yourself, and then obviously you keep going.

**[14:50](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=890s)** Uh, decomposing I think is very important. The more code is getting written, the more it's hard. Your eyes are starting to glaze over a, a very long p- pull request.

**[14:59](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=899s)** So splitting into atomic reviewable PRs. You know who's good at it? Agents. They're great at decomposing code. Ask them to do it. You verify. That doesn't go away. This has been with us in the, in engineering, software engineering, and AI engineering.

**[15:11](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=911s)** It doesn't go away. Traces, evals, shadow mode. Come talk to me after, [laughs] after this talk. I don't have enough time, but shadow mode is a really cool one that I learned about preparing this talk.

**[15:19](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=919s)** And then I think the most important one is separating. Many people have the same agent that writes the code, also inspects the outputs, and writes the test. Separating is very important.

**[15:28](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=928s)** If you don't separate, it's kind of like if I came up with an exam, and then I took an exam, and then I scored myself on the exam. It's not, not really productive, right?

**[15:36](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=936s)** And then last one is engineer. Rails, observability, rollback. This is what Ryan Lopopolo talks about. Build the system that builds the system because read spends your attention once. Engineer makes the system remember,

**[15:50](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=950s)** right? And you might sitting-- m-might be sitting there and saying, "Hey, [laughs] did you hear the news, Alex? Fable is back. What about Fable? What about Mythos? Is this still relevant at this next scale of capability?"

**[16:02](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=962s)** Because when I coined the Z/L Continuum, it was only eighty-two days ago. Mythos has just been announced. We weren't sure, like, what's going on. Only the people in Anthropic got access to it.

**[16:11](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=971s)** And Derek, uh, [REDACTED:username], that was on stage from Anthropic, he said about Mythos and s- and Fable, "We used to check if Claude is doing the work right, and with Fable 5, I instead check if Claude is doing the right work."

**[16:29](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=989s)** Let it land for a second. I don't know if you read the sen- se-statement. When I read the statement, I felt like little chills at the back of my neck about the next, like, level of capability, okay?

**[16:38](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=998s)** We used to check if Claude is doing the work right. With Fable, we check if Claude is doing the right work.

**[16:44](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1004s)** And our favorite senpai, who recently joined Anthropic and is getting unnecessary heat on Twitter, uh, said this. Uh, Andrej Karpathy has said, "It's never felt so tempting to stop looking at code at all.

**[16:56](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1016s)** But don't do this in production." Senpai is great for the sole reason... Do you guys know the sentence, uh, this meeting could have been an email? So [laughs] this presentation could have been Andrej Karpathy's one sentence, okay?

**[17:08](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1028s)** He's naming the anxiety from both ends. It's never been so tempting to stop looking at code. Don't do this in production, even with Fable.

**[17:17](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1037s)** And so if you guys noticed, uh, I have a little thingy here.

**[17:22](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1042s)** This. Uh, it's so white you can see my little, uh, laser pointer. Do you guys see the arrow, the capability drift arrow? This thing? [laughs] When I wrote the continuum, I realized that it, it's only a temporary place and time.

**[17:37](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1057s)** Capability increases move us towards Lopopolo. So we're gonna talk about capability increases as well because the review layer moves. If yesterday we inspected the outputs and this, we read the code, uh, and today we inspect the task direction and kind of like direct it to the right proof, maybe tomorrow we're inspecting the loops.

**[17:56](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1076s)** Capability drift changes where proof belongs. It doesn't remove the requirement of proof.

**[18:02](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1082s)** Talking about loops, is that the next primitive? I think most of this conference, I think the zeitgeist for this one is going to be, is token factories and co-factor is real, and is loops is a real thing that I need to be doing at this point.

**[18:14](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1094s)** By raising of hands, who here heard of loops? Keep your hands up please, and take them down if you are not running loops right now and you have no idea what they are.

**[18:24](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1104s)** There's a good perception... There's a good, uh, number of people here who heard about loops, and they started with both these folks, Peter Steinberger, creator of Open Cloud, uh, OpenClaw, and now is OpenAI, and, uh, Boris Cherny.

**[18:36](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1116s)** And pretty much within the span of two days, both of them started talking about loops that became kind of the zeitgeist. And loops are moving us from prompting each turn to designing the system that writes the actual prompts.

**[18:48](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1128s)** By the way, do you guys know what's common between these guys and what's different between me and these guys? Their tokens are free. So when they talk about loops and their tokens are free, uh, they're not telling you, "Hey, you should be doing this right now specifically."

**[19:02](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1142s)** But because they work at bigger labs, you can treat them as kind of a lighthouse that's pointing where we're all going, kind of like, uh, Gretzky's skate where the puck is going to be.

**[19:10](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1150s)** They're gonna tell us what, uh, all of our enterprises are gonna get, get up on. And if it's, if it's loops, then let me g- at least give you a TLDR, okay?

**[19:19](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1159s)** Loops are basically fancy cron jobs that run on a schedule, but what they do is they discover a task and kind of start writing a prompt for this task from the plan.

**[19:27](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1167s)** They run the plan, they execute, and most importantly for my talk here, they verify themselves, and if it doesn't work, they try again. So an agent that loops grades its own work against a goal with less human intervention.

**[19:40](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1180s)** But if the builder grades itself, you didn't remove the review, you hid it. Okay? This, this connects to my routing table. This comes from Addy Osmani recently at Google.

**[19:50](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1190s)** He's also at this conference, a great engineer. Uh, he said, "If, if I wro- if I wasn't reviewing the code myself or relied entirely on automated loops to fix my code, let's say a bug comes up in Jira and my loop picks it up and starts fixing this, my product quality would suffer.

**[20:05](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1205s)** I'd likely end up in a downward spiral, digging myself into a deeper hole." So again, loops don't remove judgment, but they do raise the stakes on where you put it.

**[20:15](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1215s)** So what about the future, folks? Nobody fucking knows. Anthropic did not know that Claude Code is gonna explode on them and this is gonna be a billion-dollar product. Uh, nobody knew the coding agents and harness are gonna be the generalized agent, and now everybody's pursuing them, folks at OpenAI with Codex, Elon with, with Grok Code, uh, Google

**[20:37](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1237s)** with, with Antigravity. Model capability is jumping at an insane pace, and what I implore and to tell you here is that flexibility is required. You need to keep... be nimble to keep up with, with the trends.

**[20:50](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1250s)** This is why you're the engineer. And by the way, I told some folks here about my podcast, ThursdAI News. If you want to keep tracking where that line moves, feel free to scan this QR code, join a, uh, a, you know, newsletter, et cetera.

**[21:02](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1262s)** Um, and I'll leave you with this, because it's my time, I'll leave you with this. Not every line in 2026 needs your eyes.

**[21:11](https://www.youtube.com/watch?v=ZpK5PWX2YRM&t=1271s)** Every system still needs your judgment. Thank you. [audience applauding] [outro music]
