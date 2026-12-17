---
title: "Using agents to build an agent company: Joao Moura"
video_id: "Dc99-zTMyMg"
url: "https://www.youtube.com/watch?v=Dc99-zTMyMg"
upload_date: "2024-08-08"
date_precision: "exact"
duration: "13:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2553
---

# Using agents to build an agent company: Joao Moura

[Watch on YouTube](https://www.youtube.com/watch?v=Dc99-zTMyMg) · uploaded 2024-08-08 · 13:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Dc99-zTMyMg-using-agents-build-agent-company))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=0s)** [upbeat music] 10,602,922.

**[00:20](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=20s)** Over 10 million and a half. That's how many agents got executed with crewAI in the last 30 days. [audience cheering]

**[00:31](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=31s)** And this is crazy. I'm so impressed by this because this is real. It's real, and it's moving way faster than most of people think. And I assume most of you here know what AI agents are, but I'm gonna catch you up if you don't real quick.

**[00:46](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=46s)** So LLMs, we all know them, ChatGPT. Turns out great to create content, and they're so good that they almost look they are reasonable. They can choose between left and right, and up and down, and all the other options.

**[00:58](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=58s)** And if you get them to chat with themselves or to a copy of them, guess what? You can leave the room. You have an agent. Basically, it can take its own decisions, it can use the tools, and it can be autonomous.

**[01:10](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=70s)** So if you didn't know what agent was, there you go. Now, you might be asking, "Great. Now what? What's up to me?" Well, we have been building automations as engineers for decades, and usually it starts pretty straightforward.

**[01:24](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=84s)** It's like, "Hey, I wanna go from A to B," but then what happens when you add C and then you add D, and these things can get complex pretty quick, and that's how legacies and headaches are born.

**[01:36](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=96s)** But, uh, turns out that with agents, you don't necessarily need to do that. You don't need to connect the dots. You give it the options, and the agents can adapt to the circumstances that they are met, and they can do that in real time.

**[01:50](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=110s)** So that allows them to build automations that were never possible before, that you couldn't do it. And when you think about the anatomy of these agents and what they look like, they might look pretty simple at first.

**[02:01](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=121s)** You might say, like, well, you have an LLM in the center and you have tasks and you have tools. But once you start to building these things in production for real, you quickly realize that you gotta think about, well, I need a caching layer, I need a memory layer, I need to train them, I need to find

**[02:16](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=136s)** a way to add guardrails, and so much more that goes into that. And then now you wanna like them to talk to each other, and that adds another complexity layer.

**[02:25](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=145s)** And then when they're in a crew, you wanna still think about the caching, but now it's shared and the memory and now it's shared. There's so much that goes into this.

**[02:34](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=154s)** And then you can go one extra level and get multiple crews to talk to each other. All that goes to say that the way that we have been building software is changing a lot.

**[02:43](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=163s)** If you think about the way that we used to do, it's very strong type. All the software that we have built is very strong type. You start with knowing exactly the inputs that are coming in.

**[02:52](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=172s)** It's a form, it's an integer, it's a string. You know what's happening. You're summing it up, you're multiplying, and then you have a very strong output to the point that you can write basically any tests because the behavior is always the same.

**[03:07](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=187s)** But with AI agents and any AI apps, for what it's worth, everything is fuzzy. Uh, you don't know what's coming in. Yes, it's a string, but it can be a CSV, it can be a recipe, it can be a random joke.

**[03:19](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=199s)** And then these models are basically black box, and you don't necessarily know what's coming out of it. And you know what? I love it. So this is happening now, and I'm being serious.

**[03:32](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=212s)** Every single day, 100,000 crews are executed, and I'm talking like every day.

**[03:42](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=222s)** And I, I mean, I have been talking a lot about crewAI, and, uh, crewAI is a, a production-ready library to build and orchestrate multi-AI agents automations. And we'll talk more about that in a second.

**[03:54](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=234s)** And, um, uh, I don't know exactly what like, uh, is the, like the book definition of a production-ready framework, but I'm pretty sure that involves running more than 10 million agents every month.

**[04:07](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=247s)** So, uh, I, I like to claim that. And the fact that we have been building this means that we get a lot of exposure to a lot of use cases.

**[04:15](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=255s)** What are people building out there? How they are using this? And it's so good. Before I move along, really show of hands real quick, who has tried crewAI? Raise your hands.

**[04:26](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=266s)** I like this, but we are gonna get a even higher number. So I'm João. My name is kinda hard to pronounce. I go by Joe sometimes. Nice to meet you.

**[04:36](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=276s)** I'm the CEO and founder of crewAI, and the way that I built this company has been a very interesting journey. Everything start back in Brazil. I'm a long way from home, and everything started with my wife.

**[04:49](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=289s)** I'm very blessed to have a very smart wife, and I have been working Clearbit for many years before starting crewAI. And my wife told me, "You know what? You're building a lot of interesting stuff with like LLMs.

**[04:59](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=299s)** You should be sharing more about it online." But I suck at writing LinkedIn posts. So as a good engineer, I was like, "Hey, I'm gonna write some agents to do that for me."

**[05:08](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=308s)** It turns out it fucking work. [audience laughing] I got so many views. Everyone's going into my LinkedIn, and I was sold. I was like, "You know what? I want to automate my life away.

**[05:19](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=319s)** I don't wanna do anything anymore. I'm gonna just relax." Well, to my surprise, it didn't turn out that way. Uh, and I start to building crewAI because I want to use the same thing to build more and more agents.

**[05:31](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=331s)** The problem was all that happened in my anniversary.

**[05:36](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=336s)** So you can see that I was having a lot of fun, but at the same point, my wife doesn't like me to spend too much time in the computer when we're in the holidays.

**[05:44](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=344s)** Uh, but little did she know that I was working super early, and I was hacking away, and I was building crewAI. And things start to cook off, and we start to getting bugs, like rabbit hole reports, hallucinations, tool errors.

**[05:57](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=357s)** I'm not gonna lie, things got a little crazy for a hot second there for us, but turns out with that also came a great community. Over 16,000 stars in GitHub.

**[06:07](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=367s)** Uh, a g- a Discord community with over 8,000 people. And then [REDACTED:username] create a Reddit. I didn't know, but we have a Reddit, and that's amazing. And then not too long after that, engineers start to, like, reach out, and then companies start to reach out, and I'm talking about hundreds of thousands of people, and I'm like, "All

**[06:25](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=385s)** right, we need to scale this up." But then how we do it? How do we scale a company in such a competitive market? Guess what? The answer was in front of me all along.

**[06:35](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=395s)** We need agents. [laughs] And so did I build some damn agents. So let me tell you how I start. I was like, "Hey, let's start simple." This is a company.

**[06:44](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=404s)** What do we need? We need marketing. So I build a marketing crew. I was like, "I'm gonna build first a content creator specialist, a social media analyst, a senior content writer, and a chief content officer."

**[06:58](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=418s)** Bring them all together. This is my marketing crew. I'm gonna shovel in rough ideas that kinda suck, and I wanna get something great. So they're gonna check X and check LinkedIn and what other people are talking about this.

**[07:10](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=430s)** They're gonna search Internet and learn more about the topic. They're gonna look at my previous experience, and they're gonna give me incredible draft, and then I start to posting it out.

**[07:19](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=439s)** And again, guess what? It worked. We got 10X more views in 60 days. 60 freaking days, and I was loving it. But

**[07:30](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=450s)** with that came a problem. I was like, "Well, I need to move on. I, I need to, like, now serve these people. How do I qualify them?" Well, I need to go the next level.

**[07:39](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=459s)** I did a simple crew. I'm gonna step up the ladder. I'm gonna do the next step, the higher impact but lower risk. So this is what I did. I did a lead qualification crew.

**[07:49](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=469s)** So I was like. I'm gonna bring up a lead s- analyst expert. I'm gonna bring an industry researcher specialist and a strategic planner. I'm gonna wrap them together into a lead qualification crew.

**[07:59](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=479s)** I'm gonna shovel in my lead responses, and I want them to analyze the answers. I want them to compare them with my CRM data. I want them to research the industry and give me, like, a score, use cases, talking points, so I can jump in a meeting right away.

**[08:13](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=493s)** Guess what? It working. The problem is it working too well. [laughs]

**[08:20](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=500s)** I end up doing 150-plus customer calls in two weeks. It was crazy. You know what? I don't regret it. I love it. So this is what happened. I start to expand more.

**[08:32](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=512s)** Let's build more crews. We have marketing. We have lead qualification. Let's do code documentation. So if you try Crew, all those docs, we didn't write it. Agents do it for us.

**[08:41](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=521s)** And I was like, "I wanna do more," and start to do email and do more and more, and it works, so to the point that these are some of the companies.

**[08:49](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=529s)** They're now building with Crew. They're using Crew, and it's insane to me. And hey, if you don't like these companies, you don't believe that, well, believe some of our investors, Dharmesh, CTO of HubSpot, or Jack Altman.

**[09:01](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=541s)** I mean, they can vouch for us. We are doing pretty well. And what about the future? Like, where, where is this thing going? Well,

**[09:09](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=549s)** as an LLM model, I can't... No, I'm kidding. [laughs] [laughs] So actually, the genie's not getting back in the bottle. This is gonna be huge, bigger than the Internet. We all know it.

**[09:20](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=560s)** Like, this, this is not going back. People are not gonna stop using agents from one day to the other. Well,

**[09:27](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=567s)** this is my advice for you. Be an early adopter. Don't wait for other use cases. Start simple. Expand to low risk and high impact. That's what we did. But hey, I'm not gonna finish here.

**[09:39](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=579s)** In crewAI, we are known because we ship damn fast. So I'm gonna make some announcements of some of the stuff that we are working that I'm super excited about.

**[09:48](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=588s)** First thing, your agents need tools, right? So why don't you let them build their own tools? So we are working with code execution, what it means that in the new version, all you gotta do is create an instance of automated coder command line code executor.

**[10:04](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=604s)** Come on, you're not buying this. I'm not AutoGen or whatever other framework you're using. We're crewAI. All you gotta do, it's one flag, allow_code_execution. That works. Our agents can code now.

**[10:13](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=613s)** You don't have to worry about this. [laughs] Another thing that we are working on, you know how you do when you hire a new employee? You train them. Why not do that with your crew so you can get consistent results over time?

**[10:25](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=625s)** Well, there's a new feature, train your crew. It's a new CLI. You can run that, and you can give instructions to it, and that's gonna become baked into the memory of your agents to the point they are gonna give you consistent results every time moving forward.

**[10:38](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=638s)** But we're not stopping that as well. There's more. You know what? I like to think about us as we don't see agent colors. We want all the agents, so bring them all.

**[10:50](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=650s)** We're a universal platform. Bring any third-party agent. You know your LlamaIndex agent, your LangChain agent, your AutoGen agent? I mean, I don't know why you would use anything else because you got Crew, but hey, come on.

**[11:01](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=661s)** You can bring them into the party, and they're gonna have all the crewAI agents features, the shared memory, the same tools. You're gonna be able to use all of them if you want.

**[11:10](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=670s)** And then, again, the best thing about all this, you can try it today. We just ship the version before I come on the stage. And if you wanna try it right before this call or later in the day, you can give it a try.

**[11:22](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=682s)** It's a new version. It's live. And if you, again, that is not exciting enough, maybe you wanna hear from another of our investors, Andrew Ng. So you go and check it out.

**[11:31](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=691s)** We put together a two-hour course on how to learn about crewAI, and all you gotta do is go to learn.crewai.com. And final thing, I promise. I know that we are right at time.

**[11:44](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=704s)** Bear with me. This conference has been one of the best conference I have been. Who here agrees with that?

**[11:50](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=710s)** Whoo. [claps]

**[11:52](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=712s)** Right? There's one thing, though. I heard a lot of, like, theory, a lot of, like, coming soon type of news, and I don't know about you, but I'm a little sick of that.

**[12:05](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=725s)** So why don't we actually start to bring some, like, agents into production?

**[12:11](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=731s)** So I wanna talk about CrewAI Plus. It's our enterprise offering, what some of those companies that I showed you were, are using it. And with CrewAI Plus, now you build your crews the way that they're running on your terminal, but you basically can select them, push them to GitHub.

**[12:24](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=744s)** In three minutes, they become an API, and I'm talking about a real API. I'm talking about auto-scaling, protected by a bearer token with a private VPC, everything that you need to run these things in production.

**[12:36](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=756s)** And then you can also, like, one click away, export that into a React component, and now you basically have a UI that you can demo, and you can customize it any way that you want.

**[12:44](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=764s)** So you can basically connect your agents, like, in a few minutes to anything.

**[12:49](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=769s)** And there is more. For the first 50 companies that sign up using this link, we're gonna give you access to CrewAI Plus in less than 24 hours. And I also got one extra thing.

**[13:01](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=781s)** You don't even have to build your first crew. Turns out I pulled an all-nighter. I have a crew that can build your crew. [laughs]

**[13:09](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=789s)** You heard me right. Based on your email and your company name alone, this crew is gonna run. It's gonna create your crew, push into a GitHub repository, and that can be the first crew that you deploy on CrewAI Plus.

**[13:19](https://www.youtube.com/watch?v=Dc99-zTMyMg&t=799s)** So hey, why don't we leave at that? It's starting to become a little, like, uh, ugly for the other guys. So hey, thank you so much. I catch you in conference. [claps] [upbeat music]
