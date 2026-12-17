---
title: "On Curiosity — Sharif Shameem, Lexica"
video_id: "0F8mnGPUycY"
url: "https://www.youtube.com/watch?v=0F8mnGPUycY"
upload_date: "2025-07-19"
date_precision: "exact"
duration: "18:35"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3724
---

# On Curiosity — Sharif Shameem, Lexica

[Watch on YouTube](https://www.youtube.com/watch?v=0F8mnGPUycY) · uploaded 2025-07-19 · 18:35 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/0F8mnGPUycY-on-curiosity))

## Transcript

**[00:00](https://www.youtube.com/watch?v=0F8mnGPUycY&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=0F8mnGPUycY&t=15s)** Hey, everyone. Uh, my name is Sharif. I'll be talking to you about demos and why I think demos are probably the most important thing in the world right now.

**[00:24](https://www.youtube.com/watch?v=0F8mnGPUycY&t=24s)** Um, I'm the founder of Lexica. We're working on generative models, specifically image models. Um, but I kind of wanna just talk to you about something a bit more than just models themselves.

**[00:35](https://www.youtube.com/watch?v=0F8mnGPUycY&t=35s)** Um, even more than demos, I kind of just wanna talk to you about curiosity. Um, there was a famous [REDACTED:origin] mathematician, Poincaré. He said, "At the moment when I put my foot on the step, the idea came to me."

**[00:48](https://www.youtube.com/watch?v=0F8mnGPUycY&t=48s)** He was working on this really, really esoteric field of mathematics called Fuchsian functions, um, and he was stuck on this problem for weeks at a time. He didn't really know how to make any progress at all.

**[00:57](https://www.youtube.com/watch?v=0F8mnGPUycY&t=57s)** And he was boarding a bus one day, and suddenly it kind of just all came to him. He went from not knowing at all to having a full understanding of the problem.

**[01:05](https://www.youtube.com/watch?v=0F8mnGPUycY&t=65s)** Uh, he said something along the lines of, "The role of this unconscious work in mathematical invention appears to me as incontestable." Um, I'm gonna make one main argument to you guys today, and that's going to be that curiosity is the main force for how we pull ideas from the future into the present.

**[01:23](https://www.youtube.com/watch?v=0F8mnGPUycY&t=83s)** Um, and when we have these subconscious patterns that our brains recognize, they kind of surface as a feeling, and this feeling is what we know as curiosity.

**[01:34](https://www.youtube.com/watch?v=0F8mnGPUycY&t=94s)** So I'm gonna present you with a few demos I've worked on over the years. Um, and they've each followed a specific pattern where initially I had this really great idea.

**[01:43](https://www.youtube.com/watch?v=0F8mnGPUycY&t=103s)** I thought it was fantastic, that it was gonna change everything. And then you kind of get to implementing the specific idea, and you realize it's actually not possible at all.

**[01:51](https://www.youtube.com/watch?v=0F8mnGPUycY&t=111s)** And then, like, through sheer effort and, like, determination, you somehow find a way to make things work, even though you're working with models that have maybe a context length of, like, two thousand tokens.

**[02:00](https://www.youtube.com/watch?v=0F8mnGPUycY&t=120s)** Uh, then once you get it working, you feel this, like, really good sense of pride and joy. Um, and I think the most important thing about good demos is that, um, they're kind of a way of exploring what's possible with these models.

**[02:12](https://www.youtube.com/watch?v=0F8mnGPUycY&t=132s)** I'm c-- I kind of see these models as not necessarily things you can kind of understand fully without interacting with them. And I think the way you can best interact with them is by making really, really interesting demos.

**[02:23](https://www.youtube.com/watch?v=0F8mnGPUycY&t=143s)** And, uh, the way you make interesting demos is just by following your curiosity.

**[02:29](https://www.youtube.com/watch?v=0F8mnGPUycY&t=149s)** So this is from 2020. This was when GPT-3 was released. Um, this was pretty mind-blowing for me, and I was surprised no one was really talking about this. Uh, GPT-3, for those of you who remember, had a context length of two thousand tokens.

**[02:44](https://www.youtube.com/watch?v=0F8mnGPUycY&t=164s)** Uh, it cost, I think, seventy-five dollars per million output tokens. Um, and yeah, you had to get specific permissions from OpenAI before you shared anything about the model. Uh, you couldn't ship a chat app because that violated their terms of service, but it was a really magical time.

**[03:00](https://www.youtube.com/watch?v=0F8mnGPUycY&t=180s)** Uh, it felt like you had this new tool in this, like, in this toolkit of computing, and you could do so many things with it. And I think what was really important about this demo is that it inspired people that you could actually do things with software.

**[03:13](https://www.youtube.com/watch?v=0F8mnGPUycY&t=193s)** Um, I think the way you get really impressive ideas is actually not by doing anything special. I think each person has their own unique kind of context window, the things you've seen and experienced, and I just so happened to watch a talk by Brett Victor before making this where, um, he came up with this principle that creators

**[03:31](https://www.youtube.com/watch?v=0F8mnGPUycY&t=211s)** need immediate feedback with what they're creating. And I was really tired of copy and pasting code into my editor and then compiling it and then, like, running it and see what would happen.

**[03:40](https://www.youtube.com/watch?v=0F8mnGPUycY&t=220s)** So I decided to just put, like, a JSX compiler in the browser, and it just felt different. It felt kind of magical in a way. Um, and now today, like, Claude system prompt is twenty-five thousand tokens, which is kind of funny.

**[03:54](https://www.youtube.com/watch?v=0F8mnGPUycY&t=234s)** Here's another similar demo. This one's a bit more interactive, so you can kind of describe what you want and then... Uh, because the context windows were so small, it, it couldn't actually generate the entire application in a single prompt.

**[04:06](https://www.youtube.com/watch?v=0F8mnGPUycY&t=246s)** Uh, you actually had to do three parallel prompts and then join them in the background. Uh, this is really simple, just asking for a Google homepage, and then it generates three different components for it.

**[04:15](https://www.youtube.com/watch?v=0F8mnGPUycY&t=255s)** Um, but yeah, this is just, I think, one of the ways you can express your curiosity. Uh, you kind of look at the world around you and what you've experienced, and you kind of synthesize new ideas, and you get this subconscious feeling pulling you in a direction.

**[04:29](https://www.youtube.com/watch?v=0F8mnGPUycY&t=269s)** And I think the demo is the best way to kind of express that feeling to the world.

**[04:34](https://www.youtube.com/watch?v=0F8mnGPUycY&t=274s)** Um, here's another more interesting one. This was 2021. I think the context length's now expanded from two thousand tokens to about four thousand tokens, so we could do a bit more with this.

**[04:43](https://www.youtube.com/watch?v=0F8mnGPUycY&t=283s)** Um, I was kind of curious if these models had any sense of agency, so I decided to give it a really simple objective of buying me AirPods in Chrome.

**[04:52](https://www.youtube.com/watch?v=0F8mnGPUycY&t=292s)** And, uh, if you were to just dump a web page into the browser, into the context window, it just wouldn't work. Like, the walmart.com shopping page would be, like, twenty-four thousand tokens.

**[05:01](https://www.youtube.com/watch?v=0F8mnGPUycY&t=301s)** It was just impossible. Uh, so I was actually a bit frustrated that I couldn't get it to work for a few days. Uh, so I wrote a custom HTML parser that would parse a web page into its core essence, which was able to fit it into the tiny context window of GPT-3 in 2021.

**[05:15](https://www.youtube.com/watch?v=0F8mnGPUycY&t=315s)** Uh, it definitely failed spectacularly. It got distracted with the terms of service. Uh, but I think it was more so just interesting that we discovered that these models pre-trained on web text had this sense of agency kind of internal in their weights.

**[05:29](https://www.youtube.com/watch?v=0F8mnGPUycY&t=329s)** Uh, we kind of take that for granted now, but 2021 was a very different time.

**[05:35](https://www.youtube.com/watch?v=0F8mnGPUycY&t=335s)** Here's a more recent demo from a friend of mine, Farza. Uh, he's using Gemini 2.5 Pro here today, so we're still discovering new capabilities. Here, he's making a basketball shot tracker where he's just putting in a video of him playing basketball, asking it to provide feedback as if Michael Jordan was watching his gameplay.

**[05:51](https://www.youtube.com/watch?v=0F8mnGPUycY&t=351s)** And I think this is a really great demo because it inspires people to realize that you can actually make video-first experiences with Gemini 2.5 Pro. Uh, before this, it was kind of like, oh, you can have it watch your screen, and it'll give you feedback on your code.

**[06:04](https://www.youtube.com/watch?v=0F8mnGPUycY&t=364s)** But there's so much more we can do, and I think one of the main reasons I find demos really, really interesting is that they inspire possibility. Um, so much so that There's probably so much low-hanging fruit today in these models that if you were to halt all capabilities, if you kept all the weights frozen, didn't do a

**[06:20](https://www.youtube.com/watch?v=0F8mnGPUycY&t=380s)** single backpropagation, I think you could build really amazing products for the next 10 years keeping everything constant. Um, and I think the way you do that is just by building these demos and following your curiosity.

**[06:33](https://www.youtube.com/watch?v=0F8mnGPUycY&t=393s)** So I have this really famous quote by Richard Hamming where he says, "In science, if you know what you're doing, you should not be doing it. Engineering, if you don't know what you're doing, you should not be doing it."

**[06:42](https://www.youtube.com/watch?v=0F8mnGPUycY&t=402s)** So traditional engineering is very teleological. It's very goal-oriented, very purpose-driven. Um, but I think AI engineering is a bit different. I think AI engineering is actually a bit more ki- It's, it's a bit closer to excavating.

**[06:56](https://www.youtube.com/watch?v=0F8mnGPUycY&t=416s)** You're looking for new capabilities hidden within these models, and your toolkit is a demo. Uh, it-- Your curiosity is kind of your flashlight guiding you to where the interesting bits of the models are.

**[07:06](https://www.youtube.com/watch?v=0F8mnGPUycY&t=426s)** And the way you kind of discover what's possible is just by making things. Um, and what's really, really interesting is that even the researchers today at labs like OpenAI and Anthropic actually don't have a full understanding of the capabilities of these models.

**[07:19](https://www.youtube.com/watch?v=0F8mnGPUycY&t=439s)** Um, I've had OpenAI researchers show me or tell me that they didn't even know GPT-3 could do this, uh, could browse the web or that it could generate fully functioning React components, which was pretty interesting.

**[07:32](https://www.youtube.com/watch?v=0F8mnGPUycY&t=452s)** Um, this is pretty funny. Uh, Charles Darwin was famous for coming, coming up with the theory of evolution, but little-known fact, he actually spent eight years studying barnacles, like the things on the sides of ships and piers and docks.

**[07:46](https://www.youtube.com/watch?v=0F8mnGPUycY&t=466s)** Uh, he spent, he spent eight years studying barnacles, so much so that people thought he was going crazy, uh, before he published Evolution. Um, in the moment, you wouldn't have known that it was important though, but the barnacle studying taught him that evolution was correct and it was kind of indisputable evidence for his theory.

**[08:03](https://www.youtube.com/watch?v=0F8mnGPUycY&t=483s)** Um, in the moment, you actually don't know what is actually work versus play. Uh, what you're doing might feel like it's useless. It might feel like it's leading nowhere.

**[08:12](https://www.youtube.com/watch?v=0F8mnGPUycY&t=492s)** Um, but sometimes you need to study barnacles for eight years before you can publish Evolution.

**[08:19](https://www.youtube.com/watch?v=0F8mnGPUycY&t=499s)** So I think we're in this really strange moment right now in 2025. Uh, these models can do amazing things. There's tons of them. Their context windows have now expanded from two thousand to maybe a million tokens or so.

**[08:30](https://www.youtube.com/watch?v=0F8mnGPUycY&t=510s)** Um, and I think demos are the way we explore what's possible. It's the way we s- w-we expand the search space and kind of see what we can do with these capabilities.

**[08:40](https://www.youtube.com/watch?v=0F8mnGPUycY&t=520s)** Um, and I think it's not something you can predict ahead of time. It's kind of like crossing a foggy pond. Uh, you kind of take one stone. You kind of step on a stone and then see where it leads.

**[08:50](https://www.youtube.com/watch?v=0F8mnGPUycY&t=530s)** If it leads somewhere interesting, you can keep going, but if it doesn't, you can always backtrack and go a different way. You'll never be able to plan your route across the pond, uh, ahead of time.

**[08:58](https://www.youtube.com/watch?v=0F8mnGPUycY&t=538s)** You just kind of have to take the first step.

**[09:02](https://www.youtube.com/watch?v=0F8mnGPUycY&t=542s)** I came across this really interesting tweet, um, and I really like it. It's because Anthropic really markets Claude as kind of a coding model or like a general reasoning model.

**[09:12](https://www.youtube.com/watch?v=0F8mnGPUycY&t=552s)** But it's like trying to sell an intergalactic spaceship as a toaster because one of its surfaces gets hot every once in a while. And I think this is a really, really good way of thinking of these models.

**[09:20](https://www.youtube.com/watch?v=0F8mnGPUycY&t=560s)** There are so much capabilities latent in them that, uh, we kind of only focus on the immediate and the obvious. But good demos reveal really interesting capabilities, uh, mainly through exploration and play.

**[09:32](https://www.youtube.com/watch?v=0F8mnGPUycY&t=572s)** And I think uncertainty is at the core of being an AI engineer. If you know what you're doing, you're kind of doing it wrong. And I think if you're uncertain and you're kind of just exploring, uh, you'll, you'll lead down interesting-- you'll find yourself being led down interesting paths.

**[09:46](https://www.youtube.com/watch?v=0F8mnGPUycY&t=586s)** Um, yeah, and subconsciously, you notice these patterns because you've worked with things that no one else has worked with before. Uh, your life is unique to you, your context window is unique to you, and no one else has that same shared context window.

**[09:59](https://www.youtube.com/watch?v=0F8mnGPUycY&t=599s)** So when you come across an idea in your head, oftentimes you're one of the only people to ever have that idea, and I think you'd be doing yourself a great injustice if you never actually tried to make that idea a reality.

**[10:14](https://www.youtube.com/watch?v=0F8mnGPUycY&t=614s)** So I'm gonna close with this slide. Um, one of the greatest computing papers ever written was "[REDACTED:gender]-Machine Symbiosis" by [REDACTED:username] in the 1960s. And the epitome of technology at the time were vacuum tube computers and punch cards.

**[10:29](https://www.youtube.com/watch?v=0F8mnGPUycY&t=629s)** Uh, if you wanted to write a program, it would probably take a few hours, maybe even days to run. Um, meanwhile, today we have Claude Opus 4 on our computers.

**[10:37](https://www.youtube.com/watch?v=0F8mnGPUycY&t=637s)** It's actually kind of insane, and I think [REDACTED:username] genuinely would have killed someone to have an hour with the tools we have today. Um, and like, I'm not even joking.

**[10:46](https://www.youtube.com/watch?v=0F8mnGPUycY&t=646s)** I think it's kind of important, so much so that I feel like today we have a moral obligation to do him justice and everyone else in the field that came before us.

**[10:56](https://www.youtube.com/watch?v=0F8mnGPUycY&t=656s)** Uh, not only to just follow your curiosity, but to share what you explore with the world. Um, because by sharing your demos, you kind of share what's possible with these models.

**[11:04](https://www.youtube.com/watch?v=0F8mnGPUycY&t=664s)** And I think that's how we move the field forward. And, um, yeah, that's, that's really it. Your unique perspective shouldn't be wasted, and I think you have a moral responsibility to share them with the world.

**[11:15](https://www.youtube.com/watch?v=0F8mnGPUycY&t=675s)** Thank you. [audience applauding]

**[11:19](https://www.youtube.com/watch?v=0F8mnGPUycY&t=679s)** All right. We've got some time for questions. Does anybody have any?

**[11:29](https://www.youtube.com/watch?v=0F8mnGPUycY&t=689s)** None?

**[11:30](https://www.youtube.com/watch?v=0F8mnGPUycY&t=690s)** Cool. Thank you, guys.

**[11:31](https://www.youtube.com/watch?v=0F8mnGPUycY&t=691s)** [REDACTED:gender].

**[11:31](https://www.youtube.com/watch?v=0F8mnGPUycY&t=691s)** Appreciate it.

**[11:32](https://www.youtube.com/watch?v=0F8mnGPUycY&t=692s)** We're doing really good for time. I was gonna ask you if you had like other demos that you wanted to show us because the... I, I liked seeing the 2020 versions of things.

**[11:40](https://www.youtube.com/watch?v=0F8mnGPUycY&t=700s)** I have a few more actually. Do you want me to pull them up?

**[11:41](https://www.youtube.com/watch?v=0F8mnGPUycY&t=701s)** We've got eight minutes.

**[11:42](https://www.youtube.com/watch?v=0F8mnGPUycY&t=702s)** All right. Let's do it.

**[11:43](https://www.youtube.com/watch?v=0F8mnGPUycY&t=703s)** You might as well. [chuckles] As long as they don't use Wi-Fi because apparently that's the running joke of this conference. [laughs]

**[11:50](https://www.youtube.com/watch?v=0F8mnGPUycY&t=710s)** I'm-- I think I might have a few downloaded. Let me check.

**[11:56](https://www.youtube.com/watch?v=0F8mnGPUycY&t=716s)** For the people in the room, I did try that basketball one, except I tried to apply it to running and it works really well. And it pretty much gave the same feedback that my $600 a month running coach would give me. [chuckles]

**[12:07](https://www.youtube.com/watch?v=0F8mnGPUycY&t=727s)** Oh, wow.

**[12:07](https://www.youtube.com/watch?v=0F8mnGPUycY&t=727s)** And I thought, "Wait, I think I can cancel this."

**[12:09](https://www.youtube.com/watch?v=0F8mnGPUycY&t=729s)** Did it give you like pretty good advice on your gait?

**[12:11](https://www.youtube.com/watch?v=0F8mnGPUycY&t=731s)** It, it gave me not, not just the gait per step And so that's something that my coach would never able, be able to do. What I couldn't get to figure out is, um, how it had the little arrow on top of the head, but if I had 20 more minutes, I probably could-

**[12:24](https://www.youtube.com/watch?v=0F8mnGPUycY&t=744s)** Yeah. Here's a pretty cool demo I think was also from 2020. Um,

**[12:28](https://www.youtube.com/watch?v=0F8mnGPUycY&t=748s)** let's see if it's playing. No, it's not. Let me... Oh, it is. Um, yeah, this was about a few weeks after the GPT-3 API came out, and I think, uh, the way I came across the API was really funny.

**[12:39](https://www.youtube.com/watch?v=0F8mnGPUycY&t=759s)** Uh, someone had said to me, "You have to try this out. OpenAI has created AGI and it's here available today, and no one's really talking about it." And I was like, "Okay, let's see what this is about."

**[12:48](https://www.youtube.com/watch?v=0F8mnGPUycY&t=768s)** Um, and I, I quickly realized it could actually write code, but writing code in the text interface was not really the best way to do it. Uh, so you actually hook it up to an API, put a compiler in the browser, and you get this, like, nice back-and-forth visual interface.

**[13:02](https://www.youtube.com/watch?v=0F8mnGPUycY&t=782s)** We kind of take this for granted for today with tools like Cursor, where you can kind of like chat with your code in the sidebar. But, uh, in 2020, this felt really, really different than what anything was possible.

**[13:10](https://www.youtube.com/watch?v=0F8mnGPUycY&t=790s)** Um, here I'm, like, working on a, like a really, really basic, like, banking app where you just ask it to add $3 or subtract another $5. Uh, and it was pretty funny because, like, the bugs were really bad.

**[13:21](https://www.youtube.com/watch?v=0F8mnGPUycY&t=801s)** You could actually-- There was a button where you could give away all your money, and if you were in debt, it would just, like, negate it and make you, make your balance go to zero again.

**[13:29](https://www.youtube.com/watch?v=0F8mnGPUycY&t=809s)** Um, but this really was, I think, the start of vibe coding, and it really inspired a lot of people to take these models not only as, like, language models, but kind of reasoning engines.

**[13:38](https://www.youtube.com/watch?v=0F8mnGPUycY&t=818s)** Um, yeah, and I think, I think, um, the way to think about these models is really that. Like, they're these really, really intelligent, in a way, beings, which sounds kind of weird to say out loud, but that's like the mental model I have for them.

**[13:50](https://www.youtube.com/watch?v=0F8mnGPUycY&t=830s)** And you kind of hook them up to these different apparatuses, and they can kind of work them, and you kind of like instill these tools with a sense of, like, uh, purpose and agency.

**[13:59](https://www.youtube.com/watch?v=0F8mnGPUycY&t=839s)** Um, yeah, I, I really just hope a lot more people are inspired to work on demos because the capabilities we have today are really impressive, and you'd be really doing a disservice by not just, like, building something really fun and simple and sharing it with the world.

**[14:11](https://www.youtube.com/watch?v=0F8mnGPUycY&t=851s)** Yeah.

**[14:12](https://www.youtube.com/watch?v=0F8mnGPUycY&t=852s)** Sorry, we have a question over there.

**[14:13](https://www.youtube.com/watch?v=0F8mnGPUycY&t=853s)** Yeah. When you discovered GPT-3 in 2020, was it the base model or- Yes, it was the base model. Uh, we didn't have an in- we didn't have an instruct model until about a year later.

**[14:23](https://www.youtube.com/watch?v=0F8mnGPUycY&t=863s)** Um, so what w- it was essentially similar to base models we have today, where you give it a prefix and it just completes it. So you, you prompt engineer it with a few examples, and that's usually good enough.

**[14:35](https://www.youtube.com/watch?v=0F8mnGPUycY&t=875s)** Any other demos you got there? [laughs]

**[14:37](https://www.youtube.com/watch?v=0F8mnGPUycY&t=877s)** Uh, I can, I can go into the archive, but-

**[14:39](https://www.youtube.com/watch?v=0F8mnGPUycY&t=879s)** Do you want to go through your entire desktop while you're at it? [laughs]

**[14:43](https://www.youtube.com/watch?v=0F8mnGPUycY&t=883s)** Let me close this one. Uh, I, I have a few, but I, I don't know... Do we have time? We have five minutes.

**[14:51](https://www.youtube.com/watch?v=0F8mnGPUycY&t=891s)** You got five minutes.

**[14:51](https://www.youtube.com/watch?v=0F8mnGPUycY&t=891s)** Let's see if I can find anything. Um,

**[14:55](https://www.youtube.com/watch?v=0F8mnGPUycY&t=895s)** okay. Let, let me try something really quick.

**[15:11](https://www.youtube.com/watch?v=0F8mnGPUycY&t=911s)** I have a high-

**[15:13](https://www.youtube.com/watch?v=0F8mnGPUycY&t=913s)** Yeah, sure

**[15:15](https://www.youtube.com/watch?v=0F8mnGPUycY&t=915s)** ... 'cause, um, this might be the first time I've come to a conference where the subconscious is mentioned in a talk, which I found just glorious. [laughs] Um, how did the concept or what was your thought process that led up to a presentation like this?

**[15:32](https://www.youtube.com/watch?v=0F8mnGPUycY&t=932s)** 'Cause personally, I've never thought, uh, about doing demos as a moral obligation. I'm like, "Now do it. Okay." But maybe you could tell us, like, how this came to be.

**[15:44](https://www.youtube.com/watch?v=0F8mnGPUycY&t=944s)** Sure, yeah. I think, um, a lot of it was just kind of introspecting on why I made these demos in the first place. Um, a large part of it came from a sense of frustration that we have these really powerful models today and no one really knows what they're capable of doing.

**[15:57](https://www.youtube.com/watch?v=0F8mnGPUycY&t=957s)** Um, and I think I examined it a bit further, and it did feel like a sense of moral obligation. Uh, you have these pioneers of computing, uh, from the '60s and '70s and '80s, like [REDACTED:username] and Alan Kay and whatnot, and they came up with these grand ideas, uh, with the computers they had available to them.

**[16:16](https://www.youtube.com/watch?v=0F8mnGPUycY&t=976s)** They just couldn't make it possible. And I look at what we have today, and it's kind of like we're spoiled by so many amazing pieces of technology, and we're kind of just making the same things all over again.

**[16:27](https://www.youtube.com/watch?v=0F8mnGPUycY&t=987s)** Uh, but really, I think if you look back at, like, what people were writing about in the '60s and '70s, there is a whole goldmine of ideas there that we can revisit and actually make possible today.

**[16:37](https://www.youtube.com/watch?v=0F8mnGPUycY&t=997s)** Um, in the, uh, [REDACTED:gender]-Computer... [REDACTED:gender]-Machine Symbiosis paper, [REDACTED:username] talks about an assistant that knows everything you're working on and has, like, perfect context and can help you with anything immediately.

**[16:47](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1007s)** Um, and here we have, like, ChatGPT, where every time you want to talk to it, you press New Chat, and it has no memory of what you've talked about beforehand, minus like a few basic facts.

**[16:55](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1015s)** Um, and I think it's really just, it really boils down to wanting to, uh, kind of do the ideas that these pioneers came up with justice beforehand.

**[17:09](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1029s)** Well, you're inspiring.

**[17:10](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1030s)** Thank you.

**[17:12](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1032s)** You have three minutes, so did you have something loaded up?

**[17:14](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1034s)** I'm, I'm looking. [laughs] Um, um, yeah, this was an old GPT-3 demo where the idea was: How do you get these models to solve very large and ambitious problems? It was called Multivac, and the idea was you can't really fit everything into a 2,000 context window, uh, 2,000 token context window.

**[17:31](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1051s)** So what you do is you es- you essentially break down the problems into more digestible sub-problems, and you have this kind of visual interface to help you see where things are going.

**[17:40](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1060s)** So you can give it some really ambitious problem, like how do you solve climate change? And it might come up with things like convince more people to go vegetarian or build climate, or, uh, build wind turbines and, like, install more solar panels.

**[17:50](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1070s)** And then you can click on each of the sub-ideas, and it kind of breaks it down even further. Um, yeah, I, I think one of the core ideas behind this was like these models are a lot more than just text completion models, but I think they can be useful as, like, very helpful reasoning assistants, uh, specifically at

**[18:05](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1085s)** solving big problems. Uh, so much so that they could come up with ideas on their own one day and hopefully be really useful thought partners.

**[18:14](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1094s)** Yeah, I mean, looking at it now, it's pretty rudimentary, but I... Maybe someone should make a new version of this with, like, Opus Max. [laughs] That'd be sick. Yeah. I mean, someone here should do it.

**[18:25](https://www.youtube.com/watch?v=0F8mnGPUycY&t=1105s)** I think that'd be pretty cool. [laughs] Um, yeah, that's about it, guys. Thanks. [upbeat music]
