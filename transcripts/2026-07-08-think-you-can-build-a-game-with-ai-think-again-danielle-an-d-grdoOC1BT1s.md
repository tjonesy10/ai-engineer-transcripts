---
title: "Think You Can Build a Game with AI? Think Again! - Danielle An & David Hoe, Meta"
video_id: "grdoOC1BT1s"
url: "https://www.youtube.com/watch?v=grdoOC1BT1s"
upload_date: "2026-07-08"
date_precision: "exact"
duration: "18:00"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3075
---

# Think You Can Build a Game with AI? Think Again! - Danielle An & David Hoe, Meta

[Watch on YouTube](https://www.youtube.com/watch?v=grdoOC1BT1s) · uploaded 2026-07-08 · 18:00 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/grdoOC1BT1s-think-you-build-game-ai-think-again))

## Transcript

**[00:00](https://www.youtube.com/watch?v=grdoOC1BT1s&t=0s)** [upbeat music] Hello.

**[00:15](https://www.youtube.com/watch?v=grdoOC1BT1s&t=15s)** Thank you for joining us before lunch especially. So appreciate it. Uh, I'm David, Prototype at Meta.

**[00:23](https://www.youtube.com/watch?v=grdoOC1BT1s&t=23s)** I'm Danielle. I'm a principal engineer at Meta.

**[00:26](https://www.youtube.com/watch?v=grdoOC1BT1s&t=26s)** And, uh, we have a little, uh, set of slides here we thought would make a, make a, a little, uh, different experience today. So instead of, uh, non-interactive slides, you get some interactive slides.

**[00:39](https://www.youtube.com/watch?v=grdoOC1BT1s&t=39s)** So if anyone's interested, you can just scan this QR code. I'll try and make it bigger for you. And, uh,

**[00:47](https://www.youtube.com/watch?v=grdoOC1BT1s&t=47s)** if you get fidgety, have a go and, uh, see what this does along the way. Um, this is linked up to, by the way, so instead of slides, each NPC will reveal the slide content.

**[00:58](https://www.youtube.com/watch?v=grdoOC1BT1s&t=58s)** So depending on how chaotic you want things to be, uh, you have control.

**[01:04](https://www.youtube.com/watch?v=grdoOC1BT1s&t=64s)** Everyone got that? I'm gonna close that down.

**[01:09](https://www.youtube.com/watch?v=grdoOC1BT1s&t=69s)** And over to Danielle. [laughs]

**[01:14](https://www.youtube.com/watch?v=grdoOC1BT1s&t=74s)** Yeah, so while you guys are getting the hang of this, it seems to be working. While multiple people are controlling it, uh, there's a voting system behind the scenes that will determine who wins.

**[01:27](https://www.youtube.com/watch?v=grdoOC1BT1s&t=87s)** But if you try to... Yes. [laughs] It's like a little quest-giving game. But, um, before we go any further, the reason we're doing this is that the two of us are leading some of the AI-driven gaming creation work at Meta.

**[01:43](https://www.youtube.com/watch?v=grdoOC1BT1s&t=103s)** We've been doing that for over a year now. And a lot of what we do on a daily basis is, um, using AI to help generate games

**[01:54](https://www.youtube.com/watch?v=grdoOC1BT1s&t=114s)** for the casual creator, pro creator, and everybody alike. So given that that's our full-time job, we figured that we will take you on a little bit of a journey on the games that, um, David made in just the last 12 hours. [laughs]

**[02:14](https://www.youtube.com/watch?v=grdoOC1BT1s&t=134s)** So now we're gonna get started. So because it's lunch and the previous talks are a little bit delayed, so we appreciate you being here, like David was saying. But we should also be honest about why you are here, and we want to tell you what kind of value we might bring or not bring.

**[02:34](https://www.youtube.com/watch?v=grdoOC1BT1s&t=154s)** So we're imagining if you come to this talk, you're people that are very interested in games. Maybe you play a lot, or at least you're somewhat interested in how games are made.

**[02:44](https://www.youtube.com/watch?v=grdoOC1BT1s&t=164s)** And even better, if you wanted to make them in the future or if you made them in the past and you, you're wondering how AI is gonna change that.

**[02:52](https://www.youtube.com/watch?v=grdoOC1BT1s&t=172s)** So this is the kind of talk for you. But if none of that is interesting to you, at least you can just have fun, um, play the game before lunch, and work up your appetite.

**[03:01](https://www.youtube.com/watch?v=grdoOC1BT1s&t=181s)** But, um, now we're gonna get going onto the real part. In 2026, a lot of you probably have either built something, um, like a little game, like a platformer game or a Tetris or something on Gemini.

**[03:18](https://www.youtube.com/watch?v=grdoOC1BT1s&t=198s)** If you have not, maybe your kids, your moms, your friends have built them, very ... Chances are it's, uh, very likely. And, um, initially it's very impressive 'cause within a couple prompt you're like, "Oh, here is a game.

**[03:31](https://www.youtube.com/watch?v=grdoOC1BT1s&t=211s)** I can, I can recognize this." And if you're lucky, it works out of the box, but not a guarantee. But, uh, the problem is that as time goes on, you would all see that the novelty kinda wears off, and a lot of what you prompt is the same.

**[03:46](https://www.youtube.com/watch?v=grdoOC1BT1s&t=226s)** If everybody says, "I want a little platformer game that looks like Mario," overall, they all kinda look similar, if they work at all. So after a while, it's like, "What's next?

**[03:56](https://www.youtube.com/watch?v=grdoOC1BT1s&t=236s)** This is cool." So that's, um ... Yeah, we're all moving a lot here. [laughs] So if people want to see what the text actually is, [laughs] it's good to just kinda not move for a while. [laughs]

**[04:09](https://www.youtube.com/watch?v=grdoOC1BT1s&t=249s)** But, uh, I don't know how many people are here. Actually, I'm not sure how many people are here, but a lot of people are controlling, so it's hard to, um, stabilize, which is a part of the game.

**[04:21](https://www.youtube.com/watch?v=grdoOC1BT1s&t=261s)** But the point here is that, um, everybody can build a game over the weekend, but what is the next thing, and why ... What does this mean really to the industry?

**[04:30](https://www.youtube.com/watch?v=grdoOC1BT1s&t=270s)** And, like, in our opinion, what this means is just a lot of people previously who wanted to build games but were gated by skill sets. For example, "I'm a coder, but I'm not an artist.

**[04:39](https://www.youtube.com/watch?v=grdoOC1BT1s&t=279s)** I cannot do 3D modeling. I cannot draw. I cannot get art." But now you can just use Nano Banana or Meshy or whatever else to get yourself unblocked. Um, same thing with artists who previously really want to build games, but maybe they don't have the coding skills, and so they have to wait for engineers, or they just

**[04:55](https://www.youtube.com/watch?v=grdoOC1BT1s&t=295s)** feel like that's not possible. For a set of people that really want to utilize this moment to build more games, the, the barriers are removed, but then that doesn't mean everybody can make a good game.

**[05:07](https://www.youtube.com/watch?v=grdoOC1BT1s&t=307s)** What will make a, what will separate a good game versus a bad game is still a lot of the typical stuff, and here we're gonna share with you some of the tips that we've learned in the last year working on AI game building, which is, uh, how do you stand out?

**[05:23](https://www.youtube.com/watch?v=grdoOC1BT1s&t=323s)** Um, I hope so far you're not too bored. How do you stand out? Um, there's a few things. Like, one is usually aesthetics, right? Like, after you prompt a few games, you just, you're not satisfied with, like, a little box that's purple next to a box that's green that shows, like, a platform.

**[05:40](https://www.youtube.com/watch?v=grdoOC1BT1s&t=340s)** There's a lot of art to that. There's also a lot of cohesion to the game you make between the UI and the stories and then art. Is, does it feel like one entity?

**[05:48](https://www.youtube.com/watch?v=grdoOC1BT1s&t=348s)** Does it feel like it's one, one lives in one universe? And then there's, uh, lots of, like, play tests and, like, the real people with real feedback will tell you what is good.

**[05:59](https://www.youtube.com/watch?v=grdoOC1BT1s&t=359s)** But, um, just gonna directly go to a video that maybe Dav- David can comment on what, what is the point of this video[upbeat music]

**[06:10](https://www.youtube.com/watch?v=grdoOC1BT1s&t=370s)** A video from, uh, one of our art directors that we work with, Dale, and he wanted to demonstrate here an example workflow that you could try out, which is really about using key art as a, an anchor for the LLM.

**[06:24](https://www.youtube.com/watch?v=grdoOC1BT1s&t=384s)** So, um, just like game development, you might have a stage where you're iterating and you come across like a, a concept that you really like. So same thing with the models.

**[06:35](https://www.youtube.com/watch?v=grdoOC1BT1s&t=395s)** You can use just a single key art image for game for inspiration. In this case, you can see the key art was, uh, lovely bear example. And the difference here is that you go from being able to, you know, um...

**[06:51](https://www.youtube.com/watch?v=grdoOC1BT1s&t=411s)** It, it basically anchors you on, um, having a, an image that you can use for the art style that you can then filter down to the assets that you can see here before.

**[07:03](https://www.youtube.com/watch?v=grdoOC1BT1s&t=423s)** But also, it can also help anchor on, you know, what the gameplay could be. So it actually holds a lot of information, and it's a very simple way to get started and allow for the, uh, LLM to have some cohesion throughout the sessions as well.

**[07:18](https://www.youtube.com/watch?v=grdoOC1BT1s&t=438s)** So yeah, that's just demonstrating that.

**[07:25](https://www.youtube.com/watch?v=grdoOC1BT1s&t=445s)** So this hopefully shows you that, um, what the difference between something you can prompt or your kids can prompt versus a professionally made game, and the distance is shortened by a lot because what David is saying, all the AI tools that can help you with that.

**[07:41](https://www.youtube.com/watch?v=grdoOC1BT1s&t=461s)** Um, but another-- Once you get to the basic level of like, okay, this looks like a decent game, one of the most important things is what will make your game stand out if every game looks polished?

**[07:54](https://www.youtube.com/watch?v=grdoOC1BT1s&t=474s)** What makes your game the best, not just better? And what makes it the best is the same as everybody now in the AI age would say, is the taste.

**[08:05](https://www.youtube.com/watch?v=grdoOC1BT1s&t=485s)** It-- What it really means to the games is that it's not that you delivered a game, but it's that you have the feel that this is a game humans would like, and which subset of the humans would like, and why they would have fun with that.

**[08:17](https://www.youtube.com/watch?v=grdoOC1BT1s&t=497s)** Like, what are, are they pursuing behind the scenes with these games? Um,

**[08:23](https://www.youtube.com/watch?v=grdoOC1BT1s&t=503s)** and then once you reach that level, you're like, "Ah, great, now I can make a game." Now, the problem is that not quite, because now there's introduction of new technology, runtime LLMs.

**[08:35](https://www.youtube.com/watch?v=grdoOC1BT1s&t=515s)** Um, what that means is that while you are playing the game, there is a libi- living entity, the runtime LLM, that is modifying, changing the game, directing the game in some way.

**[08:47](https://www.youtube.com/watch?v=grdoOC1BT1s&t=527s)** Here is another example of that. Would you like to comment on that? Our team built this, um, again, just over a couple of days, and this is a multiplayer game where each of the NPCs here is entirely driven by LLM.

**[09:03](https://www.youtube.com/watch?v=grdoOC1BT1s&t=543s)** So this is the part where the humans are setting up a competitive game. It's like four, four players playing against each other, and by specifying what the NPC should do, giving it a personality, maybe it's a thief, maybe it's very honorable, maybe it's very fast, uh, whatever personality it has.

**[09:20](https://www.youtube.com/watch?v=grdoOC1BT1s&t=560s)** Now the game is about to begin, and you will see these, uh, runtime LLMs independently making decisions, achieving the goal of this game, which is to get as ma- many cubes as possible.

**[09:31](https://www.youtube.com/watch?v=grdoOC1BT1s&t=571s)** But as you watch, you will see some of the NPCs will make decisions to steal other NPC's, um, cubes or block other NPCs, kick other NPCs. These are entirely not scripted.

**[09:42](https://www.youtube.com/watch?v=grdoOC1BT1s&t=582s)** These are runtime LLM-driven decision-making. So it just adds a lot of spice, a lot of, um, dyna- dynamicness to the games. Every game is unique. Every game is not repeatable.

**[09:55](https://www.youtube.com/watch?v=grdoOC1BT1s&t=595s)** And so that is a new form before the intro- introduction of AI in the last, let's say, eighteen months, which is now possible. So now we're sort of experimenting a lot with this genre of games

**[10:06](https://www.youtube.com/watch?v=grdoOC1BT1s&t=606s)** where you can see these NPCs starting to fight

**[10:10](https://www.youtube.com/watch?v=grdoOC1BT1s&t=610s)** with their personalities. You can obviously design the game to be more spicy, um, or more friendly, co-op or competitive.

**[10:32](https://www.youtube.com/watch?v=grdoOC1BT1s&t=632s)** And again, the point of these games is that they were previously not in the industry ma- It was just not possible to make them. But now the inference time is fast enough, the models are cheap enough for us to actually build these kind of games.

**[10:44](https://www.youtube.com/watch?v=grdoOC1BT1s&t=644s)** Again, built over a couple of days. So next, um, we're gonna share some learnings from us driving these teams in the last twelve years, uh, twelve months. Feels like twelve years [laughs].

**[10:57](https://www.youtube.com/watch?v=grdoOC1BT1s&t=657s)** Um, directing teams, um, across disciplines and what we've learned using AI tools and how does it change the game building experience. Um, briefly, the first thing it changes is in the past, building games are very expensive because it's a linear kind of process.

**[11:14](https://www.youtube.com/watch?v=grdoOC1BT1s&t=674s)** From one department to another, first you design and then you go to like art, then you go through modeling, potentially. You go through animations, you go through coding. But all of this is kind of like a linear waterfall model, and what that means is that once you commit to making a game, it's very hard to revisit the

**[11:31](https://www.youtube.com/watch?v=grdoOC1BT1s&t=691s)** decisions upstream. That's very, very costly. But nowadays, because of AI, we have achieved teams that are working in parallel, and updates and iterations on the games are achieved in hours, days, as opposed to months.

**[11:45](https://www.youtube.com/watch?v=grdoOC1BT1s&t=705s)** What this achieves is just that games are more fun because you have more playtest. You have more t- um, time to iterate on the game idea as opposed to just linearly executing, and this is a game changer.

**[11:59](https://www.youtube.com/watch?v=grdoOC1BT1s&t=719s)** And- The second thing that we've learned, uh, on, on top of the taste is just with LLMs, with, uh, runtime decision-making, it c- the... There's a game master that can help you make the game more personal, more interesting for you.

**[12:13](https://www.youtube.com/watch?v=grdoOC1BT1s&t=733s)** For example, for myself, I'm not very, um... I'm coordination challenged, so when I play games with my friends, I'm always... If it's co-op, I'm always the one that is, like, tanking the team.

**[12:22](https://www.youtube.com/watch?v=grdoOC1BT1s&t=742s)** And in the past, it just sometimes stops me because I feel like I'm just dragging the team behind. But if LLMs can adjust that for me, allow me to still play with my, my team and have fun, that is big win that, that previously was not possible.

**[12:37](https://www.youtube.com/watch?v=grdoOC1BT1s&t=757s)** Another learning is, as we previously said, runtime LLM is gonna be a game changer, but just like any piece of technology, the technology itself does not make the product better.

**[12:48](https://www.youtube.com/watch?v=grdoOC1BT1s&t=768s)** We are, just like a lot of the teams, still at early phases exploring how do you use runtime LLM. We imagine a lot of these kind of things like Star Trek, right?

**[12:57](https://www.youtube.com/watch?v=grdoOC1BT1s&t=777s)** You say, "Imagine in front of me there's a forest, and now I'm hunting bears," and it just suddenly happens. We do see that eventually becoming reality, but it's not currently the reality today.

**[13:09](https://www.youtube.com/watch?v=grdoOC1BT1s&t=789s)** So today, how do you use runtime LLMs to drive your game to be differentiating against other games is still something we're exploring, and a lot of people are very interested in this area.

**[13:21](https://www.youtube.com/watch?v=grdoOC1BT1s&t=801s)** But in general, there's lots of challenges. I think everybody, whether you're in the ga- game industry or other industry, what you do feel is that every day AI is changing what you are doing from the tools, from to your code base to what good looks like, and just keeping up with that has been very hard, very challenging,

**[13:39](https://www.youtube.com/watch?v=grdoOC1BT1s&t=819s)** um, but also very interesting. Um, if that's the kind of thing that you like, that's gonna take you a really long way. Um. [laughs]

**[13:50](https://www.youtube.com/watch?v=grdoOC1BT1s&t=830s)** It's refusing to talk to the NPC now.

**[13:53](https://www.youtube.com/watch?v=grdoOC1BT1s&t=833s)** Um, and the last bit I will talk about that's kind of technology driven is now we imagine we work at Meta. Like, Meta cares about being a platform of millions and millions of piece of co- gaming content that will come online, especially now that everybody can create.

**[14:09](https://www.youtube.com/watch?v=grdoOC1BT1s&t=849s)** One of the main challenges is just that through all of a- agentic systems from the front end where the user is prompting potentially to runtime, the LLM is making decision, like the game we showed, we showed before, to the platform.

**[14:23](https://www.youtube.com/watch?v=grdoOC1BT1s&t=863s)** Serving content, ranking content, delivering content. Through the whole platform, there's ag- a- agents and agentic systems at play. So that just means indeterminism throughout the whole stack, which is something that, as engineers, especially at scale, we are struggling a lot with in general, right?

**[14:40](https://www.youtube.com/watch?v=grdoOC1BT1s&t=880s)** Because we're used to thinking that you write code, you write test, stability, debugging against a set known, a, a known set of code base is what we call stability and scalability.

**[14:51](https://www.youtube.com/watch?v=grdoOC1BT1s&t=891s)** But now in these days, if your model is changing, model upgrades, if your prompt is changing, a lot of things can en- en- entirely throw off your system. So how do you even debug that?

**[15:02](https://www.youtube.com/watch?v=grdoOC1BT1s&t=902s)** How do you, um, engage with systems like that is still a challenge. But since we have only two minutes left and it's about lunchtime, let's say something like that is, uh, that inspires David and I on a daily basis is that this just means that for the whole gaming as a industry is being transformed tr- is being

**[15:20](https://www.youtube.com/watch?v=grdoOC1BT1s&t=920s)** transformed by AI, and we're at day zero. So for those of you who've read or seen Ready Player One, this is the moment where we think we're at the beginning where that OASIS can actually be a reality.

**[15:33](https://www.youtube.com/watch?v=grdoOC1BT1s&t=933s)** So if you wanna be part of that, you're going to... I do really hope you guys navigate to her, 'cause there's something very cool here if you navigate to her. [laughs]

**[15:42](https://www.youtube.com/watch?v=grdoOC1BT1s&t=942s)** Come on, please. [laughs] It's not happening. Oh, come on, please. Can we go to her?

**[15:50](https://www.youtube.com/watch?v=grdoOC1BT1s&t=950s)** Ah, yes. So I personally love Labubu. Um, so this is one of those personalization moments where with AI you can theme any game towards anything that you want. And for me, building this moment just means that you can create a universe of Labubus, and you can be any Labubu you want.

**[16:07](https://www.youtube.com/watch?v=grdoOC1BT1s&t=967s)** You can collect any Labubu you want. And last but not least, a little bit takeaway before lunch is whoever it is you are, maybe you never built a game, so then the, the task here for the takeaway for you is the weekend is coming.

**[16:22](https://www.youtube.com/watch?v=grdoOC1BT1s&t=982s)** You can just use any of your favorite models, maybe Gemini, Manus, whatever it is. Just try to prompt a very basic game like Tetris or, um, a infinite runner, something that you play, and just see what, what it does.

**[16:36](https://www.youtube.com/watch?v=grdoOC1BT1s&t=996s)** It's gonna fail. It's gonna d- b- bring you delight when it surprises you and it works really well. Or maybe you are the people that already went through that phase, and that's why you are in this talk, where you're like, "What is the next phase?"

**[16:47](https://www.youtube.com/watch?v=grdoOC1BT1s&t=1007s)** The next thing for, for you is probably something we mentioned prior, is to upgrade your game with art, with UI, with surprises so, so it doesn't feel like it's something that is prompted out of the gate.

**[16:59](https://www.youtube.com/watch?v=grdoOC1BT1s&t=1019s)** So you can up level there. But if you are beyond that as well, then if you're an engineer that cares about scalability, then think about tokens. How do you make sure creators, players, and platform with token economy are gonna be profitable?

**[17:13](https://www.youtube.com/watch?v=grdoOC1BT1s&t=1033s)** Um, and content safety is one of the bigger challenges, is how do you make sure with runtime LLM maybe potentially generating images and content, you know that the content is actually safe for your audience?

**[17:25](https://www.youtube.com/watch?v=grdoOC1BT1s&t=1045s)** There's a lot of open challenges there, whoever it is you are. And I'm in negative time. So thank you very much for being here from me and David. Thank you for, um, participating and working with the NPCs.

**[17:37](https://www.youtube.com/watch?v=grdoOC1BT1s&t=1057s)** Hopefully you had a little fun. Go to lunch. Thanks. [applause] [upbeat music]
