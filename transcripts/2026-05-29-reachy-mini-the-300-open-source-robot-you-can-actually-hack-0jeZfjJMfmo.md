---
title: "Reachy Mini: the $300 open source robot you can actually hack — Andres Marafioti, Hugging Face"
video_id: "0jeZfjJMfmo"
url: "https://www.youtube.com/watch?v=0jeZfjJMfmo"
upload_date: "2026-05-29"
date_precision: "exact"
duration: "21:16"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3765
---

# Reachy Mini: the $300 open source robot you can actually hack — Andres Marafioti, Hugging Face

[Watch on YouTube](https://www.youtube.com/watch?v=0jeZfjJMfmo) · uploaded 2026-05-29 · 21:16 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/0jeZfjJMfmo-reachy-mini-300-open-source-robot-you))

## Transcript

**[00:00](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=0s)** [upbeat music] Um, can I, are you hearing me well?

**[00:18](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=18s)** No. Okay.

**[00:19](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=19s)** Well, I think we hear you.

**[00:20](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=20s)** Yeah, you-- yeah, now, now with the speakers. Good. Hey, how are you, everyone? Uh, my name is Andy Marafioti. Um, I'm going to talk today about this little robot called Reachy Mini.

**[00:31](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=31s)** Um, I'm going to try to explain to you why we developed it, why we think it's important, and what we are trying to do with it. Um, and yeah, about me, I lead multimodal research at Hugging Face, which I don't have time to explain very much, but I hope you know Hugging Face.

**[00:46](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=46s)** Good. So first, very quickly, the state of robotics. Um, we are actually making strides in robotics. I think for the day-to-day life, it's not very clear, but robots are just coming and, uh, they're coming at neck-breaking speed.

**[01:00](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=60s)** We have really, really good humanoids nowadays. Um, a couple of weekends ago, I was at the robotics club in Zurich, Switzerland, and we had a little boxing match between humanoid robots.

**[01:12](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=72s)** Uh, it was incre-incredible and a little bit disturbing. Um, there are also several companies today trying to sell you robots to put in your homes to do things like water your plants and scroll TikTok doomlessly.

**[01:26](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=86s)** Um, and of course, we have self-driving cars. I think Waymo is now in London, I heard. I haven't seen them, but pretty cool. Um, now, something here that I always see with the strides that we're making with robotics is, A, these things are really, really expensive.

**[01:43](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=103s)** They are all at least in mid-five figure range, so fifty K up. Um, and they don't seem to really be coming down. They seem to be targeting that price range for now.

**[01:55](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=115s)** Uh, not to say the humanoids. The Waymo, I think they are, like, six figures mid. [laughs]

**[02:01](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=121s)** Uh, and they also, they kind of look like something that you know. So it's not very much about being creative. It's very much about trying to imitate reality. And this is not biology.

**[02:12](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=132s)** This is really hardware, and we are really constraining the robots to do this. Uh, if you take a humanoid robot, it could look like a spider, uh, and just move around way faster, be more agile, be more stable.

**[02:28](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=148s)** But we're actually making it be a humanoid such that we look at it and we think like, "Oh, yeah, robot, human. It's the same, sort of. Like, I understand what it can do."

**[02:39](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=159s)** Uh, that to me is a mistake. They also don't look very friendly in general. Uh, so I see a few problems with the current state of robotics. All of these robots, which are making strides, and they're becoming really, really good, they are still too expensive to prototype.

**[02:56](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=176s)** I don't see any high school anywhere in the world ordering ten of these fifty K humanoid robots to let their students play with. Um, they're very complex to adapt.

**[03:06](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=186s)** They're really, like, targeting companies. And they don't-- you cannot really connect with them. Now, as you saw today already, you-- we can actually build pretty good voice agents. The state of voice AI is quite advanced.

**[03:21](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=201s)** There are really good commercial solutions. There's, um, Gradium in Paris developing voice agents. There's GPT Realtime, which I'm sure most of you have played with. Uh, you can chat with it, and it re- will reply, and it sounds fairly, uh, natural.

**[03:36](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=216s)** There's Siri, which has its problems, but it's in all iPhones. Hey, kudos. Uh, and in the open source, we also have a lot of really good models. Uh, you heard the talk from Mistral, maybe if you were here before.

**[03:48](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=228s)** Voxtral is a really good open source model. We also have tiny models like Kokoro at just eighty million parameters that sound good. We have good models to understand speech, and we have good pipelines like speech-to-speech from Hugging Face to put all together and make your voice agents yourself.

**[04:06](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=246s)** So what I see here is that voice AI is quite mature. We have the tools. We have the tools commercially. We have the tools in the open source. But still, no one is really working on how we're going to talk with these robots.

**[04:20](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=260s)** And we are thinking, okay, given that robots are coming, how can we manage to put this in the hands of everyone such that it's-- the experience of the future is not dominated by one company or one group of people, but really it's made, um, like computers were made, in a bit more of a hacker fashion?

**[04:41](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=281s)** And that's how we came up with Reachy Mini. It's a little bit our response to that. We had-- We made it targeting really, uh, hackers, researchers, students, dreamers. Uh, if you have a computer, you should be able to play with it and make things.

**[04:58](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=298s)** That's a little bit our target. Um, a little bit of our vision. The idea is that it's an expressive robot, that you can talk to it, but it doesn't look like a human.

**[05:10](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=310s)** And that, for us, is very important because it already puts your mind in a different place creative-wise, that you are going to start developing new ways of interacting with this.

**[05:20](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=320s)** And it's not going to be just, okay, this is a human replacement. It's not. It's a new thing. Uh, and we want people to be able to explore that.

**[05:28](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=328s)** Uh, we made it affordable. We made it easy to use. Well, we are making it easier to use. [laughs] We made it repairable. Actually, we ship these robots unassembled, so the first thing you do when you get the robot is you need to assemble it yourself.

**[05:43](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=343s)** And once you're done with it, which we get super positive feedback from, you can basically repair anything that's gonna break in the robot ever. You have all of the knowledge.

**[05:52](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=352s)** You have all of the tools. Um, it really just is ordering the p- the parts and changing it. It's very hackable. It's very cute. That's maybe a personal opinion, but I think it's cute.

**[06:03](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=363s)** And we are trying to give you a set of software tools, uh, for you to develop with. Uh, now very quickly, we sell two of these robots. Uh, they are both, uh, four hundred and fifty and three hundred USD.

**[06:17](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=377s)** And the difference between both of them is the four hundred and fifty, which is this one that I have here, has a Raspberry Pi inside, and it has a battery.

**[06:26](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=386s)** And that's it. Basically, if you don't need a battery, you don't need a Raspberry Pi, you can order the cheaper one. Uh, we are selling those cheaper ones in bulk for high schools or universities to play with, to experimen- to experiment, to hack with.

**[06:40](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=400s)** Um, and here I wanted to show you a few, um, cool developments that we are seeing. For example, in the middle, what I mean with hackable, people can 3D print new parts for the robot, and in this case, they didn't need to really change anything.

**[06:54](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=414s)** They're just taking the antennas out, putting a different type of antenna. They are putting something on top of the body. They are putting some lights, and they have suddenly a little Halloween pumpkin for, to play with.

**[07:07](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=427s)** Um, on the right, something that we hadn't thought about, someone figured, "Oh, you can just pet the robot, and it can be fun." [laughs] And it reacts.

**[07:16](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=436s)** Does it purr?

**[07:17](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=437s)** Um [audience laughing] you can make it purr. [laughs]

**[07:21](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=441s)** Okay.

**[07:21](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=441s)** Uh, so that's, that's a little bit like, for us, it's more about people exploring and people developing their own intuition for how this should be and, and making it their own.

**[07:34](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=454s)** But I was talking to you about voice AI. We think one of the main ways to talking with robots is gonna be through voice. I don't see anyone going to a humanoid robot and taking out the keyboard and typing something.

**[07:48](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=468s)** That, that's not going to be what happens. Eh, so we need to give people the tools to develop voice, uh, experiences. Uh, and we are doing that. We have a piece of software to, for you to co- to converse with the robot.

**[08:02](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=482s)** I want to show you a little demo. I'm not as brave as Sam from Mistral who did the live demo. I'm gonna show you a video. Um, please for the audio people, if you can maybe put it up a little bit.

**[08:14](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=494s)** I did this this morning with my phone.

**[08:19](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=499s)** Hey, Reachy. How are you doing?

**[08:19](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=499s)** Functioning within acceptable-

**[08:21](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=501s)** Okay. Maybe a little bit higher. [laughs] Yeah.

**[08:29](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=509s)** Hey, Reachy. How are you doing?

**[08:33](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=513s)** Functioning within acceptable parameters.

**[08:36](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=516s)** That demo said, "Stop." You, France. [audience laughing] You're supposed to be my friend. [laughs]

**[08:43](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=523s)** I'm good. Um, could you take a photo and tell me what you-

**[08:46](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=526s)** Uh, is it now a little bit higher? I, I don't hear it.

**[08:49](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=529s)** Hey, Reachy. How are you doing?

**[08:50](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=530s)** Okay.

**[08:52](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=532s)** Functioning within acceptable parameters. I'm still waiting for someone to tell me a good lobster joke to really get my circuits buzzing. How about you?

**[09:02](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=542s)** I'm good. Um, could you take a photo and tell me what you see in front of you?

**[09:09](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=549s)** Snap a picture and see what's in front of me. Though I suspect it's just a very boring wall, which is basically the lobster equivalent of a rock. I see a guy taking a mirror selfie in what looks like a [REDACTED:location], wearing a white T-shirt with a yellow emoji on it and orange pants.

**[09:26](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=566s)** Honestly, the only thing more crusted than those pants is a lobster that's been sitting on the beach too long.

**[09:34](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=574s)** Okay, okay, I'll change my pants before the talk. Um, but could you first show me an emotion? Let's do happiness.

**[09:43](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=583s)** I'll show you happiness, [camera clicking] though I hope you're not expecting me to burst into a lobster-themed dance of joy.

**[09:50](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=590s)** Okay, so that quickly for, for the conversation. If you guys want to do live demos, I have the robot here. I leave it. You can talk to it. [audience laughing]

**[09:58](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=598s)** Um, and what we're trying to do is we're trying to give people the tools to actually, uh, do the conversation. So everything that we are doing with the robot is open source.

**[10:08](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=608s)** All of these models are open source. The agents are open source. Eh, but we understand also that people are a little bit GPU poor maybe, and they cannot run all of those models locally.

**[10:17](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=617s)** We are also a little bit GPU poor, and we have now shipped seven thousand five hundred of these robots, uh, which means we have a pretty sizable fleet of people talking to the robot.

**[10:27](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=627s)** It's our most used app by far. People just like putting it there and talking to it. Uh, and because you guys are a very technical audience, I wanted to show you a little bit how we are actually serving this.

**[10:39](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=639s)** Uh, there are three levels to this system. In the middle, there's the speech-to-speech pipeline. That's a project that I've been maintaining with Hugging Face for the last two years.

**[10:49](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=649s)** Uh, the Mistral, Sam from Mistral told you a little bit how it works. You have a voice activity detection system that knows if you are talking or, or not.

**[10:57](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=657s)** That sends it to a speech-to-text system. In our case, we are using Parakeet because it's super fast. So we transcribe every hundred and fifty milliseconds, and we send back the partial transcriptions for the robot to react if it hears something interesting.

**[11:11](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=671s)** And when the transcription is, is done, we send it to an LLM. The LLM replies, can also do tool calling for movement or to use the camera, and then we send it to the text-to-speech system, which we are using Qwen3 TTS.

**[11:24](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=684s)** Now, on the higher level, we have the, our actual conversation app running the robot. That is taking the input and the output from, um, input from microphone and output through the speakers.

**[11:35](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=695s)** It's doing the echo cancellation to not hear itself when it's talking and to tr- to hear you. It's doing the tool dispatching to move, do emotions, and it's using the camera.

**[11:44](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=704s)** It can do face tracking to follow you around, um, that sort of thing. And then the speech-to-speech pipeline, if you don't want to tweak it and use your own, we have it deployed in Hugging Face inference endpoints.

**[11:57](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=717s)** We have a load balancer that determines how many compute nodes we have at, at each time, uh, depending on how many robots are connected. And we have separated the LLM inference endpoints.

**[12:07](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=727s)** We are actually using now Qwen three point five twenty-seven B 'cause we managed to make it fast enough. [laughs] Um, but we scale that differently because each of the conversation nodes can have an amount of concurrent users without the latency spiking up too much.

**[12:22](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=742s)** And it changes a lot if in one node you have eight users that are talking a lot and using a lot the LLM, and in another node you have eight users that are not talking at all.

**[12:31](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=751s)** Uh, so it really helps to save on resources if you have the LLM separated. Um, and to show you a little bit of how far we are going into trying to make this work and also, uh, benefiting from the fact that you are a technical audience, I'm going to talk a little bit about, uh, Qwen3-TTS.

**[12:49](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=769s)** So this is a model from Qwen that came out two or three months ago. For us, it was really, uh, a really great moment because TTS models hadn't been as good in the open source and as fast as Qwen3-TTS when it came out, and we were really expecting for something like that.

**[13:07](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=787s)** We knew it was coming, but we didn't know when it was gonna come. Uh, the issue is that the model that they released actually ended up being of the quality that they showed you but not really of the speed that they showed you.

**[13:20](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=800s)** Uh, the paper claimed very low latencies, but the model didn't really achieve them. So I spent maybe two weeks with Codex trying to get the model trained by them to actually be fast enough for voice agents.

**[13:34](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=814s)** Um, and I wanted to tell you a little bit, a little bit how I did that and what the main issues were. A first issue that I found is that the model would generate the whole output before giving it to you, so y- it wasn't streaming, uh, which meant if you wanted ten seconds of audio, it needed

**[13:50](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=830s)** to generate the ten seconds. That can be solved with streaming. Uh, it's harder in practice [laughs] than in theory as things usually are, but when it works, it works and it's really cool.

**[14:01](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=841s)** The next thing that I noticed was the model being an autoregressive model was doing five hundred steps for each packet of audio that it was generating and for each of those five hundred steps it needs to coordinate the CPU with the GPU.

**[14:15](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=855s)** So it needs to send data back and forth between the CPU and the GPU. That is pretty bad. The way to solve that is to compile your model so that all of those interactions happen directly in the GPU.

**[14:27](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=867s)** That couldn't happen by default because it was using a dynamic KV cache. So the KV cache was evolving depending with the size of the inputs that it was processing.

**[14:36](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=876s)** We changed that for a static KV cache. We used more RAM from the get go, but that makes it faster. And then we could use CUDA graph captures to capture the whole model and to be able to accelerate generation significantly.

**[14:50](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=890s)** Uh, we went on a real-time factor from being below real time, so at zero point eight, which means you generate one second you take one point two seconds, uh, to being five point eight, which means for one second you take twenty seconds, I guess.

**[15:04](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=904s)** Uh, no, for one second you take two hundred milliseconds. Yes. [laughs] Thank you. And we also reduced obviously the time to first audio significantly from several seconds, depending on what you're generating, to a few milliseconds.

**[15:19](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=919s)** Uh, and I wanted to show you now a quick demo, not live, recorded of this model on a Space on Hugging Face. You can go and test it yourself.

**[15:28](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=928s)** I cloned a few voices and I make the model say things. Uh, this happens all in real time. It does the cloning of the voices that I chose, and it generates the text that I'm copy-pasting.

**[15:39](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=939s)** Against the odds, the wild lobster has found a new vessel for its voice and with it the possibility to realize its full potential.

**[15:53](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=953s)** Give it a moment of sound, just a fragment, and it will give you back a voice that feels almost human.

**[16:04](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=964s)** The original system works, but only offline and at sub-real time speeds. FasterQwenTTS brings first-token latency under two hundred milliseconds and runs at four X real time. Once you cross that threshold, entirely new applications open up.

**[16:18](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=978s)** Great. That, that is also open source. Now you can go look for FasterQwen3TTS and use it or you can use it with our voice agent from, uh, Reachy Mini.

**[16:27](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=987s)** You can also test this demo online. Uh, I released it like maybe two months ago and I think I- it has been like used every day consistently. Um, and something that I wanted to highlight quickly here, there's a difference between the time to first audio of the model and what the client perceives, 'cause on top of the

**[16:47](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1007s)** basic thing that people are telling you of the model there's all of the infrastructure times that actually add up a lot. In this case the infrastructure times are just as much as just the model because the model is quite fast, right?

**[17:01](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1021s)** But still when you're thinking of voice agents you need to consider all these things and how they add up. Uh, and going back, what we want you to do is get this robot and make it your own and create your own interactions.

**[17:16](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1036s)** We don't want you to just stop at using our voice agents. We are trying to give people the tools 'cause we want... We know that robots are coming. We know that they are gonna be everywhere and we want how we interact with those robots to be communal, to be dev- uh, developed by everyone that wants to develop

**[17:34](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1054s)** it, and we don't want it to be guarded behind fifty K robots. We want people to actually be working on this. So we try to put as many resources as we can towards that.

**[17:45](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1065s)** Uh, and the last thing, you can basically vibe code things with the robot. The application that I had today now of the robot just running here doing some movements, I one-shot it with Codex.

**[17:57](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1077s)** I told it like, "Hey, here's the repo for the robot. Here's what I want it to do. Make it." And it just did it. So it's not like you need a lot of knowledge to do these things.

**[18:07](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1087s)** You can really start today even if you're not a coder and you can make cool things. Uh, yeah. So thank you. [audience applauding]

**[18:20](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1100s)** Yeah. Um, I'm gonna be around. I really like the concept of this being a conversation starter, so if anyone wants to talk to me about this, go ahead. We have one minute fifty-seven seconds for questions if anyone has them.

**[18:35](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1115s)** Uh, Prince.

**[18:36](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1116s)** Are you guys considering, uh, apps outside of, uh-

**[18:43](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1123s)** Like apps that run directly on, on, on the robot

**[18:45](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1125s)** Yeah, yeah. So a lot of the apps run directly on the robot, anything that doesn't use a GPU. Uh, of course, this one has a Raspberry Pi, so you need to work with that sort of hardware.

**[18:54](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1134s)** But y- you can also use your own laptop as the hardware. Um, and we are not constrained by that. Actually, we also are not constrained by languages. You can make your apps in Java or in Python or in, I don't know, HTML, I think.

**[19:10](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1150s)** Okay.

**[19:10](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1150s)** The sky's the limit.

**[19:11](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1151s)** Okay, awesome.

**[19:14](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1154s)** Yes.

**[19:16](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1156s)** Is there, like, a system of plugins for extensibility? Like, if you want to add, like, a servo, making it, like, move around the room, something like that. Do you have something that's somewhat supported, or do you need to hack around it?

**[19:27](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1167s)** So you sort of need to hack around it, but this is maybe our fourth open source robot, and we try to make them all stack with each other. So the SO-100 and the SO-101 are arms that you can, uh, plug together, and we have something called the Kiwi, which is like a base with three wheels that Reachy

**[19:47](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1187s)** Mini just comes into, so it can sort of move around. Uh, I still haven't seen it done, but we know it fits 'cause we designed it that way. [laughs]

**[19:56](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1196s)** Yeah.

**[19:58](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1198s)** Uh, I'm really interested in your Qwen, uh, TTS work.

**[20:01](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1201s)** Yeah.

**[20:01](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1201s)** Uh, what else, what other limitations did you find with the original implementation? Like, I know the streaming stuff, like the speed. Any other things that you see Qwen TTS is lacking?

**[20:11](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1211s)** Mm. So the implementation was quite complete, but just generally slow. It felt a little bit like it's a research implementation. If you use their API, their API is actually quite fast.

**[20:21](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1221s)** So I think that was a little bit their strategy of trying to get people towards the API because the open source model isn't, uh, up there. Um, and for me, I, I've been having a lot of issues come to the repo from people that are like, "Oh, this thing doesn't work," and then I need to implement it

**[20:39](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1239s)** just because the model can do so many different things, and I didn't think of all the corner cases. But no, the original implementation is quite complete.

**[20:47](https://www.youtube.com/watch?v=0jeZfjJMfmo&t=1247s)** Uh, I'm at time, so I thank you a lot. Uh, as I said, I'm gonna be around, so if you want to talk to me, please do. Uh, and I'm going to mute this, but please mute the laptop so I can take out the cable. [applause] [outro jingle]
