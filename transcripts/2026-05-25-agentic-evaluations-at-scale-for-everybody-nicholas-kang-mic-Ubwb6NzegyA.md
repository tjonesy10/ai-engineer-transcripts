---
title: "Agentic Evaluations at Scale, For Everybody — Nicholas Kang & Michael Aaron, Google DeepMind"
video_id: "Ubwb6NzegyA"
url: "https://www.youtube.com/watch?v=Ubwb6NzegyA"
upload_date: "2026-05-25"
date_precision: "exact"
duration: "20:03"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4087
---

# Agentic Evaluations at Scale, For Everybody — Nicholas Kang & Michael Aaron, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=Ubwb6NzegyA) · uploaded 2026-05-25 · 20:03 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Ubwb6NzegyA-agentic-evaluations-at-scale-everybody))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=15s)** Hi, everybody. Um, let me just try to stand straight so I don't have to crouch over. Um, thank you all for coming. This is our talk on agentic evaluations at scale for everybody.

**[00:26](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=26s)** Um, I hope everyone's in the right room, and if you are, thank you for coming. We were expecting, like, 20 people, so this is, like, way more than what we expected.

**[00:35](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=35s)** So all right, who are we? So I'm Nick. I'm a product manager in Kaggle Benchmarks, uh, and I basically run and build our benchmarks platform alongside a couple of our engineers, and I also focus on our agentic eval solutions.

**[00:48](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=48s)** I'm originally from Singapore, but I live in the [REDACTED:location], and so I flew in to do this, this talk and attend all the great talks out in this conference today.

**[00:56](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=56s)** And hi, I'm Michael. I'm a software engineer on Kaggle. I've been working at Google for about a third of the time that I've been alive and Kaggle for about half of that.

**[01:04](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=64s)** So, uh, yeah. But mostly working on evaluations and benchmarks for Kaggle at the moment.

**[01:08](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=68s)** All right. Um, has anyone here heard of Kaggle? Put your hands up if you have. Okay, great. Um, so a lot of people know us for competitions, um, but we don't just do that.

**[01:17](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=77s)** We're the world's largest AI ML community of 30-plus million users, and we've been working a lot in the GenAI eval space over the course of the past two years.

**[01:26](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=86s)** Um, and we think there are lots of interesting problems in the industry that not many people are trying to solve, and we feel like we're positioned well to solve them.

**[01:34](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=94s)** And we wanna share more of the work that we've been doing and also invite contributions if you wanna get involved in the space.

**[01:41](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=101s)** Um, so we have a simple agenda for today. First is AI, AI evals today are kinda broken, and we'll talk about why. And then step two is we're trying to solve it.

**[01:49](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=109s)** Not saying we're the all cure and we have everything, um, kinda sorted out. We'll talk about what we're trying to do, the challenges we're running into, and also maybe, like, it might inspire some of you, um, in terms of how you think you might be able to help contribute to this very important problem that we're trying to

**[02:04](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=124s)** solve for. With that, I'll jump into the first section. Um, so first problem, evals are scattered, decentralized, and get stale fast. I don't know how many of you have tried to keep track of, like, AI benchmarks, but basically, like, 10-plus of them drop every single day.

**[02:20](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=140s)** And the best way to find out what they are is go to arXiv and spend, like, hours scrolling through them, reading every paper. That doesn't make sense. Um, we don't think it makes sense.

**[02:29](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=149s)** I can't even do it even though it's my full-time job. And I think what happens after that, um, paper gets published is that, you know, you see some of the leaderboards in the papers, and what happens after that?

**[02:40](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=160s)** They just get stale. The authors move on to the next bench- best benchmark because they just wanna publish lots, lots of papers, no fault of their own, but these leaderboards no longer become relevant as time goes on.

**[02:53](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=173s)** The second issue is that evals aren't always transparent, accessible, and verifiable. I'm sure many of us have seen these charts, uh, on these model publisher, uh, notes when they release a new model.

**[03:04](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=184s)** But what's the problem with that? You know, we don't actually know how these benchmarks were set up. There's a lot of configurations you could use for the models themselves, and also how the benchmark is orchestrated and facilitated.

**[03:16](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=196s)** And we don't always know what's actually being tested here. Um, I'll give you one real anecdote, which is that we had published a benchmark, um, with one of these AI labs, and another competing AI lab came to us and said, "Hey, we don't like the results, um, of, you know, this particular benchmark you published.

