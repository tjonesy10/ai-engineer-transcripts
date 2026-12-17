---
title: "Software Development Agents: What Works and What Doesn't - Robert Brennan, OpenHands"
video_id: "o_hhkJtlbSs"
url: "https://www.youtube.com/watch?v=o_hhkJtlbSs"
upload_date: "2025-07-25"
date_precision: "exact"
duration: "16:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3684
---

# Software Development Agents: What Works and What Doesn't - Robert Brennan, OpenHands

[Watch on YouTube](https://www.youtube.com/watch?v=o_hhkJtlbSs) · uploaded 2025-07-25 · 16:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/o_hhkJtlbSs-software-development-agents-what-works-what-doesnt))

## Transcript

**[00:00](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=0s)** [on hold music] Today, I'm gonna talk a little bit about, uh, coding agents and, uh, how to use them effectively, really.

**[00:20](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=20s)** Um, if you're anything like me, you found that, uh, you found a lot of things that work really well and a lot of things that, uh, don't work very well.

**[00:27](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=27s)** Um, so a little bit about me. Uh, my name is Robert Brennan. I've been building, uh, open source development tools for, for over a decade now. Uh, and my team and I, uh, have created, uh, an open source, uh, software development agent called OpenHands, formerly known as OpenDevin.

**[00:45](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=45s)** So to, to state the obvious, in twenty twenty-five, software development is changing. Uh, our jobs are, are very different now than they were two years ago, uh, and they're gonna be very different two years from now.

**[00:56](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=56s)** Uh, and the thing I wanna convince you of is that coding is going away. Uh, we're gonna be spending a lot less time actually writing code. Uh, but that doesn't mean that software engineering is going away.

**[01:05](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=65s)** Uh, we're paid not to, to type on our keyboard, but to actually think critically about the problems that are in front of us. Uh, and so if we do AI-driven development correctly, um, it'll mean we spend less time actually, like, leaning forward and squinting into our IDE and more time kinda sitting back in our chair and thinking,

**[01:22](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=82s)** you know, what does the user actually want here? Uh, what are we actually trying to build? What, what problems are we trying to solve as an organization? Uh, how can we architect this in a way that sets us up for the future?

**[01:32](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=92s)** Uh, the AI is very good at that, at that inner loop of development, the write code, run the code, write code, run the code. It's not very good at those kind of big picture tasks that have to take into account, um, that have to, like, empathize with the end user, uh, take into account business level objectives, uh,

**[01:46](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=106s)** and that's where we come in as, as software engineers.

**[01:52](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=112s)** Uh, so let's talk a little about, uh, what actually a, a coding agent is. Uh, I think this word agent gets thrown around a lot these days. Uh, the meaning has started to, to drift over time, uh, but at the core of it is this, this concept of agency.

**[02:04](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=124s)** Um, it's this idea of, of taking action out in the real world. Um, and these are, these are the main tools of a software engineer's job, right? We have a, a code editor to actually modify our code base, navigate our code base.

**[02:17](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=137s)** Uh, you have a terminal, uh, to help you actually run the code that you're, that you're writing. Uh, and you need a web browser in order to look up documentation and maybe copy and paste some code from Stack Overflow.

**[02:27](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=147s)** So these are kind of the core tools of the job, and these are the tools that we give to our agents to let them do their whole, uh, development loop.

**[02:35](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=155s)** I also wanna contrast, uh, you know, coding agents from some more tactical codegen tools that are out there. Um, you know, we kinda started a couple years ago with things like, uh, GitHub Copilot's auto-complete feature where, you know, it's literally wherever your cursor is pointed in the code base right now, it's just filling out two or three

**[02:51](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=171s)** more lines of code. Um, and then over time, things have gotten more and more agentic, more and more asynchronous, right? Uh, so we got, like, AI-powered IDEs that can maybe take a few steps at a time without, uh, a developer interfering.

**[03:04](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=184s)** And then, uh, now you've got these tools like Devin and OpenHands where you're really giving an agent, you know, one or two sentences describing what you want it to do.

**[03:12](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=192s)** It goes off and works for five, ten, fifteen minutes on its own and then comes back to you with a solution. This is a much more powerful way of working.

**[03:19](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=199s)** You can get a lot done. Uh, you can send off multiple agents at once. Um, you know, you can focus on communicating with your coworkers or goofing off on Reddit while these agents are, are working for you.

**[03:31](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=211s)** Um, and it's, uh, it's just-- it's a, it's a very different way of working, but it's a much more powerful way of working.

**[03:38](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=218s)** Uh, so I wanna talk a little bit about how these agents work under the hood. I feel like, uh, once you understand what's happening under the surface, uh, it really helps you build an intuition for how to use agents effectively.

**[03:50](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=230s)** Uh, and at its core, um, an agent is this loop between a large language model and the, and the external world. So, uh, the large language model kinda serves as the brain, uh, and then we have to repeatedly take actions in the external world, get some kind of feedback from the world, and pass that back into the

**[04:06](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=246s)** LLM. Um, uh, so basically at every, every step of this loop, we're asking the LLM, "What's the next thing you wanna do in order to get one step closer to your goal?"

**[04:15](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=255s)** Uh, it might say, "Okay, I wanna read this file. I wanna make this edit. I wanna run this command. I wanna look at this webpage." Uh, we go out and take that action in the real world, get some kind of output, whether it's the contents of a webpage, uh, or the output of a command, and then stick

**[04:28](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=268s)** that back into the LLM for the next turn of the loop.

**[04:33](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=273s)** Uh, just to talk a little bit about kind of the core tools that are at the agent's disposal. Uh, the first one, again, is a, is a code editor.

**[04:40](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=280s)** Um, you might think this is, this is really simple. It actually turns out to be a fairly, uh, interesting problem. Uh, the naive solution would be to just, like, give the old file to the LLM, uh, and then have it output the entire new file.

**[04:51](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=291s)** That's not a very efficient way to work though. If you've got a thousand line, uh, thousand line of-- thousands of lines of code and you wanna just change one line, uh, you're gonna waste a lot of tokens printing out all the lines that are staying the same.

**[05:03](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=303s)** So most, uh, contemporary, um, agents use, uh, like a, a find and replace type editor or a diff-based editor to allow the LLM to just make tactical edits inside the file.

**[05:15](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=315s)** Uh, a lot of times they'll also provide, uh, like an abs- abstract syntax tree or some kind of way to allow the agent to navigate the code base more effectively.

**[05:25](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=325s)** Uh, next up is the terminal, and again, you would think text in, text out should be pretty simple, but there are a lot of questions that pop up here.

**[05:31](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=331s)** You know, what do you do when there's a long-running command that has no standard out for a long time? Do you kill it? Do you let the LLM wait?

**[05:37](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=337s)** Uh, what happens if you wanna run multiple commands in parallel, run commands in the background? Maybe you wanna start a server and then run curl against that server. Uh, lots of really interesting, uh, problems that crop up, uh, when you have an agent interacting with the terminal.

**[05:51](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=351s)** Uh, and then probably the most complicated tool is the web browser. Again, there's a naive solution here where you just-- uh, the agent just gives you a URL, and you give it a bunch of HTML.

**[06:00](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=360s)** Um-

**[06:00](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=360s)** That's, uh, very expensive because there's a bunch of cruft inside that HTML that the, the LLM doesn't really need to see. Uh, we've had a lot of luck passing it, uh, accessibility trees or converting to Markdown and passing that to the LLM, um, or allowing the LLM to maybe scroll through the webpage if there's a ton of

**[06:15](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=375s)** content there. Um, and then also if you start to add interaction, things get even more complicated. Uh, you can let the LLM, uh, write JavaScript against the page, uh, or we've actually had a lot of luck basically giving it a screenshot of the page with labeled nodes, and it can say what it wants to click on.

**[06:31](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=391s)** Uh, this is an area of active research. Uh, we just had a contribution about a month ago that doubled our accuracy on web browsing. Uh, I would say this is, uh, this is definitely a space to watch.

**[06:43](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=403s)** Uh, and then I also wanna talk about, about sandboxing. Uh, this is a really important thing for agents because if they're gonna run autonomously for several minutes on their own without you watching everything they're doing, you wanna make sure that they're not doing anything dangerous.

**[06:56](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=416s)** Uh, and so all of our agents run inside of a Docker container by default. Um, they're, they're totally separated out from your workstation, so there's no chance of it running rm -rf on your home directory.

**[07:07](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=427s)** Um, increasingly though, we're giving agents access to third-party APIs, right? So you might give it, uh, access to a GitHub token or access to your AWS account. Super, super important to make sure that those credentials are tightly scoped and that you're following, uh, the principle of least privilege as you're granting agents access to do these things.

**[07:27](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=447s)** All right, I wanna move into some best practices.

**[07:31](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=451s)** Uh, my, my biggest advice for folks who are just getting started is to start small. Um, the best tasks are things that can be completed pretty quickly, you know, a single commit, uh, where there's a clear definition of done.

**[07:42](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=462s)** You know, you want the agent to be able to verify, okay, the tests are passing. I must have done it correctly. Um, or, you know, the merge conflicts have been solved, et cetera.

**[07:51](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=471s)** Um, and tasks that are easy for you as an engineer to verify, uh, were done completely and, and correctly. Um, I like to tell people to start with small chores.

**[07:59](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=479s)** Uh, very frequently you might have a pull request where there's, you know, one test that's failing or there's some lint errors or there's merge conflicts, uh, bits of toil that you don't really like doing as a developer.

**[08:08](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=488s)** Those are great tasks to just shove off to the AI. They tend to be, tend to be very rote. Uh, the AI does, does them very well. Um, but as your intuition grows here, as you get used to working with an agent, you'll find that you can give it bigger and bigger tasks.

**[08:20](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=500s)** Uh, you'll, you'll understand how to communicate with the agent effectively. Um, and I would say for, for me, for my co-founders, and for our, for our biggest power users, uh, for me, like 90% of my code now goes through the agent, and it's only maybe 10% of the time that I have to drop back into my IDE

**[08:35](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=515s)** and kinda get my hands dirty in the code base again.

**[08:40](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=520s)** Uh, being very clear with the agent about what you want is super important. Uh, I specifically like to say, you know, you need to tell it not just what you want, but you t- need to tell it how you want it to do it.

**[08:48](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=528s)** You know, mention specific frameworks that you want it to use. Uh, if you want it to do like a test-driven development strategy, tell it that. Uh, mention any specific files or function names that it can, that it can go for.

**[08:59](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=539s)** Um, this not only, uh, helps it be more accurate and, uh, you know, more clear as to what exactly you want the output to be, um, it also makes it go faster, right?

**[09:08](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=548s)** It doesn't have to spend as long exploring the code base if you tell it, "I want you to edit this exact file."

**[09:14](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=554s)** Um, this can save you, uh, a bunch of time and energy, and it can save, uh, a lot of, a lot of tokens, a lot of actual like inference costs.

**[09:22](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=562s)** Uh, I also like to remind folks that in an AI-driven development world, code is cheap. Um, you can throw code away. You can, you can experiment and prototype. Uh, I love if I, if I have an idea like on my walk to work, I'll just like, uh, you know, tell OpenHands with my voice like, "Do X, Y,

**[09:38](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=578s)** and Z," and then when I get to work I'll, I'll have a PR waiting for me. 50% of the time I'll just throw it away. It didn't really work.

**[09:44](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=584s)** 50% of the time it looks great and I just merge it and it's, and it's awesome. Um, it's, uh, it's really fun to be able to just rapidly prototype using AI-driven development.

**[09:53](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=593s)** Um, and I would also say, you know, if you, if you try to, try to work with the agent on a particular task and it gets it wrong, maybe it's close and you can just keep iterating within the same conversation and it's already built up some context.

**[10:05](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=605s)** If it's way off though, just throw away that work. Start fresh with a new prompt based on, uh, what you learned from the last one. Um, it's really, really, uh, I think, uh, it's a new, new sort of muscle memory you have to develop to just throw things away.

**[10:18](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=618s)** Sometimes it's, uh, hard to throw away tens of lines, tens of thousands of lines of code that, uh, have been generated 'cause you're used to that being a very expensive, uh, bunch of code.

**[10:28](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=628s)** Uh, these days it's, it's very easy to kind of just start from scratch again.

**[10:34](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=634s)** This is probably the most important bit of advice, uh, I can give folks. Uh, you need to review the code that the AI writes. Uh, I've seen more than one organization run into trouble, uh, thinking that they could just vibe code their way to a production application, uh, and just, you know, automatically merging everything that came out

**[10:49](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=649s)** of the AI. Um, but, uh, if you just, you know, don't review anything, you'll find that your code base just grows and grows with this tech debt. You'll find duplicate code everywhere.

**[11:00](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=660s)** Uh, things get out of hand very quickly. Uh, so make sure you're reviewing the code that it outputs and make sure you're pulling the code and running it on your workstation or running it inside of an ephemeral environment, uh, just to make sure that, you know, the agent has actually solved the problem that you asked it to

**[11:12](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=672s)** solve. Uh, and I like to say, you know, trust but verify. You know, as you work with agents over time, you'll build an intuition for, for what they do well and what they don't do well, and you can generally trust them to, to, um, you know, operate the same way today that they did yesterday.

**[11:28](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=688s)** Um, but you really, you really do need a human in the loop. Um, you know, one of our big learnings, uh, with OpenHands, in the early days if you opened up a pull, pull request with OpenHands, uh, the, that pull request would show up as owned by OpenHands.

**[11:42](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=702s)** It would be the little hands logo, uh, next to the pull request, uh, and that caused two problems. One, it meant that the human who had triggered that pull request could then approve it and basically bypass our whole code review system.

**[11:53](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=713s)** You didn't need a second human in the loop to, uh, before merging. Uh, and two, oftentimes those pull requests would just languish. Uh, nobody would really take ownership for them.

**[12:02](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=722s)** Uh, if there was, like, a failing unit test, nobody was, like, jumping in to make sure the test passed. Um, and those, they would just kind of, like, sit there and not get merged.

**[12:10](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=730s)** Or if they did get merged and something went wrong, the code didn't actually work, we didn't really know who to go to and be like, you know, "Who caused this?"

**[12:16](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=736s)** There was nobody we could hold accountable for that breakage. Um, and so now if you open up a pull request with OpenHands, your face is on that pull request, you're responsible for getting it merged, you're responsible for any breakage it might cause down the line.

**[12:30](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=750s)** Well, and then, uh, I do wanna just close just by going through a handful of use cases. Uh, this is always kind of a tricky topic because agents are great generalists.

**[12:37](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=757s)** They can, they can hypothetically do anything as l- as long as you kind of, like, break things down into bite-sized steps that they can take on. Um, but in that, in that, um, in the spirit of starting small, I think there are a bunch of use cases that are, like, really great day one use cases for agents.

**[12:53](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=773s)** My favorite is resolving merge conflicts. This is, like, the biggest chore as a part of my job. Uh, OpenHands itself is a very fast-moving code base. Uh, I can say there's probably no PR that I make that, uh, I get away with zero merge conflicts.

**[13:06](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=786s)** Um, and I love just being able to jump in and say, "@OpenHands, fix the merge conflicts on this PR." Uh, it comes in and, you know, it's such a rote task, it's usually very obvious, you know, what changed before, what changed in this PR, what's the intention behind those changes, and OpenHands knocks this out, you know,

**[13:20](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=800s)** 99% of the time. Uh, addressing PR feedback is also a favorite. Uh, this one's great because somebody else has already taken the time to clearly articulate what they want changed, and all you have to do is say, "@OpenHands, do what that guy said."

**[13:34](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=814s)** Uh, and again, uh, like you can see in this example, uh, OpenHands did exactly what this person wanted. I don't know React super well, and, uh, our front-end engineer was like, "Do X, Y, and Z," and he mentioned a whole bunch of buzzwords that I don't, I don't know.

**[13:47](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=827s)** OpenHands knew all of it, and, uh, was able to address his feedback exactly how he wanted.

**[13:53](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=833s)** Uh, fixing quick little bugs. Um, you know, you can see in this example we had, uh, an input, uh, that, you know, was a text input, should've been a number input.

**[14:00](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=840s)** Uh, if I wasn't lazy, I could've, like, dug through my code base, found the right file. Um, but it was really easy for me to just, like, quickly-- I think I did this one from directly inside of Slack.

**[14:09](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=849s)** Uh, just @OpenHands, fix this thing we were just talking about. Uh, and, uh, it's just, you know, really, I don't even have to, like, fire up my IDE.

**[14:18](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=858s)** Um, it's just, it's a really, really fun way to work.

**[14:22](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=862s)** Uh, infrastructure changes I really like. Uh, usually these involve looking up some, like, really esoteric syntax inside of, like, the Terraform docs or something like that. Um, OpenHands and, you know, the underlying LLMs tend to just, like, know, uh, the right Terraform syntax, and if not, they can, they can look up the documentation using the browser.

**[14:39](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=879s)** Um, so this stuff is, uh, is really great. Sometimes we'll just get, like, an out of memory exception in Slack and immediately say, "Okay, OpenHands, increase the memory."

**[14:48](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=888s)** Uh, database migrations are another great one. Uh, this is one where I find, uh, I often leave best practices behind. I won't put indexes on the right things. I won't set up foreign keys the right way.

**[14:58](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=898s)** Uh, the LLM tends to be really great about following all best practices around database migrations. So again, it's kind of like a rote task for developers. It's not very fun.

**[15:07](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=907s)** Um, uh, the LLM's great at it. Uh, fixing failing tests, uh, like, on a PR. Uh, if you've already got the code 90% of the way there, there's just a unit test failing because there was a breaking API change, very easy to call in an agent to just clean up the, the failing tests.

**[15:23](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=923s)** Uh, expanding test coverage is another one I love because, uh, it's a very, um, safe task, right? As long as the tests are passing, it's, uh, generally safe to just merge that.

**[15:33](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=933s)** So if you notice a spot in your code base where you're like, "Hey, we have really low coverage here," just ask, uh, ask your agent to, uh, expand your test coverage in that area of the code base.

**[15:42](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=942s)** Uh, it's a great quick win, uh, to make your code base a little bit safer.

**[15:47](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=947s)** Then everybody's favorite, building apps from scratch. Um, you know, I would say if you're shipping production code, again, don't just, like, vibe code your way to a production application.

**[15:56](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=956s)** Uh, but we're finding increasingly internally at our company, a lot of times there's, like, in a little internal app we wanna build. Uh, like, for instance, we built a way to, uh, debug OpenHands trajectories, debug OpenHands sessions.

**[16:08](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=968s)** Um, uh, we built, like, a whole web application that since it's just an internal application, we can vibe code it a little bit. We don't really need to review every line of code.

**[16:15](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=975s)** It's not really facing end users. Uh, this has been a really, really fun thing for our business to just be able to churn out these really quick applications, uh, just to serve our own internal needs.

**[16:25](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=985s)** Um, so yeah. Uh, greenfield is a great, great use case for agents. Um, that's all I've got. Uh, would love to have you all join the, the OpenHands community.

**[16:33](https://www.youtube.com/watch?v=o_hhkJtlbSs&t=993s)** You can find us on GitHub, allhandsai/openhands. Um, join us on Slack, Discord. Uh, we'd love to build with you. [upbeat music]
