---
title: "Windsurf everywhere, doing everything, all at once - Kevin Hou, Windsurf"
video_id: "JVuNPL5QO8Q"
url: "https://www.youtube.com/watch?v=JVuNPL5QO8Q"
upload_date: "2025-06-23"
date_precision: "exact"
duration: "16:03"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2645
---

# Windsurf everywhere, doing everything, all at once - Kevin Hou, Windsurf

[Watch on YouTube](https://www.youtube.com/watch?v=JVuNPL5QO8Q) · uploaded 2025-06-23 · 16:03 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/JVuNPL5QO8Q-windsurf-everywhere-doing-everything-all-at-once))

## Transcript

**[00:00](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=0s)** [upbeat music] Hello. [audience applauding]

**[00:18](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=18s)** How we doing? All right. How's the-- How's the energy level? We're [laughs]

**[00:25](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=25s)** good. Good. Yes. Let's go, let's go. Two more, two more. My name is Kevin. I lead product at Windsurf, and I'm super excited to be back here. Thank you so much, swyx and Ben.

**[00:35](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=35s)** It's always a pleasure to come back to AI Engineer World's Fair.

**[00:39](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=39s)** The velocity of our industry right now is incredible. It's like being on a kite on the ocean, and we're really excited to see where the winds are taking us.

**[00:50](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=50s)** A year ago, we didn't have Windsurf. People were coding with autocomplete. No one had heard of an agent. And now the Windsurf editor is being used by millions and millions of people all around the world.

**[01:03](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=63s)** And hopefully, this is a larger number than last time. How many people have heard of Windsurf, and how many people have used Windsurf?

**[01:11](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=71s)** Uh. [laughs] Good numbers, good numbers. We gotta, we gotta improve that.

**[01:17](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=77s)** And Windsurf itself has changed immensely in the last six months since its launch in November. We retired the name Codeium because we decided to catch this new wave,

**[01:27](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=87s)** which is, by the way, what we call our next generation innovations in the product. We call them waves. And in case you missed it, we are now ten waves in.

**[01:36](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=96s)** And some of the key waves we've been really excited about: web search, MCP support, auto-generated memories-- Oh, I was supposed to do that. Auto-generated memories, deploys, and parallel agents, to name just a few.

**[01:51](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=111s)** And as the waves keep growing, as do the number of people that have discovered and integrated Windsurf into their work-- daily workflows. To this day, we are generating about ninety million lines of code every single day,

**[02:04](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=124s)** and that equates to around a thousand-- over a thousand messages sent every single minute. But today is not about growth. I'm not gonna sit here and tell you about the numbers.

**[02:14](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=134s)** I'm gonna tell you about the why. Why do people feel connected to the Windsurf editor?

**[02:20](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=140s)** And I know no AI company really wants to disclose its secrets, but I had to come up with some content.

**[02:26](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=146s)** So today I'm gonna let you in on one of ours.

**[02:30](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=150s)** Our secret sauce is a shared timeline between the human and the AI, and this is what makes people feel like we're reading their minds.

**[02:40](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=160s)** And now everything you do as a software engineer can be thought of on this shared timeline. So if we rewind way back to the dark days, this is pre-autocomplete when everyone knew how to write a for loop.

**[02:50](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=170s)** You had to do everything. You had to edit files, you had to type every single character. Imagine that. But then once services like Copilot, like Codeium, they launched and devs got really excited.

**[03:02](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=182s)** They started seeing a small percentage of their code being written by AI, and we started to abstract and accelerate the number of small edits, small actions that we would do for a user.

**[03:12](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=192s)** And in late twenty-twenty-four, with the advent of Windsurf's agent and the launch of the Windsurf editor, we saw that we could do more and more for the user. We started being able to edit multiple files at once, perform background research across thousands and thousands of files, and execute terminal commands directly inside the editor.

**[03:32](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=212s)** But at Windsurf, we're in the business of trying to change how software gets created, and this means that the timeline is actually a little bit more complicated. It needs to handle actions taken outside of just the IDE.

**[03:47](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=227s)** And so given how much of a developer's workflow happens outside of the editor, what does this mean for Windsurf?

**[03:55](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=235s)** First, Windsurf is going to be everywhere. Specifically, Windsurf will need to be able to read and ingest context from every single source that a developer uses.

**[04:08](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=248s)** And if we zoom out and think about what makes you all software engineers successful, there are a couple of different categories. The first of which, coding related. File reads, running terminal commands, seeing your history, even, you know, which tabs you have open inside of your editor.

**[04:23](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=263s)** This all informs how to generate the correct code. But it goes beyond that. There's external sources, things like going onto GitHub and viewing a past history of commits. Maybe looking at a PR that is doing something similar to the feature you're about to implement.

**[04:37](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=277s)** Doing online searches, web searches, looking at documentation.

**[04:42](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=282s)** And then there's the third category, and this is where it gets a little bit interesting. It's called meta learning. It's the idea of what separates a junior engineer from a senior engineer from a staff engineer.

**[04:53](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=293s)** These are the organizational best practices, the engineering preferences that all get encoded into what makes good code.

**[05:02](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=302s)** And so if we think about what this means in practice, let's say that we are going to build a new page on a data viz dashboard. Let's walk through step by step.

**[05:09](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=309s)** So first, you would probably start in Slack, as all good things start from Slack. You'll build context looking at a bunch of maybe customer requests. Maybe you'll have some internal messages.

**[05:18](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=318s)** You'll collect that context, and you'll start planning. And this means you're gonna be in Google Docs. You're gonna be writing design docs, probably working on some infrastructure designs. You're gonna be tracking tickets inside of Jira.

**[05:29](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=329s)** And then you might have a designer who's actually working in Figma in parallel, putting together all this material. And then finally, the fun part, or at least this is my favorite part, which is the actual writing of the code, and hopefully you use something like Windsurf to do so.

**[05:42](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=342s)** But you're not done from there. Once your code complete, you still have to open the PR. You gotta get reviews. You gotta merge into main. You gotta deploy SEO, analytics.

**[05:50](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=350s)** The list goes on and on and on.

**[05:53](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=353s)** And this is really why we've built what we've built. Because we know that for you, it's extremely important that we can fetch context from your Google Docs, that we can read your Figma files.

**[06:04](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=364s)** And that we can one-click connect to any MCP service so that you can access your information in things like Notion, Linear, Stripe, and countless others. And we've spent the last ten waves making sure that Windsurf can be ubiquitous.

**[06:19](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=379s)** But we know that's also not enough. We know it's not enough just to read. We need to be able to do and write everything. We need to be able to do it all for you.

**[06:30](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=390s)** And so the AI has to take action on a wide variety of surfaces beyond just the coding surface in order to accomplish what a human software engineer would do.

**[06:40](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=400s)** And so this doesn't mean just write code. This means interacting with third-party services, provisioning API keys, writing design docs, PRDs, wireframing, testing, and the list could go on and on and on.

**[06:53](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=413s)** And so for the last six months, we've oriented ourselves around how do we do everything.

**[06:59](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=419s)** And if we go back to this concrete example of building a new web app,

**[07:04](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=424s)** where do we start? We start by running codebase-relevant terminal commands. This is something that we launched right at the advent of Windsurf. And what's really cool about what we can do here is that we can intelligently decide which commands we want to run automatically and which ones we want to wait and ask for explicit user for

**[07:20](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=440s)** approval. Next, you'll open up Windsurf browser previews, which allows you to iterate from there. It allows you to visually iterate with the agent so that Windsurf can take control of Chrome just like you would, inspecting DOM elements, looking at your JS console, being able to do what a web developer would do.

**[07:39](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=459s)** And so now you could say our app is code complete. We'll use the GitHub MCP to open up a pull request, and we can use context from your other PRs to be able to inform the description and inform the test plan.

**[07:52](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=472s)** And code review is still a necessary part of any software company. And so we launched Windsurf Reviews, which can automatically leave comments and suggest changes asynchronously so that you can be confident that the code that hits main is production ready.

**[08:09](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=489s)** And so now that your code is merged, you'll want to be able to deploy. And so we also released a one-click service to Netlify so that you can use Windsurf's custom tool integrations to actually just in one click, the agent will deploy what you have to the live web.

**[08:26](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=506s)** And so as you can see, we've really built the ability for Windsurf to read everything that you can and do everything, or almost everything, that a software engineer can.

**[08:37](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=517s)** So then you might ask, what's next? It's only inevitable that Windsurf will be on all the time, working for you even when you don't know it.

**[08:49](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=529s)** We pioneered the agentic human-in-the-loop synchronous workflows back when we released Windsurf in twenty twenty-four. And today, timelines are eighty to ninety percent agent, ten to twenty percent human. But we're trying to build towards a future that gets to ninety-nine percent agent and one percent human.

**[09:08](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=548s)** We only want to ask the user for final approval. And as more and more of these timelines and workflows become AI-powered, it becomes possible to have Windsurf working for you at all times, not only as you type and use auto-complete and tab, but also in the background, researching when you're working, fully in parallel, only asking you to

**[09:28](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=568s)** approve. And we want to build this future where you can code anytime. You can write software at any time. This includes your bed. This includes the toilet. When you're on the bus.

**[09:40](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=580s)** Voice-activated Alexa. The possibilities are endless. And so now that we've defined the problem, it's a little bit more structured. You could say, "All right, we'll throw GPT, we'll throw Gemini at this timeline problem."

**[09:53](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=593s)** But then from there, where do we go? How do we improve? And specifically, how is Windsurf able to tackle this problem of the timeline?

**[10:02](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=602s)** And if we take a step back, this really doesn't look like we're writing code anymore. This looks significantly more complicated than your average competitive programming question.

**[10:14](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=614s)** Windsurf wants to revolutionize the way that software gets built. It's not just how code gets written. We are solving a broader set of tasks than just code. And while the industry focuses heavily on things like SWE-bench, we know that the future is not going to be tokens in, tokens out.

**[10:31](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=631s)** Software engineering workflows are going to be much messier than this. It means that you have to be able to pick up tasks mid-workflow, you have to be able to deal with messy codebase states mid-commit, and you will have to work with tools that are outside of the editor.

**[10:46](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=646s)** And so we have to be able to ingest and perform over this broad set of actions on this timeline to keep our users in the flow. We have to be able to open up PRs.

**[10:56](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=656s)** We have to know when to access analytics. We need to know how to debug your CI/CD all by itself. And this problem starts to look really, really different from what people are evaling on.

**[11:07](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=667s)** And because we have our own representation of this timeline, we needed a different system to be able to handle these types of actions than what the off-the-shelf frontier models could give us.

**[11:18](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=678s)** And so where are we going with this?

**[11:21](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=681s)** The realization of this is our brand-new software engineering model called SWE-1. We realized ourselves that we could actually dream bigger and build the best software engineering model that we could.

**[11:33](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=693s)** SWE-1 is trained to handle software engineering workflows, not just purely code generation. And we use two main offline eval benchmarks. The first one, end-to-s-- end-to-end task benchmark. This is basically tackling pull requests.

**[11:48](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=708s)** This is saying, given an intent, given the starting point of a code base, how do we get to the end and pass all the unit tests? Familiar pattern.

**[11:55](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=715s)** The second one is where it gets a little bit more interesting. This is what we call a conversational SWE task benchmark. And this is how well the model can assist when it's being dropped into an existing user conversation or a partially completed task.

**[12:10](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=730s)** And so this actually r- lends itself very nicely to the Windsurf paradigm, right? Because we're not going cleanly from start to end, we're assisting and helping you along the way mid-timeline.

**[12:20](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=740s)** And so it results in this blended score of helpfulness, efficiency, and correctness, and really tests the model's ability to seamlessly integrate into the Windsurf style of working.

**[12:31](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=751s)** And this initial performance really gives us a lot of confidence in SWE-1's architecture, specifically how we've been able to train for software engineering workflows. And we've been able to achier- achieve near frontier model results at the fraction of the cost and with a significantly smaller team.

**[12:51](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=771s)** And one of Windsurf's greatest strengths, of course, is in the value of community: real software engineers doing real work, giving real feedback. And what we found is that SWE-1, it's in the little dropdown for the models, it's right up there with the rest of the frontier models.

**[13:06](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=786s)** People are choosing SWE-1 because it recognizes how they do work, not necessarily how to generate code, and it's contributing actually an even higher frequency than models like 3.7 and 3.5.

**[13:22](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=802s)** Windsurf builds at the frontier so that our users can build more with the best technology. We learn from our failure modes so that we can iterate from there. And what does this start to look like?

**[13:35](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=815s)** Dare I say it, a data flywheel. We ship the best product. Devs and non-devs use that product to level up as a skill multiplier or as a skill enabler.

**[13:46](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=826s)** Users then help us find the frontier. They use things like thumbs up, thumbs down, accept, reject, constantly informing us not of what the SWE-bench frontier is, but what is the software engineering frontier.

**[14:00](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=840s)** What tools are missing? Which workflows are repeated? Where does the product fall short?

**[14:07](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=847s)** And we take those insights, and we build at this frontier.

**[14:12](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=852s)** We train a better model. We build more tools. We improve our agentic harness. We improve our memories, our checkpointing, with the goal of being everywhere, doing anything.

**[14:25](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=865s)** And we will repeat this cycle. We will be shipping, finding the frontier, building at the margin, and repeating. And what gets me really personally excited about this is SWE-1 is really an example of this in action.

**[14:39](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=879s)** We have a very small team, significantly fewer resources than the larger companies, and we were able to achieve near frontier model quality results with SWE-1.

**[14:50](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=890s)** And even more so, this is really a demonstration of what it means to build AI products in 2025. It demands this harmony of model, data, and application, where the application is actually mimicking the user behavior that you want to replicate inside of your model.

**[15:11](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=911s)** And this is how Windsurf will be everywhere, doing everything all at once.

**[15:19](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=919s)** Thank you so much for listening. [laughs] And I won't give you any promises, but someone made a profit.

**[15:36](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=936s)** Um, but in all seriousness, thank you so much for listening. I want to make sure that every engineer out there is using the best possible tools. So please give Windsurf a try today, and we are also hiring across a number of different roles.

**[15:48](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=948s)** We have a booth downstairs, so please come join us. Help make this future a reality.

**[15:55](https://www.youtube.com/watch?v=JVuNPL5QO8Q&t=955s)** Thank you. [clapping] [upbeat music]