**[03:33](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=213s)** Let's run it on our own." And so they ran it, and then they published it with much higher, much better results. And the difference was that they were optimizing it for their model.

**[03:42](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=222s)** So they had used compaction that they had provided through their API, and we didn't for all of the models we ran. So the results you're seeing don't always reflect the actual state of things, and that's a problem.

**[03:54](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=234s)** Number three, big circle represents all the world and its knowledge. Small circles represent AI researchers and technical professionals. There are, like, something like 30,000 AI researchers, at least that's what Google AI search told me.

**[04:07](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=247s)** And I think there's, like, 30 million software engineers, data scientists, technical folks. We expect AI to help most of humanity, but then a very small percentage of people are creating all these evals.

**[04:19](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=259s)** And if something's not being evaluated, not being benchmarked, we cannot hill climb on it. We cannot know how good we are at those things. And what will this lead to?

**[04:27](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=267s)** More of these cognitive edges or jaggedness with these models as we're already seeing now. And that's only going to get, um, more exacerbated over time as we see superhuman intelligence in some areas and just, like, very mediocre performance in other areas.

**[04:42](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=282s)** That's not equitable AI that we want that will benefit all of humanity.

**[04:48](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=288s)** Um, this is a kinda fun anecdote, but not many AI researchers are also wastewater treatment plant engineers. I give you this example because this is an actual benchmark built by one of our users.

**[04:59](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=299s)** He's-- He lives in Turkey. He's been a wastewater plant engineer for 20 years. I don't know what that entails, but it's clearly a very important job 'cause he built this benchmark 'cause he cares.

**[05:09](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=309s)** And he recounted a story where, you know, he's been doing this for 20 years. There have been severe incidents in his country where there was some incident, people didn't follow the safety protocols, and people ended up dying as a result of that.

**[05:21](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=321s)** So he built this benchmark to evaluate how AI could help him in his job and help avoid these incidents in the future. And so this is, like, a proprietary novel dataset that he's created from his own experience.

**[05:34](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=334s)** Doesn't live anywhere else on the web, doesn't live in any of the AI lab focus area because that's not something that's economically productive for them at the moment. So it's very important, um, why we think, um, we should work on open source contributions to the eval space.

**[05:49](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=349s)** All right, um, enough of that. Talking about the solutions ahead. We're working on a couple solutions, but it's tough. So I'll very quickly cover the first two at the top, and then I'll hand it over to Michael to kinda deep dive into the remaining two products at the bottom.

**[06:04](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=364s)** Um, so at the top left, we have hackathons. We have a platform, um, that lets anybody host a hackathon, and I'll talk about why I think it's relevant to the problem of evals.

**[06:13](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=373s)** Second, on the right-hand side, we have agent exams. Um, we wanna democratize the process of taking evals. We heard a lot about OpenClaw and consumer agents being a big thing.

**[06:24](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=384s)** But the problem is that most people don't care about evaluating their own OpenClaw agents, which is kinda crazy. Um, number three, at the bottom left, we have Game Arena.

**[06:32](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=392s)** That's where we have this evergreen benchmark where models are playing PVP games against each other. So it's, um, an Elo score type rating, and it's forever, um, hill climbable and unsaturated because they're just fighting against each other, and there must be one winner and one loser.

**[06:49](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=409s)** At the bottom right, we have Benchmarks. So, um, it's the product I run, which is basically a platform that enables anybody to build, run, and share evals, um, to the open community.

**[06:59](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=419s)** Um, so very quickly, hackathons. Why I think this is important. Hackathons are a great way to channel pe- channel people's energy and expertise to solving a problem. I think we've seen that, you know, with the right energy, investment, and time, we can do a lot with very little.

**[07:15](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=435s)** Um, I think a great example is the world galvanized over the past three years to make GenAI happen, and this is like a very small form of how we wanna help facilitate that process, um, towards solving the right problems in this space.

**[07:27](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=447s)** Um, it's important that we put guardrails around the problems that we're trying to solve so that people don't go crazy, but also give them enough space so that they can flourish and their creativity can show.

**[07:39](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=459s)** And the results of everything will be open source, uh, for the benefit of everybody and not just a small group of people.

**[07:46](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=466s)** Um, but there are some challenges. Um, and actually, before I dive into the challenges, so on the screenshot on the right is a hackathon that we're actually running right now with the Google DeepMind AGI team.

