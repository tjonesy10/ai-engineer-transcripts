---
title: "Turn 10,994 Notes Into Memory - Paul Iusztin, Decoding AI & Louis-François Bouchard, Towards AI"
video_id: "ZRM_TfEZcIo"
url: "https://www.youtube.com/watch?v=ZRM_TfEZcIo"
upload_date: "2026-06-26"
date_precision: "exact"
duration: "39:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 6569
---

# Turn 10,994 Notes Into Memory - Paul Iusztin, Decoding AI & Louis-François Bouchard, Towards AI

[Watch on YouTube](https://www.youtube.com/watch?v=ZRM_TfEZcIo) · uploaded 2026-06-26 · 39:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/ZRM_TfEZcIo-turn-10-994-notes-into-your-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=0s)** I spent 18 months turning my second brain into my living research memory. Let me explain. So within my second brain, I currently have over five thousand notes in Obsidian, and another five thousand notes in Readwise, and some scattered in Notion and Google Drive.

**[00:15](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=15s)** And all of this is growing on average with two hundred and fifty files per month. And this is what I want. On the left, you can see my whole Obsidian vault, this huge mess, and whenever I start working on something, such as an article, a new project, a new code base, a new feature, or whatever, I want

**[00:31](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=31s)** to actually pull high-signal notes that are actually useful for my current work. And you would ask yourself, why not use directly Codex, Claude, or NotebookLM? And the thing is that I am, but you need a system that sits between those harnesses and your second brain.

**[00:49](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=49s)** Okay, so let's go back to the root of my problem, which is that I'm always losing my research. For example, my reading list is a graveyard. When I'm scrolling social media and I save that cool X post, a, a new article, a new YouTube video, a GitHub repository, it doesn't matter.

**[01:05](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=65s)** Whenever I actually want to start working on something, I never recall what I have in my second brain, or I have to spend a ton of time actually finding meaningful notes that I can use in my work, right?

**[01:18](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=78s)** And another problem that I have is that I want the system to actually be anchored into my personal notes, into my personal values, into my personal taste. I want the system to be personal, to reflect my own thoughts, right?

**[01:32](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=92s)** And that's why in today's video, Louis-François and I will teach you how to build your own AI Research OS. This also comes with code, so you can also try it out yourself.

**[01:43](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=103s)** And I'm Paul Iusztin. I'm the founder and CEO of, of Decoding AI, where I do a ton of content on courses on how to ship AI products, and I'm also the co-author of The LLM Engineer's Handbook bestseller.

**[01:55](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=115s)** And the system, the AI Research OS that I will teach you in this video is the system that I use in my daily work. And now I will pass the torch to Louis-François.

**[02:05](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=125s)** Thanks, Paul. So I'm Louis-François Bouchard. I'm the co-founder and CTO of Towards AI, where we build educational courses. And I'm also the creator of, uh, What's AI, a YouTube channel where I explain AI engineering techniques.

**[02:19](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=139s)** I used to explain AI research before, now focusing on AI engineering. I'm also the author of the book Building LLMs for Production. And, uh, before that, I was a PhD student.

**[02:31](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=151s)** So I honestly make research for a living. I used to do a, a PhD, as I said, in AI and doing tons of research and research work. Now, I build courses, I write videos, I research for videos, I build trainings for companies for a living.

**[02:46](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=166s)** And all of these things that I do start with a very good research, and also leveraging tons of knowledge and insights that we get, uh, at Towards AI from building for clients.

**[03:01](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=181s)** So I have tons of notes as well, just like Paul, and we try to leverage them the best possible. And as you'll see, we build some sort of tool to leverage our second brain, where, as you'll see, there will be some differences between how I use it and how Paul uses it.

**[03:17](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=197s)** And that's the core goal of the repository that we built and on, on this project, is that we want you to adapt it for your needs. The whole goal is how can we make research better, but more specifically, how can we better leverage what we have?

**[03:31](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=211s)** So let's dive into it. And first, we need to figure out which tool to use and when, because this whole research system that we build is not for every query.

**[03:43](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=223s)** If you just need a fast answer, like a few quick questions or just something where, uh, that, that you would just Google basically, well, obviously just Google it or ask ChatGPT, Claude, whichever system you want.

**[03:57](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=237s)** But the problem when doing that is that if you have a lot of follow-up question or it's a bigger project that you need to build on, uh, and have basically a very long context or tons of information to share, relying on ChatGPT isn't ideal.

**[04:12](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=252s)** And it also means that you f- are fully dependent on the architecture that OpenAI or ChatGPT's team built. So the next step here is to ask yourself for a more complex problem, do you need to act quickly, or do you want to build some next feature and, and do something very difficult?

**[04:32](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=272s)** If you just have a small repo for a quick change or write one article, just the one thing that you know won't be repeatable that much, definitely use Codex or Claude Code or some agent that you trust.

**[04:45](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=285s)** Sometimes you need to keep on digging to make it better, to improve efficiency, may optimize it more. And so typically, when you have to do that, you want your research sources, your research to stick and to be able to refer to them in the future.

**[05:00](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=300s)** So if you want a process like this, where the sources y- that you find, the notes that you take stick around in time and have an agent be able to leverage that efficiently, and being able to come back to this information, to ask follow-up questions, to digest content even more.

**[05:18](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=318s)** And right now, for instance, when I make a new video, I want also the agent and the system to understand the previous videos I made, to not duplicate content, to not repeat myself, and to refer to some other content.

**[05:30](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=330s)** In this case, there are some tools that are very interesting that you might have tried before, like NotebookLM, that is super powerful to do research, to digest content efficiently, and to come back to it.

**[05:42](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=342s)** But the problem with NotebookLM is that it's... Well, first, the main problem is that you don't own it. You cannot do anything you want with it. You cannot personalize as much as possible.

**[05:51](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=351s)** It's not agent native, and it's obviously weak for coding tasks, uh, since it's just browser-based. So it's far from ideal from Something that Paul and I needed, and that most AI engineers need in general.

**[06:07](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=367s)** So if you need your agents to be able to leverage all you do, uh, whether it is a big research, a new video, whatever you write, you do, you code, you typically want your other agents, your other projects to be able to leverage what you learned from what you just did.

**[06:22](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=382s)** And one thing that we advise, especially for production, obviously for a product, is to build some sort of retrieval RAG pipeline with vector databases. But this needs an infrastructure.

**[06:35](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=395s)** It's not really human friendly to be able to digest quickly, to check notes, to make edits. It's hard to inspect by hand. You need to build everything around it.

**[06:44](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=404s)** It's definitely far from ideal for just something I want to use on a daily basis. Obviously, it's super powerful at scale, very interesting, especially in a product. But as I said, this project is for us, and I don't want something live, super professional as a product.

**[07:01](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=421s)** I just want something I will use, and that my agents and different projects can leverage as best as possible. So the last question to ask ourselves here is that if you want everything there but more personalization, so a personalized research assistant that builds some sort of Wikipedia that compounds over time and it, and is easily inspectable

**[07:26](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=446s)** and usable, where you have tons of sources, documents, videos, comparisons, implementations, new research, new topics that you keep on adding and that you keep on wanting to leverage and review easily, this is where you may want to build something yourself.

**[07:44](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=464s)** And in our case, we built the personalized research OS that we will share in this talk with exactly what we built and how. But the downside is that it definitely needs a bit more setup than just opening Claude Code.

**[07:59](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=479s)** Right now, the main problem with using Claude Code and other agentic tool is that you give Codex links, PDFs, and different information. For example, my most recent loop engineering video.

**[08:12](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=492s)** And then the next session you use Codex, you have to paste it all again or ask it to use skills. And whatever structure that Codex or ChatGPT, whatever tool that you use, builds on the fly to leverage what you did, the scripts it ran, the scripts it had, you all lost it or kept it inside a skill

**[08:31](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=511s)** that you have to ask it to reuse. And that usually isn't ideal and just grows and grows over time. And the problem is that all this information that you give to the model is not the bottleneck.

**[08:45](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=525s)** The bottleneck is: how can you leverage it in the future? Meaning that with an agent, the context window becomes everything: the database, the file system, the memory, the reasoning space.

**[08:56](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=536s)** It has to do it all. And when you stop the conversation, it loses everything. And the thing is that we don't need necessarily to provide more and more and more context for a better research.

**[09:07](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=547s)** You need a proper memory and context management and ideally some personality with it, especially in my case when I do videos. So what we did is that we decided to build a system with plain files, mostly markdown files, that we can leverage easily and that agents can leverage easily.

**[09:26](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=566s)** I won't detail it very much here because Paul will talk about it in depth. And as I said, Paul has like five thousand or something notes. I have just a few hundred.

**[09:36](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=576s)** But that's just to say that we need to consider that we didn't start from nothing. We already both had some sort of large database. In my case, I made hundreds of videos, and I take many notes.

**[09:48](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=588s)** So I still need to leverage these years of content that I already made and tons of meetings that I have with, uh, my team, with clients when we build for them that I want to leverage as well, because we learn a lot by building for people.

**[10:04](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=604s)** We have highlights from interesting tweets that I see, interesting articles that I see, and I want all my projects to be able to leverage my agent skills. So I decided to pivot, and instead of having a folder for Claude Code skills and having all my meeting recaps in Granola, and having years of notes on Apple Notes, and

**[10:24](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=624s)** the tweets on a saved Chrome tab, instead, I moved everything automatically into Obsidian. It's just a note reader, obviously, so you don't have to use that. You can just save it locally.

**[10:36](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=636s)** But I used Codex to set up everything so that Granola is automatically saved there. My notes are now on Obsidian just because it's a nice UI, I like it, and I can use it from my phone, my computer, my Windows, Mac, everything.

**[10:49](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=649s)** So anyways, I moved everything to Obsidian, which means that it's saved locally in my file system, which means it's basically my companion for researching and building everything I build now.

**[11:01](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=661s)** And what we built, obviously, leverages that. We built a repo called AI Research OS for this workshop, where it's basically just skills for Claude Code and Codex with plugins to be able to do a very deep research about a topic or a simpler search or destination.

**[11:21](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=681s)** Different tools that you can use. The most useful and complete one will be the research tool that I use, for example, when I kick off a new video topic.

**[11:30](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=690s)** And the goal of this repo is to have you implement it, install the Claude plugins from it, and tune it to your needs. Right now it can connect to, as I said, Obsidian with my local notes.

**[11:44](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=704s)** It can use Readwise, NotebookLM, your GitHub repos, any links that you send for GitHub or YouTube videos, and, uh, web links obviously, and documents. But there are tons of things missing, as we will discuss in the end, that you can easily implement just asking Claude Code or Codex to do so.

**[12:02](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=722s)** Like for example, I implemented the YouTube video transcript in Honestly, a few seconds, just one prompt. It's super easy for Codex to implement it. So the thing is that this whole repository and this whole project is a very useful companion for my own work.

**[12:18](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=738s)** But as I said, it implements tons of features and state-of-the-art context management and memory management techniques that I believe AI engineers need to know. And now Paul will dive into all this three-layer system that we built with the raw content, the index that I mentioned, and the wiki-like, uh, synthesized version of all your notes, all your research,

**[12:41](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=761s)** all your work. So he'll cover everything we did, how it ended up, and show how to use it.

**[12:48](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=768s)** Okay, so now I want to go over the three versions of our system and how it progressed over time, and most importantly, why we added more complexity. So in the first version, we wanted to scope it just to create lessons for our agent engineering course.

**[13:05](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=785s)** So, uh, we wanted to keep it super simple, where we had as input a topic and a research.md as output. So within the input, we had the topic plus a set of golden links which were manually handpicked by us.

**[13:18](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=798s)** We applied this deep research algorithm, and we had as output a static research.md file. And if we go and zoom into the architecture, we first scraped the links of the golden links, right?

**[13:32](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=812s)** Because we already know them, and we use them as seed for context for the deep research algorithm, which was a really powerful technique because we had more context on how to frame our questions.

**[13:45](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=825s)** And during the query rounds, we basically used a very classic deep research algorithm where we had one main agent, the orchestrator, which created multiple questions based on the initial topic and the scraped context.

**[14:01](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=841s)** And each agent manage its own question and use Gemini, grounded in Google to, to query basically Google and gather multiple resources. And each agen-agent gathers these resources, which return multiple links and create these, uh, executive summaries of each link.

**[14:20](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=860s)** And then it passed all this information back to the agent, to the main agent, where the main agent basically aggregated all this information into a, a summarized way, so it did not explode in the context.

**[14:34](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=874s)** And we did this for three rounds. So basically, after three rounds of generating six queries per round, we ended up with like forty, fifty links in total. So you can imagine that there's a lot of noise over there.

**[14:50](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=890s)** So that's why we also applied a ranking algorithm where we wanted to, like, find the, the information with the highest signal. And basically, we compared each source against the topic, the initial topic of the user.

**[15:05](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=905s)** And like that, we fully scraped only the top K elements based on the ranking score. And for the rest of the, of the links, we just kept the summaries.

**[15:16](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=916s)** And then we compiled everything into this research.md file as a single flat file, which we used for each lesson of our course in, in our particular use case.

**[15:27](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=927s)** But as you can imagine, it was pretty limited. For the course, it worked great, right? We, we generated thirty-five lessons really quick, but we wanted more. So we started to aim this deep research loop

**[15:42](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=942s)** to the second brain as well, right? Before, it was targeting only the public web, which made this, uh, pretty generic, and we had to manually find all those golden links.

**[15:55](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=955s)** So by aiming this deep research loop to the second brain, where we basically organically keep track of all the information that-- of all the research that we really want and is filtered by us, we can organically gather all those golden links into our deep research algorithm.

**[16:17](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=977s)** So let's look at how this new algorithm looks like. It's basically the same loop, right? But now we target our own sources instead of just the public web. Now, for input, we have only the topic because we don't need the golden links.

**[16:32](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=992s)** As I said, the golden links are actually a reflection of our second brain system. In theory, you can also add them if you really want to, but that's the beauty of this new strategy, because you can just put as input so-some topic, and it will find everything that it needs.

**[16:49](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1009s)** And then we use this topic only as seed for, for, for, uh, the context to generate the, the queries. And now we do the same deep research algorithm, right?

**[16:59](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1019s)** The same query rounds, but instead of targeting only the public web, now we plug in all our second brains, such as our Obsidian, our Readwise, our NotebookLM, our GitHub.

**[17:11](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1031s)** You can also use, for example, Gemini deep research for this, like similar to how we, we use NotebookLM. Or you can extend this with whatever you want. For example, YouTube, uh, Google Drive, Notion, or whatever makes sense on your infrastructure.

**[17:26](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1046s)** The idea is that now we, uh, target our queries from the deep research algorithm to our second brain, plus the public web. And after we apply the same algorithm such as ranking, fully scraping summaries, and compile everything into this research.md file.

**[17:45](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1065s)** But now we have another problem, right? This, this, this research.md file is static. It's a pile of static data, and usually research is not static, right? So after you end up with, with this file, you most often realize That you want to ask another question or some information is stale and you don't need it anymore, or,

**[18:06](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1086s)** or basically you want more out of this research.md file and whi-which means that you need to start all of this from scratch. And the operation that I showed you, uh, above is an expensive op-operation.

**[18:18](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1098s)** It consumes a lot of tokens, and it takes a lot of time, so you don't want to run it from scratch. And that's why you need to add a wiki layer on top of it.

**[18:28](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1108s)** And that's why V3 of this system is actually a deep research algorithm plus an LLM knowledge base on top of it, AKA, the wiki layer. So the new algorithm looks like this.

**[18:41](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1121s)** So we have sources in and a wiki out, and the sources, as I said before, can be like Obsidian, NotebookLM, Google Drive or YouTube, Notion, even custom URLs, right?

**[18:53](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1133s)** That, that's also powerful as well, where you use tools such as a Bright Data to, to parse basically any single page application, any type of site, any type of public information that's out there, we can put it in, and then you apply the same deep research algorithm.

**[19:09](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1149s)** You store everything into raw files, right? Instead of compiling everything into a research.md file, now we store each file individually,

**[19:19](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1159s)** and we create an index out of all these files, and ultimately, we generate a wiki on top of it, and which we can query. We can query basically the wiki plus the index.

**[19:31](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1171s)** Okay, so this is just the high level architecture of the new system. Let's zoom into it. So what I want to start with is that you should forget the infrastructure you think you need, such as vector databases, knowledge graphs, semantic search, text search.

**[19:47](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1187s)** All that is beautiful but adds a lot of complexity, especially for, like, these personal wikis, personal research operating systems that you want to use very lightly. So I want a system just based on files, right?

**[20:01](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1201s)** A simple mechanism that's, that's very rooted into how your computer works. And that's why we'll create all this system just based on files and just based on references. So no database, just a simple index based on references.

**[20:17](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1217s)** And how, how this works. We have an agent that reads an index.yaml file that's basically a catalog of all your data, plus the summaries of, of, of each source and some metadata around it.

**[20:30](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1230s)** For example, here on the right, you, you can see part of an index.yaml file that contains ten sources and 38 wiki pages as derivatives of the sources, where, uh, we can see there into the sources list of the YAML file, the first, uh, source, for example.

**[20:48](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1248s)** And as you can see, it has, like, the, the, the link to the original file plus some metadata, such the origin, the title, the authors, the, the, the publication date, the summary and, and things, things like this, which can be flexible, right?

**[21:01](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1261s)** And the next step is that based on this index.yaml file, we need to point to all the wiki pages, to all the wiki derivatives, to all the raw sources.

**[21:11](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1271s)** So basically, this index.yaml file is an entry point for our agent, right? It's what we will give to our agent to actually reason on how to find our data.

**[21:23](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1283s)** It's an index ultimately, right? So the next step is to understand how the wiki actually looks like. So on the left, you can see the high level structure of the wiki, where we have the raw folder, the wiki folder and the index.

**[21:38](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1298s)** In the raw folder, we actually just have the raw data, which is immutable. You don't want to touch that. The-- and the index points to everything that we need.

**[21:46](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1306s)** And in the wiki, we actually have derivatives created by the LLM, which contains things such as comparisons between multiple concepts, entities, or just simple notes as a reflection of our questions or repositories that we ingested, and we can create multiple notes based on, on, on a repository, right?

**[22:05](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1325s)** Or open questions that based on our questions that LLM couldn't answer yet, and everything that you can analyze on top of your raw data. And on the right, based on Obsidian, we can see, like, the subgraph reflected just based on in this index.

**[22:23](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1343s)** And this is just like the first iteration, but as the, the, the, the wiki grows, you can see connections made between entities and concepts. For example, concepts are things such as tool registry, context compaction, sandboxing, or entities are OpenCode, Claude Code, MCP, right?

**[22:42](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1362s)** So as you can see, you can beautifully can start visually and practically create connections. Now, the next obvious question is how do we actually query this wiki? So as I said, the agent will have as input this index.yaml file, which contains summaries and metadata about each source.

**[23:04](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1384s)** But what happens next, right? The next step is actually to look into the source wiki page, where the source wiki page is like an executive summary of each page, which is basically not just a summary, but a more expanded summary of, of each source.

**[23:21](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1401s)** And sometimes the agent just looks into this, gets what it needs and goes back, which is very token efficient, right? And if it doesn't find within this, uh, source wiki page, we also need links into the wiki derivative, such as concepts, entities, notes, comparisons, and so on and so forth.

**[23:41](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1421s)** And only if it doesn't find the necessary information up to this point, it needs and it actually reads the whole raw source, right? Which basically contains the whole article, the whole paper, the, the, the whole video or whatever.

**[23:55](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1435s)** And this makes just through pure referencing and creating this simple hierarchy, this makes everything very token efficient. Now, the beautiful part is that this wiki is actually alive, right?

**[24:07](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1447s)** For example, every question leaves a trace into your wiki. So for every question, the LLM can create a new concept file, a new note file, a new comparison file, and every question is, is tracked into a log.

**[24:21](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1461s)** So basically, the, the, the wiki doesn't evolve only when you ingest new data or do a deep research round. It actually evolves as you start talking with it, right?

**[24:31](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1471s)** That's the beautiful part, actually. And like that, you can see a true reflection of, of yourself, of what you haven't understood, of all your questions from the past. And the beautiful part is that the, the wiki is never frozen, right?

**[24:46](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1486s)** Similar to the research.md files. At any point, you can ingest a new custom link that you think that you need into the wiki, or even run a new deep research round.

**[24:55](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1495s)** Or, as I said previously, the wiki keeps evolving just purely based on your questions. And another important thing to understand is that this wiki doesn't sit on top of, of your entire second brain, right?

**[25:09](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1509s)** For example, in my particular use case, I use the PARA method coined by Tiago Forte, where all my data is structured between project areas, resources, and archive, where all my notes, uh, resources that I save, sources that I save, PDFs, article or whatever, are just piped directly into the resource, a flat list.

**[25:30](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1530s)** And whenever I need something, I just reference them into projects and areas, right? And like this, Obsidian is just an immutable snapshot that the LLM never touches, right? So this is my data.

**[25:44](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1544s)** I don't really want the LLM to touch my personal notes that I manually write, right? So then how can we actually put this wiki to use, right? So as I said, we have the big Obsidian snapshot, which is our global second brain.

**[26:02](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1562s)** And then whenever we start to work on a new project, we reference this second brain through this deep research algorithm that I explained, and we scope it down to our own project, right?

**[26:15](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1575s)** So basically, whenever we want to start working on something, we run this deep research loop, or we start ingesting some particular repositories, articles, notes, and so on and so forth.

**[26:26](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1586s)** And we usually do that through a set of skills plugged into a harness. And a project can be basically anything, such as writing a new article, doing a new video, doing a set of slides.

**[26:38](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1598s)** I, I applied this technique doing this slide. Or y- you can even apply it for something more complex, such as writing a book, doing a course, or, or keeping track of a whole code base, right?

**[26:50](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1610s)** You can also u- use it for that. So basically, a project can be anything where you want, as I said initially, to transform research into work. The project is the work, and your second brain is the research.

**[27:04](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1624s)** So now I want to show you a few demos. So what you need to do is go to the AI Research OS workshop repository, and here you can find all the skills required to run what we presented into this presentation.

**[27:17](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1637s)** And everything is packed as a Claude Code plugin, but you can very easily tweak it and install it with any other harness. And also in the README, you can find details on how to install all, all the other dependencies, because the thing is that this system is dependent on tools such as Obsidian, Readwise, NotebookLM, and so on

**[27:34](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1654s)** and so forth. So you need to set up specific CLIs or authentification issues. But I don't really want to waste any of your time with setup issues, and I want to go straight directly into the examples.

**[27:45](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1665s)** So I prepared here three examples. The first one is a research on one of my previous articles on agentic engineering. And within these files, I have a brain dump of everything that I knew I wanted to talk on this subject.

**[28:00](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1680s)** And on top of that, I also added a few references that I knew one hundred percent that I want to add into this wiki. And what we need to do to actually trigger the, the algorithm on top of these files is to open up a Claude session and then just call the skill, the research skill, and pointed

**[28:19](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1699s)** it to this file, and that's it. Everything else is baked directly into the skill. It will understand my intent that I want to create a wiki on agentic harness engineering, just looking at these files and looking at the topic.

**[28:33](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1713s)** And it will know that before starting the deep research algorithm, it actually needs to scrape this information to, to use it as context when it frames the questions for the deep research algorithm.

**[28:45](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1725s)** Now, we need to wait a bit for, for the agent to reason on top of it, and I will actually just put it on auto mode to speed, speed this up, right?

**[28:54](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1734s)** I use this hundreds of times, so I know it won't delete anything [laughs] from my computer, or it won't do anything weird. Okay, so now this is the most important part, right?

**[29:04](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1744s)** So it asks me how deep I want the deep research algorithm to be. We have light, deep, fast. This mostly controls how many questions you want to run per one round and how many rounds you want to run.

**[29:20](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1760s)** And usually light or fast is more than enough because remember, this process consumes a lot of tokens, so you kind of need to do the deep one only when you, you really want to look over tons and tons o- of notes.

**[29:35](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1775s)** And for this use case, I will just pick the light one to, to, to speed this up. And in this use case, it just does one round of three queries, right?

**[29:44](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1784s)** And for the fast one, it does two rounds of three queries. So I would just keep it, keep it around that spectrum. And now the process will, will take around ten to twenty minutes to actually look around my Obsidian, to look around my Readwise, my NotebookLM, and run those queries on top of this.

**[30:06](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1806s)** And I actually run this, right? And now let's open this wiki that we created based on the prompt before in Obsidian, and let's look what's inside the, the wiki.

**[30:18](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1818s)** So we have three big objects, the raw files, which are basically a raw copy of what we found, the index, which contains all the references to- towards the wiki, right?

**[30:31](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1831s)** We can also in Obsidian have this beautiful, uh, subgraph where we can very quickly understand what is going on. This is created purely based on this, this file. And then the most interesting part is inside the wiki, where we have comparisons, concepts, entities, and sources.

**[30:52](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1852s)** The sources contain the executive summary of, of our raw sources, so the LLM doesn't really need to every time when it reads them, and it needs them to, to read the raw sources, but it needs just the executive summaries, which are computed just one time during the ingestion.

**[31:10](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1870s)** And for example, for the comparisons, it understood out of the box that it needs to do comparisons between like agentic RAG versus file systems or compaction versus recursive language models or, or, or anything of interest based on, on the sources.

**[31:25](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1885s)** And the most interesting part is actually the concepts. So it automatically extracted all the concepts that we need to understand from this pile of resources. For example, if we open the agent loop resources, we automatically

**[31:41](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1901s)** can look and get this beautiful summary containing like graphs, text, and explaining us everything that we need on this topic. And we can do the same on all the concepts from, from, from this wiki or on the entities from the wiki and so on and so forth.

**[31:58](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1918s)** Okay, so now let's go to the second example. It's, it's a simple example where I want to learn more on harness engineering and how harnesses work. So i- in this prompt over here, I just want to ingest the three open source repositories on OpenCode, PaI, and Hermes.

**[32:16](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1936s)** And I don't want to do deep research at all, right? I just want to ingest those repositories and explore topics such as the general architecture, agents architecture, sub-agents, memory system, the, and the agent permission flow.

**[32:31](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1951s)** And let's run the research on top of these prompts.

**[32:35](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1955s)** And now what the research will do will clone automatically all these repositories, and will explore all the repositories on the topics that I gave here. And it will create nodes at the individual level of each repository on how they work, on how, how the architecture works at the repository level.

**[32:55](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1975s)** And then we can create higher level nodes, right, within the wiki derivatives and compare other architectures or, or create a aggregate architectures on, on like the general trends o- of all those harnesses, and basically explore and learn everything that we want about harness engineering directly from the code.

**[33:15](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=1995s)** And again, usually I just do auto mode and let it do its own gist, but I already run this, right? So here is the wiki for these GitHub repositories.

**[33:26](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2006s)** And again, we have the raw files, and we have the index and the wiki.

**[33:33](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2013s)** And here probably within the repos, we can see all the three repositories. And for example, inside the OpenCode repositories, we can see MD files explaining everything that we need on particular topics, such as the permission flow, the memory system, and so on and so forth.

**[33:50](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2030s)** And we can see this in all the other repositories. And the most i- interesting part here is actually that we have comparisons on all of these, right? So we can actually understand the differences within the architecture within these harnesses.

**[34:06](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2046s)** Or we also have all the concepts extracted from these repositories, and we can understand what are the key architectural decisions from these repositories. So we can go crazy with this, and this is super useful if you want to, for example, write your own harness.

**[34:25](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2065s)** And the third examples is the simplest one in, in reality, which is just based on ingesting some, some simple links, right? And again, I will just exit the, the previous run, and

**[34:38](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2078s)** I want to run this example from scratch. And here

**[34:43](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2083s)** I just want to show you that you can use this also with a very basic setup where I just want to ingest three custom random links. And as before, I just paste this prompt, and it will start the research process.

**[34:59](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2099s)** And I want to highlight that you can run example two and in, on the GitHub repositories and this example without any other setup, like without setting up Obsidian, Readwise, or anything else.

**[35:10](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2110s)** You can just install this plugin and run these examples because it here is not dependent on, on any other service than Git and using curl to get these, these URLs.

**[35:22](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2122s)** And again, here, if we go into Obsidian and explore the wiki created out of this example three, we, we can see the index, we can see the wiki itself with all the sources, right?

**[35:35](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2135s)** One executive summary for, for each source and all the concepts, extracted entities, and so on and so forth. And the idea is that as you start asking questions on top of this, everything starts to get more interesting.

**[35:48](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2148s)** So now let's assume that we want to ask, for example, a question on harness engineering based on the wiki created out of the GitHub repositories. So what we have to do is just again hit the research skill, point it to the

**[36:04](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2164s)** wiki that we just created, and then just ask our question. And let's assume that I want to learn more on sandboxing

**[36:15](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2175s)** more exactly how remote sandboxing works and how it's plugged into the harness.

**[36:27](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2187s)** This can be basically any, any, any other question. And now what it will happen, it will basically query this wiki. It will give you an answer, and based on this, you can also start creating notes, comparisons, or maybe it will extract and find new entities that you care about.

**[36:46](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2206s)** Basically, it will start updating the wiki. All right, so now where is this project going? What is it? What should you do? First, it's still rough at some points, like it needs more connectors, as you saw.

**[36:59](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2219s)** We need to add Google Drive, Notion, Slack, and tons of other connectors that could be useful to you. But to be honest, it's not really useful to me and my current workflow or to Paul, so we didn't add them yet because the core of this project is to be useful for us and for you to take over

**[37:14](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2234s)** and add whatever you need. And the other main goal of this project is to teach memory and context management. So all these extra features aren't really useful towards that purpose.

**[37:25](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2245s)** There are other some weaknesses, like it's hard to know which sources are outdated or weak or strong compared to some other system that we built. So we know we can improve this, but again, it's not really the priority here.

**[37:39](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2259s)** And lastly, it's still obviously a builder workflow. You use it through Claude Code and Codex, and it's just, uh, to me in the terminal, and I just really like it.

**[37:48](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2268s)** So it's not a final polished product with a nice UI, nice UX, and, uh, honestly, that's by design. So we don't really care about this because our goal is to teach AI engineering.

**[37:58](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2278s)** It's not to build the next best product. Still, we have a few next improvements we want to do very shortly, from having a stronger linting to a better memory compaction, because that's a big issue, and it's just very complicated in general to manage memory correctly, and the state-of-the-art is always progressing there.

**[38:18](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2298s)** We, as I said, need better source provenance to trust the sources and be able to rank them properly and reuse them properly if needed, and be able to know as, as quickly as a user if this source is relevant or not.

**[38:33](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2313s)** And we have other next improvements to do. But those are mostly for optimization and for the future. And the thing is that we actually built all of that into another product that you can even build yourself, because we created a course called Agent Engineering, where we built a similar deep research system with a writing and research agent,

**[38:58](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2338s)** where we built a system with the same goal, to be able to learn best AI engineering practices. It's a very in-depth course where I assume it takes around sixty hours to complete, with a final project being the multi-agent system I just described, that you'll build for yourself.

**[39:14](https://www.youtube.com/watch?v=ZRM_TfEZcIo&t=2354s)** So if this presentation and the demo repo that you saw was interesting, please consider checking out the Towards AI Academy with our courses on there, including the Agent Engineering course, to learn more on the best practices when building around and with agents.
