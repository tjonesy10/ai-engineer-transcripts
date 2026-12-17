---
title: "Enhancing Quality and Security in CI: Gunjan Patel"
video_id: "prttz9_1XDc"
url: "https://www.youtube.com/watch?v=prttz9_1XDc"
upload_date: "2024-11-27"
date_precision: "exact"
duration: "18:27"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2700
---

# Enhancing Quality and Security in CI: Gunjan Patel

[Watch on YouTube](https://www.youtube.com/watch?v=prttz9_1XDc) · uploaded 2024-11-27 · 18:27 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/prttz9_1XDc-self-evolving-code-ai-enhancing-quality-security))

## Transcript

**[00:00](https://www.youtube.com/watch?v=prttz9_1XDc&t=0s)** [on-hold music] My name is Gunjan Patel.

**[00:15](https://www.youtube.com/watch?v=prttz9_1XDc&t=15s)** Um, I'm a director of engineering at Palo Alto Networks. Uh, like many of you in the last year and a half or two years, I've pivoted to working on generative AI.

**[00:26](https://www.youtube.com/watch?v=prttz9_1XDc&t=26s)** Um, the talk today is about self-evolving code. I'm not here to sell you anything. None of this is a product from our company. Uh, this is, um, a side project that I've been exploring.

**[00:40](https://www.youtube.com/watch?v=prttz9_1XDc&t=40s)** Before we get started with this talk, um, I would like to dedicate this talk to my close friend, Nikhil, who passed away two weeks ago. Um, it was unexpected, uh, but, um, he was very excited for me to come and do this talk.

**[00:57](https://www.youtube.com/watch?v=prttz9_1XDc&t=57s)** Uh, and he was very enthusiastic about this conference itself. Um, so I wanna dedicate this talk to him.

**[01:06](https://www.youtube.com/watch?v=prttz9_1XDc&t=66s)** Okay. Let's start with the coding flow. Uh, if you read the book called The Flow, um, it talks about this zone where, uh, your skills on one axis, your, your skills and how challenging the problem is on the next, on x-axis.

**[01:25](https://www.youtube.com/watch?v=prttz9_1XDc&t=85s)** As you're starting to work on a project, you should be somewhere within that green zone to stay in the flow state.

**[01:34](https://www.youtube.com/watch?v=prttz9_1XDc&t=94s)** In reality, what happens is, in the beginning, you have an idea, you start writing some code, initially crank out some code.

**[01:42](https://www.youtube.com/watch?v=prttz9_1XDc&t=102s)** Then you have a little bit of a difficult problem, so it cranks up the, uh, direction a little bit to the anxiety, may even go a little bit into anxiety.

**[01:53](https://www.youtube.com/watch?v=prttz9_1XDc&t=113s)** And then you have to write unit tests, and then it goes straight to the boredom part, uh, because it's, uh, your skill levels are quite higher, but nobody likes writing unit tests, uh, or code documentation.

**[02:10](https://www.youtube.com/watch?v=prttz9_1XDc&t=130s)** So what's the problem there? As a developer, you're... When you're writing code, uh, when you're developing software, writing code is a small portion of that entire flow, right? Uh, you have to work with a lot of stuff like, you know, uh, building Kubernetes, uh, like manifest, building Dockerfile, et cetera, deploying stuff, writing unit

**[02:35](https://www.youtube.com/watch?v=prttz9_1XDc&t=155s)** tests. So then there is this copilot duct tape. Yes, uh, having something like a copilot that would help you get through a lot of technical hurdles on, uh, coding side.

**[02:48](https://www.youtube.com/watch?v=prttz9_1XDc&t=168s)** Whenever you see something challenging, you can overcome that.

**[02:52](https://www.youtube.com/watch?v=prttz9_1XDc&t=172s)** Um, but we are trying to outsource more and more of that to do offline, right? So you have, you as a developer, have more time to write code. So the key part in this talk is about outsourcing a boring task, uh, to CI.

**[03:11](https://www.youtube.com/watch?v=prttz9_1XDc&t=191s)** Uh, [chuckles] uh, had to insert this meme here, um, that like on both ends of the spectrum, people use ChatGPT. In the middle, the mid, uh, such as myself, is like juggling all these different tools, trying to figure out how to write the code.

**[03:29](https://www.youtube.com/watch?v=prttz9_1XDc&t=209s)** Okay, let's get into this. Uh, so what's the difference between copilot and, uh, I just coined this term ghostpilot. Uh, copilots are made for quick just-in-time dec-- uh, decisions, right?

**[03:41](https://www.youtube.com/watch?v=prttz9_1XDc&t=221s)** Uh, copilot examples are, uh, Sourcegraph Cody, like Quinn just talked about earlier, uh, and GitHub Copilot.

**[03:50](https://www.youtube.com/watch?v=prttz9_1XDc&t=230s)** They work with developers live. Developers are impatient. You need response in seconds. Uh, uh, how good of a tool it is, partly measured by how quick the responses are, right?

**[04:04](https://www.youtube.com/watch?v=prttz9_1XDc&t=244s)** Um, code review-- A code reviewer is made to have a deliberate thinking, right? When you write code and then a code reviewer is reviewing your code, it's deliberate thinking.

**[04:17](https://www.youtube.com/watch?v=prttz9_1XDc&t=257s)** It's not just guess the next word, uh, at this point. Uh, you need to ref-reflect on the answers that, uh,

**[04:25](https://www.youtube.com/watch?v=prttz9_1XDc&t=265s)** that you're providing or, uh, like human code reviewer, uh, being aware of the full context and, uh, to update the answer, right? So some of those things require... They need time, they require iteration.

**[04:41](https://www.youtube.com/watch?v=prttz9_1XDc&t=281s)** Uh, so one, one example is, uh, this book called Thinking, Fast and Slow. Uh, so if you think about copilots as thinking fast, uh, the slow system is this, uh, ghostpilot system.

**[04:57](https://www.youtube.com/watch?v=prttz9_1XDc&t=297s)** So this is the high-level architecture, uh, I'm talking about here. Developer writes, um, code using, uh, a copilot or IDE assistant, uh, tool.

**[05:11](https://www.youtube.com/watch?v=prttz9_1XDc&t=311s)** They check in the code in, in CI, in the-- during the pull request process. Uh, the first step is, uh, improving code vari-- uh, code comments and variable names.

**[05:24](https://www.youtube.com/watch?v=prttz9_1XDc&t=324s)** Second step is adding and running, running unit tests in a loop. Uh, and I'll go into each of these steps in more detail. Uh, adding unit tests here early on...

**[05:35](https://www.youtube.com/watch?v=prttz9_1XDc&t=335s)** Uh, sorry. Let me talk about the first step. Doing the first step properly means adding unit tests makes more sense, right? Like you need AI to understand what is the intent of this piece of code.

**[05:49](https://www.youtube.com/watch?v=prttz9_1XDc&t=349s)** Uh, adding unit tests early on sets a baseline behavior for the code that this is-- if this is the input, this is the expected output. So it's set- it's setting the baseline.

**[05:59](https://www.youtube.com/watch?v=prttz9_1XDc&t=359s)** Then third step is based on the environmental context, identify security issues, security best practices that are not followed. Um-

**[06:08](https://www.youtube.com/watch?v=prttz9_1XDc&t=368s)** And fourth step is fixing them. And after fix-- proposing a fix, not fixing them, proposing a fix for a human to review, uh,

**[06:18](https://www.youtube.com/watch?v=prttz9_1XDc&t=378s)** run the unit test again. So let's go into each of these steps. So first one, why improve variable names, uh, and code comments?

**[06:29](https://www.youtube.com/watch?v=prttz9_1XDc&t=389s)** Uh, yesterday there was a session here from Manuel, uh, that he, he wrote this line: "LLMs are cultural technology," right? LLMs are built based on all the knowledge in the world, not just coding knowledge.

**[06:43](https://www.youtube.com/watch?v=prttz9_1XDc&t=403s)** Like most of us here, we know a lot more about coding than art or how humans behave, uh, psychology, et cetera. But LLMs have all that knowledge stuffed into them.

**[06:56](https://www.youtube.com/watch?v=prttz9_1XDc&t=416s)** We should figure out how to utilize that completely, right? So an example is if you're working at a finance company, for example, and use a variable name rev, it makes sense to you, like revenue, in that con- small context of your code.

**[07:15](https://www.youtube.com/watch?v=prttz9_1XDc&t=435s)** Uh, but improving it to annual revenue, and then in the subsequent steps, if, uh, LLM is run, uh, using different, um, different LLM providers,

**[07:27](https://www.youtube.com/watch?v=prttz9_1XDc&t=447s)** it will pull in its existing knowledge from all the finance world.

**[07:32](https://www.youtube.com/watch?v=prttz9_1XDc&t=452s)** So there may be some corner cases that may not have been discovered if you just use the variable name rev versus annual revenue.

**[07:41](https://www.youtube.com/watch?v=prttz9_1XDc&t=461s)** Um, the second part is, uh, improving good, uh, improving code comments, right? Uh, code com-comments can get out of date quickly. If someone is in a hurry, makes change to a piece of code without improving the code comment, uh, then it's out of date, right?

**[07:58](https://www.youtube.com/watch?v=prttz9_1XDc&t=478s)** Like, it doesn't state the developer's intent. So improving that, um, to make sure that LLMs understand what is intended behavior of this code, even though-- even if the code may not reflect it, and that's why we have bugs, right?

**[08:14](https://www.youtube.com/watch?v=prttz9_1XDc&t=494s)** There's the intent. Nobody intends to have a bug. Uh, so making that intention of the code block clear, that's why we improve the code comments.

**[08:25](https://www.youtube.com/watch?v=prttz9_1XDc&t=505s)** So this is a small example of that. Um, you can see, uh, in CI, it's adding high-level flow of what is expected from this code, uh, code block. Um, here, like, it's a server, so I just put port, and it improved the port number because it could be port name or port number.

**[08:48](https://www.youtube.com/watch?v=prttz9_1XDc&t=528s)** Uh, I don't think about those things, but, uh, when it comes to adding unit tests, AI-generated unit tests, it ma- it becomes important.

**[08:59](https://www.youtube.com/watch?v=prttz9_1XDc&t=539s)** Second one is adding unit tests. So adding unit tests, as I said earlier, it's to set the baseline behavior. Um, uh, then

**[09:09](https://www.youtube.com/watch?v=prttz9_1XDc&t=549s)** o-once we have the baseline behavior, we can add second layer of unit tests co- uh, for covering corner cases. Third one is to get context from historical bugs. Uh, what, uh, looking at Jira fetching for this project, we have seen these kind of bugs in the, in the past.

**[09:25](https://www.youtube.com/watch?v=prttz9_1XDc&t=565s)** So adding additional precautions to make sure those cases are covered.

**[09:31](https://www.youtube.com/watch?v=prttz9_1XDc&t=571s)** So what are the steps like? It's not asking an LLM to say, "Generate unit test for this code." It doesn't do a very good job. Uh, and this is where having iterations comes into play, right?

**[09:45](https://www.youtube.com/watch?v=prttz9_1XDc&t=585s)** So first one we do is, um, because we have all the time in the world, people are not rushing for CI jobs to complete. I mean, yeah, a lot of people are impatient, uh, but it's not like when you're writing code, uh, with an IDE-based assistant, you need response quickly.

**[10:02](https://www.youtube.com/watch?v=prttz9_1XDc&t=602s)** So what we do in, in this one is set the baseline. So, uh, LLM outputs the expected behavior of this code. N-not the person who wrote it. LLM will read it and say, "Okay, this is the expected behavior."

**[10:15](https://www.youtube.com/watch?v=prttz9_1XDc&t=615s)** Uh, it will take things into consideration like, uh, code comments, README file, and maybe a PRD document. It may not go into function-level details, but overall intent is there.

**[10:29](https://www.youtube.com/watch?v=prttz9_1XDc&t=629s)** Uh, then in the next step, uh, we added adversarial mindset. Uh, you can use the same model or a different model and say, uh, system prompt is, uh, you assume adversarial mindset and what are the edge cases.

**[10:44](https://www.youtube.com/watch?v=prttz9_1XDc&t=644s)** A- think about weird characters, min, max, all the boundary conditions, and add, list out the unit test cases. Don't write the unit test yet, just list it out. Then, uh, personalize the code.

**[10:56](https://www.youtube.com/watch?v=prttz9_1XDc&t=656s)** Personalizing happens from team priorities that, uh, are written in context.yaml file, which I'll cover in a second. Um, and historic bugs again. So personalizing which unit tests to add based on that.

**[11:11](https://www.youtube.com/watch?v=prttz9_1XDc&t=671s)** So we'll add few more unit tests at the end that are specifically applicable to this code and this application.

**[11:18](https://www.youtube.com/watch?v=prttz9_1XDc&t=678s)** And then the last step is, here's the unit test cases we need to cover, generate unit tests. And then it will do a much better job, and then it can go in a loop until they pass, right?

**[11:31](https://www.youtube.com/watch?v=prttz9_1XDc&t=691s)** Uh, because again, it's cheap labor, free labor.

**[11:36](https://www.youtube.com/watch?v=prttz9_1XDc&t=696s)** Uh, this is what the context looks like. Uh, context is used in the n- uh, step three, but things like what is the cloud provider? What is the service?

**[11:45](https://www.youtube.com/watch?v=prttz9_1XDc&t=705s)** Where is it deployed? Is it a company internal tool or a customer-facing tool? Is there PII data in it? Um, is it a front-end or back-end, uh, application?

**[11:56](https://www.youtube.com/watch?v=prttz9_1XDc&t=716s)** Networking, PRD. Where, where is the Jira project to pull all the bug reports and, uh, more information on this project? Slack channel. Now, this is important. I haven't implemented this part yet, but where it could go and ask follow-up questions to the user saying, "Hey, I'm not sure about this context.

**[12:15](https://www.youtube.com/watch?v=prttz9_1XDc&t=735s)** It's missing this context." Similar to, uh, if you use Perplexity, uh, and use Perplexity Pro, you ask a question, it's not clear, it'll ask you a question back. Uh, so that's what this is designed to do.

**[12:28](https://www.youtube.com/watch?v=prttz9_1XDc&t=748s)** Uh, and your company security policies, um, guidelines from your InfoSec team, if you have any.

**[12:36](https://www.youtube.com/watch?v=prttz9_1XDc&t=756s)** Then second part of the context is built, uh, using AI. So AI infers this context. Uh, what language is this? Is this IaC code or is this back-end code, uh, shell code, et cetera?

**[12:49](https://www.youtube.com/watch?v=prttz9_1XDc&t=769s)** Uh, because you will have different priorities based on that. Uh, what are the focus areas? That comes from historical bugs, uh, SQL injection, timeout errors, concurrent users, uh, whatever issues as, and escalations you've had in the past.

**[13:05](https://www.youtube.com/watch?v=prttz9_1XDc&t=785s)** Um, here s- uh, Quinn has done a great job on openctx.org. Uh, that's a potential integration point here, uh, as well for bringing in additional context.

**[13:20](https://www.youtube.com/watch?v=prttz9_1XDc&t=800s)** Finding security bugs. Now, uh, security issues. So security best pract-- This is not just looking... It's different from running static code analysis and, uh, diff- running SAST-based tools. It's finding sec- which security best practices are not followed that your company may have policies around.

**[13:38](https://www.youtube.com/watch?v=prttz9_1XDc&t=818s)** Uh, logical flow based issues. Uh, I'll show you an example in a bit. Uh, and prioritize which ones need fixing, right? Not just identify, because when you ask AI to find issues, it's going to find issues.

**[13:52](https://www.youtube.com/watch?v=prttz9_1XDc&t=832s)** Uh, it's never gonna say, "No, it's fine. I mean, it's a small issue," but it's gonna say something is wrong.

**[14:00](https://www.youtube.com/watch?v=prttz9_1XDc&t=840s)** So how do we do that? This is, this is a little bit of a weird slide now, right? Uh, what I'm doing here is simulating three AI employees, right?

**[14:13](https://www.youtube.com/watch?v=prttz9_1XDc&t=853s)** Um, one is a red team engineer, one is a Python developer, assuming this is Python code, and an engineering manager. Uh, engineering managers are useful for something, uh, other than, uh, talking in meetings.

**[14:28](https://www.youtube.com/watch?v=prttz9_1XDc&t=868s)** Uh. [laughing] So what context am I providing the red team engineer? Security policies and the code that's written, uh, or the code that's being reviewed. Python developer will assume the identity of the person who wrote this code, uh, and the PRD, uh, product requirements.

**[14:46](https://www.youtube.com/watch?v=prttz9_1XDc&t=886s)** Engineering manager will have business side of things, uh, business context, so, uh, Zoom meeting transcripts, uh, Slack channel conversations and PRD. Now,

**[15:00](https://www.youtube.com/watch?v=prttz9_1XDc&t=900s)** there is a prompt to have these three people take turn, multi-turn, and then debate among each other on each of the security issues on identifying what is the risks associated with it and which ones need to be fixed, and what is the effort for it.

**[15:16](https://www.youtube.com/watch?v=prttz9_1XDc&t=916s)** And at the end, after they're done with the debate, uh, self-reflect on the answer and say, "Okay, this is," you know. And that could be a s-separate model. It could look at the answer and say, "Okay, this is matching the original intent or not."

**[15:32](https://www.youtube.com/watch?v=prttz9_1XDc&t=932s)** Uh, some fun things you could try. Um, I was listening to a podcast recently, and they talked about Odyssey Journey, which is like you think about like three potential paths you could take, uh, and then time travel back and then talk to your past self.

**[15:47](https://www.youtube.com/watch?v=prttz9_1XDc&t=947s)** Now, that's not really possible in real life, but in here we can do that. Um, with AI, it's, it's all fun, um, but it, uh, there is some research paper that show that this is actually more effective than just using LLMs, uh, as a standard tool.

**[16:07](https://www.youtube.com/watch?v=prttz9_1XDc&t=967s)** Uh, this is an example. Uh, this was a Kubernetes bug, uh, in the Go code. It was a critical severity bug. Uh, and I made sure to find this issue from after the training end, so GPT-3.5, uh, training date end.

**[16:22](https://www.youtube.com/watch?v=prttz9_1XDc&t=982s)** Uh, this was-- This wouldn't have been picked up in any of the SAST tools because it's a logical thing. This if sta-statement needs to go from here to here, and that caused the, uh, security vulnerability.

**[16:35](https://www.youtube.com/watch?v=prttz9_1XDc&t=995s)** Now, that's something that's when I run it through this, it's, it finds that issue.

**[16:43](https://www.youtube.com/watch?v=prttz9_1XDc&t=1003s)** Last one is fixing the security issues. So this is outcome based, uh, and it's again, suggestion, uh, of what to fix, and then human reviewer comes in at the end and, uh, decides which ones to actually fix.

**[16:57](https://www.youtube.com/watch?v=prttz9_1XDc&t=1017s)** For each of the fix, explain the reasoning why it's prioritized. Uh, that all the conversation that the, the three virtual employees had ha- have had, uh, it's summarized in three bullet points.

**[17:10](https://www.youtube.com/watch?v=prttz9_1XDc&t=1030s)** Uh, so human reviewer has the context and security, uh, policy, uh, citation.

**[17:18](https://www.youtube.com/watch?v=prttz9_1XDc&t=1038s)** And at the end, make sure before a human comes in, run the unit tests that were establishing the baseline early on, so a human doesn't have to waste their time, uh, with verifying the fix.

**[17:32](https://www.youtube.com/watch?v=prttz9_1XDc&t=1052s)** Um, this is not a great example, but a simple example of what it would look like in a, a code comment, uh, hard-coded API key. I mean, most people wouldn't have that.

**[17:43](https://www.youtube.com/watch?v=prttz9_1XDc&t=1063s)** Uh, what is the risk score? What is the effort score? Uh, what is the recommendation? Which is the code snippet? And then fix it afterwards.

**[17:52](https://www.youtube.com/watch?v=prttz9_1XDc&t=1072s)** Uh, that's it. This, these are, this is my information. This is the GitHub repo. Uh, I will upload the code, uh, the GitLab CI and GitHub Actions, uh, files there in the next few days, uh, so bear with me.

**[18:06](https://www.youtube.com/watch?v=prttz9_1XDc&t=1086s)** Uh, but thank you for coming. [upbeat music]
