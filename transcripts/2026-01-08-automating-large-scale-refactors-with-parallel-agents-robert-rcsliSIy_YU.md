---
title: "Automating Large Scale Refactors with Parallel Agents - Robert Brennan, OpenHands"
video_id: "rcsliSIy_YU"
url: "https://www.youtube.com/watch?v=rcsliSIy_YU"
upload_date: "2026-01-08"
date_precision: "exact"
duration: "1:16:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 10263
---

# Automating Large Scale Refactors with Parallel Agents - Robert Brennan, OpenHands

[Watch on YouTube](https://www.youtube.com/watch?v=rcsliSIy_YU) · uploaded 2026-01-08 · 1:16:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/rcsliSIy_YU-automating-large-scale-refactors-parallel-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=0s)** [upbeat music] All right, thank you all for, for joining for Automating Massive Refactors with,

**[00:25](https://www.youtube.com/watch?v=rcsliSIy_YU&t=25s)** uh, with Parallel Agents. Um, super excited to talk to you all today about, uh, you know, what we're doing with OpenHands to really automate large scale chunks of software engineering work.

**[00:36](https://www.youtube.com/watch?v=rcsliSIy_YU&t=36s)** Lots of, uh, lots of toil related to tech debt, code maintenance, code modernization. Uh, these are tasks that are super automatable. Uh, you can throw a-- at them, but they tend to be way too big for like, you know, a single just one shot.

**[00:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=48s)** Uh, so it involves a lot of what, what we call agent orchestration. Uh, we're gonna talk a little bit about how we do that, uh, with OpenHands and also just more generically.

**[00:58](https://www.youtube.com/watch?v=rcsliSIy_YU&t=58s)** Uh, a little bit about me. Um, my name is Robert Brennan. I'm the co-founder and CEO at OpenHands. Uh, my background is in dev tooling. I've been working in open source dev tools for over a decade now.

**[01:10](https://www.youtube.com/watch?v=rcsliSIy_YU&t=70s)** I've also been working in natural language processing for about the same amount of time. Um, uh, I've been really excited over the last few years to see those two fields suddenly converge as LLMs obviously are really good at writing code.

**[01:22](https://www.youtube.com/watch?v=rcsliSIy_YU&t=82s)** Uh, but I'm super excited to be, to be working in this space. Uh, then OpenHands is an MIT licensed coding agent. Uh, OpenHands started as OpenDevin about a year and a half ago when Devin first launched their, uh, demo video of a fully autonomous software engineering agent.

**[01:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=97s)** Uh, my co-founders and I saw that, got super excited about, you know, what was possible, what the future of software engineering might look like, uh, but realized that that shouldn't happen in a black box, right?

**[01:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=105s)** If our jobs are gonna change, we want that change to be driven by the software development community. We wanna have a say in that change. Um, and so we started OpenHands, uh, then OpenDevin, uh, as a way to give the community a way to help drive what the future of software engineering might look like in an AI-powered

**[02:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=121s)** world. Uh, so hopefully not, uh, controversial for me to say that software development is changing. Um, I know my workflow has changed a great deal, uh, in the last year and a half.

**[02:13](https://www.youtube.com/watch?v=rcsliSIy_YU&t=133s)** Um, uh, I would say now, like, you know, pretty much every line of code that I write goes through an agent. Uh, rather than me opening up my IDE and typing out lines of code, I'm now, uh, asking an agent to do the work for me.

**[02:25](https://www.youtube.com/watch?v=rcsliSIy_YU&t=145s)** I'm still, you know, doing a lot of critical thinking. You know, a lot of the, the mentality of the job hasn't changed, but what the actual work looks like has changed quite a bit.

**[02:34](https://www.youtube.com/watch?v=rcsliSIy_YU&t=154s)** Uh, but what I wanna convince you all of is that it's still changing. We're still just in the first innings of this change. We still haven't realized all the, um, all the impact that large language models are-- have already brought to the job and, uh, are gonna continue to bring to the job as they improve.

**[02:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=169s)** Uh, I would say even if you froze large language models today, and they didn't get any better, you would still see the job of software engineering changing very drastically over the next two to three years as we figure out ways to operationalize the technology.

**[03:02](https://www.youtube.com/watch?v=rcsliSIy_YU&t=182s)** Uh, I think there's still a lot of, uh, sort of psychological and organizational hurdles to adopting, uh, large language models within software engineering. Um, and we're seeing, uh, a lot of those hurdles disappear as time goes on. [clears throat]

**[03:20](https://www.youtube.com/watch?v=rcsliSIy_YU&t=200s)** Uh, brief history of kinda how we got here. Um, everything started, I would say, with what I call context-unaware code snippets. Um, some of the first large language models, it turned out, were very good at writing chunks of code, especially things that they'd seen over and over again.

**[03:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=213s)** So you could ask it to write bubble sort. Uh, you could ask it for, you know, small algorithms. You know, how to, how to access a SQL database, things like that.

**[03:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=221s)** Uh, it was able to generate little bits of code. It was able to, to, you know, seem to understand the logic a bit. But this was totally context-unaware, right?

**[03:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=228s)** It was just dropping code into a chat window that you had asked for. It had no idea what project you were working on, what the context was.

**[03:56](https://www.youtube.com/watch?v=rcsliSIy_YU&t=236s)** Shortly thereafter, we got these context-aware code generation. Uh, so like GitHub Copilot as autocomplete, um, was probably, like, the, the best example here, right? Um, suddenly you had something within your IDE.

**[04:08](https://www.youtube.com/watch?v=rcsliSIy_YU&t=248s)** It could see, you know, where you're typing, you know, what the, what the code you're working on is. Uh, and it could generate code that was specific to your code base that referenced, you know, local variable names, that referenced, you know, local table names in your database.

**[04:20](https://www.youtube.com/watch?v=rcsliSIy_YU&t=260s)** Uh, huge, huge improvement for, um, uh, you know, our productivity. So instead of copy-pasting back and forth between the ChatGPT window and your IDE, now all of a sudden you can see the little robot get eyes.

**[04:31](https://www.youtube.com/watch?v=rcsliSIy_YU&t=271s)** It can see inside your code base, and it can actually generate relevant code for your, for your, uh, code base.

**[04:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=277s)** And then I think the, the giant leap happened in early twenty twenty-four, um, with the launch of Devin, and then, uh, the next day the launch of OpenDevin, now OpenHands.

**[04:47](https://www.youtube.com/watch?v=rcsliSIy_YU&t=287s)** Uh, this is where we first started to see, uh, autonomous coding agents. So this is when AI started not just writing code, but it could run the code that it wrote, and it could Google an error message that came out, find a Stack Overflow article, apply that to the code, add some debug statements into the code, and

**[05:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=301s)** run it, and see what happens. Uh, basically automating the entire inner loop of development. Um, this was, this was a huge, uh, step function forward. Um, you can see the little, the little robot gets arms in this picture.

**[05:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=314s)** Uh, this was a, this was a huge jump, at least, at least in my own productivity, um, being able to, like, just write a couple sentences of English, give it to an agent, and let it churn through the task until it's got something that's actually working, running tests are passing.

**[05:29](https://www.youtube.com/watch?v=rcsliSIy_YU&t=329s)** And then now what we're seeing is, uh, parallel agents, what we're calling agent orchestration. Uh, folks are figuring out how to get multiple agents working, uh, in parallel, sometimes talking to each other, sometimes spinning up new agents under the hood.

**[05:42](https://www.youtube.com/watch?v=rcsliSIy_YU&t=342s)** Um, you have agents creating agents. Um, this is, uh, I would say kind of bleeding edge of what's possible. Um, people are just starting to experiment with this, are just starting to see success with this at scale.

**[05:54](https://www.youtube.com/watch?v=rcsliSIy_YU&t=354s)** But there are some, uh, some really good tasks that are, um, uh, very amenable to this sort of workflow. Uh, and it has the potential to really, uh, automate away a huge mountain of tech debt that sits under, you know, every contemporary software company.

**[06:13](https://www.youtube.com/watch?v=rcsliSIy_YU&t=373s)** A little bit about kind of like the, the market landscape here. Uh, again, you can kind of see that same evolution from left to right, where we really started with, uh, you know, plug-ins, like GitHub Copilot inside of our existing IDEs, then we got these like AI, AI-empowered IDEs, IDEs with like AI tacked onto them.

**[06:29](https://www.youtube.com/watch?v=rcsliSIy_YU&t=389s)** Um, I would say your, your median developer is kind of adopting local agents now. They may be running Claude Code locally for, uh, one or two things, uh, maybe some ad hoc tasks.

**[06:39](https://www.youtube.com/watch?v=rcsliSIy_YU&t=399s)** Uh, your early adopters though, are starting to look at cloud-based agents, agents that get their own sandbox running in the cloud. This allows, uh, those early adopters to run as many agents as they want in parallel.

**[06:52](https://www.youtube.com/watch?v=rcsliSIy_YU&t=412s)** Uh, it allows them to run those agents much more autonomously than if they were running on their local laptop. Right? If it's running on your local laptop, there's nothing stopping the agent from doing rm -rf /, trying to delete everything in your home directory, whatever it might do, installing some weird software.

**[07:05](https://www.youtube.com/watch?v=rcsliSIy_YU&t=425s)** Whereas if it's got its own like containerized environment somewhere in the cloud, you can run a little bit more safely knowing that, you know, the worst it can do is ruin its own environment.

**[07:13](https://www.youtube.com/watch?v=rcsliSIy_YU&t=433s)** Uh, and, um, uh, you don't have to like sit there babysitting it, hitting the Y key every time it wants to run a command. Uh, so those cloud-based environments, much more scalable, uh, a bit more secure.

**[07:24](https://www.youtube.com/watch?v=rcsliSIy_YU&t=444s)** Um, and then, uh, I would say at the far right here, what we're really just seeing the top like one percent of early adopters, uh, start to experiment with is orchestration.

**[07:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=453s)** This idea that you not only have these agents running in the cloud, but you have them talking to each other. Um, you're coordinating those agents, you know, on a larger task.

**[07:42](https://www.youtube.com/watch?v=rcsliSIy_YU&t=462s)** Uh, maybe those agents are spinning up sub-agents within the cloud that have their own sandbox environments. Um, some really cool stuff happening there. Uh, I would say, you know, with OpenHands, we, we generally started with cloud agents.

**[07:54](https://www.youtube.com/watch?v=rcsliSIy_YU&t=474s)** Uh, we've leaned back a little bit and built a local CLI similar to Claude Code in order to meet developers where they are today. You know, these, these types of experiences are much more comfortable for developers.

**[08:04](https://www.youtube.com/watch?v=rcsliSIy_YU&t=484s)** Uh, you know, we've been using autocomplete for decades, just got a million times better with GitHub Copilot. Um, I would say these experiences on the right side are very foreign to developers.

**[08:12](https://www.youtube.com/watch?v=rcsliSIy_YU&t=492s)** They feel very strange to like give off a task to an agent or a fleet of agents, uh, and let that do the work for you. It feels kind of like, uh, for me at least, uh, the jump that I made when I went from being an IC to being a manager, uh, is, is what it feels

**[08:26](https://www.youtube.com/watch?v=rcsliSIy_YU&t=506s)** like going from writing code myself to giving that code to agents. Uh, so a very, very different way of working. I think one that developers have been very slow to adopt.

**[08:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=513s)** Um, but again, the, the top one percent or so of engineers that we've seen adopt the stuff on the right side of this, uh, landscape, uh, they've been able to get, you know, massive, massive lifts in productivity and tackle huge backlogs of tech debt that their teams just weren't getting to.

**[08:50](https://www.youtube.com/watch?v=rcsliSIy_YU&t=530s)** Uh, some examples of where you would wanna use orchestration rather than a single agent. Uh, typically these are tasks that are going to be very repeatable and very automatable.

**[08:59](https://www.youtube.com/watch?v=rcsliSIy_YU&t=539s)** Uh, so some examples are things like your basic code maintenance tasks, right? Every code base has to, uh, you know, there's, there's a certain amount of work to do to just keep the lights on, right?

**[09:09](https://www.youtube.com/watch?v=rcsliSIy_YU&t=549s)** To keep dependencies up to date, to, uh, make sure that any vulnerabilities get solved. Uh, we have one client, for instance, that is using OpenHands to, uh, remediate CVEs throughout their entire code base.

**[09:21](https://www.youtube.com/watch?v=rcsliSIy_YU&t=561s)** They have tens of thousands of developers, thousands and thousands of repositories. Um, and basically every time a new vulnerability gets announced in an open source project, they have to go through their entire code base, figure out which of their repos are vulnerable, uh, submit a pull request to that code base to, uh, actually, uh, you know, resolve

**[09:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=577s)** the CVE, update whatever dependency, fix breaking API changes. Uh, and they've seen a thirty X improvement on time to resolution for these CVEs by doing, uh, orchestration at scale.

**[09:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=588s)** Uh, they basically have a setup now where every time a new CVE gets announced, new vulnerability gets in, uh, they kick off an OpenHands session to scan a repo for that vulnerability, uh, make any code changes that are necessary, and open up a pull request, and all the downstream team has to do is click merge, uh, the

**[10:06](https://www.youtube.com/watch?v=rcsliSIy_YU&t=606s)** changes. Um, you can also do this for like automated documentation and release notes. Um, there's a bunch of modernization challenges that, uh, companies face. Um,

**[10:18](https://www.youtube.com/watch?v=rcsliSIy_YU&t=618s)** for instance, uh, you might want to add type annotations to your Python code base if you're working in Python 3. Um, you might want to split your Java, you know, monolith into microservices.

**[10:29](https://www.youtube.com/watch?v=rcsliSIy_YU&t=629s)** Uh, these are the sorts of tasks that are still gonna take a lot of, um, thought for an engineer. You know, you can't just like, again, one-shot it with Claude Code and say like, uh, you know, "Refactor my monolith as microservices."

**[10:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=641s)** Uh, but it is still very rote work, right? You're still just kind of like copying and pasting a lot of code around. So if you thoughtfully orchestrate agents together, they can do this.

**[10:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=649s)** Um, a lot of migration stuff, so migrating from like old versions of Java to new versions of Java. We're working with, uh, one client to migrate a bunch of Spark 2, 2 jobs to Spark 3.

**[10:58](https://www.youtube.com/watch?v=rcsliSIy_YU&t=658s)** Um, we've, uh, used, uh, OpenHands to migrate our entire front end from React, uh, from Redux to Zustand. Uh, so you can do these very large migrations. Again, lots of very rote work.

**[11:09](https://www.youtube.com/watch?v=rcsliSIy_YU&t=669s)** Still takes a lot of, um, thinking from a human about how they're gonna orchestrate these agents. Uh, but then a lot of tech debt. Uh, detecting unused code, getting rid of that.

**[11:19](https://www.youtube.com/watch?v=rcsliSIy_YU&t=679s)** Um, you know, uh, we, we have one client who's using our SDK to basically scan their data.logs every time there's a new error pattern, go into the code base, and, uh, add error handling, fix whatever problem is, uh, is cropping up.

**[11:32](https://www.youtube.com/watch?v=rcsliSIy_YU&t=692s)** Uh, so lots of things that, you know, are a little too big for a single agent to just one-shot, um, but are super automatable, are good tasks to handle with agents as long as you're thoughtful about orchestrating them.

**[11:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=705s)** A bit about why these aren't one-shot-able tasks. Uh, some of them are technological problems, some of them are more like human psychological problems. On the technology side, you have a limited amount of context, uh, that you can give to the agent, so extremely long-running tasks or tasks that span like a very large code base.

**[12:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=721s)** Usually, you don't really have enough there. You might have to, uh, compact that context window to the point where the agent might get lost. Uh, we've all seen the laziness problem.

**[12:10](https://www.youtube.com/watch?v=rcsliSIy_YU&t=730s)** Uh, I've tried to one-shot some of these types of tasks, and the agent will say, "Okay, I've migrated three of your hundred services. Now you need to hire a team of six people to do the rest."

**[12:19](https://www.youtube.com/watch?v=rcsliSIy_YU&t=739s)** Um, uh, the agents often lack domain knowledge within your code base, right? They don't have the same intuition that you do for the problem. Um- Uh, and errors compound.

**[12:28](https://www.youtube.com/watch?v=rcsliSIy_YU&t=748s)** When you go on these really long trajectories with an agent, uh, a tiny error in the beginning is going to, uh, you know, compound over time. The agent's gonna basically repeat that error over and over and over again for every single step that it takes in its task.

**[12:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=761s)** Uh, and then on the human side, uh, you know, we do have this intuition for the problem that we can't convey. You know, say you want to break your monolith into microservices, you probably have a mental model of how that's going to work.

**[12:51](https://www.youtube.com/watch?v=rcsliSIy_YU&t=771s)** Uh, if you just tell the agent, "Break the monolith into microservices," it's just gonna take a shot in the dark based on patterns it's seen in the past without any real understanding of your code base.

**[13:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=780s)** Um, we have some difficulty decomposing tasks for agents and understanding, like, what an agent can actually get done, uh, in one shot. Um, uh, we also, like you, you, uh, do need this intermediate review, intermediate check-in from the human as the agent's doing its work.

**[13:16](https://www.youtube.com/watch?v=rcsliSIy_YU&t=796s)** We'll talk a little bit about what that loop looks like later. Um, but it's, again, not something you can just, like, tell an agent to do and expect the final result to come in.

**[13:23](https://www.youtube.com/watch?v=rcsliSIy_YU&t=803s)** You have to kind of approve things as the agent goes along.

**[13:27](https://www.youtube.com/watch?v=rcsliSIy_YU&t=807s)** Uh, and then not having a clear definition of done. I think, uh, if you don't really know what finished looks like for this project, it's hard to tell the agent.

**[13:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=817s)** Uh, on these types of orchestration tasks, I want to make it super clear that we don't expect every developer to be doing agent orchestration. Um, we think most developers are going to use a single agent locally, uh, for, you know, sort of ad hoc tasks that are common for engineers.

**[13:50](https://www.youtube.com/watch?v=rcsliSIy_YU&t=830s)** Building new features, uh, fixing a bug, things like that. I think running Claude Code locally, uh, in a familiar environment alongside an IDE is probably going to be a common workflow at least for the next couple of years.

**[14:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=841s)** Uh, what we're seeing is that a small percentage of engineers who are early adopters of agents, who are really excited about agents, are finding ways to orchestrate agents to tac- tackle, like, huge mountains of tech debt at scale, and get a much bigger lift in productivity for that smaller select set of tasks, right?

**[14:18](https://www.youtube.com/watch?v=rcsliSIy_YU&t=858s)** You're not gonna see a three thousand percent lift in productivity for all software engineering. You're probably gonna get more of that, you know, twenty percent lift that everybody's been reporting.

**[14:26](https://www.youtube.com/watch?v=rcsliSIy_YU&t=866s)** Uh, but for some select tasks like CVE remediation or codebase modernization, you can get a massive, massive lift. You can do, you know, engineer years of work in a, in a couple of weeks.

**[14:39](https://www.youtube.com/watch?v=rcsliSIy_YU&t=879s)** Uh, I wanna talk a little bit about what these workflows look like in practice. So this loop probably looks pretty familiar if you're used to working with local agents.

**[14:47](https://www.youtube.com/watch?v=rcsliSIy_YU&t=887s)** Uh, this is very typical loop. It looks a lot like the inner loop of development for, you know, non-AI coding as well. But basically, you know, you give the agent some prompts.

**[14:56](https://www.youtube.com/watch?v=rcsliSIy_YU&t=896s)** Uh, it does some work in the background. Maybe you babysit it and watch, you know, everything it's doing, and hit the Y key every time it wants to run a command.

**[15:03](https://www.youtube.com/watch?v=rcsliSIy_YU&t=903s)** Uh, then the agent finishes. You look at the output. Uh, you see if the tests are passing. You see if this actually satisfies, uh, what you've asked for. And then maybe you prompt the agent again to get it to get a little closer to the answer, or maybe you're satisfied with the result.

**[15:15](https://www.youtube.com/watch?v=rcsliSIy_YU&t=915s)** You, uh, you know, you commit the results and, and push.

**[15:20](https://www.youtube.com/watch?v=rcsliSIy_YU&t=920s)** For bigger orchestrated tasks, this becomes a little bit more complicated. Uh, basically, what you need to do is, uh, you or maybe, uh, hand in hand with Claude, you want to decompose your task into a series of tasks that can be executed individually by agents.

**[15:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=937s)** Uh, then you'll send off an agent for each one of those individual tasks, and you'll do one of those, one of those agents for each of the individual tasks.

**[15:44](https://www.youtube.com/watch?v=rcsliSIy_YU&t=944s)** And then finally, at the end, uh, you, maybe with the help of an agent, are gonna need to collate all the output together from all those individual agents into a single change, uh, and merge that into your code base.

**[15:58](https://www.youtube.com/watch?v=rcsliSIy_YU&t=958s)** Very importantly, there's still a lot of human in the loop here. Uh, you need to review not just the final output of the collated result, but, uh, the intermediate outputs for each agent.

**[16:08](https://www.youtube.com/watch?v=rcsliSIy_YU&t=968s)** Um, I like to tell folks the goal is not to automate this process a hundred percent. It's something like ninety percent automation. Uh, that's still, you know, an order of magnitude productivity lift.

**[16:17](https://www.youtube.com/watch?v=rcsliSIy_YU&t=977s)** Um, I think this is, this is really tricky to get right. This is where a lot of, like, thought comes into the process of, like, how am I gonna break the task down so that I can verify each individual step, uh, and so that, uh, I can actually, uh, automate this whole process without just ending up with

**[16:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=993s)** a AI-coded mess. Uh, this is a typical Git workflow that I like to use for tasks like this. Uh, typically, we'll start a new branch on our repository.

**[16:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1005s)** Uh, we might add some handles and context to that branch using like an AGENTS.md, or in OpenHands we have the concept of a micro agent. Uh, but I-- Just some markdown explaining, you know, here's what we're doing here, uh, just so the agent knows, okay, we're migrating from Redux to Zustand, or, uh, we're gonna migrate these

**[17:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1021s)** Spark 2 jobs to Spark 3. Uh, you might want to put some kind of scaffolding in place. Uh, I'll talk a little bit more about examples of, of, uh, scaffolding later.

**[17:10](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1030s)** Uh, then you're gonna create a bunch of agents based on that, on that first branch. Uh, the idea is that they're going to be submitting their work into that branch, and it's basically gonna accumulate our work as we go along.

**[17:21](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1041s)** And then eventually, once we get to the end, we can rip out our scaffolding and merge that branch into main. Uh, now for, uh, if you're, you're kind of getting started with this, I would suggest limiting yourself to about three to five concurrent agents.

**[17:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1053s)** Uh, I find more than that, your brain starts to break. Uh, but for folks that have really adopted orchestration at scale, uh, we see them running hundreds, even thousands of agents concurrently.

**[17:44](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1064s)** Usually, a human is not, uh, in the loop for, you know, one human is not on the hook to review every single one, but maybe those agents are sending out pull requests to individual teams, things like that.

**[17:53](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1073s)** Uh, so you can scale up very aggressively once you start to get a feel for how all this works and you feel like you have a very good way of getting that human input into the loop.

**[18:04](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1084s)** I'm gonna kick it off to, uh, my coworker Calvin here. He's gonna talk about, uh, a very, very large scale migration, uh, basically, uh, eliminating code smells from the OpenHands codebase that he did using our, uh, Refactor SDK, which we'll show up here.

**[18:21](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1101s)** Um, Calvin. OpenHands excels at solving atomic coding tasks. Give it a focused problem, something like, "Fix my failing CI," and "Add and debug these endpoints," and it delivers. But like all agents, it can stumble when the scope grows too large.

**[18:38](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1118s)** Let's say I want to refactor an entire code base, maybe enforce certain type checking, update a major dependency, or even migrate from one framework to another.

**[18:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1128s)** These are not atomic tasks. They're sprawling, interconnected changes that can touch hundreds of files.

**[18:54](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1134s)** To tackle problems at this scale, we're using the OpenHands Agent SDK to build tools designed specifically to orchestrate collaboration between humans and multiple agents.

**[19:06](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1146s)** As an example, let's work to eliminate code smells from the OpenHands repository. Here's the repository structure. Just the core agent definition has about three hundred and eighty files, uh, spanning sixty thousand lines of code.

**[19:20](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1160s)** Says a lot about the volume of the code, but not much about the structure. So let's use our new tools to visualize the dependency graph of this chunk of the repository.

**[19:30](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1170s)** Here, each node represents a file. The edges show dependencies, who imports who. And as we keep zooming out, it becomes clear this tangled web is why refactoring at scale is hard.

**[19:43](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1183s)** To make this manageable, we need to break this graph up into human-sized chunks. Think PR-sized batches that an agent can handle and a human can understand.

**[19:52](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1192s)** There are many ways to batch based on what's important to you. Graph theory algorithms give strong guarantees about the structure of edges in between induced batches, but for our purposes, we can simply use the existing directory structure to make sure that semantically related files appear inside the same batch.

**[20:08](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1208s)** Navigating back to the dependency graph, we can see that the colors of the nodes are no longer randomly distributed. Instead, they correspond to the batch that each of those associated files exists in.

**[20:18](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1218s)** Zooming out and zooming back in, we easily find a cluster of adjacent nodes that are all the same color, which indicates that an agent is going to process all of those files simultaneously.

**[20:28](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1228s)** Of course, this graph is still large and incredibly tangled. To construct a simpler view, we'll build a new graph where nodes are batches and the edges between those nodes are dependencies that are inherited from the files within each of those batches.

**[20:42](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1242s)** This view is much simpler. We can see the entire structure on our screen at the same time.

**[20:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1248s)** But this is something we want to do after batches. Using a graph, we can identify batches that have no dependencies and then inspect the files that go into them.

**[20:57](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1257s)** This batch, for example, has sixteen files. Looks like it's an init file. It's probably empty. Let's check.

**[21:04](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1264s)** Now, this is a tool intended for human and AI collaboration, so once we know that this file is empty, we might determine that it's better to move it elsewhere.

**[21:12](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1272s)** Or maybe we're okay keeping it inside this batch, and all that we want to do is add a note to ourselves or review the batch so we know the contents.

**[21:20](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1280s)** Of course, when refactoring code, it's important to consider the complexity of the code that you're working with. This batch is trivial. Let's find one that's a little bit more complex.

**[21:30](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1290s)** Here's a batch that has four files that also reasonably chunky, and the complexity measures reflect this. These are useful to indicate to a human that we should be more careful when manipulating this batch and, for example, the first file we examine.

**[21:44](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1304s)** So how are we actually going to get rid of code smells? Well, it's a two-step process indicated by these buttons right here.

**[21:51](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1311s)** Before we can fix the code by removing code smells, we need to identify what's wrong in the first place. Enter the verifier. There are several different ways of defining the verifier based on what you care about.

**[22:03](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1323s)** You can set it to be programmatic, so it calls a Bash command. This is useful if your verification is checking unit tests or running a linter or a type checker.

**[22:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1334s)** Instead, though, because I'm interested in code smells, I'm going to be using a language model that's going to be looking at the code and trying to identify any problematic patterns based on a set of rules that I've provided.

**[22:24](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1344s)** Now let's go back to our first batch and actually put this verifier to use. Remember, this batch is trivial, and fortunately, the verifier recognizes it as such. It comes back with an excellent report indicating which code smells it identified and which it didn't, and the status of this batch is turned to completed, green, good.

**[22:42](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1362s)** And this change in status is also reflected in the batch graph. Navigating back and toggling the color distillery, we can see that we have exactly one node out of many completed, and the rest are still yet to be handled.

**[22:55](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1375s)** But this already gives us a really good sense of the work that we've done and how it fits into the bigger picture.

**[23:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1381s)** So now our strategy for ensuring that there are no code smells in the entirety of our repository is straightforward. We just have to ensure that every single node on this batch graph turns green.

**[23:10](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1390s)** So let's go back to our batches and continue verifying until we run across a failure. We'll keep going in dependency order, making sure that we pick nodes that don't have any dependencies on other batches that we have yet to analyze.

**[23:23](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1403s)** This next batch is about as simple as the first, but because the init file is a little bit more complex, the report that gets generated is a little bit more verbose.

**[23:32](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1412s)** Continuing down the list, we come across the batch we identified earlier with some chunky files that have relatively high code complexity, and this batch happens to give us our first verification failure.

**[23:42](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1422s)** Notice that the status turns red instead of green.

**[23:46](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1426s)** Now, this batch has more files than what we've seen in the past, so the verification report is proportionally longer. Looking through, I see that it is listing file by file the code smells that it identified and which files.

**[24:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1440s)** I see one file is particularly egregious with its violations. We'll have to come back to that.

**[24:07](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1447s)** And if we zoom all the way back out to the batch graph and look at status indicators, we'll see the two green nodes representing the batches we've already successfully verified.

**[24:16](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1456s)** We'll also see the red node representing the batch that we just saw fail verification. Now, if our stated goal is to turn this entire graph green, this red node presents a little bit of an issue.

**[24:26](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1466s)** To convert this red node into a green node, we need to address the problems that the verifier found using the next step of the pipeline, the fixer.

**[24:35](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1475s)** Just like the verifier, the fixer can be defined in a number of different ways. The programmatic fixer can run a Bash command, or you can feed a batch into a language model and hope it addresses the issues in a single step.

**[24:47](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1487s)** But by far, the most powerful fixer that we have uses the OpenHands Agent SDK to make a clean copy of the code and spin up an agent that has access to all sorts of tools to run tests, examine the code, look at documentation on the internet, and do whatever it needs to, to address these issues.

**[25:05](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1505s)** So let's go back to the Spin up and Dash and run the fixer and see what happens.

**[25:10](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1510s)** Now, this part of the demo is sped up considerably, but because we're exploring these batches in dependency order, while we're waiting, we can continue to go down the list, run our verifiers, and spinning up new instances of the OpenHands agent using the SDK until we come across a node that's blocked because one of its upstream dependencies is

**[25:28](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1528s)** still incomplete. When the fixer is done, the status of the batch is reset. We'll need to rerun verification in the future to make sure that the associated open is reading in.

**[25:38](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1538s)** Looking at the report that the fixer has returned, there's not much information. Just the title of the PR. We've set this up so that every fixer produces a nice, tidy pull request ready for human approval.

**[25:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1549s)** Just because the refactor is automated doesn't mean it needs to be unreviewed.

**[25:54](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1554s)** And here's the generated PR. The agent has done an excellent job of summarizing the code smells it identified, the changes made to address those, as well as any changes that it did not make.

**[26:04](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1564s)** It's also less than helpful, and that's for the reviewer, and it's a note for anybody working on this part of the code in future ages to request.

**[26:12](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1572s)** And when we look at the contents of this PR, we see it's very reasonable. All of the changes are tightly focused on addressing the code smells that we provided earlier, and we've only modified a couple hundred lines of code, the bulk of which is simply refactoring a deeply nested block into its own function call.

**[26:28](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1588s)** Not all of PRs are going to be this small, but our batching strategy and narrow instructions ensure that the scope of the changes are well constrained. This helps to improve agent performance, but it also will be easier to review code along.

**[26:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1601s)** From here, the full process for removing code smells from the entirety of the OpenHands code becomes clear. Use the verifier to identify problems. Use the fixer to spin up PRs that address those problems.

**[26:53](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1613s)** Review and merge those PRs to unblock new fixes, and repeat until that entire graph turns green.

**[26:59](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1619s)** We've already used this tool to make some pretty significant changes to the OpenHands code base, including strict typing and improving test coverage, and we could not have done it without the OpenHands Agent SDK powering everything under the hood.

**[27:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1634s)** All right. So that's the, uh, OpenHands Refactor SDK, uh, powered by our OpenHands Agent SDK. Uh, we're gonna walk through a little bit later on in the workshop how to build something, uh, a little simpler, but, uh, very similar, where we get parallel agents working together to fix tasks that were, uh, discovered by an initial agent. [clears throat]

**[27:34](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1654s)** Uh, I wanna talk a little bit about strategy for both decomposing tasks and sharing context between these agents, as they're both really big important parts of agent orchestration. Uh, so effective task decomposition, uh, you're really looking to, uh, break down your very big problem into tasks that a single agent can solve, a single agent can one-shot.

**[27:54](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1674s)** Um, something that can fit in a single commit, single pull request. Um, super, super important because you don't wanna be, you know, constantly iterating with each of the sub-agents.

**[28:03](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1683s)** You want each one-- You want a, a pretty good guarantee that each one is just gonna one-shot the thing. You'll be able to rubber stamp it and get it merged into your ongoing branch.

**[28:12](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1692s)** Uh, you wanna look for things that can be parallelized. This is gonna be a huge way to increase the, uh, the speed of the task. Um, you know, if you're just executing a bunch of different agents serially, you might as well just have a single agent moving through the task serially.

**[28:26](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1706s)** Uh, the more you can parallelize, the more you can get many agents working at once, the faster you're gonna move through the task, uh, and iterate. Um, you want things that you can verify and inspect very easily and quickly.

**[28:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1717s)** Ideally, you'll have something where you can just, like, look at CI/CD status and have good confidence that if everything's green, you're good. Uh, maybe you'll need to click through the application itself, something like that, run, run a command yourself to verify that things look good to you.

**[28:51](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1731s)** Uh, but you wanna be able to very quickly understand whether an agent has done the work you asked it to or not. Uh, and you wanna have clear dependencies and ordering between tasks.

**[29:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1740s)** Uh, you'll notice these, these, uh, criteria are pretty similar to how you might break down work for an engineering team, right? You need to make sure that you have tasks that are maybe separable, tasks that, like, different people on your team can execute in parallel, and then collate the results together.

**[29:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1754s)** You wanna know, uh, once I get task A done, then that unlocks task B, C, and D, and then once those are done, we can do E. Uh, so very similar to breaking down work for a team of engineers.

**[29:26](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1766s)** Uh, there are a few different strategies for breaking down a very large refactor like the one we just saw Calvin just do. Uh, the simplest, like most likely you want, is to just go piece by piece.

**[29:35](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1775s)** You know, you might iterate through every file in your repository, every directory, maybe every function or class. Um, you know, this, this, uh, is a fairly straightforward way to do things.

**[29:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1785s)** It works well, uh, if those, um, dependencies are-- can be kinda executed, um, you know, without depending on one another too much. Um, so good examples might be like adding type annotations to our Python code base.

**[30:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1800s)** Um, uh, and then, you know, at the very end, once you've migrated every single file, say, you can collate all those results into a single PR.

**[30:08](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1808s)** A slightly more sophisticated thing would be to create a dependency tree. Um, and the idea here is to have some order into that piece-by-piece approach where, you know, you start, uh, as we saw Calvin do, you start with like the leaf nodes in your dependency graph, right?

**[30:22](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1822s)** You start with maybe your utility files, get those migrated over. Um, and then anything that depends on those, you know, it's gonna have those, those initial fixes in place, and the dependencies can, uh, can start working through, um, you know, their, their side of the process.

**[30:35](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1835s)** You can basically back your way up to whatever the entry point of the application is. Uh, this is often a, a, uh, better way to proceed. Um, it's more kind of like principle approach for how you're gonna order through these tasks.

**[30:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1848s)** Uh, another example is to create some kind of scaffolding that allows you to live in both the, like, pre-migrated and post-migrated worlds. Um, we did this, uh, for example, when migrating our React state management system.

**[31:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1861s)** Uh, we basically had an agent set up, uh, some scaffolding that would allow us to, to work with both Redux, Redux and Zustand at the same time. Um, uh, pretty ugly, not something you would actually really wanna do, uh, but it allowed us to test the application as each individual component got migrated from the old state management

**[31:18](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1878s)** system to the new state management system. Uh, and then we sent off parallel agents for each of the components, uh, got each component done, and then at the very end, once everything was using Zustand, we were able to rip out all of the, um, uh, all the scaffolding, so there was no more mention of Redux, uh, and

**[31:35](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1895s)** everything was working. But having that scaffolding in place allowed us to validate, you know, as each agent finished its work for just that one component, we could validate the application was still working, that component still works.

**[31:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1905s)** Uh, we didn't have to do everything all at once before we got some kind of human, uh, feedback from the agents.

**[31:52](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1912s)** Uh, next I wanna talk a bit about context sharing. Uh, as you go through a big, large scale project like this, uh, you're going to learn things, right? You're going to figure out, okay, what I-- my original mental model wasn't actually complete.

**[32:04](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1924s)** Uh, I didn't actually, uh, you know, understand the problem correctly. Um, your agents might, uh, run into-- You know, you might have a fleet of agents. You got ten agents running.

**[32:13](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1933s)** They're all hitting the exact same problem. You kinda wanna share the solution to that problem so they're not all getting stuck, right? Uh, there's a bunch of different strategies for doing this context sharing between agents.

**[32:24](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1944s)** Uh, one strategy, like the most naive thing you can do is share everything. Basically, every agent sees every other agent's context. Uh, so this is, uh, not great. Uh, it's basically the same thing as just having a single agent working iteratively through the task.

**[32:35](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1955s)** Uh, you're gonna burn through your context window really quickly if you do something like this. Uh, so this is, this is not the way to go.

**[32:43](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1963s)** Uh, a, a better manual approach would be to have the human being just sort of manually enter information into the agents. Uh, if you have a chat message, a chat window with each agent, you can just paste in like, "Hey, use library one dot two dot three instead of one dot two dot two."

**[32:57](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1977s)** Um, the human can also launch either an AGENTS.md or OpenHands micro agent to pass messages to these agents. Uh, but this does involve manual human effort. Um, uh, it involves a lot more, like, babysitting of the agents, so it's, it's not super scalable.

**[33:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=1994s)** Uh, you can also have the agents basically share context with each other through a file, like AGENTS.md. Uh, you can ha- allow the agents to actually modify this file themselves.

**[33:23](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2003s)** Uh, maybe they send a pull request into the file as they learn new things. Uh, downside here is that sometimes agents will try and learn unimportant things. Uh, they can get kind of aggressive about pushing information to this file, uh, so doing some kind of human review seems to help.

**[33:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2017s)** And then last, uh, this is probably the most, like, leading edge idea here, um, but you can basically give each agent a tool that allows it to send messages to other agents.

**[33:47](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2027s)** Uh, it could be like a broadcast message that goes out to all the other agents, uh, or it could be, uh, you know, point to point conversation. Uh, this is super, uh, fun to experiment with.

**[33:56](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2036s)** We're doing a lot, uh, to experiment with this now, uh, with our SDK. Um, but it's, uh, tricky to get right. It's, uh, you, you-- Once you get agents talking to each other, you're, like, increasing the, uh, uh, level of non-determinism in the system.

**[34:09](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2049s)** Uh, things can get a little blurry. Uh, I have a, an example here on the right of, uh, this is from a metadata support where they had two agents just talk to each other.

**[34:17](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2057s)** They just entered into a loop of wishing each other Zen perfection. Um,

**[34:25](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2065s)** cool. Uh, now I wanna work through an exercise. Uh, I would love it if you all, uh, wanna follow along. Um, you can access this presentation for, uh, copy-pasting purposes at, uh, dev.sh/openhands-workshop.

**[34:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2081s)** Uh, we'll, uh, we'll work through some coding exercises with the OpenHands SDK, specifically to, uh, do CVE remediation at scale. Uh, we're going to write a script that will take in a GitHub repository, scan it for, uh, open source vulnerabilities or CVEs, um, uh, and then set up a parallel agent for every single vulnerability we find to

**[35:02](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2102s)** solve that and open up a pull request. Uh, so dev.sh/openhands-workshop. Uh, let me know if anybody can't access it.

**[35:11](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2111s)** Uh, it's giving me the slideshow.

**[35:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2114s)** So it, so it, it should be the slideshow. If you wanna-- There will be, um,

**[35:19](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2119s)** uh, copy-pasteable prompts and, uh, links and stuff like that around slide twenty-nine.

**[35:24](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2124s)** Got it.

**[35:25](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2125s)** Uh, we'll get there. Uh, so in terms of how this process is gonna work,

**[35:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2133s)** uh, basically, we're going to start with one agent that runs a CVE scan on this repository. It's gonna scan for vulnerabilities. Uh, what's nice about using an agent for this is it can look at the, um, uh, the repository and decide, well, how am I gonna scan for vulnerabilities, right?

**[35:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2148s)** Am I gonna use Trivy to scan a Docker image? Uh, am I going to run npm audit on a package.json? Uh, so it can, it can basically detect the programming language and figure out, how am I gonna scan for CVEs here?

**[36:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2160s)** Uh, then once we have our list of vulnerabilities, we're going to run a separate agent for each individual vulnerability. Uh, each of these agents are gonna research whether or not it's solvable.

**[36:10](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2170s)** Uh, it's gonna update the relevant dependency, fix any breaking API changes throughout the code base, and then, uh, open up a pull request. Uh, what's nice about this is that we can merge those individual PRs once they're ready.

**[36:21](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2181s)** Can you show the link again? One more time.

**[36:22](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2182s)** Yeah. Uh, what's nice about running the solving in parallel is that, you know, we get, we get a bunch of different PRs, uh, so we can merge them as they're ready.

**[36:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2193s)** If one agent gets stuck, one of the vulnerabilities isn't solvable, all the other ones are still gonna work. Uh, maybe we get to ninety percent or ninety-five percent solved.

**[36:42](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2202s)** Uh, we don't have to get to a hundred percent in order to have any value here.

**[36:47](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2207s)** Uh, just a quick pseudocode of what this is gonna look like.

**[36:50](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2210s)** Uh, so this is an example using the OpenHands SDK of how to create an agent. You can see we create a large language model. Um, we then pass that large language model to an agent object, along with some tools, uh, like terminal, a file editor, a task tracker for planning.

**[37:06](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2226s)** Uh, we give it a workspace, and then we just tell it what we want it to do and hit run. Uh, this is a pretty, like, naive hello world example.

**[37:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2234s)** We'll see how it gets a little bit more complicated as we progress through this particular task.

**[37:19](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2239s)** Uh, but then once that first agent is done, we're gonna iterate through all of the vulnerabilities we get back out. Um, and then for each one, we'll send off a new agent, uh, asking it to solve that particular CVE.

**[37:35](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2255s)** All right. So, uh, to get started here, uh, I would say create a new GitHub repository. Uh, we can start to save our work there. Uh, you're also going to need both a GitHub token and an LLM token.

**[37:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2269s)** Uh, I would... Uh, if you sign up for, for OpenHands at app.allhands.dev, you can get a ten dollar free credit, um, LLM credits there. Um, if you're already an existing user, let me know and I can, I can bump up your, your existing credits for the pur-purpose of this exercise.

**[38:05](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2285s)** Um, then we're going to start, uh, an agent server. Uh, this is a, um, uh, basically like a Docker container that's going to house all the work that our agents are doing.

**[38:17](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2297s)** Uh, this is a great way, again, to run agents securely and more scalably. So instead of running the agents on our local machine to solve all these CVEs, uh, we're gonna run them inside of a container.

**[38:28](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2308s)** Uh, hypothetically, if we were doing thousands of CVEs, we could run this in like a Kubernetes cluster so that, you know, we have as many workstations as we want for our agents.

**[38:36](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2316s)** But for the purposes of this exercise, we'll just run one, one Docker container as a, as a home for our agents. Uh, then we can create, uh, an AGENTS.md or an OpenHands micro agent to, uh, you know, start working through this task.

**[38:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2328s)** I'm gonna be using the OpenHands CLI as we go here. Um, you're welcome to check out the OpenHands CLI. You can also use Cursor or Claude Code or whatever you're used to using, uh, as we, uh, kind of vibe-code our way through a CVE remediation process with OpenHands.

**[39:03](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2343s)** Uh, I'm gonna give it a couple minutes. I'm gonna walk through creating my GitHub repo, getting my GitHub token, et cetera. Um, uh, if y'all have any trouble, feel free to raise your hand.

**[39:13](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2353s)** I can come around and, uh, help, you know, getting in all the tokens set up.

**[39:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2377s)** You said app.allhands.dev?

**[39:54](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2394s)** App.allhands.dev. Yeah. So I've got my new GitHub repo here.

**[40:11](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2411s)** Uh, so I'm gonna add a quick OpenHands Micro Agent here.

**[40:22](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2422s)** Create new file. And I'm just gonna tell OpenHands, "Building a new,

**[40:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2448s)** uh, process for remediating CVEs with agents." Relevant docs for the OpenHands SDK are at

**[41:04](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2464s)** OpenHands.dev/openhands-sdk/. Uh, so this will give OpenHands a little bit of context.

**[41:19](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2479s)** So we're gonna use the, um, we now have this repo to actually, uh, to get a token. Uh, I'm not actually gonna do it here so that it shows my token, but you can go to GitHub settings, uh, your profile,

**[41:35](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2495s)** then developer settings. Personal access tokens. Uh, I like to do classic tokens.

**[41:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2505s)** Uh, create classic token, give it a name, and then, uh, the repo scope is really what you'll need. Uh, that way we can open up pull requests, uh, to solve each of the CVEs involved.

**[42:02](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2522s)** We do have a classic token, not a, not the new fancy ones.

**[42:07](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2527s)** I haven't even gotten the link. You're welcome to do... I guess you could create a new repository.

**[42:15](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2535s)** I haven't gotten used to them either, so [laughs] I'm with you. [laughs]

**[42:20](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2540s)** Stuck in the old ways.

**[42:22](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2542s)** So what permissions do we need to-

**[42:24](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2544s)** Uh, just a repo permission. I'm also just gonna show, if you sign up for, uh, app.allhands.dev.

**[42:39](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2559s)** Um, if you go to the API keys under your profile here,

**[42:46](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2566s)** you can get your OpenHands API key, your LLM key here. I won't show it, but this will allow you to use in our LLM proxy.

**[42:57](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2577s)** Okay.

**[43:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2580s)** What other steps are... All right. Last, I'm gonna start up some agent server here. You'll probably want to copy and paste this out of the presentation.

**[43:17](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2597s)** See. Um, yeah. [clears throat]

**[43:34](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2614s)** Got my repo cloned. Run the agent server container.

**[44:23](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2663s)** Uh, back here, if you do wanna work with the OpenHands CLI.

**[44:29](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2669s)** Um, uv tool install openhands. Gonna give me... [clears throat]

**[45:08](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2708s)** I'm gonna start up the OpenHands CLI. Again, you can use Claude Code, Cursor, whatever else if you want. Uh, you folks need a little more time with the setup? The LLM key, get a token set up?

**[45:23](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2723s)** Sorry, check here. Uh, so I'm gonna start with, uh, this first prompt. Uh, basically what we're going to do is we're going to point our agent, uh, at the OpenHands SDK, uh, point it at the documentation, uh, and just ask it to basically check that our LLM API key is working, that it can actually do an LLM

**[45:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2745s)** execution. This will be like a very basic hello world, so just to kinda get started here. Uh, I'm gonna tell it, uh, I'm using, I'm using the OpenHands, uh, key that I generated at app dot allhands dot dev.

**[45:58](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2758s)** Um, so I'm telling it to use this OpenHands/Claude Sonnet 4 model. Uh, you can replace this with Anthropic if you wanna use just, like a regular Anthropic API key. Uh, you may need to set this model a bit differently depending on if you're using OpenAI, uh, using LiteLLM. [laughs]

**[46:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2774s)** So you can look at the LiteLLM docs to figure out if you, if you have an open API key or an OpenAI key, uh, you can look at the LiteLLM docs to figure out which model by looking for the string.

**[46:24](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2784s)** Uh, but I'm just gonna copy and paste this as is. [sneezes]

**[46:39](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2799s)** Sorry, what's the step for, um, AGENTS.md or the one for OpenHands?

**[46:44](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2804s)** So I would say just create a, uh, a file, either the AGENTS.md if you're working with a, a tools compatible with that, or, um, uh, for OpenHands, we have what's called a micro agent.

**[46:58](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2818s)** Let me get to it. Uh, so OpenHands slash-- .openhands/microagents/repo.md is the description of the repository you're in.

**[47:07](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2827s)** Um, and I just gave it a couple links to the SDK documentation, uh, at the repository for the SDK, so that it has access to, you know, basically the, the API docs there.

**[47:21](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2841s)** This is kind of an optional step. It'll make things a little easier, though.

**[47:29](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2849s)** Docker. [laughs] W agent's doing. All right. It thinks it's got something good. So let's see what's gone on.

**[47:42](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2862s)** Python CVE solver. Need environment variables.

**[48:10](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2890s)** Uh, we're using Thera to set my environment variables here.

**[48:15](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2895s)** Make sure I don't check those in. One more time. [clears throat]

**[48:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2913s)** Got a small error. Looks like the agent didn't quite get the API docs right.

**[48:40](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2920s)** Let's, uh, paste the error back, see what happens.

**[49:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2941s)** Let's try again. Of course, live demos, never, never fail. [clears throat]

**[49:51](https://www.youtube.com/watch?v=rcsliSIy_YU&t=2991s)** Got an auth error. [coughs] Should be working. [clears throat] [coughs]

**[50:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3049s)** Version. uv. [background noise] Let's use Cloud. [laughing] [background conversation] It's just weird. [laughing]

**[51:08](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3068s)** When you, when you do this. Yeah. uv makes it so bigger.

**[51:15](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3075s)** uv tool install openhands. That breaks?

**[51:19](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3079s)** Yeah.

**[51:19](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3079s)** You know what version of uv you're on?

**[51:21](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3081s)** On, uh, oh nine six. Oh dot nine dot six.

**[51:26](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3086s)** What error are you getting?

**[51:27](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3087s)** Nine eleven.

**[51:28](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3088s)** I don't know why.

**[51:29](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3089s)** Go on to Google. It seems very [beep] No executables are provided by package OpenHands. Removing tool. Error failed to install entry points. Oh.

**[51:38](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3098s)** I'm new-ish to the Python world, so I assumed I was doing something silly.

**[51:42](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3102s)** You could try updating to 0.9.11, which is what I'm on, but.

**[51:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3105s)** Okay. Yeah, I'll try.

**[51:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3108s)** I have a question.

**[51:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3109s)** Yeah.

**[51:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3109s)** Um, so I was able to... I see you're running through the CLI. I was able to run this on the, like, AllHand- AllHands dot dev.

**[51:57](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3117s)** Yeah, cool.

**[51:57](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3117s)** And it submitted a PR, created it. Looks good.

**[52:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3120s)** Awesome.

**[52:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3120s)** Why are you doing it through the CLI?

**[52:02](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3122s)** Uh, really just for [clears throat], uh, uh... Normally, I actually prefer to work through the web UI here. Um,

**[52:13](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3133s)** I think, uh, being able to, like, run and show the script is working locally, uh, is, like, a little bit b-better to hand off. I actually like to work through the web UI normally, and then have the agent push, and I pull locally if I really wanna work locally.

**[52:25](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3145s)** Yeah.

**[52:25](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3145s)** But I figured that was just extra, extra steps for presenting purposes. Uh, but yeah, feel free to use the, the web or the tool.

**[52:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3161s)** Looks like I got my bright API key set up here. Just gotta fix the output. [sighs] [background conversation] [clears throat]

**[53:59](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3239s)** Should we get, uh, two hundred from that?

**[54:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3241s)** What's that?

**[54:03](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3243s)** Should we get two hundred for clicks and good setup?

**[54:08](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3248s)** I'm just asking for clarity.

**[54:09](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3249s)** Uh, yeah, you should get something like this. Uh, like, I just got finally, uh, where the LLM says, "Hello, OpenHands."

**[54:21](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3261s)** Uh, just gonna, uh, call this LLM section.

**[54:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3277s)** Anybody manage to get the LLM connection working?

**[54:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3281s)** I think so. I've created the file.

**[54:43](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3283s)** Nice. Uh, just so a quick view of what this looks like. Yeah, I have it in the [background conversation]

**[54:55](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3295s)** Uh, basically you can see we create an LLM. Tell it what model we wanna use. Tell it what the API key we want, we want it to use. Um, and then just send a, a quick message to, to the LLM to make sure it's actually working. [sighs]

**[55:10](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3310s)** Uh, all right. For the sake of time, I'm gonna move towards prompt two. Uh, so here we're going to actually start to do some work with agents. Uh, so we're gonna tell, um, you know, the agent we're working with, uh, we want to use the SDK to create a new agent, uh, that's going to take in a

**[55:28](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3328s)** GitHub repository. Uh, it's going to connect to a remote workspace, uh, running at localhost:eight thousand. Again, that's the, the Docker start command from before. If you haven't already run that, now's a good time to get Docker running.

**[55:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3341s)** Uh, Docker run this agent server. Uh, [clears throat] it's going to, uh, clone our repository into that Docker container. Uh, we're gonna create an agent that's gonna work inside that Docker container, and we're gonna tell that agent to scan this repository for any vulnerabilities.

**[56:44](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3404s)** With, uh, the OpenHands CLI, is there a way to interrupt and get it to stop?

**[56:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3408s)** Uh, I think Control P for pause. Yeah.

**[56:53](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3413s)** And then can I insert my corrections or-

**[56:55](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3415s)** Yeah, then you can type a new message or just type continue.

**[57:02](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3422s)** Thank you.

**[57:08](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3428s)** Yeah.

**[57:13](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3433s)** So I got the CLI to install, but I had to add -ai. [background chatter]

**[57:19](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3439s)** It seems on PyPI that there's a -ai version, but then it says in the docs that it's [stutters] I don't-

**[57:26](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3446s)** Should be... I think the AI one is deprecated, but it is, it is a usable CLI if you wanna use that. I'm gonna surface that one up with our team.

**[57:40](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3460s)** Did you get the -ai one to work? Because as soon as I tried to run it, it crashed.

**[57:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3465s)** Oh. [laughing] [laughing]

**[57:46](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3466s)** Oops. It installed. I was so happy.

**[57:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3469s)** Yeah, yeah. It installed, and then it, it didn't work.

**[57:52](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3472s)** There was a deprecation warning when I go to version, so yeah. Fair enough.

**[57:55](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3475s)** There, there is a... If you wanna download an executable binary on our release page-

**[57:59](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3479s)** Okay.

**[57:59](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3479s)** That might be straightforward, or you can also run it in a Docker [background coughing]

**[58:03](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3483s)** container. Um, if you look at our CLI docs.

**[58:09](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3489s)** Uh, I think there's a uv run as well. [clears throat]

**[58:58](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3538s)** Try uv, uv run.

**[59:03](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3543s)** And... Got the version.

**[59:11](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3551s)** You have the version?

**[59:12](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3552s)** Yeah. Interesting. [sneezes] Think it was in one.

**[59:18](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3558s)** Oh, interesting. All right, so you can try adding a kind of version. That's for OpenHands, not openhands-ai.

**[59:25](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3565s)** The regular OpenHands.

**[59:25](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3565s)** The regular OpenHands.

**[59:27](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3567s)** Okay. Cool. Thank you.

**[59:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3573s)** All right. Supposedly have an agent working here. Let's see. I'm gonna run it with [background coughing] Paris repo. Uh, which should have a few CVEs in it. Uh, let's see if we find any vulnerable.

**[59:46](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3586s)** Uh, by default, OpenHands will, uh... We'll visualize the output here, so we can see the agent working, uh, even with the SDK, very similar to how we saw the, um,

**[1:00:01](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3601s)** uh, CLI working. [background coughing] Uh, you can see it's updating its task list.

**[1:00:07](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3607s)** It's, uh, cloning the repository. It's, uh... It doesn't have Trivy installed, so it's installing Trivy. It's basically doing what we would expect an agent to do, uh, given the task we fed into it.

**[1:00:49](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3649s)** So we're running Trivy now.

**[1:01:00](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3660s)** Perfect.

**[1:01:04](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3664s)** Show a bit about what this, what this generated code looks like. Uh, you can see, so we, we instantiated our LLM in the first step.

**[1:01:14](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3674s)** Now we're actually passing this LLM to an agent. We're also giving it a terminal tool and file editor tool. Uh, we're creating this remote workspace that's connected to our Docker container so that agent can start working in its own environment.

**[1:01:26](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3686s)** Uh, we create what's called a conversation, which is basically one chunk of context that the agent's gonna manage as it goes about its, its work. Uh, we pass it a task with some clear instructions for what it's supposed to do, uh, and then set that, and then send that task to the conversation.

**[1:01:46](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3706s)** Looks like that initial scanner agent is almost done.

**[1:01:57](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3717s)** It looks like that agent ran just fine with these results.

**[1:02:07](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3727s)** In the meantime, I'll keep, uh, keep plugging along here. Now we've got an agent that's, uh, scanning for vulnerabilities.

**[1:02:18](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3738s)** Uh, so the next thing I'm gonna ask this to do is basically we're gonna reach into the agent's environment and get the vulnerability list out from it. Um, the idea is we're going to have it save just the vulnerabilities to a JSON file.

**[1:02:31](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3751s)** Uh, then we can, on that workspace object inside of the Docker container, we can run an execute command in order to get those vulnerabilities back out. Uh, we also have some, some, uh, functions for, like, manipulating files, uh, within the workspace.

**[1:02:44](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3764s)** Uh, then for now, we're just gonna iterate over the vulnerabilities to that JSON file, print it out just so we can see if we were able to reach into this workspace and get some information back out.

**[1:03:03](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3783s)** All

**[1:04:50](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3890s)** right. Supposedly good to go. See what happens.

**[1:04:56](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3896s)** Should run it.

**[1:06:04](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3964s)** Actually got some vulnerability results.

**[1:06:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3993s)** Agent's finished. Let's see if our script can get

**[1:06:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=3997s)** results back. Error parsing JSON.[clears throat] [background noise]

**[1:08:13](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4093s)** One more time. [background noise] What, what is the observation event?

**[1:08:28](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4108s)** So for every [background noise] states, uh, there's a, there's an action and then an observation. So it might be run this command, and then an observation goes back with the output of that command.

**[1:08:38](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4118s)** So it's a hook [background noise].

**[1:08:40](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4120s)** Uh, it's more core than a hook. It's, it's, it's the,

**[1:08:45](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4125s)** uh, basically the entire trajectory the agent takes is made up of events, and then, uh, there's two kinds of events: actions and observations. So OpenHands, whenever we make calls with the LLM, it comes back with an action to take, or basically a tool call, uh, and then the observation's like a tool result. [background noise]

**[1:09:23](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4163s)** If anyone's stuck on anything, I'm happy to come around to you. Feel free to raise a hand. [background noise]

**[1:09:33](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4173s)** What's that? [background noise]

**[1:09:37](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4177s)** Number four.

**[1:09:38](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4178s)** Uh, I just did number three. [background noise] Nice. Yeah. It looks like it's printing the CVE list.

**[1:09:55](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4195s)** Perfect.

**[1:09:55](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4195s)** Yeah, that looks good. Jump ahead. [background noise] So the, the

**[1:10:21](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4221s)** process we're going through here with the five, the five prompts, this is really, uh, to demonstrate what it would feel like to actually, like, build with our SDK, right?

**[1:10:31](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4231s)** Uh, this is not the way that I would-- This is the way I, I would maybe like to work if I was actively working on a problem. You know, I, I could have just given you this, this whole fully packaged Kubernetes pre-built, right?

**[1:10:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4241s)** Yeah.

**[1:10:41](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4241s)** That had all this built. But, uh, is, is that what you're asking? Like, why are we, why are we pasting these prompts in one by one?

**[1:10:48](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4248s)** Eventually, we get a very large script, like-

**[1:10:52](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4252s)** Right.

**[1:10:52](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4252s)** -we should break it into several files or sections or-

**[1:10:56](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4256s)** Sure.

**[1:10:56](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4256s)** -choose. I don't know.

**[1:10:57](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4257s)** Yeah, yeah, yeah. No, I think there's, there's definitely better ways to organize this code than to have one single script. Just, uh, easier for demo purposes.

**[1:11:05](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4265s)** Okay.

**[1:11:05](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4265s)** Yes. I do have a, I do have a demo repo, um, I think it's OpenHands/cve-demo that uses special classes. There's a single, you know, CVE agent subclass that uses the same LLM.

**[1:11:17](https://www.youtube.com/watch?v=rcsliSIy_YU&t=4277s)** It's a little bit more better organized than just this one script. [background noise][background noise]
