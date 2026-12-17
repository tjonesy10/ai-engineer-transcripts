---
title: "How to Improve your Vibe Coding — Ian Butler"
video_id: "g03m-WFEu1U"
url: "https://www.youtube.com/watch?v=g03m-WFEu1U"
upload_date: "2025-08-02"
date_precision: "exact"
duration: "7:30"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1410
---

# How to Improve your Vibe Coding — Ian Butler

[Watch on YouTube](https://www.youtube.com/watch?v=g03m-WFEu1U) · uploaded 2025-08-02 · 7:30 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/g03m-WFEu1U-improve-your-vibe-coding))

## Transcript

**[00:00](https://www.youtube.com/watch?v=g03m-WFEu1U&t=0s)** [onstage electronic music] My name's Ian.

**[00:16](https://www.youtube.com/watch?v=g03m-WFEu1U&t=16s)** Um, I'm the CEO of Bismuth. Uh, we're an end-to-end agentic coding solution, kind of like Codex. Um, we've been working on evals for how good agents are at finding and fixing bugs for the last several months, uh, and we dropped a benchmark yesterday, uh, discussing our results.

**[00:31](https://www.youtube.com/watch?v=g03m-WFEu1U&t=31s)** Um, so one thing to point out about agents currently is that they have a pretty low overall find rate for bugs. They actually generate a significant amount of false positives.

**[00:42](https://www.youtube.com/watch?v=g03m-WFEu1U&t=42s)** Um, you can see something like Devin and Cursor have a less than ten percent true positive rate for finding bugs. Um, this is an issue when you're vibe coding because these agents can quickly overrun your code base with unintended bugs that they're not able to actually find and then later then fix.

**[00:58](https://www.youtube.com/watch?v=g03m-WFEu1U&t=58s)** Um, overall too, it's worth noting, uh, that in terms of needle in a haystack, when we plant bugs in a code base, these agents struggle to navigate more broadly across those larger code bases and actually find the specific bugs.

**[01:14](https://www.youtube.com/watch?v=g03m-WFEu1U&t=74s)** So here's the hard truth, right? Uh, three out of six agents on our benchmark had a ten percent or less true positive rate out of nine hundred plus reports.

**[01:23](https://www.youtube.com/watch?v=g03m-WFEu1U&t=83s)** Um, one agent actually gave us seventy issues for a single task, and all of them were false. And, like, no developer is going to go through all those, right?

**[01:31](https://www.youtube.com/watch?v=g03m-WFEu1U&t=91s)** You're not going to sit there and try to, like, figure out what bugs actually exist.

**[01:36](https://www.youtube.com/watch?v=g03m-WFEu1U&t=96s)** Um, so bad vibes, right? Implications, most popular agents are terrible at finding bugs. Cursor had a ninety-seven percent false positive rate over a hundred plus repos and twelve hundred plus issues.

**[01:48](https://www.youtube.com/watch?v=g03m-WFEu1U&t=108s)** The real-world impact for this is that when developers are actually building with this software, there's alert fatigue, and it reduces the effectiveness of trusting these agents, which means bugs are going to go to prod.

**[01:59](https://www.youtube.com/watch?v=g03m-WFEu1U&t=119s)** So how do you clean up some of the vibes? Like, we did this large benchmark. We've been doing this for months. We have, like, practical tips for you when you're working kind of in your IDE with these agents side by side.

**[02:09](https://www.youtube.com/watch?v=g03m-WFEu1U&t=129s)** So the first thing to note is bug-focused rules. Um, every one of these agents has a rules types of file. You want to basically provide scoped instructions that provide additional detail on security issues, logical bugs, things like that.

**[02:24](https://www.youtube.com/watch?v=g03m-WFEu1U&t=144s)** The second issue here is context management. So the biggest issue we saw with agents when navigating code bases was after a little bit of time, they'd get confused. They would lose logical links to stuff they've already read, and their ability to reason and come up with connections across a code base stumbled significantly.

**[02:40](https://www.youtube.com/watch?v=g03m-WFEu1U&t=160s)** Obviously, when it comes to finding bugs, this is a problem because most significant and real bugs are complex multi-step processes that are nested deeply in code bases.

**[02:48](https://www.youtube.com/watch?v=g03m-WFEu1U&t=168s)** And then finally, thinking models rock. Um, thinking models were significantly better, um, at finding bugs in a code base. So whenever you're using something like Claude Code, Cursor, whatever, try to reach for thinking models.

**[02:59](https://www.youtube.com/watch?v=g03m-WFEu1U&t=179s)** They are just significantly better at this problem. Um, okay, so I mentioned rules earlier, and I think there's some, like, practical tips you can take away for improving your vibe coding.

**[03:10](https://www.youtube.com/watch?v=g03m-WFEu1U&t=190s)** Um, OWASP is, like, the world's most popular kind of like, you know, security authority for bugs, um, I would say, give or take. Um, when you're creating your rules files, try to feed some specific security information, like the OWASP Top Ten, to the model.

**[03:24](https://www.youtube.com/watch?v=g03m-WFEu1U&t=204s)** What you're doing here is biasing the model, so when it's actually looking at your code, it's considering these things in the first place. Right now, we find when you don't actually supply models with security or bug-related information, their performance is significantly lower than otherwise.

**[03:38](https://www.youtube.com/watch?v=g03m-WFEu1U&t=218s)** Second, you're going to want to prioritize naming, like, explicit classes of bugs in those rules. Like, don't be like, "Hey, Cursor, just try to find me some bugs in this repository."

**[03:46](https://www.youtube.com/watch?v=g03m-WFEu1U&t=226s)** Be like, "Hey, Cursor, I want you to examine my repository for auth bypasses or prototype pollution, um, SQL injection, auth bypasses," right? You want to be explicit about this.

**[03:56](https://www.youtube.com/watch?v=g03m-WFEu1U&t=236s)** That kind of primes the models to be looking for these issues. And then finally, with rules, you want to require kind of like fix validations. You always want to tell the model, "Hey, you have to write and get tests to pass before this is coming into the code base."

**[04:07](https://www.youtube.com/watch?v=g03m-WFEu1U&t=247s)** You have to ensure they've actually fixed the bugs.

**[04:10](https://www.youtube.com/watch?v=g03m-WFEu1U&t=250s)** We've seen more broadly across the hundred repositories we benchmarked and the thousands of issues we've seen from many agents, uh, that structured rules eliminate the vague check for bugs requests, uh, and that produce alert fatigue.

**[04:21](https://www.youtube.com/watch?v=g03m-WFEu1U&t=261s)** Um, instead, they prime agents for much higher quality output.

**[04:26](https://www.youtube.com/watch?v=g03m-WFEu1U&t=266s)** So okay, context is key too, right? So I mentioned agents struggle significantly with, like, cross-repo, you know, navigation, um, and understanding. Um, in fact, a lot of the agents when they reach their context limits, kind of like summarize or compact files down.

**[04:40](https://www.youtube.com/watch?v=g03m-WFEu1U&t=280s)** When that context compaction happens, uh, the ability to detect and understand bugs reduces significantly. So it's actually on you as users in the IDE to kind of manage your context more thoroughly for these agents.

**[04:50](https://www.youtube.com/watch?v=g03m-WFEu1U&t=290s)** You want to make sure you're feeding, uh, you know, either diffs of the code, uh, that was changed to the agent. They're able to actually understand cause and effect better from that.

**[04:58](https://www.youtube.com/watch?v=g03m-WFEu1U&t=298s)** You want to make sure key files aren't being summarized or being taken out of the context window. Um,

**[05:05](https://www.youtube.com/watch?v=g03m-WFEu1U&t=305s)** and you want to actually ask-- One, one, one thing we found really effective in the benchmarking was asking agents to come up with a, a step-by-step component inventory of your code.

**[05:14](https://www.youtube.com/watch?v=g03m-WFEu1U&t=314s)** So have it index like, these are the classes, these are the variables, um, this is how the use is happening across the code base. When it does that inventory, it becomes much more able to find bugs.

**[05:28](https://www.youtube.com/watch?v=g03m-WFEu1U&t=328s)** So okay, thinking models rock. Um, we saw across our benchmarking basically just implicitly that thinking models were far more able to find bugs. Uh, if you go through their thought traces, you're actually able to see them kind of expand across a few different, like, considerations in the code base.

**[05:45](https://www.youtube.com/watch?v=g03m-WFEu1U&t=345s)** And then when they find those considerations, they will actually dive deeper into the chain of thought, uh, for finding those bugs. That means in practice they do find deeper bugs than just non-thinking models are able to across the benchmark.

**[05:55](https://www.youtube.com/watch?v=g03m-WFEu1U&t=355s)** However, I still want to note here, even with thinking models, there's, like, a pretty significant limitation in their ability to actually, like, holistically look at a file. We found again over hundreds of repos and thousands of issues that when agents were run, the top-line number of bugs found would remain the same.

**[06:11](https://www.youtube.com/watch?v=g03m-WFEu1U&t=371s)** But they would actually-- The bugs themselves would change run to run. So agents are never holistically really looking at a file like you or I would be looking at a file.

**[06:19](https://www.youtube.com/watch?v=g03m-WFEu1U&t=379s)** There's high variability across runs. Um, we think that's a very big limitation of current agents, by the way. We think for consumers, you shouldn't have to run your agents a hundred times to get, like, the whole holistic kind of like bug breakdown.

**[06:31](https://www.youtube.com/watch?v=g03m-WFEu1U&t=391s)** But that's kind of a still in progress problem. Um, so

**[06:37](https://www.youtube.com/watch?v=g03m-WFEu1U&t=397s)** they're more thorough, and they just perform better across the benchmark, uh, than other models were able to.

**[06:44](https://www.youtube.com/watch?v=g03m-WFEu1U&t=404s)** Um, I'm going to quickly plug us. So we're Bismuth.sh. Uh, we create PRs automatically. We're linked into GitHub, GitLab, Jira, and Linear. Uh, we scan for vulnerabilities. We provide reviews.

**[06:53](https://www.youtube.com/watch?v=g03m-WFEu1U&t=413s)** Um, and we also have on-prem deployments, which I know is a big sticking point for people.

**[06:59](https://www.youtube.com/watch?v=g03m-WFEu1U&t=419s)** Um, may your vibes be immaculate. Um, if you scan this QR code, it'll take you to our site. There we have a link to the full benchmark with breakdown of methodology, um, results.

**[07:08](https://www.youtube.com/watch?v=g03m-WFEu1U&t=428s)** Uh, you can dive into the actual result-- uh, data itself, and you can see the SM-100 benchmark here, um, along with our full data set and exploration, so you can understand just how well current agents are actually at finding and fixing bugs.

**[07:22](https://www.youtube.com/watch?v=g03m-WFEu1U&t=442s)** Um, yep, I'm Ian Butler. Thank you so much. [upbeat music]
