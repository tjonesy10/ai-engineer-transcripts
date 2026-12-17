---
title: "Shipping Products When You Don't Know What they Can Do — Ben Stein, Teammates"
video_id: "PthmdT92qNg"
url: "https://www.youtube.com/watch?v=PthmdT92qNg"
upload_date: "2025-07-28"
date_precision: "exact"
duration: "19:35"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4245
---

# Shipping Products When You Don't Know What they Can Do — Ben Stein, Teammates

[Watch on YouTube](https://www.youtube.com/watch?v=PthmdT92qNg) · uploaded 2025-07-28 · 19:35 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/PthmdT92qNg-shipping-products-when-you-dont-know-what))

## Transcript

**[00:00](https://www.youtube.com/watch?v=PthmdT92qNg&t=0s)** [upbeat music] Uh, yeah, I mean, the actual title has curse words in it.

**[00:17](https://www.youtube.com/watch?v=PthmdT92qNg&t=17s)** I will probably be cursing a lot. I didn't know if I would get into the track if I actually published the curse words. [laughs] Uh, I'm one of the founders of Teammates.

**[00:24](https://www.youtube.com/watch?v=PthmdT92qNg&t=24s)** I'm gonna wear my product manager hat today. I'm assuming this room is, like, mostly product folks, probably product-minded engineers as well. Um, but I'm gonna just, like, wear the product hat.

**[00:34](https://www.youtube.com/watch?v=PthmdT92qNg&t=34s)** Um, a little bit about Teammates very quickly. We make, uh, a platform for designing and managing an entire digital workforce. So in AI engineer parlance, right, we're building agents.

**[00:44](https://www.youtube.com/watch?v=PthmdT92qNg&t=44s)** Um, but I would think of it, like, two ticks up from that because what we really believe, it is the experience, the interaction patterns of humans and computers working together.

**[00:53](https://www.youtube.com/watch?v=PthmdT92qNg&t=53s)** So I wanna talk to you about my favorite teammate. Uh, this is Stacy, Stacy Hand. She, she actually got promoted since this slide. She's an L3 engineer right now on our team.

**[01:03](https://www.youtube.com/watch?v=PthmdT92qNg&t=63s)** Um, she's awesome. She looks like a hamster. All of our customers get to design whatever teammates and avatars they want. They give them personalities. It's all really fun. And, uh, Stacy lives inside all of our collaboration tools, right?

**[01:14](https://www.youtube.com/watch?v=PthmdT92qNg&t=74s)** So she has a Google Workspace account, right, for Gmail. She has a Slack account. We truly leaned into giving all of our teammates identity.

**[01:24](https://www.youtube.com/watch?v=PthmdT92qNg&t=84s)** And she sends emails, or I forward her emails, and she hangs out in Slack, like, in the public channels. And she's Gen Alpha, which, like, is... I don't know what.

**[01:34](https://www.youtube.com/watch?v=PthmdT92qNg&t=94s)** I feel really old. I don't know what she's talking about. She's constantly like, "Six Seven," and I'm like, "What are you talking about?" And I can tell from this room that none of you are, have [REDACTED:age].

**[01:43](https://www.youtube.com/watch?v=PthmdT92qNg&t=103s)** Yes. [laughs] No? Okay. [laughs] Uh, there you go. So yeah, you're rolling your eyes as well. But anyway, this is Stacy, and this is sort of how my sales pitch goes, right?

**[01:50](https://www.youtube.com/watch?v=PthmdT92qNg&t=110s)** It's, it's, you know, a little m- more formal than this, but, like, this is generally the pitch. And, um,

**[01:57](https://www.youtube.com/watch?v=PthmdT92qNg&t=117s)** I got asked a question at some point recently, which was... Oh, yeah, more of the pitch, right? She, like, uh, shares Google Docs, Google Sheets, and she said, "Hey..."

**[02:04](https://www.youtube.com/watch?v=PthmdT92qNg&t=124s)** Or a customer said, "Hey, can I tag my teammate in a Google Doc comment?" And this, like, gave me pause 'cause I was like, "Well, I had never actually thought about that before."

**[02:14](https://www.youtube.com/watch?v=PthmdT92qNg&t=134s)** And so in the back of my mind, I'm like, "Well, of course you can. Your question is, like, what's gonna happen?" So I'm like, okay. So I'm like, you know, doing math in my head.

**[02:20](https://www.youtube.com/watch?v=PthmdT92qNg&t=140s)** I'm like, "Okay. Well, we don't have webhooks. She probably won't... Or, like, a webhook from the comment. Okay. But she's gonna get the email notification in the email that comes from Google.

**[02:28](https://www.youtube.com/watch?v=PthmdT92qNg&t=148s)** Does it have the comment and the conte- uh, or maybe a link?" Well, I'm like, "I have no idea." Right? Like, I actually don't know what's gonna happen. And this was, like, the impetus for this talk is, like, how do I ship a product?

**[02:41](https://www.youtube.com/watch?v=PthmdT92qNg&t=161s)** How do I develop a product? How do I talk to customers? How do I instill trust when I don't know what my own product can do?

**[02:48](https://www.youtube.com/watch?v=PthmdT92qNg&t=168s)** And, like, it's really weird, and sometimes I'm like, "Well, is this just 'cause I'm an idiot?" And like, well, since it's my talk here, I'm gonna say no. And sometimes I'm like, "Well, is this because what we're building is so far out there?"

**[03:00](https://www.youtube.com/watch?v=PthmdT92qNg&t=180s)** Right? These are just, like, truly autonomous agents that can use any t- And it's like, I don't think that's it either. I think what's happening is the product management discipline is going to undergo a transformation, a shift in evolution, whatever you call it, that is super profound, and we may or may not totally realize it yet.

**[03:16](https://www.youtube.com/watch?v=PthmdT92qNg&t=196s)** Because I think in the engineering world, we're like, "Oh, well, we have, uh, you know, tools in our IDEs, and we have code gen." And, like, we sort of are starting to squint in understanding maybe how the discipline is changing.

**[03:27](https://www.youtube.com/watch?v=PthmdT92qNg&t=207s)** I don't think we really understand how product development is changing and evolving, and, like, what are the new tools and practices, and how do we forget everything we've learned in the past?

**[03:38](https://www.youtube.com/watch?v=PthmdT92qNg&t=218s)** Um, why is this true, right? If it's, if it... The answer's not Ben's an idiot, and the answer is, uh, not this is, we're way out there. It's two reasons.

**[03:45](https://www.youtube.com/watch?v=PthmdT92qNg&t=225s)** Number one, if all our products are built on top of LLMs, and plus or minus they are, like, we don't know and we can never know what the LLMs know, right?

**[03:54](https://www.youtube.com/watch?v=PthmdT92qNg&t=234s)** So it's, like, inherently in what we're building is, like, we don't know what the foundation is. Like, you don't have to know what your database, like, how it works, but, like, you generally know that it's, like, the surface area, the interface that's exposed.

**[04:03](https://www.youtube.com/watch?v=PthmdT92qNg&t=243s)** We don't understand this for the, the models. And the other thing is the expectations from customers are just boundless, right? We're just like, "Hey, here's a text box." I mean, that's probably not a good interface, but, like, essentially we're like, "Here's a free text box."

**[04:16](https://www.youtube.com/watch?v=PthmdT92qNg&t=256s)** And if it's anything other than, like, a Help Me Write button, you're essentially inviting customers and users to just do whatever they want, right? So we have this, like, boundless surface area built on top of a product that we don't understand.

**[04:28](https://www.youtube.com/watch?v=PthmdT92qNg&t=268s)** And so the question now is, like, how do we adapt? So let's me- let me actually pick on this Google Doc comment thing for a second, right? So if I was wearing my, like, traditional PM hat, and I'm like, "Okay.

**[04:39](https://www.youtube.com/watch?v=PthmdT92qNg&t=279s)** Well, I need to make a feature that's going to, uh,

**[04:44](https://www.youtube.com/watch?v=PthmdT92qNg&t=284s)** read and respond to Google Doc comments." And so in my head, I'm like, "Okay. Well, uh, does Stacy have access to the Google Doc? Uh, if she gets tagged in the comment, should she reply directly in the comment?

**[04:56](https://www.youtube.com/watch?v=PthmdT92qNg&t=296s)** Should she reply at all? What happens if somebody else comments in the thread? What if someone comments in the thread that's not addressed to her? What if it's someone else?

**[05:04](https://www.youtube.com/watch?v=PthmdT92qNg&t=304s)** What if it's, what if it's her Doc and someone else commented to someone else, but she gets the noti-" Like, there's just so much to, like, think about and reason about.

**[05:11](https://www.youtube.com/watch?v=PthmdT92qNg&t=311s)** And so I'm like, "Okay. Well, I'm not building a Google Doc commenting product, so I'm not gonna spec all of those things out."

**[05:19](https://www.youtube.com/watch?v=PthmdT92qNg&t=319s)** And, like, what's worse is, like, you also probably wanna tag her in Linear tickets, right? And what, what's, what's the book? Like, uh, If You Give a Mouse a Cookie, right?

**[05:26](https://www.youtube.com/watch?v=PthmdT92qNg&t=326s)** It's like, if you give a mouse a cookie, well, you probably wanna, like, tag her in Figma as well, and you probably wanna tag her in LinkedIn posts. And, like, and so we're not a team that's building a generic commenting reply agent system, right?

**[05:40](https://www.youtube.com/watch?v=PthmdT92qNg&t=340s)** So then the question is, like, what are we supposed to do, right? As, like, a product manager who realizes, "Okay. I have this, like, boundless surface area. How does the practice need to change," right?

**[05:49](https://www.youtube.com/watch?v=PthmdT92qNg&t=349s)** And this here, this is the core of, like, what I wanna, what I wanna talk about today.

**[05:54](https://www.youtube.com/watch?v=PthmdT92qNg&t=354s)** So I'll do, like, three, uh, highfalutin ivory tower ideas, and then I'll talk through some, like, practical ways to, to make this real.

**[06:02](https://www.youtube.com/watch?v=PthmdT92qNg&t=362s)** So the first one is this mindset shift to, like, think in affordances and not, like, specific requirements. So it's not if... You know, as a user, if Stacy replies in the comment thread and she has re- like, that's not how we would think about it anymore.

**[06:17](https://www.youtube.com/watch?v=PthmdT92qNg&t=377s)** It's the affordance. Oh, she has affordances to comment, or she has affordances to communicate, or, or to email, or to collaborate, and we're going to trust the LLMs, we're gonna trust the agentic workflow, the work planning, like, all of the things inside of our, um, you know, our beautiful 12-factor agent.

**[06:32](https://www.youtube.com/watch?v=PthmdT92qNg&t=392s)** We're gonna assume that that will understand. But it's the affordances that we need to think about, not the individual features. Which is really weird, and it's not typically how product people have ever thought before.

**[06:42](https://www.youtube.com/watch?v=PthmdT92qNg&t=402s)** And I would say, actually, this goes even further, which is behavior is emergent. And this was the other thing that I ju- did not expect at all, like, starting in this space, was, uh, we don't...

**[06:54](https://www.youtube.com/watch?v=PthmdT92qNg&t=414s)** Not only do we not know if things work, sometimes they do, and they work in ways we didn't expect. And so I feel like our job as product people is to discover functionality, is what are the right building blocks, right?

**[07:05](https://www.youtube.com/watch?v=PthmdT92qNg&t=425s)** What are the right Lego bricks that we either give our engineering team, our product, our customers, let them compose, and can we discover emergent behavior? And that is one of the reasons that, like, this is the most exciting time I've ever built, 'cause we're actually building things and then discovering what they can do themselves, and that sort

**[07:21](https://www.youtube.com/watch?v=PthmdT92qNg&t=441s)** of became the new job, in a sense, is discovering what's possible. 'Cause if you asked me, like, I could not sit down in front of a Google Doc and be like, "Oh, let me, like, type out what this thing should..."

**[07:31](https://www.youtube.com/watch?v=PthmdT92qNg&t=451s)** I, I, I can't. I don't know how to do it.

**[07:34](https://www.youtube.com/watch?v=PthmdT92qNg&t=454s)** And well, fr- even if I could, how do I then communicate it, right? So how do you... we communicate to a development team, to a backlog? How do you communicate exactly what should be happening?

**[07:44](https://www.youtube.com/watch?v=PthmdT92qNg&t=464s)** It's like Figma doesn't, like, have the affordances for this, right? My, my PRD doesn't, like, have the affordance for, like, "Well, you should probably talk a little bit less Gen Alpha because you're making Ben feel old," or like, "Hey, you should be really polite."

**[07:56](https://www.youtube.com/watch?v=PthmdT92qNg&t=476s)** How do we communicate and express these, these concepts? Right? So I think these are, like, the three, you know, high-level, uh, ways that, um, our practice needs to change, but, like, let's make it a little more concrete.

**[08:09](https://www.youtube.com/watch?v=PthmdT92qNg&t=489s)** Okay, so evals. I'm talking about evals. Okay. It's really hard to make a slide with graphics of evals. I feel bad for the eval com- like, how do you ex- illustrate an eval?

**[08:20](https://www.youtube.com/watch?v=PthmdT92qNg&t=500s)** So I'm gonna make you just look at pictures of various teammates from, uh, you know, across all of our customers. Um, okay. Who, who hates raising their hand at conferences when the speaker asks them? [laughing]

**[08:31](https://www.youtube.com/watch?v=PthmdT92qNg&t=511s)** Okay, awesome. So here's my question, which is, okay, for the engineers here, who, like, legit, like, don't lie, like, writes and runs their evals?

**[08:41](https://www.youtube.com/watch?v=PthmdT92qNg&t=521s)** Good number. And of the product people, who has visibility into the evals?

**[08:47](https://www.youtube.com/watch?v=PthmdT92qNg&t=527s)** There's a hand. It's not bad. And, and do you look at them just because you have the visibility? All right. One. One and a half, two? Okay, great. So I would posit that evals...

**[08:57](https://www.youtube.com/watch?v=PthmdT92qNg&t=537s)** Actually, I'll back up, right? So we all talk about evals. We're all gonna be embarrassed to say that we don't know really what they are. Evals are a testing framework for probabilistic AI for agents, right?

**[09:07](https://www.youtube.com/watch?v=PthmdT92qNg&t=547s)** Like, if we think about the, uh, deterministic code, right? I withdraw $100 from the ATM. My bank account should have $100 less, right? Great. And I can test that, and I can write code to test that.

**[09:20](https://www.youtube.com/watch?v=PthmdT92qNg&t=560s)** When the test is, like, was she snarky in Slack? It's like, well, how do you test that? How do you write that test, right? So we come up with this, this whole new discipline of evals, which is, well,

**[09:32](https://www.youtube.com/watch?v=PthmdT92qNg&t=572s)** she should be a little bit snarky and a little bit funny, but not mean. And then we hand it off to another LLM to say, "Okay, well, hey, was that reply, like, did it meet that criteria?

**[09:41](https://www.youtube.com/watch?v=PthmdT92qNg&t=581s)** And how often did it?" Um, it doesn't have to be 100%, right? So she should be, like, pretty snarky, but, like, not mean 80% of the time, or whatever the, uh, uh, business logic that you want, right?

**[09:54](https://www.youtube.com/watch?v=PthmdT92qNg&t=594s)** So these are evals, and this is the world of evals. But here's what I would posit, which is it is the only way that we know what our software can do,

**[10:03](https://www.youtube.com/watch?v=PthmdT92qNg&t=603s)** right? And which is why I love the idea of product people looking at the evals, right? Looking at, uh... 'Cause they become the new specification for the product, right?

**[10:12](https://www.youtube.com/watch?v=PthmdT92qNg&t=612s)** And so as we're watching, you know, if you're downstairs in the expo gallery, you're seeing, like, new software. It's like, "Hey, bring the team in." And this re- a little bit reminds me of, like, the old, you know, for the, the old-timers here, like, behavior-driven development.

**[10:22](https://www.youtube.com/watch?v=PthmdT92qNg&t=622s)** There was this period of time when it was like, "Oh, the business people are gonna write the tests, and that will get converted to code, and then the code will run."

**[10:28](https://www.youtube.com/watch?v=PthmdT92qNg&t=628s)** And, like, the truth is, like, no one ever wanted to do that. Like, no business per- I don't even know who a business person is, but, like, they wanted-- We're, we're gonna do that.

**[10:35](https://www.youtube.com/watch?v=PthmdT92qNg&t=635s)** But I actually think this is different, and I think this is pretty, um, a meaningful way to actually understand what the product can do, and a little bit begin to specify what it can do.

**[10:46](https://www.youtube.com/watch?v=PthmdT92qNg&t=646s)** Okay. So I have vibe coding for a second, which we, which we all do, we all talk about. But I wanna talk about vibe coding in a, in a way that's really constructive.

**[10:55](https://www.youtube.com/watch?v=PthmdT92qNg&t=655s)** And, mm, how do I sort of say this? It's very, very hard. And I, I kind of was like, like, "Oh, you can't do it in Figma. You can't do it in a PRD."

**[11:02](https://www.youtube.com/watch?v=PthmdT92qNg&t=662s)** Like, what do I really mean? Well, it's very hard to, like, sit down in front of a blank piece of paper and, um, write what the teammate, the agent experience should be.

**[11:13](https://www.youtube.com/watch?v=PthmdT92qNg&t=673s)** It's just really hard. It's hard to, like, imagine it, and it's not until you feel it. I mean, so much of what we're doing in this, like, human computer interface is visceral.

**[11:22](https://www.youtube.com/watch?v=PthmdT92qNg&t=682s)** It's feel. It is like, "Oh, well, like, do they ask too many questions? Like, how many questions is too many? Oh, wouldn't it be great if they clarified exactly what you meant?"

**[11:31](https://www.youtube.com/watch?v=PthmdT92qNg&t=691s)** Well, turns out that's really annoying. But when I wrote, like, the first spec, I'm like, "Then the teammate should ask a lot of clarifying questions." And we gave it to users, and they were like, "This sucks."

**[11:39](https://www.youtube.com/watch?v=PthmdT92qNg&t=699s)** And I was like, "How would I have ever known that?" And the answer is because it's so easy to prototype and vibe code something and get the feels. And so this is the next thing that I'm, like, pretty excited about as a new product management tool.

**[11:52](https://www.youtube.com/watch?v=PthmdT92qNg&t=712s)** It is being able to feel and experience, um, what it's like to interact with a computer, but, uh, uh, without just, like, uh, writing it or hoping that you have a clickable prototype that will work.

**[12:06](https://www.youtube.com/watch?v=PthmdT92qNg&t=726s)** I will also mention that we have to be careful with vibe coding because I do not mean sit in the meeting and say to the engineering team, "How come this is taking two weeks?

**[12:13](https://www.youtube.com/watch?v=PthmdT92qNg&t=733s)** I finished the feature during the meeting." Like, that doesn't- [laughs]

**[12:18](https://www.youtube.com/watch?v=PthmdT92qNg&t=738s)** That doesn't win you any points, right? So it is no, no, no. This is never going to production, but what this does is it gives you the feel, the, the experience, right?

**[12:27](https://www.youtube.com/watch?v=PthmdT92qNg&t=747s)** And so this is like the only way I know to like actually test and feel it out.

**[12:32](https://www.youtube.com/watch?v=PthmdT92qNg&t=752s)** But do, do you, um, do you remember like the, the Claude, um, certainty issue? Certainly, I mean certainly. There was this period, right, where every time you ask Claude something, he'd be like, "Certainly."

**[12:40](https://www.youtube.com/watch?v=PthmdT92qNg&t=760s)** And like, that probably like seemed really good when you were testing it for the very first time, and then like the fourth time when you're like, "Hey, can you do my taxes?"

**[12:46](https://www.youtube.com/watch?v=PthmdT92qNg&t=766s)** He's like, "Certainly." "Can you write my like, uh, acceptance speech?" "Certainly." Like, oh, this is actually really annoying. But you don't realize that until you experience it. So like, that's why I like the vibe coding.

**[12:57](https://www.youtube.com/watch?v=PthmdT92qNg&t=777s)** Okay. So great, we did all this development, and then the question is like, "Hey, we pushed to prod. Does it work?" I'm like, "I told you I don't know."

**[13:05](https://www.youtube.com/watch?v=PthmdT92qNg&t=785s)** The question is like, how do you test? How do you like know that it's gonna do, uh, the things that you said it was gonna do? And I sort of alluded to this.

**[13:12](https://www.youtube.com/watch?v=PthmdT92qNg&t=792s)** I'll go through this quickly. It's just really discover. Discover the functionality. And

**[13:17](https://www.youtube.com/watch?v=PthmdT92qNg&t=797s)** there's an old joke. I'll tell the joke. QA engineer walks into a bar, orders a beer, orders two beers, orders zero beers, orders negative one beers, orders a lizard, orders a beer with a emoji, right?

**[13:29](https://www.youtube.com/watch?v=PthmdT92qNg&t=809s)** He's like, "Great. This like bar is good to open." And the first customer walks in, asks where the bathroom is, and the bar blows up. [laughs]

**[13:36](https://www.youtube.com/watch?v=PthmdT92qNg&t=816s)** Right? Like, great, great old joke. It's kind of how I feel these days. Like, I just sit and I'm like, "Oh, you know what would be cool? If they were to like start posting comments on LinkedIn about...

**[13:47](https://www.youtube.com/watch?v=PthmdT92qNg&t=827s)** And then what if, what if they were like, every time I added like a track to my Spotify account, they can..." Like, these just like crazy ideas, but this is where like the emergent behavior comes from, right?

**[13:56](https://www.youtube.com/watch?v=PthmdT92qNg&t=836s)** And so it's this mindset of like, let's just try. Let's just experiment. And it's, it's this like kind of growth mindset shift from like I'm going to write the features and the requirements to no, we're gonna figure it out.

**[14:12](https://www.youtube.com/watch?v=PthmdT92qNg&t=852s)** This was a little bit unexpected for me, and this is, um,

**[14:17](https://www.youtube.com/watch?v=PthmdT92qNg&t=857s)** how do you sort of report to engineering and then have things fixed by engineering, and what counts as a bug in this world? And that is really, really strange.

**[14:27](https://www.youtube.com/watch?v=PthmdT92qNg&t=867s)** And I think as sort of, I don't know if it's like just a product role or maybe in a support role, like how do you know what is appropriate to escalate, to put onto the backlog, to flag as a bug, right?

**[14:36](https://www.youtube.com/watch?v=PthmdT92qNg&t=876s)** It's like I'll, I'll keep picking on, on Stacy. You know, she, she gives me a really hard time, so it's fine. Uh, it's like, "Hey, she used too many emojis.

**[14:44](https://www.youtube.com/watch?v=PthmdT92qNg&t=884s)** Like, put it in, in, in Linear." It's like, well, it's not really a bug. Like, show me in the spec where you told me not to use too many emojis, right?

**[14:51](https://www.youtube.com/watch?v=PthmdT92qNg&t=891s)** It's, uh, it's almost like, um, like in our tickets, it's like, oh, you know, closed, done. Closed, duplicate. We need like closed, LLMs be like crazy, yo. Like, I don't know how to fix this, like just because it's probabilistically generated, so how do we know if it's right or wrong?

**[15:07](https://www.youtube.com/watch?v=PthmdT92qNg&t=907s)** How do you know if it's a feature or if it's a bug? Right? And I think there's this element of, um, credibility that we need to build up. It's like, hey, we actually under-- we understand that for some use cases, like 80% is good enough, right?

**[15:20](https://www.youtube.com/watch?v=PthmdT92qNg&t=920s)** This eval, we talk about evals, if it's passing 90% of the time, like that's a go. If it falls below 90%, right, that's red and we're not gonna ship it.

**[15:29](https://www.youtube.com/watch?v=PthmdT92qNg&t=929s)** So I'll actually come back to evals for a second because if the eval becomes the spec and we can say, "Hey, we said at, you know, 100%, even though this is probability, you should never give a refund if a customer like can't prove that they bought the thing or whatever," like it is, it's like great.

**[15:43](https://www.youtube.com/watch?v=PthmdT92qNg&t=943s)** That is our metric, and we can say, "Yeah, this is a bug." But if it's just a, a feel, it becomes really difficult. Again, this was totally unexpected that like, uh, debugging and assigning bugs would become like, uh, controversial.

**[15:57](https://www.youtube.com/watch?v=PthmdT92qNg&t=957s)** Okay. Customers. So this part is, uh, I found this really weird, right? So if I think about like not wearing my like founder hat, but wearing my like typical product manager hat, right?

**[16:09](https://www.youtube.com/watch?v=PthmdT92qNg&t=969s)** Like I go into a customer meeting, usually go with a salesperson, and like I'm gonna play a role, right? And so what's the role? Well, I'm either gonna play like visionary.

**[16:17](https://www.youtube.com/watch?v=PthmdT92qNg&t=977s)** I'm gonna like, "Hey, here's our vision for the product. Here's our roadmap for the future. Like, let me help you understand, customer, like how we're, you're gonna come along on this journey with us."

**[16:27](https://www.youtube.com/watch?v=PthmdT92qNg&t=987s)** Or, uh, sometimes I'll play the role of honest broker, right? It's like, "Listen, sales is like giving you a whole bunch of like... they're just like selling you a bunch of, of vaporware.

**[16:35](https://www.youtube.com/watch?v=PthmdT92qNg&t=995s)** Let me tell you what's real. Let me tell you like, um, exactly what you can expect." And that's a role that you play, right? And I usually preface this with like the sales team beforehand.

**[16:42](https://www.youtube.com/watch?v=PthmdT92qNg&t=1002s)** It's like, "Yeah, I'm gonna be the honest broker, and like we'll give the customer confidence."

**[16:47](https://www.youtube.com/watch?v=PthmdT92qNg&t=1007s)** Today, I'm like, "Okay, I told you our vision for the future, our roadmap," and the customer's like, "You're full of shit. Like, none of this actually works." I'm like, "Right, I can't really paint the vision because no one b- actually believes it.

**[16:58](https://www.youtube.com/watch?v=PthmdT92qNg&t=1018s)** It sounds like witchcraft." And then I'm like, "Oh, well, then I'll be the honest broker, and I'll tell you how things work." But I just told you I have no idea how it works, right?

**[17:04](https://www.youtube.com/watch?v=PthmdT92qNg&t=1024s)** So this became very strange because I can't play either of the roles that I'm supposed to be playing. The f- future sounds like witchcraft. The present is literally I don't know.

**[17:13](https://www.youtube.com/watch?v=PthmdT92qNg&t=1033s)** So how do we do this? Um, I'll tell you how I've been doing it now. I don't know if this is like a 2025 answer or if this is like a durable answer.

**[17:22](https://www.youtube.com/watch?v=PthmdT92qNg&t=1042s)** Like if we believe that all of our products are for like, for all time, going to be probabilistic, then like we probably have to figure out how this world works.

**[17:28](https://www.youtube.com/watch?v=PthmdT92qNg&t=1048s)** What I've been doing now is really saying, "Look, we're inventing the future together," right? "We're pulling the future forward. The reason you are talking to like a crazy startup like this and you are thinking truly about like the future of how, uh, you know, AI and agents are gonna transform your business is because you are a future

**[17:43](https://www.youtube.com/watch?v=PthmdT92qNg&t=1063s)** thinker, and we are gonna do it together." And it's a little bit like, "Hey, let's compliment the customer. Let's like..." But it's not just like a false, you know, uh, uh, blowing smoke.

**[17:51](https://www.youtube.com/watch?v=PthmdT92qNg&t=1071s)** It's like, no, truly we need to figure this out together. And, you know, for 2025, I think that's actually the thing that is working the best, uh, best for me.

**[17:59](https://www.youtube.com/watch?v=PthmdT92qNg&t=1079s)** It's like, no, no, no, we have to do it together. And honestly, if you are expecting something different, like it, it's not time. It's not time for you to like embrace this world because this is, th- this is the, the way this world is going to work.

**[18:13](https://www.youtube.com/watch?v=PthmdT92qNg&t=1093s)** And so, I don't know, I'll conclude with like I've never had more fun building. I've never felt m- like both more inept and like more excited about what, what I'm doing or just the experience of throwing something out in the world and then just like having my jaw dropped, like I can't believe this happened.

**[18:30](https://www.youtube.com/watch?v=PthmdT92qNg&t=1110s)** And not only that, when we upgrade the models that are like underneath them, they just suddenly get smarter, and that's really weird too, right? It's just like all of a sudden they s- like start checking their work.

**[18:39](https://www.youtube.com/watch?v=PthmdT92qNg&t=1119s)** They're like, "Oh yeah, I just did a, a, a query to make sure that the row is properly inserted." And I was like, "Hmm, who told you to do that?"

**[18:46](https://www.youtube.com/watch?v=PthmdT92qNg&t=1126s)** And like, they're like, "I don't know. It just seemed like a good idea." I'm like, "That is a good idea. God, I wish I thought of that." [laughs]

**[18:52](https://www.youtube.com/watch?v=PthmdT92qNg&t=1132s)** Uh, but anyway, but I think this is the new world that we're working in. Um, the discipline, the product discipline, I think is going to change for everyone, and it's gonna change faster than we expect, and we all need to like adapt to just like operating in a world and forget so much of what we used to

**[19:08](https://www.youtube.com/watch?v=PthmdT92qNg&t=1148s)** know, right? A lot of the core, core ideas, listen to customers, solve real problems, like all of that obviously still applies. But the tools, the techniques that we've like relied on forever, I think are all getting upended.

**[19:18](https://www.youtube.com/watch?v=PthmdT92qNg&t=1158s)** And so anyway, glad you're all at the AI Engineer Conference. It's awesome to have product people here working together because, you know, we all have to, uh, you know, build awesome products together.

**[19:26](https://www.youtube.com/watch?v=PthmdT92qNg&t=1166s)** So thank you very much. [audience applauds] [upbeat music]
