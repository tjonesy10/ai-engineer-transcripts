---
title: "Using Spec-Driven Development for Production Workflows - Erik Hanchett, AWS"
video_id: "IddXPepIAS4"
url: "https://www.youtube.com/watch?v=IddXPepIAS4"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "17:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3289
---

# Using Spec-Driven Development for Production Workflows - Erik Hanchett, AWS

[Watch on YouTube](https://www.youtube.com/watch?v=IddXPepIAS4) · uploaded 2026-06-28 · 17:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/IddXPepIAS4-using-spec-driven-development-production-workflows))

## Transcript

**[00:00](https://www.youtube.com/watch?v=IddXPepIAS4&t=0s)** Hey everyone, my name is [REDACTED:username], and today I want to tell you guys all about spec-driven development and how you might use it in your workflows today. So there's a couple of things we want to talk about.

**[00:11](https://www.youtube.com/watch?v=IddXPepIAS4&t=11s)** First, what is spec-driven development? And then how can it make you a better and faster coder? So we just don't want you to code faster, but we want you to actually create higher quality code from it.

**[00:25](https://www.youtube.com/watch?v=IddXPepIAS4&t=25s)** And I think really spec-driven development helps you with this, and I'm going to explain why and how. It's a structured-- specifications are created before any code is written. That's the definition of really the specs or the requirements of this spec-driven development, and it goes to the heart of what it is.

**[00:43](https://www.youtube.com/watch?v=IddXPepIAS4&t=43s)** So what we're doing is we are writing these Markdown files. We're writing the specifications and the design document before any of the code is written. And this actually works really, really well with large language models and our coding assistants that we use.

**[00:59](https://www.youtube.com/watch?v=IddXPepIAS4&t=59s)** And I'm going to show you exactly how that works.

**[01:03](https://www.youtube.com/watch?v=IddXPepIAS4&t=63s)** Now, a question I sometimes get is why? Like, why should we use this spec-driven development workflow? And then how can we do it? So to answer that why question, I kind of like to think about our coding assistants, our large language models that we're using every day as sort of like AI interns.

**[01:23](https://www.youtube.com/watch?v=IddXPepIAS4&t=83s)** You need to really prompt them. You really need to push them the right way, no pun intended with the prompting. So you really need to guide them because if you give them just a little bit of, of leeway, they will go off the rails.

**[01:37](https://www.youtube.com/watch?v=IddXPepIAS4&t=97s)** And really, the spec-driven development helps guide them in the right direction. I remember when I was an intern in one of my first jobs, we had a VP that would walk around, and he would just come up with random ideas off the top of his head.

**[01:50](https://www.youtube.com/watch?v=IddXPepIAS4&t=110s)** And when he told me it, I would drop everything and work on it. And then later my boss would be like, "Hey, Erik, why did you drop everything?" "Well, the, the VP said something."

**[02:00](https://www.youtube.com/watch?v=IddXPepIAS4&t=120s)** And then I learned about, well, you got to take his information that he gives you, write it down, put it in your schedule, talk to me-- talk to my manager about it.

**[02:09](https://www.youtube.com/watch?v=IddXPepIAS4&t=129s)** So I was a little too eager. And this is what AI, uh, interns or basically these large language models do nowadays, and we got to be careful about it.

**[02:18](https://www.youtube.com/watch?v=IddXPepIAS4&t=138s)** I didn't really give you too much of introduction, so I'll give it to you now. My name is [REDACTED:username]. I'm a senior developer advocate at AWS. I have over fifteen plus years of software development experience.

**[02:31](https://www.youtube.com/watch?v=IddXPepIAS4&t=151s)** Uh, and if you want to connect with me, you can check out LinkedIn. That's probably the best place to go. Uh, just look for [REDACTED:username] and, uh, yeah, talk to me, follow me.

**[02:41](https://www.youtube.com/watch?v=IddXPepIAS4&t=161s)** I'd love to talk to you more about it.

**[02:44](https://www.youtube.com/watch?v=IddXPepIAS4&t=164s)** Another question when I-- that people often ask me a-about spec-driven development is: Can't the latest frontier models just do everything for us already? Why do we need this? And while I do say that the models are getting better and better every year and, and every release, sometimes incrementally, sometimes by leaps and bounds, it's still not perfect.

**[03:05](https://www.youtube.com/watch?v=IddXPepIAS4&t=185s)** And giving the large language model, these models more context is actually really important because it does help guide it in the right direction. And with our software com-- always changing and with the requirements always changing, uh, and with new paradigms and shifts, you always need to kind of guide it where it needs to go.

**[03:23](https://www.youtube.com/watch?v=IddXPepIAS4&t=203s)** Some large language models, some harnesses are starting to think more about this and adding in a little bit more of a thinking or planning mode before it jumps into when it writes code.

**[03:34](https://www.youtube.com/watch?v=IddXPepIAS4&t=214s)** But there's nothing better than actually having those documents created and having you be in the middle before it jumps into the n- that next part with it creating code.

**[03:46](https://www.youtube.com/watch?v=IddXPepIAS4&t=226s)** So let's keep a few things in mind before we get too far. There is quite a lot of information out there. I have some opinions. These are my opinions.

**[03:56](https://www.youtube.com/watch?v=IddXPepIAS4&t=236s)** Uh, let me know. Connect with me on LinkedIn if you agree or disagree, but I think you need to keep these in mind before using spec-driven development or vibe coding or anything in between.

**[04:06](https://www.youtube.com/watch?v=IddXPepIAS4&t=246s)** We have to-- You have to be careful with context. Now, I told you before that spec-driven development gives you a lot of context that gets fed into that large language model, but sometimes you have too much of a good thing.

**[04:17](https://www.youtube.com/watch?v=IddXPepIAS4&t=257s)** Uh, what you need to do is when you are working with these large language models, usually you create like an AGENTS.md or CLAUDE.md at the beginning with some information in it.

**[04:28](https://www.youtube.com/watch?v=IddXPepIAS4&t=268s)** I would be very careful not to put too much information or too little information in that. Kind of like that Goldilocks zone of information is what you need. So you just need to give it enough rules and guidelines that it knows what to do.

**[04:41](https://www.youtube.com/watch?v=IddXPepIAS4&t=281s)** Uh, we call it steering docs in Kiro, which I'll mention about in a minute, but you just got to be very careful what you put in those documents. I also highly recommend when you're using spec-driven development to use skills.

**[04:54](https://www.youtube.com/watch?v=IddXPepIAS4&t=294s)** Skills are like instruction files that you can give to your coding agents that are ran on demand. So usually they have keywords in them, and when the coding assistant sees those keywords, they'll activate the skill, or you can do slash and the skill name and then run it.

**[05:10](https://www.youtube.com/watch?v=IddXPepIAS4&t=310s)** But this actually really helps when you're doing the spec-driven development process. You can actually add skills, um, when it creates your design documents or whatever else. You can use those in parallel or with the spec-driven development or when you actually implement the tasks.

**[05:26](https://www.youtube.com/watch?v=IddXPepIAS4&t=326s)** And just be careful about giving too much trust. Uh, remember everything in the spec-driven development flow is you, meaning that you are the human in the loop, so to speak.

**[05:38](https://www.youtube.com/watch?v=IddXPepIAS4&t=338s)** You need to be the code reviewer of all the code that's generated through this process. You need to be interactively looking at the design documents and the requirements documents that are created because at the end of the day, if something goes wrong, you are the person that are going to be blamed for it, not the agent.

**[05:59](https://www.youtube.com/watch?v=IddXPepIAS4&t=359s)** And, uh, that's not to say that we don't use tools to help do code reviews. Someone once told me like, "Are you saying you're the human in the loop?

**[06:06](https://www.youtube.com/watch?v=IddXPepIAS4&t=366s)** You do the code review and no one else?" Of course, we might have multiple be doing-- people doing code reviews and definitely use your normal AI coding

**[06:14](https://www.youtube.com/watch?v=IddXPepIAS4&t=374s)** assistants and, and review tools to help you review any pull requests that you create

**[06:20](https://www.youtube.com/watch?v=IddXPepIAS4&t=380s)** or CRs. So let me give you a little bit of a history lesson of where we have been, especially at AWS. We, uh, saw this need, especially from our teams and our customers, that they were vibe coding, they were using these coding assistants, but they weren't getting the outputs that they wanted.

**[06:42](https://www.youtube.com/watch?v=IddXPepIAS4&t=402s)** And what we saw is this, these customers were using this bespoke pattern of having the agents, the coding assistants create, uh, these full-blown requirements documents and these di- design documents.

**[06:55](https://www.youtube.com/watch?v=IddXPepIAS4&t=415s)** And we decided to create a application to kind of do this all for them. So we released Kiro, uh, l- earl- late last year in a general availability. It's our new AI IDE coding assistant.

**[07:11](https://www.youtube.com/watch?v=IddXPepIAS4&t=431s)** We also have a command line interface or CLI version, which is just as popular. I think right now it's switching. Most people are starting to use CLIs more often than IDEs, so if you like to do that, you can use the CLI.

**[07:25](https://www.youtube.com/watch?v=IddXPepIAS4&t=445s)** But what we really focused in on with Kiro is, you can see in these screenshots, is this Vibe and Spec mode. So s- we're gonna jump into Spec mode in a little bit, but we really thought this really encompassed what we were hearing from our customers.

**[07:38](https://www.youtube.com/watch?v=IddXPepIAS4&t=458s)** That people wanted more ways to work with larger features and more complex projects, and they really needed the coding assistant to know exactly what their project was doing.

**[07:52](https://www.youtube.com/watch?v=IddXPepIAS4&t=472s)** We also released the website at kiro.dev. Feel free to, after this presentation, to go check it out. You can download our CLI, our IDE, and give it a whirl 'cause, uh, you know, we're really proud of it.

**[08:04](https://www.youtube.com/watch?v=IddXPepIAS4&t=484s)** It's fun. When we released this, it actually went a little bit viral. We got tens of thousands of downloads. A lot of people were asking us, asking us about Kiro, so we were really happy to, to release this.

**[08:14](https://www.youtube.com/watch?v=IddXPepIAS4&t=494s)** And we actually, uh, we... When we set it up in preview, we had so many downloads we had to put a gate in front of it. And then people found ar- around the gate, but now it is publicly available for everyone to try and, and, and give it a shot.

**[08:28](https://www.youtube.com/watch?v=IddXPepIAS4&t=508s)** But I don't want this to be, uh, a half-hour pitch for Kiro. You can do this process, spec-driven development, without Kiro, and there's a few, few ways. One is that you, um, basically you have to just...

**[08:41](https://www.youtube.com/watch?v=IddXPepIAS4&t=521s)** You could do this manually with anything. You could tell the, your assistant, your large language model to include the following. First is the user requirements. You would tell them, "Please, based on XYZ, create a whole set of user requirements."

**[08:55](https://www.youtube.com/watch?v=IddXPepIAS4&t=535s)** Now, you can feed it your own user requirements beforehand and say, "Okay, use this as a basis," or you can have the editor or the AI IDE, uh, go ahead and create it for you.

**[09:07](https://www.youtube.com/watch?v=IddXPepIAS4&t=547s)** Then you look back and forth with it, make sure it's okay. Then you tell the assistant to create the design document. Then you look back at that, and then you have it create the implementation details.

**[09:18](https://www.youtube.com/watch?v=IddXPepIAS4&t=558s)** These are the, the tasks list, the tasks one by one to actually implement it based on the requirements and the design document you created. So you could do this kind of a manual way if you like.

**[09:30](https://www.youtube.com/watch?v=IddXPepIAS4&t=570s)** I'll give a shout-out to Spec Kit. This is GitHub's open source way of doing this process. You can install in a, in a variety of different coding assistants.

**[09:41](https://www.youtube.com/watch?v=IddXPepIAS4&t=581s)** Now in Kiro, you have this la... This is the IDE version. We have Plan mode inside the CLI if you prefer the CLI. But in the IDE, you would choose Spec, and then you would go ahead and give it a prompt.

**[09:54](https://www.youtube.com/watch?v=IddXPepIAS4&t=594s)** So in this case, I could say like, "Build a movie MCP server to keep track of movies I've watched," or, "Build an, a movie website," whatever you want. Now, you're probably thinking, "Is this spec only good for greenfield brand-new projects?"

**[10:07](https://www.youtube.com/watch?v=IddXPepIAS4&t=607s)** And I would say absolutely not. I've seen existing apps that are years old have dozens and dozens of these different spec files in them. In this example, it's kind of more of a greenfield, but you can definitely use it for existing legacy projects as well.

**[10:22](https://www.youtube.com/watch?v=IddXPepIAS4&t=622s)** It thinks... It, it works very well. And I would just say that these are really good for when you're doing in-depth features, when you n- your project needs a little more upfront planning, uh, and you just wanna build things in a structured way for-- definitely works really well with complex projects.

**[10:38](https://www.youtube.com/watch?v=IddXPepIAS4&t=638s)** We actually added a spec mode for bug fixes too, so you can use it for smaller things, though you may wanna just kinda vibe code those things instead.

**[10:49](https://www.youtube.com/watch?v=IddXPepIAS4&t=649s)** Here's what our requirements document looks like. So in the first part, it creates this, uh, requirements phase, where it's in this EARS format, and it gives you the introduction, like the requirements, the user stories.

**[11:01](https://www.youtube.com/watch?v=IddXPepIAS4&t=661s)** Uh, we also have a process where it asks you questions beforehand. So we added in some extra question and answer. So as you put your prompt in, it'll ask you some clarifying questions before it creates this requirements phase.

**[11:14](https://www.youtube.com/watch?v=IddXPepIAS4&t=674s)** You can also do this quick plan mode we just added which, uh, will go ahead and just generate all these documents quickly for you based on the questions and answers you give.

**[11:23](https://www.youtube.com/watch?v=IddXPepIAS4&t=683s)** So there's a lot of different ways you can do this.

**[11:26](https://www.youtube.com/watch?v=IddXPepIAS4&t=686s)** Then it'll create a design document, which is a higher level design document. You can also start with the design document first. Some people kind of take this design and requirements, combine them.

**[11:35](https://www.youtube.com/watch?v=IddXPepIAS4&t=695s)** But typically with, with our spec-driven deve- development flow, you could either start one or the other. And then you might have Mermaid diagrams here, ASCII art, uh, with all the information.

**[11:45](https://www.youtube.com/watch?v=IddXPepIAS4&t=705s)** Now, this is at the point I would highly recommend if you're trying this at home to stop and go in and update it with your knowledge and expertise and taste to exactly what you're looking for.

**[11:56](https://www.youtube.com/watch?v=IddXPepIAS4&t=716s)** Because it's only as good as what you put in. But you'll find out that it, even with a smaller prompt it, and with the clarifying questions, it does a pretty good job.

**[12:07](https://www.youtube.com/watch?v=IddXPepIAS4&t=727s)** And of course, you always wanna review it for Markdown, the Markdown files for inconsistencies, hallucinations, and errors. And then finally you get to the implementation phase. This will be a list of tasks Uh, it also has something called property-based tests in them, which are tests that are against the requirements document and design document.

**[12:26](https://www.youtube.com/watch?v=IddXPepIAS4&t=746s)** You can a- additionally have those created and ran. I would highly recommend it, so that way it makes sure that the, the tasks actually are implemented correctly. Uh, I usually also-- a quick tip here, once it creates this task list, I tell it, "Please take the top four tasks, put them at the top, and create an MVP

**[12:45](https://www.youtube.com/watch?v=IddXPepIAS4&t=765s)** for me first." So that way I can actually see it working, and then I'll implement them. I'll implement the MVP version first.

**[12:55](https://www.youtube.com/watch?v=IddXPepIAS4&t=775s)** Now, I love Model Context Protocol. I'm not gonna go into exactly all the details of it, but it's a way essentially for your model providers to connect to different data sources.

**[13:05](https://www.youtube.com/watch?v=IddXPepIAS4&t=785s)** So in this case, I'm using Kiro, and maybe I'm using, like, OpenAI or Anthropic, and we wanna connect to different data sources. So we have this MCP protocol in the middle, and it connects everything together for us, which is awesome.

**[13:23](https://www.youtube.com/watch?v=IddXPepIAS4&t=803s)** Now, I get this question, uh, "Isn't MCP six months old a- and it's dead now?" Now, a lot of people on the internet have opinions that change every other day, and some people were saying that, "Well, you can do a lot of stuff with MCP just with command line tools."

**[13:38](https://www.youtube.com/watch?v=IddXPepIAS4&t=818s)** I really think MCP is still maturing. There's a lot, uh, a, a long road ahead for it, especially with some of the security stuff it's doing. I would keep an eye out for MCP, but one of the main reasons I like it, especially for the spec-driven development flow, is you can have something like in Jira or Asana,

**[13:56](https://www.youtube.com/watch?v=IddXPepIAS4&t=836s)** all your tickets, all your, uh, large requirements docs, and then you can have it being pulled into your spec-driven development flow when it creates your specs, which makes it much easier to work with.

**[14:08](https://www.youtube.com/watch?v=IddXPepIAS4&t=848s)** So if you have a product manager that has actually written a requirements document, you can pull that in.

**[14:16](https://www.youtube.com/watch?v=IddXPepIAS4&t=856s)** And, uh, it just makes it a little bit easier, and I'm, I'm talking about any, any kind of project management service and grab technical details for it.

**[14:25](https://www.youtube.com/watch?v=IddXPepIAS4&t=865s)** You can also put additional rules in your steering or your AGENTS.md files that tells it, "So if you're using spec-driven development flow, make sure you grab the information out of this MCP server," and that way it knows where to look.

**[14:37](https://www.youtube.com/watch?v=IddXPepIAS4&t=877s)** Or you can just specify it in the first step, like, "Hey, look at this MCP server when you create the requirements."

**[14:45](https://www.youtube.com/watch?v=IddXPepIAS4&t=885s)** So let me show you a quick demo. This is the latest version of Kiro, the IDE version, and let me give you a, a quick show of it. Now, just for the sake of time, I don't have time to actually go in and create a brand-new project from scratch, but I used this one.

**[15:03](https://www.youtube.com/watch?v=IddXPepIAS4&t=903s)** It's a movie database, so this is more of a greenfield brand-new project, but I think you'll still get the idea. I was in the Spec mode here. I said, "Please create me a movie website."

**[15:14](https://www.youtube.com/watch?v=IddXPepIAS4&t=914s)** So what it did is it started with this design document, and in this case, in this case, I actually told it to start with design instead of requirements. And then this shows the actual preview of the Markdown file.

**[15:27](https://www.youtube.com/watch?v=IddXPepIAS4&t=927s)** So you can see it created a bunch of different Mermaid diagrams that show the architecture of it, gives you sequence diagrams. And so I went back and forth with this and updated and edited it, and it created this all for me.

**[15:39](https://www.youtube.com/watch?v=IddXPepIAS4&t=939s)** If I scroll down to the bottom of this document it created, you can see here it created a bunch of property tests, tests, and these are really special tests.

**[15:48](https://www.youtube.com/watch?v=IddXPepIAS4&t=948s)** It uses fast-check in this TypeScript in the Node world to do these tests, which actually run dozens, if not hundreds of times with different values to make sure that it's, uh, these requirements are satisfied correctly, which is really nice.

**[16:04](https://www.youtube.com/watch?v=IddXPepIAS4&t=964s)** And then it created this requirements document in, once again, this EARS format, so it's really, uh, very simple with these user stories, requirements. Uh, let me see if I can open it up again.

**[16:14](https://www.youtube.com/watch?v=IddXPepIAS4&t=974s)** Here's it in preview. Uh, so here's the requirements document. Requirements one, movie data loading. When the application initialize, the filter engine shall load. So it kinda gives you step-by-step exactly what's, uh, what it's doing here.

**[16:29](https://www.youtube.com/watch?v=IddXPepIAS4&t=989s)** And then when I went back and forth with this, I got to the task list and I asked it, "Hey, in the task list, can we create like an MVP?"

**[16:35](https://www.youtube.com/watch?v=IddXPepIAS4&t=995s)** So it went ahead and updated the task list and even says right here, "Tasks one through four deliver a working MVP, browsable movie grid with search, genre filtering, sorting, and the full '80s synthwave theme."

**[16:47](https://www.youtube.com/watch?v=IddXPepIAS4&t=1007s)** So it actually redid all the requirements and to get this, uh, basically MVP up and running out of the door, which I really enjoyed. I went ahead and just implemented all of them after that, but you could see how it works.

**[17:01](https://www.youtube.com/watch?v=IddXPepIAS4&t=1021s)** You can also see it created this property based, based tests, which are nice, which I can go back in and take a look at the execution. You can also-- let me see if I scroll to the bottom here.

**[17:11](https://www.youtube.com/watch?v=IddXPepIAS4&t=1031s)** Here it is. So if I just kinda hover, it shows like a little bit of information about the property-based test. Like with property test, test for genre filtering. For any movie dataset, the extracted genres list must contain exactly the sorted set of unique genres.

**[17:26](https://www.youtube.com/watch?v=IddXPepIAS4&t=1046s)** So it tells me exactly what it did at this point. So if you wanna learn more, you can go to kiro.dev, or you can join our Discord at discord.gg/kiro.dev.

**[17:34](https://www.youtube.com/watch?v=IddXPepIAS4&t=1054s)** I highly recommend everyone watching check it out and make sure you connect with me on LinkedIn at [REDACTED:username]. Love to just connect with as many people as I can, and also on Bluesky [REDACTED:username] or X.

**[17:45](https://www.youtube.com/watch?v=IddXPepIAS4&t=1065s)** Thanks.
