---
title: "Real-time Experiments with an AI Co-Scientist - Stefania Druga, fmr. Google Deepmind"
video_id: "wNH3q9pqn0U"
url: "https://www.youtube.com/watch?v=wNH3q9pqn0U"
upload_date: "2025-07-28"
date_precision: "exact"
duration: "18:42"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3119
---

# Real-time Experiments with an AI Co-Scientist - Stefania Druga, fmr. Google Deepmind

[Watch on YouTube](https://www.youtube.com/watch?v=wNH3q9pqn0U) · uploaded 2025-07-28 · 18:42 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/wNH3q9pqn0U-real-time-experiments-ai-co-scientist))

## Transcript

**[00:00](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=0s)** [on-hold electronic music] My name is Stefania.

**[00:16](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=16s)** I'm so glad you made it until the, yeah, uh, last day of the conference and came to the robotics track. So we're gonna start with a live demo, uh, and then we'll switch to the presentation, just like to s- to kind of like swap things around.

**[00:31](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=31s)** So I'm gonna try to connect the microscope over here, uh, and let's see the other camera,

**[00:39](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=39s)** and some sensors. So my talk is about real-time, uh, science ex-- co- co-scientists. So think about pair programmers. How many of you use any form of copilot for coding?

**[00:52](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=52s)** Right. So it's just like that, but for doing things in the real world, like, uh, science experiments. So you can see here now I have this board, which is a micro:bit board with Jacdac connected, and it's measuring the temperature.

**[01:05](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=65s)** And I actually have a heat pad so I can increase the temperature and make it very, very hot, and hopefully it's not gonna melt the board. Uh, and then I can send that to my, uh, science assistant.

**[01:16](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=76s)** It's gonna analyze the data and kind of give me an answer in real time. So it's, it's telling me like, "Okay, the ambient conditions indicate like stable, dark, quiet environments," um, because it has like...

**[01:27](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=87s)** It knows it can measure all these different sensors, no buttons, um, but it sees that the temperature is twenty-six degrees. And then I can a- actually give it more context.

**[01:36](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=96s)** I can go and create a protocol and say like, "This is the type of experiment that I wanna do," um, "so whenever you give me feedback about the data or the images that I'm sending from the microscope," which I can also do, um, it's gonna be in the context of that experiment with those conditions and the, those

**[01:53](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=113s)** constraints. And of course, like, if you are actually doing that experiment several times, you can go ahead and create a custom page for your experiment, um, and it will monitor the data from the...

**[02:07](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=127s)** We're, we're gonna connect again the Jacdac. Um, it's gonna monitor and plot the data in real time, and the cool thing is also that if you want to leave your experiment running and go away, right?

**[02:20](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=140s)** Like, you could actually have cameras that are autonomous, to go back to the previous talk. They're not fully autonomous, but they can track objects. So this camera is called reCamera.

**[02:31](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=151s)** Also, by the way, all the hardware I'm showing you and all the components are open source. So right now, uh, I'm gonna set it to track me as a person

**[02:42](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=162s)** and start the tracking, and it's running a model on the camera itself, so it's gonna start like moving around to see me and see where I'm going. Um, but you could train a custom model like to track like crystal growth or specific objects that you want to monitor and in real time.

**[03:01](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=181s)** And this runs on Wi-Fi, so it can be... You can place it anywhere, um, and then control like the, the conditions in the experiments, like increase the temperature or decrease the temperature.

**[03:13](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=193s)** So, oh, it sees all of you. That's awesome. [laughs]

**[03:17](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=197s)** Um, so I'm gonna stop this for now.

**[03:21](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=201s)** So that's like a short... And here we're seeing like our temperature kind of increasing. I think my heat pad stopped. Um, but that's just like a, a simple like demo of like without having a specific experiment in mind.

**[03:37](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=217s)** And now I'm gonna switch to, oops, uh, my slides and actually show you what happens when you record much longer experiments and what it can do. Um, why do we care about co-scientists?

**[03:51](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=231s)** We're not talking yet about real-time, uh, co-scientists, just co- co-scientists in general. Like, why should you care about it? We know that there is a, a data overload in science, and there's a lot of complexity, a lot of things to parse through and analyze, and AI can really help with that.

**[04:07](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=247s)** Um, we also know that beyond the analysis of data fast at scale, they can help with generating new hypothesis and maybe identifying blind spots in prior work and in your own thinking.

**[04:19](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=259s)** And we also know that it can-- they can speed things up, right? So instead of testing one hypothesis at a time, you could test 100 hypothesis. So I got inspired to build this demo.

**[04:31](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=271s)** Uh, and by the way, the cost of all the parts, uh, is under $300, and it took me two weeks to build it, and it's open source, so you can play with it and hack it.

**[04:42](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=282s)** Um, so I got inspired to do this because of this demo from DeepMind. So this paper got published, uh, two months ago on AI co-scientists, and it was actually showing, um, not in the real life, but it was actually showing what happens when you're analyzing papers and data.

**[05:01](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=301s)** If you have a multitude of agents that can perform the different roles that we do as scientists, what are the results? So what are the roles that we do as scientists?

**[05:11](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=311s)** Like, we analyze papers, we summarize them, we look at data, we rank the options, we rank the different hypothesis. So they actually created, uh, an orchestration of different agents.

**[05:24](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=324s)** Each of them was actually working on Gemini two-- Gemini 2.0. And then, uh, with this orchestration of like ranking the different results, the different hypothesis, doing search online, doing search on papers, come up with a plan for the researcher to use.

**[05:42](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=342s)** And not only that they did that, but they actually tested it against prior discoveries, and this was super interesting. So they tested it against prior discoveries on gene transfer mechanisms.

**[05:54](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=354s)** So a discovery that took scientists 12 years, uh, it took the AI scientist two days to come up with without having seen the data. So it, it was not aware of how the gene transfer works.

**[06:06](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=366s)** This was not part of its training. Um, so, uh, we-- And

**[06:11](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=371s)** That, that was one verification by trying to replicate past results. But another one was, like, to come up with completely new hypothesis. So they used it for liver fibrof- fibrosis target treatment discovery, and the AI co-scientist came up with target, uh, uh, drugs that were actually efficient in the lab, in wet lab.

**[06:32](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=392s)** They were tested by experts. So it's not a science fiction. It's not like something in the future. It's actually happening now. Um, and for me, what was inspiring about this is, like, when we can make real discoveries in drug, drug discovery like, um, healthcare treatment, bacterial resistance, new type of materials, I think that can

**[06:57](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=417s)** be accelerated doing it, uh, in real time with a scientist. This clicker doesn't work very well. So the vision was instead of just doing it like o- on the data, like not sync, like async, and giving the researchers a plan based on the data that exists, what if we do it in real time, right?

**[07:20](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=440s)** And we formulate this hypothesis based on the empirical data we're observing in the lab in real time. Or it could be like when you're observing the robot, like, breaking down in real time, right?

**[07:31](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=451s)** So what motivated me was the results from the AI co-scientist, but also this vision from Silver and Sutton, which is they, they just published this paper, "Welcome to the Era of Experience," which is fantastic.

**[07:44](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=464s)** It's very short. If you haven't read it, I highly recommend it. And they really talk about how we're going past the era of human data, where we're only indexing and making predictions b- uh, based on the datasets that we created, and going to an era where the AI learns from the continuous environment in which we operate, right?

**[08:06](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=486s)** And especially with multimodal, when we have real-time data from images, from sensors, from audio streams, like, that is possible.

**[08:17](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=497s)** So I hope I convinced you by now that real time matters, and I wanted to show you, like, how I use my system with longer experiments. So, um, you already saw, like, the, the chat image, and I had to find experiments that I could actually do at home.

**[08:34](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=514s)** So this is the overview of the, of the system. So it's, it's a very simple React app, and it's has, like, all the input sources that you've seen live in action, like the Jacdac sensors via USB, different webcams.

**[08:49](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=529s)** You can add as many webcams as you want. Text input. It actually works with voice. I forgot to show that. You can talk to it, and it talks back.

**[08:57](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=537s)** Um, and then, uh, all of these, like, inputs become webhooks, and I can... I, I'm gonna go into more detail how I optimize each one of them.

**[09:07](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=547s)** And that gets sent to a backend which communicates with the real-time AI API. I, I use the Gemini in this case. And

**[09:16](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=556s)** I had to, uh, this is the information flow. So, um, you have the physical sensors, and for the Jacdac, I'm actually using the WebUSB API. Um, that goes to the front-end hooks, which gets pulled by the context assembly.

**[09:30](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=570s)** And the context assembly actually is always checking what sort of modalities are present. Do we have text? Do we have voice? Do we have image? Do we have a chat history?

**[09:39](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=579s)** And depending on what modality, uh, modalities are present, every single time, uh, I'm sending a message, it builds this context that gets sent to the API that gives me back a response.

**[09:52](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=592s)** And, uh, this is how the unified context assembly works. So

**[09:58](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=598s)** I guess, like, the, the very important piece here is how you're doing this con- uh, context injection depending on what sensors you have connected and the type of experiment you're defining, and making this dynamic on the fly, like when you create the protocols.

**[10:17](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=617s)** And that was the, the, tha- those were the ingredients for the code. Now let's, now let's talk about the ingredients for the hardware. So when I start doing the, the experiments, I had to list and put out all the parts that I had at my, my disposal.

**[10:32](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=632s)** Kind of like cooking, right? So it's like, "What can I make with all these sensors?" Like, these are my inputs. These are my outputs. Uh, these are my, all my cameras [chuckles] and all my cables, like, and how many boards I have.

**[10:44](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=644s)** What sort of experiments could I create with that? And

**[10:48](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=648s)** I also had the constraint of doing experiments that I can measure in real time for this talk, and also that are safe for me to do at home and I can travel with, right?

**[10:58](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=658s)** So that really narrowed down the list of things that I could play with. So one thing that I did was exploring crystallization. So you can see there, like, the crystals that I was growing, and that took longer, and I mon- I recorded the whole thing, and fermentation.

**[11:14](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=674s)** And let's dive into each one of those. So this was my lab in a box in our apartment in Tokyo. Um, the people coming to the house were very confused every day. [laughs]

**[11:25](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=685s)** Um, there was something... No explosions, though, so that was good. Uh, so for, for crystal growth, how many of you reco- remember this from chemistry? Okay. Okay. That's awesome.

**[11:37](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=697s)** So I don't need to go into great detail, but basically the, the principle is quite simple. Like, you oversaturate the solution by adding salt in hot water, and then you're, like, slowly cooling it off, and that creates this process, this, uh, this nucleation and the growth of crystals.

**[11:55](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=715s)** Now, the trick in having beautiful crystals is how you do the cooling off, right? It needs to be gradual. You need to not move, like, the, um, the liquid or the object.

**[12:07](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=727s)** So the gradual cooling and the level of humidity is what gives you beautiful crystal formation. So the main things we wanna measure in this example is what are, are, our curves for how fast the salt d- dis- uh, dissolves.

**[12:24](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=744s)** Like, where are the places where the crystals are being formed? Those are called nucleation sites. What's the growth rate of the crystals? And, um, that is affected by temperature concentration.

**[12:35](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=755s)** And oh yeah, I forgot to play this. This was, like, a sped up. So the, this was a recording from the microscope. It's moving because it actually has a fan, uh, uh, uh, blowing cool air from ice.

**[12:50](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=770s)** Uh, so that's why, like, the camera is moving. That was, uh, how I was, like, cooling it off. But you can see the data in the sensors changing on the side, and this is, like, being recorded for an extended period of time.

**[13:01](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=781s)** And then I get a CSV from the, the sensor values, and I can go and analyze that, um, and kind of get a sense for, like, what happened. Was I cooling it off too fast or too low, too, uh, slow?

**[13:15](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=795s)** Um, were my crystal, like, growing or not? And then I also played with different samples. So I had samples that I would put in the fridge and in the room and, like, at different temperatures so I could also measure and have, like, control groups for that.

**[13:29](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=809s)** And then once I have that CSV data, I can plot it, right? So I can actually see what was my crystal growth rate, um, and if my temperature was, like, the best, and I can plot that for the different samples.

**[13:43](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=823s)** And right now, I don't have that integrated live on the platform, but that's coming. Um, so I had to write a separate script to get the CSV data and create these visualizations.

**[13:55](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=835s)** Um, and the insight I got from this is that the crystal formation is actually, uh, not gradual, that it happens in bursts. Um, so that, that was something that surprised me when I looked at the data.

**[14:07](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=847s)** So once the critical saturation is reached, there's, like, sudden crystal growth formation. So it's not, like, something that it's kind of, like, slowly growing, but, uh, it grows in bursts.

**[14:16](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=856s)** Uh, and here is, like, 40 minutes recording of the crystal growth, like, super sped up, so you can kind of see how the humidity and the temperature was changing.

**[14:28](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=868s)** And the, the next one was... How am I doing on time? Because I have a lot of things. Okay. Uh, I might skip over fermentation just in interest of time, but, um, I'm sure all of you have dealt with fermentation in sh- some shape or form, even if it was liquid having to benefit the, the outf- uh,

**[14:48](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=888s)** the end result. Um, but the, the insight here is to actually control how much salt and sugar we put into the different, uh, dough and then measure and, and then also change the temperature and measure the growth rate, uh, and the CO2.

**[15:05](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=905s)** And, uh, that was the fermentation, and I also have, like, a sped up recording of the data collection.

**[15:14](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=914s)** And, uh, I already showed you the reCamera and the fact that it's mobile and it can track objects. Um, this is the education version. Uh, if you wanna play with some of these things and just kind of do your own experiments, uh, please, like...

**[15:28](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=928s)** The lab mine that I showed you is not deployed yet, but it will be, and the code will be open source. But this you can play with. You need to put your own API. [laughs]

**[15:37](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=937s)** But it runs on the phone, and you can test the camera for now. Uh, and if you have a micro:bit or you wanna connect mine, um, you're welcome to, to try it.

**[15:47](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=947s)** And let me know if the QR doesn't work. And yeah, this, this is a version kind of, like, for, to teach it to kids. Um, and I wanted to end by talking a little bit about the open source ecosystem that can support this type of initiative to go beyond the demo and kind of like a cool experimentation

**[16:07](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=967s)** to a real s- uh, real solution in, uh, for scientists and builders. So there's an entire open source ecosystem for recreating all the lab equipment, but then also for creating machines that can support the automation of pipetting and, like, doing all the, um, analysis that you need to do in a lab and all the manipulation that you

**[16:30](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=990s)** need to do in a lab. The Jubilee Motion platform, it's actually coming from University of Washington where I did my PhD. It's open source. Um, and there's an open bioreactor, and there's actually a workshop that just took place in April at UW where they had people for a week hacking on creating different solutions for automating la- uh,

**[16:53](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=1013s)** s- um, scientific experiments in the lab. So anything from, like, droplet manipulation to robot handling liquids and mixing, like, vials and things like that, and other application with Jubilee.

**[17:06](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=1026s)** So definitely check them out. And for the future, uh, this is my last slide, you can imagine that based on the samples that we're collecting from these cameras and sensors and voice, it's much easier to create simulations.

**[17:26](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=1046s)** So we need to, we n- uh, don't need to be limited by the experiments we're doing in real life, but those experiments that we're doing in real life are gonna inform realistic simulations, right?

**[17:37](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=1057s)** So I could actually create a simulation of my crystal growth, but more useful stuff, right, like bacteria colony growth, and run those simulations with the lab conditions and then identify what are the best conditions for the experiment and create those conditions in the real life.

**[17:55](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=1075s)** So very excited about integrating simulation, and I think that's where the, this is going. Uh, that was me. Uh, if you wanna read more about, uh, my projects and the paper and all the open source projects, I do a lot of work in education as well.

**[18:11](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=1091s)** It's all on my website. And as Ben mentioned this morning, we are going to do an AI education summit, uh, and very excited about that. Uh, some of you who saw my talk, like, in New York or last year know how much, how passionate I am about, about education.

**[18:28](https://www.youtube.com/watch?v=wNH3q9pqn0U&t=1108s)** Um, so I hope you can join us for the summit. I really appreciate you coming to the talk today, and, uh, I'll be around. Thank you so much. [upbeat music]
