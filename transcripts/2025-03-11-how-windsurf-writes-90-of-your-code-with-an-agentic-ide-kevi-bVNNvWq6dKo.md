---
title: "How Windsurf writes 90% of your code with an Agentic IDE - Kevin Hou, Windsurf"
video_id: "bVNNvWq6dKo"
url: "https://www.youtube.com/watch?v=bVNNvWq6dKo"
upload_date: "2025-03-11"
date_precision: "exact"
duration: "20:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4237
---

# How Windsurf writes 90% of your code with an Agentic IDE - Kevin Hou, Windsurf

[Watch on YouTube](https://www.youtube.com/watch?v=bVNNvWq6dKo) · uploaded 2025-03-11 · 20:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/bVNNvWq6dKo-agents-are-built-at-fringe-getting))

## Transcript

**[00:00](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=0s)** [upbeat music] All right, how we doing, New York? [clapping]

**[00:18](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=18s)** Yeah. So my name is Kevin. This is our first ever Windsurf presentation, so you could say it's the first time we're kinda spilling the beans on, uh, what the IDE is all about.

**[00:30](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=30s)** So thank you all for coming. I'm gonna be talking about Windsurf, the first AI agent-powered editor.

**[00:38](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=38s)** So my name is Kevin Hou. I lead our product engineering team. We're a team based out of, uh, San Francisco. And thank you so much to swyx and Ben and the whole AI Engineering Summit team for inviting us here and letting us speak to you all.

**[00:51](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=51s)** Um, it's been a pleasure talking to people in the audience, uh, at the booth and just generally talking about AI. Uh, so let's dive into it. Windsurf is an agentic editor, and we're gonna talk a little bit about some of the principles that we use when we're building a product like this.

**[01:08](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=68s)** So we believe that agents are the future of software development, and you all are here, so you kind of understand the power of what agents can do, both for software engineering and otherwise.

**[01:17](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=77s)** Um, but to start, I'm gonna take you down a trip down memory lane, right? Let's go back to 2022. Copilot was the state-of-the-art. It just came out of beta.

**[01:26](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=86s)** People were experiencing the ghost text. They were seeing their completions, and it was one of the first times that people really got to see the magic of what AI could do for developers.

**[01:34](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=94s)** It was making them more productive, and we, Codeium, uh, decided we were gonna be one of the first companies to also launch an autocomplete product. So we garnered a couple million users on our VS Code, JetBrains, Vim, Emacs extensions.

**[01:46](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=106s)** Um, raise your hand if you were one of those Codeium users. Nice. Nice. Um, but we always knew that intelligence was gonna get better, right? Back then, we were doing short completions, maybe finishing your functions, but we knew that there were gonna be better models, larger models, better training paradigms, completely new, you know, RL, new tool use,

**[02:07](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=127s)** all this stuff. And so we knew that we wanted to build the best experience for devs possible. So even back then, we started looking at agents. We started thinking about, what could the future of software development be if models just got bigger?

**[02:19](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=139s)** And so we built the best experience that we could at the time, and that was a chat autocomplete product. But we always knew that copy-pasting from ChatGPT was gonna be a thing of the past.

**[02:29](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=149s)** We also knew that people were gonna probably tab less. We were gonna have LLMs that we'd be able to generate more and more. And who knows? You know, we always think our agents are the best now, but as a company, we're always thinking about the future.

**[02:41](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=161s)** We're technology optimists. So if an IDE in the future, who knows? We might not even be writing code inside of IDE-- of inside of IDEs. We'll just be there building the best product for SWEs.

**[02:51](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=171s)** And so this year, 2025, is finally the year where I feel like we are all recognizing the power of agents inside of software development. Agents are here to stay, and Windsurf, I'm proud to say, is pushing the envelope of that technology.

**[03:03](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=183s)** And we're gonna talk about some of those features, um, and we're gonna keep pushing that agentic future, um, because we believe that, you know, agents are going to move software engineering in a direction that no other LLM has done in the past.

**[03:17](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=197s)** So this slide, I guess, is titled vibe coding with Windsurf or also just coding in Windsurf. Um, so I'm gonna give you a quick demo about... This is the Windsurf product.

**[03:28](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=208s)** Here you have a, a sidebar. This is our agent. And you can see that we're going to be building a Python web scraper. So what this is gonna do, it's gonna build a Python web crawler, give us some stats about the website.

**[03:40](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=220s)** Um, and you can see it's actually installing dependencies from pip. Um, it's doing so inside of the terminal that you use, so you can interact with it. Um, it's suggesting edits, setting up your virtual environment, and we give a user a very helpful accept and reject so that you can go through and have confidence that the code

**[03:57](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=237s)** that it's generating works for you and your code base. Um, this is-- Of course, there's a lot more features under the hood. Um, some of the things that our users like to do, they like to look up documentation.

**[04:06](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=246s)** We have web search enabled by default. Um, it always looks at your code base, so you can grep through your code base. Uh, we can generate commit messages. You can drag and drop images, right?

**[04:14](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=254s)** The possibilities are truly endless. And I'm gonna be talking about

**[04:19](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=259s)** these features are powered by a handful of principles, a handful of through lines that we as an engineering team hold true as we're building. And as a team, we always go back to the same mission, which is to keep you in the flow

**[04:32](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=272s)** and unlock your limitless potential, right? We want to work on-- We wanna handle the grunt work for you. We wanna handle looking at your debug stack traces. We wanna handle modifying your original source code.

**[04:42](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=282s)** We wanna pull the correct version of documentation so that you never have to worry about pulling in the correct context. These are problems that we are trying to solve, um, and we want you to spend time on things that you are good at, right?

**[04:52](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=292s)** The things that make us all excited, which is shipping products, building great features, um, and generally just shipping code.

**[04:59](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=299s)** And so with that goal in mind, how do we tell what to work on? Um, it's a game of input and output. So we wanna allow users to give the least amount of explicit input possible to produce the most correct and production ready code, right?

**[05:15](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=315s)** We want you to contribute less, and we want our agent to contribute more. And we do this by reducing the amount of human in the loop required by doing things like background research.

**[05:26](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=326s)** We are always trying to predict your next step, and we'll make decisions on your behalf so that you can move faster.

**[05:32](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=332s)** And this might all seem like a fantasy, but Windsurf launched three months ago on November thirteenth. Um, that date is forever branded in my memory. Um, and these are the results that we're already seeing.

**[05:42](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=342s)** So in three months, we've been generating four point five billion lines of code. That is an absurd number. And since the time I started this presentation, we've actually probably sent-- users have probably sent thousands of messages to Cascade asking it to refactor code, to write new features, to build new pages on their website, um, to-

**[06:01](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=361s)** And also a fun statistic, since we're all engineers here, uh, we've had sixteen nights in the last, you know, ninety days where we've been woken up in the middle of the night from PagerDuty on-call because we've had some reliability issues, um, due to us exceeding our capacity, right?

**[06:14](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=374s)** These problems, these-- We've had immense success getting people onto the platform, um, and we've been very fortunate to have, uh, the issue of being some of Anthropic and OpenAI's largest, uh, consumers.

**[06:26](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=386s)** And so with these mission-- th-this mission and metric in mind, let's walk through some of the principles that we use when we're building this agentic editor. And for those of you that have used Windsurf, um, you might learn about some of the new ways that you could use the product.

**[06:38](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=398s)** And also for my own curiosity, how many of you have heard of Windsurf? Just so I know who we're talking about. Oh, let's go. [laughing]

**[06:45](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=405s)** That's sick. Um, how many of you use Windsurf?

**[06:49](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=409s)** Okay, everyone who put their hand down, door's over there. [laughing] Um, all right, let's get into it. So the first principle: trajectories. What is a trajectory? We use trajectories to read your mind.

**[07:01](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=421s)** So unlike editor-- other editors like Cursor, the elephant in the room, our agent is deeply integrated into the editor. And we'll talk about what exactly that means. But on one half, you can imagine an agent has to understand what you're doing.

**[07:14](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=434s)** And then on the other half, it either has to understand and be able to execute things on your behalf. And this has led to features like one of my favorites, quote, Continue my work.

**[07:24](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=444s)** So we are building up an understanding of the user as you're writing code, as you're executing terminal commands, and then you can actually just go into the, the agent sidebar and just say, "Continue my work," and it'll actually continue executing that, and it might even give you a full PR or a full commit, right?

**[07:38](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=458s)** We also have things like terminal execution mode, right? It can automatically use the LLM to decide what is safe and not safe, so that if you're running something like Git, it'll just work.

**[07:48](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=468s)** Or if you-- it'll probably prompt you if there's an rm -rf somewhere. You probably don't wanna run that automatically, and the LLM will be like, "Oh, we should probably flag to the user to confirm this."

**[07:56](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=476s)** These are just some of the ways that we try and let the human be in the loop, but as minimal as possible. And then finally, we also have, you know, a, a stellar UX, a stellar design team that's been working on how to integrate these sort of cutting-edge features into a product in a way that allows the

**[08:10](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=490s)** user to feel like they're in control, to be able to accept and reject changes into their code, so they can have confidence in the code that they're pushing to production.

**[08:18](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=498s)** So here is how a trajectory works. Um, we have this notion of a unified timeline. So an agent is working in the background behind the scenes to understand what the user is implicitly doing.

**[08:30](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=510s)** So this includes things like viewing files, navigating around your code base. Um, let's say you edit a file, uh, and then the agent will edit a file. This all kind of goes into a shared timeline of actions.

**[08:42](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=522s)** You can imagine this includes things like searching, grepping, um, making edits, making commits, right? The user has this sort of holistic understanding of what you're doing.

**[08:51](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=531s)** And this entire experience is unified by this shared timeline. So you can contribute to it, it can contribute to it, and in this way, you never run into the problem where you're talking to the agent and it undoes the change that you just did or has some, you know, outdated notion of what the file state is.

**[09:08](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=548s)** So this is a first-class principle of ours, and when we decided we were gonna build an editor, we were going to build it around this notion of an agent in a shared timeline.

**[09:17](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=557s)** And so here's an example of this feature in action. Here, we're adding a new function, and you're seeing the autocomplete and all the kind of, like, bells and whistles of that feature.

**[09:25](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=565s)** And in the right side, we just ask, Continue my work. This is a new function. We probably want our form handler to use this new function. And you can see based on the context that we gave it by making edits, it's guessing.

**[09:36](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=576s)** Okay, we probably wanna make this file change to this file, maybe some others. And at the end, it's actually just saying, "Okay, let's just run npm run dev." And it can run terminal commands on your behalf in the background in your kind of like command J terminal pop-up.

**[09:50](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=590s)** Um, and in this way, we're keeping you in the flow, right? Something that would have taken minutes is now taking seconds.

**[09:56](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=596s)** And here's another example. Uh, the terminal is now deeply integrated into the agentic timeline. So here, if you're typing commands, you know, the classic example is like I npm install a new package, or I pip install a new package.

**[10:07](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=607s)** The agent should know, "Oh, you just installed this package. Why don't we go ahead and implement it into your project?" And based on context that it's able to pick up around the code base, it can continue that line of work.

**[10:17](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=617s)** So we very strongly believe in a future of no copy-paste, right? You should never have a situation where you're in a terminal, or you're in a document, or even on a website, and you're copy-pasting text into an agent.

**[10:29](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=629s)** That's just not how the way the world works. And in the same way, we strongly believe the future is not going to be a terminal.

**[10:38](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=638s)** Here's another example of commands running inside of your terminal. I've been talking about this for a little bit. And this concept of a trajectory allows us to automatically execute things inside of a sandbox that is as similar to the way you run commands as possible.

**[10:50](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=650s)** So instead of running some shell script in the background, what we do is we put this right inside of the place that you would actually write terminal commands. So if you pip install something or it pip installs something, it's going to the same environment.

**[11:01](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=661s)** You'll never have this instance of kind of weirdness. And, and this is all part of our effort to bring these two sides, the agentic side and the human side, close together, as close together as possible, and you do this through building a unified product.

**[11:15](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=675s)** We believe that developers are here to stay, and if you wanna work seamlessly with a developer, that means the agent has to understand what they are thinking. Windsurf has to be ubiquitous, and the agent will be reading more and more of your mind, doing things that you might not even know it's doing.

**[11:31](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=691s)** In the future, we'll be looking not just one to five steps in the future, but ten, twenty, thirty steps into the future. It'll be writing unit tests before you've even finished defining the function.

**[11:40](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=700s)** It'll be performing codebase-wide refactors on multiple files based on you just simply editing a variable name. All this is part of this unified trajectory concept.

**[11:49](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=709s)** Now, the second principle is meta-learning. So even if Windsurf understands what you're doing in the moment, there is still an inferred understanding of your code base and your preferences and your organizational guidelines that, let's just say, senior engineers at your company have built up a notion of over time.

**[12:07](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=727s)** We call this concept meta-learning. So Windsurf we've built from the ground up to bu- to adapt and remember these things about you and your company. So if you think about a frontier LLM, right?

**[12:19](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=739s)** The best LLMs that they exist in the world, they're very, very smart engineers, definitely more capable than, than I, probably more [chuckles] capable than most of you. They can just write an enormous amount of code and do so correctly, and it probably runs and compiles pretty well.

**[12:33](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=753s)** But what they do not have is the exposure that you've had, the education that you've had, and the ability to kind of remember and, and know how you personally or your company writes code.

**[12:43](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=763s)** And so what does this mean for our product? We've implemented a concept called auto-generated memories. So over time, we build up a memory bank, what you are doing. So you can say, remember that I use Tailwind version four, or remember that I use React 19 instead of 18, and these things will be remembered.

**[12:58](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=778s)** You say 'em once, and they'll be remembered forever. We also allow people to implement things like custom MCP servers, so you can plug in your favorite tools, we can adapt to your workflow.

**[13:07](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=787s)** We will also allow you to whitelist and blacklist commands. Going back to that same concept, we wanna keep you in the flow as least-- or sorry, we wanna keep you in the flow as much as possible, but we can tell the agent, "Hey, never run an rm command without my approval."

**[13:20](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=800s)** And so in this way, it learns about your preferences over time.

**[13:24](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=804s)** And if you think about what makes a developer effective, it's because they remember things that you tell them. And Windsurf must also model this behavior if we hope that AI should write and maintain projects for us.

**[13:36](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=816s)** So in the short term, this means you don't need to prompt the agent again and again to do the same thing over and over, um, but in the long term, the AI should just feel like a seamless extension of yourself.

**[13:46](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=826s)** It's this idea of explicit versus inferred context.

**[13:51](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=831s)** And we always have the saying at the company, ideas are cheap. So here's an example of auto-generated memories in action. Here, we're not even explicitly telling it, remember this thing.

**[13:59](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=839s)** We're just giving it an architecture overview. We're asking, what does this project do? And it's remembering based on a couple tool uses. It's looking at a couple different files, looking at the routes, and now it's committed to memory, hey, this is the project that this person is working on.

**[14:11](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=851s)** Here are the endpoints that are available, and we can reference that in the next message that we send, right? So in the n- future conversation, we can now one-shot things because we have a notion of a memory bank.

**[14:21](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=861s)** In the same way, documentation is auto-learned. We know what packages you're using because of your package.json, because you've explicitly told us, and we're able to look up the web, look on the web for documentation that matches those versions, and we do so all implicitly.

**[14:37](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=877s)** And so the dream of meta-learning is that you can have an entirely inferred sense of context based on a code base or based on the usage of the product.

**[14:47](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=887s)** And auto-generated memories are a step in that direction. Um, we strongly believe that having a rules file, you know, we do allow users to, to add a rules file.

**[14:56](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=896s)** We strongly believe that a rules file is a crutch. You know, by the end of twenty twenty-five, ninety-nine percent of the things that you're gonna put in a rules file will be interpreted or inferred based on your code base or your usage.

**[15:07](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=907s)** So our dream is that every single Windsurf instance, every single user using Windsurf, regardless of the company or the type of person, the skill of the developer, will be personalized to that user, and you only have to tell it one thing.

**[15:20](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=920s)** And finally, my favorite principle, which is scale with intelligence. So what does this mean? Now that Windsurf understands what you're doing in the moment, right, the first principle, and can improve over time, the second principle, how do we actually build an agent that will scale with the rates at which LLMs are scaling?

**[15:36](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=936s)** And while we're trying to ge- always give you the best tool today, we recognize that new models are coming out every other week, right? Every day, there's some new article about some new pattern, and it's really, really hard to keep up.

**[15:47](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=947s)** But we always think at Codeium, how do we stay on top of this? How do we build the best product for not just today, but three months, six months, twelve months out, three years from now?

**[15:56](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=956s)** So in twenty twenty-one, when ChatGPT came out, you probably like me, we all had our imaginations running wild. We were like, okay, we're gonna solve, you know, AGI, post-economy, whatever.

**[16:06](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=966s)** But obviously, there's a lot of things that need to happen between then and that future. And so models at that time were, quite frankly, a little bit too, too dumb to be able to compl- accomplish everything that we wanted them to do.

**[16:18](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=978s)** So we built up a lot of infrastructure, and you and I have all probably done this. We build out embedding indices, we build retrieval heuristics, we have output validating systems to make sure that the code that it's generating is good, right?

**[16:28](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=988s)** These are all things that we're able to help at the margin. But this is all predicated on the assumption that we're operating with a fixed notion of intelligence. Twenty twenty-one, twenty twenty-two, these models we were operating, we were building all this infrastructure to compensate for areas and edge cases that models could not handle.

**[16:46](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1006s)** And what's very different about the way we're approaching Windsurf is that we want our product to scale with the models. So if the models get better, our product gets better.

**[16:55](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1015s)** And I'll give you one such example. Um, it kind of surprised me. I was, you know, when I landed in New York, I tweeted that we deleted chat in Cascade.

**[17:02](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1022s)** I was like a very, uh, I don't know, I was just-- I had thoughts. [chuckles] And weirdly, a lot of you picked this up, and this is an example of something that we feel very strongly about.

**[17:13](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1033s)** One example of this principle in practice is that we deleted chat. So what does this mean? We only have an agent, and it's called Cascade inside of Windsurf. Chat is a legacy paradigm, and we completely replaced it, and as you can see here, users are enjoying it.

**[17:27](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1047s)** Or in fact, they might not even know the difference, but they're just enjoying the higher quality.

**[17:32](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1052s)** An example of this is [REDACTED:username]. We built [REDACTED:username], and probably you all have used [REDACTED:username] because context was not very good a year or two years ago. Today, Windsurf can dynamically infer the relationships between bits of code and documents.

**[17:45](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1065s)** Ninety percent of the time, you do not need to @mention something. All you need to do is let the retrieval system and the agent kinda plan out what it needs to do and then reconstruct the context automatically for you.

**[17:57](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1077s)** So [REDACTED:username] and [REDACTED:username], these are very helpful patterns when you're working at kind of the margin, but these are eventually eking out basis points. In the long term, we believe that LLMs are going to improve, and they already have improved to the point where you don't need to explicitly specify an @mention.

**[18:12](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1092s)** The LLM should be intelligent enough to pick it up. And so in this example, previously, I was implementing Supabase inside of a Next.js app. Previously, you'd be [REDACTED:username], you'd be [REDACTED:username], [REDACTED:username], [REDACTED:username], [REDACTED:username].

**[18:24](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1104s)** No, just [REDACTED:username], right? And it's able to infer and plan out, let's search the web. Let's behave like a human would. And to get into this, there's, there's also web search built into, um, Windsurf, and what's very special about this is that it reads the web the way a human would read the web.

**[18:40](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1120s)** So instead of these hard-coded rules, and, you know, we probably could have created an embedding index, but we would probably get very low quality results. And so instead, we said the LLMs are very, very good.

**[18:50](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1130s)** Let's let the model decide what it wants to do. Let's have it decide which search results to read, what parts of the page to read, and then finally, give us an answer.

**[18:59](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1139s)** And so we believe that as models will continue to get better, we're gonna be cu- continuing to do unsupervised work. We're gonna generate full PRs, we're gonna read complex documentation.

**[19:07](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1147s)** The possibilities are truly endless. And so here are some of the principles that we just talked about.

**[19:14](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1154s)** Um, where are we going with this? There's a lot of ways we can take this, right? The engine underneath Windsurf is really, really the secret sauce.

**[19:21](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1161s)** And we believe that we're gonna be-- 2025 is gonna be a whole new world. No rules files, generating PRs, generating commits. It's gonna be crazy.

**[19:30](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1170s)** And we're already seeing this. Ninety percent of our users... Or sorry, all of our users, ninety percent of the code that they're writing is generated with Cascade. That's an astonishing number.

**[19:39](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1179s)** Autocomplete was more in, like, the twenty, thirty percent. This is insane, right? Your people are using agents today to accomplish so much more than they could have in the past.

**[19:48](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1188s)** And we're all software engineers. I wanna make sure that every single person in this room is armed with the best tools, and those best tools are agents.

**[19:56](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1196s)** And like every good thing in the city, [laughing]

**[20:01](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1201s)** I expect tips. Twenty-five percent of your ticket price, which I heard was quite a lot. Um, here's the actual QR that you're probably curious about. Um, this is Windsurf's download link.

**[20:11](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1211s)** We offer a free tier. Um, so go ahead and, and scan that. Start using the magic today.

**[20:18](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1218s)** And then finally, we have some killer swag at our booth. Um, you can also connect with me on Twitter. I try and stay active with the community. But thank you so much for watching.

**[20:26](https://www.youtube.com/watch?v=bVNNvWq6dKo&t=1226s)** I hope that you all learned something about how we're building at Windsurf, and enjoy the rest of the conference. [upbeat music]