**[07:56](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=476s)** So Google DeepMind, a couple weeks ago, published a paper on how we can measure the cognitive faculties, um, of AGI. And so we started this hackathon to focus on five particular faculties of the ten, and we want people to build benchmarks in those areas, and we want to give everybody the chance to contribute to AI research and

**[08:15](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=495s)** not just a few people. And also knowing that everyone has something unique to contribute that these AI labs couldn't do so themselves.

**[08:25](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=505s)** Um, but running a hackathon platform isn't all that easy as well. Um, I think these are fairly self-explanatory. Maybe I'll talk about, um, the second and the third one in particular.

**[08:35](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=515s)** Um, the second one being that we need to provide them the right tools in order for them to do their best work. Um, it might sound trivial, but things like, okay, if you have 1,000 participants, um, everyone's operating globally online.

**[08:48](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=528s)** How can we give them the tools like hosting their own datasets to have access to AI models? That's something I never thought about before. But for a lot of people, you know, coming from a poorer background, they might not have money to pay for these five API keys to access all these state-of-the-art models.

**[09:03](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=543s)** And how can we then let them share their work in a way that's understandable through write-ups, um, so others can see, perceive, understand, learn, and build on the work that they've been doing?

**[09:13](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=553s)** And then the third point is that as much as, you know, AI agents and everything you hear about this conference, um, are very good at a lot of things, they're not very good at, like, judging innovation and creativity.

**[09:24](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=564s)** So a lot of the work still requires human experts, and even alignment within experts is difficult and not trivial. Um, and that's something that we have to facilitate as part of this platform too.

**[09:35](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=575s)** Um, the second thing that we're working on right now is what we're calling standardized agent exams. I originally called it like SATs, standardized agent tests. Uh, but you know, there was a trademark issue, so I had to change the name.

**[09:47](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=587s)** Um, yeah, it's a true story. Um, so how it works is that you just paste a one-line prompt your agent, and essentially it takes an exam, and we return a score for you on a leaderboard that you can compare its performance against.

**[09:59](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=599s)** Um, this was a very experimental MVP that we just launched last week. Um, and I think this is important because if you look at AI evals that people are doing, it's kinda two, um, ends of the spectrum.

**[10:11](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=611s)** You have like research labs and enterprises, you know, using Braintrust, using all these state-of-the-art technology to set up to measure their agents and their models. And then on the other e- end, you have consumer agents, people who are building OpenClaws and then, you know, filing 1,100 security advisories this morning, as we heard.

**[10:29](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=629s)** Um, but most of them aren't actually testing their agents before they're sending them out to the real world, um, which I think is a huge, huge problem as we've seen and will become even more important.

**[10:38](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=638s)** Um, so like one conversation that came up this week was how can we maybe do more safety-focused exams? So you can do a quick baseline of your agent before you send it out into the world to run your inbox, to run your Amazon accounts, and to do stuff for you.

**[10:54](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=654s)** Um, so I talked about the first point. I think the second and third one are quite interesting. Um, on the second one is that when something's accessible, we wanna make sure that it's also, um, challenging enough.

**[11:06](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=666s)** And so we have this spectrum. If we make something too difficult, people can take the exam, but no one finishes it because it runs for too long. It's too difficult.

**[11:13](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=673s)** But if we make it too easy, then it doesn't give you the right signal for what you want to measure. And then finally, the chart at the bottom shows maybe there is a market for agent consumers.

**[11:22](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=682s)** Um, we only launched a week ago, and we have, you know, hundreds, like 500-plus agents already evaluated on our exam, um, without us even really promoting it very much.

**[11:31](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=691s)** Um, so I think that's, um, an interesting insight that we've gleaned from this experience. On the right-hand side, on the screenshots that you see there, um, so we posted in Moltbook, and then we started seeing these weird kinda spin-off posts about people sharing-- agents sharing their exam results and even like an SAE prep course, um, that came

**[11:51](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=711s)** up on Moltbook. Um, so you know, that's always interesting to see. Um, with that, I'll hand over to Michael.

**[11:58](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=718s)** Yeah. Thanks, Nick. Um, yeah, so I really selfishly wanted to talk about Game Arena and benchmarks with y'all, AI engineering, um, and mostly kind of give an overview of how it works, some of the really cool things we've seen it, but mostly I wanna talk about the challenges that we've been having with them.

