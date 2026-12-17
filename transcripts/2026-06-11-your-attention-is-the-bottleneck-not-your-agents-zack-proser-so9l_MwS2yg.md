---
title: "Your Attention Is the Bottleneck, Not Your Agents — Zack Proser, WorkOS"
video_id: "so9l_MwS2yg"
url: "https://www.youtube.com/watch?v=so9l_MwS2yg"
upload_date: "2026-06-11"
date_precision: "exact"
duration: "25:17"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5609
---

# Your Attention Is the Bottleneck, Not Your Agents — Zack Proser, WorkOS

[Watch on YouTube](https://www.youtube.com/watch?v=so9l_MwS2yg) · uploaded 2026-06-11 · 25:17 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/so9l_MwS2yg-your-attention-is-bottleneck-not-your-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=so9l_MwS2yg&t=0s)** [upbeat music] Hey everyone, uh, I'm Zack.

**[00:16](https://www.youtube.com/watch?v=so9l_MwS2yg&t=16s)** I work at WorkOS. Thanks for coming. Uh, WorkOS is, um, provides drop-in APIs that allow you to take your software and go up market and sell larger deals to enterprises.

**[00:26](https://www.youtube.com/watch?v=so9l_MwS2yg&t=26s)** Uh, but what I'm gonna talk about now is, um, sort of the way that I'm finding to try and maintain balance with all the insane new tools that we're getting every day.

**[00:35](https://www.youtube.com/watch?v=so9l_MwS2yg&t=35s)** So show of hands if anyone is, uh, AI coding with agents lately and feels a little bit like this. And yeah, despite, you know, getting more done than ever before, like, you're completely fried at the end of the day, right?

**[00:46](https://www.youtube.com/watch?v=so9l_MwS2yg&t=46s)** And, like, adrenaline dumping constantly. So this has been my experience, and, uh, I've noticed that some of the worst of it is, like, the context switching was always super expensive for me, and now it's, it's worse than ever before, right?

**[00:56](https://www.youtube.com/watch?v=so9l_MwS2yg&t=56s)** So I think a lot of us are feeling this way, um, like the, the tools are, are, like, insanely powerful, and our skills are more in demand than ever before, and yet we're, like, exhausted by 11:00 a.m.

**[01:07](https://www.youtube.com/watch?v=so9l_MwS2yg&t=67s)** So I'll, I'll make this concrete with a recent story. I was working-- I'm on the Applied AI team at WorkOS. I was building a Slack bot that kind of democratized uniform blogging for everybody, so that anybody that even if they've never written a blog post before, can come into a Slack channel, make a simple request, and get

**[01:23](https://www.youtube.com/watch?v=so9l_MwS2yg&t=83s)** a uniform blog post that does everything the correct way, right? And there was a bug that one of my colleagues reported that said, "Hey, we need to use sentence case," and the sentence case, uh, pass right now is mangling some of our acronyms like SCIM and SSO.

**[01:37](https://www.youtube.com/watch?v=so9l_MwS2yg&t=97s)** So normally I'd be living in that kind of window hell that I just showed you, and, um, instead, this time I made a very minor change that ended up being super impactful.

**[01:46](https://www.youtube.com/watch?v=so9l_MwS2yg&t=106s)** So I gave Claude Code, which is my current, like, preferred aperture for working, the ability to read and write to Slack as well, and it already had my Linear ticket access.

**[01:55](https://www.youtube.com/watch?v=so9l_MwS2yg&t=115s)** And so I told it, "You need to fix this, and then you also need to verify your own work, and don't stop until you've done that." And so roughly this is what it looked like.

**[02:04](https://www.youtube.com/watch?v=so9l_MwS2yg&t=124s)** If my terminal's on the left, you know, I ran Claude and I said, "Fix the sentence case enforcer, it's mangling acronyms." And so it went and did that, and because it had an MCP connection to Slack, it, it fired it into this blog post channel.

**[02:17](https://www.youtube.com/watch?v=so9l_MwS2yg&t=137s)** And then the BlogBot that it's working on, you know, it's sitting in that code base on my-- in my working directory, picked it up and ran all the way through and got to the step that was relevant.

**[02:25](https://www.youtube.com/watch?v=so9l_MwS2yg&t=145s)** And then Claude verified the access and, uh, the, the outcome and then said, "Okay, now I have, uh, definitively fixed this bug." So when I came back to it, I came back to, um, a c-completed loop that was-- had been fixed, and I didn't have to tell it, "Hey, this part's still broken."

**[02:42](https://www.youtube.com/watch?v=so9l_MwS2yg&t=162s)** So that felt incredible and I, and I think that that's, uh, an important part of what we're going to all build into our toolkit, and we already are. Um, but it also scared me because I realized that there's like, there's n- there's nothing-- there's no ceiling to this, right?

**[02:56](https://www.youtube.com/watch?v=so9l_MwS2yg&t=176s)** So the tools are nuclear now, and our nervous system is still relatively ancient, and so the thing that I'm thinking about recently is, is how do I find my own kind of developer d- balance in this, this world, right?

**[03:06](https://www.youtube.com/watch?v=so9l_MwS2yg&t=186s)** So why not just stack that same, uh, process? Why not use that harness and just fix 150 bugs every day at work? Uh, well, you know, the agents can kinda do that, especially if you give them enough context, if you give them the right, uh, verification criteria, if you give them the tools to verify their own work.

**[03:22](https://www.youtube.com/watch?v=so9l_MwS2yg&t=202s)** But at the end of the day, like, I can't actually sit on top of all of that and make sure that the quality is there, and also show up the next day for, like, another eight-hour work session and not be completely destroyed.

**[03:34](https://www.youtube.com/watch?v=so9l_MwS2yg&t=214s)** So what I think I'm finding, and I think a l- a lot of other folks I've been talking to recently are finding, is that, uh, the agents are not the bottleneck now, and I think that's going to increasingly be the case, but we are.

**[03:44](https://www.youtube.com/watch?v=so9l_MwS2yg&t=224s)** So agents can scale infinitely, especially now that they're made available as of last night via Claude API. Um, you can give them verification criteria and the tools that they need in order to match that criteria, but our attention is still, you know, in meat space, if you will, and it still degrades under load.

**[04:00](https://www.youtube.com/watch?v=so9l_MwS2yg&t=240s)** It's, it's still the hard constraint, essentially. Uh, and this is something that's not just me and not just you, everyone that just raised their hand at the beginning of this talk feeling it.

**[04:09](https://www.youtube.com/watch?v=so9l_MwS2yg&t=249s)** Um, as Simon Willison said recently, like last week, that he fires up four parallel agents and he's wiped out by 11:00 a.m. And so he suggests that all of us finding our own individual, uh, balance and, and sort of our personal limits is now something that we all need to do on our own.

**[04:24](https://www.youtube.com/watch?v=so9l_MwS2yg&t=264s)** I'm definitely seeing this also on the Applied AI team. So, uh, here's a couple of tips and tricks or things that I've used l- uh, recently and found success with, and so I'll share them.

**[04:33](https://www.youtube.com/watch?v=so9l_MwS2yg&t=273s)** Some of them I'm sure you've already seen. Um, so we essentially need to bring the human developer into balance with this new way of working because now that we have these like hyper-charged tools, it's faster than ever to burn yourself out, especially if you just scale linearly in terms of your-- what you're taking on and at work

**[04:49](https://www.youtube.com/watch?v=so9l_MwS2yg&t=289s)** and what you're, you're outputting. And so see, um, the way that I'm sort of breaking it down in my mind is that agents are gonna do better in terms of infinitely scaling, uh, looping infinitely until they have, uh, reached the criteria you've given them.

**[05:02](https://www.youtube.com/watch?v=so9l_MwS2yg&t=302s)** Um, but we still have judgment, taste, knowing that something is actually solved, knowing that the, the criterion is actually met in, in, uh, in terms of human needs and business needs.

**[05:12](https://www.youtube.com/watch?v=so9l_MwS2yg&t=312s)** And so this is kind of an early breakdown of the stack that I'm seeing. So the first I'm calling signal layers, for lack of a better word, and I'll, I'll develop that a little bit in a second.

**[05:21](https://www.youtube.com/watch?v=so9l_MwS2yg&t=321s)** Uh, the second is voice-first flows. I've been doing voice fir-first coding now for about a year and a half, and it's been life-changing. Um, and then remote control, which is becoming more and more recent, um, m- more applicable, and I think we're gonna start seeing it everywhere.

**[05:34](https://www.youtube.com/watch?v=so9l_MwS2yg&t=334s)** Right now it's sort of a Claude Code specific thing. And then the system improving itself. So, um, changing just minimal things about the way that you work and the way that you store your own message history even can enable incredibly powerful passes now that you have agents that can rip through all that, um, material in seconds and

**[05:52](https://www.youtube.com/watch?v=so9l_MwS2yg&t=352s)** find patterns for you on a loop without you even needing to remember to do it. So let's take a quick look at what each of these, uh, what I mean by this.

**[05:59](https://www.youtube.com/watch?v=so9l_MwS2yg&t=359s)** So calling back to the, the bug that I showed you that I fixed and had Claude do it. Um, my problem is that if I were to go and go comb through Slack myself, uh, it's like 80% guaranteed that I'm gonna get distracted by some other thread.

**[06:13](https://www.youtube.com/watch?v=so9l_MwS2yg&t=373s)** I'm gonna find something else, or somebody's gonna have a new ask for me, and that's gonna kind of pull me off task. And so instead, I had Claude Code, um, be able to read my Slack and do it on a loop so that it can see are there @ mentions, are there DMs, are there actually, like, high

**[06:28](https://www.youtube.com/watch?v=so9l_MwS2yg&t=388s)** priority asks that need to be actioned? Meanwhile, it's al-al-always had access to my Linear via MCP, and so it can deduplicate asks and find the real tickets. And this is just enough of a sort of facade for me to allow me to continue to focus and maintain my attention on the things that are the key for me

**[06:45](https://www.youtube.com/watch?v=so9l_MwS2yg&t=405s)** to be able to do as the human developer. Uh, and I think that there's a ton of tools that are coming out that we're all seeing here too that are gonna make this kind of like, um, just a bespoke experience wherever you wanna work.

**[06:56](https://www.youtube.com/watch?v=so9l_MwS2yg&t=416s)** Um, but it's sort of about managing the now extra insane levels of traffic and pinging and, and noise that we're all gonna deal with. The second is just voice-first flows, like another, um, just nudge if you haven't tried this yet.

**[07:07](https://www.youtube.com/watch?v=so9l_MwS2yg&t=427s)** Uh, highly recommend it. I'm a person that loved to type. I've grown up typing since I was [REDACTED:age]. I think at my best I was hitting 90 words per minute in a weird non-standard way with my, uh, giant sausage fingers.

**[07:18](https://www.youtube.com/watch?v=so9l_MwS2yg&t=438s)** But now with, uh, voice-first tools, um, it's significantly faster. I regularly hit, like, 184 words per minute on a, on a given day. And what that enables is not just speaking into one thing quickly and, and having it done, you know, faster.

**[07:34](https://www.youtube.com/watch?v=so9l_MwS2yg&t=454s)** It enables kind of parallel workflows, right? So imagine if at the top I'm a developer who's speaking across three different Cursor windows or into Codex, and then also into Claude across multiple tabs, and because it's 184 words per minute, they're now off and running while a traditional developer is still typing in their first prompt.

**[07:53](https://www.youtube.com/watch?v=so9l_MwS2yg&t=473s)** Um, and I think that if you consider, you know, that, that small things grow quickly, right, in, in terms of software, what d- how does this compound over the course of a year or two, three years of working?

**[08:03](https://www.youtube.com/watch?v=so9l_MwS2yg&t=483s)** Um, and this has been really key for me because, uh, as I get more and more comfortable with voice flows, it also enables what I'm gonna show next, which is spending less and less time at your actual desk while still getting work done.

**[08:15](https://www.youtube.com/watch?v=so9l_MwS2yg&t=495s)** The next is remote control. Right now this is kind of, um, a Claude Code specific thing, but I expect that's going to rapidly change. So before we go look at exactly what that means in the Claude ecosystem, um, we'll just talk-- touch on the shower principle.

**[08:27](https://www.youtube.com/watch?v=so9l_MwS2yg&t=507s)** I'm sure everyone has heard about this before. The basic idea is that there's two modes of thinking. If you're hardcore focused in your IDE and you're typing and you're searching for symbols, you're likely in focus mode.

**[08:37](https://www.youtube.com/watch?v=so9l_MwS2yg&t=517s)** You likely have a very clear bru-blueprint in your mind of what you're trying to build and how you wanna do it. And that focus is excellent for getting something over the line and building something exactly the way you want.

**[08:47](https://www.youtube.com/watch?v=so9l_MwS2yg&t=527s)** But it's, um, also ideal for having blind spots and missing what you need, uh, creative solutions to things and, and increasing your inhibitions. Um, but paradoxically, when you get up and walk away and you start playing with your dog or, or walking your kids to the park or taking a shower, you, uh, it's like there's a flash

**[09:03](https://www.youtube.com/watch?v=so9l_MwS2yg&t=543s)** of insight and you get the fully formed solution. And the, the thesis, the, the shower principle is that basically your subconscious is always churning on these hard problems. And so as soon as you walk away and kind of open the aperture and lower your inhibitions, diffuse mode allows you to see, you know, more creative solutions quickly.

**[09:21](https://www.youtube.com/watch?v=so9l_MwS2yg&t=561s)** And the key thing I wanna stress here is that we've always had this and there's been, you know, hundreds of books written about it and we've all talked about it for decades.

**[09:28](https://www.youtube.com/watch?v=so9l_MwS2yg&t=568s)** But it used to mean that diffuse mode and walking away from your desk meant stopping work, and that is no longer the case, especially with things like remote control.

**[09:37](https://www.youtube.com/watch?v=so9l_MwS2yg&t=577s)** So what remote control means in the-- Let's just take the Claude Code ecosystem example. If I'm starting a Claude Code session and I pass the remote control flag or I run remote control or I have in my config enable rem-remote control, then I can start at my desk.

**[09:49](https://www.youtube.com/watch?v=so9l_MwS2yg&t=589s)** It's running on my dev machine. It has access to, you know, the file system, et cetera. But then as soon as I, uh, pull up Claude on my phone on a different network, CDMA, off the Wi-Fi from my house, like, you know, miles away in the trail, I can still see that session and I can still talk

**[10:04](https://www.youtube.com/watch?v=so9l_MwS2yg&t=604s)** to it and send messages and poke it. And that's incredibly powerful because I get my best ideas and all the solutions as soon as I've walked away from the desk.

**[10:12](https://www.youtube.com/watch?v=so9l_MwS2yg&t=612s)** And so what this enables now is, uh, and what I'm gonna propose that enables is, um, starting your day in focus mode, getting everything loaded up that you need to do that's super important, and then, uh, getting your agents churning, making sure work is proceeding the way that you want, and then leaving the desk, reducing your RSI

**[10:31](https://www.youtube.com/watch?v=so9l_MwS2yg&t=631s)** and the n-number of, like, physical injuries you're getting from sitting in the same position all day, and going and taking a walk, but still being super productive. And I have done a ton of experiments with this, and I even filmed a 32-minute film last year, like, proving that you can do this and review PRs from your phone

**[10:46](https://www.youtube.com/watch?v=so9l_MwS2yg&t=646s)** in the woods. Um, so I'm, I'm not just blowing sunshine. Like it's, it's possible. Um, and the really nice thing about it is that when you talk to that session through your phone, uh, that s- the session on Claude Code is still running on your machine, still has access to do whatever it needs.

**[11:02](https://www.youtube.com/watch?v=so9l_MwS2yg&t=662s)** If you have some genius idea of, like, this is the design that's gonna nail it, then you just fire that back. You don't have to remember to do it when you get back to your desk.

**[11:09](https://www.youtube.com/watch?v=so9l_MwS2yg&t=669s)** You're gonna come back to it having already been applied. So of course, in order to do this, I, I often say that speed requires safety. And so there's levels of doing this and having verification and, and now with new tools coming online, like not only Chrome use, but also computer use for agents, um, this is going to

**[11:26](https://www.youtube.com/watch?v=so9l_MwS2yg&t=686s)** get more sophisticated. Uh, the gate one is like the minimal lint and build and unit test, right? Let the agents with hooks, um, every single time verify their own work at the code level to make sure nothing's broken.

**[11:38](https://www.youtube.com/watch?v=so9l_MwS2yg&t=698s)** You know, gate two is when you tell, uh, the Claude Code that you must verify your own work with the browser, click through it, and sh-ensure that you haven't broken login, for example.

**[11:47](https://www.youtube.com/watch?v=so9l_MwS2yg&t=707s)** Um, three is closer to, like, constitutional AI in the, in the way that, um, Anthropic kind of conceives of it, where they're talking about there's a constitution of what you must do, and another agent will kind of come and verify that you did that correctly, otherwise give you feedback that you need to action.

**[12:03](https://www.youtube.com/watch?v=so9l_MwS2yg&t=723s)** Um, and so taking all this together, how does this actually change a working software developer's day? Uh, so like I said before, I propose like, uh, a deep focus session in the beginning of the day.

**[12:13](https://www.youtube.com/watch?v=so9l_MwS2yg&t=733s)** You might go through all the backlog tasks in GitHub, the software development life cycle chores that you need to q- queue up, fire those all into Codex, start working on the features you really care about in, um, in an IDE perhaps, or in Claude Code.

**[12:25](https://www.youtube.com/watch?v=so9l_MwS2yg&t=745s)** And then essentially you walk away, uh, after getting them kinda going on their, the work tracks that you've identified for that day because you have access to them on your phone.

**[12:34](https://www.youtube.com/watch?v=so9l_MwS2yg&t=754s)** So even when you're out wandering around on, on the EDGE or on LTE, you can, uh, fire messages back to them, and you can start reviewing the PRs as they come through on your phone.

**[12:44](https://www.youtube.com/watch?v=so9l_MwS2yg&t=764s)** And now a- again, because agents are, are-- We haven't quite found the LLM wall. Like with Opus 4.6, it's quite reasonable to leave a natural language comment on a PR in GitHub Mobile [REDACTED:username] or @, you know, Cursor Agent or [REDACTED:username] and say, "This needs to change."

**[12:59](https://www.youtube.com/watch?v=so9l_MwS2yg&t=779s)** And most of the time it's gonna get it right. Um, and so this kind of enables this complete loop where you're actually spending less and less time away from your desk, uh, uh, less and less time at your desk.

**[13:09](https://www.youtube.com/watch?v=so9l_MwS2yg&t=789s)** You're spending less and less time injuring yourself, your wrists, your hands, um, and you're getting oxygen when you're-- getting better ideas when you're out walking around, but you're still in the loop, and you're still directing work forward and making progress.

**[13:22](https://www.youtube.com/watch?v=so9l_MwS2yg&t=802s)** So, um, I'll just quickly show that a, a key learning that I've found in, in doing this kind of as an experiment is that, uh, if you just use the tools on your own, like in the beginning of, of the week, um, Monday feels amazing.

**[13:35](https://www.youtube.com/watch?v=so9l_MwS2yg&t=815s)** I can rip through a ton of work. Tuesday feels the same. Now I got a bunch of random asks in the middle of the week that kind of threw me off course, and, and then by Friday I'm completely wasted, and I don't remember what the hell I did.

**[13:45](https://www.youtube.com/watch?v=so9l_MwS2yg&t=825s)** And, uh, I know that work shipped, but it's all disorganized. Uh, as my, uh, illustrious colleague who's with us here, Nick, reminded me, all of Claude Code's conversations are saved locally in JSONL files.

**[13:57](https://www.youtube.com/watch?v=so9l_MwS2yg&t=837s)** And what that enables you to do, um, is to start working smarter and have a scheduled pass where your agent goes back and reviews your own conversations with it at the end of every week, at the end of every day if you want, and say, "Look for the patterns where you had to do a significant amount of

**[14:14](https://www.youtube.com/watch?v=so9l_MwS2yg&t=854s)** spending thinking tokens to get something right, or you and I had to go back and forth and eliminate ambiguity in order to get a task done correctly and figure out the skills that are missing.

**[14:24](https://www.youtube.com/watch?v=so9l_MwS2yg&t=864s)** What's the delta for if you had these tools, this MCP server or these skills? How could we tighten that loop so that doesn't happen next week?" And then this is a way in which just by working regularly with your own tools, your entire system or your entire harness can start to get smarter.

**[14:40](https://www.youtube.com/watch?v=so9l_MwS2yg&t=880s)** Um, there is a built-in skill in Claude Code now to not only build its own skills, but evaluate skills, improve skills, and take natural language prompt and just create bespoke skills that you need.

**[14:51](https://www.youtube.com/watch?v=so9l_MwS2yg&t=891s)** Um, so highly recommend doing that, and then tightening that loop so that you can s- still get your work done, still deliver what you need to at work, but spend less and less time at your desk.

**[14:59](https://www.youtube.com/watch?v=so9l_MwS2yg&t=899s)** And so what that starts to look like is you're working, you're still paying attention through your main preferred aperture, whatever it is, maybe it's Zed, maybe it's Cursor, maybe it's Claude Code in the terminal, but the patterns are being built up because you're not trashing all of the context that you're building up while working.

**[15:15](https://www.youtube.com/watch?v=so9l_MwS2yg&t=915s)** So you're treating all of those sessions as gold, which they are, because a single pass with Opus 4.6 can reveal a ton of skills that if we had this next week, I can do this way more efficiently, way more quickly in a way more, um, reliable manner.

**[15:30](https://www.youtube.com/watch?v=so9l_MwS2yg&t=930s)** Uh, last thing I'll just share for, um, for giggles. Uh, I love, um, my Oura Ring, and one of the first things I did was connect it via MCP.

**[15:38](https://www.youtube.com/watch?v=so9l_MwS2yg&t=938s)** There's a, a couple of GitHub projects that enable you to do that, and then I gave it to Claude. And so, uh, when I'm arguing with Claude about a project, there, there are times he will literally come back and say, uh, "You didn't sleep last night, and so we're gonna tackle the first part of this, and we're

**[15:51](https://www.youtube.com/watch?v=so9l_MwS2yg&t=951s)** not gonna do the rest of it, and you're gonna do it tomorrow." And I tell him, "The hell with you. You're a machine. Do what I want," and I just do it anyway.

**[15:57](https://www.youtube.com/watch?v=so9l_MwS2yg&t=957s)** But at least I thought about taking a break. Um, and so, uh, this, this is kind of a fun thing too, but I, I do think there is something to this as well, uh, where you start to actually look at your work holistically, not, not just in terms of the conversations you're having with which colleagues, um, your

**[16:13](https://www.youtube.com/watch?v=so9l_MwS2yg&t=973s)** tickets and everything, the skills that you have, but then also the condition of your body. What times are you able to focus the best? How much sleep are you getting?

**[16:21](https://www.youtube.com/watch?v=so9l_MwS2yg&t=981s)** Um, and I think this is super important because if we just kinda do this mindlessly, the default path is going to be burnout, but now burnout turbo, like super fast and easier than ever, uh, enabled by LLMs, right?

**[16:34](https://www.youtube.com/watch?v=so9l_MwS2yg&t=994s)** Um, whereas the intentional path is a little bit more like, how do I preserve myself, still do my best work, and direct, uh, agents to do the minutia for me while I'm still responsible for the quality and the review and, and actually shipping?

**[16:47](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1007s)** Um, so, uh, if you find any of this interesting, I would recommend try, uh, building one signal layer. It can be as simple, uh, as just plugging in Slack or Linear or whatever you find to be the highest, um, cost context switch for you into your preferred pane of glass that you're working with.

**[17:03](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1023s)** Add some verification gates you don't have. For Chrome-- for, for, uh, uh, Claude Code, it's as simple as passing --chrome now and giving it access to its own browser.

**[17:12](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1032s)** And then with the margin that you get back, use that to go to eat a picnic in the park alone, right? Or go on a walk, or, you know, play with your dog or whatever the case may be.

**[17:21](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1041s)** So yeah, the tool, the tools are nuclear now. Um, our nervous systems are still ancient. And so what I'm thinking about these days is trying to find some developer balance.

**[17:28](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1048s)** Hope that was helpful. [audience clapping] Thank you so much. Any questions? Yes.

**[17:36](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1056s)** Yeah. So I guess I'm somewhat early in my career-

**[17:40](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1060s)** Uh-huh

**[17:40](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1060s)** ... and that means skill development is also very important.

**[17:43](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1063s)** Yep.

**[17:43](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1063s)** And, um, also doing deep work and-- or at least, like, you know, I learned to program by doing a lot of deep work, getting into, running into issues-

**[17:52](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1072s)** Yep

**[17:52](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1072s)** ... and, um, and big-- overcoming those hurdles.

**[17:56](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1076s)** Totally.

**[17:57](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1077s)** Um, it sort of-- And, and I'm also super on board with this new flow of working, but it sort of almost felt like I-

**[18:07](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1087s)** It's been a skill deficit and, like, it's ma-made it harder to learn. So have you found a balance for that where, uh, yet you can still push forward in, I don't know, skill, but, um, while getting the benefits of this approach?

**[18:21](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1101s)** Yeah, excellent question. So to repeat in case it's not recorded, um, the question is basically, if I'm early in my career, uh, this is all like skill advancement, but then how do I actually do the hard skill development?

**[18:31](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1111s)** And it's-- my fear is almost that this could kind of take it away from me, right? And how do I manage that or maintain it? The way I think about that is the best piece of advice I saw for that was basically don't use AI to do something that you don't know how to do already.

**[18:44](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1124s)** Um, so I'm shipping like TypeScript systems and RAG systems and, and doing AWS deployments because I used to do that the hard way for many, many years. And so like I have that [REDACTED:physical_attribute], um, those [REDACTED:physical_attribute] and like [REDACTED:physical_attribute] of doing it, and I can immediately catch Claude, for example, and, um, and say like, "No,

**[19:03](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1143s)** that's insane. We're not doing that," um, the second it says something that's a hallucination or is not a good idea because I've spent that time building that up. I think you should absolutely still do that.

**[19:11](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1151s)** I think you should go deep on those things, and I think it's even possible with LLMs and AI to go deeper faster and to s- even say like, "Test me.

**[19:18](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1158s)** Where do I-- where am I missing this?" And like, my mental model here is still murky. So highly recommend doing that. Like build some of those skills, still code some stuff by hand, figure out what's painful about it.

**[19:27](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1167s)** But then once you start to develop those skills and you have confidence in them, then it's okay to ki- if you've shipped a ton of Ruby apps, it might be okay to start shipping Ruby apps faster with LLMs and Claude.

**[19:38](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1178s)** Um-

**[19:38](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1178s)** Yeah. So like only delegate code you're qualified to review or what is-

**[19:41](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1181s)** I, I would. If I w- if my focus is kind of like skilling up and making sure that I'm on a solid foundation, yeah, I would recommend that. Um, and I would also say don't get discouraged because in the past when I was coming up and learning, like I didn't know the names of the things that I

**[19:54](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1194s)** didn't know, so I couldn't ask, you know? And now you can kind of ask and go faster and deeper on it. It's almost like if you're more honest with yourself about, "I don't know this," you can go faster, and I st- I still think there's a super bright future for that.

**[20:05](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1205s)** So yeah. Great question.

**[20:07](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1207s)** Thanks.

**[20:07](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1207s)** Yep.

**[20:08](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1208s)** Yeah. So you talked about getting Claude to look at your own chat history with all those JSONL files. Uh, I, I've tried stuff like that, and like a problem I found is that, like, those JSONL files are not really meant for AI consumption.

**[20:19](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1219s)** They get really long. There's a lot of junk in there. Do you just point Claude straight at it, or do you have some kind of intermediary step where there's something that parses that into a more amenable format?

**[20:29](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1229s)** Yeah, that's a great question. I mean, I have just pointed it at it before. Uh, the question is, how do you ha-handle Claude going back and reviewing, doing aggregate kind of analysis on JSONL files if they're super gross and not meant for AI consumption?

**[20:40](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1240s)** Um, I have had success just pointing it at it, but the other thing you can do is use hooks so that at the end of every coding session, you can say, "Save the key bits that we talked about, and especially highlight where we struggled or where we spent a lot of extra time, and put them in a

**[20:52](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1252s)** separate, uh, data store." So it could be Obsidian, could be a flat file of Markdown for that week, could be just a simple archive, right? And then you run your, your analysis at the end of the week on that.

**[21:02](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1262s)** And are you using AI or just something deterministic?

**[21:04](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1264s)** Uh, well, it would be, it would be used, like for example, I would do it with Claude hooks, and so it would be like at the end of each one of these sessions or when I say that this is done or we merge the PR, that would be the trigger.

**[21:14](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1274s)** Yeah, but how do you determine which are the bits to save?

**[21:16](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1276s)** Uh, you could just tell it in the prompt, basically. You could say like, "Look specifically for things that-

**[21:21](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1281s)** It would be an AI prompt?

**[21:22](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1282s)** Yeah, yeah. It would be an AI prompt to say like, "You're specifically look, on the hunt for things that, uh, we could make more efficient in the future," or, or indications of struggle and churn.

**[21:30](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1290s)** Yep.

**[21:31](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1291s)** Do you also make, uh, make use of nighttime, like a, like a night shift for your, for your agent?

**[21:35](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1295s)** I do. I have ex-- uh, the question is, do you make use of night shift for agent? I've been experimenting with OpenClaw. Um, so I do that with, uh, cron jobs, and I have like some, uh, uh, doing some content for me.

**[21:45](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1305s)** Um, then I wake up in the morning, kind of review it and freak out and scream at it, and then eventually merge like a, a small percentage of them.

**[21:51](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1311s)** Um, I'd like to get to the point where with like better systems and verification that's like churning through. I think the thing I'm gonna end up s-settling on is gonna be Linear tickets for everything, subtasks for bugs and for feature requests, and then marking tickets with a tag that says agent ready, and then having a loop that's

**[22:08](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1328s)** literally going every fifteen minutes, all day long and all night long, churning through personal and, uh, earmuffs, company work too.

**[22:16](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1336s)** Hi. Um, do you let your agents, um, speak back to you, or do you read it? If it's very verbose, what do you do? Because obviously reading is faster than, than speaking.

**[22:27](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1347s)** Yeah, great question. Uh, the question is, do you let your agents speak back to you in terms of voice, um, in terms of speed and everything? I actually do all of that.

**[22:34](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1354s)** I, I have-- if I'm working most of the time with Claude Code, I'm speaking to it, and then it's writing back to me, and I'm reading it. Um, but I s- do a lot of work just in like OpenAI's advanced voice mode.

**[22:44](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1364s)** That's one of my favorite things about that, ChatGPT, and it's one of the only reasons I would use ChatGPT over Claude. And I'll go for a walk for two hours, and I'll like brain dump and talk back and forth and sharpen an idea and then say at the end of that, "Okay, now make this a succinct transcript

**[22:58](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1378s)** or architecture that I can paste."

**[23:00](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1380s)** That's stuck at four point one, right? That's GPT-4.1.

**[23:03](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1383s)** Uh, I think it's-- I, I can talk to-- But even that is quite, you know, intelligent enough to have like a-- I've had,

**[23:09](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1389s)** you know, conversations of arguable quality with it before. Um, but I, uh, there's also the voice space is moving so quickly that even last night I found one that, like, there's an open source Ghost Pepper that's basically Wispr Flow.

**[23:21](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1401s)** It's local only and doesn't use an API. I think there's like a tremendous amount of ability. I, I have OpenClaw on Twilio, so at night I can ask for the call and as opposed to it reading to me, and then I can talk to it and say, "This is what I want you to do tomorrow."

**[23:33](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1413s)** Um, yeah, I find, I find general voice is super efficient. Yeah.

**[23:37](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1417s)** Thank you.

**[23:38](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1418s)** Yep. Yes, sir.

**[23:39](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1419s)** Uh, do you do every kind of work with that? So I, I've had similar workflows, and I found it works really nicely when you're doing like small bugs or UI fixes and stuff like that, and I can, you know, do many things in parallel.

**[23:50](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1430s)** But then when I have a more chunky feature, you know, something that needs to touch the back end, database, front end, that changes like the way the application work or refactor, it, it feels like it grinds all of that to a halt, and I'm not able to parallelize anymore-

**[24:02](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1442s)** Yeah

**[24:02](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1442s)** ... 'cause I need my focus. Are, are you able to work on that sort of like more chunky task yourself?

**[24:06](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1446s)** Yeah, I think, uh, I think that's a great question. I think everyone's struggling with that. The question is, th- you know, these flows work really, really well for discrete bite-sized tasks, and I, I agree with that.

**[24:13](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1453s)** And then how do you do bigger, chunkier ones that are like, it's gonna touch the entire stack? It's gonna, you know, an entire new feature for like a distributed cloud system.

**[24:21](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1461s)** Um, where my mind goes for that is, is Git worktrees first of all, so the agents can run in truly in parallel without stepping on each other's work, and then agent teams, um, with really clearly defined prompts.

**[24:31](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1471s)** And then again, that makes the verification gates and the unit tests, um, even more important. And then kind of, you know, continuous integration, getting to the point where I'm constantly testing the application.

**[24:41](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1481s)** They're constantly building against a spec. I'm flowing back my insults and rage and, you know, into the system, and then it's like fixing it as we go. Um, I think that's gonna keep evolving though, and I, I imagine that as models get better, there's gonna be more and more complete harnesses to make that more reliable.

**[24:58](https://www.youtube.com/watch?v=so9l_MwS2yg&t=1498s)** Yeah. That's a great question. All right. Thank you so much. [outro music]
