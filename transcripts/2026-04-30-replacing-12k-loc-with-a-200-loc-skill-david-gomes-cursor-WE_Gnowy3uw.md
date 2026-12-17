---
title: "Replacing 12K LoC with a 200 LoC Skill — David Gomes, Cursor"
video_id: "WE_Gnowy3uw"
url: "https://www.youtube.com/watch?v=WE_Gnowy3uw"
upload_date: "2026-04-30"
date_precision: "exact"
duration: "19:22"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3360
---

# Replacing 12K LoC with a 200 LoC Skill — David Gomes, Cursor

[Watch on YouTube](https://www.youtube.com/watch?v=WE_Gnowy3uw) · uploaded 2026-04-30 · 19:22 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/WE_Gnowy3uw-replacing-12k-loc-200-loc-skill))

## Transcript

**[00:00](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=0s)** [upbeat music] Hi, everyone.

**[00:15](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=15s)** How you all doing? Thank you for, uh, coming today. Um, I'm going to be talking about how Markdown is basically the new code. Uh, as Teja's already sort of previewed, um, we recently replaced a lot of code in the Cursor application with just Markdown, just a skill.

**[00:35](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=35s)** And in today's talk, I'm going to share a bit of the journey of going from a full-blown feature with a lot of code, a lot of dependencies, a lot of complexity and tests into a much more lightweight, trimmed-down version of the same feature effectively, but just with a single skill.

**[00:57](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=57s)** Um, before I start though, I have to give you guys a little recap of Git worktrees and how they work in Cursor. Now, if you haven't heard of worktrees in Git, they're effectively like, um, separate checkouts, and I'm sorry for the wide screen.

**[01:13](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=73s)** Um, but they're effectively like, like separate checkouts of your repos that allow you to work in parallel. So different agents can be working on the same task at the same-- or on different tasks at the same time without, um, interfering with each other.

**[01:30](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=90s)** If you've never used this feature before in Cursor, the way it works is that you can spin up an agent on an individual worktree, um, and you will see, for example, the same file in two different worktrees, and you can see that they look different because then the agent is doing some work on, on the worktree, but

**[01:48](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=108s)** not on your primary checkout. And any time the agent runs commands or lints or anything it does, will be isolated and scoped to that Git worktree. Um, with this feature, you can also, um, work even in parallel.

**[02:05](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=125s)** At the same time on the screen, you can have, like, these grids of agents working for you. Um, and f- if you say, "Hey, open a PR," the agent will open a pull request from that worktree with the changes that it produced inside that worktree.

**[02:19](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=139s)** And one of the coolest things about this feature is that it allows you to give the same task even to different models at the same time, and then compare what different models do on the same prompt.

**[02:34](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=154s)** So if you haven't heard of this, we call it Best-of-N, and it's effectively a way for you to compete on, on diff-- have, have different models compete on the same task.

**[02:46](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=166s)** And then you can even preview the changes. If it's a front-end, um, project you're working on, uh, you can, um, compare all the different visual implementations and then choose the one you prefer.

**[02:58](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=178s)** Now, if you have never heard about this, all, all-- everything I'm talking about today, um, I will also just say that it all came out in around October of last year or alongside Cursor 2.0.

**[03:10](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=190s)** Um, and when we initially shipped that, it came with a lot of complexity. Um, we had to write all the code for creating worktrees, managing these worktrees, feeding them into the agent as context.

**[03:23](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=203s)** We also had to make sure that the agents were scoped and isolated, and they could not escape the worktree they were working on. Uh, we also have something called setup scripts, which users can configure and run, uh, and, and have Cursor run them anytime an agent starts operating on a given worktree.

**[03:40](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=220s)** We also have the judging. So I didn't show you this before, but, uh, there's a little thumbs up icon on one of the models. That's just a, a judge that we run, um, that tells you which implementation looks the best based on, um, different criterion.

**[03:54](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=234s)** Uh, and then we also had to make some changes to the harness, uh, and introduce some system reminders to help the agents stay on track in these worktrees. And then finally, there's, there's some cleanup complexity as well because people like to spin up hundreds of these worktrees, and then their disk sizes blow up, and we have to

**[04:10](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=250s)** help them by cleaning up the, um, the, the worktrees that stay behind. Now, in our new implementation, the one that I'm gonna be talking about today, we were able to get rid of most of these things.

**[04:24](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=264s)** And in fact, I recently opened a PR, uh, removing this entire feature from Cursor, and it was a massive, like, deletion of, of, of code. Like, I think it was around fifteen thousand lines of code deleted.

**[04:36](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=276s)** The new implementation of the feature is almost as good as the previous one, um, and it is much, much more lightweight in terms of us to maintain it, um, and it even has some benefits compared to the previous implementation that I'll be talking about today.

**[04:53](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=293s)** So how were we able to replace an entire feature with a skill?

**[04:58](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=298s)** We decided that there are two primitives that we could use to effectively allow Cursor users to use worktrees by simply leveraging two primitives. One is agent skills and the other are sub-agents.

**[05:11](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=311s)** So both of these are existing Cursor features. You can learn more about them in our docs. Uh, we have a page for skills, and we have a page for sub-agents.

**[05:20](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=320s)** We realized that if we took these two things together, we could basically re-implement both the Cursor Worktrees feature as well as the Cursor Best-of-N feature with just Markdown. And this is a little video of how it works.

**[05:33](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=333s)** So I can now, as a user, say /worktree, and then I'll give it some task. I'll say, "Fix a typo in the footer of the website." And this agent will run in an isolated worktree and do its work there.

**[05:47](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=347s)** So the way the skill is written is actually really simple. I can show you most of it.

**[05:55](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=355s)** Uh, it doesn't fit on the screen, but it's basically a set of instructions telling the model Um, how to create worktrees and, um, to run the setup scripts that the user might have configured, and then to stay on that checkout, right?

**[06:10](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=370s)** We want to make sure that when the agent is operating on a worktree, it is staying in that checkout. Um, the Best-of-N skill is very similar. It's, um, actually even smaller.

**[06:20](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=380s)** The entire skill fits on the screen here with, with a small, uh, font. Um, and what we're doing here is we're instructing the parent agent to go and create sub-agents for each model, and then spin up a worktree for each...

**[06:34](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=394s)** Uh, so a- have each sub-agent create its own worktree, and work inside that worktree. Um, and then we also tell it to wait for all the sub-agents, and when they're done, please provide some commentary.

**[06:47](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=407s)** Please let the user know, um, what, um, the different implementations by the different sub-agents look like. Maybe you can grade them, maybe you can make some, uh, criticism of them, and maybe you can help the user choose which one is the best.

**[07:04](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=424s)** Um, and, and please give that to the user in some nice table format or something. But again, it's only around 40 lines of code, and it's all Markdown. Like, it's not even code.

**[07:14](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=434s)** And the previous version of this was maybe four thousand lines of code.

**[07:19](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=439s)** Uh, some of the considerations we have to have in this, in this skill is that the skill must be cross-platform compatible. Like, we have Windows-specific instructions, and we have Linux and macOS instructions as well.

**[07:31](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=451s)** We also instruct the parent model to run the setup scripts for each worktree that the user might have configured. And then, and this is the hardest part, we'll spend a bit of time on this on the talk today, we have to instruct the model to stay on that worktree, right?

**[07:43](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=463s)** We have to really say, "Hey, do not ever work outside this and do not ever, um, escape," right? Um,

**[07:54](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=474s)** and we, we do that with some aggressive prompting, effectively. So, the new commands are /worktree and then /best-of-n to do the basic- basically, like, um, the, to start agents in isolated worktrees and to start multiple agents on the same task.

**[08:12](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=492s)** And then we also have /apply-worktree and /delete-worktree to bring over changes from the side worktree into your primary checkout, and /delete-worktree just does, uh, what you would expect.

**[08:24](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=504s)** Uh, a little note is that these are not actually skills in Cursor. They're actually commands, but the way these commands work in Cursor is extremely similar to how skills work in that they're-- the prompts only get loaded into the context if the user chooses to load them.

**[08:41](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=521s)** Um, and the only reason we did it as commands and not as skills is so that the prompts for them can be controlled in our servers, in our backend.

**[08:49](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=529s)** This means I can iterate on these prompts, um, without you having to update your Cursor version. Um, if I do some improvements to these prompts, the next time you use them, you're gonna have-- you're gonna get the latest version of the prompts.

**[09:03](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=543s)** But effectively, they work like skills. Um, this is a demo of the Best-of-N, um, skill or command where I'm giving the same task to Kimi, Grok, Composer, GPT, and Opus.

**[09:17](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=557s)** And w- what you will see is that the parent agent starts by spinning up five sub-agents on the five different models that I specified, and each one is gonna have its own worktree.

**[09:27](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=567s)** Each, each one has its own context. And then Opus takes a little longer, as expected. And then at the end, the parent model, as instructed, will do that comparison ac- a- across all the different sub-agents.

**[09:40](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=580s)** It'll say, um, "These two models did basically the same thing. This one did something that none of the others did." And you can even talk to the parent agent and you can say, "Oh, I like this part that Opus did, and I like this part that GPT did.

**[09:53](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=593s)** Can you, can you mash them together?" And the, the, the parent agent will do that for you.

**[09:58](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=598s)** Um, so let's talk about some of the pros of the new implementation, and then I'll talk about some of the, some of the, the, the cons, some of the things we lost, um, with this refactor.

**[10:09](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=609s)** So the main pro of reimplementing this entire feature as a skill is that I have a lot less code to maintain. [laughs]

**[10:18](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=618s)** Uh, selfishly, um, I'm going to be spending a lot less time maintaining this feature. And this is an a- an advanced feature, right? We're not talking about a feature that is used by ninety percent of Cursor's users.

**[10:28](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=628s)** Far from it. Worktrees are kind of an advanced thing, um, and so only the Cursor power users that love parallelizing and having these grids of agents are using worktrees.

**[10:40](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=640s)** So it's not the kind of feature where we want to be spending a lot of time with maintenance.

**[10:47](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=647s)** Another advantage is that our users can now switch into a worktree halfway through a chat. It was not possible before. Um, we didn't want to pollute the prompt UI too much with all these, like, dropdowns and settings.

**[11:01](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=661s)** And so now that it's just a slash command, it's much easier for, for users to switch to a worktree halfway through a chat. They can start talking about something, and then if they decide they wanna work on the side, they can do that with /worktree.

**[11:13](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=673s)** Another big advantage is that the previous implementation did not work if you were working on multiple repos at the same time. So it's very common to have a multi-repo setup where maybe your front-end and your back-end are separate repos.

**[11:27](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=687s)** In the past, you could not do worktrees in this kind of setup. It was just disabled. With the new /worktree command, everything works fine. The agent will make sure to create a worktree on each repo, and then if you open a PR, it'll open two PRs, one for each repo.

**[11:43](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=703s)** It works quite well. Another advantage of the new skill implementation is that the judging experience at the end of knowing what model did which for Best-of-N is far superior.

**[11:54](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=714s)** The parent now has a lot more context over what each of the sub-agents did, and the user can even ask the agent to stitch together little different piece, pieces and bits from the different implementations, which was not possible before.

**[12:06](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=726s)** In the previous implementation, you had to choose one

**[12:09](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=729s)** Sub-agent or one model and just s-stick with that.

**[12:14](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=734s)** Now let's talk about some of the cons. And if you're curious, um, we have a forums link here where we're actually getting some mixed feedback on the new implementation.

**[12:22](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=742s)** Like, some people were really accustomed to the old way of how the feature used to work. Um, and if you're curious, you can go and see that not everyone is happy with the change, at least for now, but we're, we're tracking.

**[12:34](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=754s)** What are the problems? Number one, it's very hard for the agent to stay on track.

**[12:39](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=759s)** With our previous approach, um, the agent had to stay on track. Like, it-- We didn't let the model ever touch any files outside its worktree. It was physically impossible for it to do so.

**[12:51](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=771s)** Now we're trusting the model, so it's... You could say it's a bit vibes-based because we're basically saying, "Hey, operate on this directory," and, and, and then, like, you know, "Knock on wood, please, please don't forget about this."

**[13:03](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=783s)** And especially over long sessions, it's quite possible that the model will forget where it should be operating. And sometimes these models, especially the worst models, will kind of hallucinate or they'll go a bit haywire, and they'll start doing things they shouldn't.

**[13:17](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=797s)** But we're, we're working on this. Um, another con is that it feels slower because you're, you're seeing the agent create the worktree, and you're seeing that in your chat.

**[13:29](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=809s)** It's not actually slower, but it does feel like the agent is kind of, like, wasting time doing something that should be done for it in advance. Um, we're also looking at some improvements here.

**[13:40](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=820s)** And then finally, this is much harder to find the feature now, right? Like, before, whenever you opened Cursor, you had this dropdown that would show you, "Do you wanna run this task locally, or do you wanna run it in the cloud, or do you wanna run it in a worktree?"

**[13:53](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=833s)** Now that entire dropdown is gone, and so if you want to use worktrees, you have to know the feature exists, so you can actually type /worktree. So the discoverability is a bit worse, but as I mentioned before, this is an advanced power user feature, um, which we're personally okay-- We're, we're, we're okay with being less discoverable in

**[14:13](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=853s)** general. So how can we make the skill better? Um, as I mentioned, the biggest problem right now is that the agent is not really always staying on track. Uh, there's two ways that we're gonna improve this.

**[14:26](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=866s)** One is with evals, and then using those evals to improve the prompts, and then the other one is through RL and training. So at Cursor, we train our own model called Composer.

**[14:36](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=876s)** And for Composer 2, our-- the latest version of this model, we didn't have any RL tasks with these prompts. We di- we didn't have any tasks in all of the many, many thousands of tasks that we, um, used for RL actually operating in this type of environment.

**[14:55](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=895s)** So we're working on adding a bunch of these tasks into our RL pipeline so that by the time we launch Composer 3 or 4 or 5, um, at least our own model will be much better at this.

**[15:08](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=908s)** Obviously, we cannot improve the models that the other companies develop, but we've been sharing feedback with all the other labs and model providers on this kind of thing.

**[15:16](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=916s)** And for evals, uh, I've been working on some evals for this feature, and it was actually my first time... Or not my first time, but one-- I'm, I'm fairly, um, early in my, um, my writing evals, uh, journey, and I was actually very surprised.

**[15:33](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=933s)** If you use something like Braintrust, and shout-out to Braintrust, they've been super helpful, uh, writing these kinds of evals are s- is actually super, super easy. You don't have to know almost anything about evals, and you can just prompt the agent, and it'll do everything for you.

**[15:46](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=946s)** Um, effectively, what I'm doing is I spin up the Cursor CLI. It's headless, so it's great for evals. Um, and then I have two scorers, one that checks to see if the model did any work in its worktree as expected, and then another one which is the reverse of that, which is did the model do any work

**[16:05](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=965s)** in the primary checkout where it shouldn't be doing any work? Uh, and so far, the evals I've got are pretty simple, so I actually haven't been,

**[16:15](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=975s)** um, able to simulate extremely long sessions, which is when the models start performing worse. But even so far, I've already understood that not all models are equally good at this.

**[16:26](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=986s)** So for example, Haiku, which is a smaller, less intelligent model, will very often deviate and start working in the primary checkout. But the other models that I've been testing, such as Composer and Grok, um, are doing much better.

**[16:42](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1002s)** So I still have to improve these evals a lot more to make them more complicated. But the hope is that as soon as I can start to find patterns here, I can actually go and improve the prompts.

**[16:53](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1013s)** And then another thing we can do is have better system reminders to the models, uh, instructing them to stay on track and to not deviate from the worktree that they are supposed to be working in.

**[17:05](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1025s)** Okay. So what's next? Um, the first thing is we're actually going to take a, a small step back here, and we're actually going to have a much more

**[17:16](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1036s)** complete and native worktrees implementation in the new Cursor agent window. If you're, uh-- If you've been following, we recently announced Cursor 3.0. Part of 3.0 is a more agentic interface for coding, where you can still edit code and you can still see code, but the UI and the UX are much more optimized around the agent and the

**[17:37](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1057s)** chat interface. We believe this kind of interface is the right place for a proper worktrees implementation. The kind of person who is more likely to be, uh, doing a bunch of local parallelization is usually the same type of person that is more likely to use this type of UI.

**[17:54](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1074s)** So we're taking a small step back there and building a proper worktrees, uh, implementation that is more native, not so much agentic in the new UI. Also, we're improving the skills, um, as I mentioned, through this continued work on evals and then RL and other training work.

**[18:12](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1092s)** And then finally, we are actually looking into other parallelization primitives that are not Git worktrees. So if you've used Git worktrees, you might know that, uh, they can be a bit slow to create, um, and also to, uh...

**[18:27](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1107s)** they also use up a lot of disk space on your computer. Um, and then finally, uh, they only work in Git repos. So if you're using something other than Git, there's really no local parallelization primitive in Cursor.

**[18:39](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1119s)** Um, in the near future, we hope to, uh, share more about this, but we're looking into some other solutions for local parallelization that don't involve Git and don't involve Git worktrees.

**[18:50](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1130s)** Um, so yeah, stay tuned for that. Um, thank you all for coming to the talk today. Um, I'm sure many of you have questions, and I'm gonna be around all day.

**[18:59](https://www.youtube.com/watch?v=WE_Gnowy3uw&t=1139s)** Uh, feel free to grab me anytime and, uh, um, I'm happy to chat with anyone. Thank you. [applause] [outro jingle]
