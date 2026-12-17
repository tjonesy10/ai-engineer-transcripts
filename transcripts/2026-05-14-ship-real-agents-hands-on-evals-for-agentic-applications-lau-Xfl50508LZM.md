---
title: "Ship Real Agents: Hands-On Evals for Agentic Applications — Laurie Voss, Arize"
video_id: "Xfl50508LZM"
url: "https://www.youtube.com/watch?v=Xfl50508LZM"
upload_date: "2026-05-14"
date_precision: "exact"
duration: "2:04:18"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 22765
---

# Ship Real Agents: Hands-On Evals for Agentic Applications — Laurie Voss, Arize

[Watch on YouTube](https://www.youtube.com/watch?v=Xfl50508LZM) · uploaded 2026-05-14 · 2:04:18 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Xfl50508LZM-ship-real-agents-hands-on-evals-agentic))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=0s)** [on-hold music] Hi, everybody.

**[00:15](https://www.youtube.com/watch?v=Xfl50508LZM&t=15s)** Uh, my name is Laurie Voss. I am head of developer experience at Arize AI. Uh, in a former life, I co-founded npm, Inc. So some of you may remember me from when I used to talk incessantly about JavaScript.

**[00:25](https://www.youtube.com/watch?v=Xfl50508LZM&t=25s)** Now I talk incessantly about AI. Uh, what I think about mostly is how to test AI systems, how to make s-- AI systems that actually work. Uh, so we've got a good long stretch of time today.

**[00:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=40s)** Uh, so we're gonna cover a lot of ground. Uh, we're gonna start with the fundamentals, uh, what evals are, uh, why you need them, and why agents make evaluation harder than a simple LLM call is.

**[00:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=51s)** Uh, and then we're going to set up tracing, uh, which is how you capture the raw data that you need to run evals in the first place. Uh,

**[01:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=60s)** we're also gonna, uh, run a simple AI agent with the Claude A-Agent SDK, uh, and look at the traces that it produces. Once we've looked at the data, uh, we're gonna do something that most of the tutorials skip.

**[01:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=74s)** Uh, we're going to actually look at the data. We're going to read our traces, categorize what went, what went wrong, uh, and figure out what to, uh, measure before we write a single eval.

**[01:25](https://www.youtube.com/watch?v=Xfl50508LZM&t=85s)** Uh, then we're gonna write three kinds of evals. We're going to write, uh, a simple code eval, deterministic, uh, cheap, easy to run. Uh, we're going to use some of Arize's built-in evals.

**[01:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=97s)** Uh, and then we're going to use, uh, LLM evals, uh, where an LLM, uh, judges the semantic content of the output, uh, and judges whether things have succeeded or failed in a more flexible, uh, non-deterministic way.

**[01:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=115s)** Uh, we are going to use the built-in evals, and we're also going to write a custom eval from scratch.

**[02:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=121s)** Uh, and we'll also test whether our judges are judging correctly, a process called meta-evaluation.

**[02:08](https://www.youtube.com/watch?v=Xfl50508LZM&t=128s)** Uh, and then we'll finish with datasets and experiments. This is how you iterate on your agent. This is how you impr-- use evals, not just to tell you whether things went wrong, but to improve your agent.

**[02:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=138s)** Uh, and we're gonna do, at the end, a brief look at what comes next after you've got this stuff down. So practical frameworks you can use after you leave this room, the impact hierarchy, the data flywheel, uh, and a quick tour of techniques like, uh, pairwise evaluation and reliability scoring.

**[02:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=156s)** Um, this is, uh, the slide that I left up while you were waiting. Hands up if you intend to actually attempt to code along.

**[02:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=166s)** Wow. Impressive. Also, just impressive how many people are in this room. Like, this is the, you know, last session of the day, and it's evals, kids. And do you know that it's about evals?

**[02:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=174s)** This is like-- It's not the most exciting topic. I'm very proud you're here. Uh, this workshop is about evaluating an agent, though, so it's not gonna be about building an agent.

**[03:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=185s)** I'm kind of assuming you've already built an agent and you're having problems with it be-- going off the rails radically. So the, uh, learner notebook that you're gonna get there has an agent already built for you.

**[03:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=194s)** We are not going to spend any time on how do you build an agent and what makes an agent good or bad. We are going to be evaluating this agent that I've already written.

**[03:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=201s)** Um, we're also gonna be using Claude, both to power the agent and to power the evals. Uh, I picked Claude because everybody seems to have switched to Claude in the last couple of months.

**[03:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=212s)** Like, I'm hoping you have a Claude AP-- uh, a Claude account already, so you don't have to sign up for an API key right now. But if you do, uh, now is the time.

**[03:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=221s)** Um, you can, if you want to, use OpenAI or Gemini with our stuff. It is completely open source. It is, uh, open standards. It will work with those as well.

**[03:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=230s)** Uh, but for simplicity, I have not, uh, included any examples of how to use OpenAI or Gemini in this stuff. Um, you will also need a free [REDACTED:username] Cloud account.

**[04:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=241s)** Uh, [REDACTED:username] is open source and will run on your laptop, but [REDACTED:username] Cloud doesn't involve installing anything, so it's the easier way to get up and running faster. Um, [REDACTED:username] Cloud is where our log data will be sent.

**[04:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=253s)** Uh, so you'll need a [REDACTED:username] API key to, uh, get permission to send it there.

**[04:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=259s)** Um, hopefully, you've got these links to these slides 'cause I'm gonna advance them in a second. Um, and really, you only need the one to the notebook 'cause the notebook has the links to everything else in it.

**[04:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=271s)** Uh, who is at this point completely confused and needs some help? 'Cause I've built in some time for that. Feel free to ask questions, uh, and, and don't, don't worry about it.

**[04:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=283s)** I've built in time for asking like, "I don't know what this is. I'm accidentally on the wrong product." Uh, speaking of which, uh, Arize has two products. One is called Arize AX, and one is called Arize [REDACTED:url]

**[04:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=295s)** We are working with Arize [REDACTED:username] today. If you go to our homepage, there's a big button on it that says Sign Up, and it will sign you up for AX, which is the enterprise product, and you don't wanna do that.

**[05:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=303s)** If you're completely confused about where your API ki-- API key goes and what your host name might be, it is because you have signed up for the wrong product.

**[05:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=311s)** So make sure you are signing up for [REDACTED:url] Uh,

**[05:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=317s)** so without-- with that stuff out of the way, or at least while you're frantically still installing things, uh, let us cover the basics. What is an eval? Who in the room, hand-- show of hands, feels like they already know what an eval is?

**[05:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=329s)** Like, really knows. Okay, great. You're in the right room. Uh,

**[05:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=335s)** so one of the things that bugs me about evals as a field is that we use a whole bunch of words that come from ML land. We use a bunch of jargon that comes from L-- ML land that AI engineers do not need to know and do not understand and makes it needlessly opaque.

**[05:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=350s)** So you can think of traces-- You can think of evals as being tests because that is what they are. And the things that power our tests are log data, and the log data we call traces.

**[06:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=361s)** Um- So just as logs record what your server did at runtime, traces record what your AI did. Every agent call, every tool call, el- every LLM invoca- invocation, all of the inputs and outputs from your AI application, uh, are recorded as traces.

**[06:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=378s)** Um, and the building blocks of traces are called spans. Um,

**[06:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=383s)** each span represents one step, uh, in the execution. So an LLM call is a span, a tool call is a span, uh, a full agent turn is a span that contains other spans inside of it.

**[06:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=394s)** It's this nested data structure, uh, that, you know, can be easily imagined as JSON because it is JSON a lot of the time. Um, each span records the-- its input, its output, but also a bunch of metadata.

**[06:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=407s)** Uh, so things like timing and token coun- token counts, uh, stuff that you need to understand what went on. Uh, and that is your mental model today. You are writing, you are writing tests for a brave new world of applications that are very hard to test.

**[07:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=420s)** So it's not rocket science. Um, why do we need them? Well, the reason we need AI evals is because of the vibes problem. Uh, a lot of people build an AI feature and test it by running a few queries and sort of going, "Does this look right?"

**[07:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=436s)** Um, then you ship it, and it fails on inputs that you didn't test. It fails on edge cases. It fails on people being adversarial and putting bad stuff in there that you weren't expecting.

**[07:25](https://www.youtube.com/watch?v=Xfl50508LZM&t=445s)** Uh, and it fails most often on people asking questions that are dumber than you were expecting. That is the, the primary way that agents fail, is people using vocabulary that you weren't expecting, uh, to hit an agent that is expecting a bunch of nouns and verbs that those people don't know.

**[07:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=462s)** Um, so the usual fixed unit test doesn't work here. Uh, and the reason that's true is because the same prompts will produce different texts on every single run, but ev-- those outputs, those different outputs might all be correct.

**[07:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=476s)** There's a huge, uh, space of potential correct outputs, so you can't just have basic string matching like most unit tests do, uh, to make sure that your tests are running successfully.

**[08:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=486s)** So a lot of teams fall back on human review. They watch it, they run it, they ship it. Uh, and that doesn't scale because it doesn't catch regressions, and most importantly, it doesn't run in CI.

**[08:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=497s)** So what you can't do without v- evals is you can't change your s- system prompt to fix a tone issue because the tone might get better, uh, but suddenly the bot might be hallucinating product features.

**[08:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=508s)** Uh, and without evals, you won't catch that.

**[08:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=512s)** Um, without evals, you won't catch that because until a user report, uh, reports it be-- with a bot. You can do something called a faithfulness eval, uh, which will tell you whether or not your bot is, uh, actively using its source material correctly.

**[08:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=528s)** Uh, and we're gonna show you how to build one of those today. Um,

**[08:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=533s)** and every prompt change potentially affects every kind of input that users send. This is another way in which, uh, eval, uh, AI agents are different, is if you change one thing about your prompt, it doesn't ch- change the thing you were trying to change.

**[09:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=546s)** It changes everything that the agent does because it-- the agent absorbs the prompt as a block, uh, and will do unpredictable things as you cha-- make even minor changes in wording.

**[09:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=556s)** Uh, so you don't wanna fix one thing and break another. Uh, and evals give you a way to, uh, test that everything is working the way that it's supposed to, including all of the things that it used to do.

**[09:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=568s)** Uh, you also can't switch models without evals, and this is very important because the, uh, big model labs come out with a new model every couple of months. Uh, and the models are meaningfully different in how they-- You know, they're not just better, they're different.

**[09:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=581s)** Uh, so a prompt that worked for Sonnet 4.5 does not work for Sonnet 4.6. Uh, and if you don't have evals, then that's a very expensive and cumbersome process where you have to test everything that you tested previously again to see if it works.

**[09:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=594s)** Uh, whereas if you have a suite of evals, you can just run a regression and know whether or not it is safe to upgrade.

**[10:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=601s)** Um, and this is not theoretical. Uh, real teams that are shipping real AI agents that people use all the time, Descript, Bolt, Anthropic itself with Claude Code, this is how they do it.

**[10:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=612s)** Uh, they ship-- They all follow the same pattern. They started by shipping fast and checking things with vibes and discovered that it didn't scale and moved on to, uh, formal evals.

**[10:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=623s)** Uh, so that's the arc that we're gonna follow today.

**[10:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=627s)** Like I mentioned, there are two types of evals. There are code evals, uh, which are deterministic functions you write yourself. They're just, you know, basic Python or TypeScript. Uh, they run in milliseconds, and because they are just code, uh, they cost basically nothing to run.

**[10:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=642s)** Um, you can do a lot with code evals. If the output of your agent is supposed to be JSON, you can test whether it is JSON. You can test whether it is under five hundred tokens.

**[10:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=651s)** You can, uh, you can ask-- you can check whether it mentions the thing that you asked about. Um, the big advantage of code evals is that they're super fast and super cheap and totally re- reproducible.

**[11:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=661s)** So if you have something simple that you need to test, you don't need to throw an LLM eval at it every single time. You can get quite far with things that look basically like old-style unit tests, although there is a lot of subtlety to how to, how to, uh, put them together that we're going to cover today.

**[11:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=678s)** Uh, the downside of code evals is that, like unit tests, they're going to be brittle. When your output becomes complex or, uh, extremely non-deterministic, uh, you're going to find that you need to move to the other type of evals, uh, which is LLM-as-a-judge.

**[11:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=693s)** Um, with LLM-as-a-judge, you use a second E-- a second LLM to judge the output of the first LLM. Usually, you use an LLM that is more powerful than the one that you put into production.

**[11:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=707s)** Um, you grade your outputs against a rubric, rubric being another one of those terms that the ML engineers snuck in there. A rubric is just a set of rules.

**[11:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=714s)** It can be-- It's just a prompt, basically, uh, that defines all of the things that you need to, uh, test. Um- And because LLMs are p- LLM evals are powered by an LLM, they are a lot more flexible.

**[12:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=730s)** So, uh, you can say, "Was this response factually accurate?" You can say, "Did it stay faithful to the source material?" You can ask, "Is the tone right for a customer inter- interaction?"

**[12:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=740s)** There's noth- there's no kind of unit test that you could write that would check for tone, but an LLM is very good at that kind of stuff. The strength of LLM judges is that they understand meaning, uh, not just basic strings.

**[12:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=752s)** But LLM as a judge has trade-offs. Uh, the biggest weakness is that they are expensive, uh, both in terms of time and actual money. Um,

**[12:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=761s)** and they are non-deterministic themselves, which means that your LLM as a judge can itself be wrong. You have to prompt your LLM to be a judge, and that prompt is just as complicated as the prompt that you were putting into your application itself.

**[12:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=774s)** So you have to spend some time making sure that your, uh, that your LLM as a judge is aligned, that your LLM as a judge is actually judging what you intended it to judge, and that it does that in a way that you believe is correct.

**[13:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=786s)** Um, there's also a third type of eval, which is human evaluation. Human evaluation is the gold standard. It is great. Humans are the best at judging whether things are good or bad according to hum- other humans.

**[13:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=797s)** Uh, the problem is that humans don't scale. You need this stuff to run in CI. You need it to run thousands of times a day. Uh, there is no way, even if you work at, you know, Meta or Google, and you can hire, you know, the population of a small country to do your evals for you, that

**[13:30](https://www.youtube.com/watch?v=Xfl50508LZM&t=810s)** it's going to be cost-effective to have humans doing your evals for you. Uh, so, uh,

**[13:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=817s)** what we use humans to do is to build what we call, you're gonna hear about this later, a golden dataset of known good answers that you can then judge your evals against.

**[13:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=827s)** Uh, a fun fact about human annotators is that about 50% of the time, even if you are using humans to judge your-- the output of your i- of your AI application, uh, they're going to get it wrong 50% of the time, because if you hire somebody to do nothing but test your code, they're gonna get tired.

**[14:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=844s)** Uh, and, uh, just fatigue makes them miss things roughly 50% of the time. But code evals, human evals, and LLM as a judge, they are not competing approaches. They are complementary approaches.

**[14:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=854s)** A real eval suite is going to use all three of these at the same time.

**[14:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=859s)** So the question becomes: when do you use which? Uh, use code evals when the answer is deterministic. So format validation, length limits, forbidden phrases, required fields, all of that kind of stuff you can very deterministically check.

**[14:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=871s)** Uh, uh, and then use LLM judges when you need semantic understanding. So like I said, a, a correctness eval asks, "Did it answer the question accurately?" Uh, a faithfulness eval asks, "Did it stick to its source material and only its source material when you were answering that question?"

**[14:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=888s)** Uh, and you can ke- you have to keep humans in the loop, uh, for failure modes you haven't seen before. You have to make sure that your evals are being run in a way that humans believe is real and believe is correct, uh, because LLM judges can be wrong.

**[15:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=904s)** Um, and all of that stuff is true of any application that uses an LLM for anything, but agents make it even harder because agents have cascading failures. Uh, and in an agent, you have not just one thing that you are testing, but a series of things.

**[15:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=918s)** You have an agent that ha- that can take any number of paths, and an early misstep on one of those paths can, uh, lead the agent to radically incorrect directions.

**[15:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=928s)** So if you imagine, uh, asking an ev-- like, if you have an eval that has... Sorry, if you have an agent, uh, that has-- is making tool calls, uh, you have to test, uh, whether the agent picked the right tool, whether it sent the right parameters to that tool, whether it correctly understood the output of that tool,

**[15:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=946s)** and that's just adding one tool call, whereas an agent can run multiple tool calls in a single session. Uh, and each of those tool calls relies on the output of the previous tool call.

**[15:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=956s)** Uh, so it gets very, very complicated very, very quickly, which is why you generally need to throw an LLM at the problem. Uh,

**[16:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=965s)** doo, doo, doo. Uh, and then there's multi-agent systems. If you haven't made things complicated enough, uh, you get additional levels of complexity because then you have to test, did my routing LLM, uh, choose the right sub-agent before it got-- before anything started happening?

**[16:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=982s)** And then did my sub-agent correctly understand what it was being asked to do? Did it pass the information back correctly? Did it stop when it was supposed to?

**[16:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=989s)** Uh, so all of this stuf- stuff builds up and cascades. Uh, an example, uh, would be you ask your agent to, uh, write a report on Tesla. Uh, the first agent that does the research is like, "Oh, I guess you must mean Ni- Nikola Tesla."

**[16:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=1005s)** It writes you-- It sends you a whole bunch of information about, you know, the 18th century inventor. Uh, and then you output an investment case that is based entirely on, uh, you know, whether Nikola Tesla was a good guy, uh, and that gets forwarded to your boss, uh, and nobody notices because the agent was just doing this

**[17:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=1021s)** all autonomously. That is the cascading failure that we are trying to avoid.

**[17:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=1027s)** Uh, but agents can also do the opposite. Uh, they can get things right in a way that you weren't expecting. So one of the hazards of writing evals is writing evals that are too prescriptive.

**[17:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=1037s)** You don't want to write an eval that says, "I'm expecting it to call tool A and then tool B and then make decision C, uh, and then get the answer," because the agent might find a way to be more clever than that.

**[17:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=1048s)** Um, this happens a lot in production. The agent will find a loophole, or it will find, uh, a faster way of doing what you were-- of doing what it's doing, especially if you've just upgraded, uh, your model.

**[17:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=1060s)** It will get better at doing things that it was doing before. It will do them in fewer steps, so your evals will break if they are too prescriptive. Um,

**[17:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=1070s)** uh, yeah, and that's a hard problem. Um, there's another way to categorize evals into two groups, into two groups, which is, uh, capability evals, uh, versus regression evals. So, uh, a capability eval is giving your agent a hill to climb.

**[18:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=1086s)** You've given it something that it is-- that you know that it's bad at and something that it's going to mostly fail at. Uh, and you are giving it a loop where it can get progressively better at passing this capability eval.

**[18:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=1099s)** Once it's hit 100% on a capabil- capability eval, a capability eval becomes a regression eval. You build that into your, into your test suite, and you make sure that it can always do the things that it used to be able to do, and you give it a new capability eval where it climbs a new hill and adds

**[18:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=1114s)** a new functionality. So in the life of your eval suite, you're going to be constantly turning capability evals into regression evals.

**[18:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=1123s)** Uh, this is what an eval result looks like. Uh, it's very simple. Uh, you can imagine a JSON object with this stuff in it because that's what it is.

**[18:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=1134s)** Uh, you get a score, uh, a label, uh, that is human-readable. Uh, and LLM judges add a third thing. They add an explanation. Um, code evals don't produce explanations because they are just code.

**[19:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=1146s)** You didn't build an explanation into it. But LLM evals, uh, are extremely helpful in that they don't just say why it was... that something was wrong, they say why they think it was wrong.

**[19:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=1156s)** As we're going to see, this is extremely helpful when you are building your eval suite. Um, because it can tell you what was wrong, it can tell you what was missing, it can tell you what the agent should have done differently.

**[19:25](https://www.youtube.com/watch?v=Xfl50508LZM&t=1165s)** It will give you hints as to how to make your prompt better, which is extremely helpful.

**[19:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=1171s)** Uh, here's what an explanation from a real eval looks like. So, uh, in this case, the, uh, prompt was to-- the user was asking for budget travel recommendations, uh, for Tokyo.

**[19:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=1185s)** Uh, and the LLM-as-a-judge has said, "Okay, well, they gave travel recommendations, but they didn't specify how much everything cost. Uh, so if I'm ask- if I'm looking at budget travel, uh, that's a failure."

**[19:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=1196s)** That's a really subtle distinction, right? Because you-- if you were saying, you know, "Did it give me travel recommendations to Tokyo?" It absolutely did. Uh, but it didn't follow everything I asked it to do.

**[20:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=1207s)** It didn't follow the subtlety of the original request.

**[20:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=1212s)** Uh, and that explanation is what makes evals actionable. Uh, you know what to fix in the prompt because you have an explanation that says, "This is what went wrong."

**[20:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=1222s)** Uh, and more usefully, when you run evals across thousands of traces, uh, or thousands of spans, you will find, uh, patterns. You will find, uh, that your agent fails on the same kind of problem in the same kind of way lots and lots of times, and that gives you a hint as to what is a one-off failure,

**[20:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=1241s)** you know, just the agent being weird and non-deterministic, versus what is a systema- systematic failure, which is likely to be a problem with your prompt. Uh, of course, if you've run, uh, an eval against, you know, a thousand traces, uh, and you've got a thousand explanations, then you have-- you as a human have to read a thousand

**[21:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=1260s)** explanations, which provi- which, uh, creates a new problem, which is reading a thousand explanations and categorizing them all is kind of a pain in the ass. So you get a third LLM involved.

**[21:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=1270s)** Uh, and you get the LLM to read the explanations and turn them into categories, uh, until it's LLMs all the way down. Um,

**[21:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=1279s)** so this is the full loop that we're gonna build. Instrumentation is where you start. That is where you start capturing the data. Uh, you get traces, you evaluate them, you annotate your, uh, evaluations, you analyze the results, uh, and then you change your prompt, you change your application, you improve your application, and you start over.

**[21:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=1298s)** So let's get started with the actual evals. Uh,

**[21:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=1305s)** who, who wants to be set up with [REDACTED:username], is not yet set up with [REDACTED:username]?

**[21:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=1311s)** Okay. What do you need? What-- Where are you stuck? Or are you not-

**[21:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=1315s)** Oh, I should... I was-

**[21:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=1316s)** Okay, sorry. Great. Excellent. Everyone is set up with [REDACTED:username] as far as I can tell, or they're not brave enough to put their hand up and say they aren't.

**[22:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=1324s)** Uh, so what is [REDACTED:username] now that I've been talking about it for, you know, twenty minutes? Uh, [REDACTED:username] is Arize's open source AI observability platform. What it does is it captures your trace data, it captures those logs that we're generating.

**[22:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=1338s)** So every LLM call, every tool call, every agent step, uh, with the inputs and outputs at each point. Uh, and it also captures and stalls your-- stores your evals and gives you a UI for examining all of that.

**[22:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=1349s)** Uh, and, uh, it also gives you a way to run, uh, experiments on that data, uh, so that you can test how things are improving and make your application better.

**[22:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=1360s)** Uh, like I said earlier, you can run it locally on your laptop if you want to, but we're using [REDACTED:username] Cloud today because that involves not installing any software.

**[22:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=1368s)** So let's look at our actual notebook. Uh,

**[22:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=1375s)** the first thing is the pip install. We're installing the Claude Agent SDK, like I said. We are installing openinference-instrumentation-claude-agent-sdk. This is the magic. Every, uh, SDK, every framework that is out there has a, uh, integration package written by us, uh, that automatically instruments, uh, and starts collecting logs from that framework.

**[23:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=1399s)** This is why, uh, Arize [REDACTED:username] is so useful, is you don't have to dig into the bowels of your framework or dig, dig, dig into the bowels of OpenAI or Claude or Gemini, uh, and get it to send logs to you.

**[23:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=1411s)** The people who built that software have already decided on this, uh, open source, uh, standard called OpenInference. Uh, and they've plumbed in all of those log lines already.

**[23:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=1421s)** So all you have to do is tell it to start sending those logs to a particular place. Uh, and that is what we're going to do in a bit.

**[23:49](https://www.youtube.com/watch?v=Xfl50508LZM&t=1429s)** Um, so let's move on to, uh, the very first call. Um,

**[23:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=1436s)** we've got, uh, those, uh, API keys. My API keys were pulled in via Colab Secrets. Uh, but you can just paste them in because no one's gonna see your screen, right?

**[24:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=1446s)** There's only you in this room. Uh, and then these two lines of code are the magic. You import [REDACTED:url]otel, uh, and you call register. You give it a project name.

**[24:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=1458s)** That's how you know what name it's going to show up in inside of, uh, [REDACTED:url] Uh- And you tell it auto-instrument equals true, and that is the magic command that tells it dig into the internals where you already know how to do stuff, uh, and turn on all of the logging.

**[24:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=1472s)** Uh, it's complaining at me in this error message, uh, because it is using a, a, a span processor, which is good for demos but not good for production. In production, you're going to get thousands of spans at once, so you want to use a batch processor.

**[24:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=1485s)** Uh, but this is not that, so, uh, it doesn't matter in this particular instance. Um, doo, doo, doo, doo.

**[24:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=1496s)** Oh, yes. We also brought in Anthropic, uh, up in the imports, uh, because we're using Anthropic to do the actual-- uh, to be the LLM that runs the LLMs as a judge, which is why we have to bring it in separately to the agent SDK.

**[25:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=1512s)** Uh, the Claude Agent SDK, if you haven't used it, is a very, very simple framework for building agents. That is why I picked it, because it's nice and simple and it doesn't have a whole bunch of, uh, ceremony.

**[25:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=1523s)** Um, you can-- uh, the agents can use the-- can use tools, they can search the web, they can maintain conversation across turns, which is really all I need my agent to be able to do for the purposes of this example.

**[25:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=1534s)** Um, OpenAI has their own a-agent SDK. Uh, and of course, there are whole agent frameworks like CrewAI, LangChain, Mastra, LlamaIndex, uh, all those sorts of things, uh, that will let you build lots-- a lot more elaborate agents.

**[25:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=1547s)** Uh, and we have instrumentation packages for all of them. So whatever you have used to build your agent, you can do the same two lines of code and just turn it on.

**[25:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=1556s)** Um, so, uh, you can go ahead and run that call. Um.

**[26:02](https://www.youtube.com/watch?v=Xfl50508LZM&t=1562s)** Sorry. May I ask a question?

**[26:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=1564s)** Sure.

**[26:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=1565s)** The [REDACTED:username] [REDACTED:username], I go to setting and I get the [REDACTED:username] Cloud Arize AX and I was not-- cannot find where to generate the API key.

**[26:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=1577s)** Am I right?

**[26:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=1578s)** Oh, no. Go to s- It happened to me. Um- Go to Spaces. You gotta go-- Yeah. You gotta ins-initialize one space before.

**[26:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=1583s)** Ah, so I have to select a space.

**[26:24](https://www.youtube.com/watch?v=Xfl50508LZM&t=1584s)** Yeah. You gotta launch the space- Just launch the space, and that's what you want.

**[26:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=1587s)** That's what I want to say. Thank you.

**[26:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=1588s)** Excellent.

**[26:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=1588s)** Thank you.

**[26:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=1588s)** Great.

**[26:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=1589s)** Thank you very much.

**[26:30](https://www.youtube.com/watch?v=Xfl50508LZM&t=1590s)** I have a question, actually. Sure. Sorry. Uh, what's the [REDACTED:username] collector endpoint? The [REDACTED:username] collector endpoint is the thing that I called the hostname. Uh. So it's, um, username.

**[26:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=1600s)** It's [REDACTED:username].[REDACTED:username]/s/ your username. Okay, thank you. All right. Uh, anybody else need help on that kind of stuff?

**[26:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=1610s)** Cool. It is warm in here. Um, ch, ch, cho.

**[26:58](https://www.youtube.com/watch?v=Xfl50508LZM&t=1618s)** Uh, so let's look at the actual agent. Today, we are building a financial analysis agent. Uh, a very, very simple agent indeed. It has just two sub-agents. Uh, it has one agent that does research.

**[27:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=1630s)** If you give it a stock ticker or a set of stock tickers, it's going to, uh, search the web for information about those companies. Uh, and then it passes that information to, uh, the second part of the agent, uh, which writes a concise financial report about that research.

**[27:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=1646s)** Uh, obviously, a real financial research agent, which is a thing people build in production all the time, uh, is gonna have a lot more elaborate databases to refer to.

**[27:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=1654s)** It's gonna have a lot-- It's not just gonna be doing web search. Uh, and it's also going to be able to write much more complicated reports. Uh, but that is fundamentally what we're going to ask it to do.

**[27:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=1664s)** Um, and here is how the, uh, two turns connect. You can see, uh,

**[27:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=1675s)** the Claude ca-- the Claude Agent SDK maintains conversation context. Uh, so turn one, it's doing research. Turn two, it's writing a report. Uh, and because it-- they are both using, in this line, the Claude SDK client, uh, that con-- the context from the first one is shared to the second one, and that's all you really need to

**[28:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=1692s)** know about what this agent is doing. I'm not going to go into the details of the boilerplate there. That is just, uh, handling output. Uh,

**[28:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=1703s)** so next, you set your API keys, like I said. You did all of that stuff already. Uh,

**[28:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=1711s)** you've done your register step. Uh, and, uh,

**[28:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=1717s)** I want to emphasize again, if there's anybody in the room using [REDACTED:username] AX, you are in the wrong place. You should be-- Sorry, using Arize AX, you should be using Arize [REDACTED:url]

**[28:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=1724s)** But I think everyone's got that down now.

**[28:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=1727s)** Yes. It, it redirects you from one to the other, so. Oh, really? That's how you can. Oh. Yes. Uh, so we showed the register function already. The register function to-- sets up OpenTelemetry.

**[28:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=1739s)** OpenTelemetry, also called OTel, is used by all of the major observability providers. So anybody who's doing logging, Kubernetes logs, all that kind of stuff is done via OTel. There is a layer on top of OTel, uh, called, um, uh, OpenInference, which adds a lot of extensions to OTel, uh, that are LLM-specific.

**[29:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=1759s)** So, uh, stuff like prompt text, completion text, token counts, which model it was called, what tools were invoked, all that kind of stuff is handled by, uh, the OpenInference extension to OTel, uh, that everybody builds for.

**[29:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=1771s)** Uh, and now we're building our agent. Like I said, those, those two steps. Um,

**[29:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=1783s)** this part is just us setting up our, uh, agents. Uh, we've create-- We're using Claude Haiku. The reason we are using Claude Haiku is because it is reliably dumb.

**[29:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=1793s)** It's not a very good agent, so it's going to make some mistakes, which will then give me something to test against. Uh, and I've given it one allowed tool, which is web search.

**[30:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=1801s)** Uh, and I've also given it a permission mode of acceptEdits, uh, because otherwise, uh, it keep, it kept trying to prompt me to, like, be able to change files, which turned out to be a mistake that we're going to cover later.

**[30:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=1813s)** Um, so it's cheap and fast, and it's great for demos like this. Uh,

**[30:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=1819s)** and these are our two turns, research and write report. Um-

**[30:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=1826s)** And we wrap all of this in an async function called financialReport, uh, which is all we need to create an agent. Um,

**[30:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=1835s)** we also do this line here, which is we are wrapping all of it in an OpenTelemetry span. Uh, the reason we are doing that is because by default, uh, the step one and the step two, the research step and the write report step will show up in [REDACTED:username] as, uh, separate traces 'cause they are separate agent turns.

**[30:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=1855s)** So we are here telling the agent that both of these should be considered a single agent doing a single thing. So we're just sort of pre-formatting our data to make it easy, uh, to handle the agent.

**[31:08](https://www.youtube.com/watch?v=Xfl50508LZM&t=1868s)** Uh, and with that done, we can run our agent. Uh, if you run your agent now, it will take a minute or two. Um,

**[31:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=1881s)** you can give it your own stock ticker and your own focus area if you want. I've given it Tesla. Uh,

**[31:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=1888s)** and this is what it wrote for me. It outputs some boilerplate about what it was doing. It was researching, it was writing, uh, and then it gave me an executive summary about Tesla.

**[31:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=1897s)** Uh, so we're asking it specifically to analy- to analyze the financial p- performance and growth outlook, uh, of Tesla. Uh,

**[31:49](https://www.youtube.com/watch?v=Xfl50508LZM&t=1909s)** and you can see that the LLM does multiple rounds of reasoning at the top. It does multiple steps of research before it gets to the writing stage. Uh, what's happening under the hood is it's doing a series of web searches.

**[32:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=1920s)** It's, it's doing a web search. It's finding out whether or not, uh, those, those, uh, search queries gave it useful information. It does more web searches. It goes into further depth.

**[32:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=1930s)** Uh, it is doing what an agent does. It is being non-deterministically helpful. Uh,

**[32:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=1936s)** and that is important because we couldn't have written a test that said it does one web search, and it gets all the answers. We couldn't have done a test that said it did five web searches and got an answer because we simply don't know what it's going to do.

**[32:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=1948s)** So then when it's done researching, we send the writing prompts, and it compiles everything into a report. Uh, and all of this stuff is non-deterministic, and that's cool.

**[32:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=1958s)** Um, and that is why we need evals, like I said, uh, because we can't predict the output from the input alone, and every single one of those decisions, uh, is going to be captured as a trace that we can test.

**[32:49](https://www.youtube.com/watch?v=Xfl50508LZM&t=1969s)** Um, so this is what it produced. Q4 '25 highlights, twenty twenty-six financial out- outlook, key growth drivers, risk assessment. Fantastic. Uh, it looks pretty legit to me. Um,

**[33:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=1985s)** but pretty legit is not enough to ship something to production. That is the whole point of evals is I-- is that the vibe is good, but we want to be doing better than vibes.

**[33:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=1994s)** Uh, so let's, uh, see what [REDACTED:username] captured when I ran that agent.

**[33:24](https://www.youtube.com/watch?v=Xfl50508LZM&t=2004s)** This is what the [REDACTED:username] UI looks like. This is-- each one of these rows is a span. So, uh, at the top level, you're seeing the input and output of the entire agent span.

**[33:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=2013s)** That was that thing that we did that wrapper around. You're seeing that it said, "Research Tesla," and, "Focus on financial performance and growth outlook," and you're getting the same output that we sh-showed in the Colab.

**[33:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=2022s)** Uh, but inside of it, you can see all of the things that went into it. So you can see in this instance, it did four different web searches. It, it queried financial performance.

**[33:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=2031s)** Uh, it queried growth outlook twenty twenty-six future. It queried quarterly results, revenue, profit margins. Uh, and it queried, uh, Cybertruck production Roadster demand twenty twenty-six, which I feel is particularly ominous for Tesla in twenty twenty-six.

**[34:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=2046s)** Uh, and you can see the two steps, one where it did the research, and you can do the oth- the other step, where it did the output. Uh, so all of the steps, everything-- every single thing that your agent di-did is captured in the [REDACTED:username] UI.

**[34:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=2060s)** Um, and that is the key to observability. We can observe. We can see what the hell is going on. That is what we wanted to be able to do.

**[34:30](https://www.youtube.com/watch?v=Xfl50508LZM&t=2070s)** Traces reveal every decision the agent made. Uh,

**[34:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=2074s)** and you can click into any span and see exactly what the model received as input, like I said, um, and all of that stuff. Uh...

**[34:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=2088s)** Let's, let's switch back to slides. Uh, what lives in a span? We've got a whole bunch of stuff. Uh, if you click into a span itself, you can get the exact details of a span.

**[34:58](https://www.youtube.com/watch?v=Xfl50508LZM&t=2098s)** So you can see, uh, annotations, attributes. Like I said, there's a lot of JSON under the hood. This is an actual span. This is-- You can see there's cost in there.

**[35:08](https://www.youtube.com/watch?v=Xfl50508LZM&t=2108s)** There's what model it was using. There's the token count, how many things it went through. Uh, and then the output messages is giant blocks, uh, and a whole bunch of other stuff.

**[35:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=2116s)** So, uh, what, uh, [REDACTED:username] is doing for you here is making this stuff a lot more readable than it would be by default. Um,

**[35:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=2127s)** but just one span, just one agent run is not enough. We want to be able to have multiple spans. We want to have a whole bunch of data, uh, to know what's going on.

**[35:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=2135s)** So, uh, in the notebook, there are twelve test queries, uh, that you can run. Um, it just takes a whole bunch of, uh, tickers and a whole bunch of focus areas, uh, and it runs them in a loop and runs the agent twelve times.

**[35:52](https://www.youtube.com/watch?v=Xfl50508LZM&t=2152s)** Um, I've already run these ahead of time because it takes a long time to do that, but you should kick them off now, and while I'm talking, they will run in the background for you.

**[35:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=2159s)** Should take about five minutes, but timing on this stuff is tricky. Uh, that is why I picked Haiku as well, 'cause it's fast, 'cause it's not thinking very hard.

**[36:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=2169s)** Uh, and while we're doing that, we can go back to our slides and cover some theory. Um,

**[36:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=2177s)** so we've got single ticker analyses, different focus areas, financial performance, revenue growth, competitive landscape, AI strategy, uh, and one comparative analysis, uh, where I've asked it about two tickers at once.

**[36:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=2189s)** I've asked it about Apple and Microsoft, uh, and told it to compare the two. Uh, this gives us the variety that we need. This is important, uh, to test a variety of possible use cases for this agent and how it would behave in those cases.

**[36:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=2201s)** Uh, in real data, you would not just have twelve of them, you would have several hundred of them based on, uh, all of the things you're ask- you're expecting people to use this agent to do.

**[36:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=2211s)** Uh, and it's very important to cover the edge cases. The Apple-Microsoft comparative analysis, for instance, uh, is a lot harder than a single ticker query because it has to do two sets of research about two different companies and not get them confused, uh, and then write a report about both of them at the same time.

**[37:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=2227s)** Uh, the Rivian query, for instance, asks about a company that ha- doesn't-- that isn't public yet, so there's much less obvious data sources for where it can get that kind of stuff.

**[37:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=2236s)** Uh, the Coca-Cola analysis, the KO, uh, is a very different kind of analysis from growth stock queries. So if we only tested on Apple and Nvidia, we might get, uh, false confidence about how good our agent is at doing financial analysis 'cause those are huge tech companies, lots of information available online.

**[37:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=2254s)** Uh, whereas people using this to do actual stock ticker analysis are going to ask about much more obscure companies and much more complicated questions.

**[37:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=2263s)** So as you're running it, you will see, uh, your traces begin to stack up. My traces look a lot more complicated than your traces right now. Don't worry about that.

**[37:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=2273s)** We're going to add all of the complications as we go. Yours are gonna be really short little rows right now. Uh,

**[38:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=2280s)** uh, you can see all thirteen of them now because I ran twelve plus that original one. Um, the initial Tesla query is there, uh, and before we write any evals, we have to look at the data.

**[38:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=2294s)** This is what I said at the beginning we were going to do. Uh, a lot of people just hand wave away looking at the data and like, "You look at your data.

**[38:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=2300s)** What does that actually mean?" Uh, you should, when writing a real eval suite, uh, be actually reading traces on a regular basis. This is not something that we're doing just in a lab.

**[38:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=2313s)** It's not something you do just in theory. You have to read the traces when you are putting together your initial evals because that is how you know, uh, what the agent is actually producing and what you should actually be testing because it's so non-deterministic.

**[38:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=2326s)** What was the input? What was the output? What specifically is broken? Uh,

**[38:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=2331s)** Anthropic, for instance, invested a whole bunch of time and money in tooling that makes it very, very easy for them to read their a-- to read their agent evals.

**[39:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=2340s)** Uh, that is-- and their agent outputs. That is what, uh, we are doing here for you. We are providing you with that tooling. Um,

**[39:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=2352s)** so, uh, you need requirements first. Before you can categorize failures, uh,

**[39:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=2360s)** you need to know what success looks like. Uh, a way that evals tend to fail is, uh, asking questions that are too broad or require context that us- that your agent doesn't have.

**[39:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=2372s)** Uh, so you can't say it doesn't work. You can't have-- if you haven't defined what works means. So for our financial ana- analyst, what does a good report look like?

**[39:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=2382s)** You can't just say the report should be thorough. You can't just say the report should be in-depth. What does that mean? Uh, so in this case, we want our repor-- our agent to report actionable recommendations.

**[39:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=2394s)** We want it to be able to tell us whether we should buy the stock or not. That's a very specific thing that we need it to be able to do.

**[40:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=2400s)** So it should be able to distinguish between forward-looking analysis and historical summary, uh, because those are our success criteria. And like I said earlier, this isn't rocket science. This seems like obvious stuff, uh, but you need to define that stuff up front, uh, and write requirements down, uh, because otherwise you will have vague evals that are basically

**[40:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=2421s)** flipping a coin. You're like, "Did the a-- did it do well or what not?" The agent doesn't know because the agent doesn't have enough context. It doesn't have enough rules to decide whether or not things are good or bad.

**[40:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=2431s)** Uh, and this is not a purely technical exercise. This is where you should get your stakeholders involved. This is where you should get domain experts involved. This is where you should get your product managers involved.

**[40:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=2440s)** This is where you should get your actual users involved, uh, because they are the ones who know what good looks like. The engineer who is writing your agent is not necessarily going to be the best judge of, uh, what a good outcome looks like.

**[40:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=2454s)** They might say, "Oh, well, that looks legit to me," whereas an actual user would go, "This is completely useless." Uh, so it's very cross-functional. Um,

**[41:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=2463s)** and, uh, if you can't define what great means, you're not going to be able to, uh, write an eval that checks for what a great is.

**[41:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=2472s)** So a quick note on where to get test, test data. Um,

**[41:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=2476s)** we have in this workshop production traces because we've already run the agent. Uh, what if you're building something brand new? What if you are in development and you don't have real users to generate real trace data for you?

**[41:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=2487s)** Uh, the answer is synthetic data. Get, uh, yet another LLM involved. Get it to generate a bunch of fake queries, uh, that are deliberately as across the spectrum of use cases as the LLM can imagine, uh, to generate real traces that test what your agent would do if you gave it that data.

**[41:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=2505s)** Uh, the examples that I like are, uh, if you give this, uh, if you give a financial anal- analysis agent to a bunch of real users, one of them is going to ask, you know, research Tesla financial per- performance.

**[41:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=2519s)** One is gonna ask, what's going on with Tesla stock? Which is the same question phrased completely differently. One is gonna be like, "Yo, is Tesla a buy right now?"

**[42:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=2526s)** Uh, which is the same question, uh, you know, phrased for Gen Z. Uh, but they're all the same it- intent, but they look very different. So the outcomes might or might not be different, and you won't know until you run your evals.

**[42:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=2541s)** Uh, we're also going to need to include edge cases, so non-existent tickers, multi-part questions, jailbreak attempts, adversarial stuff. Um, they might just be one percent of your traffic, but they are the one percent of your traffic that tends to end up on Twitter when your agent goes completely off the rails.

**[42:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=2556s)** Uh, so your test data should look like production data. The best place t-to get, uh, eval data, uh, test data is from production. Throw the agent into production and get some stuff.

**[42:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=2567s)** If that is too dangerous, then synthetic data is your next best bet.

**[42:52](https://www.youtube.com/watch?v=Xfl50508LZM&t=2572s)** Now let's examine those traces. If you've been running it in the background, you should probably have finished generating those traces by now. Uh, so let's see what Apple did.

**[43:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=2581s)** Uh, I wanted to be able to, you know, go to specific things that went wrong in specific ways, which is why all of my data is pre-generated, because it's all non-deterministic, so I couldn't predict that it was going to go wrong.

**[43:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=2593s)** Uh, so Apple's one did a really funny thing, which is it did a whole bunch of research, uh, and then it tried to write the output to a file 'cause it thought it was Claude Code and it was like, "Oh, you wanted a report, so I'm going to produce a markdown file on disk for you."

**[43:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=2607s)** Uh, and then it, uh... So it completely f- it tried to call the write tool and then completely failed 'cause it was running in a, uh, a notebook which doesn't have write permissions.

**[43:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=2617s)** Uh, and this was a real failure of the agent that I didn't predict when I was putting together this demo. I was not expecting, uh, that it would try and write to disk.

**[43:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=2625s)** I didn't give-- I didn't ask it to do that. Uh, I was just too vague about my requirements of write a report. Write a report to the output, not to the disk.

**[43:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=2634s)** Uh, so what actually happened with out- with Apple? What did it say? Uh, it presented a concise financial report, but it didn't say whether I should buy it or not.

**[44:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=2646s)** It just said, "Dominates in near-term profitability and market cap," which is nice, but not what I wanted, right? I wanted something to tell me whether or not I should buy this stock.

**[44:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=2654s)** Uh, the NVIDIA report, uh, was likewise, uh, very thorough but not actionable. It didn't tell me whether or not it should buy it. Um, which other ones were interesting?

**[44:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=2666s)** Uh, let's look at the NVIDIA one 'cause it is cool.

**[44:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=2672s)** Where did I put NVIDIA? There it is. Uh, so it did four web searches, uh, including the competitive landscape, specific competitors, stuff like that. Um,

**[44:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=2684s)** uh, and it actually did the output correctly. It wrote the output to, uh, the, the agent itself. Um,

**[44:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=2693s)** but this is why you have to read your traces, 'cause if I'd read my traces, uh... If I hadn't read my traces and I'd just judged it on the output, the output of the Apple one where it tried to write to disk is complete garbage.

**[45:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=2705s)** But it's not because it didn't write the report correctly. It had all of the data that it needed. It did all the web searches correctly. It wrote a good report.

**[45:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=2711s)** It just wrote it to disk and then failed. Uh, so you need something that can-- You need to be reading your traces because you need to know these unexpected outcomes are happening.

**[45:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=2722s)** Uh, and if you click through all of these traces, uh, you will see that... How quickly can we... Yeah, you can see that the write failure happens multiple times.

**[45:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=2731s)** So there is, uh, a pattern there. Just by eyeballing it, we can see that, uh, it tries to write to disk multiple times. This is a systemic, a systemic failure in our agent that we're going to have to address.

**[45:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=2746s)** So, uh, the last one is an example of, uh, uh, confidently wrong. This is the last one I'm gonna click into. Uh, the Rivian report, uh, it includes all sorts of stuff about Rivian.

**[46:02](https://www.youtube.com/watch?v=Xfl50508LZM&t=2762s)** Uh, like it, you know, shipped sixty-two thousand to sixty-seven thousand vehicle deliveries in twenty twenty-six. Uh, did it make that up or not? I have no way of knowing because I don't have the information about Rivian, and Rivian's information isn't particularly public, so that is a suspiciously like accurate number for a company that doesn't share its financial

**[46:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=2780s)** results. So again, reading the traces, I'm gonna look at that and go, "Right, that is-- that's a situation where I should be checking carefully whether or not, uh, it is hallucinating that information, whether or not it really got that research data from somewhere that I trust."

**[46:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=2796s)** Uh, and when you find a failure, you have to ask why it failed. Uh, so the response was wrong as a symptom. Did it get bad research results? Did it try to write to disk when it shouldn't have?

**[46:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=2805s)** Did it have the right data but produce the wrong conclusion? Did it make up a stock price? Uh, each root cause points to a different fix. Uh,

**[46:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=2814s)** so the thing that you have to do with this data is categorize it. Looking at individual traces is, is very, very important. Uh, and then you produce en masse, uh, a pattern of where things are going wrong.

**[47:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=2825s)** Not just going wrong once in a while, but going wrong systematically. Uh,

**[47:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=2832s)** and like I said, you can use an LLM to do that. Uh, you can use an LLM to run through all of your traces. There are APIs to do that in [REDACTED:url]

**[47:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=2839s)** Uh, examine all of your output, annotate your traces and say, "This was bad for this reason. This was bad for that reason."

**[47:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=2846s)** Uh, and in a real dataset, you're gonna soon find patterns emerging. Uh, in the notebook, I have printed a rough and ready graph, uh, of things that went wrong.

**[47:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=2855s)** I went through my trace categories. I said, you know, things that were, uh, good and bad. Uh, I printed them out, uh, and then I got it to produce a table.

**[47:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=2864s)** So root cause frequency l- mostly looked good. Possible hallucination, reasoning gaps, unverifiable data, uh, missing recommendations. Um,

**[47:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=2875s)** the, uh... It's easy to say-- to look at this graph and say, "Okay, so possible hallucination is the most th- is the most important thing 'cause it's the one that appears most often."

**[48:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=2885s)** But in reality, you need to be more subtle than that. Uh, if it went completely off the rails and started, you know, uh, spewing the text of Moby-Dick out to the user, that is a complete failure, a very severe failure, uh, and that, uh, is more important than a possible hallucination.

**[48:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=2903s)** So you need to sort of multiply your severity times your frequency to figure out your priority when you're deciding which system to look at most commonly. Uh,

**[48:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=2915s)** and fix the expensive frequent failures first. So the expensive stuff is where it's gone completely off the rails, and like minor hallucinations you can probably get away with.

**[48:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=2925s)** Uh, I wanted to introduce the Swiss cheese model, uh, this diagram blatantly stolen from Anthropic's blog post. Uh, it's a concept borrowed from safety engineering. Uh, you have to imagine each layer of defense as a slice of switch- Swiss cheese.

**[48:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=2939s)** There is no set of evals that are going to be perfect. Uh, they're all going to have various flaws and various holes, but if you layer them, uh, the h- holes aren't going to line up.

**[49:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=2949s)** Uh, so eventually you will stop all of the possible ways that your agent can fail. Um,

**[49:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=2956s)** stacking your eval layers works like that as well. Uh, so your code eval catches a bunch of really basic stuff first. Your LLM-as-a-judge catches reasoning gaps, but misses subtle hallucinations.

**[49:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=2966s)** Your human review, uh, captures, captures things that got through the first two layers, uh, and-- but it can't scale to every trace. So no single eval method is going to capture all of these ways that it can fail, but if you use them all at the same time, uh, you're going to do a pretty good job of

**[49:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=2982s)** evaluating your agent. So let's talk about the actual evals. Let's write some real evals, uh, and starting with the simplest and, uh, simplest type of eval, which is a code eval.

**[49:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=2995s)** Uh, our agent is supposed to analyze stock tickers, so the most obvious thing to do is to test whether it mentioned the stock ticker in the output at all.

**[50:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=3004s)** Was it talking about the company that I was expecting it to talk about? Uh, that is a completely deterministic test. I don't need an LLM to do it. I can just search for that string.

**[50:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=3014s)** Uh, so that is what I have done in the notebook. Uh,

**[50:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=3020s)** and I'm just gonna walk very quickly how through that w- how that works. So first, uh, we have got our spans from the AIE cloud financial agent. Uh, this chunk here is us getting the parent spans.

**[50:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=3033s)** Uh, every single log line is a span. Uh, the ones that are at the root, uh, in that graph that I showed you, uh, they are the ones that have no parent, so that is how you detect your root spans.

**[50:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=3045s)** The, the important ones are the ones that have no parent, so that is what it's checking for, uh, there, ones that have no, no parent set. Uh, and we found thirteen top-level spans, which is correct.

**[50:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=3056s)** Uh, this is what a code eval looks like. Uh, we use the createEvaluator decorator. Uh, we give it a name. This is what it's gonna be sent to [REDACTED:username] as.

**[51:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=3066s)** This is the name of the eval. Uh, and we give it a kind, which is code, which is to s- uh, tell [REDACTED:username] that this is a simple deterministic eval, and it doesn't need to, uh, run it as an LLM.

**[51:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=3077s)** Uh, and then it's just a regular Python function. You can also write them in TypeScript if you prefer. Uh,

**[51:24](https://www.youtube.com/watch?v=Xfl50508LZM&t=3084s)** this is a very basic regex. I went looking for, uh, phrases in capital letters, uh, and then I excuted-- excluded some phrases that are not, uh, stock tickers, uh, and then just went basically looking for, uh, the, uh, stock ticker in the text of the output.

**[51:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=3101s)** Uh, and that is a very simple and very easy and extremely effective, uh, first line of defense. Did it write anything at all that mentioned the company that I was asking about?

**[51:52](https://www.youtube.com/watch?v=Xfl50508LZM&t=3112s)** So, uh, we can get the results here. Uh,

**[51:57](https://www.youtube.com/watch?v=Xfl50508LZM&t=3117s)** we can run the tra-- this is how you actually run that eval. You evaluate data-- You run evaluate_dataframe. Uh, you give it the evaluator, which is the mentionTicker function that we just passed.

**[52:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=3127s)** Uh, and you give it the DataFrame of parent spans, which are the ones that we just did. Uh, one thing you should notice here is that we are doing with suppressed tracing.

**[52:15](https://www.youtube.com/watch?v=Xfl50508LZM&t=3135s)** Uh, we are using Anthropic to do the evals. Um, so, uh, by default, [REDACTED:username] is going to pick up that Anthropic is being run. Uh, and so it would-- if you don't suppress tracing there, you will get the traces from Anthropic running the evals itself, which is very confusing.

**[52:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=3152s)** So you just tell it, when you're actually running the eval, don't capture the traces. That's why that's there.

**[52:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=3158s)** Uh, we can see that it passed eleven times out of thirteen. So, uh, the Tesla report and the Amazon report, neither of them actually mentioned, uh, the stock ticker of the company that we were expecting.

**[52:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=3171s)** Uh, so even this very, very basic, uh, deterministic, uh, code eval has found a problem with my agent. Um,

**[53:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=3184s)** uh, doo doo doo doo. [laughs] So why did it do that? Uh, we have to look at those, uh-- we have to look at the spans to find out. If you look at the spans to find out, you'll find that Tesla is the one w-- is one of the ones where it failed 'cause it was writing stuff to

**[53:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=3200s)** disk. Uh, Amazon was more interesting. Uh, it wrote the entire report about AWS and didn't mention Amazon at all. Uh, it just assumed that I meant AWS, the one part of Amazon and not all of Amazon.

**[53:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=3213s)** Uh, so, uh, that is a, a learning that we wouldn't have got if we were just, uh, testing input and output, right? That's what the explanations are for.

**[53:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=3226s)** Um, but what this proves is that, uh, code evals aren't just toy examples. So JSON parsing, length limits, forbidden phrases like, "As an AI language model, I cannot..." Uh, you can test for those deterministically.

**[53:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=3239s)** Uh, and a code eval doesn't have to be a single-- a simple string operation. Um, it can query a database to verify that your product pricing was correct. Uh, it can call an API to check a stock price.

**[54:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=3251s)** Anything where the grading always gives the same answer, you can use a deterministic code-based output, uh, code-based eval, uh, to get the answer and test things.

**[54:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=3261s)** S- so one of the good thing-- one of the things that you should be careful of when you are writing a code eval is that you should be testing what the agent produced and not the path it, it took.

**[54:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=3269s)** I mentioned this earlier. Uh, so don't get it to look for all of the steps that you think that it should have taken to be able to get to that answer.

**[54:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=3276s)** Just check whether it got the answer you were expecting. Uh, you can also be, uh, flexible in your parsing of strings. So if one of the things that you were asking for was, like, a time estimate, uh- You-- the agent might say two hours or it might say a hundred and twenty minutes or it might say a

**[54:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=3294s)** very large number of seconds, all of which an-answer to two hours. You can put your code eval to check for all three of those things as a valid output.

**[55:02](https://www.youtube.com/watch?v=Xfl50508LZM&t=3302s)** Uh, and the path the agent took matters less than where it ended up. Uh, you want the answer was right, uh, but you got the wrong-- you got there the wrong way, not to be something that your eval is looking for.

**[55:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=3317s)** So let's move on to step five, which is the built-in eval. Uh,

**[55:24](https://www.youtube.com/watch?v=Xfl50508LZM&t=3324s)** in this case, we are going to try using one of [REDACTED:username]'s built-in evals, which is the correctness evaluator. This is using, uh, LLM-as-an-eval, uh, to do things that no deterministic check could do.

**[55:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=3338s)** Uh, in this case, we're ask-- we want it to find-- tell us whether or not the output of the L-- of the agent was correct. Was it factual? Uh, so, you know, the correctness, uh, evaluator seems like the one that we should go to.

**[55:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=3353s)** Um, every LLM-as-a-judge eval has three parts. It has a judge model, which is the LLM model that does the grading. It has a prompt template, uh, also called a rubric.

**[56:02](https://www.youtube.com/watch?v=Xfl50508LZM&t=3362s)** Uh, and it has the criteria-- which is the criteria the judge applies, and it has the data, which is the examples being evaluated. Uh, [REDACTED:username] keeps those three things separate, so you can mix and match them, which is very useful.

**[56:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=3372s)** You can try, uh, the same evals with different models. You can try the same model with different evals, uh, and compare how your evals are working.

**[56:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=3382s)** Uh, so like I said, correctness checks whether a response is factually accurate, complete, and logically consistent. It is an eval that we wrote that-- a prompt that we wrote that is built in.

**[56:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=3393s)** You can inspect what it-- the prompt that we've written so that you know that it's not just a black box. Uh, and we also have things like evals for tool selection.

**[56:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=3403s)** So did the agent pick the right tool? Tool invocation, did it pass the right, uh, arguments? Uh, we have, uh, built-in evals for document relevance, refusal detection, uh, lots of things that you would want to check in a real eval, uh, that you don't have to write yourself because every eval suite needs to run these tests, so

**[57:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=3420s)** we built them in. Um, what we wanna know is, uh, was it correct? So, uh, let's set up the judge. We're going to-- like I said, we're gonna use the built-in correctness evaluator.

**[57:15](https://www.youtube.com/watch?v=Xfl50508LZM&t=3435s)** First, we need an LLM to give, give to it. We are going to pass that LLM to the correctness evaluator, which we've just pulled in. If you wanted to, you could, uh, print out the full prompt here.

**[57:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=3446s)** Uh, we're going to suppress tracing again, and then we're gonna say evaluate_dataframe just like we did before. We're gonna give it the same set of parent spans, and we're gonna give it a different evaluator, in this case, the correctness eval.

**[57:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=3457s)** Uh, and we're gonna display the first five results from that. Uh, this is a blizzard of information. Um,

**[57:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=3465s)** once you've got the information, you have to send the results to [REDACTED:username], and that is what is happening here. So you turn, uh, the results of the, uh, eval into a dataframe, and then you pass that eta-- dataframe back to [REDACTED:username] using the log span annotations dataframe.

**[58:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=3481s)** Um, the judge that we're using to do this is Sonnet. The re-- like I said earlier, you wanna use a more capable LLM, uh, to do the judging than you used to do the actual, uh, the actual agent in the first place because that agent is going to-- that LLM is going to be smarter, and it's going

**[58:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=3499s)** to catch things that the original LLM did not. Uh, if you are already running an agent in production with Opus, there is nothing better than Opus that you can use to be your, your evaluator.

**[58:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=3509s)** Uh, but if you are running an agent in production with Opus, you probably don't care.

**[58:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=3513s)** Um, the other thing that we have to do is we, uh, rename our input and output, uh,

**[58:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=3522s)** so that, uh, the, um, agent understands. I'll show you that in a second. Um,

**[58:52](https://www.youtube.com/watch?v=Xfl50508LZM&t=3532s)** so yes. My speaker notes and what I'm actually doing on the thing, I'm ac-- I'm going so much faster in the notebook than I am on my speaker notes, so I apologize.

**[59:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=3541s)** Um, do, do, do, do. So let's actually run that result, uh,

**[59:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=3558s)** and look at it in [REDACTED:url] Uh, you can see that

**[59:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=3567s)** I have a correctness annotation next to every single eval now. Uh, and there's a problem, which is if I look at the correctness, uh, overall, I'll see that every single one of them was zero.

**[59:39](https://www.youtube.com/watch?v=Xfl50508LZM&t=3579s)** Uh, all of your evals are incorrect. Why are your evals incorrect? We have to figure out why that is the case. We need to click in, and we need to look at the explanations.

**[59:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=3588s)** So let's look at our annotations. Let's look for correctness, and let's actually just read the annotation, uh, which is that, uh, the output presents highly specific financial figures for Q1 financial year twenty twenty-six.

**[1:00:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=3601s)** Uh, but the problem that it keeps having is that it thinks it's twenty twenty-five because it is a model trained in twenty twenty-five, and it doesn't know what date it is, and it doesn't have up-to-date information.

**[1:00:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=3611s)** Our correctness eval is, in this case, complete garbage because it is trying to u-- it is trying to base it on its knowledge of Q-- of Q3 twenty twenty-five or whenever it was that Anthropic trained Sonnet, uh, and it doesn't know anything about the twenty twenty-six lookahead stuff.

**[1:00:25](https://www.youtube.com/watch?v=Xfl50508LZM&t=3625s)** So our correctness eval in this case is complete use-- completely useless. Uh,

**[1:00:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=3632s)** that is itself a learning, right? If you were asking it more general knowledge questions that could be judged from, uh, an entire trawl of the internet, uh, it would have done much better.

**[1:00:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=3642s)** But in this case, we're asking it for very, very up-to-date, very future-looking stuff, uh, and our built-in model, uh, our built-in eval can't do it. Uh, so it tells us that we need a different eval.

**[1:00:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=3653s)** What we need is a faithfulness eval. Uh, the faithfulness eval is, uh,

**[1:01:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=3660s)** basically if you're familiar with RAG applications, uh, it's going to check whether or not the output of the agent was based on the information that we gave it. So conveniently, uh, suspiciously conveniently, I split up our agent earlier, uh, into two steps, one of which does the research and one of which does the output.

**[1:01:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=3678s)** That means we can take the step where it did the research, take that output, and give it to our, uh, faithfulness evaluator and say, "Based on this research, did it correctly, uh, judge-- did it correctly write a report?

**[1:01:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=3692s)** Did it write a report that is based on this research and only this research? Did it stick to the source material?" Uh,

**[1:01:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=3700s)** so let's see what that looks like. Uh, we get the same set of child spans, exactly the same set, uh, and we, uh, have to do the input massaging that I mentioned.

**[1:01:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=3713s)** Uh, we have to take the inputs and turn them into the inputs that the faithfulness evaluator's expecting. Uh, and we have to produce a context column, uh, which is the output of the, uh, first turn of the agent and only the first turn of the agent.

**[1:02:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=3729s)** So that's what that code there is doing. Uh,

**[1:02:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=3733s)** so that gives us input, output, and context, which are the three columns that our faithfulness eval is expecting to run on. Uh,

**[1:02:25](https://www.youtube.com/watch?v=Xfl50508LZM&t=3745s)** so let's actually run it and see what happens. We added the context. We can run the context. Uh, we suppress tracing again.

**[1:02:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=3754s)** We c- take our parent spans, we run them through the faithfulness eval, and we've-- we give it a data frame this time, which is the spans with that context column added.

**[1:02:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=3762s)** Uh, and we get our evaluation of thirteen out of thirteen. Uh, and we get that thirteen of the-- all thirteen of the thirteen were faithful. Uh, so correctness gave us zero out of thirteen passes, but faithfulness gave us, uh, uh, one hundred percent.

**[1:02:57](https://www.youtube.com/watch?v=Xfl50508LZM&t=3777s)** Uh, so we've managed to, you know, one-shot our, uh, faithfulness. Um,

**[1:03:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=3784s)** two built-in evals, two very different signals. That's a really important lesson. Um,

**[1:03:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=3789s)** choosing the right eval men- can matter more, uh, than tuning your eval. One of-- Some of your evals are going to be completely useless. Some of the built-in evals are going to be exactly what you need, uh, and that is the lesson there.

**[1:03:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=3802s)** Um, here's what you see in [REDACTED:username] for that stuff. Uh, you can see our, uh, faithfulness eval got one hundred percent correct. Um, you can sort by score if you want to, to find your best-performing or your worst-performing.

**[1:03:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=3817s)** Uh, in this case, that's only going to-- that's not going to do anything because we just have a one versus zero score. Um,

**[1:03:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=3824s)** but you can filter. So you can, uh, filter to show only failures. So in this case, I'm going to, uh, look for my,

**[1:03:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=3835s)** uh, actionability ones. Uh, no, actually, I'm gonna use my correctness ones. Correctness.

**[1:04:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=3847s)** Incorrect. I'm sure you're all being delighted by me watching it. So this allows us to filter down, uh, to only the ones where we, uh, got a correctness of zero.

**[1:04:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=3860s)** Um, and you can click into any of those failing traces to see the full execution, exactly what went wrong. So, uh, when there's only thirteen of them, that's not super useful.

**[1:04:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=3868s)** If you had a thousand of them, that would be really useful because you'd be able to find only the ones that are failing and focus on them.

**[1:04:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=3875s)** Uh, but built-in s- evals are only your starting point. They give you an immediate sample, uh, an immediate signal without any prompt engineering. Uh, when you get, uh, into the real meat of evaluation is when you do custom code evals.

**[1:04:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=3887s)** Sorry, custom LLM-as-a-judge evals. Um, I mentioned earlier that one of the things that we want our agent to do is pr- provide actionable results. We want it to tell us whether or not we should buy this thing.

**[1:04:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=3899s)** There's no built-in eval in [REDACTED:username], which is, is this an actionable financial report? We are going to have to write that ourselves. Which brings us to step six, which is writing a custom eval rubric.

**[1:05:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=3909s)** Uh, it is worth talking about how to put together a good eval rubric before we actually do it. Uh, every good eval prompt I've seen has, uh, five, five different parts, five important parts.

**[1:05:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=3922s)** Uh, and I'm gonna go through them-- go through each of them. First one is defining the judge's role. Uh, you have to give the judge domain context, tell it what kind of output it's ex- it's evaluating, and what that output is supposed to accomplish.

**[1:05:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=3936s)** Uh, this is an example of, uh, doing that. The you are an expert financial analyst evaluator is something that everybody does. Uh, tests show it doesn't make that much difference, but it does make some difference, so you may as well throw it in there.

**[1:05:49](https://www.youtube.com/watch?v=Xfl50508LZM&t=3949s)** Um, what really makes a difference is the instructions and the, uh, rest of, uh,

**[1:05:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=3956s)** of the, uh, prompt. So part two is your criteria, and this is where you should be as expli- explicit as you can possibly be. Uh, this is where a lot of people underinvest.

**[1:06:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=3966s)** So like I said, don't say a good response because that is an aspiration. A good response doesn't have any context about whether it-- what defines good and what defines bad.

**[1:06:15](https://www.youtube.com/watch?v=Xfl50508LZM&t=3975s)** A good response is helpful and accurate. Sounds like you're doing better there, but helpful is also completely vague and so is accurate. Nobody knows what that means. Uh, so instead, list exactly what makes a report actionable, uh, and list exactly what makes it not actionable.

**[1:06:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=3992s)** Uh, what makes these criteria specific enough to actually work? Uh, they are specific and observable. Contain specific recommendations. That is something that the judge can check for. Includes forward-looking analysis, not just historical data.

**[1:06:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=4004s)** That is a clear distinction. Uh, and on the not actionable side, only summarizes publicly available data without interpretation. That describes a particular failure mode that we've already seen when we were looking at our traces.

**[1:06:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=4016s)** We saw it, you know, just giving a general Apple is good, kind of, I guess, uh, response, which is not what we wanted.

**[1:07:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=4023s)** Uh, and each criterion maps to something we actually observed in our traces earlier. That's what I'm trying to get to here. You shouldn't just be writing rules, uh, on the basis of what you think would be a good idea.

**[1:07:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=4033s)** You should be writing rules based on the actual traces you've seen and the actual failures that you've observed.

**[1:07:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=4041s)** Part three of a good rubric is you should present the data clearly. Um, we use begin data and end data in our [REDACTED:username] built-in evals. Uh, if you're using Claude, Claude really loves XML, so you can use XML tags to begin and end, and it's very good at, uh, judging the start and end of things.

**[1:07:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=4056s)** Uh, but what you're doing with them is you are labeling each data-- piece of data clearly so that it can tell the difference between what these pieces of data are.

**[1:07:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=4064s)** So, uh, user query, financial report, clear boundaries, uh, reduce the chance that the judge is going to confuse, uh, the query with the report or vice versa.

**[1:07:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=4074s)** Part four is adding labeled examples, and this is the part that most people skip, and it is by far the most useful thing that you can add. Uh,

**[1:08:02](https://www.youtube.com/watch?v=Xfl50508LZM&t=4082s)** uh, if you take one thing away from this whole section on custom rubrics, it is that you should be adding examples because LLMs are really good at looking at an example, figuring out what the pattern is from that example, and then doing-- and following that example, and they are much better at that than they are at getting

**[1:08:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=4098s)** a list of instructions that just say, "This is what you should do." They are m- really, really good at l- looking at the example and following it. Uh,

**[1:08:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=4106s)** and this is what an actionable example looks like. Uh,

**[1:08:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=4111s)** it has everything. So it has, uh, specific data. It has, uh, identifying a concrete risk with a number to back it up. It has specific recommendations, accumulate below a certain price.

**[1:08:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=4121s)** That is what actionable looks like. This is what not actionable looks like. Uh, it's not wrong. Nvidia is indeed a major player in the semiconductor industry. Uh, it's just not telling us whether or not we should buy the stock.

**[1:08:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=4133s)** Uh, so that is just a description, it's not a demonstration.

**[1:08:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=4139s)** Uh, and the fifth thing that you should do is you should constrain the output. Uh, we wanna say, "Is this r- financial report actionable or not actionable?" Output one word is a thing that your rubric should nearly always have.

**[1:09:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=4150s)** Just tell me whether it's actionable or not actionable. Do not give me a long explanation. Do not give me a JSON block. Do not give me, you know, a markdown diagram.

**[1:09:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=4158s)** Uh, binary is really clear, and if you genuinely need more in, no- more nuance, uh, you can give it three categories. You can say like it was incorrect, it was partially correct, or it was completely correct.

**[1:09:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=4169s)** Uh, a thing that a lot of people want to do because it seems like a good idea is a rating. They're like, "Give me a percentage," or, "Give me a score from one to ten."

**[1:09:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=4178s)** Uh, these do not work very well. What is the difference between a six and a seven? Can you define exactly when you are judging something from one to ten, what is the difference between a six and a seven?

**[1:09:49](https://www.youtube.com/watch?v=Xfl50508LZM&t=4189s)** Unless you put that into the rubric, uh, the agent can't do that either, so it's just going to introduce noise into your ratings. So yes or no, and if you really need to, a maybe, uh, but no more detailed than that.

**[1:10:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=4203s)** Um, another practical tip is when you're writing an eval is to, uh, get it to, uh, think out loud about what it is doing. Chain of thought for judges, uh, demonstrably improves how the judges work.

**[1:10:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=4217s)** Uh, so you tell it to explain its thinking first before it outputs that label, uh, and that is going to-- that is, you know, measurably, demonstrably going to improve the quality of the output that you get, uh, because it's going to do a bunch of, uh, token generation before it decides whether or not the thing is good.

**[1:10:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=4235s)** Uh, so if you are coding along, now is the time for you to see if you can write a better eval than I can. Uh,

**[1:10:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=4243s)** this is what a custom LLM-as-a-judge looks like. It is just a really big prompt. This has all of the things that I just mentioned. So, uh, you are an expert financial analyst.

**[1:10:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=4255s)** Uh, list of things that make it actionable, things that make it not actionable. An example,

**[1:11:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=4261s)** uh, a begin data and an end data block where I put in the input and the output. Uh, and based on the criteria above, is this financial report actionable or not actionable?

**[1:11:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=4269s)** Uh, you are probably not going to be able to write a bet-- like off the top of your head, going to be able to write a better prompt than this because I had a lot of goes at it.

**[1:11:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=4279s)** Uh, but it's fun to try, so feel free to, uh, plug in your, your examples of what, uh, an actionable report should look like now, uh, and then we're gonna write it down.

**[1:11:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=4292s)** Uh, to actually use this, once we've written our prompt, uh, we are going to use a helper called the classification ex- ev- evaluator. This, uh, creates an LLM-as-a-judge for [REDACTED:username], uh, and we only have to give it four things.

**[1:11:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=4308s)** We have to give it a name, actionability, which is the label it's going to show up with in [REDACTED:url] Uh, we have to give it that prompt template, which is the thing that I just showed you above.

**[1:11:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=4316s)** We give it an LLM because it has to do the judging somehow. And then we give it choices, uh, which are labels with scores. So it's either actionable, which we're saying is a one point o-- or it's not actionable, which we're saying is zero.

**[1:12:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=4329s)** Once again, we suppress tracing. Yeah?

**[1:12:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=4330s)** Okay. So, so what about the chain of thoughts, uh, thing? Uh, w- why not saying of your first write your reasoning and then, and then just put-

**[1:12:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=4337s)** That's true. I left that out. I told you you should, and then I didn't. Well spotted. [chuckles] Somebody's actually paying attention. This is amazing. Uh,

**[1:12:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=4346s)** uh, 'cause it's really warm in here, and it's like four thirty. Uh,

**[1:12:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=4352s)** so let's look at the scores and see, uh, what stuff came in as an actionable and what did not. Uh, this is a capability eval. I was talking about regression evals versus capability evals.

**[1:12:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=4362s)** This is a perfect capability eval because it's not doing very well. Uh, in, uh, six, I think, of the cases, uh, it came up with actionable stuff, and in the rest of the cases, it came up with not actionable stuff.

**[1:12:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=4376s)** Uh, that means it has a hill to climb. That means that we can, uh, tell the agent to get better, um,

**[1:13:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=4383s)** uh, and it's actually going to have some headroom to get better. Um-

**[1:13:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=4392s)** So we log the annotations back to [REDACTED:username], uh, and now we can look at [REDACTED:username] and you can see the actionability scores inside of [REDACTED:url] We can do the same filtering that we did before.

**[1:13:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=4403s)** Uh, actionability. I did not think about when I was doing this whether or not I was gonna be typing with one hand. I would've chosen shorter labels.

**[1:13:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=4415s)** Right. So that's actionable or we can say not actionable,

**[1:13:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=4420s)** and we can get the ones where it failed. Uh, and we can-- like we did with the other ones, we can click through, uh, to our annotations, look for actionability, and get an explanation.

**[1:13:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=4430s)** So we can say the financial report as described lacks a concrete buy/sell/hold recommendation. Uh, Haiku is messing up here. This is what-- this is why we picked Haiku, 'cause it was going to mess up.

**[1:13:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=4439s)** Uh, and, uh, you can filter and sort by anything. So you can filter by latency, you can filter by number of tokens, you can filter by cost. You don't just have to f- you don't have to filter by just your labels.

**[1:14:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=4452s)** So, uh, one of the ways that you can use that is, for instance, if you have an agent, uh, that is getting the right answer, but very expensively, right?

**[1:14:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=4459s)** It's doing a hundred web searches and eventually getting your answer, uh, that is not good in production, and you can go and look for those, uh, expensive calls, those expensive operations, and tweak your prompt such that it does things in a cheaper way.

**[1:14:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=4473s)** So you don't have to just... Uh, [REDACTED:username] is giving you a bunch of things, uh, to search for that are not just, uh, the stuff that you put in.

**[1:14:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=4480s)** It's giving you a bunch of extra information. Uh,

**[1:14:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=4486s)** like I said, uh, this one, uh, it said that it was not, it la-lacked a concrete buy sell, buy/sell/hold. Uh, if we filter through to other ones, we can get other actionability explanations.

**[1:14:58](https://www.youtube.com/watch?v=Xfl50508LZM&t=4498s)** Uh, the report was-- presents strong financial data and forward-looking analysis, uh, and provides context, uh, but the l- the absence of an explicit recommendation or actionable investment directive places it in the ac- in the not actionable category.

**[1:15:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=4513s)** Great. That is what we wanted this thing to do.

**[1:15:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=4516s)** So, uh, you should be treating your evals like code. Uh, your evals-- The wording of that prompt that we just put together of how exactly to measure whether or not, uh, your agent was doing a good job, uh, is going to drastically change word by word inside of that prompt because LLMs are so non-deterministic.

**[1:15:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=4538s)** So you should be versioning your prompts. You should be storing them. You should make sure that you know, like five versions ago, what did this prompt do if things go radically off the rails.

**[1:15:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=4547s)** Uh, and you should test them on examples where you know the right answers. So if the judge disagrees with your human labels on forty percent of examples, uh, that means your-- the prompt you've written is not very good.

**[1:16:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=4560s)** Uh, you can iterate on rubrics, uh, without touching code. Uh, an eval that you haven't validated is just a fancy way of being wrong at scale. Um, one other thing that I wanna flag, uh, in writing custom evals is in custom LLM-as-a-judge is the god evaluator.

**[1:16:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=4578s)** It is very, uh, it is very tempting to write a single LLM evaluation that tries to test for everything. So it's gonna test for accuracy, tone, completeness, policy compliance, formatting.

**[1:16:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=4589s)** Uh, and don't do that because it is a nightmare to calibrate. Uh, if it fails, you don't know why it has failed. You'd have to get it to output an extra word saying, "This is the-- one of the five things I was testing."

**[1:16:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=4600s)** Uh, instead, uh, split your evaluator into one thing per dimension. Uh, so test for accuracy, test for completeness, test for tone, uh, but test for all of those with a separate LLM eval.

**[1:16:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=4615s)** Um, and, uh, I wanna talk about guardrails versus North Star metrics. Uh, some evals are guardrails, like they're ship blockers. Like, uh, if, uh, the agent hallucinates a stock price, that's probably a hard fail for this one, right?

**[1:17:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=4630s)** We don't want it to, to say buy when it should've said sell. Uh, but if we say that you should always recommend complementary investments, that is a nice to have, not a deal breaker.

**[1:17:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=4640s)** Uh, so you need to know which of your evals is which, which ones should be ship blockers, and which ones are just informative.

**[1:17:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=4647s)** Uh, meta-evaluation is the thing that we've been dancing around so far. Uh, how do you know that this custom rubric that you've written is actually working? How do you know that, uh, these, this thing where-- this, this code that you wrote that is now saying whether stuff is actionable or not actionable is trustworthy?

**[1:17:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=4667s)** Uh, the way to think about it is, uh, your judge is a classifier. It is an, an ML classifier. That is the mental model. Uh, so it takes an input and it makes a prediction.

**[1:17:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=4679s)** Um, and just like any classifier, you can measure its performance by, uh, comparing its predictions against ground truth. Uh, so in this case, your own human judgment you can use to, uh, check the LLM's work.

**[1:18:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=4693s)** Uh, the problem with ha- human judgment is that it involves a lot of human effort. Uh, you have to actually look at the results of your evals and compare them manually saying, "Do I agree with it in this particular instance?"

**[1:18:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=4707s)** Uh, if I go into a span in [REDACTED:username], uh, I can add an annotation. Uh,

**[1:18:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=4718s)** so in here, I could create a new annotation, which is like, "Does the human trust this?" And say yes or no. Uh, and I can do this programmatically or I can do this in the UI.

**[1:18:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=4728s)** Uh, and I can put in a whole list of human evaluations of my evaluations, whether or not I think these things are actionable. And then I can do a comparison of the LLM-as-a-judge to my human annotations.

**[1:19:02](https://www.youtube.com/watch?v=Xfl50508LZM&t=4742s)** Uh, I'm not gonna go into the detail of how that is done 'cause it is boring. But, um,

**[1:19:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=4750s)** what we're doing here is we are building a golden dataset. Uh, golden datasets are incredibly helpful. I mentioned them right at the beginning. Uh, they are a way of measuring whether or not your evaluator is doing a good job.

**[1:19:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=4761s)** Uh, and the way that you do this is the same thing that the LLM, LLM did. You should give yourself real concrete criteria for deciding whether or not, uh, this thing is a success or not a success.

**[1:19:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=4773s)** So don't just go in as a human and be, "Yes, it worked," or, "No, it didn't work," uh, because that is-- you're going to have the same problem the LLM is having.

**[1:19:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=4782s)** You're going to be arbitrary. Uh, you should be essentially reading the same prompt that you've given the LLM and deciding whether or not you believe, uh, according to these rules that you've given yourself, whether or not this thing is or is not actionable.

**[1:19:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=4796s)** So give yourself examples, eliminate ambiguity, uh, and, uh, eliminate the chance to get lazy.

**[1:20:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=4804s)** Um, as you do this, you should build-- you should, uh, keep your tasks unambiguous. Um,

**[1:20:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=4812s)** if your agent scores zero percent consistently, that's almost always a broken task. That always means that, you know, your agent is failing to do anything, uh, so it's not a good eval.

**[1:20:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=4821s)** Uh, if you... This can happen if you've made your eval task something only a human could do, and your LLM-- you've made it something that your agent couldn't possibly manage.

**[1:20:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=4832s)** Uh, so for each-- The way to avoid that is for each task, create a reference solution. Decide in advance what it was that you wanted an LLM to have output in this situation, and then you'll be able to judge whether or not the LLM is getting anywhere close to that.

**[1:20:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=4846s)** Uh, you can also test in both directions. You can test, uh, cases where the behavior should occur and cases where it shouldn't. Uh, and you should only test, uh...

**[1:20:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=4854s)** For instance, if you, if you had a test that was, "Does it search the web?" That is absolutely a thing that you'd want a financial agent to do. Uh,

**[1:21:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=4863s)** you could accidentally create an agent that always... that cheats the eval. You could create an agent that always searches the web, whether or not it needs to. So you need to make sure that you have test cases in your eval set that are, this is a case where it doesn't need to search the web, uh, and did

**[1:21:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=4877s)** it not search the web when that happened?

**[1:21:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=4880s)** And your golden set is not just test data. It is the encoded judgment of the people who know your domain the best. Uh, so it's going to grow as you find more test cases.

**[1:21:30](https://www.youtube.com/watch?v=Xfl50508LZM&t=4890s)** Uh, and today's production failure are going to become tomorrow's test case. Uh,

**[1:21:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=4896s)** if you're doing this for real, the other thing you should do is you should split your golden dataset. Uh, it is possible to create an eval that is overfit to your golden dataset.

**[1:21:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=4907s)** It passes your golden dataset, but it hasn't properly generalized. It's just accumulated a bunch of examples of exactly your golden dataset, and so it passes them. So you should split your golden dataset, uh, you know, seventy-five, twenty-five into the ones that you are training it on and the ones that you tested against.

**[1:22:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=4923s)** So every time you make a change to your prompt, uh, you can then run against the twenty-five that it's never seen before, uh, and you can see whether or not it actually does, uh, a good job.

**[1:22:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=4937s)** So, uh, let's run our actionability judge, um,

**[1:22:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=4948s)** uh, on the exact same examples that we did before. Um, I've used a span query to do the filtering, just like we can do in the UI. Um,

**[1:22:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=4958s)** and I've got, uh, only the failing ones. Uh,

**[1:22:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=4964s)** sorry. No, I've got the human actionable ones. Uh, so and I've done this line here where I've ta-taken the complicated attributes.input.value and turned it into input and attributes.output.value and turned it into output 'cause that is what our eval is expecting.

**[1:23:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=4980s)** Um, so now let's see whether our agents disagree or agree, uh, with the annotations that I put in, uh, about human actionable stuff. Uh,

**[1:23:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=4993s)** what we get here is, uh, two out of six times, uh, my human actionable label and my actionable label, uh, have disagreed. Uh, I will confess that what I didn't do is actually come up with, uh, human actionable labels.

**[1:23:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=5014s)** I just assigned human actionable versus not actionable kind of at random so that I would have some real data to point out, because I only have six, six answers here, uh, six places where it failed.

**[1:23:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=5024s)** Uh, and so, uh, it's really not enough to do a real set. A real set would be twenty, fifty, a hundred, two hundred. Uh, so to have actual data to look at, uh, I just, uh, put stuff in at random.

**[1:24:02](https://www.youtube.com/watch?v=Xfl50508LZM&t=5042s)** Um, uh, but what this gives us is, you know, if I had done it for real, what this would give me is, uh, a sense of whether or not, uh, my judge, my human judgment is matching up to the judgment of the LLM.

**[1:24:15](https://www.youtube.com/watch?v=Xfl50508LZM&t=5055s)** This is, uh, the... This is my golden dataset testing against, uh, the LLM as a judge and figuring out where they disagree. Um, which brings us to, uh, rubric iteration.

**[1:24:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=5071s)** Um, in the same way that we can take our agent and we can improve our agent by improving the prompt, uh, we can take our LLM as a judge, and we can, uh, improve the LLM as a judge through iteration.

**[1:24:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=5085s)** Uh, to do that, we need to think about, uh, uh, precision and recall, which are, uh, more of those opaque ML terms that the researchers snuck into our AI engineering, uh, lives.

**[1:24:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=5099s)** Um, they're not that complicated. Imagine a spam predictor. Uh, a spam predictor is going to say whether stuff, uh, is spam or isn't. Uh, and you can compare your spam predictor against whether or not things are actually spam.

**[1:25:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=5114s)** So there's four possible outcomes. It can say that it's spam, uh, and it is spam, which is a true positive. You can say that it's spam when it's not sp-not spam, which is a false positive.

**[1:25:24](https://www.youtube.com/watch?v=Xfl50508LZM&t=5124s)** Uh, you can say it's not spam, and it's not spam, a true negative. Or you can say it's not spam, and it is spam, uh, which means that you missed.

**[1:25:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=5131s)** Um, machine learning engineers have two ways of measuring this data, uh, and they conflict with each other. So you have to pick, uh... You have to decide for your use case which of these things you want to optimize for.

**[1:25:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=5145s)** So the first way is precision. Precision is out of the number of true positives out of the total number of positives. If high precision-- If you've got high precision, that means you've made the false pro- false positives number small.

**[1:25:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=5159s)** Uh, that means you're minimizing false positives. If you're in a use case where, uh, false positives are really dangerous, uh, that is what you wanna do. That's great for spam, for instance, uh, because you don't wanna send a real email to spam, and you are okay with getting a certain amount of actual spam, uh, in exchange for

**[1:26:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=5177s)** not doing that. Uh, but recall is the opposite. It is out of the real positives and the misses, what percentage, uh, were really positive? Uh, this is, uh... For this one, to make it go up, you want to minimize the number of misses.

**[1:26:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=5192s)** You want to minimize the number of false negatives. Uh, a good example of when you do this is if you were doing like, uh, health stuff. If you were doing cancer screening, uh, you would absolutely want as few misses as possible.

**[1:26:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=5204s)** You are okay with a ton of false positives, uh, when you're doing cancer screening, as long as you don't miss somebody who actually has cancer. So, uh, tho- these two, uh, measures are going to go in opposite directions if you optimize.

**[1:26:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=5216s)** So you have to pick one for your use case and decide how to optimize it. Uh, so let's look about-- look at what that looks like, uh, in practice.

**[1:27:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=5225s)** Uh, I wrote a bunch of code here that calculates all of these things, uh, and it came up with, uh, precision and recall, uh, for my judge. So, uh, the precision of this one, uh, is really good.

**[1:27:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=5238s)** When the judge says fail, is it right? Uh, one hundred percent of the time it is correct. Uh, and its recall is really bad, uh, which is of all the real fai- fails, how many does it catch?

**[1:27:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=5248s)** Uh, this is what you would expect. You would not expect to get one hundred percent on one of them. So I have made something, uh, that is really good at precision.

**[1:27:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=5256s)** It's really good at avoiding false positives. Um,

**[1:27:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=5260s)** uh, with such a small sample, these numbers are basically useless, right? You want, you know, fif- you want a golden dataset of fifty, a hundred, two hundred things, uh, and then you're going to get real numbers for precision and recall.

**[1:27:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=5275s)** This is very much a toy example. Um,

**[1:27:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=5279s)** and in most eval scenarios, you're probably going to want to prioritize recall because it is better to flag a few false positives than to miss real failures. A false positive just means you have to review something as a human, uh, that's actually fine, whereas a missed failure, uh, means that, uh, bad output reaches your users.

**[1:28:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=5296s)** But like I said, there are some use cases, uh, for instance, medical use cases, where you'd want to do the opposite.

**[1:28:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=5303s)** Um, a few known pitfalls, uh, with using LLM judges are worth keeping in mind. One is position bias. Uh, if you present two options, the judge tends to favor, depending which model it is, either always the first one or always the last one.

**[1:28:39](https://www.youtube.com/watch?v=Xfl50508LZM&t=5319s)** Uh, there's length bias. LLMs prefer longer responses over shorter responses just in general, uh, and will tend to prefer them. Uh, there's confidence bias. Your judge can get fooled by a response that sounds confident, uh, just like humans can.

**[1:28:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=5334s)** Uh, and there's self-preference bias. If you're using the same model to judge as you are to generate the output in the first place, uh, they tend to like their own output, uh, which is another one of the reasons that we use, uh, a different model as a judge, uh, than we do as the one that is running

**[1:29:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=5352s)** the agent itself. Um, you can also consider using a completely different provider. So you can use Claude to do your agent, and you can use OpenAI, uh, to do your evals, uh, and you're going to get more reliable evals than you would if you use Claude for everything.

**[1:29:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=5368s)** Um, how do you know if these biases are affecting your results? Uh, you have to track judge ef- accuracy across different categories of inputs. So if the judge always passes long responses and always fails short ones, then you know that you've got a long bias problem.

**[1:29:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=5383s)** Uh, if it passes everything from one category of query, uh, and fails everything from another, you have to dig into why. Um, and the-- your benchmark here should be human performance, not perfection, uh, which is the last thing I wanna say about meta-evaluation.

**[1:29:57](https://www.youtube.com/watch?v=Xfl50508LZM&t=5397s)** If you give two humans the task of producing your golden dataset and say, "Tell me whether or not, for instance, this report is actionable or not actionable," they're not going to agree all the time.

**[1:30:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=5407s)** In fact, they're going to disagree a surprising amount of the time. Uh, inter-rater reliability is often as low as point two or point three of the time. Uh, so two experts, the same output, the same rubric, and they will disagree.

**[1:30:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=5420s)** Uh, so if your judge... LLM judge achei- achieves higher consistency with you than that, if it achieves point four, it's doing really, really well. Uh, so the judge disagreeing with you is not necessarily a reason to throw out your eval.

**[1:30:34](https://www.youtube.com/watch?v=Xfl50508LZM&t=5434s)** It's if the judge disagrees with you more often than a human would disagree with you.

**[1:30:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=5440s)** The other thing you should do is that your failures should seem fair. This is something that Anthropic brought up when they talked about meta-evaluations. Uh, when a task fails, it should be clear what the agent got wrong and why.

**[1:30:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=5450s)** Uh, so if you look at a failing trace and think, "That answer looks fine to me," uh, the problem is probably the eval, uh, not the agent. Um, this actually happened at Anthropic.

**[1:31:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=5461s)** Claude Opus, uh, initially scored forty-two percent on a benchmark called CORE-Bench, uh, and they s-- That seemed low, and they went and looked into what it is that Core Bench is actually doing, and they found multiple problems, not with the model, but with the eval itself.

**[1:31:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=5474s)** Uh, so, uh, for instance, the eval was checking for, uh, an answer of ninety-six point one two, and Claude was giving it the answer of ninety-six point one two four nine nine one, and it was saying, "No, that's not right, 'cause that's not what I was expecting."

**[1:31:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=5487s)** Uh, after fixing the eval, Opus's score jumped to ninety-five percent. So, uh, your evals can be, uh, completely Uh, can be judging things as wrong when they are just being too strict or they are being-- they are judging something that is not what you were trying to judge.

**[1:31:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=5504s)** And the lesson here is that you should not take evals at face value. You should always be looking into the explanations of your evals. You should be looking into the output of your evals.

**[1:31:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=5514s)** You should be checking it against the data-- golden dataset, uh, to, uh, make sure that you're actually improving the agent.

**[1:32:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=5523s)** So the, uh, step seven and the last thing, I'm sure you'll all be glad to know, uh, is, uh,

**[1:32:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=5530s)** uh, datasets and experiments. This is how you go from just measuring whether things are wrong to actually improving your agent. Uh, so you've found some failures. You've read the explanations.

**[1:32:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=5541s)** You know what to improve. Um, so you change the prompt, and then what? How do you know that your fix actually worked? How do you know that you've improved your agent?

**[1:32:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=5551s)** Uh, how do you know that you didn't break something that was working before? If you just run the agent again on a couple of examples and eyeball it, that's just going back to vibes.

**[1:32:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=5558s)** You need a systematic way of testing whether or not your changes to your evals, uh, to your agent have actually improved your evals in a systematic way, and that is what, uh, experiments are for.

**[1:32:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=5571s)** So for this, we go to a completely different part of the [REDACTED:username] UI. We go to the... Whoops, there we go.

**[1:32:58](https://www.youtube.com/watch?v=Xfl50508LZM&t=5578s)** You didn't see that. Uh, we go to our experiments, uh, evaluation. To do that, uh, I'm going to-- you can go to-- To produce your dataset, uh, you go to your, uh,

**[1:33:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=5594s)** uh, to your traces, and you take, for instance, a bunch of failing traces, uh, and you click Add to Dataset. Uh, you can create a new dataset using this little plus here.

**[1:33:24](https://www.youtube.com/watch?v=Xfl50508LZM&t=5604s)** You can-- or you can add to an existing dataset, and that gives you, in this case, uh, AI agent financial failures. So you can click through to examples, and you can see I've taken the six times when our actionability trace failed.

**[1:33:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=5618s)** Uh, sorry, when our actionability eval failed, uh, and I've put them into a dataset 'cause this is what I wanna do. I don't wanna run all thirteen every time or, you know, in production, all one thousand every time.

**[1:33:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=5628s)** I want to run my ex-- my new prompt against only the times, uh, that it failed, and I wanna see if it's getting any better. Um,

**[1:34:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=5640s)** so now we improve the agent. Uh, we can look at what the eval's told us. Uh, the actionability eval said that some reports were not actionable because they summarized data.

**[1:34:08](https://www.youtube.com/watch?v=Xfl50508LZM&t=5648s)** They didn't give explicit recommendations. Uh, so we can update both prompts. The research prompt, like I said, now explicitly requires, uh, specific financial ratios. Uh, it ex-- requires recent news, current price data, uh, and the writing prompt now explicitly demands a buy he-- buy, sell, hold recommendation.

**[1:34:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=5667s)** Uh, that's happening here. Uh, if you are still coding along, well, all the power to you. Uh, and this is where you can try and do a better job than I did of improving the agent.

**[1:34:39](https://www.youtube.com/watch?v=Xfl50508LZM&t=5679s)** Uh, you can give it a better research prompt. You can get a-- give it a better write prompt. Um,

**[1:34:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=5687s)** notice how every change that I've made to the prompts here maps to a specific thing that we found wrong in the evals. I'm not just randomly changing my e-- my agent prompt.

**[1:34:57](https://www.youtube.com/watch?v=Xfl50508LZM&t=5697s)** I am changing it in s-- response to specific things that we noted in the evals. So, uh, financial ratios, news in the last six months, uh, a buy, sell, hold recommendation.

**[1:35:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=5707s)** Those were things that in the explanations from our previous LLM-as-a-judge, it said were missing, and we've said, "Okay, include those things." So, uh, we are not just getting, uh,

**[1:35:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=5719s)** a notice that we are wrong. We are getting direction from our evals on what we could do to do better, and we are feeding that directly into our agent and making the agent better that way.

**[1:35:30](https://www.youtube.com/watch?v=Xfl50508LZM&t=5730s)** Um, this is data-driven prompt engineering. This is what, uh, Arize is all about. It's about taking a bunch of stuff, uh, that, uh, LLMs tell us about what are-- what is failing and what is not failing, and turning it into real improvements to our agent.

**[1:35:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=5747s)** Um, so now let's run an actual experiment. Uh,

**[1:35:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=5754s)** to do that, you need a task for your experiment to run. Uh, in this case, it is our improved financial report. It's basically exactly the same agent again. Uh, and we've given it-- and we've taken that agent, and we've put it into a task function, uh, which just runs that agent with the input and output that we're

**[1:36:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=5770s)** expecting. Uh, we've created a new classification evaluator, uh, again, with the label actionability. Uh, we've given it, uh, the same actionability template, um,

**[1:36:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=5782s)** and the, uh, created this new evaluator, and now we are running, uh, our-- we are fetching our dataset, the-- of just the failures, uh, and we are going to, uh, run our, uh, AsyncClient, which is faster basically, uh, against that set of just the

**[1:36:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=5807s)** failures. Uh, so you can see here, uh, ta-da, uh, my appro-- my improvements to my agent have, uh, one-shotted the agent from getting, uh, five out of the thirteen responses as actionable or not actionable.

**[1:37:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=5823s)** Uh, and it is, uh, all six of my previously failing, uh, tests are now running correctly. So you can see that here. Uh, you can see the results in this graph.

**[1:37:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=5836s)** What I've done here is not how it would look in production. If you were in production, you would've got a v-- you would've made some very small change to your prompt, and you would've got some very marginal improvement across a thousand sets, and you would get this small-- you would get this graph of, uh, your agent slowly

**[1:37:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=5853s)** getting better at all of these things. I've one-shotted it here because, uh, you know, it's already been ninety minutes. We need to get out of this se-- thing sometime.

**[1:37:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=5861s)** Um- But this is the hill that you're climbing. This is, this is literally, uh, how you get from zero to one hundred percent score, is you measure inside of your experiments.

**[1:37:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=5873s)** Did my prompt change improve, improve anything? Did my experiment get a higher score or a lower score the next time? Sometimes you're gonna make a change that's gonna make your score get worse, uh, and you're going to have to undo it, go back to your previous version of your prompt, change something else.

**[1:38:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=5886s)** That's why you treat them like code. Uh,

**[1:38:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=5891s)** the key thing here is that, uh, a [REDACTED:username] experiment doesn't care what your task does, uh, at all. So in this case, the task that I gave my experiment was the f-- run the full agent again against a new set of data.

**[1:38:25](https://www.youtube.com/watch?v=Xfl50508LZM&t=5905s)** But if, uh, if our eval had told us, uh, that our tool calling was bad, I could have just run an eval that only runs the tool calling, and that would have been much cheaper and much faster than, uh, an eval that runs the entire agent.

**[1:38:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=5917s)** Uh, so you can run experiments against a chunk of what your agent is doing, a small subset of what it's doing, and improve that part, uh, without having to expensively run your whole agent every single time.

**[1:38:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=5933s)** Uh, the power of experiments is controlled comparison. Uh, so, uh, you get the same inputs, the same evaluators. The only thing that's changed is the, uh, agent's prompts, and that means that any difference in scores is attributable to your change.

**[1:39:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=5946s)** Uh, you're not wondering whether it scored higher because of your prompt change or because the web search happens to return better results this different-- this time. Uh, you've eliminated a major source of variation.

**[1:39:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=5957s)** Um, ideally, what you'd do is you'd run each of these multiple times, uh, to account for the nondeterminism of your output. Um, that is the pass@K concept that I'm going to touch on just towards the end.

**[1:39:31](https://www.youtube.com/watch?v=Xfl50508LZM&t=5971s)** Uh, but for now, a single run per example gives us a good enough signal, uh, to tell us whether things were right or wrong. Um, and this eval iterate cycle is where the real value lives in evaluation.

**[1:39:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=5984s)** Uh, you get your results, you improve your results, you improve your results, and you slowly improve your, your [REDACTED:username]. Uh, one of the things that you could do at this point is say, "Why am I, as a human, doing this at all?

**[1:39:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=5996s)** What if I got the output of the eval to-- and gave it to Claude Code and said, 'Hey, Claude Code, go back to my [REDACTED:username] and improve it somehow.'" And that is closed-loop evaluation, which we think is very exciting and is definitely going to happen as the models get better, where you've written the initial version of an

**[1:40:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=6011s)** [REDACTED:username], and then you use evals as the feedback mechanism, uh, to your coding agent, which then automatically improves your [REDACTED:username] without you needing to be involved at all. Uh, I'm not doing that here because, again, uh, we've all been sitting here, and we're very warm, so I'm not gonna, you know, stretch my welcome, uh, any further than

**[1:40:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=6029s)** I've already stretched it. Um, a good question that you probably have is: How many samples do you need? I've mentioned fifty, a hundred, two hundred, four hundred samples. Um, you don't have to just eyeball this.

**[1:40:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=6042s)** You can use math. Uh, if you are aiming for an agent that fails only five percent of the time, uh, or th-- you know, three percent of the time, uh, two hundred samples, a three percent defect rate will give you ninety-five percent confidence interval, uh,

**[1:40:58](https://www.youtube.com/watch?v=Xfl50508LZM&t=6058s)** which would be anywhere between point six and five point four percent. Um,

**[1:41:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=6065s)** three percent of failure sounds good, right? Three percent is less than five percent, uh, which is what you were trying to get to. But because of the confidence interval, your actual, uh, failure rate could be anywhere from point six to five point four percent.

**[1:41:17](https://www.youtube.com/watch?v=Xfl50508LZM&t=6077s)** Um, if you double the size of your sample to four hundred, uh, you reduce your confidence interval to one point three percent to four point seven percent, which means that you're now constantly below the five percent threshold, and you can ship.

**[1:41:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=6089s)** Uh, but to do it, you had to double the number of samples. So that means you had to double all the effort. You had to double the size of your golden dataset.

**[1:41:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=6095s)** You had to double everything. Uh, so at some point, uh, you need to make a, a cost-benefit analysis of, like, how accurate do I need this agent to be?

**[1:41:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=6104s)** How much effort am I willing to put in, uh, to get this thing to be two percent more accurate than it used to be?

**[1:41:52](https://www.youtube.com/watch?v=Xfl50508LZM&t=6112s)** Uh, from workshop scale experiments like today, twelve to twenty examples gets you directional signal. Uh, for shipping decisions, two hundred to four hundred examples is a good target. Uh, how do you make the cycle systematic?

**[1:42:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=6126s)** When you're iterating, uh, where do you invest your effort? Not every change has the same impact. Uh, there is a hierarchy. This is the impact hierarchy that I mentioned right at the beginning.

**[1:42:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=6136s)** Uh, the impact hierarchy tells you where to focus first. Data quality fixes have by far the highest impact. Uh, if your agent is searching the wrong sources, if your knowledge base has stale data, uh, no amount of prompt engineering is gonna get you there.

**[1:42:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=6149s)** Uh, so, uh, you should fix the data first. Once you've, once you're sure that the data you're giving to your agent is high quality, uh, prompting improvements are the next highest thing to do.

**[1:42:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=6161s)** Uh, few-shot examples in your prompt, explicit instructions, constraints on what the agent should and shouldn't do, those are often the highest ROI changes. Uh,

**[1:42:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=6173s)** and then model selection comes third in the impact hierarchy. Sometimes a more capable model solves problems that prompting can't, uh, but it also costs more, so you have to make a trade-off about whether or not that's worth it.

**[1:43:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=6183s)** Uh, and then, uh, hyperparameter tuning, things like temperature, top-p, that kind of thing, uh, they are right down at the bottom. They very seldom make a meaningful difference to the outcomes of your evals.

**[1:43:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=6196s)** Uh, one thing that you can consider doing is writing your evals before you build a feature. Uh, if you want your agent to always vest-- verify customer identity before processing a refund, for instance, you can write an eval that checks for that first, and that gives you a capability eval and a hill to climb.

**[1:43:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=6213s)** Uh, this is the same as test-driven development, which is to say that everyone says it's a good idea, and few people actually do it. Um,

**[1:43:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=6222s)** eval-driven development in practice, uh, is how things like Claude Code evolve. Anthropic built capability evals, uh, and then gave Claude Code a hill to climb. Um-

**[1:43:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=6234s)** When a new model dropped, they would run the suite, uh, and immediately see, uh, which of their bets had paid off. They'd immediately see which of the changes they'd put in, in advance, uh, had actually helped it, uh, do things better and which ones had not.

**[1:44:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=6247s)** Um, so who can write these ev-evals? Like I said earlier, uh, you should be getting your, uh, non-technical stakeholders involved because they are gonna have a much better idea of what good and bad are for the purposes of writing your evals.

**[1:44:23](https://www.youtube.com/watch?v=Xfl50508LZM&t=6263s)** Um, so product managers, customer success reps, uh, salespeople, they can all contribute to eval tasks and make your evals better.

**[1:44:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=6272s)** Even code eval?

**[1:44:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=6273s)** Sorry?

**[1:44:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=6273s)** Even code for something evaluation?

**[1:44:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=6275s)** Absolutely, 'cause they can tell you, you know, they can tell you a simple test would be, uh, this should be present in every single answer, and you can turn that into a code eval.

**[1:44:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=6284s)** Uh, but mostly, they're gonna be working in prompt.

**[1:44:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=6287s)** Um, the other pattern worth knowing about is the data flywheel. Uh,

**[1:44:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=6293s)** so the more, uh, expert and, uh, the more expert judgment you add, the bigger your golden dataset, uh, the better your eval suite is going to get. Uh, and each iter-each iteration compounds.

**[1:45:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=6305s)** So as your eval suite gets more comprehensive, your agents get better, your understanding of failure modes deepens. Uh, and what this does is this creates a differentiated dataset that becomes a competitive advantage.

**[1:45:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=6316s)** Nobody has your evals but you. Nobody but you has this long list of production data and production evals that say, uh, "These are all the ways the agent can fail."

**[1:45:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=6326s)** This creates a moat that other people don't have, uh, that can help you, uh, differentiate your agent against an a- another agent in the marketplace that is trying to do the same thing.

**[1:45:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=6337s)** Uh, and one last practical benefit of evals is the, uh, model adoption, uh, advantage. Like I said, new models drop all the time. If you've got a, a comprehensive set of regression evals, then, uh, you're going to be able to know, uh, within a couple of minutes whether or not this new model makes your evals-- makes your

**[1:45:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=6355s)** agent worse or better, uh, and whether or not you can ship using the new model.

**[1:46:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=6361s)** Uh, so now you'll all be relieved to know that we are nearly at the end of this workshop. Thank you all for staying through to the end. I'm very impressed with you all.

**[1:46:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=6369s)** Uh, I'm going to give you now a quick tour of the things that we didn't cover so that you know what to Google, uh, to go even further than where we went today.

**[1:46:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=6378s)** Uh, one is production monitoring. Uh, this is something that, uh, our enterprise products, uh, um, puts a lot of emphasis on that [REDACTED:username] does not. Uh, once you've shipped an agent to production, you can send a certain percentage of your traffic, uh, to an evaluation suite and be consistently evaluating all of the time whether or not your

**[1:46:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=6398s)** agent is performing well. Uh, this can show up, uh, drops in mo-model quality because sometimes those happen, uh, without a model change. Uh, it can show adversarial attacks, where people have discovered a way to make your agent fail, uh, and testing against production can guard against that.

**[1:46:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=6415s)** Uh, and it, uh, can also test, uh, agent drift, model drift. Uh, as your use case changes, as your product changes, things that used to work in your agent will stop working, uh, and continuous production evals, uh, can find those.

**[1:47:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=6432s)** Uh, you can also do cost-aware evaluation. Like I said, we used Haiku for our agent and Sonnet for our judge, uh, because those are cheap models and they go fast.

**[1:47:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=6441s)** Um, but in production, you can go further. Um, you can use different models for different types of queries. So, you know, if the query is, "What are your hours?"

**[1:47:30](https://www.youtube.com/watch?v=Xfl50508LZM&t=6450s)** uh, that doesn't need the same h-horsepower as, you know, "Analyze the comparative P/E ratios of these five semiconductor companies." So you can do tiered model selection. You can do cheap models for simple queries and expensive models in your agent, uh, for complex queries.

**[1:47:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=6466s)** Um, one of the ways you can do this is cost-normalized accuracy, which is a Google phrase that I'm dropping in here just so you can Google it. Uh, it's a way of making these trade-offs concrete.

**[1:47:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=6476s)** It is accuracy divided by cost. So an agent that's ninety-two percent accurate, uh, at two cents a query might be better than one-- uh, it might be better value than one that's ninety-five percent accurate at fifteen cents a query.

**[1:48:07](https://www.youtube.com/watch?v=Xfl50508LZM&t=6487s)** Uh, and the evals will tell you whether or not that trade-off is worth it.

**[1:48:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=6491s)** Uh, and then there's pairwise evaluation. Uh, like I said earlier, one of the things that it's tempting to do with evals is ask the agent to rate something from one to ten.

**[1:48:20](https://www.youtube.com/watch?v=Xfl50508LZM&t=6500s)** It's very bad at doing that. A thing that it's much better at doing is gi- is give it two examples and ask it to compare which one is better.

**[1:48:29](https://www.youtube.com/watch?v=Xfl50508LZM&t=6509s)** Uh, that is pairwise evaluation. You can say, "Out of these two outputs, which one did better?" Uh, and it, it does a much better job of comparing the two because it has two concrete examples to work with.

**[1:48:39](https://www.youtube.com/watch?v=Xfl50508LZM&t=6519s)** Uh, this is especially useful for A/B testing prompt versions or model upgrades. Um,

**[1:48:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=6525s)** and then there's reliability scoring. I mentioned pass@K. Um, pass@K asks whether, uh, can the agent succeed at least once in, uh, in K tries. Uh, and then there's pass^K, which is can it succeed every time in K tries.

**[1:49:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=6543s)** Uh, as the, as the value of K increases, uh, these two measures of reliability diverge dramatically. Um,

**[1:49:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=6551s)** pass@K approaches zero-- Sorry. Pass@K approaches a hundred percent and pass^K approaches zero. Um, which one you care about is going to depend on your use case.

**[1:49:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=6562s)** Uh, a coding assistant that eventually gets it right, that's great for pass@K. You can just keep trying and, and trying until it produces something that works. Uh, whereas a customer support s-assistant that gets it wrong after five try-- you know, every fifth try, uh, is a failure as far as your customers are concerned.

**[1:49:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=6578s)** So, uh, pass^K is how you would measure a customer service bot.

**[1:49:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=6583s)** Um, and then there's the frontier. There's multi-judge systems where you can, you know, your LLM-as-a-judge can use multiple judges simultaneously, uh, to get different opinions, uh, to look up facts.

**[1:49:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=6594s)** They can verify claims. Um- But that is fundamentally, uh, the end of what we've covered today. This is the loop. Uh, you instrument, you trace, you eval, you human annotate, you analyze those annotations, you improve your agent, and then you go back again.

**[1:50:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=6616s)** Uh, some final tips is, one is you should start small. Uh, you don't have to do all of this at once. Start by reading your traces. Um, fifteen minutes of reading real outputs is gonna do a lot better than, you know, hours of fiddling with your prompt if you haven't read the traces and haven't read the explanations.

**[1:50:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=6635s)** Um, write one code eval as your very first eval. Check that it's in the format that you expected. Check that the string you're expecting to be there is there, uh, and then slowly build up your eval suite from there.

**[1:50:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=6647s)** Sl- Create capability evals first, and then as you pass them, turn them into regression evals.

**[1:50:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=6654s)** Uh, evals are infrastructure. Uh, some teams create evals at the very start of development, some add them once they're at scale. Uh, but the time that you need evals is when vibe checking becomes a bottleneck to improvement.

**[1:51:08](https://www.youtube.com/watch?v=Xfl50508LZM&t=6668s)** When you find, uh, that changing one thing has broken three other things without you noticing, that is when you need evals. Uh, the first time a regression shows up before it reaches your users instead of after, uh, you will have justified the cost of building your evals.

**[1:51:24](https://www.youtube.com/watch?v=Xfl50508LZM&t=6684s)** Uh, so now is the time to go and try it for real. Uh, you already have a [REDACTED:username] Cloud account. Uh, this is the link to the [REDACTED:username] docs.

**[1:51:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=6692s)** Uh, and [REDACTED:username] itself is open source, so if you feel like contributing to [REDACTED:username]- [coughs] ... uh, that's great. Um,

**[1:51:41](https://www.youtube.com/watch?v=Xfl50508LZM&t=6701s)** and just as a final plug, I should mention that there's Arize AX. So you can do everything that you can do in [REDACTED:username] in Arize AX, but there are some things that you can do Arize A- in Arize AX that you cannot do in [REDACTED:username], and they are all enterprise-y things.

**[1:51:54](https://www.youtube.com/watch?v=Xfl50508LZM&t=6714s)** So, uh, if your company is very, very touchy about its data, then you're going to want things like SOC 2 and other compliance measures. Uh, AX can provide those for you.

**[1:52:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=6723s)** If you need things like, uh, multiple teams interacting, uh, you can do SAML and SSO. Uh, if you have a production agent that is running at billions of rows and billions of traces, uh, we have a technology called Arize DB that helps us do that.

**[1:52:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=6738s)** Uh, AX gives you session-aware agent tracing, so not just individual agent turns, but a user's entire session from the time they logged in to the time they logged out.

**[1:52:28](https://www.youtube.com/watch?v=Xfl50508LZM&t=6748s)** Uh, we have an AI assistant called Alex. Uh, we have beautiful graphical representations of what your agent is doing. Uh, we have metrics, we have dashboards, we have monitoring.

**[1:52:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=6758s)** Uh, it is a significant upgrade in terms of the things that you can do. Um, but that, uh, is basically it. Um, thank you all for staying all the way to the end.

**[1:52:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=6770s)** Uh, if you have more questions, uh, I have some time now for questions. If you would like-- If you think of them later, I am seldo.com on Bluesky, uh, and you can get these, uh, slides from that URL.

**[1:53:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=6781s)** Thank you so much for your time and attention. [audience applauding]

**[1:53:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=6792s)** Do I have any questions now, or is everybody eager to get home? Okay. [laughs]

**[1:53:18](https://www.youtube.com/watch?v=Xfl50508LZM&t=6798s)** So for those code eval... Sorry. [laughs] Hello. So for code evals and LLM evals, can those be defined on the platform itself, so it is run by the platform rather by individual scripts?

**[1:53:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=6812s)** I might, might have missed that in the beginning.

**[1:53:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=6815s)** Uh, no, that's a great question. Uh, code evals and LLM-as-a-judge evals in [REDACTED:username] are, are run on the client and relayed back to the server. Uh, in AX, they can run online on the platform itself.

**[1:53:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=6830s)** Um, is, is there any chance of using something like the Anthropic batch APIs, where it uses much cheaper version of, like, Orbot and stuff like that to parse large volumes, volumes of data?

**[1:54:03](https://www.youtube.com/watch?v=Xfl50508LZM&t=6843s)** Um, ask me again afterwards. There's a [REDACTED:gender] behind you with a question.

**[1:54:09](https://www.youtube.com/watch?v=Xfl50508LZM&t=6849s)** Hello. Oh, hello.

**[1:54:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=6851s)** Yes.

**[1:54:12](https://www.youtube.com/watch?v=Xfl50508LZM&t=6852s)** Uh, for context, I work with a construction AI company, and we look at, like, architectural checks and compliance. And one of the issues we have is we have tons of these checks we get from architects, and we try to, like, scope them out to understand what it's actually we need to build.

**[1:54:25](https://www.youtube.com/watch?v=Xfl50508LZM&t=6865s)** Right.

**[1:54:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=6866s)** And we don't have ton of label data on that. What we've been starting to do is, like, try to automatically have Claude Code scope it out and then look at consistency.

**[1:54:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=6875s)** So if we have it scoped out ten times, is it the same solution every single time? And we've been using, like, consistency as a, like a-- almost like an eval for complexity of the problem.

**[1:54:44](https://www.youtube.com/watch?v=Xfl50508LZM&t=6884s)** Uh-huh.

**[1:54:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=6885s)** We've been kind of, like, piecing more of these kinds of things together, calling them, like, meta evals, just to... Like, when you have a problem you're still trying to solve.

**[1:54:52](https://www.youtube.com/watch?v=Xfl50508LZM&t=6892s)** Can you think of anything else like that? Like, the actual problem itself, you're creating-- Like, the process of solving the problem you're creating evals for, not just the solution to the problem.

**[1:55:00](https://www.youtube.com/watch?v=Xfl50508LZM&t=6900s)** Yes, absolu-- I mean, we touched on it already with meta evaluations, right? Like, one of-- [laughs] A situation where you're using an, an LLM to judge another LLM's output immediately becomes an LLM meta evaluation.

**[1:55:13](https://www.youtube.com/watch?v=Xfl50508LZM&t=6913s)** Uh, you can absolutely use an LLM to judge which of these, you know, uh, ten possible agent configurations would've been the better one. Uh, that is what I was talking about with multi-agent configurations and multi-LLM configurations.

**[1:55:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=6926s)** Uh, you can get-- You can do a closed loop situation where an agent is coming up with five possible prompt variations and testing all of them at the same time against the eval, uh, to see which of these variations, without a human getting involved, which of these variations is going to improve.

**[1:55:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=6943s)** Does that answer your question?

**[1:55:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=6945s)** Yeah, it does.

**[1:55:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=6946s)** Okay. Uh, in the front.

**[1:55:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=6955s)** Thank you, um, for the talk. It was, uh, it was really great. Uh, I had a question on, um, on how, how much evaluation you need to write for a feature.

**[1:56:06](https://www.youtube.com/watch?v=Xfl50508LZM&t=6966s)** 'Cause, um, especially when you run against, uh, live traces, sometimes the, the evaluation can cost more than the actual feature as-

**[1:56:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=6976s)** Yeah

**[1:56:16](https://www.youtube.com/watch?v=Xfl50508LZM&t=6976s)** ... so how do you know when you wrote enough, uh, of evaluation?

**[1:56:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=6981s)** Um, that is a really good question. Um, how do you know when you have written, uh, an evaluation that is good enough is really what you're asking, right? Um, the, uh,

**[1:56:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=6995s)** the answer is mostly in, uh, the, uh, cost equations that I was showing earlier. Um, but, uh, it's partly in regression evals versus capability evals. If you have a suite of 100 regressions and one capability eval, then you're going to be spending an enormous amount of money doing regression testing, and it's probably the case that you don't

**[1:56:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=7019s)** need all 100 of those regression evals. You can throw, you know, 80% of them out and still have a representative sample of regre- regression evals. Uh, the one where you don't want to skip the...

**[1:57:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=7030s)** where you don't wanna skimp on cost is the capability eval. So you can downgrade, you can shrink, you can compress your regression evals. Uh, and your capability eval is where you probably wanna push the boat out in terms of cost.

**[1:57:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=7042s)** You're like, "Let's not care about what model we're using. Let's make this as expensive as possible," because that is where the, uh, agent is actually getting better.

**[1:57:30](https://www.youtube.com/watch?v=Xfl50508LZM&t=7050s)** Okay, thank you. And, uh, on live traces, you run both, uh, regression and, uh, capability eval or just regression?

**[1:57:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=7057s)** Um, on live traces, there's no point in writing, uh, running your capability eval 'cause it's not changing. Uh, s- yeah.

**[1:57:43](https://www.youtube.com/watch?v=Xfl50508LZM&t=7063s)** You can c- cut cost here as well?

**[1:57:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=7065s)** Yeah.

**[1:57:45](https://www.youtube.com/watch?v=Xfl50508LZM&t=7065s)** Okay. Thank you. [object clattering] [laughs]

**[1:57:52](https://www.youtube.com/watch?v=Xfl50508LZM&t=7072s)** I have no idea.

**[1:57:53](https://www.youtube.com/watch?v=Xfl50508LZM&t=7073s)** Um, yeah, just a question on, like, your, uh, actionability template, your custom eval. So, like-

**[1:57:58](https://www.youtube.com/watch?v=Xfl50508LZM&t=7078s)** Sorry, can you speak up?

**[1:57:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=7079s)** Yeah, sorry. Um, so a question on, like, the way you've defined your custom LLM-as-judge.

**[1:58:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=7084s)** Yeah.

**[1:58:04](https://www.youtube.com/watch?v=Xfl50508LZM&t=7084s)** So in your example, you kind of have basically eight separate things. So here's four actionable things, here's four non-actionables, and that's all being run as one yes or no.

**[1:58:15](https://www.youtube.com/watch?v=Xfl50508LZM&t=7095s)** Uh, there's just some advice online from other people that would say, "Oh, no, you should split that up into eight separate single checks." So, like, then you get a score between zero and eight, basically.

**[1:58:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=7107s)** Right.

**[1:58:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=7107s)** And you're running each of those single checks one time as a separate LLM-as-judge. Do you think that's the right way to go, or do you think kind of bundling them a bit more is, is fine?

**[1:58:36](https://www.youtube.com/watch?v=Xfl50508LZM&t=7116s)** Um, it's a very good question because it's a very, um... It's kind of arbitrary, right? It's like, uh,

**[1:58:48](https://www.youtube.com/watch?v=Xfl50508LZM&t=7128s)** what I was trying to measure there, like, this is where you have to get your non-technical stakeholders involved. Like, what are we trying to measure? We're trying to measure actionability.

**[1:58:55](https://www.youtube.com/watch?v=Xfl50508LZM&t=7135s)** Are we trying to measure specifically whether or not it mentioned price earnings ratios? If that is a specific thing that the stakeholder says is important and I need to see that every single time, then you should have an eval about that.

**[1:59:10](https://www.youtube.com/watch?v=Xfl50508LZM&t=7150s)** If the specific thing you're looking for is a buy, sell, hold recommendation, which is what I said I was looking for, then a P/E ratio is gonna help the agent get there, but it's not the thing I'm looking for.

**[1:59:21](https://www.youtube.com/watch?v=Xfl50508LZM&t=7161s)** Uh, so it absolutely is context dependent and it... and based on what your stakeholders say is the thing that is act- the actual definition of correct as opposed to a contributor to correct, if you see what I mean.

**[1:59:33](https://www.youtube.com/watch?v=Xfl50508LZM&t=7173s)** Usually, uh, sometimes it's unavoidable, like it's kind of an either/or, as long as it does one of these things.

**[1:59:38](https://www.youtube.com/watch?v=Xfl50508LZM&t=7178s)** Exactly.

**[1:59:39](https://www.youtube.com/watch?v=Xfl50508LZM&t=7179s)** Cheers.

**[1:59:40](https://www.youtube.com/watch?v=Xfl50508LZM&t=7180s)** Uh, there was another question back there.

**[1:59:47](https://www.youtube.com/watch?v=Xfl50508LZM&t=7187s)** Thank you for the talk. It was, uh, really good. Uh, I have two question. The first question is, um, it seems like there are a lot of, uh, determinis- deterministic factors in the whole evals pipeline.

**[1:59:59](https://www.youtube.com/watch?v=Xfl50508LZM&t=7199s)** Like for example, if we have this result, what does it mean? Like, does it mean, like, the agent prompt is bad, or does it mean the rubric we provide is bad, or does it mean, like, if there's a human annotation, maybe the human themself is not reliable.

**[2:00:11](https://www.youtube.com/watch?v=Xfl50508LZM&t=7211s)** Do you think it makes sense to go through, like, phases? Like, first you make sure this is reliable, then we go to next, uh, phase, which is to compare, I don't know, whatever.

**[2:00:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=7222s)** Yeah, absolutely. That's one of the reasons that I, I recommend, uh, building your evals iteratively. Like, start with the code eval and make sure that the code, code eval works all the time.

**[2:00:32](https://www.youtube.com/watch?v=Xfl50508LZM&t=7232s)** Then build your first LLM-as-a-judge and make sure that one is running the way that you want it to. If you introduce multiple evals at the same time, then you're going to have the same, uh, multi-prompt problem that you had before.

**[2:00:42](https://www.youtube.com/watch?v=Xfl50508LZM&t=7242s)** Like, your prompts change is gonna start changing multiple evals simultaneously, which is not what you wanna do. That's why you want one capability eval that you're trying to hill climb at a time, uh, while you've got, uh, existing trusted evals as regression evals that you're expecting not to change.

**[2:01:01](https://www.youtube.com/watch?v=Xfl50508LZM&t=7261s)** Uh, thank you. And the second question is, like, you also mentioned a lot of, uh, version, the rubric version or the agent prompt version or something. But, um, my question will be, um, for example, when we change the criteria, um, and we need...

**[2:01:15](https://www.youtube.com/watch?v=Xfl50508LZM&t=7275s)** do we need to run the, you know, the whole evals against the new rubrics again? Maybe we have like 500, um, I don't know, data in the dataset, then we do...

**[2:01:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=7287s)** do we need to run all of this again, or would they consider as also part of this dataset, like fail example, I don't know, we can use later?

**[2:01:37](https://www.youtube.com/watch?v=Xfl50508LZM&t=7297s)** Um, so, uh, that's an excellent question. Um, that is what experiments are for. Experiments give you a smaller set, uh, that you can test against, your set of failures that you can test against and say, "Am I getting better at this?"

**[2:01:50](https://www.youtube.com/watch?v=Xfl50508LZM&t=7310s)** Uh, so experiments allow you to use a small set and rapidly hill climb. Once you think you... Once you believe that you've climbed to the top of the hill or you're, you know, hitting diminishing marginal returns on your hill climb, you should then go back and run against the entire dataset to make sure that you haven't accidentally,

**[2:02:08](https://www.youtube.com/watch?v=Xfl50508LZM&t=7328s)** uh, overfit or produced a regression that runs against the entire dataset. So you don't need to run... Like, that's what experiments are for. You don't need to run against your entire corpus every single time you make a change.

**[2:02:19](https://www.youtube.com/watch?v=Xfl50508LZM&t=7339s)** Uh, but you should do it periodically when you think that you've reached a stopping point or you're about to ship.

**[2:02:26](https://www.youtube.com/watch?v=Xfl50508LZM&t=7346s)** Thank you so much.

**[2:02:27](https://www.youtube.com/watch?v=Xfl50508LZM&t=7347s)** Mm. Uh, there's one more in the back, and then I think we're out of time.

**[2:02:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=7355s)** Uh, thank you. Super informative. Um, as someone who's, like, worked in ML and, like, deep re- deep learning research in the past, I thought that the idea of doing, like, closed-loop optimization seems really exciting, and I think it's one prospect I'm excited about in particular.

**[2:02:51](https://www.youtube.com/watch?v=Xfl50508LZM&t=7371s)** But I've, I've used things like, um, DSPy in the past, and I think... I don't know it's, if it's exactly helpful, but I think, um, Andrej Karpathy's, like, autoresearch idea is also somewhat related.

**[2:03:05](https://www.youtube.com/watch?v=Xfl50508LZM&t=7385s)** Um, but I haven't found anything to be particularly amazing beyond getting me to, like, a certain threshold where it's, like, working okay, and then I take it manually and tweak it from there.

**[2:03:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=7394s)** Mm-hmm.

**[2:03:14](https://www.youtube.com/watch?v=Xfl50508LZM&t=7394s)** I don't know. Do you have any thoughts on where that space is headed, or if there's s- like, particular work that seems promising or interesting to you?

**[2:03:22](https://www.youtube.com/watch?v=Xfl50508LZM&t=7402s)** Um, come to AIE World's Fair. We are hoping to present something there where, uh, we've actually made that work. Um, but no, uh, the answer is it's very much the frontier right now.

**[2:03:35](https://www.youtube.com/watch?v=Xfl50508LZM&t=7415s)** Uh, the closed-loop, autonomous, self-improving software is something we can see on the horizon. We think as the agent, you know, you know, maybe when they release Mythos, suddenly it will automatically work.

**[2:03:46](https://www.youtube.com/watch?v=Xfl50508LZM&t=7426s)** Uh, but, um, uh, it is, it is very difficult to get to work right now, which is one of the reasons I didn't present it today, 'cause it's kind of, uh, it's kind of loose right now.

**[2:03:56](https://www.youtube.com/watch?v=Xfl50508LZM&t=7436s)** Got it. Thank you.

**[2:03:58](https://www.youtube.com/watch?v=Xfl50508LZM&t=7438s)** All right. Thank you so much for sticking around. [audience applauding] [outro music]
