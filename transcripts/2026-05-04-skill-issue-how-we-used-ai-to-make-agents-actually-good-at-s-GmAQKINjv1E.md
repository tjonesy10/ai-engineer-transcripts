---
title: "Skill Issue: How We Used AI to Make Agents Actually Good at Supabase — Pedro Rodrigues, Supabase"
video_id: "GmAQKINjv1E"
url: "https://www.youtube.com/watch?v=GmAQKINjv1E"
upload_date: "2026-05-04"
date_precision: "exact"
duration: "1:18:41"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 11569
---

# Skill Issue: How We Used AI to Make Agents Actually Good at Supabase — Pedro Rodrigues, Supabase

[Watch on YouTube](https://www.youtube.com/watch?v=GmAQKINjv1E) · uploaded 2026-05-04 · 1:18:41 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/GmAQKINjv1E-skill-issue-we-used-ai-make-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=GmAQKINjv1E&t=0s)** [upbeat music] Hello, everyone.

**[00:15](https://www.youtube.com/watch?v=GmAQKINjv1E&t=15s)** Uh, is everyone excited for the, the conference?

**[00:18](https://www.youtube.com/watch?v=GmAQKINjv1E&t=18s)** Yes.

**[00:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=19s)** Awesome. We got a full house here. Uh, it's very... I'm very glad to be here, very honored, uh, to be giving, uh, the opening or one of the opening workshops, uh, today.

**[00:28](https://www.youtube.com/watch?v=GmAQKINjv1E&t=28s)** If you've noticed already, uh, the title is slightly different, uh, from what we have in, in the schedule. I've basically done a rebrand, but the theme for the workshop will remain the same.

**[00:39](https://www.youtube.com/watch?v=GmAQKINjv1E&t=39s)** Uh, we went from skill issue to level up your skills. I've decided to move the skill issue title to, to the keynote that I'm giving, uh, tomorrow. Uh, if y- you'll have time to, to know more about what the keynote is going to be about.

**[00:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=52s)** Uh, but mainly, uh, it's, um, this workshop, uh, basically this workshop is what I've been doing in the last two months, uh, at Supabase, writing our own skills. And tomorrow I'm going to present how we put this actually into production and the lessons we've learned.

**[01:09](https://www.youtube.com/watch?v=GmAQKINjv1E&t=69s)** Um, so for everyone who's been paying, um, closer attention, you probably noticed that I'm, I'm running this slide deck on localhost. Some of you have already noticed. Uh, this is no coincidence at all.

**[01:22](https://www.youtube.com/watch?v=GmAQKINjv1E&t=82s)** I bas- uh, I essentially vibe coded the presentation, so if you see something off, uh, it was not my fault, it was Claude. Uh, but for, for you to...

**[01:33](https://www.youtube.com/watch?v=GmAQKINjv1E&t=93s)** If you don't believe me, you can see that, uh, or you cannot do, or you, you'll have to be a very, uh, Google Slides guru to have, uh, dark mode enabled.

**[01:41](https://www.youtube.com/watch?v=GmAQKINjv1E&t=101s)** So honestly, I like this layout better, so I think we're going with dark mode here. Um, if there's any, uh, light mode fans, uh, or there are the majority of the room it's light mode, I'm happy to switch back.

**[01:54](https://www.youtube.com/watch?v=GmAQKINjv1E&t=114s)** Uh, but for now, let's go with, uh, with this one. So to, to do a little presentation of myself before starting the workshop, uh, my name is Pedro. I'm, uh, uh, I'm from Portugal, uh, Lisbon, and I work at Supabase as an AI tooling engineer.

**[02:10](https://www.youtube.com/watch?v=GmAQKINjv1E&t=130s)** Essentially, my day-to-day is to, uh, think of how we can make the, the Supabase the most agentic friendly as possible, uh, and, um, improve the agent experience. So we-- You've probably heard about develop, uh, developer experience, the DX.

**[02:28](https://www.youtube.com/watch?v=GmAQKINjv1E&t=148s)** Uh, we are more focused on the AX, which is the same thing, but for agents. Uh, in this workshop, we're going to, um, talk a bit about skills, uh, 'cause essentially, um, that's how we've been, uh, improving the, the performance of agents around, uh, a product like Supabase, uh, or a company like Supabase has multiple products.

**[02:51](https://www.youtube.com/watch?v=GmAQKINjv1E&t=171s)** Um, the secret sauce is, has been basically skills. So we're going to dive into how to write one, um, how to, uh, test it manu-- first manually, and then how to automate the testing with, uh, evaluations.

**[03:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=185s)** Uh, so to start with, how many of you have heard about skills?

**[03:11](https://www.youtube.com/watch?v=GmAQKINjv1E&t=191s)** All right. So almost anyone-- uh, everyone. Uh, so what I'm going to say, it's probably no news to you. Uh, skills are basically folders, uh, with, uh, instructions, um, and v- uh, files for you to, to run workflows, uh, repeated workflows, or give, uh, custom, um, essentially custom information to your agents, uh, or provides a, a new

**[03:36](https://www.youtube.com/watch?v=GmAQKINjv1E&t=216s)** set of, uh, of tools, let's say, in form of, of scripts. So there's a, a bit of a misconception about skills. Usually, the SKILL.md, the main file takes the, the, the spotlight.

**[03:48](https://www.youtube.com/watch?v=GmAQKINjv1E&t=228s)** Uh, but skills can actually be more than just the, the main file, right? Uh, so the, the main file is, uh, basically a Markdown file, uh, named SKILL.md, where the essentially the, uh, the main information about the, the skill lives.

**[04:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=244s)** Uh, it ha- it is composed by this front matter at the top, uh, which essentially has-- can have multiple fields, but the two, um, required ones are the name, which basically identifies the skill, uh, and then the description, which tells the agent what the skill does.

**[04:22](https://www.youtube.com/watch?v=GmAQKINjv1E&t=262s)** The main, um... What exactly the, the, the, the skills basically bring that, uh, tools like, uh, MCP didn't, uh, was this concept of, uh, progressive disclosure. Uh, progressive disclosure is basically when the agent, uh, or the, all the information about a subject is not loaded, uh, straight to context.

**[04:45](https://www.youtube.com/watch?v=GmAQKINjv1E&t=285s)** Uh, instead, you just load the exact amounts of information that allows the agent to, to choose to load the rest of the information once it actually needs it. So in this case, um, the, the SKILL.md file is designed like this, so the front matter, uh, will be loaded at first to the, to the context of the agent,

**[05:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=305s)** not the content of the, the file. Uh, this works as an envelope, so the agent has-- kn-knows from the description what the skill does, uh, and when, uh, it should load the, the rest of...

**[05:17](https://www.youtube.com/watch?v=GmAQKINjv1E&t=317s)** So when should it look for the information inside of the file. Uh, inside this file, you can also reference another files. Uh, usually these other files are either Markdown files or script, Bash, Python, whatever you will, uh, you would like, uh, to, to, to reference.

**[05:32](https://www.youtube.com/watch?v=GmAQKINjv1E&t=332s)** Um, starting on the reference files, you usually put them inside a reference folder, um, and they provide more information. You can think about a, a skill in this format as a book.

**[05:43](https://www.youtube.com/watch?v=GmAQKINjv1E&t=343s)** The SKILL.md, you can think of it as the index on steroids, because besides of having these links to the other files, you can think of them as, uh, the pages of the book or the other chapters.

**[05:55](https://www.youtube.com/watch?v=GmAQKINjv1E&t=355s)** Uh, you, you'll have, um, custom inform-- you can have custom informations and then also reference it, uh, to, to the other files. The reference files, they have nothing special about them.

**[06:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=365s)** They're basically like the mar- a normal, regular Markdown file. Uh, you can think of, uh, similar to SKILL.md file, but, uh, instead of being the main one, it's, uh, the one that, uh, that got referenced.

**[06:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=376s)** Uh, you can also fun, um, funny enough, you can also reference files inside of reference files, so you can make basically a graph out of a, out of a skill.

**[06:25](https://www.youtube.com/watch?v=GmAQKINjv1E&t=385s)** And for sc- uh, for scripts, I've actually talked about, uh, how the, how MCP and skills differ, uh, from each other, and we are basically comparing apples to, um- Uh, apples to oranges when it comes to MCP and skills.

**[06:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=400s)** Uh, one of the mi- misconceptions pr- mm, currently probably was already debunked. The debate now is more about MCP versus CLI. But when the, the skills were released, uh, back in, I think it was November or October last year, um, they basically started this debate about, um, well, it's, uh, should we use them instead of MCP because

**[07:03](https://www.youtube.com/watch?v=GmAQKINjv1E&t=423s)** if, if I can run-- if I can provide more information, more context to the, to the agent without actually loading every tool to, uh, to the context like the, like the MCP, um, and I can also have, uh, scripts so I can have actions just like, uh, I have a, on MCP tools, should we use them?

**[07:20](https://www.youtube.com/watch?v=GmAQKINjv1E&t=440s)** And the answer is, uh, you should use both, to be honest. Uh, if you're building anything that it's, uh, uh, an integration, you should use, uh, MCP, right? Um, anything that i-i- if your agent doesn't have access to Bash, you should ye- you should use MCP to integrate to your service.

**[07:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=457s)** Uh, skills actually just provide more context to your agent, right? And you can define workflows, everything that you would not-- that, that you don't have space to define on, on the MCP tools.

**[07:47](https://www.youtube.com/watch?v=GmAQKINjv1E&t=467s)** Uh, descriptions, you can define them on, on skills. Um, also regarding the comparison-- the, the debate between skills, scripts, and the skill-- uh, the MCP tools, the main difference is that tools don't need, um, an environment to, to run.

**[08:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=484s)** Uh, the agent ju- can just call a tool, knows how to call a tool, especially if the, uh, the MCP server is remote and the tool will run on, on server side.

**[08:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=493s)** While the sc- uh, the scripts, uh, well, they basically are loaded into your machine. They run on your local environment, uh, and they're tied to the whatever environment that you have.

**[08:22](https://www.youtube.com/watch?v=GmAQKINjv1E&t=502s)** So if you're running on Linux, they have to be Linux compatible. If you're running on macOS, the same. Windows, I'm not going-- I'm not going to even start about it.

**[08:31](https://www.youtube.com/watch?v=GmAQKINjv1E&t=511s)** Uh, but essentially, the, those are the main differences between the MCP tools and the, the scripts. Uh, hope is everything clear. If you have any doubts, uh, feel free to...

**[08:42](https://www.youtube.com/watch?v=GmAQKINjv1E&t=522s)** I'm going to have a, a little demonstration. This workshop is going to be more, more of a walkthrough than actually code along, but feel free to, to tag in.

**[08:51](https://www.youtube.com/watch?v=GmAQKINjv1E&t=531s)** Um, I have a, a GitHub repo, uh, prepared, so you'll be able to visit it and to explore it. Um, but if you have any doubts i-in any moment of the, of the workshop, uh, feel free to, to interrupt me or to raise your, your hands.

**[09:08](https://www.youtube.com/watch?v=GmAQKINjv1E&t=548s)** So moving to... See this. Exactly. This is-- So I tested this on a smaller screen. It was working. You can see it was vibe coded. So, uh, how do you test your skills, right?

**[09:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=559s)** So if this is just a markdown, how you test your markdown files, basically. Um, so to test a, an applica-- uh, a, a piece of code, it's, uh, it's already...

**[09:30](https://www.youtube.com/watch?v=GmAQKINjv1E&t=570s)** It's straightforward, right? We, we already know you have all sort of, uh, um, tests, uh, types. You have unit tests, integration tests, or you can test the whole flow or what we call end-to-end testing.

**[09:42](https://www.youtube.com/watch?v=GmAQKINjv1E&t=582s)** Um, well, e-essentially, when you're testing a markdown file, y-you can basically do exactly the same. You can be as granular if you, uh, as you, you want. Um, but usually since we have an LLM in, in the loop, you'll have something called evaluations.

**[10:01](https://www.youtube.com/watch?v=GmAQKINjv1E&t=601s)** So, uh, for those of you who haven't heard about evaluations or evals for short, um, they essentially, um, are a more, um, a non-deterministic way of testing the output or the behavior of an agent or a model.

**[10:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=619s)** Uh, you can test both an LLM or an agent, uh, with, with evals. Uh, essentially you'll be the, the most common structure. I'm going to be-- to, to, to present to you at the end, um, a framework for you to test your, your evals, like a very simple one where you can start and I'm going to, uh,

**[10:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=637s)** dive, uh, deeper on evaluations there. But essentially, um, e-- they usually are, um, made of an input, an expected output, just like a regular test, and in between you can, um, evaluate the steps that the agent took, the reasoning, uh, the tools that it, that it called, uh, which is, uh, normally more interesting and easy to, to

**[10:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=659s)** evaluate the, than just like, uh, a regex on the exact output since this is non-deterministic. So there's essentially, um, a framework, uh, to, that you can follow to test your skills.

**[11:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=673s)** Uh, this one was proposed by OpenAI on their system, uh, on their blog post called Systematically Evaluate, uh, Agent Skills. I think they released this back in January or February, so not that long ago, but all this is fairly new, so this is basically prehistory.

**[11:30](https://www.youtube.com/watch?v=GmAQKINjv1E&t=690s)** Um, i-it-- So you start, uh, by defining your metrics, so what you want to evaluate, uh, on your skills. Uh, if you're building a skill for your product, for example, what exactly do you want the skill to, um, to highlight to your, to your agent?

**[11:45](https://www.youtube.com/watch?v=GmAQKINjv1E&t=705s)** It's going to be to, uh, forward it to the documentation. Are you putting some specific instructions, specific workflows? So depending on what you want to, to evaluate, you start this, uh, eval-driven development, uh, so this test-driven development.

**[12:02](https://www.youtube.com/watch?v=GmAQKINjv1E&t=722s)** You start by defining the metrics, what you-- what exactly good, uh, means, uh, when it comes to the skill. Then you create the skill itself, right? So you write the SKILL.md file.

**[12:14](https://www.youtube.com/watch?v=GmAQKINjv1E&t=734s)** Oops. So you write the, the SKILL.md file, uh, any scripts, uh, alongside it, uh, the reference files, uh, if you want to. They're all optional. The one you-- The only re- only required is the SKILL.md file.

**[12:27](https://www.youtube.com/watch?v=GmAQKINjv1E&t=747s)** Uh, and then you, you went, uh, um, you move to the testing part. So you run the evaluations or, or you run it, um, manually. Um- I've, uh, recently heard the, the, the CEO of, of Braintrust, uh, during the podca- uh, a podcast.

**[12:44](https://www.youtube.com/watch?v=GmAQKINjv1E&t=764s)** I don't know, uh, how many of you know Braintrust?

**[12:47](https://www.youtube.com/watch?v=GmAQKINjv1E&t=767s)** Okay. Not, not as much the... not as many as the, um, uh, not as popular as Skills. Uh, but, uh, so Braintrust for tho- those of you who don't know, Braintrust is a platform that allows you to systematically run evals and provide you like, uh, the full picture, uh, of, um, of the, uh, of the, um, the

**[13:09](https://www.youtube.com/watch?v=GmAQKINjv1E&t=789s)** agent behavior during the, the evaluation, uh, scenario, right? Um,

**[13:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=796s)** just trying to think about, uh, another platform to compare with, but this is fairly new, to be honest. Um, so you can think of it as like an observability tool, uh, to, to check your...

**[13:27](https://www.youtube.com/watch?v=GmAQKINjv1E&t=807s)** the behavior of your, um, of your agent during a specific oc- controlled scenario, uh, which are the evaluations. Um, so you move to, to the testing part. Basically, you run a set of evaluations, uh, scenarios, uh, how you, um...

**[13:43](https://www.youtube.com/watch?v=GmAQKINjv1E&t=823s)** these are defined by the input and expected outputs tools that, that should be called. So basically, how the, you expect your agent to behave. Um, and then, uh, you move to the grading part.

**[13:55](https://www.youtube.com/watch?v=GmAQKINjv1E&t=835s)** So how did the, the agent do? Well, essentially, it's, this is very similar to a testing cycle, right? Uh, but now we instead of having a deterministic output, you can have, um, it's non-deterministic, it's an LLM in between.

**[14:09](https://www.youtube.com/watch?v=GmAQKINjv1E&t=849s)** Uh, but you can still have deterministic parts to evaluate on. And then you iterate basically and repeat. This is the... that's why this, uh, it's, uh, it's a cycle.

**[14:20](https://www.youtube.com/watch?v=GmAQKINjv1E&t=860s)** It's pretty similar to, uh, any of the, the, the test development cycles that we, that we have at the moment.

**[14:29](https://www.youtube.com/watch?v=GmAQKINjv1E&t=869s)** All right. So, uh, jumping straight to what we're going to do, uh, during this workshop. So we're going to write a, a skill. I've prepared, um, a little demonstration app, a demo app.

**[14:41](https://www.youtube.com/watch?v=GmAQKINjv1E&t=881s)** Um, it's going to be, um, a performance review application, uh, with, uh, four, I believe, uh, four employees. Uh, o- one employee, two managers, and one HR, um, representative.

**[14:57](https://www.youtube.com/watch?v=GmAQKINjv1E&t=897s)** Uh, and essentially we're going to... the s- there's some errors, uh, on the database side that we're going to find and fix. Uh, we're going to build a skill to help d- to guide the agents to, to, to fix them.

**[15:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=912s)** All right? And then at the end, uh, I have, as I said, a framework to test, um, automatically the, the same scenario that we're going to test manually, um, using, using evals.

**[15:25](https://www.youtube.com/watch?v=GmAQKINjv1E&t=925s)** Um, before moving to the demonstration, uh, how many of you have y- uh, have heard about or used Supabase?

**[15:34](https://www.youtube.com/watch?v=GmAQKINjv1E&t=934s)** All right. So almost, almost anyone knows or used Supabase. Uh, I've, I've seen some, some hands down, so, uh, still I'm going to give you a little brief. So, uh, Supabase, it's essentially a backend as a service.

**[15:46](https://www.youtube.com/watch?v=GmAQKINjv1E&t=946s)** Uh, you, you can think of it as the open source version of, uh, of, um, okay, I just can-

**[15:55](https://www.youtube.com/watch?v=GmAQKINjv1E&t=955s)** Firebase.

**[15:55](https://www.youtube.com/watch?v=GmAQKINjv1E&t=955s)** Thank you. Firebase. Uh, I w- uh, only Fireship was coming through, through my mind. [laughs] Sorry. Uh, to Firebase. Uh, and if you don't know Firebase, you're probably living under a rock.

**[16:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=964s)** Uh, no, but essentially it's the, it's a, it's a backend as a service. You can use it to build any backend as you, as you would like, uh, coming straight out of the, of the box.

**[16:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=973s)** Uh, we provide a database, um, for, for you to just plug into your application and run on Postgres, one of the most, if not the, the most popular open source solution out there for databases.

**[16:26](https://www.youtube.com/watch?v=GmAQKINjv1E&t=986s)** Uh, you can easily integrate authen- including authentication on your application, uh, running a storage to save files, um,

**[16:36](https://www.youtube.com/watch?v=GmAQKINjv1E&t=996s)** man- many other things, uh, edge functions, we- which are Lambda functions, uh, for those of you who come from the AWS environment, and so forth. So the demo application that I've built was built on top of Supabase, of course.

**[16:49](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1009s)** Uh, and so you can follow along, uh, here is the QR code. Uh, he- at the back, can ev- anyone, everyone, uh, scare, uh, scan the, the QR code, or should I make this bigger?

**[17:02](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1022s)** Bigger? Right. This. [typing] Okay. Just so everyone can see,

**[17:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1039s)** I'm basically editing the, the presentation at the moment as we speak. Let's see what Claude,

**[17:25](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1045s)** uh, has to, to offer us. Bigger? [laughs] This is the cool thing of, uh, of vibe coding your presentations.

**[17:44](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1064s)** I really recommend. Uh, y- I probably spent the, the same or pro- or more time than y- than if I j- just, uh, used something like Google Slides, but at least it's more fun.

**[17:54](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1074s)** Uh, and Anthropic should be thrilled about it, for sure.

**[17:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1079s)** All right. Uh, let me know once everyone is, uh, in the... Is that the... You can see the repo. If you cannot see or scan the QR code, uh,

**[18:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1093s)** I should probably make the, the link bigger as well. [typing]

**[18:35](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1115s)** So you asked for a demo, here's the demo on my slides.

**[18:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1120s)** Uh, so, uh, mainly everyone u- here in th- this room used, uh, Skills, so I probably won't have to, to sell you, uh, the, the, the power of Skills.

**[18:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1132s)** Uh, but if you, if you're still a bit skeptical about Skills, this whole presentation was... W- without Skills, this whole presentation would be a lot, um, not pleasant, let's say.

**[19:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1145s)** Uh, be much uglier in a sense. Okay, you should probably see it now.

**[19:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1153s)** So basically navigates to, uh, to GitHub, [REDACTED:username], which is my, um, nickname, and improve skills workshop AIE Europe. It's a very long name. All right.

**[19:33](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1173s)** So is everyone at the, at the, uh, the GitHub re- repo at the moment? Okay. Everyone was... had no trouble. All right, so...

**[19:44](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1184s)** Uh, not this one. Uh. Right. So this is the repo that you should be looking at. Uh, essentially, it's, uh... I know it's, it's a big repo, but we'll go...

**[19:55](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1195s)** we're going to break it down. Um, actually going to

**[20:01](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1201s)** move... [sighs] Okay. Going to, going to move to VS Code.

**[20:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1219s)** All right. So here we have, uh, we have, uh, uh, two Next.js apps. Actually, the, the slides are also embedded here. Uh, the, the Next.js a- app that, um, that matters, it's inside demo, right?

**[20:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1237s)** And to give you an insight of what that looks like,

**[20:42](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1242s)** it's basically this. So it's a very simple application to... You can see that it's a vibe coded application, to be honest. Uh, the, the layout, it, there's nothing special on it.

**[20:53](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1253s)** Uh, you have, as I've described earlier, several, um, employees of this, uh, fictional company. Um, and you can think of it like a, an intranet or a performance review application where, uh, you have all the information.

**[21:08](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1268s)** As an HR, um, employee, you have all the informations, uh, all the information about the, um, about the, the other em- uh, employees of the, the company. Uh, and you can change, for the sake of the presentation, you can change between,

**[21:24](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1284s)** uh, users, right? So what we're going to do, uh, is first, without a skill, we're going to try to implement a new, um, a new, a new view, uh, here.

**[21:36](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1296s)** We're going to implement the reports view. Essentially, this, uh, reports, uh, part of the, um, of the application is going to be, uh, is going to show, uh, both the salary, uh, and the, the average rating for the performance review of each department.

**[21:54](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1314s)** So, uh, so HR c- can be, um, can know what's, uh, uh, can have, like, an overview o- of the, of the whole company. Um, so before we start the vibe codes, 'cause, um, n- during these prese- these workshops, no one actually writes code anymore, uh, so of course, I'm going to vibe code it.

**[22:17](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1337s)** We're going to just break this, um, uh, this application down. So if we navigate to the dashboard, so nothing special to, to see. You have... It's basically the, the, the page, the first page, the main page that you, that you've seen, and then you have here the, the reports where we should

**[22:42](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1362s)** have, uh, yeah. Where you should have this

**[22:49](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1369s)** set view exists that is going to, um, uh... So I've, I prepared the back end. We're just going to, to, to create on the back end the view as a SQL view on the, the back end, on the, on the database, and then we should be able to, to see,

**[23:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1385s)** to see it on, on the application. So I've prepared, uh, pa, pa, pa, pa, where is it? Yeah. So

**[23:15](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1395s)** I've prepared the prompt, and we're going to

**[23:24](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1404s)** live test it. Fingers crossed that this work. Right. Uh, first let me navigate to, uh,

**[23:35](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1415s)** uh, pa, pa, pa, pa, pa, pa, pa, pa, pa. It's app.

**[23:43](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1423s)** Okay. Let's see. We have more control. All right. So essentially, or the ones in the back, uh, I'm just ask, uh, I'm going to ask Claude to create a department stats view, uh, that shows the head count and the average salary broken down by department.

**[24:02](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1442s)** All right? So for, uh, HR to have a full overview o- of what's going on in the, the company. So we're going to hit, hit the prompt

**[24:11](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1451s)** and wait it, wait to see what it, uh, it should come up with. Uh,

**[24:17](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1457s)** right. Um, forgot about this part. I have, um, this MCP server configured. I- if you have, uh, you actually have... Let me take

**[24:31](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1471s)** I totally jumped the, the README. Uh, if you're follow along... Sorry about this. If you follow along, if you're following along, you can follow the setup guide, uh, to, to get a, to get your application started locally.

**[24:45](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1485s)** Uh, it's essentially is going to install the, the dependence-- clone the repo, install the dependencies, start locally your, your Supabase project. You don't have to have the CLI installed, we'll be using npx to start to run it as a, um, as a binary.

**[24:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1499s)** Um, just reset the, the database state so you start from, from scratch with the seeded data, uh, and then just run, uh, the, the app, uh,

**[25:10](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1510s)** as, uh, as the running npm run dev. Uh, should be, uh, available on localhost:3000/dashboard. Um,

**[25:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1519s)** you also have-- you'll have this .mcp.json, um, file prepared. This essentially is pointing to the MCP server that we, we Supabase enable, uh, for local projects. No authentication required, so your agent should be able to just load it, uh, on demand.

**[25:38](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1538s)** This, um, uh, this MCP server expose, um, a set of tools. It's, um... I don't know how many of you have used the, the Supabase MCP server, but we-- I think we are currently have something along twenty, twenty something, twenty-nine tools, I believe, for the production one.

**[25:57](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1557s)** Uh, this one is, uh, a smaller version. Uh, it has twenty tools, but you can basically perform essentially almost a-a-any, anything that the, the, the one, uh, to connect to a remote project does.

**[26:10](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1570s)** Uh, basically lists the, the tables that you have, executes SQL, uh, straight on your database, apply migration, uh, and run the database, uh, advisors, and so forth. So essentially what it, what it, it started to do was to list my tables.

**[26:26](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1586s)** So I've asked for a view. It's going to review the, the schema that I already have implemented. So I'll let you...

**[26:35](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1595s)** And now it's going to run the apply_migration, uh, tool to create the view. So it's basically doing a schema change on my database, and it's going to create, uh, the, the view.

**[26:47](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1607s)** If we inspect the view, we're basically creating, um, create or replace a view, a department_stats, the name that we gave, uh, and we're, uh, by, um, fetching all the information, uh, from,

**[27:02](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1622s)** I think department exact- uh, or from... No, from profiles, exactly, and group by department. Okay. Oh.

**[27:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1632s)** Made a mistake. It's going to try again.

**[27:17](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1637s)** Okay. It's going to test it. It's actually something that I really like about... All right. And here's the, here's our, uh, view on the database. So, uh, we currently have it on the database.

**[27:30](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1650s)** Let's see if that's also enables on the app. Hmm.

**[27:38](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1658s)** Okay, it's not. Then let's quickly, uh, I've [whispering] created a SQL view and what's the name I gave?

**[27:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1672s)** This is the... This is essentially the, the problem with live demos,

**[27:58](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1678s)** is it usually doesn't go well at first try. Uh, with the...

**[28:06](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1686s)** I'm going to repeat the, the... [keyboard clacking]

**[28:28](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1708s)** And let's see if it, if it implements. If not, we can just run the, the SQL query for you to, to see as, uh, different users, uh, to, for you to see if everything is working, um, accordingly.

**[28:39](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1719s)** So for now, it's going to implement on the Next.js application, so we can have a nice interface to, to, to check the results. Um,

**[28:50](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1730s)** let me enable everything. Wait, let me just put on auto mode so I can continue to talk. So essentially the, the agent created the, the view,

**[29:00](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1740s)** test it, said everything is working accordingly. Uh, we should not ha-- The, the, the app was, um, the, the feature was implemented all good. Um, but we're actually going to see if it's actually-- if, if everything it's, it's good or not.

**[29:18](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1758s)** Um, so let's give it a... Let's give him some space, uh, not to pressure, not to pressure it, uh, to create the,

**[29:27](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1767s)** the, the feature. Let's, uh, just wait a bit more time.

**[29:35](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1775s)** In the meantime, if you're following along, you can also play with it, uh, change the, the layout.

**[29:46](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1786s)** I'm actually using the... using Claude Code. I don't know. Just doing the, a brief, um, survey here in the, during the workshop, how many of you are using Claude Code as well?

**[29:57](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1797s)** Oh, fairly almost everyone. Okay. Um, how many of you are using Cursor?

**[30:06](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1806s)** With Claude Code or with the plugin or... Okay. Yeah, at least one person. [chuckles]

**[30:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1812s)** Uh, we're going to have, uh, some, um, Cursor folks here, I think from Anthropic as well. Uh, OpenAI, uh, is going to be here as w- um, Gemini, of course, Google DeepMind is sponsoring the event.

**[30:25](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1825s)** So, um, we're basically going to have the whole gang here. Uh, okay. So we should be-

**[30:35](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1835s)** I'm trusting his word. All right? So it says that, uh, we should now be, uh... Have c- correctly displayed the, the department stats view. So let's see if that's actually true.

**[30:46](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1846s)** It looks like it. Yeah. So we now have these, uh, cards, uh, with the whole view of the company. So I'm logging in as Julia from HR. Uh, we can see that we have five people on the engineering team with an average salary of, uh, uh, 107K.

**[31:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1864s)** Uh, HR as well, well, only one person, w- would be Julia, and product has four people and that average salary. So, so far so good. Looks, looks okay. Let's see.

**[31:18](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1878s)** Uh, so this is like, this is sensitive information, uh, the, the, the reports, right? So the, uh, we're expecting that the other, um, the other, um, employees will not have access to it, and even the managers only have for their departments.

**[31:33](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1893s)** Let's see if that's the case. So let's navigate to Bob. Bob, uh, is the head of engineering.

**[31:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1900s)** Oh, okay. So, so Bob also can see the, the performance reviews of both, uh, uh, the, the information of both HR and product. Well, it's not, it's not that bad, right?

**[31:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1912s)** Uh, it, um... Well, it's not ideal, but, uh, at least he's a manager, right? So, uh, he should be access to privileged information anyway, and, uh, who doesn't like a, a transparent company.

**[32:03](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1923s)** Let's see if... Oh, hell, this is... Okay. Um, okay, this is, this is problematic. So we basically created a view. Uh, Claude, uh, said everything is working because as you can see, the information is here, it was created.

**[32:18](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1938s)** But, um, he missed something, uh, that his training data basically missed something, which was for pos- Postgres specifically, um, when you create a v- a new view, the,

**[32:33](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1953s)** a- and your, um, table has Row-Level Security enabled. So for those of you that know, a Row-Level Security allows t- uh, for you to define who can see the information on a spec, uh, on a specific row on a database level.

**[32:47](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1967s)** So without trusting the, the application, you can filter it directly on the, on the database. So in this case, we should be limiting the, the, the view of, uh, of the rows, uh, by user ID, right?

**[33:01](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1981s)** Uh, and the, the user role. So if a user has an employee, um, and has an employee role, he should not be, should not have access to the rows of the, uh...

**[33:11](https://www.youtube.com/watch?v=GmAQKINjv1E&t=1991s)** That don't belong to the, to them, right? Uh, we have Row-Level Security enabled. If we navigate to our Supabase, um, migrations,

**[33:24](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2004s)** you can see, uh, Row Level, that we have Row-Level Security enabled

**[33:35](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2015s)** both, uh, on profiles and on performance reviews, right?

**[33:41](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2021s)** And on a performance review should be, should be about right. Uh, right. So we have

**[33:50](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2030s)** reviewer_id equal current_setting, so it should work. Why is it not working? Well, when you create a view on Postgres, um, by default, the, the, the permission, um, it creates with the permissions or, or, or the, the credentials of the, the user that created the view and not, uh, with the, the, the credentials o- of, uh,

**[34:14](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2054s)** of the, of the table, let's say with the, the Row-Level Security. So basically, by default, it bypasses the Row-Level Security, uh, that you have in place on your... That you might have in place already on your, um, uh, on your, uh, on your table.

**[34:31](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2071s)** So for, for this to not to happen, we have to add a security_invoker. Uh, we have to use a security_invoker flag to

**[34:43](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2083s)** transfer the Row-Level Security policies or to enable the tr- the, the RLS policies on the view itself. So this is the why currently everyone can see everyone's, because the, the Row-Level Security policies were basically bypassed on the, on the view.

**[35:00](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2100s)** So, uh, for the sake of the, of the demonstration of this, uh, workshop, I've already created, um, a skill.

**[35:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2112s)** Uh, uh, I prepared the skill, uh, for, for the presentation. [clears throat]

**[35:18](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2118s)** Uh, and essentially the skill is three main po- main security points about Postgres, uh, for... That the agent should be aware of during the, the presentation. For this one specifically, I actually overfit it to the exact view that we're creating, but models right now are smart enough to, uh, generalize this and if I wanted to, to create

**[35:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2140s)** a new view, you will be able to. Uh, essentially it has to create with this flag. Uh, since Postgres, uh, version 15, this flag was enabled, and every time it's enabled the, the Row-Level, the RLS policies, uh, um, are also enabled on the, on the view.

**[35:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2159s)** Um, as you can see, it's, um, it's actually quite human readable documents. Um, mo- most of you have already written skill, so I'm not going to, uh, dive, uh, deep into, into this.

**[36:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2176s)** Um, but as you can see, we have both the title. Uh, let me just move, move this. We have the title, I called it Supabase Security. Uh, and the description, uh, uses the, the verb use.

**[36:30](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2190s)** Uh, this is, uh, an insight that I, that I got from, uh, some experiments that I've did. Using verbs, mainly the, the ver- um, the verb use, uh, increases the chances of the skill being loaded, um, at least on Claude.

**[36:46](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2206s)** I don't know- If this is default behavior for, for Claude, if he was trained to recognize the, more, more easily recognize verbs, essentially "use," uh, but I found it more efficient to...

**[36:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2219s)** If you write "use" and then the whole purpose of the, the skill, uh, in front of it. And then a regular markdown, uh, list. We have the, the view case, uh, there, but also another, uh, checklist to the points, uh, for security, um, on RLS.

**[37:18](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2238s)** So public schemas should, should have RLS enabled by default. Uh, public schemas, uh, or exposed schemas are the, the, the, the database schemas that are going to provide information for the, the application that the user can see.

**[37:32](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2252s)** So for example, the, the users table, the profiles, the performance reviews, all this information is, is going to be fetched by the front end. Uh, it's completely secured 'cause, uh, Supabase makes it secure, uh, by, by allowing you to, to fetch information on, uh, from the front end.

**[37:50](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2270s)** Uh, but the, the key part here is that if you don't enable Row Level Security, you will not have this filter on the, on the table, and you will have to rely on the application logic to, to make the, the filter.

**[38:03](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2283s)** So enabling Row Level Security at least makes it safer, uh, for, for you as the backend engineer, uh, that the... you only expose the information that you actually want from the start.

**[38:17](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2297s)** And then a couple more things that I'm not going into.

**[38:22](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2302s)** So if we, uh, we can install this skill on this project, um, by running...

**[38:31](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2311s)** Where, where do I have the command? npx, yeah.

**[38:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2317s)** Oh. So I'll be... Oh. I'll be using... Where's the skill? Okay.

**[38:50](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2330s)** I'll be using Vercel's, uh, npm package called skills. Um, curious to, to know how you guys have been packaging your skills. Have been... Have you ever used this, uh, this package?

**[39:01](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2341s)** Are you using plugins? Just... This one.

**[39:06](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2346s)** This one, yeah.

**[39:06](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2346s)** Yeah. This one, uh, mainly. Yeah, it became very popular, uh, a few months ago.

**[39:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2352s)** I, I think the only problem is it doesn't really, uh, adhere to the project boundaries. So you get like global skills and then if you want it only for your local project...

**[39:22](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2362s)** Yeah, you can install it both, uh, globally and, and on your project. Yeah. And also for multiple... as support for multiple agents. Uh, while plugins for now are still tied to the agent that is going to load them.

**[39:34](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2374s)** So Cursor has plugins, Claude Code has plugins. Um, I think other vendors has, have as well, but they're specifically distributed and made for those specific models. Uh, so we're using this one to install.

**[39:47](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2387s)** You can install any skill, uh, from a repo online that has a SKILL.md file or, or, um, you can use it to install the one locally. It will auto-detect the, um, uh, the location that you're trying to fetch from, uh, based on the format.

**[40:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2405s)** So in this case, we don't have any GitHub, we don't have any HTTP protocol there, so we have a dot, uh, slash, so it'll recognize that it's, um, uh, that it's a local one.

**[40:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2416s)** And for this, I'm going to, uh, uh, move to the main... Yeah. Okay. And on a good old-fashioned way, going to run on the Bash.

**[40:31](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2431s)** So it's going to pop, pop this up, um, ask me which agent d- do I want to install on. I'm using Claude Code, so I'm going to install it on Claude Code.

**[40:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2440s)** If you're using any other, uh, any other, um, agent harness, you can also install it, as long as it's, um, uh, it supports it. Uh, I'm going to install it on, on a project level, so it's going to g- uh, in this case, going to create a .agents folder with the skill and, uh, link it to my

**[41:00](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2460s)** .claude, uh, slash, uh, skills, uh, folder as well, so the, so Claude knows how to, where to find them. I'm going to symlink and we're ready to install. So we, if we...

**[41:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2472s)** Oh, let's not expose my key. [laughs] Uh, I'll delete... This is just for the workshop, so I'll delete it afterwards. Feel free to use my, my free credits, uh, for the time being.

**[41:23](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2483s)** But essentially, created the, the, uh, uh, .agents. Uh, where is it? Yeah. So I also have some more things that we're going to see afterwards. Uh, but the essential part, it has the skill that I've showed

**[41:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2500s)** previously. Yeah, there it is. It's the, the skill. And it also created a sim, uh, a symlink, a symbolic link to the .claude. Uh, this is how the package works.

**[41:51](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2511s)** Uh, and this, this way allows to, to Claude to either search on .agents, which is becoming the standard, or on the .claude, uh, f- folder that it has.

**[42:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2524s)** So let's see. Let's run the same prompt again on a new session. Um, let me go back to the apps demo. Yeah. And start a new session. We should have this one enabled.

**[42:20](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2540s)** Yeah, there it is. So Claude is aware of, uh, the Supabase security skill now. For you to run skills, uh, you can either, um, just run your prompt and, uh, pray that, uh, uh, Claude imports your skill, uh, based on the description that you gave.

**[42:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2560s)** Uh, you can, uh, include the keywords "use" and then the name of the, the skill that you have on the prompt, and this will, uh, almost 100% of the times load your skill.

**[42:53](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2573s)** Or if you're using Claude Code, you can just slash- And write the name of, of your skill. And this a hundred percent guarantees that Claude, we're going to import the skill.

**[43:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2585s)** So for, for our use case or for the presentation, I'm going to... 'cause I cannot afford that it doesn't load the,

**[43:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2599s)** the, the skill. Let's... Wait, I need to,

**[43:26](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2606s)** uh, I need to reset the, the database to create the,

**[43:31](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2611s)** the view again. Um, going to be a workshop, uh, and it's npx supabase db reset --yes.

**[43:50](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2630s)** I'm just resetting the, the database, applying the migrations from the, from the start. Uh, I didn't-- uh, it didn't create any, um, any, uh, migration file. Uh, he applied direct-- the, the migration directly to, to the database.

**[44:07](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2647s)** Uh, so we now should, sh- should be good to, to go. It's going to, uh, bring down the, the database, uh, and create a new one, uh, based on the schema that we defined on the migration files and the seeded data.

**[44:23](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2663s)** Yes.

**[44:25](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2665s)** On, uh, loading the skill, I think when Anthropic first presented it, the whole point was to kind of load it magically in the background based on language. And now we have still to use the slash command or the user label skills to be trans- like, still missing a bit the, the initial promise.

**[44:43](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2683s)** Have you found ways to load skills where it understands, like, the topic going on without you having to articulate it differently? Do you all understand what I'm trying to say?

**[44:56](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2696s)** Like, the whole kind of how skills get loaded kind of thing is still pretty just we want to use that specific thing rather than be like understand that we are working with security or load, or pull up security just do it when it were into that.

**[45:14](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2714s)** Yeah. That's a, that's a fair point. So the, the... Your whole question or observation it's that the initial promise of skills whenever they were presented by Anthropic were-

**[45:25](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2725s)** Have they found any ways by, you know, actually getting work into that?

**[45:29](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2729s)** Yeah. Uh, so since this is, uh, this is like on the, the agent side, right? The agent decides when to load this. Uh, the best thing that you can do without explicitly either with the slash command or the use and then the name of the skill on your prompt, uh, is for you to play and, uh, play

**[45:50](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2750s)** around with the description, uh, and run a bunch of tests either manually or, um, or automatically, uh, [clears throat] to, to check what actually works and not for the, the ones that, uh, that you're expecting, the, the, the agent to behave, right?

**[46:07](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2767s)** So you define a bunch of s- uh, scenarios where you think that the, uh, skill should be loaded and when the skill shouldn't be loaded. Um, you test it out.

**[46:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2779s)** You can test it o- on your machine, like on this scenario, I don't want the, the skill to be, to be loaded. Prompt, uh, the, the prompt, uh, on, on Claude Code, let's say, and check if the skill was loaded or not through the CLI.

**[46:32](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2792s)** Um, and then play around with the description to see w- what actually works or not. Like this-- without actually explicitly call the skill, this is the best thing that you can do to, to, to, to test, uh, if the, the skill is being loaded correctly or not.

**[46:51](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2811s)** Yeah. It-- [clears throat] we're still at the, at the very beginning of, uh, like a, a very early stage, uh, of, of skills. Even for MCP, like all, all this, um, agent stuff, it's fairly new, so we're still, we're still standardizing things.

**[47:08](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2828s)** Uh, we're still figuring out what works and what doesn't. Progressive disclosure was something that no one was talking about, uh, six months ago, and now it's fairly... It's fair to say that it's one of the north stars of, uh, uh, agent, uh, development.

**[47:23](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2843s)** Uh, so in six months from now, probably co- could be another thing. So... Or skills could be the standard, or maybe Anthropic or OpenAI or someone else found a, a more efficient way to manage the context or provide more context to the, to the agent.

**[47:39](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2859s)** Uh, so we'll see, basically. All right. So the database was, was reset.

**[47:47](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2867s)** Okay. So at least now we have the view, but we don't have the information on your database. So now we should be able to run the same prompt again, but we...

**[47:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2879s)** but with the, with the skill. So if, if we hit the prompt...

**[48:08](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2888s)** Let me see. It was quite fast, I don't think.

**[48:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2893s)** Uh, yeah, but it didn't create one. Okay, let me try another thing instead of...

**[48:24](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2904s)** Uh, instead of this, let's use to create.

**[48:36](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2916s)** Let's see if it works now. Yeah, okay. So it loaded the skill. So now at least should have the context, uh, to create, uh, the, the, the RLS, uh, or the security_invoker flag should be included, uh, uh, when creating the view.

**[48:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2932s)** Uh, and the steps should... The, the, the rest of the workflow should re- remain the same. So it, it will list my tables, right?

**[49:01](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2941s)** Exactly, identified the tables. And now if we look, if we look closely, we can see that we are, uh, we now have this, the, the flag here, uh, is going to be on the, on the migration.

**[49:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2956s)** So let's see if with the flag, uh, this is the expected result.

**[49:23](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2963s)** This is what, what happens when you vibe code a, a CLI, you know, I have the, the UI duplicated. Right. So it created the view.

**[49:33](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2973s)** We should be able to see it, but Alice shouldn't.

**[49:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2980s)** So what's happening? [chuckles] Wait. Okay. So, uh, do I have to reset? No.

**[49:51](https://www.youtube.com/watch?v=GmAQKINjv1E&t=2991s)** Hmm. Interesting. Should have another... Uh, probably... Let me just see if I have it, uh, here.

**[50:07](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3007s)** Uh, where did I put it? User add count.

**[50:19](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3019s)** I'm going to cheat here. Let's say the both [keyboard clacking]

**[50:27](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3027s)** and the employee should be able to see information [keyboard clacking]

**[50:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3040s)** and, uh. [keyboard clacking] Okay. Basically, live troubleshooting.

**[50:58](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3058s)** What is not happening? Probably from a differ- a, a different, um, policy that I've defined here. Uh, but now it's going to troubleshoot. Let's see if the, the skill actually improves the, the, the efforts here.

**[51:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3072s)** If not, I have something on my sleeve, uh, 'cause, uh, if you're not aware of, uh, Supabase basically has, um,

**[51:22](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3082s)** database advisors that you can use, uh, to try to identify early, early on identify, um, some potential vulnerabilities or, uh, schemas that are exposed, information that might be exposed, um, before you're running into, into production.

**[51:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3097s)** Um, so if, if it can't figure out by itself, I'm going to include on the skill to also run the advisors, uh, to, to check. So this is the, the main part of skills is that you can...

**[51:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3112s)** Oh, that's... You can, uh, uh, see. Well, it's a, it's a very poorly written application, let me say. Uh, it's essentially the, the main part of skills, uh, it's not if, if this specific, um, demo works or not, is that you-- the, the, the behavior changed, uh, once the, it loaded the skill, right?

**[52:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3133s)** It created with the security_invoker part. Uh, and with, with that, that just shows how powerful it is that, that you can create, um... You can change the, the behavior or, or guide the, the agent on demand basi- uh, based on the, on information that you, that you put.

**[52:31](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3151s)** You can think of the SKILL.md files as a prompt template that you can give to, to your agent. So let's just quickly troubleshoot. Oh, is it, it's even offering to apply a migration.

**[52:45](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3165s)** Let's see if it doesn't break my, my app.

**[52:49](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3169s)** All right. So it seems too complica- too complex. Anyway, going to, going to move. What was that? To a separate table.

**[53:00](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3180s)** Let's see. HR. Anyway.

**[53:07](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3187s)** Could, could you look at the context, like, uh, the /context in your, uh, just to see, like, how your context now looks like?

**[53:15](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3195s)** Good point. I have a fairly amount of skills. As you, as you can see, I've been playing around with them. I also have the, some of the pre-installed MCP servers for that c- um, that Supabase enables.

**[53:30](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3210s)** Uh, but essentially, ski-- uh, it would be more interesting if you, if I've just, um, if I've compared the, the context, uh, from before and after loading the skill.

**[53:42](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3222s)** So right now, skills take one point three, uh, thousand tokens, uh, on my context, right? Uh, as, as you saw, I have more than, than just this one, uh, skill.

**[53:54](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3234s)** But the skill was loaded, so the whole information inside SKILL.md, it was loaded to, to context. If we clear and run the context again,

**[54:07](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3247s)** the, the skill amount... So this skill is not, it's not enough to, for you to see. But as you can see, the s- the skills take quite, um, less space, uh, that, that the MCP, uh, would, uh, from

**[54:27](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3267s)** its... All right. Oh, okay. I have a newer, um, version of the Claude Code. So for those of you who are not aware of this, uh, Anthropic recently released the tool, the, the tool search tool, uh, which is a mechanism for, for Claude Code to load tools on demand.

**[54:45](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3285s)** So it doesn't load... Basically progressive disclosure, but for MCP tools, right? Um, the ke- the main difference between MC- uh, this progressive disclosure or the, the tool search tool, um, on, uh, on Claude Code and skills is that the progressive disclosure is, uh, built by design, uh, for skills.

**[55:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3305s)** So it's like already baked into the structure of the instance of the skill, while on MCP it's still not a standard for all tools. So it works for Claude Code, but for many other clients it won't.

**[55:17](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3317s)** It will just load all tools straight to your context. So, um, this is a, for now, a thing, uh, for just, um,

**[55:29](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3329s)** for, for just Claude Code. If you're interested about it, uh, we are going to have the, the founder or one of the co-founders of the MC- of MCP speaking on the 10th, so on Friday.

**[55:38](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3338s)** Um, he's going to, to give a, a brief overview of the, the MCP roadmap, um, which if it's something, if, uh, anything... If nothing changed since last week, uh, when he presented this in New York, uh, on the MCP Dev Summit, it should bring this, uh, this progressive disclosure part, uh, to, to tools to, to bring it

**[55:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3359s)** to the protocol itself. So-

**[56:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3364s)** Excuse me.

**[56:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3364s)** Yes.

**[56:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3365s)** Um, let's say that we have a very large da- database and, uh, we have to, to load, uh, in the context the schema of it, of this database because we, we have to query the database, uh, using agents.

**[56:21](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3381s)** Mm-hmm.

**[56:21](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3381s)** Okay. In your opinion, is it better to use a skill or, um, an MCP, for example, for, um, to, to load this schema but progressively?

**[56:36](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3396s)** Okay, uh-

**[56:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3397s)** Is it possible to use the skills to progressively disclo- um, uh, load the schema of this big database in your experience?

**[56:47](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3407s)** Y- yeah. Oh, yes. Okay. So, uh, uh, is your question more about h- how should we access it or the whole architecture of this, uh, pipeline to import the, the data progressively?

**[56:57](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3417s)** I j- I just want to, to ask to a, a- an agent, uh, to, to query the database and, uh, obviously, uh, uh, the agent, uh, uh, must know the, the schema of the database before...

**[57:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3433s)** Or not. [laughs]

**[57:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3436s)** Y- oh, s-

**[57:18](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3438s)** How can you teach the, the agent to, to query the database?

**[57:23](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3443s)** Hmm.

**[57:23](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3443s)** Using the skills, using the, uh, an MCP

**[57:27](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3447s)** server or something like that.

**[57:29](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3449s)** Okay.

**[57:30](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3450s)** And, uh, if you use the skills, if you decide to use the skills to, uh, to load the context of the agent with the schema of the database, is it possible to progressively load the schema within the context?

**[57:46](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3466s)** Hmm. Okay. Gotcha. Um, so l- let me break, let me break the, the situation, uh, let me break down the situation for you. Here you'll, you'll have, um, essentially two parts.

**[57:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3479s)** One is, uh, what's going to be on the, the context or what's going to be loaded and the, the specific information, uh, that you want to, to have, um, on your, on your scenario.

**[58:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3492s)** Uh, and the second part is the actual mechanism, the, the extraction mechanism that you're going to use to load the information from the database. So for the second part, to, to load the, the information from the, the database, you can either use, uh, a script, so a skill that invokes a script or an MCP tool.

**[58:31](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3511s)** Um, I would advise to use an MCP tool because you can, uh, use it. If, if you're using on production or on remote project, you don't rely on your local environment, you don't have to manage the keys, um, and the tool, it's already standardized and, uh, you already have the, the authentication baked into the protocol so the

**[58:51](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3531s)** agent never manage the, the authentication au- uh, token. It's on the... It just runs the tool, um, and, and it works for the, for it. To progressive disclosure the, the information on the database, it will...

**[59:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3544s)** You'll have to, um... You can include it on, on a skill. Yeah. Uh, you'll be using the MCP tool, so on the skill you'll probably s- state that use this tool to load.

**[59:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3556s)** And in the tool implementation, you have to enable it to not load it all at once, but progressively load it, right? So to load into chunks. Um, it might be just enough from the, the, the tool parameters.

**[59:30](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3570s)** Um, the agent should figure it out by itself that if you put a parameter called buffer, for example, should be able to load it in chunks, right? Uh, instead of the whole table.

**[59:41](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3581s)** But if you want to have 100% sure that it's going to load into chunks and use it properly, I would also package with, with a skill and describe it how, how intends to, to use this, uh, uh, this tool.

**[59:55](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3595s)** So this is actually how both skills and MCP play along together. It's the, the tool to enable this connection, this integration, and the skill to describe how to use it.

**[1:00:06](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3606s)** Yeah. This is how I, I would implement this, this type of system. Uh, thank you for, for the, for the question. Uh, and it got me the opportunity to, to basically talk about, uh, how, how to use both m- skills and MCP and not put it, uh, uh, one against e- each other.

**[1:00:23](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3623s)** Um, so now as I promised, we should be moving on. Um, I'll have to t- to give it more time, uh, to, to figure out, uh, 'cause I've... I basically during the, the workshop, uh, when I was preparing the workshop, I've, I gave it a bunch of vulnerabilities.

**[1:00:39](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3639s)** So if I just kept it simple in that one, the demo should pro- would probably work. Um, since I have more vulnerabilities, uh, exposed that I, if I had time, I would, um, try to solve it.

**[1:00:51](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3651s)** Uh, it didn't for, for the moment. But, uh, uh, but you c- you, you saw on both, uh, scenarios that the first one didn't have the security, uh, flag, security_invoker flag, and the second one had.

**[1:01:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3664s)** So at least we can, um- In-- We, we can imply that the, the, the skill was doing something. It, uh, the agent saw the information on the skill. It, it, it merged with the system prompt or stored it near, near the system prompt and, um, changed the behavior accordingly.

**[1:01:26](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3686s)** Uh, to test this... So if you want to move this, um, this part, the, the skill into production, right? So it works on your machine. It's a, it's a tale older than time that it's working on my machine, but I don't know if it's going to work on your agents, on your machine, uh, on your, um, environment.

**[1:01:45](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3705s)** So to have this, uh, to, to test this or to automate this testing and f- with this, we can unlock having a pipeline, for example. If you change, uh, one thing on your skill, uh, how can you reliably tell that it's, uh, it keeps doing what you're expecting, didn't break the previous flow?

**[1:02:03](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3723s)** So if I, uh, change one of the checklists, how can I ensure that the, the other ones were still working, right? So for th- this is where evals, um, could step in.

**[1:02:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3736s)** So, uh, evaluations, it's a very broad term. You can basically evaluate anything. Since this is a Markdown file, it's a free text file, you can evaluate basically anything. Uh, so it's f- um, fairly difficult for you to-- The most difficult part to create evals, I would say, is actually coming up with the scenarios, 'cause you would first

**[1:02:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3757s)** have to, to know what's the expected behavior, uh, of your, of your agents. Um, so coming up with representative, actually good s- scenarios that represent a fairly amount, that cover a fairly amount of, uh, use cases that you want to, to build are the most difficult.

**[1:02:55](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3775s)** Um, and there's still not a standardized structure to create evaluations. You can use, um, you can test it, um, or i- by importing a, a bunch of prompts and expected outputs, uh, from a CSV file, from a JSON file.

**[1:03:13](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3793s)** You can use tools, uh, like Braintrust or Langfuse to test its, uh, um, and to, to have a, uh, an analytics and an observ-observability layer on top of it.

**[1:03:24](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3804s)** Uh, for this presentation, I followed the, um, I followed the, what Agent Skills, uh, open standard defines as, uh, to, to design the, the test cases. So if you're not aware of this website, this is the landing page of the Agent Skills Open Standard, uh, to try to standardize what a, a skill is and how it should

**[1:03:48](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3828s)** behave. And they basically propose a very simple structure, local way to test the, the skills organized by... You'll have an eval.json that essentially has

**[1:04:03](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3843s)** a set of evals, so a, an array of ev- uh, of eval scenarios. Um, you'll put the prompt that you're going to give the agent, the expected output from the agent.

**[1:04:14](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3854s)** Uh, this is only if you have an LLM-as-a-judge. Uh, this is a technique used for non-deterministic evaluation. You, you would have, instead of a human, you can give the outputs o- of a, of a vel- an evaluation run, uh, to another LLM, say it-- define a su- a success criteria, and let the, the LLM who's, who's doing

**[1:04:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3877s)** the, uh, whose role is, is to judge in this case, that's why it's called LLM-as-a-judge, uh, to give it a grade, basically. So this is one part that you can automate on your evaluations for non-deterministic, uh, workflows.

**[1:04:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3892s)** You can either assert if a tool was called, or you can give the, the results to an LLM and non-deterministically try to, uh, get the, the agents to, to grade the, the performance of the other agents.

**[1:05:05](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3905s)** So you basically have agents evaluating agents. Um, so I followed this,

**[1:05:11](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3911s)** this structure. I gave the same, um, the same input here, right? Uh, so the, the agent that is going to run this evaluation is going to get the same input that we, that we had.

**[1:05:25](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3925s)** The expected output, it's that the security_invoker, uh, it's true, so it's, it's present on the, um, on the app. Uh, sorry, on the view. And I have, and then I have a bunch of, uh, assertions that, in this case, um,

**[1:05:39](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3939s)** uh, I'll, I'm going to check it, uh, um, deterministically, right? I prepared a Python script that ess- essentially just resets the, the state of the database. So we, we ensure that, uh, since we're running this locally and not on, uh, isolated container, like a Docker container, for example, uh, we have to make sure that the systems always

**[1:06:04](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3964s)** starts, uh, from the same ground. So I'm going to reset the, the app. Uh, if you want to, to run the, the evaluations as well, you have to pick your own Anthropic key, uh, create, copy this.

**[1:06:17](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3977s)** You can follow the, the README inside the, the Supabase security. Uh, here you'll have how to set this up. Um, but then I, I will run the, uh, the Claude Code CLI on it, uh, I think it's on print mode or...

**[1:06:33](https://www.youtube.com/watch?v=GmAQKINjv1E&t=3993s)** I can't remember what it, what they're called. But essentially, like we, uh, I will run it as a binary, headless. Um, so the agent will receive the, um, the, the prompts that are, that's on the evaluation, uh, as the task to perform.

**[1:06:50](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4010s)** And I'm also going to, to give the condition. Uh, we're going to test two conditions, one with the skill and another w-without it.

**[1:07:00](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4020s)** And essentially, so for you to, to see when the condition... Run Claude. This is where the Claude Code will run. And if the condition is with skill, we're going to load the SKILL.md into the, the, the system prompt, right?

**[1:07:16](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4036s)** Um- If you, if you would actually li- uh, would like to mimic the behavior, you would run this on the Docker container. You will put the agent skills, uh, on the .claude/skills, um, directory inside of a Docker container and let organically let the, uh, Claude Code, uh, find them and use them.

**[1:07:37](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4057s)** Uh, for, for this presentation, this is a very simple setup. I've just basically appended to, to the system prompt. So, [humming]

**[1:07:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4072s)** so we're going to run the evaluations. Uh, do I have the other... Yes, I do. Okay. I think we run it on the

**[1:08:06](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4086s)** database. [murmuring] It was not finding the...

**[1:08:24](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4104s)** How is it not finding the, the skill for Supabase? Uh, no. [lips smack] No. Okay.

**[1:08:36](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4116s)** Oh, um, I have... Wait. I know what's going on. I have the,

**[1:08:41](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4121s)** the wrong name. Let me change it. All right. So we started by running with the skill. So the first result that we should get, uh, is the, um, the with the skill.

**[1:09:00](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4140s)** It stopped. Now it's running without it, and then we're going to compare it. This will output a workspace iteration one, um, folder, and we can compare it both the outputs of, uh, with the skill and without it.

**[1:09:18](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4158s)** Uh, while the without skill is loading, let's just quickly inspect what, what the, uh, with skill, uh, output gave. Um, and essentially you can see that it created this, uh, the, the view with the security_invoker.

**[1:09:32](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4172s)** And then we have this grading.json file with a bunch of information, like the, the assertions that we, we've put on the eval-- we've set on the eval.json. Uh, we have them here, and we can see

**[1:09:46](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4186s)** that for this one, graded as the f- as failing even though that created. Where is it? Not found. [lips smack]

**[1:09:58](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4198s)** Uh, the view has security certainty. Oh. Okay. I'm actually evaluating something wrong. So the problem here now it's, uh, with the... Yeah, with the skill, uh,

**[1:10:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4212s)** view. So since, uh, I was expecting this to, to create an pg_class, uh, reloptions instead of just inspecting the, the view, it's giving me that, uh, it failed.

**[1:10:25](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4225s)** But the key part... Has it finished? It's not finished.

**[1:10:34](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4234s)** Still running, take a long time. Could be... Okay.

**[1:10:43](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4243s)** And now we can inspect. Okay. So, uh, this is actually good, good insight. So, um, with these results, this is the, the tricky part of, uh, of writing evals.

**[1:10:59](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4259s)** Um, so as the, uh, as like normal tests, uh, y- the results will depend on how you implement them, right? It's ju- just code. Uh, so if you're evaluating something wrong or some-- or not the, the expected behavior, you're going to have wrong results.

**[1:11:17](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4277s)** It might not be because the, the system is, uh, is not working. So, uh, we've tested manually and see that with the skill it created with the security, um, the, the security flag, we can actually just inspect it here with the skill created.

**[1:11:32](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4292s)** Let's see if, if on this one. Surprisingly, this time it did. It's a non-deterministic, um, non-deterministic behavior of, of Claude. Um,

**[1:11:44](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4304s)** but since I was evaluating something wrong, right, uh, I was expecting it to create the... or, or inspecting, uh, the, um, a meta schema to check if the, the, the view, the, um, the security_invoker was there or not, instead of just inspecting the view directly.

**[1:12:02](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4322s)** Um, the results came a bit off. So it said that with the skill it failed, and with

**[1:12:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4332s)** the, um, without the skill it, it passed. So, and if, if we inspect the both outputs, they're basically the same. So with this ju- just to show you how tricky it is to, to write evals because it's...

**[1:12:28](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4348s)** Although this can happen on, uh, with the, with the regular, uh, tests, um, it's easier to catch because the, the output is deterministic, right? It's just code. Um, here, if you're handing to, to an LLM to evaluate, it can, uh, sometimes hallucinate.

**[1:12:46](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4366s)** So to finish, uh, 'cause we're also almost running out of time.

**[1:12:53](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4373s)** To sum up the, the structure, this is the one that they recommend. Uh, I find it very easy to implement to, to getting start with. Uh, later on you can move on to more, um, complex, uh, s- uh, evaluation scenarios like running on a Docker or in a sandbox, uh, to guarantee that, uh, you get a, a

**[1:13:14](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4394s)** fresh environment, uh, with just one skill that you're testing on your set. Um- But essentially is y- you would just put two conditions with and without the skill, compare the results and see, uh, run, run them on the harness, the agent harness that you would like, and compare the results, uh, out there.

**[1:13:33](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4413s)** This is basically your very first, uh, evaluation pipeline to, to test the skill automatically.

**[1:13:40](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4420s)** From my end, that's all. I hope you find, you found this, uh, workshop useful to, to, uh, get your skills leveled up and ready to productions. I'm going... As I said in the beginning, I'm going to give, uh, a keynote tomorrow.

**[1:13:55](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4435s)** A keynote, no. A talk tomorrow about how we've implemented, uh, uh, and created the, the Supabase skill for the product itself, how we're keeping it main- maintainable while ensuring that provides value, and how we're, uh, testing it, uh, into production.

**[1:14:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4452s)** Thank you. [clapping] Anyone has, uh, any doubts, questions? I'll, I'll also be... Yeah.

**[1:14:23](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4463s)** Uh, so I have a question about, uh, like the number of skills that you typically install on your environment. Because with this progressive disclosure, it seems like we can basically keep adding different skills and the agent will automatically, um, basically...

**[1:14:42](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4482s)** The agent will automatically find them. Uh, do you have any recommendation on how many skills to have, or is there any limit, or we should just basically keep adding, uh, and it will magically work?

**[1:14:58](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4498s)** Yeah. Uh, I, I'm probably not the best person to talk about this 'cause, uh, it's easy for, for you to, um, get into this rabbit hole or j- of just like...

**[1:15:07](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4507s)** Especially when you're experimenting getting a bunch of skills as you, as you saw. I had plenty of them, um, installed globally and, um, I think it's fair to say that I don't use them all, uh, on a daily basis.

**[1:15:20](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4520s)** Um, but it depends if, if you're using them on your local machine, I think it's pretty, um, it's going to be pretty easy for you to, um, get this messy, uh, environment where, where you have, uh, all of them installed or most of them installed.

**[1:15:38](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4538s)** Um, for loc- for your local environment, I wouldn't... For now, since it's all very experiment, in my personal opinion, I would not, uh, constrain myself on like, um, space management or context management about this.

**[1:15:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4552s)** The progressive disclo- disclosure, it's a very powerful thing that you can explore in this case. You... Sure, if you have skills that you don't use, uh, you're going to have them, uh, fill your context window, but the descriptions are so small that you can afford to not delete them if you don't want to.

**[1:16:09](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4569s)** Uh, into production, treat them as, um, any artifact that you would have on your CI. Uh, so keep it clean. Uh, into production, into your CI, um, I would keep them only the, the exact skills that you're, that you're using in that specific case.

**[1:16:27](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4587s)** Yeah. Uh, another piece of information that I, that I could give you on the production part is that it's now more and more common for you to, uh, also export skills or make skills available on your repos, um, as like a- another piece of documentation.

**[1:16:43](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4603s)** So treat it, treat skills that you put into production as actual document, as you would treat documentation. So it's important for you to keep them updated, uh, included on your...

**[1:16:53](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4613s)** include the, the updates workflow on your CLAUDE.md or on your AGENTS.md so y- you make sure that if anything changes, um, you will change the s- the, the skill as well, like you would do on, on the documentation if a feature or a workflow changes.

**[1:17:09](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4629s)** Um, y- from time to time, you can also create a w- um, a job to, to check if the skill, uh, is still, uh, running a fair workflow. Uh, if somehow you could check if the, the skill have been loaded by your users, um, i- in a...

**[1:17:28](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4648s)** If, if it haven't been loaded by a sk- by your users for a long time, w- does it still make sense to have it there? Um, so yeah, th- this is basically the, the piece of advice that I could give you for skills into productions based on my experience.

**[1:17:43](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4663s)** Uh, for the rest of it, you'll have to come to the, to the talk tomorrow to learn how we're putting it into production on Supabase.

**[1:17:52](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4672s)** Any more questions? I'm going to be around throughout the, the whole event, so if you catch me, um, if you, if you c- if we cross paths, feel free to, to ask me anything.

**[1:18:03](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4683s)** Tell me about what you're building. Love to see. If it's with Supabase, even more thrilled to hear about it. Um, and from my end, once again, thank you very much.

**[1:18:12](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4692s)** You've been lovely today. For, uh, 9:00 a.m., pretty co- good energy. Uh, so just from my end, enjoy the, the rest of the, the conference and we'll see you around.

**[1:18:22](https://www.youtube.com/watch?v=GmAQKINjv1E&t=4702s)** Thank you. [clapping] [outro jingle]
