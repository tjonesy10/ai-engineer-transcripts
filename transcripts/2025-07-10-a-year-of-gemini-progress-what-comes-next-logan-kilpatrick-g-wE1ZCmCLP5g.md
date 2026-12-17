---
title: "A year of Gemini progress + what comes next — Logan Kilpatrick, Google DeepMind"
video_id: "wE1ZCmCLP5g"
url: "https://www.youtube.com/watch?v=wE1ZCmCLP5g"
upload_date: "2025-07-10"
date_precision: "exact"
duration: "11:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2408
---

# A year of Gemini progress + what comes next — Logan Kilpatrick, Google DeepMind

[Watch on YouTube](https://www.youtube.com/watch?v=wE1ZCmCLP5g) · uploaded 2025-07-10 · 11:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/wE1ZCmCLP5g-year-gemini-progress-what-comes-next))

## Transcript

**[00:00](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=0s)** [on hold music] Awesome.

**[00:17](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=17s)** Thank you, Ben. Excited for the AI Education Summit. Should be fun. Um, my name's Logan. I do developer stuff at DeepMind, and I'm excited to talk about Gemini stuff.

**[00:26](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=26s)** Um, yeah, hopefully folks know what Gemini is, so no introduction needed. Um, I'll talk about three things really quickly. We'll do some fun announcement stuff. Um, we'll talk about sort of recapping a year of progress in Gemini, and then we'll talk about what's coming next across the model side, across the Gemini app side, and also across, uh,

**[00:45](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=45s)** of course, the developer platform. So the fun stuff, which is we announced a new Gemini model today. Um, so we haven't officially announced it, but we'll post live on the tweet. [cheers]

**[01:01](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=61s)** New Gemini model. Uh, this is hopefully the final update to 2.5 Pro. I think folks have given us tons of feedback, um, about the changes, and I think my slide has an animation which is hiding all the stuff.

**[01:14](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=74s)** But Gemini 2.5 Pro is awesome. Um, it's, it's super powerful. Uh, bunch of increases across, you know, benchmarks people care about. It's SOTA on Aider and, um, it's SOTA on HLE and some other benchmarks.

**[01:28](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=88s)** Um, I think it closes the gap on a bunch of the stuff that folks gave us feedback on from the previous versions of the model. Um, so hopefully it has great performance across the board.

**[01:38](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=98s)** It also, um, I, I think is like sort of setting the stage for the future of Gemini. I think 2.5 Pro for us internally and I think in the perception from the developer ecosystem was the turning point, which was super exciting.

**[01:51](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=111s)** Um, so it's awesome to see the momentum. We've got a bunch of other great models coming as well. Um, so 2.5 Pro, hopefully the final version. Send us feedback if things don't work, uh, and we'll, we'll continue to push the rock up the hill.

**[02:03](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=123s)** Um, you can go to ai.dev if you wanna try it out. It's also available in the Gemini app and all that other stuff. Um, and if you need anything, email us and we'll make it happen.

**[02:12](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=132s)** All right, new model launched. Let's talk about a year of Gemini progress. I think this has been the craziest thing. So I don't know if folks tuned in to, to Google I/O, but, um, Sundar showed this slide on stage, which I think was a, uh, was a great reminder for me of just how much...

**[02:27](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=147s)** Like it feels like ten years of, of Gemini stuff packed into the last, uh, twelve months, which has been awesome. Um, and it's, it's actually interesting to see as well, just to sort of opine on one of the points, like all of these different research bets across DeepMind coming together to like build this incredible mainline Gemini model.

**[02:44](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=164s)** And I think this is actually like I have a conversation with people all the time about like, what is-- what's the DeepMind strategy? What's the advantage for us building models, all that good stuff.

**[02:52](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=172s)** And I think the interesting thing to me is just this breadth of research happening across like science and Gemini and all these other areas like robotics and things like that.

**[03:02](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=182s)** Um, and all that actually ends up upstreaming into the mainline models, which is super exciting. Um, so you see like the, you know, AlphaProof and AlphaGeometry and a bunch of stuff that we did on, uh, in with custom models in those areas, actually improving the performance of our models, uh, for those domains.

**[03:19](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=199s)** And, uh, Jack will talk about that in a little bit, which I'm super excited about. Um, the other thing is just like not just the pace of innovation, but the pace of adoption.

**[03:28](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=208s)** Um, so I think, uh, Sundar also showed this slide, which was a fifty X increase in the amount of AI inference that's being processed, uh, through Google servers from one year ago to, um, last month.

**[03:41](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=221s)** And I think that is, [laughs] it is just remarkable to see the amount of increase in demand for, um, for Gemini models and for also from the external developer ecosystem.

**[03:52](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=232s)** So it's been, it's been wonderful to see that happen.

**[03:56](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=236s)** I think the other question, and I think this is like talked about a little bit, which is, uh, sort of what, what got us to this point. I think one of the critical pieces and like it's, you know, not super fun, uh, but is worth thinking about, uh, for folks who are building companies here, uh, i-is like

**[04:13](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=253s)** an organizational thing, truthfully. Like I think you bring together-- Google historically had lots of different teams doing lots of different AI research. Um, and in late 2023, early 2023, uh, Google brought a bunch of those teams together, um, and sort of charted this new direction for the DeepMind team to not only just like do theoretical foundational research,

**[04:30](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=270s)** but also to like build models and deliver them to the rest of Google and also the external world. Um, and then we took the second step of that journey later, uh, earlier this year, um, which was actually bringing the product teams into DeepMind.

**[04:42](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=282s)** So now DeepMind creates the models, does the research, um, but then also builds products and delivers, delivers those to the world. Then we have the Gemini app, which is our consumer product, and then we have the developer side of that with the Gemini API.

**[04:52](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=292s)** Um, and this has been like personally for me, super fun to get to collaborate with our research team and like help actually be on the frontier with them, um, and bring new models and capabilities to the world.

**[05:02](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=302s)** I think this is like the collaboration that works, uh, works incredibly well.

**[05:07](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=307s)** Yeah, and we ship lots of stuff. I think this is the, this is the most fun part, um, is there's so much stuff, so much innovation happening inside of Google.

**[05:14](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=314s)** It's, it's incredible to get to bring that to the world and bring that to developers, and I think we're actually very early in that journey and as we'll, we'll see in a couple of minutes.

**[05:24](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=324s)** Um.

**[05:26](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=326s)** So in summary, the formula is simple: bring the best people together, find infra advantages, and ship.

**[05:34](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=334s)** I don't know if folks have played around with Veo or not, but it's also been just incredible to see the reception to Veo. It's, uh, burning all the TPUs down, uh, which has been incredible to see.

**[05:45](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=345s)** Lots of demand, uh, lots of interest on the Veo front. Um, so hopefully folks get a chance to play around. It's available in the Gemini app right now. Um, all right, so let's talk about what next.

**[05:54](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=354s)** This is the fun stuff. So-

**[05:57](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=357s)** I think the, the sort of Gemini app piece is interesting just because people talk about it a lot, and it's, um, it's a fun product and it's cool to think about.

**[06:04](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=364s)** Um, and also sort of, I think, for folks building stuff, it's interesting to hear, like, what our strategy is from the app perspective. Um, but the Gemini app is trying to be this universal assistant.

**[06:13](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=373s)** I think what that means in practice is if you, um... I'm sure people don't think about this all the time, but I think a lot about, like, what Google's products do and, and sort of how we show up in the world.

**[06:23](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=383s)** And one of the interesting observations I had was that if you think about wh- what was the thing that, like, brought people, individuals through all of Google's products historically, like, the thing that comes to mind is, like, ki- like, your Google account, I guess, which, like, d- wasn't, like, super stateful.

**[06:38](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=398s)** You would sort of sign in to lots of different Google products with your Google account, but th- that didn't really do anything, um, other than just, like, get you signed into that individual product.

**[06:46](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=406s)** I think now we're seeing with Gemini that it's actually this thread that unifies all of Google, and I think the future for Google is gonna look a lot like Gemini as this sort of, you know, thread that brings all of our stuff together, um, which is really interesting.

**[06:58](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=418s)** And then hitting on all the trends, which I'm sure folks are also excited about building, I think the one that I'm most excited about is proactivity. I think most AI products today are still very, like, you have to go and do all the work as the user, and I think this proactive, uh, next step of, um, AI

**[07:15](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=435s)** systems and models coming into play is gonna be, is gonna be awesome to see.

**[07:20](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=440s)** Yeah, and the team is moving super fast. If you have complaints, please do not tag me on Twitter, please tag Josh. Um [laughs], he will make it happen. Josh is incredible.

**[07:28](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=448s)** The Gemini app team is amazing. Um, he's, he's pushing the team, uh, super hard, so it's incredible to see all the progress. Uh, but he is the person who can make stuff happen on the Gemini app side, not me, so please tag him.

**[07:40](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=460s)** Um, from a model perspective, like, again, there's, there's so much, uh... When Gemini was originally created, it was built to be a, a single multimodal, uh, model to do audio, image, video, et cetera.

**[07:53](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=473s)** We've made a lot of progress on that. At I/O this year, we announced, um, native audio capabilities in Gemini. There's TTS, there's audio. Uh, you can talk to the model.

**[08:01](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=481s)** It sounds, it sounds super natural, which is awesome. It's powering the Astra experience. It's powering Gemini Live. Um, so I think we're gonna get towards that omnimodal model, which is awesome.

**[08:12](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=492s)** We have Veo, which is SoTA across a bunch of stuff, so hopefully we'll get video into the mainline Gemini model. Um, if folks saw some of our early experiments with diffusion, which means you can get, like, crazy levels of tokens per second, um, really interesting.

**[08:26](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=506s)** That's, like, definitely a research exploration area, and it's not, uh, it's not mainline yet. Um, so it'll be, it'll be cool to see that come. The agentic by default thread I think is something that I've been thinking a lot about recently, which is, like, historically, for me as a developer, I've thought about models just as this thing

**[08:44](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=524s)** that gives me tokens in, in and out, and then there was lots of scaffolding in the ecosystem and to allow me to build with those models. I think this...

**[08:52](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=532s)** It's, it's becoming very clear to me that the models are becoming more systematic themselves, like, they're doing more and more, and I think the reasoning step is this, like, really interesting place in which a lot of that's going to happen.

**[09:02](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=542s)** And Jack's gonna talk about the scaling up of reasoning. Um, but I do think it'll be interesting to see, like, how much of the scaffolding work that's happened in the past ends up just, like, being a part of that reasoning step and, like, what that means for people who are building products and stuff like that.

**[09:17](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=557s)** So, um, it'll be interesting to see. We'll also have more small models soon, which I'm excited about, and big models. People want large models [laughs], which I know. Um, so I'm excited about that.

**[09:28](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=568s)** And then the last one is continuing to push the frontier on infinite context. I think the current model paradigm doesn't work for infinite context. I think it's just, like, impossible to scale up.

**[09:38](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=578s)** Attention doesn't work that way. Um, so I think there'll be some new innovations to hopefully help let people continue to scale up the amount of context that they're bringing in.

**[09:48](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=588s)** Um, and Tulsee is the person who drives all of our model stuff. So if you, if you have stuff, you wanna talk about Gemini models, uh, you have ideas for things that don't work well, uh, she is the person running the show on the Gemini model product side.

**[10:02](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=602s)** And then developer stuff. Um, so we have lots of things coming, which I'm excited about. Um, I think I'll highlight maybe three that I think people are super excited about.

**[10:13](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=613s)** Embeddings, I think we have, which is, uh, you know, feels like early AI stuff but I think is still super important. Embeddings power most people's, um, applications using RAG.

**[10:23](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=623s)** Uh, we have a Gemini embeddings model which is state-of-the-art, so excited to be rolling that out to developers more broadly in the next couple of weeks. Um, the Deep Research API I'm super interested in.

**[10:32](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=632s)** There's so many interesting products that are built around, um, this sort of research tasks, and people love the consumer products, so we're finding ways to bring a bunch of that together, um, into a, like, bespoke Deep Research API, uh, which will be awesome.

**[10:45](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=645s)** And then Veo 3 and Imagen 4 in the API as well, so hopefully we'll see that, uh, very, very, very soon, um, and as we work to scale and, and make that possible from a, from a developer platform side.

**[10:57](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=657s)** I'll make one other quick comment, which is the, um, AI Studio product positioning, which I also think is interesting. Like, AI Studio, just to, to be very clear, is being built as a developer platform.

**[11:09](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=669s)** Um, so we'll sort of move away from this, like, kind of consumery feel and move much more towards being a developer platform, which I'm personally very excited about because I think that's what developers want from us.

**[11:18](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=678s)** Um, so it'll be awesome to see that actually come to life with, like, many new iterations of our, of our developer experience with agents built in, and hopefully things like Jules and some of our developer coding agents, um, s- natively in that experience, which will be, which will be awesome to see.

**[11:33](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=693s)** Um, yeah, and that's, that's what I have. I appreciate all the people who send me [laughs] lots of great feedback about Gemini stuff. So we'll, we'll keep pushing the rock up the hill and, um, I'll be around, so if you have more feedback, come find me and we'll, we'll keep making Gemini great for everyone.

**[11:46](https://www.youtube.com/watch?v=wE1ZCmCLP5g&t=706s)** So thanks, and I appreciate it. [applause] [upbeat music]
