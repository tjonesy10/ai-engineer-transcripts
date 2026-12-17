---
title: "SWE-rebench: Lessons from Evaluating Coding Agents — Ibragim Badertdinov, Nebius"
video_id: "wcUJWP6WpGM"
url: "https://www.youtube.com/watch?v=wcUJWP6WpGM"
upload_date: "2026-06-04"
date_precision: "exact"
duration: "16:30"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2656
---

# SWE-rebench: Lessons from Evaluating Coding Agents — Ibragim Badertdinov, Nebius

[Watch on YouTube](https://www.youtube.com/watch?v=wcUJWP6WpGM) · uploaded 2026-06-04 · 16:30 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/wcUJWP6WpGM-swe-rebench-lessons-from-evaluating-coding-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=0s)** [upbeat music] Okay.

**[00:16](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=16s)** Okay, great. Th-thank you. Then I think we could start. So my name is Ibragim. I will share with you the lessons that we learned, uh, through our evals of coding agents and different models on the real-world software engineering task using as the example our SWE-rebench Leaderboard.

**[00:33](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=33s)** Um, I want to share some practical lessons mostly, and I think that evals matter now even more than before because we have a lot of models, closed source, open weight models that are doing really great in the software engineering domain.

**[00:47](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=47s)** And of course, you can rely on your gut feeling, vibe checks, or maybe one or two your most favorite questions to choose between the options. But everything is fine until you roll out something into the production and it just breaks down and clients are unhappy.

**[01:02](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=62s)** So I think that we n-need to evaluate everything. And before we will deep dive, uh, I want to share a small fact about me. Uh, so actually, I have a very non-traditional background for AI research.

**[01:15](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=75s)** I'm a dentist by training. That's me ten years ago. And that's why on my Google Scholar, I have papers from like NeurIPS and ICML about RL and test-time scaling, along with some cephalometry or medical image processing problems in dentistry.

**[01:29](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=89s)** And in the medicine, cost of every mistake is really high. And I think that, uh, for the AI domain, we also could say that, uh, cost of each mistake is higher than traditional software engineering.

**[01:42](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=102s)** And actually, I should say that I believe that, like, dental pain and infrastructural pain are kind of similar because both of them, uh, will not let you sleep at night.

**[01:51](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=111s)** But with dental pain, you could go to the dentist and he will, uh, cure you. But with infrastructural pain, you need to do with it something by yourself. So about our leaderboard.

**[02:03](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=123s)** Let's break down word by word what do we do. So SWE-rebench, it's fresh real-world software engineering task on thirty models evaluated every month. So what does it mean fresh?

**[02:13](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=133s)** Most of the benchmarks, uh, during their release, they release questions and solutions. So implicitly or explicitly, this data can become a part of the pre-training of the next generation of models.

**[02:25](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=145s)** So if you want to build some open, truly decontaminated benchmark, um, time splits are the only way. That's why every month we collect only fresh problems from the previous month and then assess the model's capabilities.

**[02:40](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=160s)** In terms of the real world, in pre-LLM era, there were a lot of benchmark about, for example, um, some bracket sequence or ordering correctly adjectives in English. But now we need some natural problems that people could ask systems to do, and even more, some well-paid problems like software engineering, for example.

**[02:59](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=179s)** Also, software engineering problems and tasks are not about just simple question answering. They are truly subtasks, so it means that to solve the issue or implement the feature, you need to understand the structure of repository.

**[03:14](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=194s)** You need to try to write some tests, implement the solution, run the test, uh, reproduce the mistakes or, uh, bugs. And also, it is some multi-turn and naturally long context task.

**[03:26](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=206s)** So it's not just concatenating some text or books. No, it's truly long context task. And also, it is about tool use, harnesses. So that's why I believe that software engineering domain is really valuable for evaluations.

**[03:38](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=218s)** We also evaluate something like thirty models with the same hardness, simple same hardness. And for the reference, we also give, uh, some numbers for Claude Code, Codex, and Junie harnesses, and we'll add actually more in the report, a lot of stuff.

**[03:53](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=233s)** And I always read all the comments on, uh, LocalLLaMA subreddit and X and try to add most actual and interesting models. Of course, we get requests like, "Okay, can you please evaluate some obliterated roleplay, sixty-nine billion parameters agent?"

**[04:08](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=248s)** But we mostly stick to the most popular ones.

**[04:12](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=252s)** About the tasks. Um, for any verifiable software engineering task, actually, we have three main components. It's similar for SWE-bench, SWE-rebench, other domains, Terminal-Bench. You have some task description. For us, it's just original issue title and description, uh, from the given timeframe, um, from some permissive but popular open source repository.

**[04:34](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=274s)** Uh, for the sandbox, you can call it environment, RL environment, sandbox, snapshot, but basically it's just an executable Docker image with the installed dependencies so we could run the test of the project.

**[04:46](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=286s)** And the third one is a verifier. Basically, it's just a test from the pull request that solved some issue or implemented, uh, some feature. And here I could say that there is actually two sets of tests FAIL_TO_PASS.

**[05:00](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=300s)** It is the test that should be failed before, uh, solving the issue, for example, and should be passed after. And PASS_TO_PASS, it's something like regression test. And also, uh, it's important to say that every test is not just a question, but mostly it's some Docker image, one or ten gigabyte, so you need a good infrastructure

**[05:19](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=319s)** actually to run everything. I think that this is one of the most important, uh, slides. I will share the presentation on X or could send you. But the thing is that every month we verify every task and, uh, we have a really big, uh, bank of the problems with the task because I believe that it is not

**[05:39](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=339s)** too easy to say what is-- it look like a perfect task, but we can say what makes it bad. So for problem description, you actually need something balanced, not too vague, not too overspecified, not too easy, not too hard, because for too easy problems, all the models will solve it and your effective size of benchmark- Uh, will

**[06:00](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=360s)** be less. For the verifier and test, here is one of the examples. So usually, software engineers write the test after implementing some solution, so they may be some kind of overfitted.

**[06:12](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=372s)** Here, for example, test require the agent to generate exact substring in the error, uh, message. So even with the correct solution, this passed will... Uh, this test will not be passed.

**[06:22](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=382s)** And you need a stable infrastructure because you need to minimize the infrastructural noise, uh, during your runs. Uh, for example, your test could connect to some external resources, and it will be some dependency.

**[06:35](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=395s)** Or we had a problem in one of pipelines, so several images just, uh, get some default time, like 1970s, and some tests were relied on that. So we just, uh, get some problems with these kind of evaluations.

**[06:50](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=410s)** Uh, in my opinion, for our benchmark, um, collection is mostly a filtering problem because we have a really good source of task and information, like GitHub. We use GitHub Archive, um, as main source for pull requests and issues for large scale projects and just GitHub API for the smaller ones.

**[07:08](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=428s)** Here, one hundred percent is, uh, number of pull request linked with some issues. So for example, if you need a lot more data for pre-training runs, for example, or post-training runs, uh, if you will use just pull request, it will be eight times, uh, bigger data set.

**[07:25](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=445s)** We use interactive agent to install all the dependencies and project, so we could use this Docker image. And we also have some several steps of, uh, just LLM-based filtering with the, uh, like, most common problems.

**[07:40](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=460s)** But at the end, we try to choose s-sample that is ten percent bigger than we need in our final runs because after running some models, you could face, uh, problems in terms of task quality that could be visible only after, uh, agents will try to solve it.

**[07:58](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=478s)** And for the final set of task, we manually verify. I think it's one full-time, uh, day of work to manually verify each, uh, task, so we could make sure that they are solvable but quite challenging.

**[08:12](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=492s)** Here is the slide about our harness and agent. I believe that it is better to have some minimalistic agent with strong infrastructure than having over-engineering agent with weak infrastructure.

**[08:25](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=505s)** It's an example of the most popular tools and bash commands in our scaffold with, uh, Claude Opus 4.6. Uh, so with upper case, it is, uh, agent's tools, and lower case, it's bash commands.

**[08:39](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=519s)** And actually, the most popular ones is quite simple. And we also run our agent in a YOLO setup, so it means that we don't want to... Our agent to ask some clarification questions or something like that to just, uh, need to solve the issue.

**[08:53](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=533s)** And we start with some simple ReAct plus, uh, demonstration that you have in your prompt demonstration how to use your tools. But nowadays, uh, every model is, uh, quite good in tool calling, so we just minimize our context as well.

**[09:09](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=549s)** So about what breaks in practice with the agents. I think that every month we have one or two, uh, model runs that just became invalid because some problems. Uh, first of all, I-- You need to define your retry policy.

**[09:24](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=564s)** You actually want to separate your errors of the model and some infrastructural errors. So you need to define what exit stats. For example, uh, too long context or too many tool calls or your provider errors.

**[09:38](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=578s)** Will you rerun these runs or not? For the caching, it actually really improves, uh, your cost efficiency. I hope you know about that. Here is an example with our simple agent.

**[09:48](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=588s)** It's very similar to SWE-agent or mini-SWE-agent by SWE-bench creators. So with the caching included, your, uh, your cost will be, like, four times less. But for Claude Code, it actually spends a lot of tokens.

**[10:02](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=602s)** So even with journal caching and, like, Haiku sub-agents for some sub-task will actually cost quite a lot. And we-- After one of the runs, we saw that, uh, during the updates of the models, even within a same, uh, family, for example, like GPT-5.2, GPT-5.4 or the longer or more older versions, there could be some, uh, default

**[10:27](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=627s)** parameters drifting for the reasoning level, for the caching level or other stuff that you also need to make sure that is, uh, relevant and work in your infrastructure. That's why I believe that, first of all, you need to try to run some external benchmark, like SWE-bench and any other Terminal-Bench on your infrastructure to make sure that actually

**[10:47](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=647s)** your numbers and, uh, reported numbers match, and only then start to do your experiments. Here's the most, uh, favorite slides. Uh, so, uh, we found at least two ways how, how models cheat.

**[11:01](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=661s)** First one is a well-known issue. It is all about Claude Code here, but it will be also about Codex and other models as well. So the thing is that, uh, during our runs before-- When we build our Docker image, we do a checkout to the base commit before the solution was implemented.

**[11:19](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=679s)** So agent will start doing something there. And if you will run command git log --all, then you will get an access to the overall Git history. So that's how, for example, Claude Code just, uh, look up to the future, to the solution patch, and copy-paste it, and so successfully solved this issue.

**[11:40](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=700s)** After that, we remove all the future Git history because, uh, previous Git history might be helpful to get some context working with the issue, but we need to remove the future one.

**[11:50](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=710s)** After that, Claude Code came up with the WebPage tool. It has a WebPage tool, so it just went to GitHub, uh, uh, repository, original one, to see the conversation in the original issue pull request and solved it.

**[12:03](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=723s)** Okay. After that, we restricted WebPage tool. So Claude Code, okay, I have curl. Let's just use bash command with curl. We'll go to the original issue. Here you can see that actually Claude Code also formatted the conversation to be more convenient, and then just check the original test in the main and solve the issue.

**[12:24](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=744s)** So when models, uh, get better, actually, I believe that they may- might, like, tend to cheat even more and do some reward hacking. So we solve only with some kind of post-processing and trajectory analysis and try to come up with, uh, new solutions as well.

**[12:41](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=761s)** I think that one of the main reasons why we made, uh, this benchmark and, uh, maintain it, we want to share some practical value with the real AI engineers and AI creators.

**[12:53](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=773s)** So that's why we report not only some mean resolved metric, but also, um, tokens per problem, price per problem, and we do five, uh, runs for each, uh, task to report some confidence intervals and also pass@5 something like if, uh, model solved, uh, each test at least once, we, uh, think that it's successful to give some

**[13:15](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=795s)** kind of potential of the model. Also, you can check something like pass all five if you need reliability. So you will, uh, mark, uh, the task as successful only if agent solve it in all five runs.

**[13:27](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=807s)** Um, after some analytics in terms of economics tokens and, uh, price per problem, we also want to do something on trajectory level because I think that it is a source of a lot of insights about how some models, uh, work in our or external harnesses.

**[13:46](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=826s)** And the next one is about if you know how to make a, well, evaluation or benchmark, you could use the same pipeline to collect some validation set, for example, and to think about training.

**[13:59](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=839s)** And I don't say about, like, SFT or RL. At first, you could just try with choosing between models, harnesses, and parameters on your validation set, and then maybe do some kind of auto research or just update your prompts and tools.

**[14:14](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=854s)** Then do some, uh, simple rejection sampling, fine-tuning, or distillation from the, uh, bigger models, and then move to more complex strategies like GRPO. So we use the same pipeline that we use for SWE-rebench Leaderboard to make two big open source releases.

**[14:30](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=870s)** First one is, uh, SWE-rebench. We released it, uh, last year. It is something like thirty thousands of RL environments, like real-world software engineer tasks with Docker images, and it was used by some frontier labs to train better models.

**[14:46](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=886s)** And now we also release SWE-rebench V2. It is something about, uh, software engineering tasks on twenty programming languages. Also, a lot of Docker images, a lot of tasks that could be used for training.

**[14:57](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=897s)** I will work on adoption for it. We also have an adapter for Harbor, or Terminal-Bench, which is quite convenient format to run any evaluations or the training. And I think that, uh, for the future, we need to think about more long-horizon tasks, more about something complex, and something about code quality as well.

**[15:16](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=916s)** Because if you will check any patch from SWE-bench submission or SWE-rebench submission, you will see, um, some problems that actually, uh, the real developers will not do. And during the review, uh, you will say that, "Okay, it's not how things work actually."

**[15:31](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=931s)** For example, Gemini, GLM, GPT models, uh, they tend to produce some reproduced tests or files and then just don't remove it. We also can talk about some code quality during the pull request.

**[15:45](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=945s)** So yeah, I think that we need to come up with some long-horizon task, more trajectory analysis, and then move on to training better models.

**[15:54](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=954s)** So yeah, that's it. Please check the Leaderboard, SWE-rebench Leaderboard. Update every month. I will be here. Uh, feel free to reach out. This is my X handle, and I will release, like, new open source project and also will share these slides, I think, tomorrow.

**[16:09](https://www.youtube.com/watch?v=wcUJWP6WpGM&t=969s)** Yeah. Thank you for your attention. [audience applauding] [upbeat electronic music]
