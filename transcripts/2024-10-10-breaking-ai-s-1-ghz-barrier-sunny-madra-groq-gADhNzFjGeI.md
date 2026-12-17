---
title: "Breaking AI's 1-GHz Barrier: Sunny Madra (Groq)"
video_id: "gADhNzFjGeI"
url: "https://www.youtube.com/watch?v=gADhNzFjGeI"
upload_date: "2024-10-10"
date_precision: "exact"
duration: "20:11"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4012
---

# Breaking AI's 1-GHz Barrier: Sunny Madra (Groq)

[Watch on YouTube](https://www.youtube.com/watch?v=gADhNzFjGeI) · uploaded 2024-10-10 · 20:11 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/gADhNzFjGeI-breaking-ais-1-gigahertz-barrier))

## Transcript

**[00:00](https://www.youtube.com/watch?v=gADhNzFjGeI&t=0s)** [on-hold music] What we really wanted to pay homage to today is, um, actually, you know, just twenty-five years ago, we crossed the one gigahertz speed barrier, uh, in microprocessors.

**[00:24](https://www.youtube.com/watch?v=gADhNzFjGeI&t=24s)** What's really crazy is, um, when, when we started thinking about this talk, I actually thought it happened a lot before nineteen ninety-nine. Uh, and I just kinda remember my own, uh, arc of, um, getting involved with computers.

**[00:36](https://www.youtube.com/watch?v=gADhNzFjGeI&t=36s)** But really, it was nineteen ninety-nine. I had to kinda double and triple-check it. This is the exact press release when, uh, Intel broke the one gigahertz speed barrier. And obviously, that was interesting, you know, for a couple of perspectives.

**[00:49](https://www.youtube.com/watch?v=gADhNzFjGeI&t=49s)** One, it was this, you know, really big number and moment, but two, it was really after this that, um, you know, Intel started to change about how they think about processors would be used, and they went for, I guess, you know, multicores and things like that.

**[01:02](https://www.youtube.com/watch?v=gADhNzFjGeI&t=62s)** And, and it's really something that we need to think about w- in terms of what's gonna happen with LLMs. And, and really, if you go back to the, the rate of increase, it only took, uh, you know, about two decades to get three u- orders of magnitude speed improvement in, in microprocessors.

**[01:19](https://www.youtube.com/watch?v=gADhNzFjGeI&t=79s)** And so if we s- take a step now and look at where we are with LLMs and we think about anywhere close to the speed of innovation, and in fact, you know, what we hear a lot of people talk about, um, you know, including Jensen, is that we're beyond the sort of curve of Moore’s law.

**[01:33](https://www.youtube.com/watch?v=gADhNzFjGeI&t=93s)** So we're actually innovating even faster than that in, in LLMs today. Um, you know, just to look at what we've been able to do at Groq, just in a short amount of time, um, s- you know, this is between April and June of this year, you know, we were able to increase the speed of Llama 3, uh,

**[01:51](https://www.youtube.com/watch?v=gADhNzFjGeI&t=111s)** 8B by over fifty percent. And so, uh, the improvements that are happening in this area are really, really quick and, and super exciting, and we're really kinda keen to kind of dive into what could happen here.

**[02:05](https://www.youtube.com/watch?v=gADhNzFjGeI&t=125s)** Um, and so let, let's think about, like, the state-of-the-art, right? And so, um, you know, there's models today that, you know, we can process and others can process that's a huge inputs.

**[02:15](https://www.youtube.com/watch?v=gADhNzFjGeI&t=135s)** Say, on the equivalent of, you know, ten thousand input tokens per second, which gets you down to, say, a third of a second across, you know, processing all of those.

**[02:23](https://www.youtube.com/watch?v=gADhNzFjGeI&t=143s)** And when you do that, you actually end up with these capabilities, um, from a, you know, speed perspective that far exceed human capabilities for both integrating and analyzing information, and it's happening, um, you know, really, really fast.

**[02:37](https://www.youtube.com/watch?v=gADhNzFjGeI&t=157s)** The example I like to talk about here, um, and I don't know if you've used this, but I highly recommend it. It's this, um, you know, really cool service called Globe.Engineer.

**[02:48](https://www.youtube.com/watch?v=gADhNzFjGeI&t=168s)** And what it does is you give it a task, uh-- or, you know, so it says I'm here. And I think the example I use here, "Help me plan a trip to New York to try, you know, the best pizza," or something like that.

**[02:58](https://www.youtube.com/watch?v=gADhNzFjGeI&t=178s)** And what it will do is it, and, you know, I, I couldn't even capture the whole screen here, but it'll basically figure out all the different elements that have to happen, and it's doing this live online.

**[03:07](https://www.youtube.com/watch?v=gADhNzFjGeI&t=187s)** It's connected to the Internet. So everything from the flights to the taxi options to the hotel options and then the food options and then itinerary and how I can do it.

**[03:17](https://www.youtube.com/watch?v=gADhNzFjGeI&t=197s)** And it, you know, it does it all in, you know, maybe less than five seconds. And if you think about what's really happening there, and I like to, you know, think about when I tr- uh, plan for trips myself, I end up basically opening, you know, tens to sometimes even hundreds of tabs, and those tabs each have,

**[03:34](https://www.youtube.com/watch?v=gADhNzFjGeI&t=214s)** like, a, like, a research stream happening for me. And now all of that is solved in, like, you know, a simple interface, you know, really enabled by these LLMs being able to, one, input, uh, process tokens, input tokens faster, and then ultimately output tokens faster.

**[03:49](https://www.youtube.com/watch?v=gADhNzFjGeI&t=229s)** And it's really giving us, um, a huge edge up in how we operate as humans. Um, and you know, where does this all go? Like, if we start thinking about, um, you know, human superintelligence, uh, and optimizing and accelerating models, it really takes us to, like, interesting paradigms here.

**[04:07](https://www.youtube.com/watch?v=gADhNzFjGeI&t=247s)** And, you know, we'll talk about this more in a second, but, like, the, you know, the, the high-level way to think about it is, what if an LLM, you know, really becomes either, like, an operating system or, like, the core of, you know, how we think about compute today, and we com- we think about it completely differently

**[04:23](https://www.youtube.com/watch?v=gADhNzFjGeI&t=263s)** than any of the approaches that we've had before. Um, you know, the way we program these things, the way our expectations are over how they analyze things. And so we're really...

**[04:32](https://www.youtube.com/watch?v=gADhNzFjGeI&t=272s)** You know, that's interesting in terms of where this is going in terms of superintelligence and staying away from AGI, but more about changing the paradigm from where we are today.

**[04:43](https://www.youtube.com/watch?v=gADhNzFjGeI&t=283s)** And, you know, the thing that crosses my mind here is what happened in the Industrial Revolution. You know, if we think about three industries, let's think about making food, making cars, and making clothes.

**[04:55](https://www.youtube.com/watch?v=gADhNzFjGeI&t=295s)** All of those before the Industrial Revolution were bespoke, right? So you'd have, you know, people that would make one or two cars a day. You'd have people work on farms that could, you know, maybe farm for less than a city, even a small village, or someone that was making sweaters could, you know, make them, you know, one,

**[05:11](https://www.youtube.com/watch?v=gADhNzFjGeI&t=311s)** one a day or maybe even one a week. And when we had the Industrial Revolution show up, we basically had this ability to make hundreds or thousands of cars a day, food, farming at a scale that could be national, uh, clothing that could be made at national scale.

**[05:24](https://www.youtube.com/watch?v=gADhNzFjGeI&t=324s)** And we're really... You know, we haven't had that in technology. Um, the arc of technology has been, um... And this isn't my own framework. It comes from Paul Maritz, uh, you know, who was a, a longtime Microsoft guy and then, uh, VMware and then Pivotal, where, where he and I met.

**[05:41](https://www.youtube.com/watch?v=gADhNzFjGeI&t=341s)** Um, you know, he said, "The first era of computing was just taking paper processes and making them digital." And he goes, "That's evident in the way if you think about how the operating system is structured: files, folders, inbox, outbox.

**[05:54](https://www.youtube.com/watch?v=gADhNzFjGeI&t=354s)** Those are all paper processes that got turned into, you know, digital processes. The next era for us was basically making those things connected," right? That's the Internet era. And what we've been through now, you know, maybe in the last fifteen years, is form factor changes, right?

**[06:09](https://www.youtube.com/watch?v=gADhNzFjGeI&t=369s)** Either pushing things into the cloud for scale or mobile so you can do it on your phone. But finally, with AI, we're, we're starting to get to a place where we have the industrialization in the same way we saw for those, you know, manufacturing and physical industries.

**[06:22](https://www.youtube.com/watch?v=gADhNzFjGeI&t=382s)** We see that for technology. So, you know- 18 or maybe 24 months ago, if you needed to have a, um, a Photoshop made of some kind of artifact that you were going to put in a presentation, you'd go to your designer, and maybe the designer would make one or two a day for you.

**[06:39](https://www.youtube.com/watch?v=gADhNzFjGeI&t=399s)** Now you can go to Midjourney and get a thousand made in the next minute if you want to. So we're going through that same kind of industrialization for tech- technology.

**[06:47](https://www.youtube.com/watch?v=gADhNzFjGeI&t=407s)** And if we just dive in deeper here into, you know, where we go as we can get into like ten thousand complex decisions per second just by getting this down to, you know, point one milliseconds.

**[06:57](https://www.youtube.com/watch?v=gADhNzFjGeI&t=417s)** And then if we, if we really, really kind of start increasing that, it does become viable to think about the core of our computing becoming an LLM. And I think this is a real challenge for a lot of people because we, you know, obviously we have existing paradigms that we're really, really locked into.

**[07:13](https://www.youtube.com/watch?v=gADhNzFjGeI&t=433s)** But this paradigm shift is fundamentally different in terms of how software will be built, how software will run, and how software will scale. And we don't think about it too much today because we think about the speed associated with, um, you know, running LLMs and their capabilities.

**[07:30](https://www.youtube.com/watch?v=gADhNzFjGeI&t=450s)** But if we can imagine the same, uh, growth that we saw in CPUs happen in this era, um, we can imagine that the, the core of these devices change to become, you know, something...

**[07:42](https://www.youtube.com/watch?v=gADhNzFjGeI&t=462s)** And this is, again, hat tip to Karpathy. This is a diagram that he drew. But we can imagine an LLM being a core at, you know, whether what happens in video and audio.

**[07:50](https://www.youtube.com/watch?v=gADhNzFjGeI&t=470s)** We're starting to see that today, what happens in our browsers, how we interact with other LLMs, how we interact with, you know, code interpreters and even our file systems and how we interact with those type of things.

**[08:02](https://www.youtube.com/watch?v=gADhNzFjGeI&t=482s)** And so what is the art of possible if we start doing this? And so, uh, I'll just kind of rattle off some things here that, you know, crossed our minds as we were putting this presentation together.

**[08:12](https://www.youtube.com/watch?v=gADhNzFjGeI&t=492s)** Um, you know, we really don't spend a lot of time thinking about it, but many responses today, um, in LLMs are, are sort of near real time. They're at sort of reading speed.

**[08:23](https://www.youtube.com/watch?v=gADhNzFjGeI&t=503s)** But if we go to like instantaneous responses and decision-making, this becomes a lot faster. Again, this is really evident when you think about something like that Globe example I showed.

**[08:32](https://www.youtube.com/watch?v=gADhNzFjGeI&t=512s)** What you're really able to do there is take a task that would probably take you either an afternoon or evening or a number of evenings, and it's done in just a few seconds for you.

**[08:41](https://www.youtube.com/watch?v=gADhNzFjGeI&t=521s)** Um, and then there's personalized experiences. You know, today we don't really have a lot of personalized experiences happening. We're starting to see elements of it. You know, I think, uh, OpenAI has started to launch a number of features that allow it to understand, you know, specifics of your world.

**[08:56](https://www.youtube.com/watch?v=gADhNzFjGeI&t=536s)** It could be your pets' names or kids' names or spouses' names. But really, I think, you know, where this goes to, and a lot of people push on this.

**[09:03](https://www.youtube.com/watch?v=gADhNzFjGeI&t=543s)** I know, you know, two of my friends, uh, you know, Bill Gurley and Brad Gerstner, they talk about this a lot on their pod, where they really view personalization as the next major frontier.

**[09:13](https://www.youtube.com/watch?v=gADhNzFjGeI&t=553s)** And personalization and speed are going to go hand in hand if we're going to make that work kind of seamlessly for folks. I think next is kind of a, a universal natural language processing.

**[09:24](https://www.youtube.com/watch?v=gADhNzFjGeI&t=564s)** And so if we think about our interface today to software, it's, you know, it-- we, you know, we started with sort of point and click and keyboards. Uh, we've gone to touch with our, you know, mobile devices.

**[09:37](https://www.youtube.com/watch?v=gADhNzFjGeI&t=577s)** But really, you know, you start to see the power of this and, you know, I think everyone's been super excited for the release of GPT-4o, uh, the voice agents.

**[09:45](https://www.youtube.com/watch?v=gADhNzFjGeI&t=585s)** We, we-- I don't think we've fully got there yet, but I think we've showed the art of the possible there with what they were able to do with voice and then that kind of mixed interaction.

**[09:54](https://www.youtube.com/watch?v=gADhNzFjGeI&t=594s)** I would say like, you know, we refer to it as sort of like XRX, where it's like any type of input reasoning and any type of output. Um, you know, the example I like to tell people there, if you're trying to order something, you may want to interact with an agent in voice, but you may want to

**[10:08](https://www.youtube.com/watch?v=gADhNzFjGeI&t=608s)** see the responses in text. And so think about if you're trying to book your haircut and you want to say, "Well, tell me what times are available." And then, you know, it tells you, "Well, there's nine AM and eleven AM and three thirty and five thirty."

**[10:20](https://www.youtube.com/watch?v=gADhNzFjGeI&t=620s)** That's hard to remember if it's just coming back to you in voice. So you want to basically have these interactions that are multimodal and kind of touches on my second point there.

**[10:28](https://www.youtube.com/watch?v=gADhNzFjGeI&t=628s)** And I think we're going to start to see a lot more of those, uh, interface changes as well.

**[10:34](https://www.youtube.com/watch?v=gADhNzFjGeI&t=634s)** Um, you know, advanced virtual assistants, this is like complex t-task scheduling. I think a lot of what we'll see in the back half of just this year is, uh, you know, agents start to become much more, uh, complex and a lot of focus from LLM providers as well, I think on making, uh, you know, complex tasks something

**[10:52](https://www.youtube.com/watch?v=gADhNzFjGeI&t=652s)** that are solved. It's, it's interesting today because we measure the efficacy of a LLM through generally single shot. And I think we do that because of, you know, going back to that where we, you know, the start of the conversation, which is the performance barrier.

**[11:07](https://www.youtube.com/watch?v=gADhNzFjGeI&t=667s)** But naturally, if you even take any existing LLM today and multi-shot it, its scores get a lot better. And there was a couple papers that came out recently that showed if you just had multiple agents working together on a problem, they can far ex-- of, of a less, uh, ca-- you know, less parameter model, they can compete

**[11:24](https://www.youtube.com/watch?v=gADhNzFjGeI&t=684s)** with higher parameter models just by doing sort of multi-shot reasoning or working together. And so I think we'll see a lot more of that as the speed improves, and I think there's, there's an incredible, incredible optionality there.

**[11:35](https://www.youtube.com/watch?v=gADhNzFjGeI&t=695s)** You know, we saw the first, um, I think first cut of collaborative AI agents with Apple AI, you know, where you see something maybe running on device, interacting with something off device.

**[11:46](https://www.youtube.com/watch?v=gADhNzFjGeI&t=706s)** It's-- I think it's a very early implementation, and I think these things will get much more sophisticated and better. Um, an area, you know, we've spent a lot of time within our career is like analytics and predictive analytics.

**[11:57](https://www.youtube.com/watch?v=gADhNzFjGeI&t=717s)** I think today everything is, uh, you know, pretty much action-oriented and derived off a human action. So I think if we get to a place where the speed goes up, it can be a lot more predictive.

**[12:07](https://www.youtube.com/watch?v=gADhNzFjGeI&t=727s)** You know, what does that really mean? It's just an agent that's always running in the background because the compute cycles are next to free. We don't s-see that today, but I think we get there as we get, you know, higher up the curve.

**[12:17](https://www.youtube.com/watch?v=gADhNzFjGeI&t=737s)** Um, you know, context-aware as well. And today we, again, we are generally limited to how much context we can provide, and we're having to, even with, with models with bigger context windows, we still have to, you know, be conscious of, you know, how much compute cycles we're going to use.

**[12:31](https://www.youtube.com/watch?v=gADhNzFjGeI&t=751s)** But I think if that becomes next to free, becomes quite powerful for us.

**[12:36](https://www.youtube.com/watch?v=gADhNzFjGeI&t=756s)** Um, you know, creative tools and, and customizable content. Uh, I'll focus on the second one here. This is, this is an area where I think many of us would, would like to see things go.

**[12:48](https://www.youtube.com/watch?v=gADhNzFjGeI&t=768s)** You know, the example I always like to-- You know, one of my favorite shows was Seinfeld, and obviously, you know, it's not on anymore. But one of the things I like to do, uh, you know, when I, when I'm bored is go into, you know, LLM of choice and have it write a Seinfeld episode, but made up

**[13:03](https://www.youtube.com/watch?v=gADhNzFjGeI&t=783s)** of, like, modern-day things that are happening. And if you ever try that, it's super fun because it does an incredible job of, you know, identifying which character in those scenarios that you give it would, would have, uh, you know, sort of the funny or odd thing happen to them.

**[13:18](https://www.youtube.com/watch?v=gADhNzFjGeI&t=798s)** And so, the idea of, you know, taking that beyond sort of writing and taking that to multimedia forms is, is gonna be really, you know, really, really powerful going forward.

**[13:27](https://www.youtube.com/watch?v=gADhNzFjGeI&t=807s)** Um, you know, complex decision-making. You know, before our company was acquired by Groq, uh, you know, we were building a company called Definitive Intelligence, so we spent a lot of ar-- a lot of time in this space, um, not only, uh, doing sort of, say, natural language to re-- uh, you know, analysis of, of SQL, um, right,

**[13:46](https://www.youtube.com/watch?v=gADhNzFjGeI&t=826s)** text-to-SQL, as a lot of people would call it. But, um, you know, Rick, who's sitting here with us, like, you know, he was working on this really cool product for us called Pioneer, which was a automated data science agent where it's really meant to run almost endlessly on a problem.

**[14:01](https://www.youtube.com/watch?v=gADhNzFjGeI&t=841s)** And, uh, you know, you sort of define a KPI. And if you think about how a business runs, a business has a bunch of KPIs, and then a business has a bunch of data that's coming in, and then usually humans are taking that data and analyzing it to KPIs and creating PowerPoints and spreadsheets and telling either senior

**[14:18](https://www.youtube.com/watch?v=gADhNzFjGeI&t=858s)** management or the world how well they're doing. Well, there's no reason that just shouldn't happen automatically, right? And where there's an agent just constantly, you know, looking at the new data that's coming in, asking additional questions, diving into it.

**[14:29](https://www.youtube.com/watch?v=gADhNzFjGeI&t=869s)** And I think we had a lot of interesting things emerge. You know, we had let Pioneer loose on a dataset of human workers and their performance reviews. And one of the things that we saw was it was able to correlate really interesting, uh, things that we couldn't think about in terms of, you know, depending on your age

**[14:51](https://www.youtube.com/watch?v=gADhNzFjGeI&t=891s)** and depending on your performance review, it really affected your, um, I guess your output, your productivity. And so it was able to kind of discover that if you're of a certain age and you got a certain type of [chuckles] performance review, your productivity would fall off.

**[15:06](https://www.youtube.com/watch?v=gADhNzFjGeI&t=906s)** And maybe Rick can correct me if I'm wrong later, but it was something along those lines, uh, which I-- It was always an interesting example for us. And then obviously, uh, a lot of, you know, um, really interesting things around dynamic optimization.

**[15:18](https://www.youtube.com/watch?v=gADhNzFjGeI&t=918s)** Um, you know, this, this an area m- we're familiar from before. Um, you know, when a bunch of us were at Ford, um, after the acquisition of Autonomic, we really saw, you know, for the supply chain, if you think about how, you know, cars are produced and how they're shipped, um, you know, there's, you know, pretty sophisticated

**[15:36](https://www.youtube.com/watch?v=gADhNzFjGeI&t=936s)** software that does this, but it's still not efficient, right? And I think, um, you know, the art of the possible with sort of what we were talking about earlier could be very, very interesting for some of our old, old colleagues at Ford.

**[15:49](https://www.youtube.com/watch?v=gADhNzFjGeI&t=949s)** Um, I'll touch on a couple more things and then leave a couple minutes for questions if there's any. But edge AI and decentralized AI, this is pretty cool. Um, you know, there's a, a really cool project called, you know, hyperspace.ai.

**[16:02](https://www.youtube.com/watch?v=gADhNzFjGeI&t=962s)** What they're doing is, um, they actually have a lot of, uh, you know, taking, you know, sort of like SETI@home or even Render and where they're basically allowing people to take their unused GPU compute and make it available in the cloud, uh, or I guess, yeah.

**[16:19](https://www.youtube.com/watch?v=gADhNzFjGeI&t=979s)** And, um, and why that's interesting is there's certain use cases that necessarily don't require something to be real-time, and so I think we'll see a lot more of that.

**[16:27](https://www.youtube.com/watch?v=gADhNzFjGeI&t=987s)** Now, this intersects really well with us getting more throughput and getting lower latency out of existing systems, so I think we'll see a lot more of that as well, especially 'cause the amount of power consumption that's required.

**[16:39](https://www.youtube.com/watch?v=gADhNzFjGeI&t=999s)** If you distributed that, it could be really interesting. Um, and a couple more here is, uh, enhanced security and privacy. This is a big area. You know, I was, I was talking, uh, to one of our colleagues last night, and he was subject to a really, really scary type of, um, I guess maybe phishing call where, um,

**[17:00](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1020s)** you know, someone had called in, um, sounded very formal, uh, and had a lo- access to a lot of his information. Now, you, you know, we've all seen, um, there's, you know, these kind of, uh, uh, people that run scam call centers and people that go and attack them.

**[17:14](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1034s)** But tho- these folks armed with AI are much more sophisticated because they can create stories and narratives that are much deeper than sort of the call center worker of past.

**[17:24](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1044s)** And, uh, now I think in order to protect against these systems, you'll almost need to have something on your side, um, so that you can, you know, you can think about it.

**[17:33](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1053s)** You know, with our colleague, he was just so confused because the narrative was so good. The only way he could really figure out that this person was a scammer other than hanging up on them was saying, "Hey, well, send me some kind of formal message through the HSBC app, uh, and then, then I'll know it's you."

**[17:47](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1067s)** And, and, you know, the person wasn't able to do that. And so I do think, um, you know, as voice cloning, as more of our information is online, we have to be really careful, and we'll, we'll need these protective systems that we can use, um, and we need them to run incredibly fast.

**[18:03](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1083s)** And so, um, and I think this is the last set of them here is, uh, you know, education is, is something that's really important to us, you know, broadly at Groq.

**[18:11](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1091s)** We, we think about this, and we think about, you know, making tokens available cheaper and more broadly, um, and being able to personalize. You know, Sal Khan has a very good TED Talk from a couple years ago where he really highlights, um, you know, it's the two sigma talk, and he says you can take any student at

**[18:26](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1106s)** any level, the highest levels or even someone performing lower, and if you give them a personalized tutor, they can improve their test scores two standard deviations. And so imagine doing that, you know, obviously with AIs that are, um, you know, can be, one, very cheap to use and that can be personalized to their learning experience.

**[18:43](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1123s)** Um, you know, I was speaking to someone recently who was building, uh, an AI service for homeschooling, and what was, what was powerful about that particular service is, let's say you have a, a young child, and they're really into unicorns or ponies, and you wanna teach them about, you know, math and so, you know, math, subtraction, addition,

**[19:02](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1142s)** multiplication. It's a lot easier if you frame it in the context of those things. Hey, you know, you have three ponies times two unicorns, and what, what do you get from it? [chuckles]

**[19:10](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1150s)** And so I never thought about that before, but for learning and customizing that for the interest of the person is quite powerful, so we'll see more of that. Um, and then you just, interoperability and compatibility, right?

**[19:21](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1161s)** I think this is an area, if you've ever been in enterprise software, the majority of money spent in deploying and maintaining enterprise software is really related to, you know, interconnectivity and interoperability and compatibility.

**[19:36](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1176s)** And so, um, you know, having really fast and cheap, um, you know, AI technologies will help us [chuckles] really reduce a huge burden that exists on the enterprise today. So, um, that's it.

**[19:48](https://www.youtube.com/watch?v=gADhNzFjGeI&t=1188s)** Hopefully, you guys enjoyed that. [audience applauding] [upbeat music]
