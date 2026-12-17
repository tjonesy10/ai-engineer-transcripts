---
title: "[Workshop] AI Pipelines and Agents in Pure TypeScript with Mastra.ai — Nick Nisi, Zack Proser"
video_id: "FWlRHPZWyHE"
url: "https://www.youtube.com/watch?v=FWlRHPZWyHE"
upload_date: "2025-07-12"
date_precision: "exact"
duration: "1:51:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 17748
---

# [Workshop] AI Pipelines and Agents in Pure TypeScript with Mastra.ai — Nick Nisi, Zack Proser

[Watch on YouTube](https://www.youtube.com/watch?v=FWlRHPZWyHE) · uploaded 2025-07-12 · 1:51:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/FWlRHPZWyHE-ai-pipelines-agents-in-pure-typescript-mastra))

## Transcript

**[00:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=0s)** [upbeat music] All right, should we get going?

**[00:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=16s)** Let's do it.

**[00:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=16s)** All right. Welcome, everyone. Uh, this is AI pipelines and agents in pure TypeScript with Mastra.ai.

**[00:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=24s)** Uh, today's mission, do you wanna talk?

**[00:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=25s)** Sure. Um, so what we're gonna do today is we're gonna build an AI-powered meme generator, and, uh, yes, that's humorous. Sounds like a toy, but the patterns that we're gonna use here, uh, both with the Mastra framework and in terms of using TypeScript to build a production agent, are the same patterns that, that we've used and that

**[00:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=40s)** you can use, um, to deploy to production with, uh, AI applications. Um, so the rough format that we're gonna follow here is we're gonna do, like, a twenty-minute intros and concept just to make sure everyone's level set.

**[00:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=50s)** Feel free to, you know, stop us, ask questions, and then, um, the majority of the, the time this workshop is gonna be spent coding, uh, together, um, collaboratively, and then we'll have about ten minutes wrap up and Q&A, and a, a little fun demo for you at the end to get some swag.

**[01:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=63s)** Yep. And, uh, yeah. W-- So this is a true workshop format. Uh, we'll be building together. If you have questions, uh, reach out to us. We're happy to help.

**[01:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=71s)** And, uh, just so you can get kinda a head start on it, if you go to Workshop AI agents with Mastra, s-- uh, the Slack channel in the AI engineer Slack, all the materials are in the pinned link there, and we can have discussions there as well continuing. [clears throat]

**[01:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=86s)** Uh, so we work at a company called WorkOS. Um, we build developer tools and make enterprise features happy-- uh, enterprise developers happy with easy-to-use tools like SSO and SAML, directory sync, audit logs, fine-grained auth.

**[01:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=98s)** Uh, and we're really getting into AI, uh, and securing your AI, uh, things like securing your MCP, attaching identity to those agents so that they can act on your behalf and know who you are.

**[01:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=108s)** Yep. Um, another good way to think about WorkOS is if you-- Like, let's say Nick and I built the ultimate app this weekend, we're ready to go sell it, and then the first time we, we demo it to somebody, they say, "Can you give us a single sign-on for our two thousand users over here and a different

**[01:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=119s)** path over here?" Um, so then we would go and buy WorkOS or use WorkOS, drop the JavaScript in, and we would have those features, uh, ready to sell.

**[02:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=128s)** Uh, so my name's Nick Nisi. I'm developer experience at WorkOS. Uh, I'm also a host on the dysfunctional.fm podcast, formerly JS Party. Any JS Party listeners ever?

**[02:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=138s)** Yep.

**[02:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=139s)** Nice. Um, uh, I also do conference MC, MCing and speaking. Um, I'll be at Squiggle Conf MCing that, uh, which is a dev tools focus conference in Boston later this year.

**[02:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=150s)** Uh, I'm also a TypeScript en-enthusiast, as you'll see. I'm a Vim user, by the way, and I'm Nick Nisi everywhere.

**[02:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=157s)** Hey, everyone, I'm Zach. I'm really excited to be here with you all. I've mostly been an application and infrastructure developer, uh, my career, but for the last two years, I've really been focused on GenAI, uh, MLOps, and then retrieval augmented, uh, generation pipelines or RAG pipelines.

**[02:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=170s)** So, um, yeah, really excited to be here and building with you today.

**[02:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=177s)** Uh, okay. So what is Mastra? Um, I'll, I'll just embarrass, uh, two folks quickly and just point out that we have some core Mastra team members here, so this is very exciting.

**[03:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=184s)** So you'll not only be able to get some assistance from us, hopefully, but also, uh, from the Mastra core team for any questions that go over our heads. Mastra is a framework, um, and so it's a framework for building, you know, production AI applications in an agentic manner.

**[03:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=197s)** And these are the components that we're all going to learn and get hands-on with today in this workshop and understand very well by the time we leave here. So we're gonna build workflows.

**[03:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=204s)** Just think of them as, um, composable and typed pipelines, which are very exciting. Uh, tools that you can optionally use, uh, and give to agents. Agents are like the interfaces that we're chatting with.

**[03:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=214s)** Um, they're the ideal interface for humans to work with. And then, uh, the Mastra framework does some incredibly cool things o-out of the box with batteries included that we'll see.

**[03:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=222s)** Um, so not just, you know, a playground that makes it super easy to debug everything, but built-in persistence, memory, observability, and even, um, evaluations that you can determine over time how healthy your pipeline is, which is critical for, you know, successfully deploying an AI application in production.

**[03:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=238s)** Yep. And we'll be, we'll be focusing on, uh, pieces of this. We don't have time in two hours to go over everything, but there's a lot of really cool tools in there.

**[04:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=245s)** Uh, so we're gonna be focusing on some core concepts for the, uh, example app that we're building, um, and we'll kind of understand some of those building blocks as we get going.

**[04:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=255s)** Cool. So let's start off, uh, what are workflows? Um, workflows are composable pipelines. So the way that I think about this is I map it in my head mentally to if a coworker says, "I just keep on having to go scrape the site and download people that look interesting and look up their info and then take an

**[04:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=268s)** image and then write an email." You know, that sounds to me like a, a workflow, right? It's a pipeline of discrete steps. You want them to happen in a certain order.

**[04:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=275s)** And as we can begin to see with this example code on the screen, you can even have control over transforms that happen in the middle of your pipeline. So the idea is you're chaining multiple steps together to get some work done.

**[04:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=286s)** You can pass data between steps. And then very importantly, because as we know, LLMs are incredibly powerful, but they're non-deterministic. And so how do we rely on their output?

**[04:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=295s)** How do we coerce their output into something that we can actually build against dependably? That's, uh, where we're going to validate inputs with Zod, but we're also going to learn how Zod can even coerce, uh, at runtime and then handle error grace-- uh, errors gracefully.

**[05:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=309s)** But really, the key i-idea here is that workflows are a discrete set of ta-- uh, steps to get a task done.

**[05:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=316s)** Yep. And the, the API is very similar. Uh, it reminds me of, like, RxJS, like very similar. You're starting with one thing and then doing something and then mapping to something else and then doing something else, uh, and running through all of that to give a little bit of determinism to the, the call of all of these

**[05:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=331s)** tools as they're being called by your agent or some other tool.

**[05:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=337s)** Um, and speaking of tools, uh, tools are just functions that agents can call. Uh, they can give you things like file system access, API calls, database queries, uh, custom business logic.

**[05:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=346s)** If you've used MCP, uh, MCP calls tools, and, uh, so that's like a really cool thing. It gives the, the LLM abi-- the ability to act on your behalf or to read in data that it doesn't just inherently know from its latent space, uh, so that it can do more things and be more powerful for you.

**[06:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=364s)** Yep.

**[06:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=366s)** One-

**[06:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=366s)** Absolutely. I have to say that, you know, we, we think of like, uh, AI systems getting better the more data and context they have access to. And, and one of the things that MCP is really excellent at doing is, is giving-- granting context to Claude, to OpenAI, uh, that it normally wouldn't have, and that's not in its

**[06:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=380s)** training data.

**[06:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=381s)** Yep. And one note for today's workshop, we did build everything using tools, uh, but then we switched as we brought in an agent, uh, to call, and we had the agent call a workflow rather than the tools independently.

**[06:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=392s)** So we wanted to touch on them there. There's something powerful that you should look into on your own, uh, and figure out your use case for them. But we didn't really use them in, uh, the final version of this workshop.

**[06:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=404s)** Um, and then finally, what are agents? So w- we've all probably seen and used the chatbot, um, type demos, but, you know, the way that we're thinking of agents, uh, these days is really that they're kind of an ideal human interface.

**[06:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=414s)** So if I set up a workflow that's a deterministic set of steps to get some discrete task done for my colleague, let's say that my colleague is in a hurry, or they're busy, or they're doing this while they're on the phone, or they're not technical, then a chatbot can be an ideal interface for that human colleague, right?

**[07:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=429s)** Because they can describe their problem or their issue, what they need with natural language, and then the system can be smart enough to actually do what they want. And so this is the core-- this is a very, uh, core kind of pattern that we're seeing in, in a lot of, um, AI applications, and so we're actually going

**[07:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=444s)** to build this and understand this here. So after we create our workflow, we'll create an agent, and we'll grant that agent the ability to call the workflow.

**[07:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=451s)** Yep. And agents was something that when I first heard of them, like, it-- like in a lot of these things, like the, the naming adds more confusion than is really necessary.

**[07:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=460s)** And we spent like an hour on the phone call, and I kept being like, "But what is an agent? What is-- how is that anything beyond just a simple prompt?"

**[07:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=466s)** And it's really like the marriage of that prompt plus the workflows or the tools that it can use, uh, to do things in a specialized way.

**[07:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=473s)** Yeah. The other way I think of it is like if, you know, in the past, maybe five, ten years ago, you might have written deterministic-- more deterministic software. W- with agents, you're expecting that the system overall can kind of interpolate or can understand, introspect what's the state, and then make a decision, um, in like a graph sense

**[08:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=489s)** of we need to actually go here. So, um, that's the other piece that you'll hear when you're discussing agentic systems.

**[08:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=494s)** Yep. Cool. Uh, another thing, MCP or Model Context Protocol. I told you I'd show you how to spell it. Um, this is a way for you to-- It's an open standard for a way to bring like universal plug-ins or these tools to AI agents so that they can be called.

**[08:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=510s)** Uh, this was really developed, uh, by Anthropic, and you can use it easily in Claude Code, uh, among other places like Cursor, um, Windsurf, I think.

**[08:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=519s)** Yeah.

**[08:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=519s)** Uh, and even OpenAI is, is, uh, adopting these tools as well. So it's really a nice, easy-to-use API that these tools know how to use and call.

**[08:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=527s)** And to also make it concrete, like you-- So you work on the DX team at WorkOS. You're constantly crushing a ton of, of bugs in all various SDKs, and you use Claude Desktop, right?

**[08:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=536s)** Yep.

**[08:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=536s)** And so like what changed the day that you enabled the, the GitHub MCP server for Claude Desktop?

**[09:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=541s)** Yeah. The GitHub MCP server was the one that really like made me understand what MCP is doing because I was like, "Why do I wanna do this? How is this different than just like having access to GitHub and, and, you know, calling all of that?"

**[09:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=551s)** But it's really an easy way for me to have a conversation with Claude and for it to bring in the context that it needs based on the tool-- the, uh, issue that I'm working on.

**[09:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=560s)** For example, if you have a, an issue on a, a GitHub repo, I can just say, "Hey, can you check out that issue and tell me, uh, you know, here's my example app.

**[09:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=567s)** Tell me how I might reproduce this." And it can like go figure that out, pull in the comments, understand what's going on, link out to other repos or other examples from there, and then, uh, look at my example repo and tell me how to, um, to make that change.

**[09:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=584s)** Cool. [clears throat]

**[09:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=586s)** Speaking of MCPs, uh, we built a l- a fun little demo called mcp.shop. You can go there now, and you can use MCP to order a shirt, and it's the only way that you can order this shirt.

**[09:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=597s)** And for the low, low price of zero dollars, you can get an MCP shirt. The, the point is you just have to use the MCP. So it's just a fun demo to, to try out MCP-

**[10:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=605s)** Yeah

**[10:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=605s)** ... play with it. You can add it-- Uh, it has instructions for adding it into Claude or into any of the, um, MCP servers-- uh, sorry, MCP clients that support it.

**[10:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=614s)** Yep. Totally. Uh, also mention that recently-- So MCP is, you know, one of the protocols that's really hot right now in, in the AI space. Um, and a lot of folks are, are taking notice.

**[10:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=624s)** We recently had an MCP night, and it was at the Exploratorium. It was a ton of fun. We, we blew out like the capacity of the event, um, and we had people like lined up around the block, which we didn't expect.

**[10:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=634s)** Um, we're almost certainly going to do something like this again soon. So, uh, be sure to follow us if you wanna hear about it. Um, and yeah, we'd love to see you there in the future.

**[10:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=642s)** Yeah.

**[10:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=645s)** All right. Um, what we're gonna actually build today though, to, to get into it, is the AI meme generator. Um, so we're going to-- Uh, if you imagine the input to this is going to be you venting any random frustration, workplace frustration, frustration with your colleagues or boss, um, into the pipeline, and, uh, the workflow will process

**[11:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=662s)** your frustration. Um, it's going to find the best base meme that already exists that would be ideal or might be humorous. It's going to think about how to, um, actually edit and, and create new captions, and it's going to publish a new meme at a stable URL that's, uh, available for you.

**[11:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=677s)** And again, I just mentioned like this is a toy. We've got two hours. It's a quick demonstration. But the patterns that you see here and the Mastra framework are, are definitely, you know, AI, um, production ready.

**[11:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=686s)** Uh, we'll use OpenAI just for the understanding, and Imgflip is the only other API involved here, which you can get free, uh, username and keys for that, and there's information in the workshop.md file for that.

**[11:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=696s)** Yep. Yeah, and it's a really fun demo just to kinda showcase some of the tooling that you can do with Mastra, uh, and how easy it is to really get all of this going, but also not just to get your, your tools going, but to test them very easily along the way.

**[11:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=710s)** So we can start with just like a single step in a workflow and test that without an agent, and then we can test the agent independent too. And we can do all of this and not have to have like a full picture, uh, to understand how it's going to work, but kind of iterate along the way.

**[12:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=723s)** And the tooling that Mastra provides is just super nice. It's why we love it. We're also huge fans of TypeScript, which makes it awesome as well. And so yeah, it's just nice and easy.

**[12:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=732s)** Yep, absolutely. Okay, this is the way that we've structured this, uh, workshop. And so, you know, we weren't really sure the level that everyone's coming in at, and some folks are experts, and some folks are just getting started.

**[12:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=743s)** So, uh, it's self-paced learning, and you can go at the speed that you wanna go. If you wanna go and fly all the way through it, you're free to do that.

**[12:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=750s)** workshop.md in that repo is the entirety of this course, and so you can kind of follow along that way. And then we also created, uh, Git branch checkpoints for you.

**[12:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=759s)** So in case, for example, you're to fall behind, uh, you get stuck on something, and then we get to phase two, you can also skip to phase two and stay, stay with everybody just by, you know, Git checking out the right branch.

**[12:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=769s)** Um, if you get on s-- uh, if you get stuck at any point, we're here to help, so please raise your hand. We'll come around.

**[12:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=773s)** Come to the mics.

**[12:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=773s)** And then if you-- Yeah, if you have questions that other folks likely have or might benefit from in the future, please be sure to come up to a mic and, uh, we'll make sure that your question is heard.

**[13:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=783s)** Uh, and then, you know, the other way we're thinking about this, this workshop is, again, it's, it's a-- anyone can read online, we can all talk online anytime, but we're actually here in person today.

**[13:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=790s)** So, you know, please shout out questions and raise your hand and ask us things you wanna know. Um, we feel that understanding is more important than completing stuff here, and it's okay to explore, so.

**[13:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=800s)** Yeah. We're all very new to this. This is all very new stuff, very new tools, and it's very cool. It's also changing every single week, so it's, uh, it's fun, like, snapshot in time to play with this stuff.

**[13:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=811s)** Um, and if you have, uh... L-like you said, you, you don't have to finish it. Uh, we do have the whole workshop.md that you can follow step by step all the way through to the end, uh, and then those, those branches to, um, to get us there.

**[13:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=823s)** And if you just look at the main branch, that's the completed version, but it's more fun to build along the way.

**[13:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=829s)** So with that, let's get started. Um, like I said, everything is in the, uh, workshop AI agents with Mastra channel on Slack. So if you're in there, uh, you can go grab it.

**[13:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=839s)** There's also, uh, the Git clone command right there to grab the repo, and, uh, we can get started with that. Um, just go to the step slash step zero branch.

**[14:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=848s)** That has everything kind of as a baseline to start from, uh, and then you can npm install from there and get going with the workshop.md. So here, I think we can stop and, uh, you, you can get started.

**[14:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=860s)** We'll give you some time to build, um, but if there are any questions, um, please come to the mics, and we'd be happy to continue the chat.

**[14:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=869s)** I had a quick question.

**[14:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=870s)** Yeah.

**[14:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=870s)** Um, so the-- Before you, you showed the example of an agent-

**[14:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=873s)** Uh-huh

**[14:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=873s)** ... and it had workflows. That's kinda different from what I'm used to seeing in these, like, agent SDKs where they usually have tools.

**[14:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=880s)** Mm-hmm.

**[14:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=880s)** So is the workflow kind of like a tool that I can use or?

**[14:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=883s)** Yeah, I mean, to-- I feel like, correct me if I'm wrong here, I feel to some degree that, like, the createTool and createStep APIs are s- are somewhat similar.

**[14:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=889s)** And it-- in my mind, at least right now, it's sort of like an organizational preference. Like, if I have a simple, um, use case, and there might be three different tools, and I want the agent to decide the right time to call those tools, I might create three separate mostly fun-- essentially functions, name them tools, grant them

**[15:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=905s)** to the agent, and then start chatting with the agent and ask for things and let the LLM determine at runtime which, which ones to call. The difference is with the workflow is I'm saying, "I always want you to proceed in exactly this sequence with these steps and these transforms."

**[15:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=918s)** And then you can also, in Mastra at least, you can optionally grant an agent the ability to call that workflow. So-- And then also in my conversation recently with, with Sam, that's kind of like, you know, these are, these are various tools that you can build up and, and kind of assemble into the exact, uh, paradigm that

**[15:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=932s)** you need.

**[15:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=933s)** Can you do both tools and workflows? Like-

**[15:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=936s)** I think so. Yeah, you can grant-- 'cause, uh, it's bas-- like, you're, you're passing, like, this giant gi-- uh, J-JSON object to the agent saying you can call these tools, and you can call these workflows.

**[15:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=944s)** And then-

**[15:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=944s)** Cool

**[15:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=945s)** ... the tricky part is, like, if you give something a hundred tools and then ask an LLM, like, "You've got a hundred tools. Let's, like, go to Disneyland," I don't know exactly what we're gonna get out of that. [laughs]

**[15:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=954s)** But that's where, like, the determinism of a, of a pipeline can be-- of a workflow can be beneficial.

**[15:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=959s)** Cool. Thanks.

**[15:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=959s)** Thanks. Great question. Um, anybody wanna raise their hand? Any, uh, and there's no shame here, anyone having difficulties getting started, um, need help with that?

**[16:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=970s)** Initial permission issues. Should we expect some of that or no?

**[16:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=973s)** No, not at all. Uh, what's the permission issue? I, I'll come by.

**[16:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=978s)** Uh, yeah, the repo should be fully public.

**[16:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=980s)** Yep.

**[16:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=980s)** Um, so should be able to clone that.

**[16:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=985s)** While Zach's doing that, I will also bring up the, um, Mastra docs, um, because these are-- Oops. These are wonderful. Uh, they're really easy to go through. But also, as, uh, Zach and I were working, we, uh, discovered something that was actually really [laughs] awesome, and that is the MCP doc server.

**[16:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1004s)** Um, once I installed this, things like, uh, my tooling got a lot smarter and knew how to work with Mastra, and it made things way easier. Uh, so if you get stuck or if not, and you wanna see MCP in action, I would recommend installing, uh, the Mastra tools for your IDE.

**[17:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1022s)** I installed it into Claude Code and into, um, Claude Desktop and played with it in both, and it immediately knew a lot easier.

**[17:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1031s)** Okay. Gotcha. You-- Can you clone with HTTPS?

**[17:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1035s)** Hmm?

**[17:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1035s)** Can you clone, um, not over SSH? Try the HTTPS.

**[17:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1045s)** What's missing?

**[17:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1046s)** Um, so if you, if you go back to the repo, uh, look at the GitHub repo, like in the browser, it should have a different option.

**[17:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1054s)** Oh, you found it. Yeah.

**[17:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1056s)** So what do I do?

**[17:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1057s)** Um, so go to github.com WorkOS, and then mastra-agents. You have to change that from a colon to a forward slash.

**[17:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1065s)** So, like, grab this whole-- Grab everything after the ampersand.

**[17:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1071s)** There's no ampersand.

**[17:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1073s)** At the at, sorry. Yeah. Grab everything after that.

**[17:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1075s)** Yeah. And then go up here. And so, uh, make-- But you gotta change the URL to do HTTPS.

**[18:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1084s)** And then github.com. Yep, and then change... Yep, hit that.

**[18:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1091s)** Sorry, I'm having trouble seeing it.

**[18:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1093s)** Oh. You know what?

**[18:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1095s)** Oh, that's why. [laughs] Thank you. Um, it searched for that URL instead of going directly. So make that, uh, HTTPS. And then change this from a colon to a forward slash, and then get rid of that final .git.

**[18:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1106s)** That should go. Okay, now this will be up there.

**[18:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1115s)** And then the local should have that option in it. [whispering]

**[19:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1154s)** We need to pop an HTTPS version of the GitHub repo because people are getting confused and they don't have SSH configured on their work laptops.

**[19:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1161s)** Got it.

**[19:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1162s)** And no one knows how to get to repo browser.

**[19:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1164s)** Yeah. Anybody else, uh, any setup issues or

**[19:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1171s)** everyone, everyone good?

**[19:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1175s)** I'll post the HTTPS clone command in the-

**[19:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1179s)** Yeah, thanks.

**[19:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1180s)** Uh, in the Slack as well.

**[19:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1181s)** Yeah. In case anyone's having trouble with, um, SSH clone 'cause you're on a work laptop, we'll, uh, put in the instructions for HTTPS too.

**[19:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1197s)** Do you wanna do like a time, a timer?

**[19:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1199s)** What's that?

**[20:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1200s)** Do you wanna do like a timer set? Like a-

**[20:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1203s)** Oh, yeah, we're doing it. We're ahead by five minutes. Cool.

**[20:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1212s)** All right, we're gonna do about five more minutes set up. Um, feel free to raise your hand if you have an issue. Yeah.

**[20:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1217s)** Connection is pretty bad, so just [static] yeah.

**[20:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1220s)** Oh, sorry. What's that?

**[20:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1222s)** The connection is pretty bad.

**[20:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1224s)** Oh.

**[20:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1225s)** Also-

**[20:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1225s)** The Wi-Fi's bad.

**[20:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1226s)** The, yeah, the comment is the, the Wi-Fi is bad. Uh, I wish we could do something about that. [laughs]

**[20:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1231s)** Sorry. Sorry. Yes.

**[20:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1233s)** Classic conference Wi-Fi.

**[20:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1239s)** For Claude Code.

**[20:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1240s)** For Claude Code, yeah. Um, you-- If you open Claude Code, you just need that. You still need that, like, JSON object, I think. I mean, that's what I use for my fancy client.

**[20:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1248s)** But it should, uh, yeah.

**[20:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1251s)** All right,

**[21:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1267s)** sixty-five

**[22:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1328s)** or so. Sixty-five.

**[22:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1329s)** Seventy-four.

**[24:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1459s)** Gonna do about two and a half minutes until we move on.

**[24:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1463s)** Anybody have any issues? Everyone good?

**[24:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1465s)** Still slow.

**[24:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1467s)** Slow internet still? Okay.

**[24:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1468s)** Yeah.

**[24:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1470s)** All right.

**[24:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1470s)** We can give more time. We got-

**[24:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1472s)** We'll do a queuing system. Everyone turn off their Wi-Fi, one person download packages [laughing] move to the right

**[24:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1477s)** Put it on a flash drive, and then we'll pass it around.

**[24:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1479s)** Yeah, that's, that'd be kind of sneakernet. [laughing]

**[24:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1483s)** Um, the repo, the repo is seventy-seven percent cloned.

**[24:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1485s)** Nice.

**[24:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1486s)** Oh. [laughs]

**[24:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1486s)** Yeah. Let's get in there.

**[24:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1487s)** This guy clones. [laughing]

**[24:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1492s)** We will-- We, we can get more time.

**[24:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1494s)** Excellent. These are great numbers. [laughing]

**[25:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1503s)** The end goal of this first step is really just seeing the playground, and we'll kinda show that here in a minute.

**[25:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1508s)** Yeah.

**[25:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1508s)** Um, but it's-- there's not gonna be any tools or agents or anything yet.

**[25:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1511s)** Yeah.

**[25:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1511s)** And we'll build those out. Uh, but it's just seeing kind of what Mastra gives you right out of the box so that you have everything you need to get going fast.

**[25:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1520s)** Absolutely.

**[25:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1524s)** Let's go. Let's go sixty.

**[25:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1526s)** Question.

**[25:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1527s)** Go to sixty.

**[25:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1528s)** Yes.

**[25:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1529s)** Why, why Mastra compared to all the other frameworks?

**[25:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1531s)** Oh, I can tell you why I'm excited about it.

**[25:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1533s)** Why? Tell me about it.

**[25:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1534s)** So the first couple of things I heard were pure TypeScript, right? And I'm already kind of bought into that with-- I like compilers finding my errors before I ship them.

**[25:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1541s)** Um, then there's, uh, the Vercel AI SDK that the, I think that the team wisely chose to build upon. Um, my experience with that has been excellent. It's kind of mind-bending to kind of wrap my head around.

**[25:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1551s)** But the idea that I can multiplex between any LLM provider, I mean, when, when GPT-4o came out, I shipped a two-character change in a PR, and my entire pipeline got way smarter.

**[26:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1562s)** And that was the day where I was like, this, this SDK. Then I found out that the, you know, Mastra came out, and it was like Vercel AI SDK and, uh, pure TypeScript.

**[26:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1572s)** And, uh, I can tell you that there's a ton of stuff that they put in there, like including evals that are just, uh, baked in. So that's one of OpenAI's own recommendations about the right way to deploy agents at, at enterprise and at scale, uh, is to start with a evaluated pipeline.

**[26:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1587s)** Um, and I can also-- I can tell you from working in like vector database companies too, that that's-- people that are actually in prod are, are using evaluations to determine the health of their pipeline and the health of each individual generation.

**[26:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1597s)** And Mastra has those baked in, so it's like import and then, like, also evaluate my pipeline. And then finally, so it's like because of that, um, then it's on the Vercel AI SDK, then being able to deploy it quickly, um, and then have a good experience that way too.

**[26:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1612s)** And, and honestly, what we'll see just in the, the local, uh, playground was pretty great. Um-

**[26:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1616s)** Okay.

**[26:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1617s)** Yeah.

**[26:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1617s)** Cool.

**[26:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1617s)** Very complete in my, in my experience. Like, every-everything has issues, but that was the experience I've had with it so far.

**[27:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1623s)** And real quick.

**[27:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1623s)** Yeah.

**[27:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1624s)** Uh, I think that for me, like, TypeScript's moving fast with that. I still don't have to figure out what pip is, so it's prolonging that. [laughing]

**[27:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1632s)** It's prolonging that. [laughing]

**[27:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1634s)** Um, but also, like, we had-- How many of you have had these, like, come to AI moments within your company? Like a big, "Hey, we're gonna have everybody-

**[27:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1642s)** Yeah. Everyone getting that-

**[27:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1642s)** "We're gonna work hard with AI."

**[27:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1643s)** "We're all doing AI now-

**[27:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1644s)** Yeah

**[27:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1644s)** "... whether you like it or not."

**[27:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1645s)** That Shopify post came out, and then, like, we had it, uh, my wife's company's had it. Like, everybody that I've talked to, like, "Oh, we're, we're gonna have this meeting where we're gonna do everything with AI.

**[27:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1654s)** We're gonna see how AI can, you know, solve every problem in every domain." And, um, after we had that, we did, like, an open workshop thing, and we had, uh, like, immediately, we showed Mastra, and then we had, like, ten people-

**[27:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1668s)** Ten. Ten engineers, yeah

**[27:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1669s)** ... just, like, start going off with ten individual demos, and it was just like [snap] fast.

**[27:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1672s)** Mastra. And then 'cause they successfully built the exact workflow they were looking to build. And so then for me, the reason I'm the most excited about that piece of it is that I think it's an ideal platform for internal tooling.

**[28:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1681s)** I think all of us are rapidly experimenting with this stuff. And, you know, do I wanna live in a world where Nick's writing bespoke LLM scripts while I'm sleeping, and I wake up and I'm like, "What is this spaghetti mess?"

**[28:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1690s)** And he has to do the same with my cr-- you know, crap? Or are we all using-

**[28:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1693s)** Spaghetti. [laughs]

**[28:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1694s)** Yeah, that. Or are we all using, like, you know, an actual framework that we can agree on certain primitives that makes us faster to use? There's, there's even forethought I can see, um, in, in the way it's been organized so that once you've defined an agent, a different project can reach in and call that agent via code-

**[28:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1709s)** Yeah

**[28:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1709s)** ... or API. So, um, all those reasons, I'm kind of excited to use it as sort of a unifying internal tools platform. But we'll see. Uh, yes, yes, sir.

**[28:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1717s)** Yeah, just a quick question on step-

**[28:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1719s)** Yeah.

**[28:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1719s)** This might be a little premature, but-

**[28:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1720s)** Yeah

**[28:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1720s)** ... um, step one, number five-

**[28:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1723s)** Yeah

**[28:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1723s)** ... where you-- so you create a workflow, you pass a discrete array of steps-

**[28:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1726s)** Mm-hmm

**[28:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1727s)** ... um, which, of which there's only one, which makes sense to me, and I would think you would just-- I guess I'm asking the des- the design decision behind then needing to just also explicitly do testWorkflow.then and then invoke the step.

**[29:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1741s)** Yeah.

**[29:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1741s)** Is that not implicit in the array of steps?

**[29:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1744s)** That's a good question.

**[29:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1744s)** Does that make sense?

**[29:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1745s)** The commit, the ergonomics around-- Are you asking about the ergonomics around the commit method itself? Like, why I actually have to find the commit?

**[29:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1749s)** Correct. Like, why, why explicitly say, "Here's a workflow and then-"

**[29:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1751s)** What is, what is going on? What, what's-- Gentleman, what's the decision behind that? No, I'm just kidding. [laughs] I'm sorry. I actually don't know. Um, I've looked at it recently, and I actually checked that API today-

**[29:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1759s)** Yeah, I just was curious

**[29:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1759s)** ... because I was curious about the same thing. I was like, "Oh, does it return?" I actually argued with Nick 'cause he correctly said, "No, it re-- commit finalizes your pipeline, returns it," and I argued with him incorrectly.

**[29:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1768s)** Gotcha. [laughs]

**[29:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1769s)** So I'm not certain. What's the, what's the final idea behind commit?

**[29:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1773s)** Uh, that then-- I mean, so for sort of the local dev experience, kind of like visualization, um, so the commit's like cached and synchronized as like the-

**[29:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1783s)** It's synchronized with... Okay.

**[29:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1784s)** Yeah.

**[29:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1785s)** Got it. It's the final step that's like actually creates the whole object and adds the steps and returns the final object. Okay.

**[29:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1791s)** Gotcha. But why-- Sorry, I, I don't mean to berate this, but like why the .then and then the name of the step?

**[29:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1798s)** Is that, is that step not already in the workflow steps array there?

**[30:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1802s)** Uh, so you should be able to, um... So there's, there's sort of two ways of defining steps. You can either-

**[30:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1808s)** Can you-- I'm sorry, would you mind coming to the mic just so we...

**[30:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1810s)** Oh, sorry.

**[30:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1811s)** I apologize. [laughs]

**[30:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1812s)** No, no, no. Um, uh, so there's, uh, there's two ways of, uh, coming to, of defining, um, steps. You can either give it a step array, um, which as you might expect is kind of, um, the most-- A lot of times we just have these linear pipelines of steps, and so you can just give it a step

**[30:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1832s)** array, and it will execute things in a linear pipeline. Um, or if you want to add sort of like branching and conditionals and a lot of that kind of thing, um, we have this like fluent syntax where you can do .then, and then you can do .if and-

**[30:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1845s)** .branch

**[30:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1845s)** ... .doWhile and like loop and, and do conditionals and, and all the fun, complex stuff.

**[30:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1851s)** You know, but a lot of times you're just-- you're running through a pipeline. So this stuff's kind of-

**[30:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1855s)** So you-- 'cause you also just do testWorkflow.commit(), and that would run it with that-

**[30:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1858s)** Yeah

**[30:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1859s)** ... all those steps.

**[30:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1859s)** Yeah. Yeah, yeah.

**[31:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1860s)** Okay.

**[31:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1861s)** For, for what it's worth, I have also recently had the experience where I had built two different GenAI apps, like experimentally, internally, and realized that I'd implemented a pipeline concept in both of them.

**[31:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1870s)** And that was another reason- [laughs] ... why I was like, "Okay, I'm excited now about a single framework-

**[31:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1875s)** Yeah

**[31:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1875s)** ... with one pipeline." [laughs]

**[31:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1876s)** We're learning.

**[31:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1877s)** Yeah. [laughs] How we doing on time?

**[31:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1883s)** Good.

**[31:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1885s)** Okay. We mostly got packages installed or anyone still waiting for-

**[31:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1887s)** Anybody get to a hundred?

**[31:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1889s)** Yeah. I think Ted tethered to ours.

**[31:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1892s)** Ha.

**[31:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1892s)** Nice. Nice. Okay, excellent. And you're selling access, uh, for five dollars, right? [laughs] Okay.

**[31:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1905s)** Is there any more time?

**[31:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1907s)** I think we're good.

**[31:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1914s)** All right. Okay.

**[31:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1914s)** All right. We'll kind of show what's, what's happening. Um, feel free to keep working on it. It's not, uh...

**[32:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1921s)** You'll be able to catch up quickly, or you can skip to the next step, which I'll show here. Um, whoops. All right. So I'm going to just, um,

**[32:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1930s)** switch over to steps/step, uh, one, which is the end of step zero. That's where it would bring you to. Um,

**[32:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1941s)** and so... Ugh, I don't know what's happening. Okay. Nope, I'm not on... I think it's not switching.

**[32:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1953s)** There we go. I didn't know how to spell switch-

**[32:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1955s)** Yeah

**[32:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1955s)** ... apparently. Um, okay. So once you have it all installed, then, uh, you really should just have kind of a Mastra index. It also has memory, um, set up for you automatically.

**[32:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1968s)** Uh, but this just creates the Mastra instance. Um, currently, we have nothing enabled, no agents, no workflows, uh, no tools, and that's okay. And when we... Oops. When we run npm dev,

**[33:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1983s)** uh, we will get this URL, localhost:4011. And if we go there, this... Nope. This is the s- the end of step one, which is maybe... There we go.

**[33:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=1995s)** Uh, you look here, you have agents, networks, tools, MCP servers, workflows, and then this runtime context. And currently, we have nothing in there. Um, and that's currently by design because we've done nothing.

**[33:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2008s)** We've just gotten the project set up. But now we have all of these tools to help us with building along the way. And so, um, once you get this set up, uh, you should be able to switch over to step one or c- just continue on in your branch.

**[33:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2021s)** I think it might actually be the same because it's just npm installing. Um, and then you should be able to continue on in the, uh, the steps.

**[33:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2035s)** Uh, this is-- I'll just say that this is one of my favorite things, though, about Mastra, like the local playground. And if you look in the console, you'll see that there is also a couple other things spun up.

**[34:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2043s)** There's the API endpoint. There's also an, uh, Swagger spec that you get automatically. And so, like the amount of thought that's been put into this, and you can see how once everyone's comfortable with it, you could, you know, very rapidly deploy applications in a standardized way that other tools can consume, uh, reliably.

**[34:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2058s)** So that's, um, another exciting feature of it. And again, this is like without us having built anything yet.

**[34:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2066s)** So the goals that we're gonna do in, in step one now, uh, is just create our first workflow. And this is just a very basic workflow. We'll end up throwing it away, uh, but it's gonna be one workflow with a single step, and it's not gonna do anything else.

**[34:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2079s)** But we'll see kind of the power of it, uh, and then we'll build upon that in the next step to add additional steps. We're using steps a lot. Um, and then we will-- we'll, uh, be able to put that together into a full workflow in the next step.

**[34:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2094s)** But we will-- more importantly, we'll be able to see it in the Mastra playground and start really seeing the power of that.

**[34:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2099s)** Yep, testing. As always, any questions, uh, feel free to shout them out.

**[35:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2121s)** Anyone gets stuck, just raise your hand.

**[35:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2122s)** Yep.

**[35:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2123s)** We'll run past.

**[35:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2125s)** We really tried to give ample time for this, not, uh, not including Wi-Fi issues. Um, and so, um, yeah, if you have questions, we'd love to, to chat, or just ideas of this stuff 'cause-

**[35:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2137s)** Yeah

**[35:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2137s)** ... I think there's a lot of really cool powers, uh, that you can do with this.

**[35:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2141s)** Hey, do you mind if I ask a question?

**[35:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2142s)** Uh, sure. Do you want to, do you want to hop, hop up to the...

**[35:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2143s)** Yeah, yeah.

**[35:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2143s)** Thanks.

**[35:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2144s)** Uh, I'm just kinda curious since you're obviously like using Vim and kinda deep in the hole.

**[35:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2148s)** Yeah.

**[35:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2149s)** Have you played around with any of like the AI integrations into Neovim? Kinda like how-- what's your current workflow-

**[35:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2155s)** Yeah

**[35:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2156s)** ... that you're kind of adopting?

**[35:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2157s)** Thought nobody would ask. [laughs] [laughs]

**[36:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2160s)** What have you done?

**[36:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2161s)** Um, yeah. I'm a big fan of Vim. I haven't used Cursor yet at all because it's not Vim. Um-

**[36:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2168s)** There's Vim mode.

**[36:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2169s)** Eh, it's not great. Um, but I have played with the tools. There, there's one, I'm forgetting, Goose, I think, got in Vim. I haven't played with that one yet, but it's on my list to play with.

**[36:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2179s)** Uh, the one that I have played with is Avante, uh, which I think I have still set up. Uh, yeah. So it gives you kind of that like chat-like interface here, so I can just start having, uh, a chat with this code.

**[36:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2192s)** Um, I don't know.

**[36:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2195s)** There's also... Was it NeoAI? I've used that for Neovim. Even a year and a half ago, you could do that before, before most of the tools allowed you to chat in IDE.

**[36:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2203s)** Yeah.

**[36:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2203s)** Yeah. That's always gonna be the benefit of open source, is it lands first, right?

**[36:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2207s)** Yep. Um, but I honestly-- like I didn't like the ergonomics of playing with this and like switching buffers and things like that, and I- Honestly felt that, uh, for me, uh, a better workflow was just not using this at all.

**[37:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2221s)** Uh, I'm also a big Tmux user, so, um, you know, I will have, like, Vim open, and then I'll just open a split and Claude, Claude Code, um, gives me that kinda the same thing, and it's often, like, its own Tmux split, so I can work in Vim as I normally would without, like, weird buffer things, and

**[37:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2237s)** then it's just off doing things, and I can, uh, you know, uh, oops, use, um,

**[37:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2243s)** use Tmux to, like, full screen Vim when I need it. Claude's out of the way. And then when I want it, I just bring it back in and go.

**[38:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2298s)** I would also be interested in hearing how all of you are using these AI tools, just for, like, not just what you're building, but how you're interacting with them day to day because they're changing our workflows.

**[38:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2309s)** And I, I feel like everybody's, like, in their own bubble doing their own thing, and then we, like, we have this opportunity to come together and learn, like, amazing new tr- tips and tricks.

**[38:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2320s)** Yeah. I'm all for that. Uh, I, I don't know that I'm all for everybody getting on the same,

**[38:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2328s)** you know, uh, bus.

**[38:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2330s)** Yeah.

**[38:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2331s)** I think, I think it should depend on, on, you know, product or, or, you know, service or whatever, what, um... I'm, I'm afraid of, of, you know, somebody coming down from on high with, like, "This is the golden framework.

**[39:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2346s)** Everybody use this."

**[39:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2347s)** Yeah.

**[39:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2347s)** I mean, we've been through that for decades.

**[39:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2349s)** Yep, for sure.

**[39:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2350s)** You know, so-

**[39:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2351s)** Absolutely

**[39:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2351s)** ... that's my personal-

**[39:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2353s)** You like to mix and match and let everyone kinda choose their own lane.

**[39:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2356s)** Yeah.

**[39:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2356s)** That's exactly.

**[39:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2357s)** Even with the coding agents.

**[39:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2357s)** Yep.

**[39:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2358s)** You know, I'm, I'm like here and there and everywhere.

**[39:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2360s)** Yep.

**[39:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2360s)** AI, same thing.

**[39:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2362s)** Yep.

**[39:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2362s)** Here, there, everywhere, you know?

**[39:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2364s)** Yeah. To, to summarize for the video, mixing and matching tools is good, and I think that that's really what is, like, powering this right now, especially among, like, us hackers, right?

**[39:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2372s)** We're like, there's all these cool new things. It's a whole new world of figuring out what to do, how to do it, and you're not just being prescribed, "Oh, just, you know, go use random..."

**[39:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2380s)** I don't wanna shame any specific editor, but [laughs]

**[39:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2384s)** Yeah. Anybody specifically.

**[39:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2385s)** Yeah.

**[39:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2385s)** Yep.

**[39:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2386s)** But, I mean, the leaders come forth.

**[39:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2388s)** Yeah.

**[39:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2389s)** For sure.

**[39:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2389s)** You have those choices, you know?

**[39:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2391s)** For sure.

**[39:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2391s)** Absolutely.

**[39:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2392s)** In the meantime, I'm gonna play around.

**[39:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2394s)** Yeah.

**[39:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2394s)** Yeah, it's all about experimentation, I think. Yep.

**[39:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2396s)** Yeah. There's all sorts of experimentation, all sorts of fun. Um, and, and the, the winners will bubble up for sure. Um, also, I, I do worry that it's like, uh, you know, the, the first hit is free, and then we're [laughs] we're all like-

**[40:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2408s)** Yeah. [laughs]

**[40:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2408s)** ... "Oh, no." [laughs]

**[40:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2410s)** Becoming dependent on it now.

**[40:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2411s)** Yes, sir.

**[40:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2412s)** Uh, question for you [REDACTED:gender]. Do you have a framework-specific, like, set of rules, like, that would integrate? Not that everyone has to use Cursor, but just, like, all of a sudden, like, um, at my company, we've started to essentially say, "Hey, here's the top ten tools that we use, and here's Cursor rules to do all those the

**[40:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2431s)** same kind of way." And it's not so much trying to, like, box people in, but it's more trying to say give them, like... In Mario Kart, it's like you get the, the three booster packs.

**[40:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2440s)** It's like, how can we give pe-pe-people booster packs from the beginning?

**[40:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2443s)** Yeah. We, we were talking about this earlier-

**[40:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2445s)** Yeah

**[40:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2445s)** ... actually with Nick Taylor. Um, we were talking about, like, Cursor Rules growing and evolving kind of like tests, and then it's like this thing that, that evolves with your, your code base to prevent you from doing bad things.

**[40:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2457s)** Um, I don't know what that means though, 'cause I've never used Cursor. [laughs]

**[41:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2461s)** Uh, that's not exactly the question you asked, but I will just say that that's also, uh... Like if when you run, you know, npx install Mastra, it asks you if, "Are you gonna use Cursor?

**[41:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2469s)** Are you gonna use Windsurf?" 'Cause if so, I know I can inject the MCP server for our docs. And then the experience that I had after acce-accepting that, I saw, it's like, oh, it enabled that.

**[41:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2478s)** I checked in my MCP in, in Cursor, and then that session where I coded, um, there were zero hallucinations. And so that means that every time I asked for a feature, it was one-shotted correctly.

**[41:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2491s)** Furthermore, because it was in TypeScript, I could quickly lint it and compile it and know it was good. And so that's almost like I-- We were almost starting to su- Nick and I are starting to suspect that MCP might be more powerful.

**[41:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2501s)** Because the other problem is that Cursor Rules are specific to Cursor, right? So what if, like, half your team's on Windsurf, half's on Cursor? You know, we've got tons of licenses for Cursor internally, so it's kind of like, but it's not prescriptive.

**[41:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2511s)** I think the MCP doc server so far is more powerful of a pattern-

**[41:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2516s)** Yep

**[41:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2516s)** ... because it is the-- it's almost like the, the guarantee that the end user dev is gonna get your latest docs and is not gonna get a hallucination.

**[42:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2525s)** And I really wonder if that's... Like, like, there's so much excitement around that. We saw that at MCP Night a couple weeks ago. Like, there's so much excitement around that, and I'm, I'm just starting to wonder, is it really just because it's, like, a standard emerging, um, and that's the reason?

**[42:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2538s)** 'Cause it's, it's very simple, uh, but it's m- it's enabling all of these tools across, you know, it's not just an Anthropic thing anymore-

**[42:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2545s)** Yeah

**[42:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2545s)** ... uh, which makes it super powerful.

**[42:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2547s)** Absolutely. Totally agree. Yes, sir.

**[42:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2549s)** Yeah. I'm not sure if this is a better question for y'all or for the Mastra team, but I saw that Mastra has experimental support for Inngest, which is a durable execution back-end, but that it's labeled as experimental.

**[42:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2559s)** And I was curious, like, how experimental that is [laughs] 'cause I'm-

**[42:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2562s)** Yeah. Great question

**[42:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2563s)** ... really excited about durable execution for agents. You know, if you've read the 12-Factor Agents Manifesto, it's really good.

**[42:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2569s)** Oh, no, I haven't.

**[42:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2569s)** And-

**[42:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2569s)** Where is that? Who published that?

**[42:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2570s)** Uh, it's on GitHub.

**[42:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2571s)** Okay.

**[42:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2571s)** Uh, Dex from HumanLayer-

**[42:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2573s)** Okay

**[42:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2573s)** ... um, originally did a lot of the work on that. Um-

**[42:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2576s)** Okay

**[42:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2576s)** ... but yeah, just was curious about jamming on that.

**[42:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2578s)** Awesome. Great question. Thank you. And fortunately, we have [laughing] the folks in the room for that. Okay.

**[43:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2583s)** Yeah. I'll, I'll also actually shout him out. He'll be happy to hear that. Um, uh, so the-- we shipped in, uh, sort of a what we call Workflows vNext about three, four weeks n- ago now.

**[43:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2597s)** Um, the idea being that basically it allows you to have the same syntax but switch out the, the workflow, um, engine. So the first, um, the, the first, uh, in-integration that we shipped, we, we'd sort of initially had-- we initially built our workflow engine using XState as a back end because-

**[43:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2616s)** Mm-hmm

**[43:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2616s)** ... kinda makes sense. Um, and then we kind of-- we, we needed to make a couple of syntax changes, and then we also kinda realized that, uh, people started asking us, "Hey, like, I love the syntax, but I'd love to have this work with...

**[43:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2627s)** And I love the visualization and the dev server, but I would love to have this work with Inngest or Temporal, um, or Cloudflare Work-Workflows or dot, dot, dot, dot, dot."

**[43:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2636s)** Um, and so we're like, "Yeah, that's a really good idea." So then we shipped Workflow vNext. That was, like, again, three, four weeks ago. And then now we're just starting to, you know, do the list of integrations.

**[44:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2645s)** So Inngest is first. Um, it's-- you should use it. Like, it's experimental 'cause we shipped it, like, a week ago, but

**[44:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2653s)** I would be surprised if the API changed after a week from now.

**[44:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2657s)** Thank you. I actually have a question. Um, just curious, what-- how is the team thinking about, uh, deployments going forward? Like, are you targeting specific platforms first? Are you going serverless first?

**[44:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2669s)** Like, are you thinking about trying to go everywhere? Like, what's top of mind for you there?

**[44:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2672s)** Uh, so by default, um, by, by default, like, Mastra will bundle into a Hono server. You put the Hono server in a Docker container and put it on EC2 or DigitalOcean or wherever you wanna put, uh, put it.

**[44:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2683s)** We also have adapters, uh, for Cloudflare, um, Netlify, Vercel, and we also have our own, um, Mastra Cloud. Um, we also-- So those are kind of the two, um, you know, the, the two...

**[44:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2695s)** The, the, we also like-- Hono is not a, you know, if you wanna use Hono, great, but also you can put it in Express or, um, what-whatever. You can, um, you know, put it in the back end of a, you know, Next.js operator app, you know.

**[45:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2711s)** Uh, in general, I think, like, you can't really... I mean, you can call it open source, and it cannot work everywhere, but, like, these days, you should actually make it work everywhere.

**[45:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2720s)** So that's just our philosophy on things. [chuckles]

**[45:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2722s)** Yeah. Awesome. Thanks. Yes, sir.

**[45:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2727s)** Can I ask a question? You [REDACTED:gender] don't mind publishing it?

**[45:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2729s)** Certainly. Yes. Hi.

**[45:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2736s)** Hi.

**[45:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2736s)** Hey.

**[45:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2739s)** Some error.

**[45:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2742s)** Okay. And then, uh, what's the full error?

**[45:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2754s)** Oh, yeah. I was gonna say, I ordered my MCP shirt before.

**[46:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2769s)** Oh, nice.

**[46:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2771s)** Yeah.

**[46:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2771s)** Yeah, order your MCP shirts. [chuckles] Such a fun demo.

**[46:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2792s)** Seventy-four minutes.

**[46:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2816s)** Yep. I think we're good on time. [clears throat]

**[47:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2834s)** I had a question. So-

**[47:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2836s)** Yep

**[47:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2836s)** ... I saw-- I was just reading ahead a little bit. Um, so I noticed that you spe- you're specifying, like, Zod schemas, but also adding instructions to the prompt, um, to kind of follow that schema.

**[47:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2848s)** Yep.

**[47:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2849s)** So I was wondering, is there anything sort of inbuilt into the framework that ensures that the output of each step matches the schema kind of by default? Because what if, like, you specif-- like, you know, let's say in the prompt, you, you kind of forgot what your schema was, and you-- like, how does it reconcile that as

**[47:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2867s)** well?

**[47:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2868s)** Yeah. Great question. Um, so I, I think the answer to that is essentially the Zod schema, right? And the way that I look at that is, um, like, LLMs are non-deterministic.

**[47:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2878s)** That's part of why we love them. But then it's at the point where they're so useful, we're trying to get specific JSON out of them while coding too, right?

**[48:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2885s)** And the Zod, um, package and, and, like, validation library is now ubiquitous in AI engineering, at least in JavaScript. Like, you'll see it literally everywhere. So it's doing the work under the hood.

**[48:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2896s)** Um, my understanding is that the OpenAI team couldn't get to a certain level of accuracy without adding on top of training the Zod, uh, runtime validation, which can also do coercion into the right types.

**[48:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2908s)** So that's kinda doing the heavy lifting there. Um, I don't think there's anything framework specific that's doing structured generation, but correct me if I'm wrong. But you can define, like, the transform steps between the workflow.

**[48:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2919s)** Um, yeah. There's actually-- We actually just did a blog post on this, but it's funny that the models don't always actually respect the schemas that you give them, especially there's some, uh, you know, you have the, okay, z.string(), like they'll respect that.

**[48:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2933s)** But if you, you know, z.string(). you know, length, you know, four or whatever, like they're not necessarily gonna respect that, like, level of, of nuance. Um, so we actually added, uh- Uh, we, we added sort of for, for...

**[49:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2946s)** This is especially challenging. This is mostly worked, worked reasonably well with structured generation. It's more challenging with, with tool calling, um, for reasons that are not quite clear to us, but were clear when we ran 16,

**[49:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2961s)** uh, you know, uh, with the 30 schemas across 16 models. So we added like a tool compatibility structured output layer that reduced, that like in- reduced the error rate a lot.

**[49:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2971s)** Um-

**[49:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2972s)** So in addition, on top of Zod-

**[49:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2974s)** Yeah

**[49:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2974s)** ... like there's also Mastra side-

**[49:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2976s)** Yeah

**[49:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2976s)** ... like optimizations to ensure structured generation.

**[49:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2978s)** Yeah, yeah. The, the longer version of this is in a blog post we published over the last week if you're, if you wanna dive into the, the details.

**[49:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2984s)** And I don't, I don't know if it's related to this, but one thing that we were running into constantly, uh, while we were developing this was, um, we were, like, as you'll see, we were accidentally senting, sending like a base64 u- encoded image, uh, which was huge and, and failing, and it would retry a lot.

**[49:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=2999s)** So I assume that there's some retry logic built into it to... I- if like it wasn't getting back what was expected from the schema, um, is it built into the, the schema validation piece?

**[50:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3009s)** I mean, I would assume probably what was happening was that the agents has like a maxSteps.

**[50:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3014s)** Yeah.

**[50:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3015s)** And so it was running until, in a loop until it hit maxSteps.

**[50:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3018s)** maxSteps.

**[50:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3018s)** And then-

**[50:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3019s)** But it, I, I guess what I'm asking is if you, if you said, "I want a string that's length four," and I, and it gave back a length five, would it automat- Would Mastra automatically retry in that case?

**[50:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3028s)** There are cases in which it would, it would retry. I don't know if that particular case is one of them.

**[50:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3032s)** Okay.

**[50:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3033s)** Yeah. Does that...

**[50:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3035s)** Yeah, that does answer, um, my question.

**[50:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3037s)** Cool.

**[50:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3037s)** To kinda to add to that with if you were to specify, uh, certain things into the schema that aren't inherently like supported, for example, the, the length, would that, um, would that be kind of er- like would that error just be displayed in compile time at all?

**[50:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3054s)** Uh, let's try it. I don't know. I, I would expect Zod to coerce it actually at runtime.

**[51:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3060s)** Um, but I'm not sure.

**[51:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3063s)** Usually the model will fail silently-

**[51:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3066s)** Mm-hmm

**[51:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3066s)** ... and just give you a output that doesn't conform to the-

**[51:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3070s)** Okay

**[51:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3070s)** ... to the, um, to the, uh, to the schema. And we kind of made a decision should we error or not, and we're like...

**[51:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3079s)** Makes sense.

**[51:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3079s)** You, maybe you should decide if you want to error.

**[51:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3081s)** Yeah. [laughs] All right. Thank you.

**[51:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3082s)** Thank you. Yeah, great question.

**[51:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3093s)** Uh, so just talking about deployment. Again, I, I noticed the serverless deployment is there's no like AWS Lambda or anything. It's all through Netlify or Vercel. Is that-

**[51:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3102s)** Vercel, yeah. Um, there's also a AWS Lambda, um, deployer that the community had.

**[51:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3107s)** Okay.

**[51:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3107s)** If, if you, if you Google it, you'll probably find the GitHub issue.

**[51:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3111s)** Okay.

**[51:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3111s)** Um-

**[51:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3111s)** And how does the, the serverless deploy work? Does each step kind of map onto its own Lambda function and, or how is that?

**[51:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3118s)** Yeah, I mean, we just sort of pack, bundle it in a, in a fr- in a, a platform-specific way that works for those platforms. So like Cloudflare has like a 300 meg, um, uh, bundle size limit, and so we need to do some specific things to get down under that.

**[52:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3135s)** Okay. I guess I'm just meaning in terms of the runtime model, each step kind of maps logically to a function or are you putting multiple steps inside a single function?

**[52:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3143s)** Um, I did not work on that part of that-

**[52:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3145s)** Okay

**[52:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3145s)** ... so I would have to ask Ward.

**[52:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3146s)** Maybe, I'm assuming they're all bundled into one, but-

**[52:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3149s)** Yeah

**[52:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3149s)** ... could be wrong.

**[52:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3150s)** I mean, I, I think they are all bundled into one, but yeah.

**[52:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3153s)** Really? Okay.

**[52:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3154s)** Yeah.

**[52:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3154s)** That would just be weird for long-running stuff 'cause there's-

**[52:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3157s)** Yeah, yeah, yeah, yeah

**[52:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3157s)** ... a time limit and things.

**[52:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3158s)** I mean, we-- Yeah, that's, yeah, we, I think we, we all, we bundle it all into one, I'm pretty sure.

**[52:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3164s)** Okay. Thanks.

**[52:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3164s)** Cool.

**[52:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3177s)** How are folks doing on step, uh, step one?

**[53:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3181s)** Good.

**[53:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3181s)** Good?

**[53:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3181s)** Awesome. Okay. All right. We've got functioning Wi-Fi. Excellent. [laughs]

**[53:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3187s)** So we can kinda show that. I'll go to, um, step two. Did I spell that right? Yep. Uh, which is the end of step one. Um, and so now, like, looking at the code, uh, we've got...

**[53:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3203s)** If I update this, we've now got our test workflow in our Mastra object. Um, and then we've got a workflows directory with the test workflow and the schema for it, and it's just going to have you, um, basically extract from the user input, uh, the type of frustration that you're experiencing.

**[53:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3222s)** And the really cool thing now is, like, without building anything else, uh, we can go to our Mastra playground, refresh it, and go to Workflows, and now we've got our test workflow right there.

**[53:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3234s)** And you can see the graph here isn't very impressive with just one step in the workflow, but it's there, and we can see that it would accept a raw user input about work frustration.

**[54:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3247s)** So does anyone have a work frustration?

**[54:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3250s)** Use your na- your boss-

**[54:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3251s)** Yeah

**[54:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3251s)** ... by name, please. [laughs] Please state the company you work for and your boss's name. [laughs]

**[54:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3258s)** We won't tell them.

**[54:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3260s)** "Conference Wi-Fi sucks." Not really. This is a great job, AI engineer. [laughs]

**[54:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3267s)** Um, in general sometimes though. So we can see just by calling that, it turned green in the, in, in the graph, and you can see that if we click on it, and we can see that that's the input that we gave.

**[54:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3278s)** It ran the step, and it gave us back this output, this, um, JSON object. Uh, and we can see with the text, "Conference Wi-Fi sucks," the overall mood is frustrated.

**[54:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3289s)** I think that's accurate. Uh, and the analyzed frustration is technology. We're so, we're frustrated about technology in this room.

**[55:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3301s)** So in the next step... Where did I go?

**[55:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3307s)** Oh, yeah. Here we go. Uh, in the next step, um, we're going to create our frustration schema with Zod, uh, build our first workflow step. No, that's what we just did.

**[55:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3319s)** I have my slides backwards. In this one, we're going to, uh, create all of the workflow steps. Uh, we're going to chain them together with data mapping, uh, and then we're going to successfully generate a meme, uh, and we'll understand the composition of that workflow as we go.

**[55:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3334s)** Uh, it still won't be like the perfect end result, but it will give us the full workflow where we can like kind of plug it in, in that, uh, workflows tool and see it go through all of the steps from our user input to an actual meme that's, uh, uploaded to Imgflip.

**[55:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3356s)** So you can skip to step two, uh, or continue on in your branch and, uh, continue from there.

**[59:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3565s)** Oh.

**[59:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3567s)** Yeah.

**[59:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3569s)** Yeah. I'm not sure what I'm looking at.

**[59:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3573s)** Uh, sorry, can you repeat that?

**[59:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3574s)** I-I did the-- it's, uh, frustrations, right?

**[59:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3579s)** Uh.

**[59:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3579s)** Put in a topic, ran it, got back a blue box, it's highlighted.

**[59:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3584s)** Mm-hmm.

**[59:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3585s)** It says input, output, so I put it on output.

**[59:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3587s)** Yep.

**[59:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3588s)** So I, I got a JSON object.

**[59:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3590s)** Yep.

**[59:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3590s)** Right? And, and so what is this? Is this something, an object that I would then pass to another step?

**[59:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3597s)** Precisely. Precisely. And it's just right now is we're just in the early stages of showing exactly that, and that you could have structured this object however you want.

**[1:00:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3605s)** Right.

**[1:00:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3605s)** Um, but in our case, because of the pipeline that we're building, this is the data that we found valuable. And so we formed it this way, and then we're gonna pass it further into the pipeline to do more work based on that.

**[1:00:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3615s)** Yeah.

**[1:00:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3615s)** And so, um, the output is, is, uh, sort of like you can change it.

**[1:00:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3625s)** Totally.

**[1:00:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3625s)** I mean, so I can-

**[1:00:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3625s)** It's your, it's your arbitrary schema.

**[1:00:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3627s)** Yeah. If I want Markdown, if I want JSON, if I want whatever.

**[1:00:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3631s)** Yep. Yep, absolutely. And that's part of what Zod will help you do too, 'cause you can define like, you know, maybe you have some giant object and, you know, this many fields, and this is a string, and this is an array of strings, and all that.

**[1:00:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3641s)** Um, but it's really for you to compose together the exact structure that you need.

**[1:00:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3645s)** Would-- You would have to know what the next stage is.

**[1:00:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3648s)** Yeah.

**[1:00:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3649s)** Right?

**[1:00:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3649s)** Yeah.

**[1:00:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3650s)** So there's a little bit of forethought here.

**[1:00:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3652s)** Absolutely. Forethought or the third time you've written that app. [laughing]

**[1:00:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3657s)** You've had enough. You've had two shitty first drafts, and you're ready for the third. Um, sometimes I do it that way. But yeah, sometimes I'll plan it out and be like, "What's the logical breakdown for these steps?"

**[1:01:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3665s)** Yeah.

**[1:01:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3665s)** Yeah.

**[1:01:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3666s)** Yep. The main point of this one is to just determine like the level of frustration and what you're frustrated about so that it can be fed in in the next step to, uh, Imgflip's API to get back an, an image template, um, that-- or a meme template that would accurately fit that, and then we kind of shoehorn

**[1:01:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3686s)** it in from there.

**[1:01:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3687s)** Totally. But the-- But again, the, the, like, I guess the mental mapping that we're all trying to do here too is like to think about how do we take this home, then like turn it into something that actually solves a problem or automates something at work, so we get promoted before the machines come for us, you know?

**[1:01:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3702s)** That's the general...

**[1:01:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3703s)** It's a race. [laughs]

**[1:01:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3704s)** Pretty much.

**[1:01:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3705s)** Human race.

**[1:01:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3705s)** Yeah, I think so. [laughs]

**[1:01:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3711s)** And just so we're level setting, this is like the memes that you've seen. Imgflip is a-- They have an API for not only finding great memes, uh, but also just having blank templates.

**[1:02:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3721s)** So they, they can give us back information about this The Rock meme, The Rock, uh, in a taxi meme or whatever. And those boxes are blank, and then you can post to their API with whatever you want it to say in each of those, and it'll tell, tell you like, "Oh, I have three boxes."

**[1:02:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3736s)** And, uh, then you just post in there, and that's what we're eventually going to be doing in one of these steps.

**[1:02:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3741s)** But that, that's a perfect real-world example. It's like knowing those box slots is critical to the rest of the pipeline. If any other step in the pipeline didn't know the box slots correctly, right?

**[1:02:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3749s)** Like that would be a problem. So you can define that in your schema and make sure that it's there. And like that's part of it. Yeah.

**[1:02:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3755s)** Okay.

**[1:02:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3755s)** Yep.

**[1:03:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3788s)** Putting this workflow together too is probably the biggest of the steps.

**[1:03:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3791s)** Yep.

**[1:03:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3791s)** Um, once we have this, we'll, we'll create an agent in the next one, and that's pretty straightforward, uh, as you'll see. Um, and so there's, there's time built in also to, to play with this experiment, tweak things like the, um, like the prompt.

**[1:03:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3806s)** Temperature.

**[1:03:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3806s)** Temperature, things like that.

**[1:03:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3808s)** We'll, we'll look at that in the playground. That's the cool thing is like once we get the agent and start chatting with it, um, you know, like there's just a-- I-iterating locally is so much faster, right?

**[1:03:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3816s)** Yes.

**[1:03:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3816s)** And that's really what the, the playground's about. So you can even tweak the prompt on a per request basis. You can change temperature, model, whatever.

**[1:03:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3836s)** Can I get help with the website?

**[1:04:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3840s)** Certainly. Yep. [background chatter]

**[1:05:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3905s)** We got it.

**[1:05:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3928s)** What

**[1:05:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=3939s)** happened?

**[1:07:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4035s)** Nope.

**[1:07:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4036s)** Okay.

**[1:07:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4036s)** Oh, well, that, that's a, a common issue. The other trick is when you get that Imgflip username and password, it's not your email; it's your username and password.

**[1:07:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4045s)** Okay.

**[1:07:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4045s)** And I'll pop it in the dial over here.

**[1:07:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4047s)** Okay.

**[1:07:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4047s)** Pop it in.

**[1:07:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4047s)** So I need to go to Imgflip?

**[1:07:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4050s)** Just go to Imgflip. That's all I can do. [keyboard clacking] That's where you... That's where it

**[1:07:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4056s)** definitely stops.

**[1:07:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4058s)** Does it sound like the credentials are being hit?

**[1:07:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4060s)** Well, yeah. So in general, if you get an error, uh, at the generate meme step, and you don't get a clear error message, and you have not created an Imgflip username and password, that's likely the problem.

**[1:07:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4070s)** I did it first.

**[1:07:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4071s)** Sweet. [laughs] All right. And then if you sign in with Google, which is the same thing I did, that's fine, and then you just have to go into Imgflip's settings after and set a password because you're OAuth-ing in, so you didn't get to set a password.

**[1:08:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4084s)** Right. Right. Okay.

**[1:08:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4085s)** So the, the complexity is in the UI of Imgflip. [laughs] Just-

**[1:08:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4090s)** Thank you.

**[1:08:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4090s)** Yes, absolutely. Let me know if you have another issue. Yes.

**[1:08:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4094s)** Do we need to set a username?

**[1:08:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4096s)** So, um, in our testing, like, and also there, there's a public... I think it's for Imgflip, there's a public key that floats around. So there is an anonymous key that's public.

**[1:08:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4104s)** Like, GitGuardian will flag. Others consider it a secret, but apparently it's not, and people are using it. And the reason that we finally asked people to make their username and password is that it gets you a significantly higher rate limit.

**[1:08:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4115s)** Yes.

**[1:08:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4115s)** And so you're less likely to run into this is-issue in the workshop at least.

**[1:08:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4118s)** But the error is in-

**[1:08:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4119s)** Yeah, the error

**[1:08:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4121s)** ... generating. Yeah.

**[1:08:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4121s)** The, uh-- What, what's the specific error you're getting?

**[1:08:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4124s)** Um.

**[1:08:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4124s)** Is it opaque?

**[1:08:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4124s)** It's actually now, now I'm getting just, uh, like, blank. Uh, but I don't know. It was like, "Cannot run,"

**[1:08:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4132s)** uh-

**[1:08:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4132s)** Oh, if you like-

**[1:08:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4133s)** "This branch."

**[1:08:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4133s)** Are you on the-- Which branch are you? Are you on the-

**[1:08:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4135s)** Uh, I was... Well, I guess I'm trying to get my branches still.

**[1:09:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4140s)** Um, let's see.

**[1:09:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4141s)** Okay. I think we're on two. We're, we're on two?

**[1:09:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4144s)** Mm-hmm.

**[1:09:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4145s)** Yeah, I think. So try doing git switch and yeah, so two.

**[1:09:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4149s)** Let me just stash all that stuff first. Yeah.

**[1:09:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4155s)** You have no idea the struggles of trying to do a workshop with-- wh-when API keys are involved. Uh, we originally had a step that w-it would not-- It would take an inspiration from an Imgflip-

**[1:09:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4165s)** All right

**[1:09:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4165s)** ... image, and then generate-

**[1:09:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4167s)** Okay

**[1:09:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4167s)** ... a new meme. So it was a completely unique meme. Uh, but in order to do that, you would have to go in and verify your OpenAI account, which means, like, you would have to scan your passport to [laughs] be able to do it.

**[1:09:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4180s)** And we thought that might be a little much to ask in this workshop. [laughs]

**[1:10:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4211s)** Can, um, can you [REDACTED:gender] say more about, like, how you're, I guess, like, interacting with these workflows and agents, like, in the cases you've seen? You said something about Vercel.

**[1:10:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4220s)** Like, are you deploying them and then contacting them through, like, an API call? Or, like, are they actually embedded into your application?

**[1:10:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4226s)** Yeah. Um, what I'm primarily doing right now is, uh, still using the Vercel AI SDK. So everything I've got, like, at least at work that's deployed already, that's mostly Vercel AI SDK, and then we're building a, a ton of, like, internal tooling with Mastra, and that started, like, two, three weeks ago.

**[1:10:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4240s)** Mm-hmm.

**[1:10:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4240s)** And most of our stuff goes to Vercel, um, just 'cause we already had that, and it's pretty fast. Um, and then most of the things I've built so far are, are web applications that might have a pipeline, so there's a UI, and there's still a, a user kind of requesting generations and asking for things.

**[1:10:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4255s)** Mm-hmm.

**[1:10:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4256s)** Um, what I think would be super cool and powerful though is, like, the, the workflows expose, like, an API endpoint to, to start them and hit them from anything, and so I think that's also, like, a pretty powerful pattern.

**[1:11:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4265s)** I've not really used it really fully right now in prod yet, but that's, um, something I would think about for sure, like cron jobs almost.

**[1:11:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4273s)** Yeah.

**[1:11:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4273s)** Workflows that need to run, like, every night, you know, maybe have a cron that fires that or something.

**[1:11:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4279s)** All right, cool. Thanks.

**[1:11:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4280s)** Yeah. Great question. All right.

**[1:11:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4304s)** We got about five minutes, and then we're gonna move to the next step. So if anyone's stuck on anything or has questions, don't be shy.

**[1:12:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4326s)** Does anybody have the memes generating right now through the workflow?

**[1:12:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4329s)** All right. One, two, three, four, five, six, seven, eight, nine, ten, eleven, twelve, thirteen.

**[1:12:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4334s)** Nice.

**[1:12:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4335s)** That's amazing.

**[1:12:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4336s)** Post some of your favorites in the, in the Slack.

**[1:12:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4339s)** Yeah. [laughs] Uh, there's no filters left on them, so-

**[1:12:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4343s)** Yes. [laughs]

**[1:12:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4343s)** ... if you like what happened, it's, uh, we did it, and if you are offended, it's not our fault.

**[1:12:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4348s)** This is the-- When you're dealing with memes like this, it really brings out the non-determinism of-

**[1:12:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4353s)** Yeah

**[1:12:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4353s)** ... of this. If it generates offensive ones, we tried to, to curb that, but also these AIs are not great [laughs] sometimes. [laughs]

**[1:12:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4366s)** If people who finished it wanna raise their hands, I'll go around and give you [REDACTED:gender] books.

**[1:12:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4370s)** If you want a, yeah, a free, uh, signed. Are we talking autographs here, Sam, or?

**[1:12:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4373s)** Ooh. [laughs]

**[1:12:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4375s)** Okay. I'll autograph.

**[1:12:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4375s)** Uh, we're talking autographed copies. So the first edition or second edition?

**[1:12:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4378s)** Uh, first edition.

**[1:13:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4380s)** Autographed first edition from, from the CEO of Mastra itself. If you, if you got a meme working and you want, or you just want a book, raise your hand.

**[1:13:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4388s)** Excellent. [laughs] That's pretty offensive. [laughs] It's a pretty offensive meme.[laughs]

**[1:13:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4414s)** This, this gentleman would like a, a book as well.

**[1:13:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4420s)** Awesome. Yeah. Thank you.

**[1:13:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4422s)** What you got?

**[1:13:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4423s)** Places to survive on. This is the Bible on building-

**[1:13:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4431s)** On, yeah, on building agents in TypeScript. Got it.

**[1:13:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4435s)** Cheers.

**[1:14:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4441s)** Oh, these are all point-- This is amazing. [laughs]

**[1:14:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4445s)** Yeah, I got some pretty racy ones by saying, "Why did they put a systems engineer on an open floor plan with the sales folks that are screaming all day?"

**[1:14:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4452s)** That's a fun prompt. [laughs] I love this. [laughs]

**[1:14:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4470s)** That's awesome. Every project is high priority. [laughs]

**[1:14:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4485s)** Yes, sir.

**[1:14:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4486s)** So I come from a data engineering background, and there's something called DAGs in Airflow-

**[1:14:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4492s)** Mm-hmm

**[1:14:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4492s)** ... which are, for whatever reason, culturally, they've caught on. Um, as you [REDACTED:gender] have designed workflows, have you thought of DAGs? Are they similar, dissimilar, um-

**[1:15:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4502s)** Are you talking about directed acyclic graphs?

**[1:15:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4503s)** Yeah.

**[1:15:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4504s)** Yeah.

**[1:15:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4504s)** Control-- What does the control flow look like for workflows?

**[1:15:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4508s)** So far, uh, stuff that I've, I've seen, you know, supported by the semantics of, like, a, a Mastra pipeline. Honestly, um, to be perfectly frank, the place that my mind goes with that is just GraphRAG, like a graph plus retrieval augmented generation.

**[1:15:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4520s)** So, like, some vector database plus a graph, knowledge graph to, like, do traversal, um, to also answer, like, structured questions about entities in addition to, like, semantic search capabilities.

**[1:15:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4530s)** Um, that's honestly what I've built mostly, or I've see-seeing people kind of like, um, po- like, positing is gonna be a next-gen architecture. But so far what I've needed has just been pretty simple pipelines.

**[1:15:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4542s)** Basically, run these steps, branch over here if this happens. Um,

**[1:15:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4547s)** you know, I see the DAG as like, that's like Terraform in my mind from, from DevOps, like, land of like, it must proceed this way, and the entire thing fails if, if like node three, uh, is unhealthy kind of. [laughs]

**[1:16:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4560s)** For that, so in my workflow, I see like success if steps one, two, and three are super expensive-

**[1:16:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4567s)** Uh-huh

**[1:16:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4567s)** ... from like an LLM perspective.

**[1:16:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4568s)** Yeah.

**[1:16:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4569s)** Have you [REDACTED:gender]-- Is it possible to trigger step four?

**[1:16:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4573s)** That's a great question. We were-- Actually, Nick asked if we could s- uh, trigger a specific step. I'm not sure. But the other thing I'll say is that in those cases, that's the other reason I love the pipelines and also even just the concept of steps and agents, because I can do a, a specific model for each

**[1:16:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4586s)** one. So, like, extracting frustrations is like, that's pretty simple and should be fast and cheap. So it's like do 4o, or even something simpler. Or maybe even get away with like a seven billion parameter model that's deployed on like Cloudflare workers.

**[1:16:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4597s)** Yep.

**[1:16:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4598s)** Right? And then which c-- It's like essentially free. Um, that's like-- And that, that question, by the way, this is like the f-- uh, like how do you right size AI application workloads like that is top of mind for everybody now.

**[1:16:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4608s)** Everyone's asking that question. It's like, how do I get the infra to s- be what's correct for the workload I have?

**[1:16:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4614s)** And-

**[1:16:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4614s)** I think everyone's trying to figure that out. Yeah.

**[1:16:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4616s)** And, and another thing, like you can explore different ways of doing this. Uh, when we first started with this, we had all of these steps as tools.

**[1:17:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4623s)** Yeah.

**[1:17:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4623s)** And then kinda let the AI decide when it should call them. Um, so that could be another approach depending on if it can intelligently skip steps, um, it might be able to do that.

**[1:17:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4634s)** Um, there is a question. Is, uh, this is in our chat, right? Or is it, is it-

**[1:17:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4638s)** Yep.

**[1:17:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4638s)** I'm looking. Okay. So there's a question. Is, is there a way to implement or configure caching with Mastra? I think the answer is yes. Yeah, for sure.

**[1:17:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4645s)** Yeah. This-- So I, I did imple- I did implement the, uh, Imgflip this time.

**[1:17:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4651s)** Uh-huh.

**[1:17:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4652s)** So when I, when I tried it recently, it was still-

**[1:17:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4655s)** The same error.

**[1:17:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4656s)** Totally.

**[1:17:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4656s)** Show me the, your .env file, if you would.

**[1:17:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4666s)** Okay. Yep. Okay.

**[1:17:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4669s)** I might have to do fix a few more of those.

**[1:17:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4672s)** Yeah. Right.

**[1:17:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4674s)** I think it-

**[1:17:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4675s)** That looks right to me, assuming those are your actual creds.

**[1:17:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4679s)** Yeah.

**[1:17:59](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4679s)** And then the other thing is, did you, uh, did you restart environment var env?

**[1:18:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4683s)** I, I saved it, and then I, then I, uh...

**[1:18:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4691s)** Think that user and password combination.

**[1:18:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4693s)** So it's saying it's still saving.

**[1:18:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4696s)** Oh. So restart it now 'cause I bet you-- Did you update env while that was running?

**[1:18:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4701s)** Correct.

**[1:18:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4702s)** So if you restart it, it should, um, pick up the new .env, and let's see if it's the same error or not.

**[1:18:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4708s)** Okay. So we got...

**[1:18:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4711s)** Yep. Yep.

**[1:18:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4721s)** So we-

**[1:18:42](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4722s)** Yep, exactly. Yep.

**[1:18:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4728s)** Uh, what did I say badly?

**[1:18:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4729s)** Bad food. Yeah. Nice. [laughs]

**[1:18:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4733s)** I thought it was because it was two words instead of one.

**[1:18:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4736s)** It might still have a-- Is there an extra space anywhere in-- 'Cause I had that issue even after I had the correct values. Like there has to be-

**[1:19:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4742s)** All right. Let me switch. All right.

**[1:19:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4746s)** Yeah, still saying that.

**[1:19:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4747s)** How long should it take for the shirt to-- Like the MCP shirt? Oh, uh, it'll take a l- a few weeks probably. Oh, no, I mean like- Oh. Did I miss my open- Is it not going through?

**[1:19:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4757s)** I'm key. Did it try and execute the tool? Yeah. Uh, what- Try a different key. What, um- I don't think it's a problem with the AI, right? 'Cause that's-

**[1:19:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4765s)** Client API. No, no, no, it's, it's definitely not. This is-

**[1:19:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4767s)** For sure.

**[1:19:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4767s)** It's just the-

**[1:19:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4768s)** It, it should be relatively fast. Is there an second time trying?

**[1:19:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4772s)** Waiting for approval

**[1:19:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4773s)** It is-

**[1:19:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4774s)** Ah, okay. Uh, good to know. Let's try that.

**[1:19:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4778s)** I don't think you [REDACTED:gender] have an order Linux to maybe put that in there. [laughs]

**[1:19:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4784s)** We should. [laughs] Um, so I can show this now.

**[1:19:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4790s)** No, I guess.

**[1:19:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4791s)** Uh, so if you go, if you have it installed, which I do, um-

**[1:19:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4796s)** By changing it in here though, it'll-

**[1:19:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4797s)** Down in here, I have MCP shop set up. This is Claude, by the way. Uh, hey bro, I hear I can get a shirt.

**[1:20:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4806s)** You can also do the-

**[1:20:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4807s)** Let's see if it works

**[1:20:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4808s)** Should I do install or just, you know, just refresh the server, make sure that's all inside.

**[1:20:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4813s)** Pondering T-shirt potential. That was awesome.

**[1:20:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4816s)** Thank you. Here.

**[1:20:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4817s)** Ah. I can't provide physical shirts or merchandise. That's interesting.

**[1:20:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4823s)** I want you...

**[1:20:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4825s)** Is it connected?

**[1:20:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4833s)** Should be connected. Nope. That's the problem. There we go.

**[1:20:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4844s)** Try that again.

**[1:20:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4845s)** Oh, that's okay. Yeah, it's, it's, it

**[1:20:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4851s)** Hey, bro, I hear I can get a sweet MCP shirt now that we're maybe connected.

**[1:20:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4855s)** Yeah.

**[1:20:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4856s)** Yeah. Cool. So it pops up. We'll allow that.

**[1:21:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4867s)** You can definitely get an MCP shirt. There's one available right now. Here's what you can get.

**[1:21:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4872s)** Minimal design. I don't know that it says context is everything, but it might. [laughs]

**[1:21:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4885s)** Yeah, I don't think it says that.

**[1:21:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4886s)** Yeah. Go to the last one.

**[1:21:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4888s)** Oh. Oh, yeah. Okay. It does. [laughs]

**[1:21:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4892s)** Context is everything.

**[1:21:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4893s)** Yep.

**[1:21:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4894s)** Nice. [laughs]

**[1:21:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4896s)** Cool. Uh, so it just needs for me my company name, my mailing address, and my T-shirt size. So I'll say XL, um, One Infinite Loop.

**[1:21:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4910s)** And company name, uh, WorkOS. Oh, it needs my city, state, and zip code. I don't, I don't know what that is for Apple. Um, so I'll just... I'm, I live in Omaha.

**[1:22:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4935s)** Oh, and look at that. It's gonna buy my shirt.

**[1:22:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4945s)** And it's ordered.

**[1:22:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4949s)** We will, we will actually send you a shirt, so be, be sure to-

**[1:22:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4952s)** Yeah

**[1:22:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4952s)** ... be sure to submit it while you're here.

**[1:22:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4953s)** You can also ask things like, um, "Can you tell me about my order?"

**[1:22:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4959s)** I have a question. Technically on Cloudflare, deployed on WorkOS.

**[1:22:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4966s)** Uh, it's deployed on... Is, is this-

**[1:22:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4968s)** You put it on Cloudflare.

**[1:22:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4969s)** Yeah.

**[1:22:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4970s)** Yeah.

**[1:22:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4970s)** I have a version deployed on Cloudflare. Um, this one I think is, it might be deployed-

**[1:22:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4974s)** The original MCP shop?

**[1:22:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4975s)** Yeah.

**[1:22:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4975s)** Probably on Vercel.

**[1:22:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4976s)** I think it's, yeah, Ver- it's deployed to Vercel, um, for this specific instance of it. I, I have a talk on Thursday where I'm also, I have the same thing deployed to Cloudflare.

**[1:23:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4985s)** So, um, we'll go into the code, and I can send out the repo for that. But, um, yes, that one just saves it, saves the info to a KV store, uh, and then that's, that's what's used to order the shirts.

**[1:23:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=4998s)** Uh, you can deploy MCP servers to Cloudflare now using WorkOS as the auth layer.

**[1:23:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5002s)** Yeah.

**[1:23:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5003s)** So, so-

**[1:23:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5003s)** And then-

**[1:23:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5004s)** Uh, feel free to check that out. We have a blog post and a couple of tutorials.

**[1:23:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5006s)** Yeah.

**[1:23:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5006s)** Yeah.

**[1:23:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5007s)** That's the thing. It's using WorkOS to do that auth. You didn't see it 'cause I'm already authed in, but when I hit Connect, it opened up and it was do-- completing that auth flow to get me a token so that I could, uh, do that here.

**[1:23:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5018s)** And you can see that in here, it's got, like, my order information.

**[1:23:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5024s)** Um, I don't know. Do you know my name and email? Which is totally not something I've said yet.

**[1:23:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5035s)** But, but also to tie it again, uh, back together, right? 'Cause again, it's, like, toy, it's fun, got a T-shirt, but imagine this as an e-commerce workflow, right?

**[1:24:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5043s)** Yeah.

**[1:24:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5043s)** This is what people are building. Like, this is what everyone's trying to figure out how to do correctly. What I actually wanna do is just go, I'm in a hurry, I wanna get on the page and say, "It needs to be a product exactly like this.

**[1:24:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5051s)** Does it support that? Okay, fine, go. Not forty dollars, less than that." Right? That's what everyone wants to do. Um, and so that's what this interface is.

**[1:24:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5058s)** Yeah. Pretty soon you'll be social engineering your way through LLMs to get a free shirt-

**[1:24:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5062s)** Yep

**[1:24:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5062s)** ... when it's not free.

**[1:24:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5063s)** Yep. [laughs]

**[1:24:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5065s)** I can't wait for the future.

**[1:24:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5067s)** Mm-hmm.

**[1:24:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5069s)** Uh, cool.

**[1:24:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5070s)** These are generating these.

**[1:24:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5071s)** Yeah. Let's, let's, uh, look at the workflow. So I switched over to the step three branch, which is the end of step two, uh, where you should be at.

**[1:24:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5079s)** And you've got a new meme generation workflow, uh, and it's got, you know, a bunch of schemas set up for the input and output schemas, uh, and all of the steps set up to run each of these.

**[1:24:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5092s)** And, you know, that's the code for it. Let's go look at the, the actual, get out of here, um, the tools in Mastra. So I'll refresh this and go back to work- nope.

**[1:25:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5106s)** Workflows. There we go. Now we have our meme generation workflow, and it's got four steps. And so this is a little bit better, a little, little more detailed in what, what it's doing.

**[1:25:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5115s)** Um, it's got, not including these mappings, it's got our extract frustrations, find base meme, generate captions, generate meme.

**[1:25:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5125s)** Oh, come on. Uh, and then a final mapping. Um, and so, I don't know. Someone give me a work frustration.

**[1:25:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5135s)** Somebody ate my sandwich out of the fridge

**[1:25:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5139s)** When no one in the workshop is-

**[1:25:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5143s)** Someone was too busy preparing a workshop to review my PR. [laughs]

**[1:25:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5148s)** Nick

**[1:25:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5150s)** No, never. [laughs] And won't review my PR. That's a made-up one. Um, so yeah, it can run-- You can see it running. Um, and then we can go-- we can see all of the steps are now green, and so we can see the input and debug the input and output on each of the steps.

**[1:26:10](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5170s)** So there's the input that we got, and it gave out a frustration, a communication frustration.

**[1:26:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5181s)** And, oh, I am all sorts of messing this up.

**[1:26:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5188s)** Uh, but we can have it find the base meme and then generate the captions for it. Find out what that is. So when the meeting could have been an email, but everyone is just smiling like it's fine.

**[1:26:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5199s)** That's relatable. Um, but then down in the generate meme one, that's gonna receive the captions. It's gonna receive apparently a meme called Disaster Girl. And

**[1:26:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5213s)** did I mention that these are non-deterministic, and I don't know what it's gonna generate?

**[1:27:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5220s)** Ah. When the meeting could have been an email, but everyone is just smiling like it's fine. [laughs] This is fine.

**[1:27:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5227s)** Yeah.

**[1:27:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5228s)** Um, yeah. So this is fun, right? We can see the workflows, the, the inputs and outputs of it, and we can debug those steps along the way. We can see exactly what is-- what we're starting with and how it progresses through each of the steps, uh, to give us a full workflow, which is awesome.

**[1:27:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5245s)** Um-

**[1:27:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5245s)** We haven't even had to do a deployment yet.

**[1:27:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5247s)** Nope.

**[1:27:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5247s)** And we can just iterate locally, change the prompts, change the schemas until you get it exactly the way you want, and then you haven't wasted time going back and forth.

**[1:27:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5254s)** You've, like, iterated rapidly.

**[1:27:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5256s)** Yeah. And so really easy debugging. That's why we love this tool. Like, it's j- it's just really fun and easy to do. So in the final step, um, the, the final main step we have, uh, we're going to, like, take that workflow now and call it with an agent.

**[1:27:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5272s)** So this is a pretty straightforward step. We're just gonna create an agent, give it a prompt to work with, and give it the, the knowledge of th- this workflow that it can run, and then it'll run it for us.

**[1:28:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5282s)** So instead of having to use that interface, we can use a chat interface, uh, that we're more familiar with and go from there.

**[1:28:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5291s)** And so-

**[1:28:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5292s)** And, and again, to tie it back to actually taking this home and doing something useful with it, like we've gotten to the point where we've described a workflow of steps that completes a discrete task, and maybe that's something that our, our coworker needs.

**[1:28:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5303s)** And then again, maybe they are technical, maybe they're not, maybe they're just in a hurry. So by building them an agent and saying, "Use this workflow," and you, you have the ability to call this workflow, that becomes an ideal interface to give to our colleagues to start using this.

**[1:28:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5316s)** And then something that they used to have to do piecemeal, they're just now firing off a chat request, and it's done for them automatically.

**[1:28:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5324s)** Yeah. Yeah, so with this, you'll learn what agents are, how you give them instructions, um, the memory systems for them, the workflow integration, uh, through Mastra, and then how you can test them in the playground.

**[1:29:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5356s)** Wow, these are awesome. So these are new community memes pouring in in real time.

**[1:29:22](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5362s)** We finally catch up on Slack messages, but there's already twenty more waiting. Nice.

**[1:29:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5377s)** Yeah, that's a great idea.

**[1:29:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5378s)** Yeah.

**[1:29:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5380s)** There's some great, um, feedback on the framework, [REDACTED:gender], in the, in the Slack channel. There's like some UX requests as well. Let me see. [laughs]

**[1:29:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5391s)** That's great. [laughs]

**[1:30:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5402s)** Too real. [laughs] You can also play with the, uh, prompt, uh, the prompts a little bit to tweak it about what it's-- how it's like analyzing the frustration, the level of frustration, the type of meme, um, things like that.

**[1:30:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5428s)** It's really fun to get a, a vibe for it.

**[1:30:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5430s)** Yeah, indeed. All right. Does everyone more or less have, uh, what they need, or is anyone still stuck on anything? Any last-minute questions or hiccups?

**[1:30:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5444s)** No? Cool. That's amazing. [laughs]

**[1:31:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5463s)** I'm gonna make a T-shirt with that.

**[1:31:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5507s)** Uh, just a, I guess a comment from us, and I guess from the team as well, like honestly, like thanks everybody for coming and building these. We didn't even know this workshop was happening until last week, I think it, it was.

**[1:32:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5520s)** But, um, I mean, previously like so like most of us at Mastra were previously building Gatsby, like I was the co-founder, and so we've been doing open source JavaScript stuff for a while, but it's like pretty humbling when you show up for a conference and actually someone else is giving a workshop- [laughs] -about how to use the thing

**[1:32:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5541s)** that you built. Um, and I think I speak for all of us, so like thanks everybody.

**[1:32:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5546s)** Thanks a lot.

**[1:32:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5547s)** Yeah, thanks.

**[1:32:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5547s)** It's been a pleasure. [clapping]

**[1:32:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5551s)** And on the same side, we didn't know that you were gonna be here until I think like yesterday. [laughs]

**[1:32:35](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5555s)** But we got very excited because then it's like, "Hey, you got a question about Commit? Let's go ask them."

**[1:32:39](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5559s)** Yeah. [laughs]

**[1:32:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5565s)** I'm just personally curious how many folks have or like already have agents deployed at work in prod that they're using for things? Only spoke a couple. How many folks are trying to get them in, into prod right now?

**[1:32:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5578s)** I'd be curious to know what you're using them for.

**[1:33:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5580s)** Yeah. I'd also be curious if anyone wants to share either in the Slack or just call it out or come up to mic, like what are the top use cases that you're thinking of for agents or struggling with?

**[1:33:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5589s)** I'd be curious to know too.

**[1:33:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5592s)** This is such a fun time 'cause there's like, like you, you have to get your head around what it's doing and then get your head around what it can do, and it just, it starts to feel like the possibilities are endless and-

**[1:33:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5603s)** Mm-hmm

**[1:33:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5603s)** ... just super fun.

**[1:33:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5604s)** Yep.

**[1:33:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5607s)** I'm working on chatting with infrastructure.

**[1:33:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5610s)** Oh, nice.

**[1:33:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5611s)** I want to talk about getting around the common operating tools.

**[1:33:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5614s)** Yeah.

**[1:33:36](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5616s)** Our server, um, kind of cluster. We have physical servers that have issues operationally.

**[1:33:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5623s)** Yep.

**[1:33:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5624s)** And end goal is to have a prompt for getting logs, like that.

**[1:33:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5630s)** That's awesome. [inaudible] Yeah. That's awesome. So like you've got, um... So you wanna be able to chat with your infrastructure and like ask questions, like either an in- incident, like show up to the incident and even already have like initial guesses maybe?

**[1:34:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5641s)** Yeah. It's very close.

**[1:34:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5642s)** Yeah. That's awesome. Cool. Any other use cases?

**[1:34:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5647s)** I think that we're finding, um, we're mostly able to just knock out a ton of like low-hanging fruit that folks are doing manually right now. It's, you know, especially with tools like this, like you, you know, create a simple agent or even just a s- pipeline with a few steps and a couple API calls, and that can

**[1:34:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5661s)** like free up hours of somebody's week.

**[1:34:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5663s)** Mm-hmm.

**[1:34:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5664s)** Um, I think that's the part that I'm most excited about right now.

**[1:34:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5666s)** Yeah. It's like all the little paper cuts, you can just so quickly iterate on them and get things going.

**[1:34:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5671s)** Yep.

**[1:34:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5671s)** And not just with the- these tools, but just like vibe coding in general. Like you can, you know, be like, "I'm gonna spend an hour just seeing where I can get to," and-

**[1:34:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5680s)** Yeah

**[1:34:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5680s)** ... it's amazing. [laughs]

**[1:34:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5680s)** It's incredible h-how quickly you can get there.

**[1:34:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5685s)** Always review the code though, please. [laughs]

**[1:34:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5687s)** What's that?

**[1:34:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5688s)** Always review the code, please. [laughs]

**[1:34:49](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5689s)** Yeah. Please review the code, and use tools like GitGuardian before you commit.

**[1:34:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5692s)** Yeah. Yeah, we had our, our AI moment, uh, a couple weeks ago at our last onsite, and, um, we had like a couple hours just to spend doing something with AI, and it-- There was really no prescription to it.

**[1:35:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5712s)** It was just explore and play, and if you can solve a problem, great. If not, you learned something along the way. And, uh, the thing that I worked on was, uh, like ma- as the, the maintainer of several SDKs across several languages, uh, a pain point I saw was like people adding in, you know, very simple PRs

**[1:35:30](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5730s)** to one repo that's like the node repo, the node SDK, and then doing the same thing. It's like adding a new field to the node SDK and then adding the same field to the Ruby, Go, PHP, Kotlin, like all of the SDKs.

**[1:35:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5743s)** I was like, "I wonder if we could do something to alleviate that and make it easier." And after two hours of pure vibe coding with Claude, uh, I had a GitHub action that when you label the first PR that you do, if you just add a label to it, it will go and generate the PRs for every

**[1:35:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5758s)** other repo and just-

**[1:36:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5760s)** In every other SDK

**[1:36:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5760s)** ... automatically PR.

**[1:36:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5761s)** In every other SDK. Yeah.

**[1:36:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5763s)** Yep.

**[1:36:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5763s)** That's awesome.

**[1:36:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5764s)** Were you using like a software engineering framework like Dagger or something to potentially

**[1:36:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5771s)** make the changes for Claude?

**[1:36:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5771s)** Making the-- Oh, that's a great question. Making the changes is one thing, and-

**[1:36:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5774s)** Yeah

**[1:36:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5774s)** ... that's something that, yeah, I think Dagger would make a lot of sense. But-

**[1:36:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5776s)** Would it?

**[1:36:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5777s)** ... what were you doing with that?

**[1:36:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5778s)** I wasn't. I wasn't doing any of that. Um, I vibe coded it, and I actually don't know what the code does. [laughs]

**[1:36:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5784s)** He-- And he had the-

**[1:36:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5785s)** What?

**[1:36:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5785s)** I didn't review it.

**[1:36:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5786s)** Yeah. So he had a four thousand three hundred line, uh, GitHub action-

**[1:36:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5788s)** Yeah

**[1:36:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5788s)** ... that's working great. How?

**[1:36:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5789s)** I wanna hear more about that. [laughs]

**[1:36:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5792s)** But to be clear, we didn't ship it. Uh, it's, it's an experiment. [laughs] Maybe, maybe we will, for sure. Um, but the week after that, I think, um, Claude had come out with like b- the ability to run Claude Code as a, uh, like via an API, so that you could like spin it up, run it, give it

**[1:36:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5810s)** the instructions on what to do, and then let it figure out how to do it, 'cause like most of the code that it generated was just handling how it was gonna do the diffs.

**[1:36:58](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5818s)** And for several hours of that, it was just like, it made the changes I wanted and then deleted the rest of the files, and that wasn't great, you know? [laughs]

**[1:37:13](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5833s)** Um, we're also, for what it's worth, finding, uh, incredible utility with tools like v0.dev. So if you're already in the Vercel ecosystem or have used Next.js, there's now...

**[1:37:21](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5841s)** They're, they were originally conceived of as like rapid prototyping tools that may be for designers or may be for developers. But like an example is that somebody on our marketing and sales team is trying to figure out who would be interesting engineers who are already doing work with MCP to contact about conferences like this, and their workflow

**[1:37:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5857s)** is completely manual, and they're, you know, talking to me about it on a, on a call, and four minutes after they started telling me about it, I had it working like in v0.dev.

**[1:37:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5865s)** And hand it to them and they had a completely separate, you know, tool that's available on a URL that they can just paste in whatever they need essentially and get like the analysis done.

**[1:37:56](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5876s)** Um, and so that was very eye-eye-eye-opening for me 'cause it's-- in some cases now it's faster to create the tool that your colleague needs than it is to continue talking about the tool that your colleague needs and even ticketing it or saying next Tuesday we should try and like...

**[1:38:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5892s)** Sometimes you can literally sit down in v0.dev with like a paragraph, very descript prompt, and get what you need.

**[1:38:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5903s)** Nice. That's pretty good.

**[1:38:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5905s)** So then question.

**[1:38:26](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5906s)** Yes.

**[1:38:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5907s)** Do your salespeople do they respond by saying, "Can I get a keyboard." Now I wanna build that tool.

**[1:38:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5913s)** No.

**[1:38:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5913s)** And I just-

**[1:38:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5914s)** Not in my experience. Not yet. [laughs] Yeah. Totally. I think that's, that's a fascinating question. Yeah. The question is like when, um, folks in other roles that are not traditionally technical see how quickly you can scaffold this stuff, are they all clamoring for the keyboard?

**[1:38:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5927s)** That's not been my experience yet. They're-- I think that's also like part of what the trepidation and anxiety is around, is like, well, now everyone can do it. But then I also comfort myself and say that I define a pleasurable evening as like sitting down for twelve hours on one of these machines and going back and forth

**[1:39:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5942s)** to try and get it to go the way I want. And that's not most people's description of a fun time. So like even when the tools are better, I, I still think you kinda have to find this enjoyable. [laughs]

**[1:39:11](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5951s)** You know what I mean? I don't, I don't... I, I, I think it might change to some degree like when like most generation becomes one-shottable.

**[1:39:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5959s)** Yeah.

**[1:39:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5959s)** And you say, "I want this app," and it's of like this complexity, and most people can get something working immediately if that's correct. I think that'll take a lot of low-hanging fruit off.

**[1:39:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5968s)** But...

**[1:39:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5969s)** It's interesting. I heard, um, some people is that then profit of the lawyers would put their lawyers down in the

**[1:39:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5977s)** CSPs.

**[1:39:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5977s)** They would do what?

**[1:39:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5978s)** Put lawyer, like legal-

**[1:39:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5980s)** Uh-huh.

**[1:39:40](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5980s)** -questions and data into CSPs, and then they literally, uh, almost like one out start telling, "Claude Code, go to XYZ, and tell me what the results are." And so I don't know.

**[1:39:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=5994s)** I kind of feel like from a philosophical point, people just don't see cultures today structured the way these people see AI and other people see other people. They're not the same.

**[1:40:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6007s)** Yeah. I, I think that's super fascinating. And anecdotally, um, it's mostly been lawyers when I've been at meetups that have come up and asked the most like salient questions about GenAI, and they'll say like, "I'm not a coder, but like this is what we're trying to do."

**[1:40:17](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6017s)** Also semantic search and all like the information compression that's available with a lot of the GenAI tools, like I think uniquely speaks to their use case too of there's this gigantic corpus of case law and need to know exactly this right now, right?

**[1:40:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6031s)** Yeah. It's-- But it is, um, it's an intense time I think for that reason. Yeah. Culturally, right? [whispering]

**[1:41:02](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6062s)** What are we doing? [whispering]

**[1:41:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6066s)** Nothing. [whispering]

**[1:41:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6069s)** What do you mean? [whispering]

**[1:41:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6069s)** We've got, uh, five slides left. [whispering]

**[1:41:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6080s)** Okay. [clears throat] Are you [REDACTED:gender] gonna configure an MCP server and MCPServers?

**[1:41:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6094s)** Uh, in this, uh, s-session or in general? Sorry, I didn't-- Right now? Uh, no. Yeah.

**[1:41:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6101s)** But, uh, I have a, I have a- [inaudible] Yeah. Yeah, for the most part. I have a tutorial for you that does that if you want it. [laughs] Thanks. Thanks for coming.

**[1:41:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6107s)** Appreciate it.

**[1:41:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6108s)** Yeah. Thank you.

**[1:41:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6111s)** Yeah.

**[1:41:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6112s)** All right, so we can show the agent piece of it now. Um, so I switched over to the step four branch, uh, which is the end of step three, uh, where we should have the created, uh, agent now that can run, uh, and actually have a conversation with the tooling, uh, which makes it really a lot easier

**[1:42:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6129s)** to work with. Uh, but we still have the power of being able to use the workflow tool to see what's going on and debug the steps along the way.

**[1:42:18](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6138s)** Uh, but now if we go to the Agents tab in Mastra, we've got a meme generator, and this gives us a very sim-- a, a very familiar look and feel.

**[1:42:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6147s)** Gives us a chat window, uh, but it gives us more than that. In the, uh, the sidebar here, we've got an overview. We can see the instructions, uh, that are given to the agent.

**[1:42:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6157s)** So it's a helpful UI agent, uh, or AI agent that's going to help us do that. Uh, it's got some critical steps in there. It's got the workflow that it should follow, um, and telling it what it has access to.

**[1:42:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6170s)** We also can see the model settings, and we can adjust this as we go. So we can add more or less temperature, uh, top-p. We can change all of these on the fly and test it to really hone in on like what works best for whatever we're trying to build.

**[1:43:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6185s)** So I'll ask one more time. Work frustration.

**[1:43:08](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6188s)** Who's got the gnarliest work frust-- Who's the most frustrated at work right now? Raise your hand. And again, you must state your company and your immediate superior's name.

**[1:43:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6199s)** Um, I always get asked to go to large meetings for four hours, and then, uh, I don't speak at all. [laughs]

**[1:43:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6224s)** This bothers you too, I see. Okay.

**[1:43:46](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6226s)** Yes. Uh, meeting fatigue. Um, so now we can just ask the chat

**[1:43:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6232s)** And see the output, and it's much cleaner. It'll actually give us the image inline too, um, which makes it really nice and easy to [laughs] work with. That pointless meeting I was dragged into. [laughs]

**[1:44:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6245s)** But if you scroll up a little bit too, the other thing, uh, to see here is like, so the user asked a question, and you saw that the workflow got run.

**[1:44:12](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6252s)** Um, but now there's also additionally, like, the agent is still chatting, and it's in a familiar way that you already-- if it-- are familiar with if you use GPT.

**[1:44:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6260s)** Um, but then again, just a reminder that this is kind of in-- the ideal interface for, uh, folks that might be your clients or your customers or your colleagues.

**[1:44:27](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6267s)** Yep. And we can see, like, inline what happened. You know, the tool arguments that were passed in, the total result. We can see what tools were called, uh, and how in this case it was the workflow, and here's all of the information, and then the end result that we can actually play with.

**[1:44:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6284s)** Yeah, so this could be, you know, a chatbot that someone is, uh, requesting a report from, an analysis, a SQL query, a new code, a review of code, a review of a design, like a new image.

**[1:44:55](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6295s)** Uh, you can kind of put whatever you want behind the same interface. [typing]

**[1:45:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6316s)** Not really. Not really. [laughs]

**[1:45:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6337s)** It's non-deterministic, [REDACTED:gender]. [laughs] Um.

**[1:45:47](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6347s)** There's, there's no HR for this conference. [laughs] I was told that in advance.

**[1:45:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6351s)** So, uh, kinda to wrap that up, uh, what we built was a multi-step workflow that we could give to a conversational agent who knows how to execute it, knows what to pass into it, and what it's going to get back, and then it can do with that what it will.

**[1:46:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6365s)** It gave us, you know, human feedback. Uh, it wasn't just spitting out JSON in the end. Uh, it was giving us an actual response, and then showing us the image inline and giving us a, a clickable link so that we could go share that image, uh, to whoever we wanted to.

**[1:46:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6380s)** Um, and we were able to create some awesome memes. I highly recommend you deploy this and use it because it's cathartic to really vent to it. Um, and if you're deploying it, the-- your data's safe probably.

**[1:46:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6392s)** I don't know. [laughs] Find out. Do it. So some key takeaways, uh, from this. Uh, we learned about the workflows, agents. We learned, uh, type safety, um, catching errors in that, uh, and the structured generation to ensure re-reliable output, uh, and some of the benefits of Mastra.

**[1:46:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6412s)** Yep. Um, also just say that, that we didn't show this here, but one of the examples that's on Mastra's site you can go check out is, like, a thirty-seven line of code, uh, pipeline that does retrieval augmented generation.

**[1:47:01](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6421s)** And if you've worked-- If you've built those pipelines before, like two years ago, you know, you had to glue together at least three or four libraries, and it was a super crappy experience.

**[1:47:09](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6429s)** Um, so it's just really nice to have a single place that you can go and define that pipeline at a high level. Um, so yeah, excited to experiment more with that as well.

**[1:47:20](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6440s)** There's a ton in here that you can do that we did not even scratch the surface of or, or point to yet.

**[1:47:24](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6444s)** Yeah, for sure. Coming up with, uh, what to do in two hours, it's, uh, not a lot of time.

**[1:47:28](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6448s)** Yeah.

**[1:47:29](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6449s)** And there's a lot, a lot more that we could dig into, and we highly encourage you to. So this was meant as a, a primer. Uh, you, you now have like an example.

**[1:47:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6457s)** Whet your appetite.

**[1:47:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6457s)** Yeah.

**[1:47:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6457s)** Yeah.

**[1:47:38](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6458s)** Uh, now experiment with it. Add things, add tools, um, deploy it with MCP, like figure out how-

**[1:47:43](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6463s)** Share it with your coworkers. Yeah.

**[1:47:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6464s)** Yeah.

**[1:47:44](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6464s)** Ask them to use it, see what happens. [clears throat]

**[1:47:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6468s)** So yeah, explore the tool creation, uh, add a vector database, implement RAG, uh, all of those. And just a final reminder, uh, mcp.shop, um, go order a T-shirt, check it out.

**[1:48:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6480s)** Uh, it's really cool. So thank you. With that, um, we've got fifteen minutes left. We wanted to save that for questions. Any, uh, additional follow-up? Any just general casual conversation about these tools, uh, the fascinating world of AI, anything?

**[1:48:16](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6496s)** Vote on memes that we generated-

**[1:48:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6499s)** Yep

**[1:48:19](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6499s)** ... and see who is the ultimate winner in the Slack channel. [laughs]

**[1:48:25](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6505s)** So I'm giving a talk on agents and workflows tomorrow, and I really liked your agents and workflows slide. Can you bring them up again?

**[1:48:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6511s)** What? I didn't hear what you said.

**[1:48:32](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6512s)** Yes, I didn't hear. Sorry.

**[1:48:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6513s)** Oh, sorry. I-I'm giving a talk on agents and workflows tomorrow.

**[1:48:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6517s)** Uh-huh.

**[1:48:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6517s)** And your agents and workflow slides were really good. Can you bring them up again? [laughs] [laughs]

**[1:48:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6521s)** Sure. We can share them too. They're open source because they're in our repo, and they're in Markdown.

**[1:48:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6530s)** How do you make those in Markdown?

**[1:48:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6532s)** There's a couple tools that Nick, Nick likes.

**[1:48:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6534s)** Oh, yeah, this was sly dot-- uh, Slidev or sli.dev. Um,

**[1:49:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6540s)** yeah, it was something that we switched to relatively-

**[1:49:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6544s)** Twenty minutes

**[1:49:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6544s)** ... not that long ago.

**[1:49:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6545s)** T-twenty minutes before this talk, yeah.

**[1:49:07](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6547s)** Pretty much. Yeah. [laughs]

**[1:49:14](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6554s)** Uh, questions for us or the Mastra team?

**[1:49:23](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6563s)** Uh, do make sure that you-- if you want a shirt, buy a shirt because we will actually send you a shirt. We might not send it this week, but, uh, we're tracking all the orders, and we're going to honor all of them.

**[1:49:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6573s)** So it's a limited edition mcp.shop shirt that will never be seen again. [laughs] [laughs]

**[1:49:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6581s)** And we have the books. We have some here, and I think we brought some in the back.

**[1:49:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6585s)** Yep.

**[1:49:45](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6585s)** As well as some pins. If you take one, uh-

**[1:49:48](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6588s)** If you want an official Mastra book, um, autographed copies are thirty dollars, right? [laughs]

**[1:49:53](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6593s)** And otherwise... [laughs]

**[1:49:57](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6597s)** Cool. Um, but yeah. Yeah, question.

**[1:50:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6600s)** Where's the memory and execution step?

**[1:50:03](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6603s)** The memory and execution step? Um.

**[1:50:06](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6606s)** Yeah. So y-y-you can configure, you know-- We, we configured SQLite for this demo, and that's what's powering, like, the ability as you create additional chats, you'll see the previous chats on the left rail.

**[1:50:15](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6615s)** Um, but there's a ton of different storage drivers. Like, there's the Postgres and everything else, right? Um, so you can basically choose what you need to. Um, and then once you configure the memory, you pass it into either the workflow or agent, um, and then that-- by, by way of doing that, you're telling it can use it

**[1:50:31](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6631s)** essentially. Is that your question?

**[1:50:33](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6633s)** The demo one doesn't have memory.

**[1:50:34](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6634s)** The demo one does have memory. It's using SQLite, and it's-

**[1:50:37](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6637s)** Yes, I saw, but, uh, it says to check the execution step. Where do I find that?

**[1:50:41](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6641s)** Uh, check execution step? Where are you? Let me... Oh, I'll come over.

**[1:50:50](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6650s)** Great talks.

**[1:50:51](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6651s)** Oh, thank you.

**[1:50:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6652s)** Thank you.

**[1:50:52](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6652s)** Thanks so much for coming. Appreciate it.

**[1:50:54](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6654s)** And, uh, yeah, we'll be around, uh, all week, uh, at the conference, so reach out. Uh, we'd love to chat more.

**[1:51:00](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6660s)** Let's talk about just, uh, like, that graph.

**[1:51:04](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6664s)** This is amazing. [applause]

**[1:51:05](https://www.youtube.com/watch?v=FWlRHPZWyHE&t=6665s)** Thank you. [upbeat music]
