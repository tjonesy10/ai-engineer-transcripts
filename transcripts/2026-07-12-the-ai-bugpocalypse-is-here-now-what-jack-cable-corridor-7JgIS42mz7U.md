---
title: "The AI bugpocalypse is here. Now what? - Jack Cable, Corridor"
video_id: "7JgIS42mz7U"
url: "https://www.youtube.com/watch?v=7JgIS42mz7U"
upload_date: "2026-07-12"
date_precision: "exact"
duration: "19:44"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3282
---

# The AI bugpocalypse is here. Now what? - Jack Cable, Corridor

[Watch on YouTube](https://www.youtube.com/watch?v=7JgIS42mz7U) · uploaded 2026-07-12 · 19:44 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/7JgIS42mz7U-ai-bugpocalypse-is-here-now-what))

## Transcript

**[00:01](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1s)** Hey there. I'm Jack Cable, and today I'm going to be talking about the effects of the AI bugpocalypse. As you may have seen, frontier models are getting better than ever before at discovering and exploiting vulnerabilities in our software, right?

**[00:14](https://www.youtube.com/watch?v=7JgIS42mz7U&t=14s)** This is leading to what many are calling a bugpocalypse, where we're finding more and more vulnerabilities, particularly in the open source libraries that power, um, all of the software we rely upon.

**[00:27](https://www.youtube.com/watch?v=7JgIS42mz7U&t=27s)** Right, so today I want to break down what exactly is happening and how defenders can get ahead of the exploitation that is occurring. As far as my background, right now I'm the co-founder and CEO at Corridor, a company I started about 18 months ago focused on securing AI coding.

**[00:45](https://www.youtube.com/watch?v=7JgIS42mz7U&t=45s)** Before this, I served as a senior technical advisor in government at CISA, the Cybersecurity and Infrastructure Security Agency, where I worked with top software companies to help them build their products to be more secure by design.

**[00:59](https://www.youtube.com/watch?v=7JgIS42mz7U&t=59s)** I'm also an ethical hacker. I got into the top hundred rank of hackers on HackerOne when I was in high school and studied computer science at Stanford. So I've seen firsthand how these simple, you know, repeat classes of vulnerabilities can be introduced and exploited, and have been, um, a close participant, right, in many of the, the most

**[01:19](https://www.youtube.com/watch?v=7JgIS42mz7U&t=79s)** recent, um, advancements and seeing just what this means, uh, for both our adversaries as well as defenders.

**[01:28](https://www.youtube.com/watch?v=7JgIS42mz7U&t=88s)** Just to set the stage, right, as everyone here knows, I imagine, AI coding tools are scaling faster than any software category in history. We've seen Cursor, Claude Code, um, grow exponentially, and with that, right, also comes these improvements in how frontier models can find and exploit vulnerabilities.

**[01:48](https://www.youtube.com/watch?v=7JgIS42mz7U&t=108s)** Um, so we're seeing, right, both ends of the equation shifting. On one hand, um, models can do a better job finding vulnerabilities. On the other hand, our attack surfaces are growing immensely, right, as AI becomes the default code writer.

**[02:03](https://www.youtube.com/watch?v=7JgIS42mz7U&t=123s)** Um, so what I want to explore in this talk, right, is how do we balance that? How do we make sure that we're not going to have immensely more vulnerabilities than we've ever had before, right?

**[02:12](https://www.youtube.com/watch?v=7JgIS42mz7U&t=132s)** And just to, to give some sense, here I'll, uh, move myself here, of, um, some of the statistics, right? Um, pulled some from last year where about eighty-four percent of developers were using AI coding tools, thirty to forty percent of companies encouraging use of AI coding assistance.

**[02:29](https://www.youtube.com/watch?v=7JgIS42mz7U&t=149s)** That was from Stack Overflow, right? I don't-- I haven't seen the latest numbers this year, but what I would expect once those come out, right, is that is the vast, vast majority of developers and companies who are using coding agents, right?

**[02:42](https://www.youtube.com/watch?v=7JgIS42mz7U&t=162s)** And part of this is the increasing level of autonomy by which these coding agents are being used. It's no longer, you know, autocomplete to opt-ins, not even a developer synchronously within Cursor.

**[02:54](https://www.youtube.com/watch?v=7JgIS42mz7U&t=174s)** Um, right, when we do our own development right now, it's, um, spinning up agents from within Slack or wherever folks are working and having many agents run at once in the background.

**[03:06](https://www.youtube.com/watch?v=7JgIS42mz7U&t=186s)** Um, so this is a tremendous shift in how software is being built, um, and at the same time, right, like I mentioned, the frontier models are getting significantly better.

**[03:15](https://www.youtube.com/watch?v=7JgIS42mz7U&t=195s)** Um, and you can look at it from, you know, pretty much any part of the cyber attack chain, ranging from finding vulnerabilities where models can, you know, now do, do, you know, significantly better than even I could, and, you know, I've, I've reported hundreds of vulnerabilities to various companies.

**[03:32](https://www.youtube.com/watch?v=7JgIS42mz7U&t=212s)** Um, so everything from finding vulnerabilities to exploiting them. Uh, this is a chart here that comes from Anthropic, right, showing Mythos compared to a number of, um, other models that they and others have put out.

**[03:46](https://www.youtube.com/watch?v=7JgIS42mz7U&t=226s)** Um, and we can see that we're, we're seeing quite rapid advancements in models' capabilities, right, and, and particularly to execute, um, more kind of autonomous attack chains. So as we think about adversaries who are using these models, right, they're not just gonna be discovering vulnerabilities, but they're gonna be automating every part of the attack process.

**[04:09](https://www.youtube.com/watch?v=7JgIS42mz7U&t=249s)** So it's our job, right, as defenders to understand, okay, what are the points where we can make software systems more resilient to all of these attacks? Right, and to me, this brings back a lot of the work that I was doing in government around the, the Secure by Design initiative, right?

**[04:26](https://www.youtube.com/watch?v=7JgIS42mz7U&t=266s)** Um, and so, so the overall question, right, that I'm worried about is how can we make sure that frontier AI models aren't introducing exponentially more vulnerabilities over time, right?

**[04:37](https://www.youtube.com/watch?v=7JgIS42mz7U&t=277s)** Um, even pre-AI, we've had this, you know, uh, heavy increase in common, relatively simple classes of vulnerabilities that are being exploited by adversaries. AI is making this significantly easier, right?

**[04:52](https://www.youtube.com/watch?v=7JgIS42mz7U&t=292s)** So I think the only way that we're going to, to win as defenders is if we use the, the same techniques, right, to harden our systems. Um, and I would say that there is good news here, right?

**[05:02](https://www.youtube.com/watch?v=7JgIS42mz7U&t=302s)** That a lot of the vulnerabilities, pretty much all of the vulnerabilities that even frontier AI models are finding aren't anything new. Yes, it's new that a given vulnerability was found in a, you know, specific file with- within a piece of software, but that vulnerability class, um, isn't necessarily novel.

**[05:21](https://www.youtube.com/watch?v=7JgIS42mz7U&t=321s)** Um, and, and we can actually use that to our advantage, and I'll, I'll get into that. Um, right, so, so overall, uh, the, the thesis here is that, um, right, we are seeing both attackers get more tools in their toolkit.

**[05:35](https://www.youtube.com/watch?v=7JgIS42mz7U&t=335s)** At the same time, the way in which software is being built is fundamentally changing. Um, so, so really the question then becomes how can we apply AI to shore up, uh, these software systems?

**[05:48](https://www.youtube.com/watch?v=7JgIS42mz7U&t=348s)** Um, right, and I want to, to take a Quick detour, um, to some of the Secure by Design work that, that I, I kicked off with, with others in government.

**[05:57](https://www.youtube.com/watch?v=7JgIS42mz7U&t=357s)** Um, right, this is a paper that we put out in March of 2023, so just as, you know, LLMs were starting to become more readily available, but, um, right, their application in coding at that time wasn't m- much more than, you know, auto-complete.

**[06:13](https://www.youtube.com/watch?v=7JgIS42mz7U&t=373s)** And while that's useful, it wasn't necessarily the step change that we have now. Um, and what we focused on kind of laying out with this vision, right, was this idea that it, it isn't really rocket science when it comes to preventing vulnerabilities in software, right?

**[06:29](https://www.youtube.com/watch?v=7JgIS42mz7U&t=389s)** While it's true that it's hard to build a perfectly secure system, we do know how to build systems that are fundamentally more resilient to common classes of vulnerabilities. Um, and, and just to, you know, make this concrete, um, this is a set of vulnerability classes coming from MITRE.

**[06:48](https://www.youtube.com/watch?v=7JgIS42mz7U&t=408s)** It's the, uh, top classes that are, um, exploited in CISA's Known Exploited Vulnerabilities Catalog, right? And if you go down this list, you'll-- you might notice, right, that pretty much all of these are basic types of vulnerabilities that not only have we known about for decades, but we've known how to prevent at scale for decades, right?

**[07:10](https://www.youtube.com/watch?v=7JgIS42mz7U&t=430s)** Uh, take buffer overflows, right, number two on that list. Um, and by the way, these are the same vulnerabilities that models like Mythos are finding in software. Um, and buffer overflows were first documented, um, about, um, I believe 30-plus years ago, right?

**[07:27](https://www.youtube.com/watch?v=7JgIS42mz7U&t=447s)** Um, s-so we've had, uh, documented instances of how to find and exploit these vulnerabilities, and we also now have languages that are memory-safe, right? Languages like Rust, Go, pretty much any language, um, that, that's not C or C++, um, is built in a way such that it's impossible to introduce memory safety vulnerabilities, right?

**[07:50](https://www.youtube.com/watch?v=7JgIS42mz7U&t=470s)** They have guarantees, uh, that prevent those from being introduced. Um, so we have techniques by which we can pre-prevent them, and yet they continue getting introduced over and over again, right?

**[08:02](https://www.youtube.com/watch?v=7JgIS42mz7U&t=482s)** Um, so, so let's look at memory safety, for instance. There's, you know, the statistics range, but approximately 60 to 70% of vulnerabilities in products written in memory-unsafe languages, um, can be completely prevented using memory-safe languages, right?

**[08:20](https://www.youtube.com/watch?v=7JgIS42mz7U&t=500s)** Um, and, and this is, um, you know, based on CVE data out there. And not only that, right, we've seen a lot of companies, Google, Microsoft, Amazon, um, even, you know, open source software, um, the Linux kernel is being re-rewritten in parts in Rust.

**[08:36](https://www.youtube.com/watch?v=7JgIS42mz7U&t=516s)** Uh, we've seen real evidence that by shifting to memory-safe languages, you can reduce overall vulnerabilities, right? Um, on the right here is a chart from Google showing the rate of memory safety vulnerabilities over time in the Android operating system.

**[08:52](https://www.youtube.com/watch?v=7JgIS42mz7U&t=532s)** And what's interesting, right, is that this isn't even, you know, they're, they're not even necessarily rewriting code in a memory-safe language. They're just writing new code in a memory-safe language.

**[09:02](https://www.youtube.com/watch?v=7JgIS42mz7U&t=542s)** And even then, right, the, uh, percent of memory safety vulnerabilities has dropped quite dramatically from, um, you know, about 75% in 2019 to maybe 30% in 2022. Um, so to me, that's personally quite exciting, right?

**[09:17](https://www.youtube.com/watch?v=7JgIS42mz7U&t=557s)** Because it means that it's not a given that we're going to continue having these basic vulnerabilities over and over again, right? And, and part of the, you know, high level policy conversation, I think, as a result, has to be not just how can we deploy these frontier models to find one-off vulnerabilities in software.

**[09:35](https://www.youtube.com/watch?v=7JgIS42mz7U&t=575s)** That is something that we should be doing. But at the same time, right, I don't want to miss out on opportunities to make our software fundamentally more secure, right?

**[09:43](https://www.youtube.com/watch?v=7JgIS42mz7U&t=583s)** We could pour millions of dollars into, um, essentially playing whack-a-mole with vulnerabilities and patching them one off in some of the, the open source libraries that we all rely on, or we could do a one-time rewrite, for instance, to move some of these critical libraries, um, into, um, a language like Rust, right?

**[10:03](https://www.youtube.com/watch?v=7JgIS42mz7U&t=603s)** And then that will pay dividends for years to come. Um, s-so this is really at the core of how I'm thinking about this, right, is what are some of the fundamental changes that companies, that open source developers can be making that can reduce exploitation both by models today, right, and models to come.

**[10:22](https://www.youtube.com/watch?v=7JgIS42mz7U&t=622s)** 'Cause the advantage, right, of doing a rewrite, for instance, is that if you have some of these fundamental guarantees, then even if the models get smarter, right, Rust has programmatic, uh, guarantees such that we know that memory safety vulnerabilities in most circumstances won't be possible, uh, to be introduced or discovered.

**[10:42](https://www.youtube.com/watch?v=7JgIS42mz7U&t=642s)** Um, right, and all this comes, um, in the context too of the fact that AI is increasingly capable at, of course, both writing code and then introducing vulnerabilities. Uh, you might have seen a couple months ago one example where Opus 4.6, right, by all accounts a very smart model, introduced a vulnerability in a smart contract that led

**[11:03](https://www.youtube.com/watch?v=7JgIS42mz7U&t=663s)** to a couple million dollars being stolen, right? Um, so, so while the models are very smart and capable, oftentimes security is very contextual, and the model just might not have the context in order to know that it's introducing a vulnerability, right?

**[11:19](https://www.youtube.com/watch?v=7JgIS42mz7U&t=679s)** And this is reflected in, um, academic benchmarks. Uh, one, uh, for instance here, BaxBench, um, you can find that at baxbench.com by researchers at ETH Zurich, um, UC Berkeley, uh, finds that even the best models introduce vulnerabilities about 20 to 40% of the time when writing code, right?

**[11:40](https://www.youtube.com/watch?v=7JgIS42mz7U&t=700s)** Um, and this shouldn't necessarily come as a surprise. Um, for one, right, models are trained on all of the world's existing code, and humans haven't been great at not introducing vulnerabilities in code in the past.

**[11:51](https://www.youtube.com/watch?v=7JgIS42mz7U&t=711s)** But two, right, increasingly, and this kind of lines up with some of what we're seeing among our customers, is that the vulnerabilities being introduced are often less so the basic one-liner vulnerabilities and more so contextual issues, right?

**[12:06](https://www.youtube.com/watch?v=7JgIS42mz7U&t=726s)** Things like authorization bugs that require an in-depth understanding of a company's business logic. Um, and that's something, right, even if the model is very smart, it's not being trained on your company's proprietary information or how your own, um, kind of, you know, threat model works.

**[12:24](https://www.youtube.com/watch?v=7JgIS42mz7U&t=744s)** Um, and, and that is why, you know, I believe we're still seeing quite a high rate of vulnerability introduction, um, even by, um, you know, by, by all accounts, very intelligent models.

**[12:37](https://www.youtube.com/watch?v=7JgIS42mz7U&t=757s)** Um, so, so let's now think about, okay, given that the vast majority of software development is d- being done with AI, how can we make sure that AI is capable of writing Secure by Design software, right?

**[12:48](https://www.youtube.com/watch?v=7JgIS42mz7U&t=768s)** And part of this is a shift we're seeing in the level of autonomy, um, that AI is, um, now given when it comes to software development tasks, right? We're kind of moving up this ladder that started with autocomplete to, you know, agents within Cursor, Claude Code that can synchronously produce code.

**[13:08](https://www.youtube.com/watch?v=7JgIS42mz7U&t=788s)** To now increasingly these autonomous agents that can work for an hour, hours at a time and produce quite large code changes. Of course, the next step then becomes agents that are reviewing code.

**[13:20](https://www.youtube.com/watch?v=7JgIS42mz7U&t=800s)** Um, and, and we, we at Corridor believe that, you know, within the next six to 12 months, the majority of code that is being shipped will be reviewed, uh, not by human, but by AI.

**[13:31](https://www.youtube.com/watch?v=7JgIS42mz7U&t=811s)** Um, I think that's just a kind of natural consequence of the rate at which companies need to move, given that code review is n- is now the bottleneck, and I don't think we're gonna accept that for very long.

**[13:44](https://www.youtube.com/watch?v=7JgIS42mz7U&t=824s)** Um, so really, right, our perspective at Corridor is around preventing vulnerabilities before the pull request, um, as well as giving visibility into how AI coding tools are being used.

**[13:54](https://www.youtube.com/watch?v=7JgIS42mz7U&t=834s)** Um, and I think that's really essential, right? Is that security cannot be the blocker when it comes to companies accelerating their development, right? Um, acceleration is always going to win out.

**[14:07](https://www.youtube.com/watch?v=7JgIS42mz7U&t=847s)** Um, so when we talk to security teams, the conversation is less around should you allow your, you know, development teams access to coding agents? The answer is obviously yes, right?

**[14:18](https://www.youtube.com/watch?v=7JgIS42mz7U&t=858s)** It's more around how can you do that with guardrails in place, right? Because what we're seeing is that without guardrails, yes, the coding agents can introduce vulnerabilities, um, and in order to get to a point where, you know, development can be more autonomous, that code can start to be reviewed, um, by AI and merged in without as

**[14:39](https://www.youtube.com/watch?v=7JgIS42mz7U&t=879s)** much human oversight, we really need to have tooling in place that allows, um, security teams to have that assurance, um, and to, to give the blessing to their, their engineering team to accelerate.

**[14:52](https://www.youtube.com/watch?v=7JgIS42mz7U&t=892s)** Um, I, I, I want to close with some of the policy perspective, right? And, um, this is in part tied to the recent export controls on Mythos and Fable models, right?

**[15:06](https://www.youtube.com/watch?v=7JgIS42mz7U&t=906s)** I was part of a letter, uh, led by my colleague Alex Stamos, um, where we urged the White House to lift the export controls on these models. And the perspective there is that the benefit to defenders far outweighs the risk, right?

**[15:25](https://www.youtube.com/watch?v=7JgIS42mz7U&t=925s)** These are very powerful, and let's face it, right, dual use models that can bo- both be used to secure systems and also, um, to exploit them. Uh, to Anthropic's credit, they have done a lot of work with the Fable release, right, to have some safeguards in place such that, um, they're more skewed towards defenders than, than adversaries.

**[15:47](https://www.youtube.com/watch?v=7JgIS42mz7U&t=947s)** Um, but this is also coming in the face of, right, increasingly powerful open weight models. Um, you've probably seen, you know, documented, um, distillation attacks, um, where open weight model providers can train on the output of, um, closed weight models, and that, um, as a result, is quickly shrinking the, you know, timeline between when a frontier closed

**[16:11](https://www.youtube.com/watch?v=7JgIS42mz7U&t=971s)** weight model comes out and when open weight models catch up to that. Um, so whether we like it or not, right, adversaries already have access to incredibly powerful models.

**[16:22](https://www.youtube.com/watch?v=7JgIS42mz7U&t=982s)** Um, they're already using them today to exploit systems, right? So to me, it becomes more a question of how can we rapidly, um, get the kind of capabilities in the hands of defenders, and I think that requires having these models be more widely available.

**[16:40](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1000s)** Um, one cool thing I had the opportunity of doing a couple weeks ago was testifying to, uh, the US Congress, um, on the, you know, risks of both, uh, frontier models as well as AI coding.

**[16:54](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1014s)** Um, my recommendations had a couple elements, right? One was to prevent vulnerabilities in new code going forward. I think this is something that both every company as well as the US government should be focusing on and making sure that as development accelerates, right, security isn't being left behind there.

**[17:10](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1030s)** Um, second is to harden the open source foundation. Um, this is incredibly important, right, especially since open source software is gonna be the kind of proving ground for a lot of adversaries, right, who want to test out these models and exploit vulnerabilities they find due to, right, the exact nature that's open source.

**[17:29](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1049s)** So, so you can just go and run a very smart model on them and in all likelihood find many novel vulnerabilities. Um, so, so I think both the US government but then private companies as well have a responsibility to help shore this up.

**[17:43](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1063s)** And like I mentioned, right, it's not just about one-off, um, you know, vulnerability discoveries or patches. It really has to be more systemic and start to get into, um, rewrites that can fundamentally reduce the risk of vulnerabilities that can be found, whether by models today or in the future.

**[18:02](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1082s)** Um, and then the last area of my recommendations were to foster an ecosystem of American-made open weight models, right? I think in order for us to stay competitive here, it can't just be closed weight models alone, right?

**[18:18](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1098s)** Um, there's a number of reasons here. You know, one of those is that for many companies, while there's a place for o- for closed weight models, you also might want to do things like fine-tuning models, um, and that is only possible with an open weight model.

**[18:33](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1113s)** Um, so, so I think it is really essential, right, that, um, we have frontier open weight models coming out of the United States. We haven't seen as much of that to date, um, but I think that's a critical element of American competitiveness when it comes to AI.

**[18:50](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1130s)** Um, so, so that-- those were my overall recommendations, right? And of course, all of this is in the context of these increasingly powerful models. The hearing was, I believe, a few days before, you know, um, Mythos and Fable came out, um, and then of course, all of the, um, export control, um, actions that were taken.

**[19:10](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1150s)** Um, so this is an incredibly rapidly evolving space, but I think that's why it's all the more important to go back to the basics, right? What are the fundamental controls that can protect against, um, any vulnerabilities that can be discovered by models today or in the future?

**[19:26](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1166s)** And I think that's where we really ought to be spending our time using these models, um, to make our systems more resilient. Um, so that's my talk. I'm happy to be reached.

**[19:38](https://www.youtube.com/watch?v=7JgIS42mz7U&t=1178s)** My email is here, and thanks everyone for tuning in.
