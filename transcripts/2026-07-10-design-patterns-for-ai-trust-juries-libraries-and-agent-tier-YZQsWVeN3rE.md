---
title: "Design Patterns for AI Trust: Juries, Libraries, and Agent Tiers — Alex Bauer, Upside.tech"
video_id: "YZQsWVeN3rE"
url: "https://www.youtube.com/watch?v=YZQsWVeN3rE"
upload_date: "2026-07-10"
date_precision: "exact"
duration: "17:09"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2884
---

# Design Patterns for AI Trust: Juries, Libraries, and Agent Tiers — Alex Bauer, Upside.tech

[Watch on YouTube](https://www.youtube.com/watch?v=YZQsWVeN3rE) · uploaded 2026-07-10 · 17:09 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/YZQsWVeN3rE-juries-librarians-solve-gtms-ai-trust-problem))

## Transcript

**[00:00](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=0s)** [upbeat music] Well, hopefully this is the one talk that's different from all the others today.

**[00:15](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=15s)** So let's start with audience participation. Who here has kids?

**[00:22](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=22s)** Ooh.

**[00:22](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=22s)** Dog's count?

**[00:23](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=23s)** Okay, there's a couple. Um, who here kind of has a parent-child relationship with Claude?

**[00:32](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=32s)** Okay, there we go. I have a kid. This is Otto. Uh, he learned to drool this week, which surprisingly is something that these things don't come out of the box with.

**[00:42](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=42s)** He also discovered his fingers, but he doesn't know about his hands, so they're fascinating and they're in front of his face, but he doesn't know how he got there, and he can't bring them back.

**[00:51](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=51s)** But anyway, I finished these slides this morning at two AM, and he decided that playtime started at five, so we're gonna see how the rest of this talk goes.

**[00:58](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=58s)** But clearly I need practice telling bedtime stories, so we're gonna do one of those first.

**[01:04](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=64s)** Once upon a time, a go-to-market team set out on a simple quest. They wanted to know one thing: how their business was doing. Between them and the answer lay one small, tidy pile of data.

**[01:24](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=84s)** And a dragon. Because, of course, the best quests always have dragons.

**[01:29](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=89s)** And every quest also has guardians. The first was large, worried, and had a great many questions about their security posture.

**[01:39](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=99s)** They defeated it in the way that important bosses are usually defeated, not with a sword, but with paperwork.

**[01:49](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=109s)** The next monster was worse. It had many heads, and no two of them could agree on what a single word meant.

**[02:04](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=124s)** To beat it, our heroes had to accept a hard truth. The systems they trusted had never actually promised to tell them the whole story. So they stopped believing any single one of them and started building something underneath all of them, a place where the data finally agreed with itself.

**[02:31](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=151s)** And then came the final boss. It didn't attack. It did something even worse. It asked one question, the hardest one of all.

**[02:44](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=164s)** Now, our heroes had learned a few things by then. They'd seen what happens when you send a brand-new adventurer in with no guidance at all.

**[02:56](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=176s)** And they realized the secret. You don't need a genius adventurer. You need a well-prepared one. First, you write down how your world actually works. Then you give every adventurer a knowledgeable guide they can ask for directions.

**[03:13](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=193s)** And then the adventurers start teaching each other so that no one ever has to start from anything and nothing again.

**[03:23](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=203s)** So they gathered up everything they'd learned, the permissions, the definitions, the knowledgeable guide, the habit of asking for a second opinion before they believed anything, and they forged all of it into a single tool.

**[03:39](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=219s)** And when they had finally reached that tidy data pile, they found out that the dragon had never been the villain.

**[03:52](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=232s)** And so the kingdom entered a golden age of growth and creativity.

**[03:57](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=237s)** The end. Just kidding. That's only where the bedtime story ends. Uh, the actual talk starts here because every part of that story is a real problem, and I want to show you how three of them actually get solved.

**[04:12](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=252s)** So our agenda for today is I'm gonna talk a bit about the age of agentic GTM, and then we're gonna walk through three actual examples that we either have worked through as a company recently or that we've built into the product that we sell to our customers.

**[04:27](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=267s)** So briefly, to establish credibility here, I'm gonna give you one minute about our company, Upside. We are the data layer for the age of agentic go-to-market, which means that we start by helping you get go-to-market data ready for AI.

**[04:42](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=282s)** And that means knowing what actually happened with a data foundation and a dashboard you can use, and then helping you answer things that used to be impossible at scale with things like deep research or a multi-touch attribution model.

**[04:58](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=298s)** We do a lot to help you make AI correct about your business so that it's not hallucinating and giving you trust issues. And then we make sure that this data is in all the places that you want to use it.

**[05:08](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=308s)** So a lot of things you used to spend money to buy are actually things that you, the person closest to the problem, can now build.

**[05:16](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=316s)** So with that established, this is the age of agentic go-to-market. We have this interesting situation right now where go-to-market teams have not historically been the place where you'd find a high density of builders, at least compared to product and engineering.

**[05:32](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=332s)** Obviously, there are exceptions to this, but in general, most marketers and salespeople were never writing a ton of code. And that's very much not to say they weren't aware of their problems and didn't have ideas of how they would solve them, but the historical toolbox here was basically spreadsheets and PowerPoint slides.

**[05:50](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=350s)** And AI has changed that. Claude does for building basically what the bicycle did for mobility. It makes it accessible. And so spreadsheets and slides are no longer the default business tool that everyone has available, which means that a lot of people who historically had ideas and didn't consider themselves builders now can-

**[06:12](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=372s)** Before AI, I would have described myself as technical enough to be dangerous. I can read code, I can write code. You probably wouldn't want my stuff in production generally if you could help it.

**[06:23](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=383s)** But I'd be interested, who in this room today considers yourselves an actual engineer?

**[06:30](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=390s)** Okay, awesome. Thank you for being brave. Who would tell themselves that they are also technical enough to be dangerous?

**[06:40](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=400s)** All right. And who doesn't read code at all?

**[06:44](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=404s)** Okay, thank you for being brave in the back. Uh, those categories should have been mutually exclusive, collectively exhaustive. So if anybody didn't raise your hand, I recognize that there's no free coffee here and I am the first to talk after lunch.

**[06:58](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=418s)** But the thing about AI is it makes all of us technical enough to be dangerous. What AI's done for those second two groups is basically provided you with an infinite supply of valedictorian interns with computer science degrees who can help you implement all of the solutions that you probably know better than any engineer that you'd work with

**[07:18](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=438s)** on a different team. And that incredibly speeds up iteration, and it also kinda makes me feel like I'm Harry Potter walking around with a magic wand for the first time.

**[07:26](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=446s)** But essentially, when you set interns loose on problems led by non-technical people to build things, you're gonna get some interesting results. And a couple of years ago, I remember that everyone was talking about the AI hallucination problem.

**[07:39](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=459s)** Somehow that big word seems to not come up as often anymore, but I think we have its older sibling now. It's a trust problem. And if you ask Claude to do something like report on revenue, it doesn't say, "I'm not sure."

**[07:52](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=472s)** It says, "Here you go," and it gives you a wrong answer that looks exactly like being right. So a lot of the talks this week I think have been around the leading edge of technical optimizations, and a lot of the influencer fluff you see on LinkedIn and Twitter tells you about the magic improvements if you, you know,

**[08:09](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=489s)** do your prompt with exactly the right incantation. I think both of those things might well be true, but I don't generally have time to do either of them. And in practice, I find that the most practical thing for working with AI is something that we all know pretty intuitively anyway because we have a lot of experience working

**[08:28](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=508s)** with other people. And in that framing, establishing trust actually isn't new either. We already know a lot about how to do this for people. So the main thesis of the talk today is actually when in doubt, manage your agents like other humans.

**[08:41](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=521s)** If you are helping a team of humans figure out how to do something, great. Do that with your AI agents too. And if you take nothing else from this talk, this is my one practical tip.

**[08:52](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=532s)** Use commander's intent when you prompt. This is something that comes out of the armed forces doctrine, but basically tell your agents why you want them to do something and they will do it a lot better.

**[09:05](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=545s)** And by the way, this works for humans as well. People don't generally like being micromanaged, so give them commander's intent and you'll get great outcomes. But beware because the agents have been trained on material from other humans, and so they like to micromanage themselves, and that's not usually what you want.

**[09:21](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=561s)** Don't tell Claude to improve itself. You'll get micromanagement. You have to pull it back and say, "Remember, we're talking about the why." Anyway, onto the examples. So the first one here is I needed to redo our entire website recently.

**[09:34](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=574s)** And at my previous company, which was six hundred people and I led the product marketing team, this would have meant several product marketers, a designer, a couple of consulting PMs, a web team, and it would have taken two months.

**[09:46](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=586s)** And so in general with AI, sometimes you just kind of have to give it a go to see if it's improved enough from the last time you tried. And so I did that, you know, YOLO mode.

**[09:55](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=595s)** Here are the sources, go read everything, please give me my website. And it was obviously a fail, even with using a nice plan mode in Claude first. I'm sure this will work eventually, but it doesn't today.

**[10:08](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=608s)** So you have to do some scaffolding. And by scaffolding, what I mean is you have to tell it what to know about your business. So I maintain this list of anchor assets for our entire company.

**[10:23](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=623s)** I think documentation is something that humans generally should have used anyway, but that was often something that was also generally delegated and forgotten. Anyway, I maintain these anchor assets and one of the really important ones here is the product capabilities reference because on your website you want to talk about your product.

**[10:41](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=641s)** And this is something that I actually did use AI to compile. So this wasn't me sitting here and typing all of these out. But if you pu-pull up one of these cards, you'll see that it tells you what does the product capability do, why it matters for a bunch of the personas which are also defined in these

**[10:59](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=659s)** anchor assets, and then it also shows the track record of how Claude found all of this. So these are citations from across every system that it's connected to. I can follow them back if I need more details, but that helps me know that it didn't hallucinate the important parts.

**[11:14](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=674s)** And if you look back at what we had on this website, that actually ladders pretty much directly up to what was on the homepage. And then if I were to go into these product pages, it also ladders up there.

**[11:24](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=684s)** So the step here was define the structure first and then turn Claude loose. Don't try and YOLO it from the beginning. Uh, if this kind of thinking is new to you on product capability references, by the way, this I think is probably the best book on how to do it.

**[11:39](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=699s)** There's also a nice summary here that someone wrote up online, particularly steps five to six I think are the important ones for this, but the whole book is worth reading, honestly.

**[11:51](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=711s)** Um, this ticker is staring me in the corner of the space, so I'm gonna give you five more seconds to scan that and then we're moving on.

**[11:59](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=719s)** Two other important things, a general de-slop skill. There are a ton of these floating around. And also consult persona bench. I have a set of agents that inhabits each of the important personas, and I can have them review something on demand and give their opinions.

**[12:12](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=732s)** But the second one is our Radiant Librarian. So this is something that actually exists inside our product, and I'm gonna show you how it works with a diagram. So this is the librarian.

**[12:23](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=743s)** If you, the user, have a question, how much pipeline did we create in Q1? Then your agent is happily gonna go off and say, "Oh, okay, well, quarter means, you know, January to March.

**[12:34](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=754s)** I'll just look at created date." And that is probably not correct. So what we actually have it do is consult the librarian first, and the librarian has access to documentation and the library of knowledge items about your company and the schema of prior failed queries.

**[12:50](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=770s)** And so it basically gives your agent a just-in-time memory of all the important things. So we know that the fiscal year here is actually February through April, and new pipeline means things that only meet, meet, uh, stage two or later.

**[13:03](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=783s)** And then you get a nice trustworthy answer with citations back rather than something that you discovered for the first time. I was going to do a live demo of this, but I think we're gonna skip that for the purposes of time and move on to example number three, which is what we call our jury-and-judge workflow.

**[13:21](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=801s)** So we started this company to solve multi-touch attribution, which is kind of like the holy grail of anything in go-to-market, and it took us two years to get anywhere close.

**[13:32](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=812s)** But along the way, we built this AI-native data layer and then discovered that that was actually what everybody needed for everything else. And when we came back to multi-touch attribution enabled by Opus, we actually get really interesting results that are actually pretty impressive.

**[13:48](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=828s)** So we're gonna look at how this workflow works because there's this class- uh, classification of challenges in go-to-market where there is no empirically correct answer, and we have a model for how we deal with that in the real world.

**[14:01](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=841s)** It usually involves a trial by a jury of your peers. So here we're doing a very similar thing where you might say, "I'd like attribution on the Acme deal," and your agent is not going to go off and immediately answer this on their own.

**[14:15](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=855s)** They are going to spin up a team of independent analysts who all look at the data independently and come up with an evidence-cited opinion for what they think the attribution credit of that deal should be.

**[14:28](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=868s)** And none of these are necessarily correct, but they're independent research that then goes back to the consensus judge who says, "Oh, I'm not treating these as fact. I'm treating them as input, and I'm gonna weigh the reasoning quality of each of these analysts, and then I'm going to help you come up with the final version here.

**[14:46](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=886s)** And if there's not enough consensus, then I'll escalate and expand the jury." But my job is not to do research on my own. It's to say, "Here's the final result based on a whole team of independent analysts doing a really good job of research."

**[15:01](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=901s)** And this is something that we see in the real world. We would do it with humans, too. Turns out multiple researchers with somebody who helps at the end is better than a single person kind of perseverating on that forever.

**[15:15](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=915s)** So thus ends the three examples, but I have a bonus. So bonus is right here, agent tiers. In my experience, you can't fix stupid.

**[15:31](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=931s)** So this basically means friends don't let friends use really bad harnesses or low-intelligent models for important work. An example of this is Slackbot released its MCP client functionality a couple weeks ago, so you can now hook Slackbot up, and it will talk to MCPs.

**[15:46](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=946s)** And I thought, "Oh, that's awesome. Now everyone who has Slack can suddenly consult the Upside librarian," and I was so excited to try it, and it turns out that this is horrifically stupid.

**[15:57](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=957s)** So basically, the general case here is any AI product where it's been crowbarred into a pre-AI subscription model is probably not something that you should be using for anything important because the margin on those plans just doesn't leave enough space for an intelligent reasoning model to work.

**[16:14](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=974s)** So find something that is at least tier two here, and tier two means it's gotta be a powerful model. You need it to have attributes like sub-agents, plan mode, full MCP support.

**[16:24](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=984s)** It should be able to use file editing, and there are a lot of these out here, so do not let your team just use the ChatGPT web interface and expect that it will be a great result.

**[16:36](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=996s)** And that ends the talk. So I hope you stick around for the rest of the track. Uh, I know Jeff from Exa is coming up later, and he's got a really banger of a talk about how they basically created Upside for all the rest of the world's data.

**[16:47](https://www.youtube.com/watch?v=YZQsWVeN3rE&t=1007s)** And I shall be outside for a few minutes if you have any questions. Thank you. [outro music]
