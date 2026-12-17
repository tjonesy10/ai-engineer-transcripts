---
title: "RL Environments at Scale – Will Brown, Prime Intellect"
video_id: "_IzZWeuTx7I"
url: "https://www.youtube.com/watch?v=_IzZWeuTx7I"
upload_date: "2025-12-09"
date_precision: "exact"
duration: "18:30"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3851
---

# RL Environments at Scale – Will Brown, Prime Intellect

[Watch on YouTube](https://www.youtube.com/watch?v=_IzZWeuTx7I) · uploaded 2025-12-09 · 18:30 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_IzZWeuTx7I-rl-environments-at-scale))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=0s)** [on-hold electronic music] Today, we're talking about RL environments and how to scale them,

**[00:25](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=25s)** but the title's a little bit of a red herring. We'll talk a bit about the engineering pieces and, like, running these with thousands of parallel rollouts and sandboxes on hundreds of GPUs, but I'm mostly gonna focus on a different notion of scale.

**[00:37](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=37s)** Uh, and m- but what I mean by scaling here is we-- there's a, a number of different ways we talk about scaling in the context of AI and research.

**[00:46](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=46s)** We know about scaling laws, and we talk about how much data you need, compute, and parameters, and that if you pour in more data and compute and parameters or inference time, all of these things make models smarter or more performant.

**[00:58](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=58s)** But there's also a fuzzier side of scaling, which is sometimes referred to as unhobbling or algorithmic tricks or talent. But where does this come from? It's not just pouring in resources, but it's something that is more intangible, harder to put a finger on.

**[01:13](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=73s)** But really it comes from a community of people, a company, an organization, universities, the world, the internet, talking about ideas and sharing them and working on different applications, having these applications inspire ideas, using these ideas as testbeds for different techniques, and building on top of these to increase the accessibility for other people in the future to not

**[01:35](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=95s)** have to reinvent the wheel and to be able to build from, uh, what has been done by those before them to, uh, do more effective research and accelerate the pace of innovation.

**[01:46](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=106s)** And so why do we have this talent bottleneck? There's a big issue that we hear all about with AI labs trying to, like, find more talent, and salaries are going through the roof, and everyone wants to hire the best and brightest AI researchers.

**[01:58](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=118s)** But one other approach besides trying to just pay the most is increase the pool. Uh, and so how do we increase the pool of AI researchers? How do we make doing AI research more accessible?

**[02:09](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=129s)** And I wanna talk a bit about who we are at Prime Intellect. If you haven't heard of us, we are a mu- a bunch of things. We're a research lab, we are a compute provider, we're a platform company, and we are an open-source ecosystem.

**[02:19](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=139s)** We do a lot of things, and they all fit together in a way that I'm gonna try to explain in this talk. But we see these as all different pieces of how we can build a business around doing exactly this, which is increasing the accessibility of AI research and making doing research more of a toolkit available to

**[02:35](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=155s)** people at organizations around the world without needing to be inside of a large lab or without needing to spend crazy amounts on massive clusters or go do a PhD.

**[02:43](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=163s)** We think that there's versions of doing AI research that really should be part of the bread-and-butter workflows of AI engineers around the world as we build applications and try to improve our systems and models and products.

**[02:57](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=177s)** And I think, I think people are kind of iffy about in terms of AI is whether open-source models are gonna work. And in my mind, that's not quite the right analogy to draw.

**[03:06](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=186s)** And so when we're comparing, like, AI to traditional software, there's lots of, like, great examples of open-source software ecosystems that have thri- been thriving in the past, things like Linux and Node and Apache.

**[03:17](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=197s)** But in my mind, the analogy in AI is not models as kind of these fixed checkpoints, but it's about research as a practice and research as a set of ideas, and it's one that's more intangible.

**[03:28](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=208s)** But there's a lot of parallels in terms of the goals of the best practices of growing a research ecosystem as well as a software ecosystem, where you want to, uh, compound abstractions and best practices and have better tooling and iteration efficiency and have these gains over time allow, uh, more advanced, powerful, complex things to be built by,

**[03:48](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=228s)** uh, decreasing barriers to entry for any given application and allowing this to become more accessible. And so one thing that we-- a term we'll use to describe some of what we're building at Prime Intellect is we like this phrase called the open superintelligence stack.

**[04:01](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=241s)** One, 'cause it's a fun acronym, but also I think the idea of the stack of, of all the pieces of the puzzle to build the engine to go do research.

**[04:09](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=249s)** Uh, there's a lot of layers to it. You need compute, uh, you need orchestration, you need libraries for doing, uh, training and evaluation, and you need platforms to support things like code execution and evals and inference and fine-tuning, and we're doing all of these things.

**[04:23](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=263s)** Uh, but really the goal of this is to give people the tools to be able to go train models. We want people, more people in the world, and we think...

**[04:30](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=270s)** I'll explain why in a bit. There's a lot of reasons why, uh, the best products are going to be the ones that are not just kind of taking the thing out of a, a box of an API and putting a thin wrapper on it.

**[04:42](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=282s)** There's ways you can kind of improve around APIs, but I think in many cases people are realizing that winning products are going to be the kinds of things that whether it's the, a part of the model or a part of the stack, a part of the product or the whole thing, the ability to do research and have

**[04:56](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=296s)** at least the option of deciding where in your product you might want to customize a model or improve a model gives you a lot more flexibility to really, uh, make the best user experience.

**[05:07](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=307s)** Um, and so we have heard the phrase in the past that the model is the product, and I think we're starting to see now this change a little bit to a lot of winning applications have the product kind of be the model.

**[05:19](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=319s)** And I think the two notable examples of this that I'm big fans of and heavy users of are Cursor's new Composer model as well as, uh, OpenAI's Codex. And I think these are both, both good examples of models that really are...

**[05:31](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=331s)** where the product kind of is the model very directly, where the, the model was trained to be the model for that product, and the experience of using the model is the experience of using the product.

**[05:41](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=341s)** And the way that this is done is by taking a harness that represents the product and training the model in the harness in essentially an environment, an RL environment.

**[05:49](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=349s)** And environments really are just a harness with a collection of tasks and rewards, but they also have many other parallels throughout the ecosystem. Environments are not just for RL.

**[06:00](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=360s)** Environments are also essentially the same thing as evals.

**[06:02](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=362s)** Environments can also be engines for synthetic data, which then you can use for SFT or distillation. You can do RL in them directly, but also the agents we're actually deploying and monitoring out in the world, these are environments.

**[06:13](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=373s)** The product of these things, the tasks, the harness, and the rewards, whether this is a dataset offline or the stream of user tasks coming into a product, is an environment.

**[06:23](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=383s)** And so this as an abstraction I think is a very useful way of framing what it might look like to start having, uh, research become more of a, a practice that is adopted more broadly beyond just large AI labs.

**[06:36](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=396s)** And I also think that there's a sense in which they're a really accessible entry point. Uh, and so I like the analogy of environments as kind of like the web apps of AI research, and what I mean by this is that they're very simple, they're self-contained.

**[06:47](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=407s)** They can ... They start simple, but they can also get quite complex. They can get very elaborate representing the full complexity of a large product. They're also pedagogical in nature in that you can start simple and as you build complexity, you start bumping into these walls where you have to start learning new concepts, understanding more about scaling

**[07:03](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=423s)** the system side, understanding more about the hyperparameters and the algorithms. And they kind of open this door where you can, by playing around with them, start enter- entering into a world of research without needing to kind of build a whole training infrastructure system from scratch.

**[07:17](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=437s)** Um, and they also require experimentation. And so I think the key differen- diff- uh, differentiation between just an agent harness and an agent environment is that the environment forces you to also have your tasks and your rewards predefined to be able to do this experimentation.

**[07:32](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=452s)** It's a proper eval. And what this means is that you can't just vibe check it. You can't just, like, build it and test it out a bit and say, "Hey, it's good.

**[07:41](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=461s)** We're gonna ship it." It forces you to say, "Okay, let's think about this a little more scientifically. Let's do some experiments. Let's try out different models, try different hyperparameters."

**[07:50](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=470s)** Uh, and it also gets you to the point where you can start doing more advanced research in terms of RL training or distillation or fine-tuning. And, uh, so to really facilitate this, we wanted to make the environment as an entry point much more accessible.

**[08:04](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=484s)** A few months back, we launched what we called the Environments Hub, which is a open source community platform for creating, discovering, and sharing RL environments and evals. And so far we've had a lot of fun kind of seeing everyone build here.

**[08:16](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=496s)** We've had hundreds of builders and environments come create either their own ideas or re-implement papers. Uh, there's a bunch of examples here I can show you, but really it's just a bunch of people who have wanted to do research and found this as an entry point to start digging a little deeper, whether this was investigating some benchmark

**[08:33](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=513s)** and figuring out how to re-implement it or modify it to be appropriate for an RL context in terms of, like, new data or new examples, or whether this is some game that they'd been thinking about or some other task.

**[08:44](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=524s)** But having this as an abstraction for encapsulating the, the thing you want the model to do is a way of allowing yourself to start experimenting with ways of improving it without needing to have the answers.

**[08:54](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=534s)** So I think people talk a lot about how fine-tuning never really took off in the SFT regime, and I think a big part of this is that getting data was really hard of the actual, like, solutions.

**[09:04](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=544s)** I think having labeled examples of what you want the model to do is a very difficult thing to ask someone to go create. But if you can just think about the s- the settings it might be in without having the answers up front, if you can measure the answers, now you kind of can start creating data on

**[09:19](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=559s)** the fly. And this engine is really what the environment is about unlocking. Um, and so actually nine months ago, I was right here in this room. I had just released a library called Verifiers, which I'm still working on today.

**[09:32](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=572s)** Um, it's come a long way, but it's a toolkit for building these things, and it's been a lot of fun over this past year just playing with it and extending it to support more features and kinds of environments.

**[09:43](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=583s)** But the idea with Verifiers is to give people a toolkit that is a, a, essentially a bunch of components that you can mix and match and compose to do things like from simple evals or QA or games to things like tool use or using sandboxes or agent frameworks or, uh, c- uh, like CLI coding agents or math

**[09:59](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=599s)** problems. There's all sorts of things you might want models to do or agents to do, and it's a toolkit for building environments that is then, uh, ready to be, uh, automatically trained with reinforcement learning.

**[10:10](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=610s)** And the way we thought about this design, it's been a lot of fun and also a big challenge to think like, "Okay, how do you make a toolkit for this stuff that actually covers all the bases?"

**[10:19](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=619s)** And I think there's a lot of different approaches I've seen people go about, and I, I think they all make sense depending on what sorts of things you're wanting to work on.

**[10:27](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=627s)** But we took a very kind of a general approach where we tried to say, "We are not going to know all the answers right away. There are going to be lots of patterns.

**[10:35](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=635s)** There's going to be lots of special cases. There's going to be hierarchies of complexity. There's going to be patterns." And we really wanted to prioritize extensibility, so we think about these things hierarchically, where let's say you wanna do a co- a coding agent environment for Kleinbench.

**[10:49](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=649s)** Uh, this, which is an instance of the Harbor framework, which is a example of a CLI agent, which is a multi-turn environment, which is an environment. Uh, similar for TextArena and Wordle or for search with MCP or for giving a model a Python REPL in a sandbox.

**[11:03](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=663s)** And so thinking of these things hierarchically allows us to kind of really de- de- determine, like, what are the foundational pieces, what is generic across all environments, and then how do you build up the stack towards applications?

**[11:14](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=674s)** And so for one ex- like example of this that I'll kind of walk through the whole process end to end, uh, we, we call this one WikiSearch, but it's basically a simple search setting where we give an agent the ability to, uh, call some tools to search over Wikipedia pages and find some answers.

**[11:28](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=688s)** And so here is the Environments Hub page. So the Environments Hub is a kind of full stack, uh, code management package registry. So every environment is a Python project where you can have dependencies and versions and uploading your evals and whatnot.

**[11:41](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=701s)** Um, but the environments are very simple. They start simple. They can get really complicated, but this one's pretty simple, where we just kind of define our tools as async Python functions.

**[11:50](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=710s)** We have our dataset, and we have what we call a rubric. And so a rubric is the abstraction for managing the different pieces of your rewards, where you can kind of compose different things.

**[11:59](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=719s)** You can also have metrics that are just a zero reward but are for im- uh, observability of what's going on. And then the other piece of doing training will be a config.

**[12:08](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=728s)** And so the config here is for our Prime RL trainer, which is our kind of large scale training stack, which has been our, uh, culmination of all the best practices from the research literature for large scale asynchronous RL training.

**[12:19](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=739s)** Um, but the config files are intended to expose kind of the pieces that people need to think about. In ways that are starting to get you more into the algorithm but are also still designed to be pretty high level, pretty self-contained, and with, with defaults that we think are going to be sensible for a lot of people.

**[12:34](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=754s)** And so running this is just kind of running a command line with, uh, you specify the environment, and if it's in the Environments Hub, it'll automatically install it and start your training run.

**[12:43](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=763s)** And then you can, if you're lucky, see your reward curve just shoot right up. Um, and sometimes it doesn't g- go this nicely, but the process of doing this is iterating on your environment, on your rewards, and your data and your tasks to understand what makes this task holistically actually tangible in practice.

**[13:01](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=781s)** How do you tune the parameters? How do you look at your data? How do you define your rewards? Uh, and if you do this right, you can get really good improvements, especially from really small models, but also from much larger, larger models.

**[13:10](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=790s)** And so in this example, for the, the WikiSearch one, we started with a, a Qwen3-4B model, which was about fifty-five percent, and after training, it was at eighty-nine percent on par with, uh, much larger models like GPT-4.1, as well as reasoning models like, uh, GPT-5 Mini.

**[13:24](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=804s)** And so I think this practice of taking small models and being able to make them much better is a big win for a lot of applications where you either you want a really fast model, you want a really cheap model, you want a really, really powerful model because the best models out there just aren't quite good enough.

**[13:38](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=818s)** These are all the different things you can do with model customization. And this practice of doing, of creating environments isn't only for customization, but it gives you this option.

**[13:46](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=826s)** And so if you need to do evals anyways, it's useful to think of them as environments because the environment opens a lot of doors for whether this is prompt tuning or whether it's model selection or whether it's just getting a better sense of how your system could work at scale with many, many users in parallel.

**[14:04](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=844s)** It's a design process that really forces you to kind of pin down what is the thing I care about. What is my agent, what is my product, what is my harness, what am I optimizing for?

**[14:14](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=854s)** Um, and so to kind of fully stress test this, we've been training a large model which will be out into the world quite soon called Intellect-3 with our full Prime RL stack.

**[14:22](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=862s)** And this has been us really kind of validating the efficiency and performance at a very large scale. So this is a hundred B+ model trained on five hundred GPUs, where we've kind of done the end-to-end, uh, post train of SFT and RL, which the Prime RL stack also has SFT if people wanna do that.

**[14:37](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=877s)** But it's also been about just understanding all the best practices. We love reading papers, and we try to kind of try out all the tricks and see which ones work and see which ones don't, and then distill this into a library with Prime RL that can then be kind of consumed by the end user without needing to

**[14:52](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=892s)** do all of this, uh, implementation themselves. And so for us, it being open is very important. So Prime RL is on GitHub. You can go find it, verifiers is on GitHub if you wanna check it out.

**[15:02](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=902s)** And for us, this is really about opening the door for more people to start learning about these things and for incorporating it into their workflows for optimizing their models and their products.

**[15:12](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=912s)** Um, and the only way to do this that we've... What we see as the best way to do this is through growing community. And so for us, it's been really important to really think about getting good feedback loops from the people who are building with this and understanding what they want, understanding what's going well, understanding what's painful,

**[15:29](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=929s)** and addressing those problems. And so we've done a number of community programs in terms of sponsoring different kind of small tasks to, uh, a research residency program with, uh, grad students around the world, uh, and collecting like a, a smaller subset of the Environments Hub ones where we'll actually review them manually.

**[15:43](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=943s)** And so this repo here, the Prime Environments repo, is the ones where we are doing these directly, where we're kind of offering to look over someone's kind of example implementation.

**[15:52](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=952s)** And so we've had hundreds of these come in, and there will be hundreds more, and, uh, it's been a great learning process because it's forced us to fix a lot of things.

**[15:59](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=959s)** We kind of understand the rough edges, we understand what we need to add, and we're kind of then distilling all of these learnings into what will be our kind of upcoming, uh, platform product, which we're calling Lab.

**[16:11](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=971s)** And the idea of Lab is to give people an interface, a platform where they can browse environments, they can run their evals, they can do their inference, they can do their fine-tuning, and they can have research be more accessible in a way that it hasn't been historically.

**[16:25](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=985s)** Because I think a lot of people find infrastructure very painful. They find dealing with Torch versions painful, Flash Attention, vLLM, and getting all these things to work. We are happy to do that, but we understand that a lot of people may not want to.

**[16:40](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1000s)** Um, and so the idea with this is that if you wanna go read the code, you can go read the code, but you don't have to run it. We can run it for you.

**[16:47](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1007s)** Um, and so this has been our version, which will be kind of out into the world in the near future, of trying to allow people to really focus on the environment where the entry point to Lab will be the environment.

**[16:59](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1019s)** If you wanna do synthetic data in SFT, build, let's build an environment. If you wanna do your evals, you build that as an environment. If you wanna do RL, you build an environment.

**[17:06](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1026s)** And I think building an environment is the kind of thing that

**[17:11](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1031s)** I imagine a lot p- more people are going to want to be doing as we start really seeing where models are headed. In some cases, this will be we're gonna use fine-tuning services from the labs because they're gonna offer this because people want it.

**[17:24](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1044s)** In some cases, this will be we really care about the smallest model we can run on-prem at the lowest latency, and we're really just gonna optimize for our one thing.

**[17:32](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1052s)** Or it could just be research for the sake of research and advancing our kind of collective understanding of how this stuff all works. And I think that's really our goal, is to have a world where there's gonna be a lot of AI and where we can all kind of talk about it and understand it and look at

**[17:46](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1066s)** it and poke at it and tweak it and have a better sense of what we're actually building, because I think there's a lot of times when it feels like we're just kind of the model is a black box.

**[17:55](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1075s)** And digging into the research and going under the hood and changing things and breaking things tells you a lot about how these models work. It tells you a lot about understanding where they came from, where they could be going, where they might be headed, and preparing for that future.

**[18:10](https://www.youtube.com/watch?v=_IzZWeuTx7I&t=1090s)** Thanks. [upbeat music]
