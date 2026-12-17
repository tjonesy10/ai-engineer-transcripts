---
title: "Turning Fails into Features: Zapier’s Hard-Won Eval Lessons — Rafal Willinski, Vitor Balocco, Zapier"
video_id: "blrovBxxN9o"
url: "https://www.youtube.com/watch?v=blrovBxxN9o"
upload_date: "2025-06-30"
date_precision: "exact"
duration: "16:15"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3073
---

# Turning Fails into Features: Zapier’s Hard-Won Eval Lessons — Rafal Willinski, Vitor Balocco, Zapier

[Watch on YouTube](https://www.youtube.com/watch?v=blrovBxxN9o) · uploaded 2025-06-30 · 16:15 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/blrovBxxN9o-turning-fails-into-features-zapiers-hard-won))

## Transcript

**[00:00](https://www.youtube.com/watch?v=blrovBxxN9o&t=0s)** [on-hold music] Um, yeah.

**[00:16](https://www.youtube.com/watch?v=blrovBxxN9o&t=16s)** In brief introduction to Zapier Agents. Um, I believe many of you know what Zapier is, this automation software. Lot of boxes, arrows, essentially about automation, uh, automating your business processes.

**[00:28](https://www.youtube.com/watch?v=blrovBxxN9o&t=28s)** Um, Agents is just, well, more agentic alternative to Zapier. You describe what you want, we propose you a bunch of tools, a trigger, um, you enable that, and hopefully we enable your-- we automate your whole business processes.

**[00:42](https://www.youtube.com/watch?v=blrovBxxN9o&t=42s)** Um, and a key lesson that we have after tho-those two years is that, um, building good AI agents is hard, and building good platform to enable non-technical people to build AI agents is even harder.

**[00:56](https://www.youtube.com/watch?v=blrovBxxN9o&t=56s)** That's because AI is non-deterministic, but on top of that, your users are even more non-deterministic. They are going to use your products in a way that you cannot imagine upfront.

**[01:07](https://www.youtube.com/watch?v=blrovBxxN9o&t=67s)** So, um, if you think that building agents is not that hard, you probably have this kind of picture in mind. Um, you probably stumbled upon this library called LangChain.

**[01:20](https://www.youtube.com/watch?v=blrovBxxN9o&t=80s)** Um, you pulled some examples, tutorial, um, you tweaked the prompt, pulled a bunch of tools, you chatted with the solution, and you thought, "Well, it's actually kinda working all right.

**[01:31](https://www.youtube.com/watch?v=blrovBxxN9o&t=91s)** So let's deploy it and let's collect some profit." Um, turns out the reality has a surprising amount of detail, and we believe that building probabilistic software is a little bit different than building traditional software.

**[01:44](https://www.youtube.com/watch?v=blrovBxxN9o&t=104s)** Um, the initial prototype is only a start, and after you ship something to your users, your responsibility switches to building the data flywheel. So once you start-- Once your user starts using your product, um, you need to collect the feedback.

**[01:58](https://www.youtube.com/watch?v=blrovBxxN9o&t=118s)** You're starting to understand the usage patterns, the failures, so they can-- then you can build more evals, build understanding of what's failing, what are the use cases. Um, as you're building more evals and more features, probably your product is getting better, so you're getting more users, and there are more failures, and you have to build more features

**[02:17](https://www.youtube.com/watch?v=blrovBxxN9o&t=137s)** and on and on and on. So yeah, it form-- it forms this data flywheel. But starting with the first step.

**[02:25](https://www.youtube.com/watch?v=blrovBxxN9o&t=145s)** Okay, yeah. So starting from the beginning, how do you start collecting actionable feedback?

**[02:31](https://www.youtube.com/watch?v=blrovBxxN9o&t=151s)** Backing up for just a second, the first step is to make sure you're instrumenting your code, right? Which you probably already are doing. Whether you're using Braintrust or something else, they all offer like an easy way to get started, like just tracing your completion calls.

**[02:42](https://www.youtube.com/watch?v=blrovBxxN9o&t=162s)** And this is a good start, but actually, you also wanna make sure that you're recording much more than that in your traces. You wanna record the tool calls, the errors from those tool calls, the pre- and post-processing steps.

**[02:52](https://www.youtube.com/watch?v=blrovBxxN9o&t=172s)** That way, it will be much easier to debug what went wrong with the run.

**[02:56](https://www.youtube.com/watch?v=blrovBxxN9o&t=176s)** And you also wanna strive to make the run repeatable for eval purposes. So for instance, if you log data in the same shape as it appears in the runtime, it makes it much easier to convert it to an eval run later because you can just pre-populate the inputs and expected outputs directly from your trace for free.

**[03:11](https://www.youtube.com/watch?v=blrovBxxN9o&t=191s)** And this is especially useful as well for tool calls because if your tool call produces any side effects, you probably wanna mock those in your evals. So you get all that for free if you're recording them in your trace.

**[03:22](https://www.youtube.com/watch?v=blrovBxxN9o&t=202s)** Okay, great. So you've instrumented your code and you started getting, uh, all this raw data from your runs. Now it's time to figure out what runs to actually pay attention to.

**[03:32](https://www.youtube.com/watch?v=blrovBxxN9o&t=212s)** Um, explicit user feedback is-- feedback is really high signal, so that's a good, good place to start. Unfortunately, not many people actually click those classic thumbs up, thumbs up and thumbs down buttons.

**[03:43](https://www.youtube.com/watch?v=blrovBxxN9o&t=223s)** So you gotta work a bit harder for that feedback. And in our experience, this works best when you ask for the feedback in the right context. So you can be a little bit more aggressive about asking for the feedback, but you're in the right context.

**[03:53](https://www.youtube.com/watch?v=blrovBxxN9o&t=233s)** You're not bothering the user before that. So for us, one example of this is once an agent finish running, even if it was just a test run, we show a feedback call to action at the bottom, right?

**[04:02](https://www.youtube.com/watch?v=blrovBxxN9o&t=242s)** "Did this run do what you expected? Give us the feedback now." Um, and this small change actually gave us like a really nice bump in feedback submissions, surprisingly. So thumbs up and thumbs down are a good benchmark, a good base-baseline, but try to find these critical moments in your user's journey where they'll be most likely to provide

**[04:19](https://www.youtube.com/watch?v=blrovBxxN9o&t=259s)** you that feedback, either because they're happy and satisfied or because they're angry and they wanna tell you about it. Um, even if you work really hard for the feedback, explicit feedback is still really rare.

**[04:30](https://www.youtube.com/watch?v=blrovBxxN9o&t=270s)** Uh, and explicit feedback that's detailed and actionable is even harder because people are just not that interested in providing feedback generally.

**[04:38](https://www.youtube.com/watch?v=blrovBxxN9o&t=278s)** So you also wanna mine user interaction for implicit feedback. And the good news is there's actually a lot of low-hanging fruit possibilities here. Here's an example from our, from our app.

**[04:47](https://www.youtube.com/watch?v=blrovBxxN9o&t=287s)** Users can test an agent before they turn it on to see if everything's going okay. So if they do turn it on, that's actually really strong positive implicit feedback, right?

**[04:57](https://www.youtube.com/watch?v=blrovBxxN9o&t=297s)** Copying a model's response is also good implicit feedback. Even, uh, OpenAI is doing this for ChatGPT.

**[05:06](https://www.youtube.com/watch?v=blrovBxxN9o&t=306s)** And you can also look for implicit signals in the conversation. So here the user is clearly letting us know that they're not happy with the results.

**[05:14](https://www.youtube.com/watch?v=blrovBxxN9o&t=314s)** Here they're telling the agent to stop slacking around, which is clearly implicit negative feedback, I think.

**[05:21](https://www.youtube.com/watch?v=blrovBxxN9o&t=321s)** Sometimes the user sends a follow-up message that is mostly rehashing what they asked the previous time to see if the LLM interprets that phrasing better. That's also, also good implicit negative feedback.

**[05:31](https://www.youtube.com/watch?v=blrovBxxN9o&t=331s)** And there's also a surprising amount of [chuckles] of cursing. [audience laughing]

**[05:36](https://www.youtube.com/watch?v=blrovBxxN9o&t=336s)** Uh, recently we had a lot of success as well using an LLM to detect and group frustrations, and we have this weekly report that we post in our Slack.

**[05:42](https://www.youtube.com/watch?v=blrovBxxN9o&t=342s)** But it took us a lot of tinkering to make sure that the LLM understood what frustration means in the context of our products. So I encourage you to try it out, but expect a lot of tinkering.

**[05:52](https://www.youtube.com/watch?v=blrovBxxN9o&t=352s)** You should also not forget to look at more traditional user metrics, right? Uh, there's a lot of stuff in there for you to mine implicit signal too. So find what metrics your business cares about and figure out how to track them.

**[06:02](https://www.youtube.com/watch?v=blrovBxxN9o&t=362s)** Then you can distill some signal from that data. You can look for customers, for example, that churned, churned in the last seven days, and go look at their last interaction with your product before they left, and you're likely to find some signal there.

**[06:13](https://www.youtube.com/watch?v=blrovBxxN9o&t=373s)** Okay, so I have raw data, but now I'll let the indus- I'll let the industry experts speak.

**[06:22](https://www.youtube.com/watch?v=blrovBxxN9o&t=382s)** Why isn't it starting? Oh.

**[06:25](https://www.youtube.com/watch?v=blrovBxxN9o&t=385s)** Look at, look at, look at, look at, look at your data. Look at the data. Look at, look at,

**[06:33](https://www.youtube.com/watch?v=blrovBxxN9o&t=393s)** look. Look at the data. Look at the data. Look at the data. Look at this data. Always look at your data. Always look at your data.

**[06:40](https://www.youtube.com/watch?v=blrovBxxN9o&t=400s)** Yeah, or the meetings will continue until everyone looks at their data. [laughing]

**[06:45](https://www.youtube.com/watch?v=blrovBxxN9o&t=405s)** Um, okay, but how actually you're going to do that? So, um, we believe that the first step is to either buy or build LLMOps software. We do both. Um, you're definitely going to need that to understand your agent runs because one agent run is probably multiple LM calls, multiple database interactions, tool calls, REST calls, whatever.

**[07:05](https://www.youtube.com/watch?v=blrovBxxN9o&t=425s)** Each one of them can be source of failure, and it's really important to piece together this whole story, understand this, you know, what caused this cascading failure. Um, yeah, I said we are doing both because I believe vibe coding your own internal tooling is really, really easy right now with Cursor and Claude Code, and it's going to

**[07:23](https://www.youtube.com/watch?v=blrovBxxN9o&t=443s)** pay you massive dividends in the future, um, for two reasons. First of all, it gives you an ability to understand your data in your own specific domain context. Uh, and the second of all, it also...

**[07:35](https://www.youtube.com/watch?v=blrovBxxN9o&t=455s)** You should be also able to create a functionality to turn every single interesting case or every failure into an eval with the minimal amount of, um, friction. So whenever you see something interesting, there should be like a one click to turn it into an eval.

**[07:51](https://www.youtube.com/watch?v=blrovBxxN9o&t=471s)** It should become your instinct. Once you understand what's going on on a singular run basis, you can start understanding things at scale. So now we can do feedback aggregations, clustering.

**[08:02](https://www.youtube.com/watch?v=blrovBxxN9o&t=482s)** You can bucket your, uh, your, your failure modes, you can bucket your interactions, and then you're going to starting to see what kind of tools are failing the most, what kind of interactions are the most problematic.

**[08:13](https://www.youtube.com/watch?v=blrovBxxN9o&t=493s)** That's going to almost create for you like a automatic roadmap, so you'll know where to apply your time and effort to improve your product the most. Um, doing anything else is going to be a suboptimal strategy.

**[08:25](https://www.youtube.com/watch?v=blrovBxxN9o&t=505s)** Something that we are also experimenting with is using reasoning models to explain the failures. Turns out that if you give them the trace output, input instructions and anything you can find, they are pretty good at finding the root cause of a failure.

**[08:40](https://www.youtube.com/watch?v=blrovBxxN9o&t=520s)** Um, even if they are not going to do that, they are probably going to explain you the whole run or just direct your attention into something that's really interesting and might help you find the root cause of the problem.

**[08:53](https://www.youtube.com/watch?v=blrovBxxN9o&t=533s)** Cool. So now you have a good shortlist of failure modes you wanna work on first. It's time to start building out your evals.

**[09:00](https://www.youtube.com/watch?v=blrovBxxN9o&t=540s)** And we realized over time that there are different types of evals, and the types of evals that we wanna build can be placed into this hierarchy that resembles the testing pyramid, for those of you that know that.

**[09:10](https://www.youtube.com/watch?v=blrovBxxN9o&t=550s)** Um, so with unit test-like evals at the base, end-to-end evals or trajectory evals, how we like to call them, in the middle, and the ultimate way of evaluating using A/B testing with stage rolls at, uh, rollouts at the top.

**[09:21](https://www.youtube.com/watch?v=blrovBxxN9o&t=561s)** So let's talk a bit about those. Starting with unit test evals, we're just trying to predict the N plus one state from the current state, so these work great when you wanna do simple assertions, right?

**[09:31](https://www.youtube.com/watch?v=blrovBxxN9o&t=571s)** For instance, you could check whether the next state is a specific tool call, or if the tool call parameters are correct, or if the answer contains a specific keyword, or if the agent determined that it was done.

**[09:41](https://www.youtube.com/watch?v=blrovBxxN9o&t=581s)** All that good stuff. So if you're starting out, we recommend focusing on unit test evals first because these are the easiest to add. It helps you build that muscle of looking at your data, spotting problems, creating evals that reproduce them, and then just focusing on fixing them, right?

**[09:55](https://www.youtube.com/watch?v=blrovBxxN9o&t=595s)** Beware though of like turning every positive feedback into an eval. We found that unit test evals are best for hill climbing specific failure modes that you spot in your data.

**[10:04](https://www.youtube.com/watch?v=blrovBxxN9o&t=604s)** So now unit test evals are not perfect, and we realized that ourselves. Uh, we realized we had overindexed on unit test evals when the new models were coming out that were objectively stronger models.

**[10:15](https://www.youtube.com/watch?v=blrovBxxN9o&t=615s)** But we were-- they were still performing worse in our internal benchmarks, which was weird. Um, and because the majority of our evals were so fine-grained, this made it really hard to see the forest for the trees when benchmarking new mo- new models.

**[10:27](https://www.youtube.com/watch?v=blrovBxxN9o&t=627s)** There was always a lot of noise when we would try comparing runs. Like when you're looking at a single trace, it's, it's easy to kind of go through the trace and understand what's happening.

**[10:34](https://www.youtube.com/watch?v=blrovBxxN9o&t=634s)** But when you need to kind of look at it from... I don't know how to put it again. Sorry. Uh, when you wanna look at it, uh, through an aggregation of many traces, then it starts getting difficult to understand what's happening.

**[10:44](https://www.youtube.com/watch?v=blrovBxxN9o&t=644s)** Why are so many of these, uh, passing and some of these are regressing? Yeah. So we realized that, uh, maybe machine can help us. It turns out in that previe- previous video when I was investigating, uh, one experiment inside Braintrust, there is a lot of looking at that screen trying to figure out what went wrong.

**[11:00](https://www.youtube.com/watch?v=blrovBxxN9o&t=660s)** And we were like, "Hey, maybe we can like just give this whole data to, once again, a reasoning LLM and compare the models for us." It turns out that with Braintrust MCP and reasoning model, you can just ask it to, "Hey, look at this run, look at this run, and tell me what's actually different about the new

**[11:18](https://www.youtube.com/watch?v=blrovBxxN9o&t=678s)** model that we are going to deploy." In this case, it was Gemini Pro versus Claude. And what the reasoning model found was actually really, really good. It found that Claude is like a deci- decisive executor, whereas Gemini is really yapping a lot.

**[11:31](https://www.youtube.com/watch?v=blrovBxxN9o&t=691s)** It's asking follow-up questions. It needs some positive affirmations, and it's sometimes even hallucinating, uh, about JSON structures. So yeah, it helped us a lot. It also surfaces a problem with unit test evals a lot, which is, um, different models have different ways of trying to achieve the same goal.

**[11:50](https://www.youtube.com/watch?v=blrovBxxN9o&t=710s)** And unit test evals are penalizing different paths. They are like hard-coded to only follow, follow one path. And yeah, our unit test evals were overfitting to our existing models or actually data collecting using that model.

**[12:03](https://www.youtube.com/watch?v=blrovBxxN9o&t=723s)** So what we started experimenting with is trajectory evals. Um- Yeah. Instead of grading just one iteration of an agent, we let the agent run till the whole, uh, to the, to the end state.

**[12:17](https://www.youtube.com/watch?v=blrovBxxN9o&t=737s)** And we are not grading just the end state, but we are also grading all the tool calls that were made along the way and, uh, all the artifacts that have been generated along the way.

**[12:26](https://www.youtube.com/watch?v=blrovBxxN9o&t=746s)** Um, this can be also paired with LLM-as-a-judge. Vitor is going to speak about that later.

**[12:32](https://www.youtube.com/watch?v=blrovBxxN9o&t=752s)** Um, yeah, but they are not free. I think they have really high return on investment, but they are much harder to set up, um, especially if you are evaluating runs that have tools that cause side effects, right?

**[12:46](https://www.youtube.com/watch?v=blrovBxxN9o&t=766s)** When you are running an eval, you definitely don't wanna send a email on behalf of the customer once again, right? Um, so we had a fundamental question whether we should mock environment or not, and we decided that we are not going mock, we are not going to mock the environment because otherwise you're going to get data that

**[13:03](https://www.youtube.com/watch?v=blrovBxxN9o&t=783s)** is just not reflecting the reality. So what we started doing is just mirroring, uh, user's environment and crafting a synthesis, uh, synthetic copy of that. Uh, also, they are much slower, right?

**[13:15](https://www.youtube.com/watch?v=blrovBxxN9o&t=795s)** So they can sometimes take, like, up to an hour, um, so it's not pretty great.

**[13:21](https://www.youtube.com/watch?v=blrovBxxN9o&t=801s)** And we're also leaning a bit more into LLM as a judge. Uh, this is when you're using LLM to grade or compare results from your evals. And it's tempting to lean into them for everything, but you need to make sure that the judge is judging things correctly, which can be surprisingly hard.

**[13:36](https://www.youtube.com/watch?v=blrovBxxN9o&t=816s)** Uh, and you also have to be careful not to introduce subtle biases, right? Because even small things that you might overlook might end up influencing it.

**[13:44](https://www.youtube.com/watch?v=blrovBxxN9o&t=824s)** Lately, we've also been experimenting with this concept of rubrics-based scoring. We use an LLM to judge a run, but each row in our dataset has a different set of rubiks, rubrics that were handcrafted by a human and described in natural language what specifically about this run should the LLM be paying attention to for the score.

**[14:02](https://www.youtube.com/watch?v=blrovBxxN9o&t=842s)** Uh, so one example of this, did the agent react to an unexpected error from the calendar API and then try it again?

**[14:10](https://www.youtube.com/watch?v=blrovBxxN9o&t=850s)** So to sum it up, here's our current mental model of the types of evals that we build for Zapier Agents. We use LLM-as-a-judge or rubrics-based evals to build a high-level overview of your system's capabilities, and these are great for benchmarking new models.

**[14:23](https://www.youtube.com/watch?v=blrovBxxN9o&t=863s)** We use trajectory evals to capture multi-turn criteria, and we use unit test-like evals to debug specific failures, uh, hill climb them. Uh, but beware of overfitting with these.

**[14:34](https://www.youtube.com/watch?v=blrovBxxN9o&t=874s)** Yeah. And a couple of closing thoughts. Don't obsess over metrics. Uh, remember that when a good metrics become a target, it ceases to be a good target. Um, so when you're close to achieving 100% score on your eval dataset, it's not meaning that you're doing good job.

**[14:49](https://www.youtube.com/watch?v=blrovBxxN9o&t=889s)** It actually meaning that your dataset is just not interesting, right? Because we don't have AGI yet, so it's probably not true that your model is that good. Um, something that we're experimenting with lately is dividing the dataset into two pools.

**[15:04](https://www.youtube.com/watch?v=blrovBxxN9o&t=904s)** Uh, into the regressions dataset to make sure that if we are making any changes, we are not breaking existing use cases for the customers, and also the aspirational dataset of things that are extremely hard.

**[15:14](https://www.youtube.com/watch?v=blrovBxxN9o&t=914s)** For instance, like nailing 200 tool calls, uh, in a row.

**[15:20](https://www.youtube.com/watch?v=blrovBxxN9o&t=920s)** And lastly, um, let's take a step back. What's the point of creating evals in the first place? Um, your goal isn't to maximize some imaginary number in a lab-like setting.

**[15:30](https://www.youtube.com/watch?v=blrovBxxN9o&t=930s)** Uh, your end goal is user satisfaction, so the ultimate judge, um, are your users. You shouldn't be optimizing for the biggest scores for the evals and completely disregard the vibes.

**[15:40](https://www.youtube.com/watch?v=blrovBxxN9o&t=940s)** So that's why we think the ultimate verification method is an A/B test. Just take a small proportion of your, portion of your traffic, let's say 5%, and route it to the new model, route it to the new prompt, monitor the feedback, check your metrics like activation, user retention, and so on.

**[15:56](https://www.youtube.com/watch?v=blrovBxxN9o&t=956s)** Based on that, probably you can make the most educated guess, uh, instead of being in the lab and optimizing this imaginary number.

**[16:06](https://www.youtube.com/watch?v=blrovBxxN9o&t=966s)** That's all. Thank you.

**[16:08](https://www.youtube.com/watch?v=blrovBxxN9o&t=968s)** Thank you. [audience applauding] [upbeat music]
