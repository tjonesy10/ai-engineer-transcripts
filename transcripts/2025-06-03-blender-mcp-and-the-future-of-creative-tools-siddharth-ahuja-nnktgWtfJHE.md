---
title: "Blender MCP and The Future Of Creative Tools - Siddharth Ahuja"
video_id: "nnktgWtfJHE"
url: "https://www.youtube.com/watch?v=nnktgWtfJHE"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "16:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2923
---

# Blender MCP and The Future Of Creative Tools - Siddharth Ahuja

[Watch on YouTube](https://www.youtube.com/watch?v=nnktgWtfJHE) · uploaded 2025-06-03 · 16:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/nnktgWtfJHE-blender-mcp-future-creative-tools))

## Transcript

**[00:01](https://www.youtube.com/watch?v=nnktgWtfJHE&t=1s)** Hey everyone, this is Siddharth. Welcome to my talk about the Blender MCP. Uh, for those of you who don't know what Blender is or MCP is, I'm going to go through it in a bit.

**[00:09](https://www.youtube.com/watch?v=nnktgWtfJHE&t=9s)** But I'm gonna talk about how my experience was building this, what I learned, and where I see it going forward, uh, especially for more creative tools even outside of Blender.

**[00:20](https://www.youtube.com/watch?v=nnktgWtfJHE&t=20s)** So maybe a little bit about me before we start. I've been a designer and an engineer for about eight years now. I just like tinkering with stuff. I ran my own product studio for a while, and this Blender MCP was a result of some experimentation.

**[00:35](https://www.youtube.com/watch?v=nnktgWtfJHE&t=35s)** Um, just... but just before we jump into it, you know, a lot of you might be asking: What is Blender? So Blender is just a 3D tool. Think of it as a generalist 3D tool.

**[00:44](https://www.youtube.com/watch?v=nnktgWtfJHE&t=44s)** You can import assets, you can animate them, you can export them out to like a game engine, so you can do all sorts of stuff in Blender. You can create art, right?

**[00:54](https://www.youtube.com/watch?v=nnktgWtfJHE&t=54s)** And the UI kind of looks like this. It's pretty complex if you see all the different tabs everywhere. Uh, on the top over here, there's a bunch of things.

**[01:03](https://www.youtube.com/watch?v=nnktgWtfJHE&t=63s)** On the right over here, there's a bunch of things. Each of these has like 10 tabs inside it. So it gets pretty complex, which is the reason I myself could never be a good 3D artist. [chuckles]

**[01:14](https://www.youtube.com/watch?v=nnktgWtfJHE&t=74s)** I was too lazy to go through all of these different tabs. And, uh, uh, I, I guess that was kind of my motivation when I saw MCP and, uh, I saw that MCP could let your LLM talk to any tool.

**[01:28](https://www.youtube.com/watch?v=nnktgWtfJHE&t=88s)** My first response was, "Oh, wait, will this make Blender easier?" You know, will this make a historically complex tool easy to use? And so just to give you an idea of how it used to be or even still is, it takes five hours to build this donut, and this is a very classic beginner's course that even I

**[01:47](https://www.youtube.com/watch?v=nnktgWtfJHE&t=107s)** did. But, uh, th- this is the status quo, right? It takes five hours to go through this and build a donut, and it should not be this hard, right?

**[01:57](https://www.youtube.com/watch?v=nnktgWtfJHE&t=117s)** And so the whole idea behind Blender MCP, uh, is, is essentially to let your LLM, like Claude or ChatGPT or whatever, right? Let them talk to Blender, which is a complex tool, and let the LLM control Blender so that it can make 3D scenes for you, and you just have to prompt.

**[02:15](https://www.youtube.com/watch?v=nnktgWtfJHE&t=135s)** So in this example, this is a demo I posted. Essentially, I'm just saying, "Make a dragon," right? "Have it guard a pot of gold," and let's see what it does.

**[02:44](https://www.youtube.com/watch?v=nnktgWtfJHE&t=164s)** Right. So you can see it kind of gets the brief, [chuckles] but also not the best. But it, it made an isometric room. It has a dragon. It kind of gave it wings.

**[02:53](https://www.youtube.com/watch?v=nnktgWtfJHE&t=173s)** There's a pot of gold. It, it made it in what? I think about five minutes. I would have taken a lot longer to do something like this, to be honest.

**[03:03](https://www.youtube.com/watch?v=nnktgWtfJHE&t=183s)** Uh, so this is, this is where I think I'm gonna talk about a little bit more. So Blender MCP launched to about 11 and a half thousand stars on GitHub at this moment.

**[03:13](https://www.youtube.com/watch?v=nnktgWtfJHE&t=193s)** Uh, and it has almost, I think, way more than 160k plus downloads. A lot of people have used it. A lot of people have built on top of it, and I'll show some examples in a bit.

**[03:25](https://www.youtube.com/watch?v=nnktgWtfJHE&t=205s)** But how, how does it work exactly, right? So it's actually way more straightforward [chuckles] than it seems.

**[03:32](https://www.youtube.com/watch?v=nnktgWtfJHE&t=212s)** So it's just essentially your client, which is Claude or Cursor or whatever, it connects to Blender through the MCP protocol, right? If you haven't seen what an MCP is, I feel like a lot of people are...

**[03:45](https://www.youtube.com/watch?v=nnktgWtfJHE&t=225s)** have been talking about it even in this conference itself. But it helps you. It's just a standardized protocol that allows Blender to show to the client, "Oh, this is what I can do."

**[03:56](https://www.youtube.com/watch?v=nnktgWtfJHE&t=236s)** Like, so that's the tools part of the MCP that, "Oh, these are the tools I have, and this is what I can do." And so the LLM understands that and then uses those tools.

**[04:04](https://www.youtube.com/watch?v=nnktgWtfJHE&t=244s)** So how it uses those tools is in Blender, there's an add-on that I've made, uh, to execute the scripts that the LLM tells it to. So for example, Claude will say, "Make a dragon," and it will call the exact right tools to make those...

**[04:19](https://www.youtube.com/watch?v=nnktgWtfJHE&t=259s)** make that dragon in Blender. Another big part of it is the assets, right? So the industry standard like Rodin, which is an AI-generated asset, Sketchfab and Poly Haven, things like that are now connected to the LLM, and that can basically now seamlessly, if you write a prompt to generate an asset inside Blender, it can just do that,

**[04:39](https://www.youtube.com/watch?v=nnktgWtfJHE&t=279s)** right? So the client does all the heavy lifting, essentially. Yeah. So I think Blender is a pretty big part. I think this reason this is possible in the first place is because Blender has scripting, right?

**[04:50](https://www.youtube.com/watch?v=nnktgWtfJHE&t=290s)** So code can be executed inside Blender, which is a big part. Blender is pretty flexible with also downloading assets and importing, and so that makes the life like much easier, honestly.

**[05:02](https://www.youtube.com/watch?v=nnktgWtfJHE&t=302s)** With assets, yeah, I think the cool thing here is that this is just the start, but clients can connect to any API. So for example, right now, you can write any prompt you want, and it will get the right asset for you.

**[05:14](https://www.youtube.com/watch?v=nnktgWtfJHE&t=314s)** You can say, "I want a zombie," and it'll get the right asset for you, AI-generated on the spot. You can describe it however you want. And then the client is kind of the orchestrator, right?

**[05:25](https://www.youtube.com/watch?v=nnktgWtfJHE&t=325s)** So the cool thing about this is I think that you can use it in any tool you want. You know, it could be Claude, it could be Cursor, it could be Windsurf, LangChain, whatever you like.

**[05:35](https://www.youtube.com/watch?v=nnktgWtfJHE&t=335s)** Uh, and you can use any language model you want with it, right? You can use, uh, uh, Claude and ChatGPT and Gemini and whatever you like. So I think this is how it broadly functions together.

**[05:47](https://www.youtube.com/watch?v=nnktgWtfJHE&t=347s)** If you want more detail, there's al- always the GitHub. But, uh, I think some learnings while I was making this was that a tool with scripting can remove a lot of the heavy lifting.

**[05:58](https://www.youtube.com/watch?v=nnktgWtfJHE&t=358s)** Like I mentioned, the Blender thing, right? Because Claude is good at writing code, it can very easily translate it to Blender, and Blender can execute that code. And that can be for modeling, for getting the right assets, anything.

**[06:12](https://www.youtube.com/watch?v=nnktgWtfJHE&t=372s)** Um, the second part I learned was that MCPs get really confused with tools. So, uh, I learned this the hard way where, where I had to refactor the Blender MCP quite a few times because I had about, I think, 14 or 15 tools, and it kept getting confused on what to use.

**[06:28](https://www.youtube.com/watch?v=nnktgWtfJHE&t=388s)** So tools can be something like create a cube, create a sphere, execute code, uh, get this asset from Rodin, for example, right? So how does it know which one to choose?

**[06:39](https://www.youtube.com/watch?v=nnktgWtfJHE&t=399s)** Because it's a little bit non-deterministic, right? So in that case, it's always better to kind of keep the end user experience in mind and making sure it's really lean and every single tool is different from each other so that Claude knows exactly which tool to pick.

**[06:56](https://www.youtube.com/watch?v=nnktgWtfJHE&t=416s)** Um, and a good segue from that is don't bloat the UX just because you can. I think this is more a learning from making it open source, which is just be-- I think there's a lot of features that can be added, but I think the reason Blender MCP works is because lean and a bit of a generalist

**[07:13](https://www.youtube.com/watch?v=nnktgWtfJHE&t=433s)** tool, so it can get a lot done. And another learning has been that the models do get better, the underlying models. So while 3D models aren't great yet, and LLMs have a very poor understanding of 3D in general, they're getting way better.

**[07:28](https://www.youtube.com/watch?v=nnktgWtfJHE&t=448s)** So even in the time I released it to the time it was out, Gemini 2.5 came out, and that made it already 3X better, right? So I think those are some things to keep in mind when I'm building at least the next MCP.

**[07:44](https://www.youtube.com/watch?v=nnktgWtfJHE&t=464s)** Now, sure, now I've put this out in the wild, and now comes the creative tools part, right? What's, what's changed? Uh, how are people using it? So historically, like I said, it's been pretty complex to use 3D tools, and now suddenly the barrier of access has reduced.

**[08:04](https://www.youtube.com/watch?v=nnktgWtfJHE&t=484s)** And so this is a scene I made in two minutes [chuckles], you know, just got the right a-assets. AI generated all of them. These assets don't exist otherwise. They're all AI generated and just place them, tell Claude how to place it, tell them, "I need a magical mushroom," and it just creates everything from scratch, and I can

**[08:20](https://www.youtube.com/watch?v=nnktgWtfJHE&t=500s)** just take a picture of it, essentially. This is, uh [upbeat music] another one.

**[08:29](https://www.youtube.com/watch?v=nnktgWtfJHE&t=509s)** Where... This is another one where they're creating a cat, and they're also getting all the right AI generated assets, and then they animated it a little bit to make it feel real.

**[08:39](https://www.youtube.com/watch?v=nnktgWtfJHE&t=519s)** And you can do all this in less than an hour now, where this would have taken way more time earlier, right? This is another one [upbeat music]

**[08:48](https://www.youtube.com/watch?v=nnktgWtfJHE&t=528s)** where, where they're providing reference images, right? So they just gave an image of a living room, and now it's recreating that, getting all the right assets. Again, this would have taken quite a long time earlier to just make this, but now it's a matter of minutes.

**[09:04](https://www.youtube.com/watch?v=nnktgWtfJHE&t=544s)** Some other cool things. This person, uh, on Twitter, they're generating terrain. So they have an image which they gave to the Blender MCP, uh, and inside Cursor, they're trying to create, create this game on Blender.

**[09:16](https://www.youtube.com/watch?v=nnktgWtfJHE&t=556s)** And so it generates the right terrain for you. It even uses these nodes, right? Which is, which it itself has a learning curve to set up these really complex textures and normal bumps and so on.

**[09:29](https://www.youtube.com/watch?v=nnktgWtfJHE&t=569s)** And so it does that, all of that for you just because Blender can execute code, right?

**[09:34](https://www.youtube.com/watch?v=nnktgWtfJHE&t=574s)** This is... I love this one. This is [upbeat music] a game that someone created. This is essentially...

**[09:41](https://www.youtube.com/watch?v=nnktgWtfJHE&t=581s)** The idea is that they go into someone's lungs, and they have to collect bone fragments, um [chuckles], to, to win the game, to connect the rib cage together. And so Blender MCP, again, was used to set the scene to create assets.

**[09:53](https://www.youtube.com/watch?v=nnktgWtfJHE&t=593s)** I'll, I'll just play it shortly. [upbeat music] Yeah.

**[10:12](https://www.youtube.com/watch?v=nnktgWtfJHE&t=612s)** I'll just leave it at that. Um, so you can create games now [chuckles]. And this is, uh, completely done in Blender MCP. It's a pretty high fidelity of, you know, glossy, this iridescent material and a camera animation all done in minutes by just prompting through AI, right?

**[10:30](https://www.youtube.com/watch?v=nnktgWtfJHE&t=630s)** Uh, so these are the things that are being unlocked. Um, this is, uh, another cool thing that I saw that people have been using it for. So this person prompted the MCP to create a racing track and then animate the cars.

**[10:43](https://www.youtube.com/watch?v=nnktgWtfJHE&t=643s)** So you can see on the side the MCP is running and, um, on the right side, this Blender is running essentially. And so this person created this, and now you can see if I skip to the end a little bit, this person now placed the camera angle such that the cars feel like they're [chuckles], feel like a

**[11:04](https://www.youtube.com/watch?v=nnktgWtfJHE&t=664s)** movie, and then they used Runway to convert them to an actual clip. So here, here you can see it. Whoops.

**[11:13](https://www.youtube.com/watch?v=nnktgWtfJHE&t=673s)** Yeah, there you go. Yeah. So they animated the camera, and now this is through Runway. So it's another medium that's been unlocked, basically, where you're... Even filmmakers or creators, all kinds of creators can use this, not just 3D artists.

**[11:27](https://www.youtube.com/watch?v=nnktgWtfJHE&t=687s)** And this is ju- [chuckles] just an example of some donuts, which are one short prompt. This is just, you know, like in a minute. Uh, it can be ma- maybe, uh, made way better, of course.

**[11:39](https://www.youtube.com/watch?v=nnktgWtfJHE&t=699s)** But, uh, you know, as a start from five hours to a minute is not too bad. So this is essentially unlocking a whole new

**[11:49](https://www.youtube.com/watch?v=nnktgWtfJHE&t=709s)** world of creators to just come in, and when the barrier has been so high, now it's just gone, and you can just write what you want, what's in your head, and get there with just enough prompting, right?

**[12:03](https://www.youtube.com/watch?v=nnktgWtfJHE&t=723s)** And so I think in general, in a broader sense, MCPs are changing how creative tools work. And, um, just an example of that, I was trying to experiment with this a little bit.

**[12:14](https://www.youtube.com/watch?v=nnktgWtfJHE&t=734s)** We were talking about The client, right, being the orchestrator where it talks to external sources like the API, it talks to local tools like Blender. So what if we extend that anal-analogy a little bit and the client orchestrates between all these different things?

**[12:35](https://www.youtube.com/watch?v=nnktgWtfJHE&t=755s)** So let's say the user wants to make a game, and people don't come in with the intent of learning Unity, right? They want to make a game, and people don't come in with the intent of learning Ableton, which is a music creation software.

**[12:47](https://www.youtube.com/watch?v=nnktgWtfJHE&t=767s)** They come in with the intent of making music. So how do we capture that intent and then transform it so that this person doesn't have to worry about the underlying tools, but also it can match their vision?

**[13:01](https://www.youtube.com/watch?v=nnktgWtfJHE&t=781s)** So I feel like MCPs are going to be a fundamental glue that holds this thing together, and these LLMs are going to be at the center, at the intelligence, uh, at the center of it, right?

**[13:13](https://www.youtube.com/watch?v=nnktgWtfJHE&t=793s)** So for example, let's say I want to make a game. So I tell it, "Oh, I wanna make a game," and, uh, this, this LLM is all they interface with, right?

**[13:24](https://www.youtube.com/watch?v=nnktgWtfJHE&t=804s)** And this LLM can then call Blender and make an asset for the game, the right assets. It can then call Unity and make a whole game. Unity is a game engine, and so it can put it in, add collisions, add logic, and make a whole game out of it.

**[13:37](https://www.youtube.com/watch?v=nnktgWtfJHE&t=817s)** It can call the right APIs to get the right assets and animate it and stuff like that. And it can also call Ableton, which will create the soundtrack for the characters, for the game, right?

**[13:49](https://www.youtube.com/watch?v=nnktgWtfJHE&t=829s)** So you-- this person doesn't really care about everything outside of it. But now that MCP exists, the client can literally just orchestrate between all of these and, uh, choose the right tools and make a game.

**[14:04](https://www.youtube.com/watch?v=nnktgWtfJHE&t=844s)** So I don't think we're very far away from this, to be honest. And, uh, I made like a really short demo to demonstrate how it could work. So in this one, I'm creating a dragon, and I'm just asking it to give a soundtrack.

**[14:19](https://www.youtube.com/watch?v=nnktgWtfJHE&t=859s)** So I also created the Ableton MCP, which is what you see on the bottom left, which essentially you can prompt to create music. So I thought, let's try and combine them and see what happens. [electronic music]

**[14:51](https://www.youtube.com/watch?v=nnktgWtfJHE&t=891s)** So you can see that it creates-- it gets the dragon that I described. It creates some sinister lighting because it's supposed to be a villain, and it also calls Ableton to create a soundtrack for it.

**[15:03](https://www.youtube.com/watch?v=nnktgWtfJHE&t=903s)** Sure, the quality might not be the best in the world right now, but at the same time, it's-- you can see it's only a matter of time before it starts stitching all these pieces together to create something insane.

**[15:15](https://www.youtube.com/watch?v=nnktgWtfJHE&t=915s)** So a few questions, honestly, that this brings up for me personally is that, is it just going to be tools talking to each other now, right? Are, are people just going to interface with the LLM and don't, don't have to even worry about learning the complex UI beneath it?

**[15:32](https://www.youtube.com/watch?v=nnktgWtfJHE&t=932s)** Because that's what seems to be happening, right? It's a whole new group of people that can come in and create now, and they can do it without learning the UI behind it.

**[15:42](https://www.youtube.com/watch?v=nnktgWtfJHE&t=942s)** And are creatives going to be more like orchestra conductors? Because, because now I think rather than knowing how to play the instrument, it's more important how to get the vision in your head and place it to the LLM so the LLM can execute it for you, and how you're conducting these different pieces that go together.

**[16:01](https://www.youtube.com/watch?v=nnktgWtfJHE&t=961s)** So it's an interesting time, I think, to be a creator, and MCPs are pretty much right at the center of it. And I think some of these examples like Blender MCP and Ableton MCP are examples of that.

**[16:14](https://www.youtube.com/watch?v=nnktgWtfJHE&t=974s)** And from that, there have been spurred a lot of MCPs for other creative tools, like I've seen for PostGIS, Houdini, Unity, Unreal Engine. There have been so many. So it's only a matter of time, I feel that, you know, this-- everyone can become a creator, uh, which is pretty cool.

**[16:31](https://www.youtube.com/watch?v=nnktgWtfJHE&t=991s)** Uh, thank you. Yeah, that's me. And, uh, yeah, you can find me on GitHub [REDACTED:username], and you can find me at Twitter [REDACTED:username]. Um, yeah. So thank you. Thank you for coming to this.

**[16:44](https://www.youtube.com/watch?v=nnktgWtfJHE&t=1004s)** And if you have any thoughts, please leave them in the comments. Thank you.
