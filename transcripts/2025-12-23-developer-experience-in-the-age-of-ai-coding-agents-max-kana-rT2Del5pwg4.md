---
title: "Developer Experience in the Age of AI Coding Agents – Max Kanat-Alexander, Capital One"
video_id: "rT2Del5pwg4"
url: "https://www.youtube.com/watch?v=rT2Del5pwg4"
upload_date: "2025-12-23"
date_precision: "exact"
duration: "18:20"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3461
---

# Developer Experience in the Age of AI Coding Agents – Max Kanat-Alexander, Capital One

[Watch on YouTube](https://www.youtube.com/watch?v=rT2Del5pwg4) · uploaded 2025-12-23 · 18:20 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/rT2Del5pwg4-developer-experience-in-age-ai-coding-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=rT2Del5pwg4&t=0s)** [on-hold music] How's everybody doing?

**[00:22](https://www.youtube.com/watch?v=rT2Del5pwg4&t=22s)** Still awake? Okay, great. So, like the robot voice said, I have been doing developer experience for a very long time, and I have never in my life seen anything like the last 12 months.

**[00:36](https://www.youtube.com/watch?v=rT2Del5pwg4&t=36s)** But, you know, about every two to three weeks, software engineers been making this face on the screen. [laughs]

**[00:43](https://www.youtube.com/watch?v=rT2Del5pwg4&t=43s)** Okay? And if you work in developer experience, the problem is even worse. You're like this guy on the screen. Every few weeks, you're like, "Oh, yeah, yeah, yeah, yeah, yeah.

**[00:53](https://www.youtube.com/watch?v=rT2Del5pwg4&t=53s)** Here's the new hotness." And then somebody else comes up, and they're like, "Well, can I use the, the new new hotness?" And you know, people have been doing that for years.

**[01:00](https://www.youtube.com/watch?v=rT2Del5pwg4&t=60s)** I've been working in developer experience for a long time. Everybody always shows up, and they're like, "Oh, can I use this tool that came out yesterday?" And you're like, "No, of course not."

**[01:07](https://www.youtube.com/watch?v=rT2Del5pwg4&t=67s)** And now we're like, "Uh, maybe yes." [laughs] Right? And what this leads to overall is the future is super hard to predict right now. So

**[01:19](https://www.youtube.com/watch?v=rT2Del5pwg4&t=79s)** I think a lot of people, a lot of CTOs, a lot of people who work in developer experience, to people who care about helping developers are asking themselves this question:

**[01:27](https://www.youtube.com/watch?v=rT2Del5pwg4&t=87s)** Are all of my investments gonna go to waste? Like, what can I invest in now that if I look back at the end of 2026, I'll be like, "I sure am glad that I invested in that for my developers."

**[01:39](https://www.youtube.com/watch?v=rT2Del5pwg4&t=99s)** And I think a lot of people have just decided, "Well, I don't know. I guess it's just coding agents, and I guess they'll fix every single thing about my entire company by themselves."

**[01:47](https://www.youtube.com/watch?v=rT2Del5pwg4&t=107s)** Which look, they're amazing, they're transformative, but it's not the only thing that you need to invest in as a software engineering organization. So we can clarify this by asking ourselves two questions.

**[01:58](https://www.youtube.com/watch?v=rT2Del5pwg4&t=118s)** The first one is, how can we use our understanding of the principles of developer experience to know what's gonna be valuable no matter what happens, okay? And what do we need to do to get the maximum possible value from AI agents?

**[02:14](https://www.youtube.com/watch?v=rT2Del5pwg4&t=134s)** Like, what would we need to fix at all levels outside of the agents in order to make sure that the agents and our developers can be as effective as possible?

**[02:24](https://www.youtube.com/watch?v=rT2Del5pwg4&t=144s)** And this isn't like a minor question. These are the sorts of things that could make or break you as a software business going into the future.

**[02:32](https://www.youtube.com/watch?v=rT2Del5pwg4&t=152s)** So let's talk about what some of those things are that I think are no-regrets investments that will help both our human beings and our agents. So the-- In general, one of the framings that I think about here is things that are inputs to the agents, things around the agents that help them be more effective.

**[02:49](https://www.youtube.com/watch?v=rT2Del5pwg4&t=169s)** And one of the biggest one is the development environment. What are the tools that you use to build your code? What package manager do you use? What linters do you run?

**[02:58](https://www.youtube.com/watch?v=rT2Del5pwg4&t=178s)** Those sorts of things. You wanna use the industry-standard tools in the same way the industry uses them, and ideally in the same way the outside world uses them, because that's what's in the training set.

**[03:12](https://www.youtube.com/watch?v=rT2Del5pwg4&t=192s)** And look, yes, you can write instruction files, and you can try your best to try to fight the training set and make it do something unnatural and unholy with some crazy amalgamation that or modification that you've made of those developer tools.

**[03:24](https://www.youtube.com/watch?v=rT2Del5pwg4&t=204s)** Like, you might, you invented your own package manager. You probably should not do that. You probably should undo that and try to go back to the way the outside world does software development because then you are not fighting the training set.

**[03:37](https://www.youtube.com/watch?v=rT2Del5pwg4&t=217s)** Um, and also it means, it means things like you can't use obscure programming languages anymore. Look, I'm a programming language nerd. I love those things. I do not use them anymore in my day-to-day agentic software development work.

**[03:50](https://www.youtube.com/watch?v=rT2Del5pwg4&t=230s)** As an enthusiast, I do come-- sometimes go and code on, you know, frontline, uh, software engineering languages, but not in my, like, real work anymore.

**[04:00](https://www.youtube.com/watch?v=rT2Del5pwg4&t=240s)** So what people ask me sometimes, "Does that mean, like, we're never gonna ever have any new tools again because we're always gonna be dependent on the tools that the model already knows?"

**[04:06](https://www.youtube.com/watch?v=rT2Del5pwg4&t=246s)** Probably not, because like I said, there's still gonna be enthusiasts. And also-- But, like, I would like to make a point. The thing that I'm talking about has always been a real problem.

**[04:15](https://www.youtube.com/watch?v=rT2Del5pwg4&t=255s)** Like, there's always some developer at the company has always come up to you and be like, "Can I use this technology that came out last week and has never been vetted in an enterprise to run my, like, one hundred thousand queries per second service that serves a billion users?"

**[04:28](https://www.youtube.com/watch?v=rT2Del5pwg4&t=268s)** And I'm like, "No, you can't do that now, and you can't do that yesterday. It's still the same."

**[04:34](https://www.youtube.com/watch?v=rT2Del5pwg4&t=274s)** Uh, another one is, in order to take action today, agents need either a CLI or an API to take that action. Yes, there's computer use. Yes, you can make them write Playwright and orchestrate a browser, but why?

**[04:47](https://www.youtube.com/watch?v=rT2Del5pwg4&t=287s)** Like, if you could have a CLI that the agent can just execute natively in its normal format that it understands the most natively, which is text interaction, why, why would you choose to do something else, especially in an area where accuracy matters dramatically and where that accuracy dramatically influences the effectiveness of the agent?

**[05:07](https://www.youtube.com/watch?v=rT2Del5pwg4&t=307s)** One of the most important things that you can invest in is validation. So any kind of objective, deterministic validation that you give an agent will increase its capabilities. So yes, sometimes you can create this with the agent, I'm gonna talk about that in a second, but it doesn't really matter how you get it or where you get

**[05:22](https://www.youtube.com/watch?v=rT2Del5pwg4&t=322s)** it from. You just need to think about, how do I have high-quality validation that produces very clear error messages? This is the same thing you always wanted, by the way, in your tests and your linters, right?

**[05:35](https://www.youtube.com/watch?v=rT2Del5pwg4&t=335s)** But it's even more important for the agents because the agents cannot divine what you mean by five hundred internal error with no other message, right? Like, they need a way to actually understand what the problem was and what they should do about it.

**[05:50](https://www.youtube.com/watch?v=rT2Del5pwg4&t=350s)** However, there is a problem here. So, you know, you think, "Okay, I'll just get the agent to do it. They'll write my tests, and then I'll be fine." But have you ever asked an agent to write a test on a completely untestable code base?

**[06:03](https://www.youtube.com/watch?v=rT2Del5pwg4&t=363s)** They do kind of what it's like is happening on the screen here. They will write a test that says, "Hey, boss, I pushed the button, and the button pushed successfully.

**[06:12](https://www.youtube.com/watch?v=rT2Del5pwg4&t=372s)** Test passed." Um, like, so there is a sort of a, a larger problem that a lot of enterprises have in particular, which is there's a lot of legacy code bases that either were not designed with testing in mind or were not designed with like high quality testing in mind.

**[06:30](https://www.youtube.com/watch?v=rT2Del5pwg4&t=390s)** Like maybe they just have like some very high level end-to-end tests, and they don't have like great unit tests that the agent can actually run iteratively in a loop and that will produce actionable and useful errors.

**[06:40](https://www.youtube.com/watch?v=rT2Del5pwg4&t=400s)** So another thing that you can invest in that will-- can be perennially valuable both to humans and to agents is structure of your systems and structure of your code bases.

**[06:50](https://www.youtube.com/watch?v=rT2Del5pwg4&t=410s)** Agents work better on better structured code bases. And for those of you who have never worked in a large enterprise and seen very old legacy code bases, you might not be familiar with what I'm talking about, but for those who have, you know that there are code bases that no human being could reason about in any kind

**[07:05](https://www.youtube.com/watch?v=rT2Del5pwg4&t=425s)** of successful way because the information necessary to reason about that code base isn't in the code base, and the structure of the code base makes the code base impossible to reason about by looking at it.

**[07:16](https://www.youtube.com/watch?v=rT2Del5pwg4&t=436s)** Yes, you-- the agents can do the same thing human beings do in that case, which is sort of go through an iterative process of trying to run the thing and see what breaks, but that decreases the capability of the agent so much compared to just it having the ability to just look at the code and reason about

**[07:32](https://www.youtube.com/watch?v=rT2Del5pwg4&t=452s)** it the exact same way that human capability is decreased. And of course, like I said, that all has to lead up to being testable. If the only thing I can do with your code base is push a button and know if the button pushed successfully and not see the explosion behind it, like if, if, if there's no

**[07:49](https://www.youtube.com/watch?v=rT2Del5pwg4&t=469s)** way to get that information out of the code base from the test, then the agent's not gonna be able to do that either unless it, it goes and refactors it or you go and refactor it first.

**[08:00](https://www.youtube.com/watch?v=rT2Del5pwg4&t=480s)** And, you know, there's a lot of talk about documentation. There's always been a lot of talk about documentation in the field of developer experience, in the field of improving things, and there's-- people go back and forth about it.

**[08:10](https://www.youtube.com/watch?v=rT2Del5pwg4&t=490s)** Engineers hate writing documentation, uh, and the value of it is often debated, like what kind of documentation you want or don't want, do or don't want. But here's the thing: the agent-- Let's just take this in the context of the agent.

**[08:24](https://www.youtube.com/watch?v=rT2Del5pwg4&t=504s)** The agent cannot read your mind. It did not attend your verbal meeting that had no transcript [laughs]

**[08:31](https://www.youtube.com/watch?v=rT2Del5pwg4&t=511s)** . Okay? Now, there are many companies in the world that depend on that sort of tribal knowledge to understand what the requirements are for the system, why the code is being written, what is the specification that we're, we're writing towards.

**[08:47](https://www.youtube.com/watch?v=rT2Del5pwg4&t=527s)** If things are not written down, and that sounds like blatantly obvious, but like there are a lot of things that are fundamentally written. Like if the code is comprehensible, like all the other steps are in that we've gotten to so far, you don't need to re-explain what's in the code.

**[09:04](https://www.youtube.com/watch?v=rT2Del5pwg4&t=544s)** So there's actually probably a whole class of documentation that we may not need anymore, where you can just ask the agent like, "Hey, tell me about the structure of this code base overall," and it'll just do it.

**[09:12](https://www.youtube.com/watch?v=rT2Del5pwg4&t=552s)** But it won't be able to ever know why you wrote it unless that's written down somewhere. Or things that happen outside of the program, like what is the shape of the data that comes in from this URL parameter, as an example.

**[09:26](https://www.youtube.com/watch?v=rT2Del5pwg4&t=566s)** Like if you have already written the code, there's a validator, and that does explain it. But if you haven't written the code yet, it doesn't know what comes in from the outside world.

**[09:34](https://www.youtube.com/watch?v=rT2Del5pwg4&t=574s)** So basically anything that can't be in the code or isn't in the code needs to somehow be written somewhere that the agent can access.

**[09:44](https://www.youtube.com/watch?v=rT2Del5pwg4&t=584s)** Now, we've covered sort of a few technical aspects of things that we need to improve, but there's a point about software development in general, and it-- that's always been true.

**[09:55](https://www.youtube.com/watch?v=rT2Del5pwg4&t=595s)** And one of-- and that's-- You've heard this. We spend more time reading code than writing it. The difference today is that writing code has become reading code. So even now when we are writing code, we spend more time reading it than actually typing things into the terminal.

**[10:14](https://www.youtube.com/watch?v=rT2Del5pwg4&t=614s)** And what that means is every software engineer becomes a code reviewer as basically their primary job. In addition, as anybody who has worked in a, in a shop that has deeply adopted agentic coding, we generate far more PRs than ever before, which has led to code review itself, the like the big scale code review, being a bottleneck.

**[10:41](https://www.youtube.com/watch?v=rT2Del5pwg4&t=641s)** So one of the things that we need to do is we need to figure out how to improve code review velocity, both for the big code reviews that we like where we-- you send a PR and somebody like, you know, writes comments on it and you go back and forth, and also just the iterative process of working

**[10:56](https://www.youtube.com/watch?v=rT2Del5pwg4&t=656s)** with the agent. How do you speed up the-- a person's ability to look at code and know what to do with it? So

**[11:05](https://www.youtube.com/watch?v=rT2Del5pwg4&t=665s)** the principles are pretty similar for both of those, but the exact way you implement them is a little bit different. What you care about the most is making each individual response fast.

**[11:16](https://www.youtube.com/watch?v=rT2Del5pwg4&t=676s)** You don't actually want to shorten the whole timeline of code review generally because code review is a quality process. It's the same thing with agent iteration. Like what you want with agent iteration is you want to get to the place where you've got the right result.

**[11:32](https://www.youtube.com/watch?v=rT2Del5pwg4&t=692s)** You don't wanna like just be like, "Well, I guess I've hit my five-minute time limit, so I'm gonna check in this garbage that doesn't work." Right? You, you c-- But what you do want is you want the iterations to be fast.

**[11:41](https://www.youtube.com/watch?v=rT2Del5pwg4&t=701s)** Not just the agent's iterations, but the human response time to the agent to be fast. And in order to do that, they have to get very good at doing code reviews or knowing what the next step is to do with a lot of code.

**[11:54](https://www.youtube.com/watch?v=rT2Del5pwg4&t=714s)** At the big code review level, one thing that I see that I think is sort of a social disease that has infected a lot of companies is when people want PR reviews, they just send a Slack message to a team channel and say, "Hey, could one of the ten of you review my PR?"

**[12:09](https://www.youtube.com/watch?v=rT2Del5pwg4&t=729s)** And what-- And you know what that means is one person does all those reviews. That's what really happens. There, there's like, a- and when you look at the code review stats of teams like that, there's one person who has, like, 50, and the other person have, like, three, two, five, seven, because there's just one person who's, like,

**[12:23](https://www.youtube.com/watch?v=rT2Del5pwg4&t=743s)** super responsive. So but what that means is if you start generating dramatically more PRs, that one person cannot handle the load. You have to distribute it, and really the only way to distribute it is to assign it to specific individuals, have a system that distributes it among those s- individuals, and then set SLOs that have some mechanism

**[12:40](https://www.youtube.com/watch?v=rT2Del5pwg4&t=760s)** of enforcement. And another thing is, like, that GitHub, for example, is not very good at today, is making it clear whose turn it is to take action. Like, I left a bunch of comments on your PR.

**[12:52](https://www.youtube.com/watch?v=rT2Del5pwg4&t=772s)** Uh, you now responded to one of my comments. Should I come back again now? Oh, wait, no, no, now you pushed a new change. Should I come back now?

**[13:02](https://www.youtube.com/watch?v=rT2Del5pwg4&t=782s)** Okay, no. Oh, no, now you've responded to more comments. What I rely on mostly is people telling me in Slack, "I'm ready for you to review my PR again," which is a terrible and inefficient system.

**[13:14](https://www.youtube.com/watch?v=rT2Del5pwg4&t=794s)** And another thing you gotta think about a lot is the quality of code reviews, and I mean this, once again, both for the individual developers doing it with the agent and the people doing it in the code review pipeline.

**[13:29](https://www.youtube.com/watch?v=rT2Del5pwg4&t=809s)** You have to keep holding a high bar. I know that people have other opinions about this, and yes, depending on the timeline that you expect your software to live, you might not need as much software design.

**[13:40](https://www.youtube.com/watch?v=rT2Del5pwg4&t=820s)** Like, look, it's ... Software design is not the goal of perfection. It's a goal of good enough and better than you had before, right? But sometimes good enough for a very long-lived system is a much higher bar than people expect it to be,

**[13:54](https://www.youtube.com/watch?v=rT2Del5pwg4&t=834s)** and if you don't have a process that is capable of rejecting things that shouldn't go in, you'll p- very likely actually see decreasing productivity gains from your agentic coders over time as the system becomes harder and harder for both the agent and the human to work with.

**[14:10](https://www.youtube.com/watch?v=rT2Del5pwg4&t=850s)** The problem is this: in many companies, we have the people who are the best code reviewers not doing any of their time doing code review. They are spending all their times in meetings, doing high-level reviews, doing strategy, and so we aren't teaching junior engineers to be better software engineers and to be better code reviewers.

**[14:32](https://www.youtube.com/watch?v=rT2Del5pwg4&t=872s)** So we have to have some mechanism that allows the people who are the best at this to do this through apprenticeship. If somebody else has a better way of doing this than doing code reviews with people, I would love to know, because in the 20-plus years that I've been doing this, I have never found a way to

**[14:46](https://www.youtube.com/watch?v=rT2Del5pwg4&t=886s)** teach people to be good code reviewers other than doing good code reviews with them.

**[14:54](https://www.youtube.com/watch?v=rT2Del5pwg4&t=894s)** Now, if you do ... If you don't do all the things that I talked about, what is the danger? The danger is you take a bad code base with a confusing environment, you give it to an agent or a developer working with that agent.

**[15:10](https://www.youtube.com/watch?v=rT2Del5pwg4&t=910s)** The agent produces relative levels of nonsense, and the developer experiences more or less frustration, and depending on how persistent they are, at some point they give up, and they just send their PR off for review.

**[15:25](https://www.youtube.com/watch?v=rT2Del5pwg4&t=925s)** They're like, "I think it works," right? And then if you have low-quality code reviews or code reviewers who are overwhelmed, they go, "I don't know. I don't know what to do with this.

**[15:35](https://www.youtube.com/watch?v=rT2Del5pwg4&t=935s)** I guess it's okay," and you just have lots and lots and lots of bad rubber-stamp PRs that keep going in, and you get into a vicious cycle where what I expect to occur and what my prediction is is if you are in this cycle, uh, your agent productivity will decrease consistently through the year.

**[15:52](https://www.youtube.com/watch?v=rT2Del5pwg4&t=952s)** On the other hand, we live in an amazing time where if we increase the ability of the agents to help us be productive, then they can actually help us be more productive, and we actually get into a virtuous cycle instead, where we actually accelerate more and more and more and more.

**[16:10](https://www.youtube.com/watch?v=rT2Del5pwg4&t=970s)** And yes, some of these things sound like very expensive fundamental investments, but I think now is the time to make them, because now is one of the times you're gonna have the biggest differentiation in your business in terms of software engineering velocity if you can do these things versus other in- industries or companies that can't structurally do

**[16:28](https://www.youtube.com/watch?v=rT2Del5pwg4&t=988s)** these things. So to summarize, here's a few things. Not literally everything in the world you could do that's no regrets, but you can standardize your development environments. You can make CLIs or APIs for anything that needs a CLI or API.

**[16:42](https://www.youtube.com/watch?v=rT2Del5pwg4&t=1002s)** Those CLIs or APIs have to run at development time, by the way, too. Another big thing that people miss is sometimes they have things that only run in CI.

**[16:50](https://www.youtube.com/watch?v=rT2Del5pwg4&t=1010s)** If your CI takes 15, 20 minutes, and you know, agents are, like, way more persistent and patient than a human being is, so, like, but they're also more error-prone than human beings are.

**[17:01](https://www.youtube.com/watch?v=rT2Del5pwg4&t=1021s)** So, like, they will run the thing and then run your test, and then run the thing and then run your test, and then run the thing and then run your test, and they'll do it, like, five times in a row.

**[17:07](https://www.youtube.com/watch?v=rT2Del5pwg4&t=1027s)** If that takes 20 minutes, your developers' productivity is gonna be shot to heck, whereas if it t- takes 30 seconds, you're gonna have a ... They're gonna have a much better experience.

**[17:17](https://www.youtube.com/watch?v=rT2Del5pwg4&t=1037s)** You can improve validation. You can refactor for both testability and the ability to reason about the code base. You can make sure that all the external context and your intentions, the why, is written down.

**[17:27](https://www.youtube.com/watch?v=rT2Del5pwg4&t=1047s)** You can make every response during code review faster, and you can raise the bar on code review quality. But if you look at all of these things, there's one lesson and one principle that we take away from all these things that covers even more things than this,

**[17:40](https://www.youtube.com/watch?v=rT2Del5pwg4&t=1060s)** and it's basically that what's good for humans is good for AI. And the great thing about this- [applause] One second. The great thing about this is that it means that when we invest in this thing, we will help our developers no matter what.

**[17:55](https://www.youtube.com/watch?v=rT2Del5pwg4&t=1075s)** Even if sometimes we miss on helping the agent, we are guaranteed to help the humans. Thank you very much. [applause] [upbeat music]
