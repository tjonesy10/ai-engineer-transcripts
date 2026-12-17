---
title: "OpenClaw in Your Hand: Building a Physical AI Terminal - Lech Kalinowski, Callstack"
video_id: "akk6KRlcwW4"
url: "https://www.youtube.com/watch?v=akk6KRlcwW4"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "24:36"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2463
---

# OpenClaw in Your Hand: Building a Physical AI Terminal - Lech Kalinowski, Callstack

[Watch on YouTube](https://www.youtube.com/watch?v=akk6KRlcwW4) · uploaded 2026-06-28 · 24:36 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/akk6KRlcwW4-openclaw-in-your-hand-building-physical-ai))

## Transcript

**[00:02](https://www.youtube.com/watch?v=akk6KRlcwW4&t=2s)** Probably all of you once planned the cleanup activities, and you can imagine I also planned one weekend to

**[00:11](https://www.youtube.com/watch?v=akk6KRlcwW4&t=11s)** cleanup of my basement, and I just, uh, went there, uh, and want to clean up all of the stuff there, you know, throw up, uh, old washing machine. And I just look at the corner there and realize there's something weird there lying on the floor.

**[00:34](https://www.youtube.com/watch?v=akk6KRlcwW4&t=34s)** So I just grab it, look at the, the strange device, looks a bit familiar, but a bit old, like from '80s, with keyboard, but with a weird displays, of course, covered with dust.

**[00:51](https://www.youtube.com/watch?v=akk6KRlcwW4&t=51s)** I just take it to my hand, look at it,

**[00:56](https://www.youtube.com/watch?v=akk6KRlcwW4&t=56s)** and I was completely surprised that, um, device have a shell and it's on.

**[01:07](https://www.youtube.com/watch?v=akk6KRlcwW4&t=67s)** So, um, I used my superpowers skills in a terminal, and just I provided there a simple question,

**[01:20](https://www.youtube.com/watch?v=akk6KRlcwW4&t=80s)** "Who am I?" And the device responds in the weirdest way I could even imagine,

**[01:28](https://www.youtube.com/watch?v=akk6KRlcwW4&t=88s)** in the natural we- language. So the story I just described to you, it can be a great story for a marketing.

**[01:40](https://www.youtube.com/watch?v=akk6KRlcwW4&t=100s)** But honestly, mmm, I just wanted to build a device which is physical and AI native, like the device which comes from the future.

**[01:57](https://www.youtube.com/watch?v=akk6KRlcwW4&t=117s)** Hello. My name is Lech Kalinowski. I hold a PhD in physics, and today I want to present you a device and a backend and a system I built over last couple of months.

**[02:14](https://www.youtube.com/watch?v=akk6KRlcwW4&t=134s)** And the whole story begins because I just simply wanted to build

**[02:20](https://www.youtube.com/watch?v=akk6KRlcwW4&t=140s)** a remote controller to my OpenClaw instance on my DGX Spark.

**[02:31](https://www.youtube.com/watch?v=akk6KRlcwW4&t=151s)** And, um, the story is simple because when you are just first think about, uh, LLMs, then you're not thinking about the audio, about the generative, uh, generative, uh, videos or pictures.

**[02:50](https://www.youtube.com/watch?v=akk6KRlcwW4&t=170s)** First, you're thinking about the text. And then I just get a bright idea that maybe I can use some kind of better display to read and type with my LLM.

**[03:06](https://www.youtube.com/watch?v=akk6KRlcwW4&t=186s)** F- of course, on the market, there is a electronic paper, but, um, I realized electronic paper can be a bit slow. Of course, it's perfect for reading,

**[03:18](https://www.youtube.com/watch?v=akk6KRlcwW4&t=198s)** but if you just want to provide dynamically text to it, you probab- probably need a faster display. And then I just, uh, used and, uh, in my design,

**[03:33](https://www.youtube.com/watch?v=akk6KRlcwW4&t=213s)** uh, a simple connection of a OLED display, the small one, one color,

**[03:43](https://www.youtube.com/watch?v=akk6KRlcwW4&t=223s)** with the electronic paper display. And then with this simple, let's say, dual display approach, I realized I can build quite a powerful and energy-efficient terminal to

**[04:01](https://www.youtube.com/watch?v=akk6KRlcwW4&t=241s)** play with my claw. And, um, of course, behind it, uh, there is, uh, some kind of lot of complications because from one side, I just wanted to build a remote control, but from other side, there is such a niche on the market,

**[04:26](https://www.youtube.com/watch?v=akk6KRlcwW4&t=266s)** and this is the AI-native operational systems. And when I just started to think more clearly about it, I just realized I can build such a system for my purposes, but not with the super powerful co- powerful computers, but with a small microcontrollers.

**[04:48](https://www.youtube.com/watch?v=akk6KRlcwW4&t=288s)** And I just design a system built in, let's say, with a, uh, with a, say, uh, four classes. One is the internal shell to control the terminal itself, you know, system settings, basic configurations, Wi-Fi connection.

**[05:09](https://www.youtube.com/watch?v=akk6KRlcwW4&t=309s)** And within my idea to build an AI-native device, I build an assist control and, uh, one thing which really surprised me, and I will explain you later, RPG mode.

**[05:28](https://www.youtube.com/watch?v=akk6KRlcwW4&t=328s)** And, uh, here it is. I started to prototype DGX Spark at the,

**[05:37](https://www.youtube.com/watch?v=akk6KRlcwW4&t=337s)** um, at the background here on the picture, two displays. One, it's a live surface. That means the dynamic part. You can type the whole text provided is written there.

**[05:54](https://www.youtube.com/watch?v=akk6KRlcwW4&t=354s)** And when you are just trigger action, hit Enter, then the whole render also happens on the second bistable electronical paper

**[06:09](https://www.youtube.com/watch?v=akk6KRlcwW4&t=369s)** But, um, there is a lot of complications and lot of tech and lot of steps you need to do to get an clear user experience and clear interface. So I just found out a lot of the, uh, different approaches how to render properly on the two displays, properly, uh, render the,

**[06:34](https://www.youtube.com/watch?v=akk6KRlcwW4&t=394s)** the, the, the interface. I just interact to control my LLMs and to get in responses and to do whatever I want with my DGX Spark through the, through the OpenClaw.

**[06:45](https://www.youtube.com/watch?v=akk6KRlcwW4&t=405s)** And this is the... one of the approaches that you can just

**[06:50](https://www.youtube.com/watch?v=akk6KRlcwW4&t=410s)** have fixed static buffers and render one-bit images stored in the,

**[06:59](https://www.youtube.com/watch?v=akk6KRlcwW4&t=419s)** in the memory. That means the pages live in a pre-allocated memory. There's, uh, no markdown engine, uh, and no malloc on the MCU side.

**[07:17](https://www.youtube.com/watch?v=akk6KRlcwW4&t=437s)** I just wanted really to show you how the system is really complicated here, and this is, uh, not because I just,

**[07:27](https://www.youtube.com/watch?v=akk6KRlcwW4&t=447s)** uh, wanted to use that much components. It's because there is a huge need to build a, to build a power, um, management system,

**[07:39](https://www.youtube.com/watch?v=akk6KRlcwW4&t=459s)** uh, because I just blow up two displays over my, uh, prototype build, and, um,

**[07:48](https://www.youtube.com/watch?v=akk6KRlcwW4&t=468s)** I just, uh, needed to be sure that the current and the voltage is stable as possible. So here inside, you have an MCU, which is ESP32 dual-core microcontroller.

**[08:03](https://www.youtube.com/watch?v=akk6KRlcwW4&t=483s)** Here you have an OLED display, keyboard, and a encoder, and of course, the mentioned, um, power supply.

**[08:16](https://www.youtube.com/watch?v=akk6KRlcwW4&t=496s)** But the AI-native end-to-end device is not, uh, let's say that simple because of the, you know, high power consumption and the, and the hunger for the compute capabilities of your device.

**[08:32](https://www.youtube.com/watch?v=akk6KRlcwW4&t=512s)** So here is a full backend created. That means I just created a full backend, and here's the presented architecture of it, that first we have a Vault firmware deployed on the, uh, on the terminal, and there's a huge backend which, um, handle all of the, um, all of the agentic work with the OpenClaw and handle the LLM.

**[08:57](https://www.youtube.com/watch?v=akk6KRlcwW4&t=537s)** I just want to point out here, um, within my today's presentation, I just, uh, want to demonstrate you, um, the device connected to, um, uh, open source GPT 120 billion parameters model.

**[09:15](https://www.youtube.com/watch?v=akk6KRlcwW4&t=555s)** Um, and I just serve that model with the, let's say, most possible optimal way using, uh... And I, I, I use their TensorRT, uh, serving system. And I just exposed OpenAI style, uh, to, uh, also like LLM proxy because I just hit a lot of walls with the other open source models, um,

**[09:40](https://www.youtube.com/watch?v=akk6KRlcwW4&t=580s)** because that not all models match the style of the OpenAI API.

**[09:50](https://www.youtube.com/watch?v=akk6KRlcwW4&t=590s)** Um, as I said, uh, the first idea was to build and, mm, play with the OpenClaw through that terminal, and this is the stuff I just do with this.

**[10:04](https://www.youtube.com/watch?v=akk6KRlcwW4&t=604s)** Here you can look at the picture and see an example. I was po- uh, I was possible, uh, to hit a command, like write a Java example, uh, and store it on my local machine, and OpenClaw with the, with the LLM support just did work and make it happened.

**[10:28](https://www.youtube.com/watch?v=akk6KRlcwW4&t=628s)** Okay, and here's my field notes, the things that doesn't go as expected. Uh, lessons learned. Uh, first of all, the, uh, software I2C, uh, because I just wired up, uh, things there, and it doesn't work correctly.

**[10:48](https://www.youtube.com/watch?v=akk6KRlcwW4&t=648s)** Um, and there's a way to, um, to do proper control over, over I2C without any additional physical pull-ups mounted.

**[11:01](https://www.youtube.com/watch?v=akk6KRlcwW4&t=661s)** From other side, GPIO thirteen, um, there's a silent failure. Uh, there was a need to move to the other port, uh, to, um, to be sure that everything works correctly.

**[11:17](https://www.youtube.com/watch?v=akk6KRlcwW4&t=677s)** From other side, a need to build up the regulator, the power, mm, supply, um, the whole unit of the power supply, uh, because the, the regulator, uh, kills the OLED and, and fragile parts of the display, and it cost me a lot of time and, and, uh, getting the replacement parts

**[11:42](https://www.youtube.com/watch?v=akk6KRlcwW4&t=702s)** from the market took so long, a couple of weeks. And the last part, uh, quality of your parts. That means encoder cheap and low quality give me a lot of rotational noise, and there was a need to build up the, the pull-ups and to,

**[12:03](https://www.youtube.com/watch?v=akk6KRlcwW4&t=723s)** and to, uh, wire it up additional condens-condensators there.

**[12:08](https://www.youtube.com/watch?v=akk6KRlcwW4&t=728s)** But, uh, this is the funnest stuff. Um, my favorite one

**[12:14](https://www.youtube.com/watch?v=akk6KRlcwW4&t=734s)** Um, because the, this part really surprised me. Um, you already know there's a huge part called, um, RPG, and behind it is a bit sad maybe story. Um, because, um, I just never played RPG's game, like, on the paper.

**[12:32](https://www.youtube.com/watch?v=akk6KRlcwW4&t=752s)** That means with a, with a lot of friends, you, you can go to a, uh, to apartment, you know, open a book and make an, uh, someone a g- a game master, uh, and play in a real text-based RPG.

**[12:48](https://www.youtube.com/watch?v=akk6KRlcwW4&t=768s)** And after a lot of those years, I just never tried it, but I built, um, a RPG game and a console,

**[13:00](https://www.youtube.com/watch?v=akk6KRlcwW4&t=780s)** um, which give me a pure experience of, uh, text-based, um, RPG games, role-playing games.

**[13:09](https://www.youtube.com/watch?v=akk6KRlcwW4&t=789s)** And, um, actually, I- it's a bit funny, um, because those device,

**[13:17](https://www.youtube.com/watch?v=akk6KRlcwW4&t=797s)** it's really, like, perfect fit for that kind of gaming. Uh, uh, I build out an NPC and memory around that. I just created the mood of the world, the contents, omnis, and I just used all of the, you know, the LLM, um, advantages to build, uh, the best, uh, role-play game experience ever.

**[13:42](https://www.youtube.com/watch?v=akk6KRlcwW4&t=822s)** Um, I just created four different worlds. From one side, I just wanted to build something cyberpunk related. From other side, I just wanted something, uh, The Witcher part related.

**[13:53](https://www.youtube.com/watch?v=akk6KRlcwW4&t=833s)** That means some kind of fantasy world with dragons. But also my, uh, favorite one is the, is the void in, in a deep space somewhere, um, in the cosmos.

**[14:06](https://www.youtube.com/watch?v=akk6KRlcwW4&t=846s)** And, uh, this is really, uh, um, really good example how we can just use, uh, generative AI to build, uh, computer games. From one side, I just, uh, generate the characters, their m- worlds, maps, skills, uh, and all of those converted with the mechanics I just described at the beginning of that, uh, presentation with the one

**[14:31](https://www.youtube.com/watch?v=akk6KRlcwW4&t=871s)** bit, uh, memory allocation. That means all of the pictures transform to the, uh, to the m- matrices, to the, uh, to the, to the maps.

**[14:42](https://www.youtube.com/watch?v=akk6KRlcwW4&t=882s)** And, um, one, um, important, uh, important thing, actually, uh, the device is really bulletproof. Um, if the OLED doesn't work, you... the E-paper works. If the cardboard doesn't work, that means the keyboard, um, then you, you have an encoder.

**[15:04](https://www.youtube.com/watch?v=akk6KRlcwW4&t=904s)** Wi-Fi fails, you always can use your, uh, local, uh, shell. Um, and, um,

**[15:15](https://www.youtube.com/watch?v=akk6KRlcwW4&t=915s)** funny stuff, the area of the intellectual property there. I just, uh, do some kind of research in the field, and everyone just want to build the devices around the audio interfaces, the video capture, you know.

**[15:32](https://www.youtube.com/watch?v=akk6KRlcwW4&t=932s)** For... But for the quiet places, when you just want to, you know, sit down, keep calm, and play your RPG game, you don't need any of the, you know, colorful, powerful displays, you know, LEDs, you know, popping up with the colors and all of the, uh, distractions, commercials, web pages, and other things.

**[15:54](https://www.youtube.com/watch?v=akk6KRlcwW4&t=954s)** Sometimes you just want to sit down and, and, you know, do, do the right job with a, with a, with a OpenClaw or, or, or, you know, just chat with your LLM, read and write, uh, in a quiet environment without any of the distractions.

**[16:10](https://www.youtube.com/watch?v=akk6KRlcwW4&t=970s)** And there's a niche on the market. Uh, so I also decided to build a- the provisional patent here in that field, and maybe it will brings, uh, commercial device in the future to a,

**[16:25](https://www.youtube.com/watch?v=akk6KRlcwW4&t=985s)** to a market. Some numbers. Mm, in my project, uh,

**[16:33](https://www.youtube.com/watch?v=akk6KRlcwW4&t=993s)** I just pushed one hundred and th- thirty commits, around three months of work.

**[16:41](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1001s)** Um, two dip- displays. Each of the display do other job. Four modes, four worlds for gaming. In general, sixteen, um, classes. That means you can generate RPG worlds inside of it.

**[16:58](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1018s)** Firmware is, is really tiny, really small, and works extremely fast. And, um, everything is powered by one single, uh,

**[17:09](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1029s)** um, polymer cell, lithium polymer cell. Um, but, uh, maybe

**[17:21](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1041s)** some remarks, some takeaways. Match the displays to the job.

**[17:26](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1046s)** Uh, there's a plenty of them on the market. Keep the model off the metal because it's really heavy. That means for now we don't have such a models which runs really on the super tiny MCUs.

**[17:39](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1059s)** In, it means LLMs. And track a narnative, narrative. The context really matters in LLMs, and in general, not

**[17:51](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1071s)** numbers. So here I also record, uh, the demo, the usage, how the device work, and some kind of,

**[18:03](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1083s)** uh, some kind of, um, last, um, last session. Um, please enjoy, and I will place a couple of comments there.

**[18:41](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1121s)** Device is booting, connecting to a local Wi-Fi network. Here's the welcome screen

**[18:50](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1130s)** and the main screen. Small display. [keyboard clicking] Keyboard for simple

**[19:09](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1149s)** help command. Here you have all of the things you can do with the device.

**[19:22](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1162s)** There's also a tutorial for gaming and tutorial for the device itself. Uh, and when you just switch it on for the first time, then you need to or can go, you, you don't have to, but you can go through the tutorial itself to learn how to use it. [keyboard clicking]

**[19:49](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1189s)** Usage of the OpenClaw agent. That means right now I'm just checking my DGX Spark

**[19:55](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1195s)** and want to look at the disk space.

**[20:12](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1212s)** Here is it. [keyboard clicking]

**[20:40](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1240s)** Let's maybe now look on the-- my favorite

**[20:45](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1245s)** part with, uh, gaming.

**[21:17](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1277s)** Four worlds, Alderan, Neon Nabas, The Hollows, and Voidreach.

**[21:44](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1304s)** You can select your, mm, your character. And the LLM just generates the stuff.

**[22:08](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1328s)** Everything is generated there, um, pictures, uh, uh, personalities of the, of the people, and here there's a mood, there's a breach, you're in the deep space and can't

**[22:24](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1344s)** deep dive into the other world.

**[22:50](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1370s)** Yeah. So that's it.

**[23:12](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1392s)** Mm, that was the, the video. Funny part is that, uh, the game like this without the three-dimensional graphics use the most advanced NVIDIA, uh, processor, um, mounted in the DGX Spark.

**[23:30](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1410s)** That means the, the, the this is the backend currently. I just, uh, prepare for this demonstration. So the quiet game with the, you know, text interface requires the, the most powerful computer, uh, computer graphics card in the, in the world.

**[23:50](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1430s)** And maybe another thing is that, uh, the presentation was about the handheld device to control, uh, agent and OpenClaw with the local LLMs. But in general, it was about the Game Boy, the device to, to play, uh, with LLMs.

**[24:12](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1452s)** Thank you for the attention, and thank you very much for the, mm, for the Callstack support because I'm just working at Callstack in the technological incubator, uh, and, uh, the whole work was supported by, by, uh, Callstack company.

**[24:32](https://www.youtube.com/watch?v=akk6KRlcwW4&t=1472s)** Thank you very much.
