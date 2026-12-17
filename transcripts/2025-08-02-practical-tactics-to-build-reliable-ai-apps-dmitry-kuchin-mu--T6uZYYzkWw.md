---
title: "Practical tactics to build reliable AI apps — Dmitry Kuchin, Multinear"
video_id: "-T6uZYYzkWw"
url: "https://www.youtube.com/watch?v=-T6uZYYzkWw"
upload_date: "2025-08-02"
date_precision: "exact"
duration: "14:55"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2227
---

# Practical tactics to build reliable AI apps — Dmitry Kuchin, Multinear

[Watch on YouTube](https://www.youtube.com/watch?v=-T6uZYYzkWw) · uploaded 2025-08-02 · 14:55 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/-T6uZYYzkWw-practical-tactics-build-reliable-ai-apps))

## Transcript

**[00:00](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=0s)** [upbeat music] Welcome, everyone.

**[00:17](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=17s)** I'm going to talk about practical tactics to build, uh, reliable AI applications and why nobody does it this way yet.

**[00:27](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=27s)** Uh, a little bit about myself or why you should trust me. Um, I allowed fifteen years as a startup co-founder and CTO. Uh, I held executive positions for the last five years at, uh, several enterprises.

**[00:41](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=41s)** Uh, but most importantly, I spent last couple of years developing a lot of GenAI projects ranging from POCs to, uh, many production-level, uh, solutions and helped some companies to get it done.

**[00:59](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=59s)** And, uh, I've learned or distilled a way to, uh, make these applications reliable.

**[01:06](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=66s)** And there are quite a lot of, uh, tracks this, uh,

**[01:12](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=72s)** uh, this conference about evals and reliability, but, uh, to my surprise, nobody was talking about the most important things, and, uh, we are going to talk about it right now.

**[01:26](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=86s)** So, uh, standard software development life cycle is, uh, very standard, uh, simple. Uh, you design your solution, you develop it, you test it, and then eventually you deploy it.

**[01:38](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=98s)** And, uh, when people start doing, uh, POC with AI,

**[01:45](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=105s)** it sounds simple, like, uh, you can very easily do some prompt and, uh, models are very capable. But then you start, uh, facing some, uh, unexpected challenges. Uh, actually, like, you can easily do a POC that works fifty percent of the time, uh, but, like, making it do the same reliable work the rest of the fifty percent

**[02:09](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=129s)** is very hard, uh, because models are non-deterministic. And, uh, it starts requiring, uh, a data science approach, uh, continuous experimentation. You need to try this prompt. You need to try that model.

**[02:23](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=143s)** You need to try this approach, et cetera, et cetera. And, uh, everything in your solution, everything that, uh, represents your solution, which is your code, your logic, uh, the prompts that you use, the, the models that you use, the, the data that you base your solution on, changing anything of that impacts your, uh, solution in unexpected ways.

**[02:49](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=169s)** Um, people very often come to this, uh, to, to try solving this with the wrong approach. They start with, uh, data science metrics. They-- like, it sounds reasonable, right?

**[03:04](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=184s)** So it requires data science approach of experimentation, and, uh, people start, uh, measuring groundedness, factuality, bias, and other, uh, metrics that don't really help you to understand, uh, is your solution, uh, working the right way.

**[03:22](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=202s)** Does it, uh, does your latest change improved, uh, your solution in the right way for your users? Uh, for example, I've been talking to an ex-colleague that are building a customer support bot at Wix.

**[03:36](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=216s)** I asked him, "How do you know that your, uh, solution is working well?" He started talking about factuality and other, uh, data science metrics. Uh, that's again, I started to dig deeper, and then we just, uh, together figure out that the most important metric for them is, uh, the rate of, uh, moving from, uh, AI support bot,

**[04:00](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=240s)** like escalation, to a human support. If, uh, your solution, uh, hasn't able to answer the user with all this factuality, like it could be super grounded, but still not provide the right answer that the user expects, and, uh, this is what you actually need to test.

**[04:20](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=260s)** Um, and my experience was to start with real-world scenarios. So basically, you need to reverse engineer your metrics, and your metrics should be very, very specific to what your end goal.

**[04:36](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=276s)** So they should come from a product experience, from business outcomes. Uh, if your solution is customer support bot, you need to figure out what your users want and, uh, how you can mimic it.

**[04:48](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=288s)** And instead of measuring something, um, average or something generic, you need to measure a very specific criterias, uh, 'cause universal evals don't really work.

**[05:03](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=303s)** How do we do it? Uh, so for example, customer support bot, which is, by the way, one of the hardest, uh, things to do evals properly. Uh, let's say I have a, a bank, and a bank has, uh, FAQ materials which contain including, like, how do you reset your password.

**[05:24](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=324s)** Um, so what I usually do when I help my, uh, like, companies that I help them to build, uh, AI solutions, we start with, uh, reverse engineering, like how do we create evals based on that.

**[05:38](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=338s)** So in this case, I use LLM, and in most cases, I use LLM to come up with, uh, right evaluations. So here I can take, say, o1-- uh, o3 now, uh, and just- Reverse engineer what should be the user question, uh, that we know to answer based on these materials, and what should be the specific criteria that,

**[06:01](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=361s)** uh, these materials, uh, provide an answer for. And some of these criteria are quite important. So for example, here it says that, uh, uh, as part of the thing you, you need to receive a mobile validation, so you receive a SMS code, and, uh, it says that if you, uh, don't have a mobile number, then you can

**[06:20](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=380s)** reach, uh, support, et cetera, et cetera. Uh, if some of that information is missing from the answer, the answer would not be correct. But you need to be very specific about what exact information you need to see in the answer, and that is wh-- information is very specific to that specific question.

**[06:40](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=400s)** So you need to build, like, lots of evals, uh, from the materials in this case, uh, that mimic specific user questions that, uh, you need to be able to answer for.

**[06:55](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=415s)** Uh, how do we do it usually? Again, I work with, uh, smart models like o3, uh, and I, uh, provided enough context. I provided which personas are we trying to represent because you can make-- ask the same question in, uh, completely different ways depending on who is the persona asking.

**[07:16](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=436s)** Uh, yet you would expect exactly the same answer, so you need to account for it.

**[07:22](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=442s)** Um, so this is, uh, an example from, uh, the open source platform that we have that, uh, just helps to get it done. So if you look it up, Multinear, I'm not trying to sell you anything.

**[07:35](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=455s)** I'm not trying to, like, vendor lock in or whatever. It's completely open source, and if needed, I can just recreate it in a couple of days now with Cursor.

**[07:44](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=464s)** Uh, the point is in the approach, not in the platform. Uh, so for example, here we see that very same question, um, how do I reset my password? You see the-- what was the input, what was the output, and, uh, that specific criteria that I measured, uh, that specific question, how do I know if the answer is

**[08:08](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=488s)** correct? And now I can just reiterate and pro-- generate, like, fifty different variations of the same question and see if I still get the right answer. The-- if the answer matches all the checklist that I have for that specific answer.

**[08:25](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=505s)** Um, how the process usually works. Um, so contrary to, like, regular approach, you build your evals not at the end of the process, but in the very beginning of the process.

**[08:37](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=517s)** So you s-- just build your first version of the POC. You define the first version of your tests, evaluations. You run them, and you see what's going on. You, you will see that, uh, in some cases it will fail.

**[08:52](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=532s)** Uh, in some cases it will succeed. What's important is to, to look at the details, not just see the average numbers. The average numbers won't tell you anything, uh, won't tell you how to improve it.

**[09:05](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=545s)** If you actually look at the details of each evaluation, you'll see exactly why it's failing. It could be failing, um, because your test is not defined correctly. It could be failing because your, uh, solution is not working as it should be.

**[09:20](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=560s)** And, like, i-in order to do it, you may need to, uh, to do a change in, in-- like, you may change a model. You may change something on-- in your logic.

**[09:29](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=569s)** You may change a prompt or the data that you use in order to, uh, answer a question in our example. And, uh, basically what you do now is experimentation.

**[09:40](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=580s)** So you, you start running your experiment. You change something. You, you need to define these tests in a way that will, uh, help you to make an educated guess on, uh, what you need to change in order to, to do it.

**[09:55](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=595s)** In some cases it will work, in some cases it won't. But even if it works, uh, let's say you change something in your prompt and it fixed this test.

**[10:05](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=605s)** In my experience, in many cases it breaks, uh, something that used to work before. Uh, like, you, you, you have constant regressions, and if you don't have these evaluations, there is no way you'll be able to catch it on time.

**[10:19](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=619s)** So this is hugely important, and what actually happens is that, again, you build your first version. You build your first version of evals. Uh, you match them. You run these evals.

**[10:30](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=630s)** You improve something. You improve your evals or maybe add more evaluations, and then you, like, uh, continuously improve it until you reach some point where you are satisfied with your evals for this specific solution for that specific point of time.

**[10:46](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=646s)** And what actually happened is that you, you, you got your baseline. You got your benchmark that, uh, now you can start optimizing, and, uh, you have the confidence that the tests should be working.

**[11:00](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=660s)** So now you can try another model. Let's say, uh, well, what-- how can I try to see if 4o mini will work the same way with 4o or not?

**[11:11](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=671s)** Uh, can I use the GraphRAG or can I try a simpler solution? Ca-- uh, should I have, uh, to use the agentic approach that ta-- like, may be better but, uh, requires more time, more, uh, inference cost, et cetera?

**[11:26](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=686s)** Or should I try to simplify the logic? Or maybe I can simplify the logic for a specific portion of the application, et cetera, et cetera. Having this benchmark, uh, allows you to do all these implementations, uh, with confidence.

**[11:41](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=701s)** But again, the, the most important part is, like, how do you reach this benchmark? And, uh, while the approach is, uh, pretty much the same, the evaluations that you need to build and how do you build your evaluations are completely different depending on the solution that you need to build.

**[11:58](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=718s)** Because, uh, the models are super capable right now, uh, so they allow you to build a huge variety of, uh, solutions. But each and every solution is quite, uh, different in terms of how do you, uh, evaluate it.

**[12:12](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=732s)** Uh, for support bot, you usually typically use LLM-as-a-judge, as I, uh, made an example. If you're building Text-to-SQL or text to graph database, then, uh, to my experience, the best way is to create a mock database that represents the, um, whatever, uh, database or databases that you need the-- your solution to work with.

**[12:35](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=755s)** They represent the same schema, and you have the mock data, so you know exactly, uh, what should expect on specific questions. Um, if you need to build some classifier for call center conversations, then your, uh, tests are like simple match whenever this is, this is the right rubric or not.

**[12:54](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=774s)** Uh, and the same appro-- uh, approach applies to guardrails. So, uh, getting back to the support... to, to the, uh, example of a customer support bot, uh, guardrails, you need to cover, uh, questions that should not be answered, or questions that should be answered in different ways, or questions that, uh, uh, the answers are not in the

**[13:14](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=794s)** material. So all of this you can put into your benchmark, just different type of benchmark, but it's pretty much the same approach.

**[13:23](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=803s)** Uh, so just to reiterate, uh, the key takeaways, you need to evaluate your apps the way your users actually use them, um, and, uh, avoid abstract metrics, uh, because these abstract metrics don't really measure anything important.

**[13:40](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=820s)** Uh, and the approach is, uh, through experimentation. So you run these evaluations frequently. You-- That allows you to have rapid progress with, uh, less regressions because testing frequently help you to, to catch these surprises.

**[13:55](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=835s)** Uh, but most importantly, what you get if you devi-- uh, define your evaluations correctly, you get your solution pretty much, uh, as kind of explainable AI because you know exactly what it does, you know exactly how it does it if you test it the right way.

**[14:13](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=853s)** Thank you very much. Uh, take a look at, uh, Multinear. Uh, that's a platform that you can use to, uh, run these evaluations. You can totally use any other platform.

**[14:25](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=865s)** The approach is quite simple. It doesn't require any specific platform. Uh, I've built Multinear just because no other platform helped me to do it this way, to, to help me with the process of evaluation, like end-to-end.

**[14:40](https://www.youtube.com/watch?v=-T6uZYYzkWw&t=880s)** Um, I'm working on a startup that does reliable AI automation right now. Um, and, uh, yeah, thank you very much. [outro jingle]
