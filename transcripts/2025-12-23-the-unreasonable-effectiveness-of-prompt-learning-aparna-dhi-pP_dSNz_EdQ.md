---
title: "The Unreasonable Effectiveness of Prompt Learning – Aparna Dhinakaran, Arize"
video_id: "pP_dSNz_EdQ"
url: "https://www.youtube.com/watch?v=pP_dSNz_EdQ"
upload_date: "2025-12-23"
date_precision: "exact"
duration: "10:56"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1967
---

# The Unreasonable Effectiveness of Prompt Learning – Aparna Dhinakaran, Arize

[Watch on YouTube](https://www.youtube.com/watch?v=pP_dSNz_EdQ) · uploaded 2025-12-23 · 10:56 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/pP_dSNz_EdQ-unreasonable-effectiveness-prompt-learning))

## Transcript

**[00:00](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=0s)** [on-hold electronic music] Hi, everyone.

**[00:21](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=21s)** Thanks so much for coming. Um, well, today, I'm excited. We're gonna talk a little bit about prompt learning and how to use that with evals. Uh, any of you guys, um, are spending a lot of time thinking about the frontier coding models?

**[00:35](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=35s)** I think there's so much attention on, on them, but just what's not so obvious is how much time is actually spent, uh, on the system prompts, uh, for those building these coding agents.

**[00:47](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=47s)** So here's actually a look. Um, this is a tweet that went viral about the whole system prompt, uh, of Claude that's been leaked. I'm sure, you know, they've changed it since then.

**[00:57](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=57s)** Um, but you can actually see that Claude, there's Cursor, there's Cline, um, and just the length of the actual system prompt, um, for each one of these. And I think what's not as obvious is these actually aren't just static, they are repeatedly iterated on, and it's such an important piece of context that actually goes into making these

**[01:16](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=76s)** coding agents the most successful agents out there. Um, it's not just us talking about it. Karpathy talks about it a lot. Um, and this was a viral tweet that, that he posted, which was, there's this paradigm around iterating on these prompts that he, he's kind of coined it system prompt learning.

**[01:35](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=95s)** And what he said is that it almost feels like humans learning because they take back English feedback, uh, and use that to actually iterate on what they should do differently the next time.

**[01:48](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=108s)** And I think he wrote something like it's almost like that movie Memento, where the guy forgets, uh, what, you know, what he learns and then he starts writing it down and then uses that to actually kind of go through his next day.

**[02:00](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=120s)** And so this is a little bit of the concept behind system prompt learning. And what we wanted to do was show you guys a little bit of how that works and then put that to test on two of the most popular coding agents, uh, Claude and Cline today.

**[02:14](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=134s)** So first off, how does prompt learning actually work? So for those of you who are familiar with RL, what I thought we'd do is just do a little analogy, compare how does RL work versus system prompt learning.

**[02:24](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=144s)** For RL, you know, if we just took an analogy of a student who's trying to improve their exam scores, they take an exam, you know, somebody grades the exam.

**[02:32](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=152s)** You have a scalar reward, which is like, you know, they got a seventy percent, an eighty percent, ninety percent, and then they have to figure out almost blindly just with that score, how to actually improve their score on the next exam.

**[02:46](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=166s)** And I think this is actually one of the flaws of-- I, I mean, RL works, don't get me wrong, amazing in so many concepts and domains, but it can be y-you know, a long path to actually figure out what the right solution is.

**[03:00](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=180s)** And I think some of the things that we've noticed is that it can be sample inefficient. It takes a lot of data to get what you want. It's time-intensive, it's data-hungry.

**[03:09](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=189s)** You need to have a whole data science team to do this, and it just might be overkill for teams who are trying to build agents because LLMs are already so good.

**[03:17](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=197s)** So if you're a team who's actually trying to build an agent, maybe prompt learning is actually slightly,

**[03:23](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=203s)** m-might be slightly more of an interesting paradigm for you. So in this scenario, same, same analogy. You have a student who's taking an exam, there's some exam score. Except in this case, what actually gets outputted isn't just the score.

**[03:36](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=216s)** They got a seventy, they got an eighty. But you also get back some kind of English feedback. Why did they get this answer right? What did they mess up on?

**[03:43](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=223s)** Here's concepts that they missed on. What do they need to go study? And then they use this information to actually go and, and prepare on what to do next, um, to, to get a better score.

**[03:55](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=235s)** This is basically the, the concept that we applied to coding agents, and we ran this kind of test on both Claude as well as Cline. Um, both of these, as you know, start off with some kind of, uh, system prompt, which in Claude Code, this is kind of a snippet of it, and they both kind of come

**[04:14](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=254s)** with something that you can append rules to. So Cline has rules, Claude Code has the CLAUDE.md file, and it starts off empty. You can go in and, uh, add whatever is important for your repo.

**[04:24](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=264s)** So what we did was actually took, you know, just benchmark both Cline and Claude Code on SWE-bench. I'm gonna kind of run through the exam-- this entire example at SWE-bench, but this entire thing we also ran on BBH and a ton of other, uh, software engineering datasets.

**[04:40](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=280s)** But you can see here, just on vanilla Cline, vanilla Claude Code, um, nothing added to the CLAUDE.md or the Cline rules. Um, they had, y-you know, about, I think with Cline, somewhere on, you know, Claude Sonnet 4.5 was about thirty percent of the GitHub issues actually resolved.

**[04:56](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=296s)** Uh, Claude Code was about forty percent of the GitHub issues resolved. So we took this as kind of our starting benchmark, and the thesis is, is could we actually use prompt learning to see if we can improve the system prompt and see if, um, it was able to, with the new system prompt, actually, you know, give us

**[05:14](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=314s)** a better, uh, score on these benchmarks. We didn't do anything on fine-tuning. We didn't change the models, anything like that. It was just focused on the system prompt. Um, and so the process that we went through, we took the coding agent, uh, we had it actually write some code.

**[05:29](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=329s)** Um, we ran unit tests, and then, um, we then passed that through to some kind of, um, model that was doing the LLM-as-a-judge evals. And I'll show you guys what that looks like.

**[05:40](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=340s)** But the LLM-as-a-judge eval actually gave back, why did it fail? Did it fail because of this? Uh, can you give some examples of, you know, what were common scenarios that it didn't do good on?

**[05:51](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=351s)** And then it actually used those kind of evals to then go back and add it to a meta prompt to come back with kind of the, the system prompt rules that we're gonna append to.

**[06:02](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=362s)** So let's talk through kind of the process. So first, we had kind of the SWE-bench dataset. Uh, SWE-bench in this scenario is just 150 examples. Uh, we did this for both Cline and Claude Code, where we took the original prompt, which had no rules.

**[06:16](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=376s)** We gave it kind of the software engineering problem, and then it generated some kind of patch to actually solve that, and then we ran the generated solution through the unit test.

**[06:27](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=387s)** Then whatever the unit test came back with, whether it was right or wrong, we then passed this into an LLM-as-a-judge eval. And this is kind of the most important part, because this actually generated the explanation for us.

**[06:40](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=400s)** So we passed in the problem statement, we passed in what the coding agent solution was, the unit tests, and then the actual solution that it came up with. Uh, passed that in, and this that you're looking at in the center here is actually the LLM-as-a-judge eval.

**[06:54](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=414s)** And these evals, we're gonna talk into this, uh, talk a bit about this, but eval engineering is a whole kind of concept that y- you know, we spend a lot of time on, and writing really good evals is, I think, um, how you get the best kind of insight into what you could do to improve your agents.

**[07:12](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=432s)** So in this scenario, what we did was we wrote a good LLM-as-a-judge eval prompt. It outputted whether it failed or passed. And then, this is the key part, we actually asked for an explanation.

**[07:22](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=442s)** Why did it actually mess up? Um, you know, for specific libraries in the SWE-bench Lite test, um, you know, it was parsing errors, or it was not handling, um, uh, uh, there, there's all sorts of actually different categories of errors.

**[07:36](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=456s)** But we went through and we, we kind of looked at the explanation of what went wrong in each scenario. We then passed into a huge meta prompt. So this is actually what's helping us iterate on our system prompt.

**[07:48](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=468s)** We passed in the original Claude or Cline system prompt. We passed in the original rules, which for us started off empty. Um, and then we passed in, here was the input, here was the LLM-as-a-judge eval, and then here was the actual explanation from that eval.

**[08:04](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=484s)** Passed that all into the meta prompt, and then we did kind of a diff comparing, you know, the old world. So just for, you know, just to remember, the old world had the original Claude system prompt, no rules kind of added or appended to it, and then the new world where it generated this entire rules of what

**[08:23](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=503s)** to avoid or what to, um, you know, what it had learned essentially from all those mistakes that it actually made.

**[08:29](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=509s)** And then we ran this basically on the entire SWE-bench Lite again. Um, and what we saw was that, you know, on 150 examples, we were able to get Claude Code up by 5%, more GitHub issues resolved.

**[08:43](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=523s)** Cline, um, you know, 15%. And this was literally on, I think the key thing is, like, 150 examples of just training data that was used, um, on the most kind of powerful coding agents that are out there.

**[09:00](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=540s)** Um, and so just think about kind of the impact that could have for your agents. Many of you guys in this room might be thinking, "Okay, well, prompt learning is cool, but how does that compare to GEPA?"

**[09:09](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=549s)** If you're familiar with DSPy and you've kind of seen, I don't know if it's GEPA or GEPA, I've heard both. Um, but y- you know, you guys might be asking, "Well, how is this different?"

**[09:19](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=559s)** Um, so GEPA, just, just in case you guys aren't familiar, it's a prompt optimizer from DSPy that is essentially very, very similar to what we're talking about, which is taking English feedback, using that English feedback inside of the actual prompt.

**[09:35](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=575s)** Um, and what we did was actually run a side-by-side benchmark against GEPA, where we compared kind of our prompt learning against GEPA. And, um, I think what we saw was that GEPA required many, many loops and rollouts compared to, um, kind of a, a fraction of that, which was our approach.

**[09:56](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=596s)** And I think the key difference here, I mean, the underlying approach around using English feedback is the same, but I think the key thing that was really different here was we spent a lot of time actually developing and iterating on the evals.

**[10:08](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=608s)** And the eval prompts really mattered to making sure that you gave really good explanations back to the agent. Um, and so evals make all the difference. This was super critical for us to be able to get this to work.

**[10:21](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=621s)** Um, and if you guys are curious about learning more or reading more about kind of what we do, um, check out kind of our blog. We write a lot about evals, prompt optimization, and, uh, we're actively hiring, so come check us out.

**[10:37](https://www.youtube.com/watch?v=pP_dSNz_EdQ&t=637s)** Awesome. [audience applauds] [upbeat music]
