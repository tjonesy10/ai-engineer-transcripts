---
title: "BDD, ADR, PRD, WTF: Capturing Decisions for Humans and AI Alike — Michal Cichra, Safe Intelligence"
video_id: "504PvfXou5Y"
url: "https://www.youtube.com/watch?v=504PvfXou5Y"
upload_date: "2026-06-03"
date_precision: "exact"
duration: "12:49"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1871
---

# BDD, ADR, PRD, WTF: Capturing Decisions for Humans and AI Alike — Michal Cichra, Safe Intelligence

[Watch on YouTube](https://www.youtube.com/watch?v=504PvfXou5Y) · uploaded 2026-06-03 · 12:49 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/504PvfXou5Y-bdd-adr-prd-wtf-capturing-decisions-humans))

## Transcript

**[00:00](https://www.youtube.com/watch?v=504PvfXou5Y&t=0s)** [upbeat music] Hi, I'm Michal.

**[00:16](https://www.youtube.com/watch?v=504PvfXou5Y&t=16s)** Uh, welcome to Capturing Decisions for Humans and AI Alike.

**[00:22](https://www.youtube.com/watch?v=504PvfXou5Y&t=22s)** Yesterday, with a team from Safe Intelligence, we have released Pact.27, a new product to test agents. Before that, I was in Microsoft, Red Hat, and spent ten years working on a single product.

**[00:35](https://www.youtube.com/watch?v=504PvfXou5Y&t=35s)** The consistency problems we face with AI and the story of capturing decisions show up in every product I have seen, and these notes are distilled from that experience. And you can find me at the booth.

**[00:48](https://www.youtube.com/watch?v=504PvfXou5Y&t=48s)** Um, so BDD, PRD, ADR, like this lot of acronyms, uh, why does any of it matter? So let's unpack it from the end.

**[00:59](https://www.youtube.com/watch?v=504PvfXou5Y&t=59s)** You probably know this story. Uh, I hope it's not an urban legend, uh, but scientists put five monkeys in a cage with bananas on a ladder,

**[01:07](https://www.youtube.com/watch?v=504PvfXou5Y&t=67s)** then gave them a cold shower every time a monkey tried to get a banana.

**[01:11](https://www.youtube.com/watch?v=504PvfXou5Y&t=71s)** Other monkeys beaten up the poor fella. Then they replaced the monkeys one by one, and none of the originals remained, and yet they have beaten up every monkey that tried to climb the ladder, not knowing why.

**[01:26](https://www.youtube.com/watch?v=504PvfXou5Y&t=86s)** So humans and LLMs, they suffer from the same trait: limited context. People forget. LLMs, context compacts. Humans leave. LLMs have no memory. After a while of operating a product, the team starts asking, "Why do we have this flow?

**[01:44](https://www.youtube.com/watch?v=504PvfXou5Y&t=104s)** What is the goal of this feature? Why is this code shaped like that? Why-- where does this belong?" And you might not have the founding engineer available to answer.

**[01:56](https://www.youtube.com/watch?v=504PvfXou5Y&t=116s)** And these problems show in every org, uh, maybe with AI much sooner than they used to.

**[02:03](https://www.youtube.com/watch?v=504PvfXou5Y&t=123s)** So ADR is Architecture Decision Record. It records why you do something and how you enforce it or how you wanna do that. And you can cover examples by reference docs and code snippets.

**[02:18](https://www.youtube.com/watch?v=504PvfXou5Y&t=138s)** For example, we split code in layers to prevent N+1 queries. We enforce that split by linting imports in modules. And we also enforce reading from database, returns, um, plain shapes instead of ORM objects, so we cannot, um, cannot make these, uh, these queries and to prevent duplication.

**[02:38](https://www.youtube.com/watch?v=504PvfXou5Y&t=158s)** And also linting it by module imports and another like fifty ADRs that define the architecture of the product.

**[02:47](https://www.youtube.com/watch?v=504PvfXou5Y&t=167s)** There is not a single format that, that you need to use. It's just a concept. Um, it's a text, so there is no specific, uh, way how to enforce it.

**[02:58](https://www.youtube.com/watch?v=504PvfXou5Y&t=178s)** You still need a tool to enforce it. But the tool will tell you that this is the rule, why are you doing this, and how are you supposed to fix it.

**[03:08](https://www.youtube.com/watch?v=504PvfXou5Y&t=188s)** Then the agent will go and try to find this document, why this reason exists, and more information about how to fix it. Also, you can define, like, which files it actually concerns to, like, is it some Python files or some folders, and how you actually enforce it.

**[03:26](https://www.youtube.com/watch?v=504PvfXou5Y&t=206s)** PRD is a Product Requirements Document, uh, that's something lighter. When you're building a feature, you describe why that thing exists and what problems it solves and how user goes through the app to actually interact with it.

**[03:41](https://www.youtube.com/watch?v=504PvfXou5Y&t=221s)** What's the journey through the application. It can be very light. It doesn't need to be really long and exhaustive, like a massive document. Uh, you can just capture why the problem and the goal and the journey that connects them.

**[03:57](https://www.youtube.com/watch?v=504PvfXou5Y&t=237s)** And it's not just for the agents, but also for you six weeks from now when you forget why you did that.

**[04:07](https://www.youtube.com/watch?v=504PvfXou5Y&t=247s)** Now BDD, um, it's a Behavior-Driven Development. You have probably seen Spec-Driven Development lately, uh, but if you practiced it, uh, you might have suffered the same thing as me.

**[04:21](https://www.youtube.com/watch?v=504PvfXou5Y&t=261s)** How do you validate that the product actually adheres to the spec? It's a markdown document. You describe how it's supposed to work, but how do you know it actually works like that?

**[04:31](https://www.youtube.com/watch?v=504PvfXou5Y&t=271s)** One thing harder than reading an AI code is reading AI tests. Um, so what if you had an intermediate layer that actually describes how the product behaves in a human language?

**[04:46](https://www.youtube.com/watch?v=504PvfXou5Y&t=286s)** And BDD is not new and shiny, but it's, it can be executable and readable,

**[04:52](https://www.youtube.com/watch?v=504PvfXou5Y&t=292s)** so enter Cucumber. It's almost forgotten, suddenly useful again. It's definitely easier to review than your average test.

**[05:02](https://www.youtube.com/watch?v=504PvfXou5Y&t=302s)** You can connect scenarios directly to your PRDs and critical user journeys. It can be readable, executable, and it closes the loop that a Spec-Driven Development leaves open.

**[05:15](https://www.youtube.com/watch?v=504PvfXou5Y&t=315s)** These rules, uh, these specs are later parsed by steps, and they are executed as code. But what you can do is that you can actually write and read these, and you can review these, and you can understand these.

**[05:30](https://www.youtube.com/watch?v=504PvfXou5Y&t=330s)** The language is on you. It doesn't need to be, um, enforced. Like, you-- There are multiple ways how to write these, uh, these features. And

**[05:43](https://www.youtube.com/watch?v=504PvfXou5Y&t=343s)** that's it. But they describe how you're supposed to go through the application, why this thing exists, and how it runs. And similarly, they can refer back to all the documents that you have about why things exist.

**[06:00](https://www.youtube.com/watch?v=504PvfXou5Y&t=360s)** So, and as a bonus, making consistent UIs with agents is just another level of hard. Like design system and pattern library are the way to build consistent UIs. Like that was the way before AI, and it is the way now.

**[06:18](https://www.youtube.com/watch?v=504PvfXou5Y&t=378s)** So you document your language. You say, for example, "A primary button is this and that. It is blue, it has this shape, it has this color, and it's this size."

**[06:26](https://www.youtube.com/watch?v=504PvfXou5Y&t=386s)** And you say your rules. You say, "We will have only one primary button visible on a site at any, on a, on, on a page at any point in time."

**[06:35](https://www.youtube.com/watch?v=504PvfXou5Y&t=395s)** And then you can enforce these rules. Similarly, you define components and patterns. So for example, if you have multiple colors of these buttons and multiple states, you define components and you define previews, and you demonstrate how they work, and you create snippets of previews so you can actually see them, and the agents can see them.

**[06:57](https://www.youtube.com/watch?v=504PvfXou5Y&t=417s)** And then you can go and review and like, "Do these actually adhere to the principles that I have? Do they adhere to the visuals?" And then you reuse them.

**[07:04](https://www.youtube.com/watch?v=504PvfXou5Y&t=424s)** As with code, you build these from the ground up, from small pieces into bigger ones. You compose them, and you reuse them. Otherwise, it's, uh, chaos, like with the code.

**[07:18](https://www.youtube.com/watch?v=504PvfXou5Y&t=438s)** So cool. These are cool ideas, but how to actually enforce this?

**[07:25](https://www.youtube.com/watch?v=504PvfXou5Y&t=445s)** So my team and agents stick with it. How do I keep it consistent? Well, with the loop.

**[07:32](https://www.youtube.com/watch?v=504PvfXou5Y&t=452s)** So you probably have heard about closing the loop, reinforcement loop, the harness, how to remind the agent of their rules and how to follow them.

**[07:44](https://www.youtube.com/watch?v=504PvfXou5Y&t=464s)** So our loop is simple. It is Git hooks, skills, CI, and linters, and bunch of other checks. Agent's goal is to deliver a pull request, and they, to do that, they need to use Git.

**[07:59](https://www.youtube.com/watch?v=504PvfXou5Y&t=479s)** So we use Git hooks, Git hooks to run predefined tasks, and these tasks are later executed on a CI. They are the same tasks that they are executed as, as hooks.

**[08:09](https://www.youtube.com/watch?v=504PvfXou5Y&t=489s)** If, for example, agents would get lazy and not wanna execute them or skip them, then they get caught.

**[08:14](https://www.youtube.com/watch?v=504PvfXou5Y&t=494s)** And we include linting, formatting, type checking, code duplication, architecture checks, document li- linting, everything that's, that's possible.

**[08:23](https://www.youtube.com/watch?v=504PvfXou5Y&t=503s)** So there was a time where code reviews were about style and tabs and spaces, and there is no space for that anymore. All these things are not for discussion.

**[08:33](https://www.youtube.com/watch?v=504PvfXou5Y&t=513s)** They are rules, and they are enforced, and they are automated because there is no space for discussion about these anymore. It's more about the high level concepts.

**[08:43](https://www.youtube.com/watch?v=504PvfXou5Y&t=523s)** What you cannot find, you cannot enforce. So for example, we enforce architecture of the product and of the code. We separate modules, um, and their imports, so what you can use from where.

**[09:00](https://www.youtube.com/watch?v=504PvfXou5Y&t=540s)** For example, our end-to-end BDD test suite cannot access database, so we forbid from accessing any module that could access database and basically force the module to, the modules to operate without database and really use only the browser features of the application.

**[09:16](https://www.youtube.com/watch?v=504PvfXou5Y&t=556s)** Similarly, in the product itself, we enforce we cannot talk to database from rendering templates, so we know that there are no N+1 queries ever. We just define ways to prevent these problems from happening ever.

**[09:30](https://www.youtube.com/watch?v=504PvfXou5Y&t=570s)** You cannot keep finding them. You need to prevent them entirely.

**[09:36](https://www.youtube.com/watch?v=504PvfXou5Y&t=576s)** Then the com-- the agent tries to commit it and push it, and they get feedback on the commit and get rejected, and they get linked back to the document, and they go read it and fix it and iterate.

**[09:50](https://www.youtube.com/watch?v=504PvfXou5Y&t=590s)** So there are some drawbacks. Um, it is... Oh, sorry, it's not drawbacks. Um, so this loop is generic, uh, this loop where they do some work, they, they push it, and they get feedback, and they iterate.

**[10:04](https://www.youtube.com/watch?v=504PvfXou5Y&t=604s)** But the loop can be multiple things, right? Like sometimes you're working on a product feature, sometimes you're working on a UI, sometimes you're working on more backendish sh- like backendish things.

**[10:14](https://www.youtube.com/watch?v=504PvfXou5Y&t=614s)** So that loop is the same, but what changes is the focus of the loop. So we have different skills. Uh, there is ADR that whenever there is an ADR mentioned, the agent will look up ADRs, how to operate with them, uh, how to find code that affect, that's affected by these ADRs.

**[10:32](https://www.youtube.com/watch?v=504PvfXou5Y&t=632s)** For PRD the same. For w- for UI loop, we actually skip bunch of checks and rather force it to iterate in a browser quickly.

**[10:42](https://www.youtube.com/watch?v=504PvfXou5Y&t=642s)** And test skill that actually identifies tests to run based on code coverage and file changes, so we run just the focus part of the suite and not the entire suite.

**[10:53](https://www.youtube.com/watch?v=504PvfXou5Y&t=653s)** And some goal execution to actually keep decisions that the model made so we can review them later. But all of these provide focus in the loop, but the loop stays, stays the same.

**[11:04](https://www.youtube.com/watch?v=504PvfXou5Y&t=664s)** There are drawbacks. Uh, it is very context heavy. Like you can run out of half of the context, uh, in, um, starting the research. Um, but I have no fear of context compacts like this actually for like last half year actually works, I think.

**[11:22](https://www.youtube.com/watch?v=504PvfXou5Y&t=682s)** So in my sessions, there are twenty, fifty context compacts, and it's, it's okay because the important things survive, and the agent will always look them up again. So and that's the goal anyway, right?

**[11:37](https://www.youtube.com/watch?v=504PvfXou5Y&t=697s)** Like you want to have multiple hour sessions with a clear goal that agent can operate autonomously with the rules that you define. So that's the goal anyway, like.

**[11:48](https://www.youtube.com/watch?v=504PvfXou5Y&t=708s)** So there are decisions that you can record. There are parts of the product that you can describe why these exist. There is, um, Cucumber or BDD that can have executable specifications that you can actually rev-- read and review and understand.

**[12:08](https://www.youtube.com/watch?v=504PvfXou5Y&t=728s)** Design systems can help you to build consistent UI from components and, um, again, enforce it. That, for example, there are no inline styles anywhere else. And you employ harness to loop it all together.

**[12:24](https://www.youtube.com/watch?v=504PvfXou5Y&t=744s)** So may the spec be with you. That's it. [applause] [outro jingle]
