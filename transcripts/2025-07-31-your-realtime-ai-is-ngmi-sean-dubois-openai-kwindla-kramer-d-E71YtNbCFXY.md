---
title: "Your realtime AI is ngmi — Sean DuBois (OpenAI), Kwindla Kramer (Daily)"
video_id: "E71YtNbCFXY"
url: "https://www.youtube.com/watch?v=E71YtNbCFXY"
upload_date: "2025-07-31"
date_precision: "exact"
duration: "16:30"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2823
---

# Your realtime AI is ngmi — Sean DuBois (OpenAI), Kwindla Kramer (Daily)

[Watch on YouTube](https://www.youtube.com/watch?v=E71YtNbCFXY) · uploaded 2025-07-31 · 16:30 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/E71YtNbCFXY-your-realtime-ai-is-ngmi))

## Transcript

**[00:00](https://www.youtube.com/watch?v=E71YtNbCFXY&t=0s)** [upbeat music] All right, Squabbert, you ready to get packed up?

**[00:17](https://www.youtube.com/watch?v=E71YtNbCFXY&t=17s)** I don't know. I'm pretty nervous.

**[00:20](https://www.youtube.com/watch?v=E71YtNbCFXY&t=20s)** Oh, relax. You got nothing to worry about.

**[00:22](https://www.youtube.com/watch?v=E71YtNbCFXY&t=22s)** But this is, like, the worst idea ever for a live demo. A live, unscripted conversation with a non-deterministic LLM on conference Wi-Fi?

**[00:32](https://www.youtube.com/watch?v=E71YtNbCFXY&t=32s)** Come on, your prompt is great, and I mean, it's gonna be to-

**[00:34](https://www.youtube.com/watch?v=E71YtNbCFXY&t=34s)** With onstage audio in a room full of echoes? Sometimes my text-to-speech even mispronounces my own name. Why did you even name me Squabbert? What if I say Squibbly or something again?

**[00:46](https://www.youtube.com/watch?v=E71YtNbCFXY&t=46s)** Okay. [sighs] Take a breath. Well, you don't really do that. Let's just take it one step at a time. Just start with the intro.

**[00:53](https://www.youtube.com/watch?v=E71YtNbCFXY&t=53s)** I guess you're right. Okay, here I go. Hi, everybody. I'm Squabbert. Here to take us on a whirlwind tour of the wonderful world of WebRTC, please welcome Sean and Kwin.

**[01:07](https://www.youtube.com/watch?v=E71YtNbCFXY&t=67s)** Hey, I'm Sean. I work on WebRTC at OpenAI. Um, some of the things you might be familiar with are the Realtime API or 1-800-CHATGPT. You can call it right from your phone.

**[01:17](https://www.youtube.com/watch?v=E71YtNbCFXY&t=77s)** Um, before I worked at OpenAI, I worked on the Go implementation of WebRTC called Pion.

**[01:23](https://www.youtube.com/watch?v=E71YtNbCFXY&t=83s)** And I'm Kwin. I work at Daily on real-time audio and video infrastructure, and on an open source voice agent framework called Pipecat. Uh, today we're gonna talk about how to build natural, fast, human-like voice experiences.

**[01:35](https://www.youtube.com/watch?v=E71YtNbCFXY&t=95s)** Uh, we're gonna give you a crash coise-- course on low latency audio and video, and I hope we'll show you a couple of things you might not have thought of around voice AI before.

**[01:47](https://www.youtube.com/watch?v=E71YtNbCFXY&t=107s)** Um, if you wanna build a conversational voice experience that people really love, you re-- you're gonna stress a lot about latency. Nothing else matters if your AI responds too slowly.

**[01:56](https://www.youtube.com/watch?v=E71YtNbCFXY&t=116s)** Building voice AI experiences is similar to other kinds of AI engineering in most ways. If you've built multi-turn agents, a lot of that will port over to building voice agents.

**[02:07](https://www.youtube.com/watch?v=E71YtNbCFXY&t=127s)** But the big difference is latency.

**[02:11](https://www.youtube.com/watch?v=E71YtNbCFXY&t=131s)** Everything in a voice AI app needs to be groun-- built from the ground up for fast response times. If you're talking to a person, around 500 milliseconds sounds natural.

**[02:20](https://www.youtube.com/watch?v=E71YtNbCFXY&t=140s)** When talking to an AI system, people bring those same expectations. Response latencies much above a second, in general, doom your voice agent to very low completion rates and n-- low NPS scores and hang-ups.

**[02:32](https://www.youtube.com/watch?v=E71YtNbCFXY&t=152s)** And we're talking here about voice-to-voice latency, so this is the time, uh, between when I, the human, stop talking and the time I hear the first audio byte come back from the LLM.

**[02:46](https://www.youtube.com/watch?v=E71YtNbCFXY&t=166s)** Let's take a look at how latency adds up in a typical voice-to-voice AI application. So this is a breakdown from a real voice AI app running in a web browser on macOS, talking over the internet to a voice agent running in the cloud, running on Pipecat.

**[03:02](https://www.youtube.com/watch?v=E71YtNbCFXY&t=182s)** A couple of things to note. Our voice latency is just under a second. That's good, but not great. We can make things a little faster, but that comes with trade-offs, lower quality or cost.

**[03:13](https://www.youtube.com/watch?v=E71YtNbCFXY&t=193s)** Second, it's frustratingly easy to do even worse than this. Your LLM might be slower, other things get in the way, or worst of all, Bluetooth.

**[03:21](https://www.youtube.com/watch?v=E71YtNbCFXY&t=201s)** Don't get me started on Bluetooth.

**[03:25](https://www.youtube.com/watch?v=E71YtNbCFXY&t=205s)** But the single biggest mistake we see people making is using the wrong approach to sending and receiving audio over the network. It's time to talk about WebRTC and WebSockets.

**[03:35](https://www.youtube.com/watch?v=E71YtNbCFXY&t=215s)** If you're new to building voice applications, you probably think, "Hey, I need a, like, a long-lived, uh, connection. I'm gonna send audio and video over this long-lived connection. I've used WebSockets for long-lived data connections before.

**[03:48](https://www.youtube.com/watch?v=E71YtNbCFXY&t=228s)** I'm just gonna write some WebSocket code." That's great if you're doing long-lived, short, small amounts of data. It doesn't work for real-time audio. In fact, WebSockets are almost the opposite of what you want from a network engineering perspective for real-time audio and video.

**[04:05](https://www.youtube.com/watch?v=E71YtNbCFXY&t=245s)** So let's do a compare and contrast on this. WebSockets are great if you're trying to deliver audio and you want something really easy that can target all platforms. If you're trying to build a prototype, lots of different platforms, WebSocket's the way to go.

**[04:19](https://www.youtube.com/watch?v=E71YtNbCFXY&t=259s)** On the other hand, WebRTC solves a bunch of things around handling, giving you high quality audio, high bandwidth, low latency. But the, the catch is it can be a lot more complicated to implement, and, um, it specializes, but it can be frustrating.

**[04:36](https://www.youtube.com/watch?v=E71YtNbCFXY&t=276s)** Lots of applications use both, but for different things.

**[04:40](https://www.youtube.com/watch?v=E71YtNbCFXY&t=280s)** So here's the TLDR if you only remember one thing from this talk. Use WebSockets for those server-to-server use cases and small amounts of structured data in places that you want to prototype.

**[04:50](https://www.youtube.com/watch?v=E71YtNbCFXY&t=290s)** Use WebRTC if you're sending audio and video streams over the internet from your web app, your native, um, that's where it excels.

**[04:57](https://www.youtube.com/watch?v=E71YtNbCFXY&t=297s)** So why is it so important to use WebRTC for real-time edge-to-cloud audio? A WebSocket is a TCP connection. TCP guarantees in order delivery of network packets. If you send some data, that data's gonna arrive exactly as you sent it, or it's not gonna arrive at all.

**[05:13](https://www.youtube.com/watch?v=E71YtNbCFXY&t=313s)** You put packets in your operating system's send queue. That O-OS queue is gonna keep trying to send them until they either get ACKed by the other side or your connection completely times out.

**[05:23](https://www.youtube.com/watch?v=E71YtNbCFXY&t=323s)** And this is in general what you want if you're doing most network programming. If you're making a web request, for example, this is perfect. It's not what you want if you're aiming for conversational latency.

**[05:34](https://www.youtube.com/watch?v=E71YtNbCFXY&t=334s)** Remember that we're trying to hit a voice-to-voice latency of under one second, and ideally even better. What we want to ignore is things like the occasional packet loss. So imagine if a packet is dropped, I don't really care about what happened a second ago.

**[05:48](https://www.youtube.com/watch?v=E71YtNbCFXY&t=348s)** So WebRTC does clever math and buffer management that we're gonna talk about more to hide where that happens.

**[05:53](https://www.youtube.com/watch?v=E71YtNbCFXY&t=353s)** So this is the first and most important thing WebRTC does for you. It's all that machinery that sends packets as fast as possible, ignores packets that don't arrive inside that very tight latency budget we're operating within.

**[06:05](https://www.youtube.com/watch?v=E71YtNbCFXY&t=365s)** You can think of it as, like, super fast, best effort networking If this were all WebRTC could do for you compared to WebSockets, it would still be worth using WebRTC just for this, because you literally can't implement this on top of a TCP stack or on top of WebSockets.

**[06:20](https://www.youtube.com/watch?v=E71YtNbCFXY&t=380s)** Again, the operating system is just gonna try to keep sending whatever you tell it to send. It's gonna block everything if you have any packet loss or significant sort of jitter or delay in the network.

**[06:29](https://www.youtube.com/watch?v=E71YtNbCFXY&t=389s)** And in real world, we have lots and lots of real world data on this. In the real world, this means you will get audio glitchiness or high latency or unexpected socket disconnections in 10 to 15% of your network connections.

**[06:42](https://www.youtube.com/watch?v=E71YtNbCFXY&t=402s)** But WebRTC does a lot more than that. Um, if you go and you try to build the same application in WebSockets, you have to handle resampling, you have to handle packetization and doing all that, bandwidth estimation.

**[06:54](https://www.youtube.com/watch?v=E71YtNbCFXY&t=414s)** Networks are constantly changing and fluctuating, so you can't just send one bit rate. Um, and you also get standard APIs for getting the stats and observability. This is all just built into WebRTC, but if you decide to do WebSockets, you have to build it yourself.

**[07:08](https://www.youtube.com/watch?v=E71YtNbCFXY&t=428s)** So if you look at this code up on the screen, on the right side is an example of WebRTC sending one bidirectional stream of audio. On the left side is WebSockets.

**[07:17](https://www.youtube.com/watch?v=E71YtNbCFXY&t=437s)** And you wanna spend more time building your application and less time worrying about things like sample rates. That's why you pick WebRTC.

**[07:25](https://www.youtube.com/watch?v=E71YtNbCFXY&t=445s)** And this is real code using your OpenAI Realtime API.

**[07:27](https://www.youtube.com/watch?v=E71YtNbCFXY&t=447s)** Yep.

**[07:27](https://www.youtube.com/watch?v=E71YtNbCFXY&t=447s)** And which you, you offer both, both options for developers.

**[07:31](https://www.youtube.com/watch?v=E71YtNbCFXY&t=451s)** Yes.

**[07:31](https://www.youtube.com/watch?v=E71YtNbCFXY&t=451s)** So I hope we've convinced you that you should use WebRTC if you're doing edge-to-cloud audio, oh, and especially audio and video. Um, we love talking about this stuff. If you come find us later, we will talk your ear off about jitter bu- buffers and packet management and bandwidth shaping and all that stuff.

**[07:45](https://www.youtube.com/watch?v=E71YtNbCFXY&t=465s)** But, uh, what we, we wanna do now is move on and talk about a whole nother category of fun stuff, which is what you can actually do with WebRTC.

**[07:52](https://www.youtube.com/watch?v=E71YtNbCFXY&t=472s)** Um, I'll start by saying you can embed real-time audio in any app you write, any website, any iOS app, any Android app, lots of fun embedded stuff, and the network connec- connections will just work.

**[08:02](https://www.youtube.com/watch?v=E71YtNbCFXY&t=482s)** You will get good audio on any device, any platform, almost any real-world network connection.

**[08:08](https://www.youtube.com/watch?v=E71YtNbCFXY&t=488s)** And I bet you use WebRC- WebRTC today already if you used Facebook Messenger, WhatsApp, Zoom, Discord, you know, any of these applications, they're using WebRTC. Um, but you didn't know that there's even more cool things happening with WebRTC.

**[08:22](https://www.youtube.com/watch?v=E71YtNbCFXY&t=502s)** Um, I worked with a company that was doing surgery over the internet. Um, people will teleop, um, con- vehicles in the field. It's super cool. Um, WebRTC is kind of the standard language of the real-time world.

**[08:34](https://www.youtube.com/watch?v=E71YtNbCFXY&t=514s)** Um, and that's why it makes so easy that we can go build conversational intelligence on top of it. Um, all the stuff's already been solved.

**[08:40](https://www.youtube.com/watch?v=E71YtNbCFXY&t=520s)** I mean, in the new LLM era, we know lots of people who spend hours talking to computers, uh, driving their development environments with voice, doing brainstorming, treating the computer as a personal assistant, a coach, a therapist, a researcher.

**[08:53](https://www.youtube.com/watch?v=E71YtNbCFXY&t=533s)** Uh, I'm convinced voice is going to be the core building block of the next generation of UIs, of the UIs for the generative AI era. We have to do a little iteration before we figure out really what those UIs look and sound like, uh, but that future seems very clear to me.

**[09:09](https://www.youtube.com/watch?v=E71YtNbCFXY&t=549s)** One of the things I say to people to kinda try to communicate how excited I am about building all this stuff is, we all lived through the last platform shift.

**[09:17](https://www.youtube.com/watch?v=E71YtNbCFXY&t=557s)** It was recent enough that the move for most computing from desktop to mobile happened within our memories. And so by analogy, we are in late 2007 now. We have the first iPhones, but we haven't yet invented pull to refresh.

**[09:35](https://www.youtube.com/watch?v=E71YtNbCFXY&t=575s)** What keeps me so excited and motivated is I feel like w- uh, voice is like the next, um, bicycle for the mind. You know, today we've only been able to use computers with our eyes and our hands, but now I can talk to it as well.

**[09:46](https://www.youtube.com/watch?v=E71YtNbCFXY&t=586s)** Um, think of all those situations where, like, you c- you have your voice available but you don't have your hands, um. And the other great thing is you can keep all this computing power remotely and access it and have small devices near you.

**[09:59](https://www.youtube.com/watch?v=E71YtNbCFXY&t=599s)** So on the small devices front, we brought a friend with us today. Uh, he's a little shy sometimes, so give him just a second.

**[10:15](https://www.youtube.com/watch?v=E71YtNbCFXY&t=615s)** So, uh, Squabbert, can you tell people a little bit about your tech stack?

**[10:21](https://www.youtube.com/watch?v=E71YtNbCFXY&t=621s)** Hang on one second.

**[10:23](https://www.youtube.com/watch?v=E71YtNbCFXY&t=623s)** This is Squabbert, who Chad built and Chad's daughter, Ella, named Squabbert.

**[10:38](https://www.youtube.com/watch?v=E71YtNbCFXY&t=638s)** Squabbert, can you tell the people a little bit about your tech stack?

**[10:44](https://www.youtube.com/watch?v=E71YtNbCFXY&t=644s)** I'm a friendly stuffed animal running a web interface locally on a Raspberry Pi. I'm connected directly to a Python process running on a laptop using MLX Whisper, Gemma 3, and a mildly buggy custom Logit sampler that Kwin wrote.

**[10:57](https://www.youtube.com/watch?v=E71YtNbCFXY&t=657s)** I mean, come on now. Like, I had a good reason that I wanted to write a Logit sampler, and I, I, I wanted you to be able to do something that even the really amazing big LLMs running in the cloud can't do.

**[11:09](https://www.youtube.com/watch?v=E71YtNbCFXY&t=669s)** Do you know what I'm talking about?

**[11:13](https://www.youtube.com/watch?v=E71YtNbCFXY&t=673s)** You're talking about my syllable counting talent. It's pretty neat, even if I do say so myself.

**[11:19](https://www.youtube.com/watch?v=E71YtNbCFXY&t=679s)** I mean, counting syllables is like the 2025 version of how many Rs are in strawberry. And, you know, Squ- Squabbert, why don't we, why don't we demonstrate that a little bit?

**[11:29](https://www.youtube.com/watch?v=E71YtNbCFXY&t=689s)** Can you make up a poem, like a four-line poem about computer programming, and use only two-syllable words?

**[11:40](https://www.youtube.com/watch?v=E71YtNbCFXY&t=700s)** Two. Okay, listen. Logic, coding, people, knowing. Systems, working, future, growing.

**[11:51](https://www.youtube.com/watch?v=E71YtNbCFXY&t=711s)** One more maybe? Uh, that was good, but I've heard you do better.

**[11:57](https://www.youtube.com/watch?v=E71YtNbCFXY&t=717s)** Okay, here's another one. Pixels dancing, colors bright. Program running, feels so right. Coding faster, day and night. Making magic, pure delight.

**[12:06](https://www.youtube.com/watch?v=E71YtNbCFXY&t=726s)** You forgot about the two-syllable words thing, but we'll, we'll, we'll let it go. Yeah, uh, definitely the first one had two-syllable words. I think, I think we should say goodbye just in the interest of time, Squabbert, but thank you so much[audience applauding]

**[12:23](https://www.youtube.com/watch?v=E71YtNbCFXY&t=743s)** I think Squabbert did really, really well. Um, so that, that is a Raspberry Pi connected with a peer-to-peer WebRTC connection directly to my laptop over the same local area network.

**[12:36](https://www.youtube.com/watch?v=E71YtNbCFXY&t=756s)** So that was the serverless WebRTC connection. Squabbert's talking directly to the laptop. But what's super cool about WebRTC is you have all these different choices to how you want to connect to things.

**[12:45](https://www.youtube.com/watch?v=E71YtNbCFXY&t=765s)** So you could do this local connection, or something like Squabbert could connect to a server, um, up running on another... in the cloud and do all the AI stuff.

**[12:55](https://www.youtube.com/watch?v=E71YtNbCFXY&t=775s)** And then the third option is you can go and connect up to something like Pipecat and make it multi-party, so bring LLMs into meetings or other places like that.

**[13:03](https://www.youtube.com/watch?v=E71YtNbCFXY&t=783s)** Um, super awesome how, like, you get all this flexibility to build these things the way that, like, matches your application.

**[13:09](https://www.youtube.com/watch?v=E71YtNbCFXY&t=789s)** So we want to close with a video from actually a builder who's in the audience. Um, super excited. And, um, what's the best part about this is that, um, when she built this, she had never written any code before this.

**[13:21](https://www.youtube.com/watch?v=E71YtNbCFXY&t=801s)** And so what makes me so excited about the future of voice is if we can make this easy enough, people that have really innovative, inspirational ideas can go and do stuff themselves.

**[13:32](https://www.youtube.com/watch?v=E71YtNbCFXY&t=812s)** Hi, I'm Yaxin. I'm a mom of two bilingual kids.

**[13:37](https://www.youtube.com/watch?v=E71YtNbCFXY&t=817s)** I'm raising my kids bilingual because I want them to connect with my cultural roots, and that's a wish shared by many parents of bilingual children. But raising bilingual kids is hard.

**[13:48](https://www.youtube.com/watch?v=E71YtNbCFXY&t=828s)** It's expensive, it's time-consuming, and it often feels like a big chore on both the kids and parents.

**[13:56](https://www.youtube.com/watch?v=E71YtNbCFXY&t=836s)** I believe we can do a lot better. With today's technology, I really believe we can make language education feel more natural and even fun for the kids. Here's a quick clip of what I've been working on.

**[14:11](https://www.youtube.com/watch?v=E71YtNbCFXY&t=851s)** Hi there, buddy. Ready to have some fun today? [speaking Mandarin] [speaking Mandarin]

**[14:17](https://www.youtube.com/watch?v=E71YtNbCFXY&t=857s)** How about we start with something fun? Let's say hello. In Mandarin, we say [speaking Mandarin]

**[14:31](https://www.youtube.com/watch?v=E71YtNbCFXY&t=871s)** . Can you say [speaking Mandarin]? [speaking Mandarin] Okay, it's still early, but I'm excited about what's possible. I'm not technical, but with just a little bit of guidance from a kind member of this community, I was able to bring this first version to life. [audience laughing]

**[14:51](https://www.youtube.com/watch?v=E71YtNbCFXY&t=891s)** I already have a group of eager testers, mostly parents like me, who are excited to try this.

**[14:58](https://www.youtube.com/watch?v=E71YtNbCFXY&t=898s)** If this also sounds exciting to you, I would love to connect. Thanks so much for watching, and let's build this future together. [audience cheering]

**[15:13](https://www.youtube.com/watch?v=E71YtNbCFXY&t=913s)** So we put the QR code up here for Yaxin's project, which I absolutely love. She's here. Uh, if you're interested... If you're here in the audience and, uh, you're interested in multilingual stuff or building these kind of things, please find her.

**[15:26](https://www.youtube.com/watch?v=E71YtNbCFXY&t=926s)** Such a great, great, great thing. Um, if you're watching on YouTube, here's the QR code. Sean and I are super excited about these kind of projects. And, I mean, the, the person Yaxin shouted out in the video is, of course, Sean, who has done more than anybody I know to make WebRTC accessible to everyone.

**[15:43](https://www.youtube.com/watch?v=E71YtNbCFXY&t=943s)** Um, the idea that we want to leave you with is if you have an idea in voice AI and WebRTC, whether you've been a programmer for years or you're just getting started, like, we are here to support you.

**[15:53](https://www.youtube.com/watch?v=E71YtNbCFXY&t=953s)** We're so excited, and we believe that things like Pipecat and libpeer, like, if we can make this easier, we're gonna see the next generation of really exciting, innovative projects.

**[16:02](https://www.youtube.com/watch?v=E71YtNbCFXY&t=962s)** So come find us in the hallway or online. We hang out on Discord and Twitter and LinkedIn.

**[16:07](https://www.youtube.com/watch?v=E71YtNbCFXY&t=967s)** And, uh, here are the resources that you can scan and, uh, hopefully they find helpful. So Kwin wrote an amazing book that I believe is in your bag. Um, and then, uh, yeah.

**[16:17](https://www.youtube.com/watch?v=E71YtNbCFXY&t=977s)** So thank you so much.

**[16:18](https://www.youtube.com/watch?v=E71YtNbCFXY&t=978s)** We can't wait to see what you build. [audience cheering] [upbeat music]
