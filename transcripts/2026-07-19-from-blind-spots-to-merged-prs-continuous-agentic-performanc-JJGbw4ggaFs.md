---
title: "From Blind Spots to Merged PRs: Continuous Agentic Performance Optimization - May Walter, Hud"
video_id: "JJGbw4ggaFs"
url: "https://www.youtube.com/watch?v=JJGbw4ggaFs"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "22:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3732
---

# From Blind Spots to Merged PRs: Continuous Agentic Performance Optimization - May Walter, Hud

[Watch on YouTube](https://www.youtube.com/watch?v=JJGbw4ggaFs) · uploaded 2026-07-19 · 22:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/JJGbw4ggaFs-from-blind-spots-merged-prs-continuous-agentic))

## Transcript

**[00:01](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1s)** Hi, everyone. I don't know if you're familiar with what I'm about to show, but remember when someone from the product is, like, saying that some page is too slow and maybe we can optimize it, and then someone from engineering would say, "Yeah, probably, but we'd have to dig in to find out, so we just kind of leave

**[00:20](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=20s)** it as is." And then a few weeks later, Jenny would say, "No, no, no, but it's actually way too slow now. We have to prioritize it. How long is it gonna take?"

**[00:30](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=30s)** And we would say something like, "Well, somewhere between an hour and a week. We'd have to look at it to find out."

**[00:38](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=38s)** And then when she asks, "Who can even dig in?" The answer is only Dave. He's the only one who kinda knows that code, and everyone else who wrote it left a decade ago.

**[00:50](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=50s)** And amazingly, this still happens in teams all the time because we would know how much time it takes to do a specific optimization, but we never know how long it's gonna take to investigate it and to find it.

**[01:04](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=64s)** And miraculously, every time we look, we, we actually find things that can be done around performance and stability. But we never stop to proactively look for them because it doesn't make sense.

**[01:16](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=76s)** So hi, I'm Mai, co-founder and CTO at Hud. We're building a runtime intelligence layer for coding agent that captures function-level context and deep forensic context on things that matter so that coding agents can help you fix what's going on with production.

**[01:31](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=91s)** And as a part of that, we built an agentic workflow that helps with continuously optimizing performance of production applications. And I'm gonna share a bit more about what we built, what were the challenges along the way, and hopefully you can take something out of it and apply it in your day-to-day.

**[01:50](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=110s)** So we're surrounded by a lot of agentic PRs that all look kind of good to us, and one agent wrote them, and the other one says, "Yeah, I, I went over it, and it looks fine."

**[02:04](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=124s)** And we still feel that urge to, to verify before we just merge it to production.

**[02:12](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=132s)** And then when it doesn't work, we end up asking ourself, "How the hell did we get to this place?" And if you feel like that, I want you to know that you're not alone.

**[02:21](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=141s)** So Google just published their DORA metrics for 2026, and we can see that the biggest impact of AI adoption on engineering is individual effectiveness or that feeling of, "Oh my God, I'm so fast.

**[02:35](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=155s)** I can do everything in the world." And for me personally, lack of sleep is another symptom of that. But the second one is software delivery and stability. And the throughput is actually not impacted as much as we expected.

**[02:49](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=169s)** So we basically feel more effective. We're more effective individually, but as a team, our throughput is kind of the same, and our software breaks more often, which is not exactly what we were hoping for with this AI revolution just yet.

**[03:04](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=184s)** But maybe there's an agent for that, and if we can build faster with AI and we can fix faster with AI,

**[03:10](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=190s)** then we can get those gains that we were talking about.

**[03:14](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=194s)** So I'm going to start with why we even wanted to do this. Then we're gonna go over the tech and the process, which I think is also really important, and then share some gotchas and takeaways along the way.

**[03:26](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=206s)** So debt leaks kind of faster than we can bail. We have these issues that we ignore because they're not important enough. Then they degrade to the point where they are important enough, and then we reach this crisis mode where we are all hands on deck.

**[03:41](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=221s)** We fix it in emergency mode, and then we go straight back to ignoring, which is a leaky bucket by definition. And that mostly happens because the research phase is a black box.

**[03:55](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=235s)** It could take an hour or weeks, and we have to pay that debt and to make sure that we spend time and engineer, engineering time on it in order to even know what can be done about it.

**[04:07](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=247s)** And that's hard. It's legitimately hard to prioritize something where you're not sure exactly what you're gonna get out of it.

**[04:13](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=253s)** But what if we can automate that investigation? So we can basically run on a weekly basis with real production context, analyze the sweet spot and the f- and flag the high ROI opportunities in a way that's scored so it runs automatically without us having to stop and do something about it.

**[04:31](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=271s)** It has the production context in mind and can give a high IR- ROI scored performance opportunities of the things that are easy and impactful, kind of like that performance sprint that you run every few months, just automated.

**[04:46](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=286s)** Now let's talk about how we can actually do it, because the dream is very nice but, but devil's in the detail.

**[04:54](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=294s)** So first of all, we wanted an infrastructure for the agentic workflows that would be vendor neutral in terms of compute and where it runs, in terms of the harness, and in also in terms of the model.

**[05:05](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=305s)** Things are changing all the time. We wouldn't want to constrain ourself to a specific vendor, specific model, or anything like that. And especially like with Hud, we want our customers to be able to use whatever agents they wish.

**[05:19](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=319s)** We also want it to be secure in terms of the tool calls, permissions, and authentication. We want some trigger system, whether those are scheduled runs like the weekly run or a set of webhooks.

**[05:30](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=330s)** For example, if we see some SLO breach, we would want to investigate it. And we really wanted it to be easy to maintain and update over time. I think one of the biggest learnings we've had with agentic workflows is that even if they work out of the box or we get to a point where we're happy about

**[05:47](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=347s)** them, in time we evolve and our expectations go up. So just being able to maintain and update those logics and build that feedback loop was very important for us so that it's reliable and that people actually trust the outcome.

**[06:01](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=361s)** Specifically, we chose to work with GitHub Agentic Workflows for that, um, and we can choose whatever agent we wanna work with and build the, the workflows on top of that, but there are many other great tools that could be used for that.

**[06:15](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=375s)** So this is basically how it looks like. You can see that there's a description of the job and the goal and the analysis, and then we basically go over the GitHub repository and generate that weekly deep insight report, analyzing production data and finding those low-hanging, high ROI opportunities.

**[06:36](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=396s)** So for this specific setup, GitHub Actions runs weekly, and it uses Claude Code, that was our specific choice, and then captures the runtime intelligence of Hud via MCP so that we can basically look at the different endpoints, connect to the function level of what happens there, and send the reports to Slack.

**[06:57](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=417s)** Of course, that could've been Teams or an email or anything like that. It could've been Cursor or Copilot. It's just the setup which we started with, um, to make sure that we have something that runs without us in the loop and sends that report to somewhere we actually live in, which is Slack.

**[07:16](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=436s)** So we wanna take the production context, the traces, the queries, the latencies, then analyze them with the agent, score and flag which opportunities matter. Because if you can optimize something but it runs every three weeks, or you can like reduce 20 milliseconds, then it doesn't matter.

**[07:36](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=456s)** And then the most important part here is the diff and the evidence. So the agent actually fixes it, reruns the tests, and sees the impact that it had on that specific flow that was optimized so that the human gets something after we already detected it, we understood the root cause, we understood why it matters to the business,

**[07:59](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=479s)** and we verified that the fix actually impacted that time, and then a human reviews that and the loop is actually closed. So it's not, "Hey, I have this idea of something you can do."

**[08:10](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=490s)** It's, "Here's something that works and we believe would make an impact on these specific business flows in production that are running 7,000 times a week."

**[08:21](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=501s)** And then the human gets in the loop as a review gate. And of course it didn't work out of the box if you were wondering. So the first hurdle we had along the way is what we called plausible unverified.

**[08:36](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=516s)** So the agent would suggest a fix, it sounds right, it would look fairly real, and then after we verified it, it, it just didn't work. And it's, it's right that the agent suggested something that could theoretically cause that slowdown, but what we wanted is to ground it on what's actually happening in production.

**[08:57](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=537s)** Second part was complex queries. Um, we specifically use ClickHouse, which is an amazing columnar database, but it's also slightly different than the classic SQL patterns, and I'll talk about that in a bit.

**[09:11](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=551s)** And third one is the lazy fix. I'm sure you guys also experienced that when something throws an exception and then the agent says, "Well, maybe we can just

**[09:23](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=563s)** catch that exception and then everything will be fine." But what we really want is to understand why that exception was even thrown in the first place or why are the results lagging.

**[09:36](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=576s)** So those were things that we found that methodology could be very, very impactful with. It's not just the understanding of the data and how to connect it, it's also being quite thorough on what we want to do in that process and sort of building the playbook of how a senior engineer would do that.

**[09:59](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=599s)** And of course we need the context to be right. So the problem with context, there are also... There are only two problems with context. You either have too much of it or you have too little of it.

**[10:12](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=612s)** And what we found around runtime context, especially from production, is that more often than not you actually have these two problems together because on one hand you have a lot of low signal data that is hard for the agent to reason over, and on the other you might not have all the logs and traces and metrics that

**[10:31](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=631s)** you need in order to investigate that issue, which would still leave some room for assumptions and theories of... that are not necessarily what the, our users are experiencing in production.

**[10:44](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=644s)** And also when we talk about metrics like service level, CPU and memory or endpoints in the P90s, they are not connected to the function level. So our coding agents reason over code and they look at these metrics and there are some relations between them, but they don't exactly speak the same language.

**[11:04](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=664s)** So when we ask questions about what's taking time and what can I do about it, we're often finding that there are some gaps there, and again, accuracy could drop from that.

**[11:16](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=676s)** So what we did is what we call prod to code, which is to be able to explain what's going on in production in the same level that agents reason over because the agent's context lies on a function and file level, not on a service and endpoint level.

**[11:34](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=694s)** So basically our context is running on a function level and it is also connected to the endpoint or event consumer or cron job that ended up starting this task.

**[11:44](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=704s)** So you can ask a question like, "Hey, this endpoint that sometimes takes seven seconds, where is the time spent and what can be done about it?" Whether that's a function or an outbound call to a database, an LLM or another microservice.

**[11:59](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=719s)** And with that, you basically have the complete function-level context for every single function, sort of like this service map, but on a function level of the different invocations, where they come from, how often they run, and the deep forensic context only when it's needed, only when we see requests that are taking longer than the P99 or some

**[12:20](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=740s)** s- threshold that we can define. Then we will capture those forensic evidence so that we can say, "Hey, here is an example of a request that took longer. Let's find out why."

**[12:32](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=752s)** And we also have the ability to see that on top of the code, which is the HUD, the heads-up display, but, but I guess it's kind of a way to explain how that dataset is actually structured in a way that is much more comprehensive for a coding agent to read it over.

**[12:51](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=771s)** And then we talked about the complex queries and what to do with them. So the basic layer gave us the HUD query language, which are basically ClickHouse queries over that structure of functions and endpoints and forensics.

**[13:07](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=787s)** On top of that, we also added a set of skills. We found that sometimes just querying the data is enough, but being able to get to the right query and to ask it again and again really created a lot of

**[13:23](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=803s)** variance in our evals. And the skills actually help work with that data so that agents can use it. So for example, if we're talking about a 500, an HTTP 500, we would want to understand where that error came from.

**[13:38](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=818s)** If we're talking about a memory spike, we want to understand what was running on those specific pods at that specific time where memory was higher and compare it to a baseline so that we see the diff.

**[13:50](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=830s)** And all of these things were extremely helpful to be able to be a bit more methodological around how that works and to create more consistent results. And on top of that, there are a set of automations.

**[14:03](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=843s)** So if we have the data, the query language, a set of skills, we can build automations on top of them, like auto-fixing issues as they arise, or detecting dead code that isn't even running for the last 60 days and eliminating it, or this automated performance impro- improvement automation that are, we are

**[14:28](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=868s)** talking about right now. So for performance, one example of that is to be looking for artificial delays like timeouts and sleeps, N+1 queries, missing indexes,

**[14:41](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=881s)** sequential asyncs, and so on and so forth. These are specific things that are much easier to find when you actually look for them. And in a code base that's 20 years old and has hundreds of contributors, it makes sense that you'll find quite a lot of those, and removing them is very easy and impactful.

**[15:05](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=905s)** And then when you're asking something like, "Why are my endpoints taking long?" You can actually find the specific reasons

**[15:14](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=914s)** and not just guess a bunch of static code analysis, which could get you some result. I'm not saying it's never going to work, but when you're talking about an automation, we have to think about how to build something that is robust enough for us to trust over time.

**[15:31](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=931s)** And then we said, "Okay, now that our evals are looking good, we run weekly, we find real slow endpoints from production that are invoked. We score them, we test them, we verify them.

**[15:44](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=944s)** Maybe we can just open pull requests and everyone will fix everything and the world will be amazing."

**[15:50](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=950s)** Well, that's not exactly how that worked because people are still people and no one wants to wake up for, you know, a rain of 80 pull requests, the small...

**[16:01](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=961s)** as small as they can be. That's just not how people operate and no one has time for that. We're too busy building other things, and it's fine. So what we actually do is we use that priority to make sure that we only flag the ones that matter, and we actually started with one at a time to create

**[16:21](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=981s)** that appetite and that habit. So we look at whether this is a hot path in terms of how often it runs and how critical is it for the business.

**[16:29](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=989s)** The business impact, as in, you know, if this is something that has to do with payments or signup flows, obviously we are more sensitive to that, kind of like asking ourselves, "Would we be able to convince the product manager to prioritize it?"

**[16:43](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1003s)** And we also looked at the risk. If it's a risky change that requires a migration or anything like that, then obviously it would require more time from the human that's reviewing it.

**[16:56](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1016s)** And in that case, we're not necessarily looking for the highest impact ones, but for the highest ROI ones. And because we automate the investigation, we can look at the impact and the risk together and only surface and, and require attention on the ones that we believe are the right ones that are worth the engineering time.

**[17:21](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1041s)** So instead of opening 80 PRs, we built this human-friendly report that basically tries to convince you that it's worth your while. Something like, "Hey, this endpoint, it's usually taking around 200 milliseconds, but every once in a ti- in a while it takes like 45 seconds.

**[17:38](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1058s)** And it happens because you're using DISTINCT and not the search index of Mongo." There's a very short explanation of what's happening and what's the fix, and then you can either create a ticket and fix it on your own, you can create a PR or just look at it.

**[17:55](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1075s)** And we found that building these small gists that are humanly f- readable and it's easy to understand what's the thing made a huge, huge difference because we're still living in this hybrid world where humans are in the loop, and we want to respect our place in people's lives and to make sure that we flag the things that

**[18:19](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1099s)** really matter and that we have some confirmation, not only that the fix is good, but also that this issue is worth fixing. And then when you look at that endpoint and you deploy that change and all of a sudden it's flat again, it is pretty satisfying.

**[18:38](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1118s)** And then next time you'll get that report, maybe you'll have a look and it will be easier to convince you.

**[18:46](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1126s)** So four things that I learned that could be relevant for you. One is we need to define what matters, and the scoring and the guardrails are what makes this reliable.

**[18:56](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1136s)** We can automate a bunch of things and it becomes easier to just create some slop. But when we start with what are the things that are worth it, even though it's much cheaper to fix these things than it was a few years ago, it's still not free.

**[19:13](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1153s)** And therefore, we need to understand that it's worth the impact, the human reviewer, and the risk that it entails if it does. Second part is that a lot of what we're talking about today is accelerating developers and what they do.

**[19:29](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1169s)** And I think what's interesting about this experience is that we automated something that it's not just doing it faster. We're automating a phase that just did not happen in the day-to-day lives of engineers.

**[19:43](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1183s)** No one actually stopped every week and had a look on whether there are low-hanging fruits that could be relevant. But now we can use the agents to not only do the things that we're doing faster, but also to help us surface opportunities that we would probably never do without them.

**[20:02](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1202s)** This is-- It sounds simple, but it's hard to actually imple- apply it in the day-to-day, but context over cleverness works almost every time. If they have the right context, if they have the right skills, if they know exactly what they need, these agents get much, much more useful.

**[20:18](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1218s)** And every time a new model comes out, things get better. And yet, I do believe that at least for most of the cases, the models are good enough already to be able to, to automate that.

**[20:29](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1229s)** But it is up to us to help steer and guide to the right directions to make sure that we get the results that we want that are not necessarily the, the absolute right thing because it doesn't necessarily exist.

**[20:44](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1244s)** And, you know, when we know our domain and our business, we understand which issues matter more, what's worth fixing, what latencies actually impact our customer's experience in the most significant way.

**[20:58](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1258s)** And that helps us make sure we focus on the right things. And in that aspect, agentic engineering is not like coding with an agent. If something works 80% of the time and you're using it with your Cursor and your IDE, that's fine because you're there, you're in context, and you can help fix and steer.

**[21:20](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1280s)** If we're talking about an automation that runs autonomously, we have to have very high confidence that we're doing the right thing and that it's not going to just stray off and hand us a bunch of things that we would, like, either waste time on reviewing or just not be able to trust over time.

**[21:42](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1302s)** And I think, like, the hardest part of this automation was to get to a point where we feel confident enough that the issue is worth fixing and that the fix is verified in runtime so that it is handed to a person when we have a fairly good confidence that it actually works,

**[22:03](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1323s)** and yet they still review it, but we know it's worth their time. And getting to that ag- agentic engineering automation level requires crossing towards the 80, 90%

**[22:18](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1338s)** trust, and it's something that is dramatically different than using an agent directly as an engineer.

**[22:26](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1346s)** So I hope that was helpful. And if there are any questions or anything like that, I'm available and always love to geek out on AI in the SDLC. And, uh, looking forward to hear about cool automations that you build on your own.

**[22:43](https://www.youtube.com/watch?v=JJGbw4ggaFs&t=1363s)** Thank you.