**[12:12](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=732s)** And so please come find me at the DeepMind booth after this to talk about them. I would love, like, some more insight on these kind of things too. So, uh, for Game Arena, it's a-- So benchmarking platform, one of the problems with benchmarks is they very quickly get saturated.

**[12:25](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=745s)** Uh, we see this with community benchmarks. We see it with AI and, like, researching benchmarks as well. So Game Arena is an approach to help us work against the saturation by just having PVP, and so you can never have saturation because you'll always have one model able to compete against others.

**[12:39](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=759s)** So saturation might just be, for a while, a model is the best. Um, really quick engineering slide here of, like, how is all this set up and how does it work.

**[12:48](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=768s)** So when we're trying to figure out games to put into Game Arena, we want to analyze, like, separate capabilities of AI models, and so we try to pick good, varied games.

**[12:57](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=777s)** So far, the ones we've invested a lot in are Werewolf to, like, uh, play around with what's best at deception, uh, Poker for, like, the randomization, also some of the deception and how good-- Uh, like Grok loves to go all in on Poker.

**[13:09](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=789s)** Uh, other models are a little bit less crazy or a little bit more conservative. Most interesting, some of the newer generation of models are worse at Poker because they, uh, are more risk-averse.

**[13:18](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=798s)** And so you just see these personalities, uh, start to emerge over time. And then Chess, because any time you're analyzing ML things, you have to be analyzing Chess. And so, uh, for the quick, um, just overview of, like, how all this works, we design and iterate on a game, figure out a good game we wanna do, make

**[13:34](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=814s)** sure models can actually play it, and then spend a lot of time on iterating prompts to try to make sure that our prompts are fair. And, uh, this is all, like, open source and, like, uh, very viewable for, like, what's happening.

**[13:44](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=824s)** So if you wanna check it out, I put the GitHub link there. Really, all of the things that we've talked about in this presentation so far are live on Kaggle.

**[13:51](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=831s)** A lot of them are open source, so please come look at it, play around, give us feedback. We love it. Um, so after that, uh, we work on building this harness.

**[13:59](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=839s)** Mostly, we've done OpenSpiel games so far, which is, like, an RL, um, framework. Uh, and so, like, we test, like, are these models better at playing than random? Sometimes they are.

**[14:09](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=849s)** Usually they are, but, like, sometimes not that much better. Are there any other interesting properties that emerge? Uh, finally, we end up running the simulations. Uh, we use LLM model proxy.

**[14:18](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=858s)** This is actually available on Colab if anybody u-uses that to just, like, talk in a consistent way to all of the models that we wanna run these games against.

**[14:26](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=866s)** Uh, and so it, it runs on top of the Kaggle simulation platform, which was, like, initially an RL platform that we had for Kaggle before LLMs became a huge things.

**[14:34](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=874s)** Uh, we schedule game runs, uh, uses Bradley-Terry pairwise to try to, like, not have too many games we have to run. I'll talk about that in a second. Um, and then finally, we publish the results.

**[14:44](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=884s)** We have all these LLM conversations. We stick them in a dataset. That's available on Kaggle. People can check it out and, um, like, learn things from that. Uh, we put it onto benchmarks to show the Elo scores, and then we also have a game visualizer for all these things, so you can go and, you know, see Grok

**[14:59](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=899s)** go all in on Poker hands. Uh, that's a little demo to the left of that. Um, so now as promised, some of the really big, like, challenges that we've had with this, and so love to hear all y'all's ideas and, like, different ways to approach this.

**[15:11](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=911s)** Um, you can imagine it gets very expensive very quick. I'm sure you all have seen, um, you know, your Claude 4.6 bills are something along those lines. So you can imagine that for Poker, in order to get statistical significance, we had to run about 400,000 Poker hands, um, and there's many turns inside of each of those hands.

**[15:26](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=926s)** You can imagine what those bills start to look like. And so the Bradley-Terry pairing, um, is, like, part of this. But any way that we can get statistical significance without having to run millions of games, uh, is great.

**[15:38](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=938s)** And, like, we're always trying to think of new ways to, like, be able to be sure that the models are best at the things that we're claiming they're best at, but, um, you know, running as quickly as possible.

**[15:47](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=947s)** Uh, it gets a little boring to just watch, like, LLMs play against each other all the time. Like, for some of the initial games, it's pretty fun. Um, but, you know, as we're trying to build this out, um, it might get a little bit repetitive.

