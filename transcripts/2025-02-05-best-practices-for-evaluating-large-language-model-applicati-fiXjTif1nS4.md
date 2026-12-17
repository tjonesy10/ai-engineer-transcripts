---
title: "Best Practices for Evaluating Large Language Model Applications with llmeval: Niklas Nielsen"
video_id: "fiXjTif1nS4"
url: "https://www.youtube.com/watch?v=fiXjTif1nS4"
upload_date: "2025-02-05"
date_precision: "exact"
duration: "9:33"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1389
---

# Best Practices for Evaluating Large Language Model Applications with llmeval: Niklas Nielsen

[Watch on YouTube](https://www.youtube.com/watch?v=fiXjTif1nS4) · uploaded 2025-02-05 · 9:33 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/fiXjTif1nS4-best-practices-evaluating-large-language-model))

## Transcript

**[00:00](https://www.youtube.com/watch?v=fiXjTif1nS4&t=0s)** [upbeat music] Hi, this is Niklas.

**[00:17](https://www.youtube.com/watch?v=fiXjTif1nS4&t=17s)** I'm CTO and co-founder of Log10, and we want to talk about how you can scale reliability of L- LLM applications using, uh, a new tool that we've built. During this year, I think we all can agree that there's been, like, this kind of craze in the industry, and we've been rolling out a ton of intelligence features based

**[00:37](https://www.youtube.com/watch?v=fiXjTif1nS4&t=37s)** on GPT. And we're now kind of finding ourselves in a now what moment because without knowing what good means in a generative setting, it's really hard and risky to evolve your applications, like changing your prompts, configurations, let alone considering going from one model provider to another to more advanced use cases like self-hosting or fine-tuning.

**[01:02](https://www.youtube.com/watch?v=fiXjTif1nS4&t=62s)** We want to introduce a new tool today called llmeval that enables, uh, teams to ship reliable LLM products.

**[01:13](https://www.youtube.com/watch?v=fiXjTif1nS4&t=73s)** It, it is command line tool that you can run locally, and with these four, uh, lines of code, uh, you should be good to go. Um, the initialization creates a folder structure, um, and best practices for storing prompts and, and tests.

**[01:33](https://www.youtube.com/watch?v=fiXjTif1nS4&t=93s)** And then this is based on a super configurable system from Meta called Hydra. So you could basically extend it to your heart's desire, and the metrics that we have wired up are in Python, so they could be any logic.

**[01:50](https://www.youtube.com/watch?v=fiXjTif1nS4&t=110s)** Could be call out to all the LLMs, whatever you want. And after these evaluations have been run, you generate some reports that basically gives you, like, a brief overview of how the entire app and all the tests are looking, but still supports flexible test criteria because, like, these models are very fussy.

**[02:11](https://www.youtube.com/watch?v=fiXjTif1nS4&t=131s)** It's very hard to say with a guarantee that it's gonna be one or the other, but it's fairly safe to say that the majority cases, or say three out of five, should pass.

**[02:22](https://www.youtube.com/watch?v=fiXjTif1nS4&t=142s)** And we're gonna jump into command line and taking a look.

**[02:28](https://www.youtube.com/watch?v=fiXjTif1nS4&t=148s)** We're just gonna create a directory for today.

**[02:35](https://www.youtube.com/watch?v=fiXjTif1nS4&t=155s)** And go into this directory and create ourselves a virtual environment.

**[02:42](https://www.youtube.com/watch?v=fiXjTif1nS4&t=162s)** From here, we're gonna install llmeval and initialize the folder structure. What we should be able to see here is

**[02:58](https://www.youtube.com/watch?v=fiXjTif1nS4&t=178s)** a directory structure where we have our prompts. Let's say a simple case could be this, where we have this message template saying like, "What is A plus B?" Only return the answer without any explanation.

**[03:11](https://www.youtube.com/watch?v=fiXjTif1nS4&t=191s)** So in this case, we know that we have to prompt engineer further in order to get an exact output. 'Cause let's take a look at how the test looks like.

**[03:21](https://www.youtube.com/watch?v=fiXjTif1nS4&t=201s)** In this case, we're taking, like, the actual output from the LLM and comparing it with the expected, and this is like a strict comparison. [clears throat]

**[03:31](https://www.youtube.com/watch?v=fiXjTif1nS4&t=211s)** What we had taken the liberty to do is to strip any spaces that might be... come from, from the left, and that's because some models, in this case, Claude, tends to prepend spaces.

**[03:44](https://www.youtube.com/watch?v=fiXjTif1nS4&t=224s)** And so it's things like that that you have to watch out for. Then we have the metric, which could be any metric that you wanna surface in the report, and then the result, which is then a pass or fail.

**[03:56](https://www.youtube.com/watch?v=fiXjTif1nS4&t=236s)** And in this case, we wanna add four and five, and we expect it to be nine.

**[04:01](https://www.youtube.com/watch?v=fiXjTif1nS4&t=241s)** And I'm just gonna try to run this test here and try to re-revert some of the prompt engineering that we did earlier. So I'm gonna re-remove

**[04:12](https://www.youtube.com/watch?v=fiXjTif1nS4&t=252s)** only return the answer without any explanation. And the way you can start it is llmeval run.

**[04:24](https://www.youtube.com/watch?v=fiXjTif1nS4&t=264s)** But if you want to override anything-- If you just do llmeval run, it runs everything. But if you do like prompts=math, then it's only gonna run the math example.

**[04:34](https://www.youtube.com/watch?v=fiXjTif1nS4&t=274s)** If you do n tries one, then it's just gonna do one sample. By default, we do five samples, so, so we get, like, a better read on the stability of, of each test, but it might be too much for you.

**[04:49](https://www.youtube.com/watch?v=fiXjTif1nS4&t=289s)** But you can override anything. You can find these default settings here in the llmeval YAML. And but let's try to run this and see what happens. And so this ran across Claude, GPT-4, and, and GPT-3.5 once.

**[05:07](https://www.youtube.com/watch?v=fiXjTif1nS4&t=307s)** So we can go in and generate a report

**[05:12](https://www.youtube.com/watch?v=fiXjTif1nS4&t=312s)** and see, like, actually something failed. What was it that failed? So let's take a look at the output here. And in this case, because we've removed our prompt engineering, GPT-3.5 starts being a bit chatty and says like, "Four plus five equals nine."

**[05:27](https://www.youtube.com/watch?v=fiXjTif1nS4&t=327s)** Claude does something similar. So it kind of writes out the... writes out the equation. And now I'm gonna try to revert

**[05:36](https://www.youtube.com/watch?v=fiXjTif1nS4&t=336s)** and see... Let's, let's get this in. And we try to run one more time.

**[05:45](https://www.youtube.com/watch?v=fiXjTif1nS4&t=345s)** Great. Now, when we generate the report, it could say some tests failed, but the most recent test that ran passed. So when you do the report, it's gonna generate a summary.

**[05:55](https://www.youtube.com/watch?v=fiXjTif1nS4&t=355s)** It could generate a report per, per run, but then also say, overall, was there anything that, that failed out of these reports?

**[06:04](https://www.youtube.com/watch?v=fiXjTif1nS4&t=364s)** If you wanna go a bit more advanced, let's say you wanna use tools, y- we c- we have an example here where we are generating some Python code, and again, we had to add a number of different, um, clauses to make sure that it only outputs Python.

**[06:19](https://www.youtube.com/watch?v=fiXjTif1nS4&t=379s)** It tends to be very happy generating, um, s- surrounding explanations.

**[06:24](https://www.youtube.com/watch?v=fiXjTif1nS4&t=384s)** Uh, so in this case, we are gonna see whether or not, um, it returns an actual Python program that could be, that could be parsed. So let's try to run that.

**[06:37](https://www.youtube.com/watch?v=fiXjTif1nS4&t=397s)** If you go in and take a look at this report,

**[06:41](https://www.youtube.com/watch?v=fiXjTif1nS4&t=401s)** you can see that these tests actually end up, end up passing our tool use. And to, to round up,

**[06:48](https://www.youtube.com/watch?v=fiXjTif1nS4&t=408s)** we have model-based evaluation as well, where you can test using other models. And so in this case, say with grading, we can go in and define, like, a full set of criteria.

**[07:02](https://www.youtube.com/watch?v=fiXjTif1nS4&t=422s)** Here, we're about evaluating Mermaid diagrams, giving a score between one and five, and the reason, and that, that is also supported in llmeval. One thing about the previous approach is that it takes quite an amount, amount of work to set up these tests and gather your test cases.

**[07:21](https://www.youtube.com/watch?v=fiXjTif1nS4&t=441s)** And one really compelling answer to evaluation has been model-based evaluation, and it's, uh, it's a setting where you have, well, typically a larger model discriminate or kinda grade or be a judge over the output from another LLM.

**[07:36](https://www.youtube.com/watch?v=fiXjTif1nS4&t=456s)** And that makes it so you can get more nuanced output like pass/fail or a grade from one to five or preferences between different options and its reasoning behind it.

**[07:47](https://www.youtube.com/watch?v=fiXjTif1nS4&t=467s)** There's a number of pitfalls, unfortunately, around this approach around biases towards the output from the model itself. If you're sweeping different models, they tend to prefer their own, own output.

**[08:00](https://www.youtube.com/watch?v=fiXjTif1nS4&t=480s)** They're not very good at giving, uh, point scores, saying anything between zero and one, or larger scores between zer- zero and 100. [clears throat]

**[08:09](https://www.youtube.com/watch?v=fiXjTif1nS4&t=489s)** But there are different ways where you can start increasing the accuracy of the kind of feedback that's been generated.

**[08:17](https://www.youtube.com/watch?v=fiXjTif1nS4&t=497s)** And [clears throat] we've been working on this, where you basically start bridging between model-based and human feedback. So instead of removing the human completely from the feedback, you start taking in all feedback that might have been given prior and start modeling it and say, like, if you have all the feedback from John, then we create an Auto John that

**[08:38](https://www.youtube.com/watch?v=fiXjTif1nS4&t=518s)** will start create-- generating feedback per review, um, for any incoming completions. And so in this case here, we have two pieces of feedback that's been already given by human.

**[08:48](https://www.youtube.com/watch?v=fiXjTif1nS4&t=528s)** See here, it was all just, like, a score of five, or here, just, like, a bit more nuanced. But here, we are kind of pending feedback. And if you click this, we have AI suggested an answer to, to this.

**[09:06](https://www.youtube.com/watch?v=fiXjTif1nS4&t=546s)** And that's all I had today. Um, if you want to get started on, um, llmeval, we have our documentation at our usual documentation site. And you can find me at, uh, Niklas Crafoord at, on, uh, X, or formerly, formerly known as Twitter, or shoot me an email at, uh, [REDACTED:email_address].

**[09:25](https://www.youtube.com/watch?v=fiXjTif1nS4&t=565s)** Thank you. [outro music]
