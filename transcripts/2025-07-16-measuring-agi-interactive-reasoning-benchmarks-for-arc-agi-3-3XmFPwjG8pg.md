---
title: "Measuring AGI: Interactive Reasoning Benchmarks for ARC-AGI-3 — Greg Kamradt, ARC Prize Foundation"
video_id: "3XmFPwjG8pg"
url: "https://www.youtube.com/watch?v=3XmFPwjG8pg"
upload_date: "2025-07-16"
date_precision: "exact"
duration: "18:28"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3881
---

# Measuring AGI: Interactive Reasoning Benchmarks for ARC-AGI-3 — Greg Kamradt, ARC Prize Foundation

[Watch on YouTube](https://www.youtube.com/watch?v=3XmFPwjG8pg) · uploaded 2025-07-16 · 18:28 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/3XmFPwjG8pg-measuring-agi-interactive-reasoning-benchmarks))

## Transcript

**[00:00](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=0s)** [on hold music] Today, we are gonna talk about why AI benchmarking is about to get a lot more fun.

**[00:21](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=21s)** But before we do, we need to go over some cool demos here. So I love the Claude Plays Pokémon demo. There's something s- about-- really special about seeing this little embodied agent make its own decisions, go and play Pokémon, uh, for us from our childhood here.

**[00:35](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=35s)** Now, OpenAI got in on the same game. I thought this was awesome. And then just the other day, Gemini beat Pokémon. I like seeing the little robots with AGI on top of their head.

**[00:46](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=46s)** That must mean that we're already there, right? Well, if we have these agents playing Pokémon, and it's already doing it and beating it, that means the game's over, right?

**[00:52](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=52s)** We're all done. Well, not quite because with Claude Plays Pokémon, we saw that it would get stuck in the same place for three days. It would need interventions. It would hallucinate different actions.

**[01:04](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=64s)** And not only that, there was a ton of Pokémon training data that was within the model itself. So although this is a really cool example about an agent exploring a world, there are a lot of things that we can go and improve on.

**[01:15](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=75s)** So as Kyle was saying, my name is Greg Kamradt, president un-- president of ARC Prize. We are a nonprofit with the mission to be a North Star guide towards open AGI.

**[01:25](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=85s)** We were founded last year by Mi-- uh, François Chollet and Mike Knoop. And just last December, we were invited by OpenAI to join them on their live stream to co-announce the o3 preview results on ARC-AGI.

**[01:37](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=97s)** Now, there's a lot of AI benchmarking companies out there, but we take a very opinionated approach as to how we should do this. And our opinion is that the best target we should be aiming for is actually humans.

**[01:48](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=108s)** And the reason why we think that is 'cause we see that humans are the one proof point of general intelligence that we know about. And if we use humans as the target, that does two things for us because what we do is we come up with problems that are feasible for humans, but hard for AI.

**[02:04](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=124s)** Now, while we do that, that does two things. Number one is it creates a gap, and when you have that gap, you can start to measure, well, how many problems can we come up with that humans can still do but AI can't?

**[02:15](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=135s)** And then number two is it guides research. So you can quantify that class of problems and then go tell researchers, "Hey, there's something really interesting going on on this side of the problem.

**[02:25](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=145s)** Uh, there's something that we need to go, uh, check out from there." All right? So if we're going to measure artificial general intelligence based off of humans, we need to actually define, well, what is general intelligence?

**[02:38](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=158s)** And there's two definitions that I love to, uh, quote. The first one was by John McCarthy, and he says that AI is the science and engineering of, uh, making machines do tasks, and this is the important part, that they have never seen beforehand and they have not prepared for beforehand.

**[02:55](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=175s)** This is very important because if you've seen a class of problem beforehand, if it's already in your training data, then you're simply just repeating memorization. You're not actually learning anything new on the fly, right?

**[03:06](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=186s)** The second, uh, person I like to quote on this is actually François himself, and he put it very eloquently within just three words, and he calls intelligence skill acquisition efficiency.

**[03:18](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=198s)** And this is, this is really beautiful here because skill acquisition, can you learn new things? And not only that, but how efficiently can you learn those new things? And humans are extremely...

**[03:28](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=208s)** Uh, spoiler, humans are extremely efficient at learning these new things. So François proposed this definition in his two thousand nineteen paper on the measure of intelligence, but he went further than that.

**[03:37](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=217s)** He didn't just define it. He actually proposed a benchmark to see can a human or s- or, uh, an AI, can it learn something new and then go repeat what it learned?

**[03:47](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=227s)** And this is where the ARC-AGI version one benchmark came out. So over here on the left-hand side, this is the learn the skill portion. This is what we call the training portion.

**[03:54](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=234s)** And what we show you is a transformation from an input to an output grid, and then the goal for the human or the AI is to look at it and say, "Hmm, what's going on here?"

**[04:03](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=243s)** And then on the left, we actually ask you to demonstrate that skill. So it's a little mini skill you learn on the left, and we ask you to demonstrate it on the right.

**[04:09](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=249s)** And if you can successfully do it, and this is what it looks like, it's just a grid editor here, then yes, you've learned what the transformation is, and you've actually applied this.

**[04:17](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=257s)** And so you're showing a non-zero level of generalization as you go through this. So our benchmarks, ARC-AGI 2, this is the most recent one, it has over a thousand tasks in it.

**[04:27](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=267s)** And the important part here is each one of these tasks is novel and unique. And what I mean by that is the skills required for one of them, we will never ask you to apply that same skill to another task.

**[04:39](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=279s)** Um, this is very important because we're not testing whether or not you can just repeat the skill you've already learned, but we wanna test all the little mini skills that you can do over time and so you can-- see if you can actually demonstrate those.

**[04:50](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=290s)** And if we're gonna back up that humans can actually do this, well, we need to go get first-party data. So our group as a nonprofit, we went down to, uh, San Diego, and we tested over four hundred people.

**[04:59](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=299s)** So rented a bunch of computers, and we did this in person to prever-- uh, have data privacy. And we made sure that every single task that was included in ARC-AGI was solvable by people.

**[05:11](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=311s)** So this isn't just an aim here. We're actually doing the work to, to, to go and do that. But if we think about it, there's actually quite a bit of human-like intelligence that's out of scope from what we call a single-turn type of benchmark.

**[05:25](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=325s)** With ARC-AGI, you have all the information presented that you need right at test time. You don't need to do any exploring or anything, and it's all through single turn.

**[05:33](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=333s)** So if we're gonna be measuring any human-like intelligence, and I would argue that if you are gonna measure human-like intelligence, it needs to be interactive by design.

**[05:44](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=344s)** And what you need to have is you need to be able to test the ability of an agent, whether that be biological or artificial, to explore an open world, understand what goals it needs to do, and ultimately look at the rewards and go from there.

**[05:58](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=358s)** So this is actually very in line with what Rich Sutton had just published within his paper, Welcome to the Era of Experience, and he argues that if we want agents that will, um, be readily adaptable to the human world, they need to engage with the open world They need to collect observational data, and they need to be

**[06:16](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=376s)** able to take that data to build a world model and make their own rules and really understand what it is, or else you're just gonna have the human ceiling, uh, the human data ceiling going forward from here.

**[06:26](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=386s)** If we're gonna be able to build this, we're gonna need a new type of benchmark that gets out of the single-turn, uh, realm, and this is where interactive reasoning benchmarks are gonna come in.

**[06:36](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=396s)** Now, an interactive reasoning benchmark is gonna be a benchmark where you have a controlled environment, you have defined rules, and you may have sparse rewards where an agent needs to navigate to understand what is going on in order to explore and, uh, complete the objective from here.

**[06:50](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=410s)** Now, there's an open question as to, all right, if our aim is interactive reasoning benchmarks, what is the medium in which we're gonna actually execute these benchmarks in? And it turns out that actually games are quite a v- uh, quite suitable for interactive reasoning benchmarks.

**[07:07](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=427s)** The reason for this is is games, they're a very unique set of, um, intersection of complex rules, defined scope, and you have large flexibility into creating these types of environments that you can then go put different artificial systems in or biological systems with it.

**[07:23](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=443s)** Now, I know what you may be asking here. "Wait, Greg, didn't we already do games? Didn't we do this 10 years ago? We already went through the Atari phase."

**[07:33](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=453s)** Well, yes, we did, but there's actually a huge amount of issues with what was going on during that realm there. Not, um, uh, even just starting with all the dense rewards that come with the Atari games.

**[07:43](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=463s)** There was a ton of irregular reporting, so everybody would report their own performance on these different scales, and it was tough to compare these models with it. There was no hidden test set that came, and then one of my, um, biggest gripes with the Atari phase was that all the developers, they already knew what the Atari games

**[07:57](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=477s)** were, so they were able to inject their own developer intelligence into their models themselves, and then all of a sudden, the intelligence of the performance, that, well, that's getting borrowed from the developer.

**[08:07](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=487s)** That's not actually getting done by the model itself from there. So if we were able to create a benchmark that overcame these shortcomings, well, then we'd be able to make a capabilities, uh, assertion about the model that beat it that we've never been able to make beforehand.

**[08:24](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=504s)** And so to put it another way that's a bit more visual, we know that AI can beat one game. This is proved. We-- AI can beat chess. AI can beat Go.

**[08:30](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=510s)** We've seen this many, many, many times here. And we know that AI can beat 50 games with 50 known games with unlimited compute and unlimited training data. We've seen this happen with Agent57 and MuZero.

**[08:42](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=522s)** But the assertion that we want to make is, well, what if AI beat 100 games that the system has never seen beforehand and the developer has never actually seen beforehand either?

**[08:56](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=536s)** If we were able to successfully p-put a test or put AI to this test, then we could make the capabilities assertion about that AI that we don't, we don't currently have in the market right now.

**[09:08](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=548s)** And I'm excited to say that that's exactly what ARC is gonna go build. So this is gonna be our version three benchmark. Today is a sneak pr-preview about what that's gonna look like, and this is gonna be our first interactive reasoning benchmark that is gonna come from ARC, and I wanna jump into three reasons why it's very

**[09:24](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=564s)** unique here. So the first one is, much like our current benchmark, we're gonna have a public training and a public evaluation set. So the reason why this is important with our public training, call it on the order of about 40 different novel games.

**[09:37](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=577s)** This will be where the developer and the AI can understand the interface and understand kinda what's going on here. But all performance reporting will happen on the private evaluation set, and this is very important because on this private evaluation set, there's no internet access allowed, so no data's getting out about this.

**[09:52](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=592s)** The scores that come out of private evaluation set will have been done by an AI that has never seen these games beforehand, and neither has the developer seen them.

**[10:00](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=600s)** So we can authoritatively say that this AI has generalized to these open domains here. Now, the second important point about what ARC-AGI 3 is gonna have is it's gonna force understanding through exploration.

**[10:13](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=613s)** One of my other gripes with, uh, current game benchmarks out there is you give a lot of instruction to the actual AI itself. "Hey, you're in a racing game," or, "Hey, you're in an FPS.

**[10:22](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=622s)** Go control the mouse and do all these things." We're gonna drop AI and humans i-into this world, and they won't know what's going on until they start exploring. So even as I look at this screenshot, this is actually one of our first games.

**[10:34](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=634s)** We call it Locksmith. We give all of our games a cool little name like that. As I look at this, it was-- I don't know what's going on, right?

**[10:40](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=640s)** But I start to explore, and I start to understand, oh, there's certain things I need to pick up. There may be walls. There may be goals and objectives. I'm not sure what those goals and objectives are right when I first start, but that's the point.

**[10:53](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=653s)** So not only are we gonna ask humans to explore and make up their own rules as to understand how to do the game, but we're gonna require the same thing for AI as well, and that's something that we're not currently seeing from the, from the reasoning models that we have from there.

**[11:06](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=666s)** Now, the third key point is that we're only gonna require core knowledge priors only. This is something that we carry from ARC-AGI 1 and 2 as well, but what this means is you'll notice the ARC tasks, there's no language.

**[11:18](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=678s)** There's no text that's being involved here. There's no symbols, and we're not asking you any trivia. So I call these, um, o-other benchmarks that rely on these, sometimes we try to make the hardest problems possible.

**[11:28](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=688s)** We go hire the best people in the world, and I call them PhD++ problems, right? And that's great, but AI's already superhuman. It's way smarter than me in a lot of different domains.

**[11:38](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=698s)** We take the alternative approach, which is let's look at more of the floor and look at the reliability side. Let's take all the core, um, anything outside of core knowledge and, and strip those away.

**[11:46](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=706s)** So core knowledge priors, the four of them that there are,

**[11:50](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=710s)** are basic math, and these are things that as humans that we're either born with or hardwired to gather right, immediately after birth. So basic math, meaning counting up to 10.

**[11:59](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=719s)** Basic geometry, so understanding different shapes and topology. And then agentness, which is understanding theory of mind, that there's other types of agents out there in the world that I know that they're interacting.

**[12:08](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=728s)** And then the fourth one is objectness. So as we create our benchmark, these are the four principles that we like to, um, go after when we try to test the abstract and reasoning piece.

**[12:18](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=738s)** Now, I was reading the recent, uh, Dwarkesh essay, and he actually put it really well in one of his paragraphs here. He was talking about one of the reasons why humans are, are great, and he says, "It's their ability to build up context, interogate- interrogate their own failures, and pick up small improvements and efficiencies as they practice

**[12:35](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=755s)** a task." We don't yet have this type of environment that can go and test this from a benchmark perspective for AI, and this is exactly what ARC-AGI is going to go build.

**[12:46](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=766s)** So before we wrap it up here, I want to talk about how we're going to evaluate AI because it's like, okay, cool, you go- they go play the game.

**[12:51](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=771s)** Well, what does it mean? How do you know if it's doing well or it's not? And we're going to bring it back to François's definition. So we're going to bring it back to s- uh, skill acquisition efficiency, and we're going to use humans, which again, is our only proof point of general intelligence.

**[13:05](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=785s)** We're going to use humans as the baseline. So we're going to go and test, um, at hundreds of humans on these exact ARC tasks, and we're going to measure how long does it take them, how many actions does it take them to complete the game, and then we're going to get a human baseline, and we're going to

**[13:18](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=798s)** be able to measure AI in the same exact way. So can the AI explore the environment, intuit about it, create its own goals, and complete the objectives faster than humans?

**[13:27](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=807s)** Well, if it cannot, I would go as far as to assert that we do not yet have AGI. And as long as we can come up with problems that humans can still do but machines cannot, I would again assert that we do not have AGI with it.

**[13:38](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=818s)** So we're going to be looking at skill acquisition efficiency as our main, uh, our main output metric here.

**[13:45](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=825s)** Today, we're giving a sneak peek about what this looks like. This is World's Fair. Actually, next month, uh, in San Francisco, we're going to give a sandbox preview. So we're going to release five games.

**[13:52](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=832s)** Um, we know better than to try to wait till the end. We're going to make contact with reality. We're going to put out these five. We're actually going to host a mini agent competition too.

**[13:59](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=839s)** So we want to see what is the best possible agent that people can do. We'll put up a little prize money. Um, and then we're going to look forward to launching about a hundred and twenty games, that's the goal, by Q1 of 2026.

**[14:10](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=850s)** Now, that sounds like it's not that many games, and you think it's not that many data points, but the richness of each one of these games goes really, really deep.

**[14:17](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=857s)** There's multiple levels. It goes deep with each one of them, and it's quite the operational challenge to make all of these, and that's a whole another side of the benchmarking process, which I'm happy to talk about later.

**[14:27](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=867s)** If this mission resonates with you, again, ARC Prize, we are a nonprofit. One of the best ways to get involved is through making a direct tax-deductible donation from that.

**[14:35](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=875s)** If anybody in the room knows any philanthropic donors, whether it be LPs or individuals, I'd love to absolutely talk to them. But then also, we're looking for adversarial testers.

**[14:43](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=883s)** We want to pressure test ARC-AGI-3 as best as we can. So if there's anybody who's interested in participating in the agent competition, whether it's offline or offline, uh, online or offline, let me know.

**[14:53](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=893s)** Happy to chat. And then also, kind of cool story, we originally started with Unity to try to make these games, and we quickly found out that Unity was way overkill for what we needed to do if you're just doing two-by-two, sixty-four-by-sixty-four, uh, games here.

**[15:06](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=906s)** So we're actually making a very lightweight Python engine ourselves. So if an- there's any game developers out there, anybody who wants to get involved with this and knows Python well, we're looking for game developers and game designers as well.

**[15:20](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=920s)** That is all we have today. Thank you very much. [audience applauding]

**[15:29](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=929s)** Kyle, do we have-

**[15:31](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=931s)** Yeah. I think we have time in this case for, for a couple of questions. If anyone wants to come up, there's microphones, one, two, three of them. Um, maybe a couple of questions.

**[15:40](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=940s)** Um, I'm going to kick that off-

**[15:41](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=941s)** Sure, yeah, yeah

**[15:41](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=941s)** ... if that's all right.

**[15:42](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=942s)** Yes, yes.

**[15:42](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=942s)** Um, question for you. So, um, and I don't know where, um-

**[15:46](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=946s)** I, I can repeat. Okay.

**[15:48](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=948s)** All right. All right. Um, I, uh, I, I, it's, it's very hard to make estimates about timelines famously, but, um, if you had to guess, how long do you think this new version of the benchmark you're making will take before it gets saturated?

**[16:01](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=961s)** Um, well, the wa- [laughs] the way I think about that is, uh, well,

**[16:08](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=968s)** I would say I'm counting in years, I'm not counting decades. We'll put it that way.

**[16:12](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=972s)** Okay.

**[16:12](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=972s)** Yes.

**[16:13](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=973s)** Interesting. All right. Uh, yeah, we'll, we'll take, uh, one at each mic. Looks like you've... it's well distributed, so starting over here.

**[16:19](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=979s)** Sure. Hi. Um, you mentioned efficiency as part of the requirements, and so I'm wondering for the, uh, the benchmarks if you're considering things like wattage or time or other ways of, of using that as one of the criteria.

**[16:33](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=993s)** Yeah. I, I love that question, and I would've put it in if I had more time, but m- I'm very opinionated about efficiency for measuring AI systems. If I could have two denominators for intelligence on the output, number one would be energy because you know how much energy the human br- uh, the human brain takes, and that's

**[16:47](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1007s)** our proof point of general intelligence, so you can take how much calories the human brain takes. So I would love to do energy. But the number two denominator is the amount of training data that you need for it, neither of which are very accessible for closed models in the current day, so we use proxies, and the proxy

**[17:00](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1020s)** is the cost. But then with interactive evals like this, you get another proxy, which is, um, action count and how long does it take you to actually do it.

**[17:07](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1027s)** We're not going to have a, uh, a wall clock within these games. It's going to be turn-based, um, so we won't have a wall clock to do it.

**[17:14](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1034s)** Awesome. All right. Question two and then we'll do three. Please keep them both very short. Yeah. Um, yeah, very quick question. Um, could you define more what do you mean by o- o- objectness?

**[17:23](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1043s)** Um-

**[17:23](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1043s)** Yes. It, it, that one's actually quite simple. It's just understanding that when you look out into the world, that there's, um, a mass of things that may act together.

**[17:32](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1052s)** So the crude way would be you have one pixel, but then it's surrounded by a whole bunch of other pixels, and they all move together. You understand all those pixels as one and it kind of acting as a one body rather than individual.

**[17:42](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1062s)** And, uh, really, evolutionary-wise, that's the same, that's a tree over there. All this is part of the same tree, that, that kind of thing.

**[17:48](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1068s)** Thanks.

**[17:49](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1069s)** Um, final question, I'll keep this one super short. Uh, how do you distinguish between tasks that, um, in the games that you gu- you guys are developing, how do you distinguish between tasks that humans cannot do and, and AGI also cannot do?

**[18:03](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1083s)** Like, what is the North Star there?

**[18:06](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1086s)** It, it's a good question. It, hu- tasks that humans cannot do are a bit out of scope for our thesis on how we want to drive towards AGI. So I would say that's not, that's not really the aim that we're looking, looking for on that.

**[18:16](https://www.youtube.com/watch?v=3XmFPwjG8pg&t=1096s)** Um, that's a whole different con- uh, conversation around super intelligence that maybe that's for another time. Thank you. [outro music]