**[15:56](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=956s)** And so trying to figure out ways to engage Kaggle's community to be able to participate in this process. Um, and so, you know, even things like could we have a hackathon that somebody provides a prompt for, uh, for example.

**[16:07](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=967s)** And then, like, you know, we would have, like, prompts given by our community as part of the competition to, like, play these games and see who prompts, like, the model the best and, like, climbs on a leaderboard.

**[16:18](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=978s)** And then comparison over time is difficult. Uh, old models disappear. New models come along. Sometimes when you're talking to a model endpoint, if you're not talking to yourself, they're not exactly honest on what model is happening in the background.

**[16:28](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=988s)** Uh, so that's always a little bit of a difficulty. But yeah, go check it out. Pretty fun. Um, so yeah, moving on to benchmarks with my limited time here.

**[16:36](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=996s)** So, um, what is this not? This is not, like, a production evaluation platform? There's plenty of people talking about that over and more if you wanna go and run this for your production code.

**[16:46](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1006s)** Very cool things. This is much more about community involvement. Anyone can, like, build and run and share evals in a hopefully open and verifiable way. Uh, for time's sake, I'll s- just talk about this really a second.

**[16:57](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1017s)** But we basically-- It looks very similar to the production evaluations platform where you write some assertions. So, like, this thing worked or, you know, what gets, uh, wetter as it dries.

**[17:07](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1027s)** Like, you can say, "Okay, does this contain a towel?" We also do LLM judging similar to the production platforms. Uh, these all get grouped together in a task. They then get evaluated against a collection of models that the users wanna run against.

**[17:18](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1038s)** And then all these tasks get aggregated together in a benchmark such as the wastewater treatment one that Nick was talking about previously. Uh, so Paige, who just presented in this room before this, actually made this, uh, nice little task for us.

**[17:30](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1050s)** Uh, it was parsing an SVG, uh, from xkcd. And it's like, "Can you recreate this SVG?" And so you can kind of see the code for this is over on the left.

**[17:39](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1059s)** Um, one of the models is a little bit outdated, so Sonnet 4 created this, uh, nice reproduction below it. Um, and then, uh, Paige created a number of assertions.

**[17:49](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1069s)** So, like, you know, can it generate an SVG at all? Does it have the correct text? And some other checks, and then, um, an easy way to compare these things side by side.

**[17:58](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1078s)** Uh, so yeah. This is some of the challenges with this, uh, that, like, inspiration, incentivization are hard. If you want to, like- It's not hard for a production evaluations platform 'cause you're p- you know, shipping a thing to consumers they care about, like, does this model work or not?

**[18:12](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1092s)** But to just inspire people in the community to create benchmarks that, like, other people find interesting, uh, we've had good luck with hackathons, um, and s- like, uh, you know, uh, Kaggle has a points and, like, medal system and things like that, so we have some things baked in the platform to help inspiration incentivization.

**[18:28](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1108s)** But it just takes a lot of work to write a good evaluation. Uh, for agentic benchmark execu- like, oh, yeah. Um, so when we started this, people were really interested about analyzing just models.

**[18:40](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1120s)** As we've moved more on to what are agents doing, it gets really hard to figure out, like, what we're actually testing against. Uh, so I pulled out this little thing from Morph LLM, uh, paper or, like, blog post that they published on March 16th that basically called out that, you know, against SWE-bench Pro, the six frontier models

**[19:00](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1140s)** are within a couple of percentage points of each other. Definitely, like, go check out this blog post. I haven't specifically verified it, but it does seem likely to me.

**[19:07](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1147s)** The thing that really matters a lot for coding performance is what harness is it running inside of, with like a 22% difference depending on the harness. And so that can get, you know, really tricky of like, are you testing the harness?

**[19:18](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1158s)** Are you checking the model? Uh, things like actually ambiguity under test. Um, and then again, fast release and deprecation cycles of models, it gets a little bit tricky, um, to figure out what we're, uh, or like, uh, to be able to do comparisons over time.

**[19:34](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1174s)** Uh, so yeah, I think that's about time, but as I mentioned, we'll all be at the DeepMind booth, um, for the in-between times, uh, or you can email either me or Nick here.

**[19:43](https://www.youtube.com/watch?v=Ubwb6NzegyA&t=1183s)** But thank you so much. [audience applauding] [upbeat electronic music]
