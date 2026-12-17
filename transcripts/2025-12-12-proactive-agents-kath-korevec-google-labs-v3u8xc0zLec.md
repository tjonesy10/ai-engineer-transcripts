---
title: "Proactive Agents – Kath Korevec, Google Labs"
video_id: "v3u8xc0zLec"
url: "https://www.youtube.com/watch?v=v3u8xc0zLec"
upload_date: "2025-12-12"
date_precision: "exact"
duration: "16:51"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3032
---

# Proactive Agents – Kath Korevec, Google Labs

[Watch on YouTube](https://www.youtube.com/watch?v=v3u8xc0zLec) · uploaded 2025-12-12 · 16:51 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/v3u8xc0zLec-proactive-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=v3u8xc0zLec&t=0s)** [upbeat electronic music] I'm so excited to be here.

**[00:22](https://www.youtube.com/watch?v=v3u8xc0zLec&t=22s)** Uh, I love New York, and I love meeting everybody here. And I am Kath Korevec. I'm from Google Labs, and I work on this little team called Ada, and I'm gonna be talking about some of the stuff that we've been doing on this project called Jules.

**[00:36](https://www.youtube.com/watch?v=v3u8xc0zLec&t=36s)** So a few months ago, in my household, our dishwasher broke, and while it was being repaired, my husband decided that he was going to do all the dishes. And so he told me he was gonna do this, but every single night, I found myself reminding him to do the dishes.

**[00:51](https://www.youtube.com/watch?v=v3u8xc0zLec&t=51s)** And you can imagine, that got old pretty fast. And I realized that even though I wasn't physically washing the dishes, I was still carrying this mental load. And I know a lot of you can probably relate to this.

**[01:02](https://www.youtube.com/watch?v=v3u8xc0zLec&t=62s)** I was keeping track of whether or not that task was done, following up, making sure that things kept moving. And I realized in that moment that that's exactly where we are with asynchronous agents today.

**[01:14](https://www.youtube.com/watch?v=v3u8xc0zLec&t=74s)** They can handle some of the work, but we're still the ones as developers carrying that mental load and monitoring them. So here's the truth. Humans, we are serial processors, not parallel ones.

**[01:28](https://www.youtube.com/watch?v=v3u8xc0zLec&t=88s)** We can juggle multiple goals, but we execute them in sequence, not all at once. When you manually kick off a task in Jules, you're usually waiting to be able to move on, and it's that pause, it's that gap in attention where we really lose momentum.

**[01:44](https://www.youtube.com/watch?v=v3u8xc0zLec&t=104s)** And this is actually backed up by science, where, uh, humans actually think-- we think we're multitaskers, but we're actually executing many tasks very rapidly. But switching between these tasks comes with a huge cost.

**[01:58](https://www.youtube.com/watch?v=v3u8xc0zLec&t=118s)** It can cost up to forty percent of your productive time. So that's, like, half a day lost to switching contexts and reloading. So if humans are unitaskers, what's the solution here with agents?

**[02:13](https://www.youtube.com/watch?v=v3u8xc0zLec&t=133s)** So for async agents, in order, in order for them to succeed, developers can't be expected to babysit them.

**[02:21](https://www.youtube.com/watch?v=v3u8xc0zLec&t=141s)** We've all seen that post on Twitter of sixteen different Claude Code tasks running in parallel on sixteen different terminals on three different huge browser... or huge monitors. And when I first saw this, I thought, "God forbid that that is the DevX of the future."

**[02:37](https://www.youtube.com/watch?v=v3u8xc0zLec&t=157s)** I wanna... I don't wanna manage work. I don't wanna manage my agents. I wanna be a coder. I wanna build. And so we need to think, we need, uh, uh, collaborators in our system that we can trust, agents that really understand context, can anticipate our needs, and they know really when to step in.

**[02:56](https://www.youtube.com/watch?v=v3u8xc0zLec&t=176s)** And then, uh, I think finally we're reaching that point with models where they're getting better and better at executing end to end as long as they understand what our goals are clearly.

**[03:08](https://www.youtube.com/watch?v=v3u8xc0zLec&t=188s)** And that's where trust really becomes this unlock, where you can trust s- the system to know what's missing, to fill in the gaps, and to really keep progress moving forward while you manage on something else, wh- where...

**[03:20](https://www.youtube.com/watch?v=v3u8xc0zLec&t=200s)** while you focus on what matters most. And essentially, we want Jules to do the dishes without being asked. So most AI developer tools today are fundamentally reactive. You open up your CLI or your IDE, and you ask the agent to do something, and it responds.

**[03:35](https://www.youtube.com/watch?v=v3u8xc0zLec&t=215s)** Or it waits for you to start typing, and then it autocompletes a suggestion. And there's a benefit to this model. It's very efficient. It only uses compute when you explicitly ask for it.

**[03:45](https://www.youtube.com/watch?v=v3u8xc0zLec&t=225s)** But the real question I'm asking myself is, "Is this how I wanna manage AI?" And if you think about in the future, imagine a world where compute is not a limiting factor anymore.

**[03:56](https://www.youtube.com/watch?v=v3u8xc0zLec&t=236s)** Instead of a single reactive assistant for instructions, you could have dozens of small proactive agents working with you in parallel, quietly looking for patterns, noticing friction, and taking on the boring tasks that you don't wanna do before you even ask.

**[04:14](https://www.youtube.com/watch?v=v3u8xc0zLec&t=254s)** It can do things like fixing authentication bugs that you've been avoiding, uh, updating configs, flagging potential order, uh, errors, preparing mi- uh, migrations, and all of this can happen in the background, triggered off of things in my natural workflow.

**[04:30](https://www.youtube.com/watch?v=v3u8xc0zLec&t=270s)** So I really think there are four essential ingredients that make up proactive systems today. There's observation. The agent has to really continually understand what is happening and of what your code changes are, what your patterns are, what your workflow is, et cetera, to get context about your entire project.

**[04:46](https://www.youtube.com/watch?v=v3u8xc0zLec&t=286s)** And then there's personalization, and this one's difficult. It has to learn how you work, what you care about, what you tend to ignore, what your preferences are, the code that you absolutely don't wanna ever touch.

**[04:56](https://www.youtube.com/watch?v=v3u8xc0zLec&t=296s)** And then it has to be timely as well. If it comes in too soon, it's gonna interrupt you, and if it's too late, then the moment is lost. And it also has to work seamlessly across your workflow.

**[05:06](https://www.youtube.com/watch?v=v3u8xc0zLec&t=306s)** It has to insert itself into spaces where you naturally work already, in your terminal, in your repository, in your IDE, not forcing you to go somewhere else to some application that's separate or that you forgot about.

**[05:19](https://www.youtube.com/watch?v=v3u8xc0zLec&t=319s)** So bringing all these tools together, you can imagine, is not trivial. [upbeat electronic music] [laughs] [audience laughing]

**[05:26](https://www.youtube.com/watch?v=v3u8xc0zLec&t=326s)** Someone's running this presentation. Um, and, uh, you, you wanna be able to ask your agent to understand your workflow and anticipate your needs and then intervene at exactly the right moment without breaking your workflow.

**[05:41](https://www.youtube.com/watch?v=v3u8xc0zLec&t=341s)** And that's when it really starts to feel like magic. The interesting thing is pro- these proactive systems are all around us today. One of my favorite examples is Google Nest, where you put it in your house, you install it, and then you configure it, and then it starts to learn your habits as you leave the house, as

**[05:58](https://www.youtube.com/watch?v=v3u8xc0zLec&t=358s)** you come back, uh, as you go to sleep, as you wake up in the morning, and then pretty soon you don't have to think about climate control in your house anymore because it's learned what your habits are.

**[06:08](https://www.youtube.com/watch?v=v3u8xc0zLec&t=368s)** Another one is your own body. Your heart rate elevates as you go for a run or start to work out, or it anticipates that you're about to fall, and so it reacts before you consciously think, "I'm gonna put my hand out."

**[06:20](https://www.youtube.com/watch?v=v3u8xc0zLec&t=380s)** So when you look at it like that, proactivity is actually not that-- proactivity for AI is actually not that futuristic. It's very familiar, and it is very human, and that's exactly the point.

**[06:32](https://www.youtube.com/watch?v=v3u8xc0zLec&t=392s)** What we're building is tools that behave more like a good collaborator and less like command line utilities. So we're already doing this in this tool called Jules, which is this, uh, proactive, asynchronous, autonomous coding agent from Google Labs.

**[06:47](https://www.youtube.com/watch?v=v3u8xc0zLec&t=407s)** And we're doing this in kind of three levels of, of, uh, proactivity. Level one is where a collaboration really starts to emerge, and this is how Jules works today, where it can detect things like missing tests, unused dependencies, unsafe patterns, and then it starts to automatically fix those things as it's doing other, other tasks that you've asked

**[07:07](https://www.youtube.com/watch?v=v3u8xc0zLec&t=427s)** it to do. This is sort of like this attentive sous chef in your workflow where it's keeping the kitchen clean, the knives sharp, the kitchen, uh, stocked, so that you can focus on what comes next, and that's the beginning of proactive software.

**[07:21](https://www.youtube.com/watch?v=v3u8xc0zLec&t=441s)** At level two, the agent becomes more contextually aware of the entire project. It observes how you work, the code you write. If you're a back-end engineer, maybe you need help with React.

**[07:32](https://www.youtube.com/watch?v=v3u8xc0zLec&t=452s)** If you're a designer, maybe it wants you to-- may-maybe it'll help, uh, uh, write the database schema. And then it learns what your frameworks are and what your deployment style is, et cetera, and this is the kitchen manager.

**[07:43](https://www.youtube.com/watch?v=v3u8xc0zLec&t=463s)** This is the person in your workflow keeping the rhythm and anticipating what you need next. And then comes level three, and this is what we're working on pretty hard right now going into December, and I'll show you a little bit of what we're, what we're gonna be shipping in December in a minute.

**[07:58](https://www.youtube.com/watch?v=v3u8xc0zLec&t=478s)** But level three is where things start to converge around that context. It's where the agent starts to understand not just context, but also consequence, how these choices are actually affecting the users of your products, the performance, and the outcomes.

**[08:13](https://www.youtube.com/watch?v=v3u8xc0zLec&t=493s)** And at that level, we have this thing, Jules. We also have an agent called Stitch, which is a design agent, and another one we're building called Insights, which is a data agent, and they're all coming together to build this collective intelligence across your application.

**[08:26](https://www.youtube.com/watch?v=v3u8xc0zLec&t=506s)** Jules can see what's breaking in the software, Stitch understands how users are interacting with it, and Insights connects behaviors from real-world signals like analytics, telemetry, and conversion rates. And then together, they can propose improvements across boundaries of how the system all works together, doing things like performance fixes to improve UX and then design changes to prevent regressions,

**[08:51](https://www.youtube.com/watch?v=v3u8xc0zLec&t=531s)** and then all of that is organized based on live data. So the trick here is that the human stays firmly in the loop. You're observing what the agents are doing, you're refining when you, when they, when you need to intervene, and then you're redirecting it when it has, when it has been misdirected.

**[09:09](https://www.youtube.com/watch?v=v3u8xc0zLec&t=549s)** So level three isn't really about autonomy anymore. It's actually about alignment to your project, aim-- ag-agents and humans collaborating together across the full life cycle of your project.

**[09:23](https://www.youtube.com/watch?v=v3u8xc0zLec&t=563s)** So right now, Jules is focused on this code awareness piece. It understands the environment, the frameworks, and the project structures, and we're moving towards more of that system awareness.

**[09:33](https://www.youtube.com/watch?v=v3u8xc0zLec&t=573s)** So things that we're introducing in Jules now, we've added something called Memory, which I'm sure a lot of you are familiar with. It's the ability for Jules to write its own memories, and you can edit them and interact with them.

**[09:44](https://www.youtube.com/watch?v=v3u8xc0zLec&t=584s)** It can edit them, and it understands that and builds this memory and context and knowledge of, of your project as you work with it. We've added a critic agent, which works adversarially with Jules to make sure that the code is, is high quality, but then also does a full code review.

**[10:00](https://www.youtube.com/watch?v=v3u8xc0zLec&t=600s)** And then we've added verification where Jules will write a Playwright script, take a screenshot, and then put that back into the trajectory for you to validate. And then we're also doing things like adding, uh, a to-do bot that will look through your code and look through your repository and pick up on anything that-- where you've said, "This

**[10:18](https://www.youtube.com/watch?v=v3u8xc0zLec&t=618s)** is a to-do I wanna get to in the future," and it will start to proactively work on those things with that context. We're also adding in things like best practices, where Jules will understand best practices and start to suggest those, and also environment setup.

**[10:32](https://www.youtube.com/watch?v=v3u8xc0zLec&t=632s)** We have an environment agent that we use internally for running evals, and we're extending that externally to better understand how environment, how your environments work and, and set those up for you.

**[10:43](https://www.youtube.com/watch?v=v3u8xc0zLec&t=643s)** And then we also are adding something called the just-in-time context. It's like a Jules cheat sheet, where if it's doing something very specific, it can, and, and gets stuck, it can just immediately look at that cheat sheet instead of reaching out to you.

**[10:56](https://www.youtube.com/watch?v=v3u8xc0zLec&t=656s)** So this is all moving Jules very close to being that proactive teammate, not just this reactive assistant. Okay, so this morning, I was talking to my team back in San Francisco, and I was thinking, "Okay, I'm gonna do a live demo," but the live demo gods did not align with me this morning.

**[11:13](https://www.youtube.com/watch?v=v3u8xc0zLec&t=673s)** We still have CLs that are being pushed to staging right now. So I'm gonna walk you through a little bit of this, and if you know Jed, he's gonna, I think, be talking tomorrow.

**[11:22](https://www.youtube.com/watch?v=v3u8xc0zLec&t=682s)** We're gonna, um, affectionately try to fix Jed's code here. [laughs] Um, so this is a view of, of proactivity, and this is, this is Jules where you prompt it, and the first thing you, that you do when you configure and enable proactivity is Jules will index your entire, uh, code base.

**[11:39](https://www.youtube.com/watch?v=v3u8xc0zLec&t=699s)** It'll index your directory and start looking for things that it can do, and then it'll sh- that'll show up on the screen. So right here, we're looking at a little bit more in this, um, in this repository, adk-python.

**[11:52](https://www.youtube.com/watch?v=v3u8xc0zLec&t=712s)** And, uh, and it's indexed the repository, and it's found a bunch of to-dos. It's found a bunch of best practices that it can update, and it's giving me some signal about what it's finding.

**[12:02](https://www.youtube.com/watch?v=v3u8xc0zLec&t=722s)** And so you can see the signal is high confidence, medium confidence, and low. And so it's actually telling me what it thinks it can achieve based on what's in my code and what it wants to do.

**[12:14](https://www.youtube.com/watch?v=v3u8xc0zLec&t=734s)** And that's, so it has high confidence in green, medium in purple, low in yellow way down at the bottom. Um, and so I can go through this, and I can manually click these up and say, "I wanna start these," and so I don't have to think about the prompt.

**[12:28](https://www.youtube.com/watch?v=v3u8xc0zLec&t=748s)** I don't have to look at the code. I don't... I, I can do kind of less cognitive load here. We're working on something to just start these automatically, and so that's coming in the future.

**[12:37](https://www.youtube.com/watch?v=v3u8xc0zLec&t=757s)** But I can also delete these. I can say, "Hey, this one isn't, isn't for me, isn't good." And so once it gets started on a task, I can kind of drill into it and see a little bit more.

**[12:46](https://www.youtube.com/watch?v=v3u8xc0zLec&t=766s)** I can peek into the code that it is suggesting, uh, that, uh, it's suggesting it work on. I can find the location of that code, and it also gives me some rationale about why it wants to work on that code, why, what it's doing, et cetera.

**[13:01](https://www.youtube.com/watch?v=v3u8xc0zLec&t=781s)** And so it's giving me a lot more context and helping me trust that it knows what to do here.

**[13:09](https://www.youtube.com/watch?v=v3u8xc0zLec&t=789s)** Okay, so that's proactivity. That's coming in December, and hopefully we'll be able to give that to everybody here. Uh, we're very excited about it, and I wanna tell you a little story about, uh, something my husband and I were working on just to kind of set, set, wrap things up.

**[13:27](https://www.youtube.com/watch?v=v3u8xc0zLec&t=807s)** We, uh, tinker a bunch with hardware, and we live on this slow street in the middle of San Francisco in [REDACTED:location]. And so on Halloween, we get a lot of people walking by our house, and so we were trying to take advantage of that with our Halloween decorations.

**[13:40](https://www.youtube.com/watch?v=v3u8xc0zLec&t=820s)** And so we built this six-foot animatronic head that sits in the front of our house. It's this old Victorian house. And he sculpted it out of foam, epoxy, and fiberglass, and then I...

**[13:54](https://www.youtube.com/watch?v=v3u8xc0zLec&t=834s)** Our, our kids also called this lovingly the bald head [laughs] and it's based off of, if you ever j- see- saw Pee-wee Herman from the '80s, it's based off of the Pee-wee Herman Pee-wee's Big Adventure's head.

**[14:05](https://www.youtube.com/watch?v=v3u8xc0zLec&t=845s)** Um, so while my husband was doing this, I was spending my time working with Jules on updating the firmware, controlling the stepper motors, working on the, um, on the LEDs and the sensors.

**[14:16](https://www.youtube.com/watch?v=v3u8xc0zLec&t=856s)** And for me, that's the fun part for me is, like, really getting creative with what the LEDs are doing. So I wanted to focus on that, the LED animations, but I ended up spending most of my time actually fixing bugs and swapping libraries and doing things like that.

**[14:31](https://www.youtube.com/watch?v=v3u8xc0zLec&t=871s)** So what I would do is I would prompt Jules, I'd wait 10 minutes, and then I would repeat. And I found that process very, very tedious, and what I wanted was actually Jules to do the research.

**[14:43](https://www.youtube.com/watch?v=v3u8xc0zLec&t=883s)** I wanted it to handle the, the ugly parts, where it was researching how to fix a bug, uh, doing the debugging itself, and I wanted it to do this so that I could focus on the creative parts.

**[14:55](https://www.youtube.com/watch?v=v3u8xc0zLec&t=895s)** I wanted the eyes to move and, like, follow people as they walked down the street and, like, have lasers coming out of its eyes and stuff like... I mentioned it was Halloween.

**[15:03](https://www.youtube.com/watch?v=v3u8xc0zLec&t=903s)** It was very scary. Uh, and, and this... But, but I couldn't really do as much of that, and I ended up actually not shipping as much as I wanted to with this animatronic bald head.

**[15:14](https://www.youtube.com/watch?v=v3u8xc0zLec&t=914s)** And so it's that gap that we actually wanna close. It's the space betwe- with Jules. It's the space between that tool friction and creative freedom that we're trying to unlock with these kinds of proactive agents.

**[15:28](https://www.youtube.com/watch?v=v3u8xc0zLec&t=928s)** So what I really want you guys to take away from it, I give this advice to the, the folks on, on the Jules team a lot, is that the product we build today actually won't be the proj- the products that we have in the future.

**[15:42](https://www.youtube.com/watch?v=v3u8xc0zLec&t=942s)** And I think a lot of us know that, but in reality, I want everybody in this room and everyone building, working with AI to be able to take those big steps.

**[15:51](https://www.youtube.com/watch?v=v3u8xc0zLec&t=951s)** I think the patterns that we rely on today, Git, uh, your, your IDEs, even the code, how we think about the code itself might not exist a year from now, might not exist six months from now, and that's the exciting part for me.

**[16:05](https://www.youtube.com/watch?v=v3u8xc0zLec&t=965s)** It's sort of we get to invent the future right now. We get to describe and decide how software is made and built, uh, kind of all the people in this room.

**[16:14](https://www.youtube.com/watch?v=v3u8xc0zLec&t=974s)** So my, my challenge to you is to not be afraid to question the old ways of how you're building software, 'cause really the future is coming faster than any of us know.

**[16:26](https://www.youtube.com/watch?v=v3u8xc0zLec&t=986s)** It's probably already here, and the cool thing is, we get to build it together. Thank you. [upbeat music]
