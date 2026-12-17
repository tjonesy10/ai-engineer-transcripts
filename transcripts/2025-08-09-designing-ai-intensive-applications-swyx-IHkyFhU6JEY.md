---
title: "Designing AI-Intensive Applications - swyx"
video_id: "IHkyFhU6JEY"
url: "https://www.youtube.com/watch?v=IHkyFhU6JEY"
upload_date: "2025-08-09"
date_precision: "exact"
duration: "13:02"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2734
---

# Designing AI-Intensive Applications - swyx

[Watch on YouTube](https://www.youtube.com/watch?v=IHkyFhU6JEY) · uploaded 2025-08-09 · 13:02 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/IHkyFhU6JEY-designing-ai-intensive-applications))

## Transcript

**[00:00](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=0s)** [on hold music] Okay.

**[00:18](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=18s)** Hi, everyone. Welcome to the conference. How you doing? [clapping]

**[00:22](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=22s)** Excellent. Usually, I s- open these conferences with a small little talk to introduce, uh, you know, what's going on, and then give a little update on where the state of AI engineering is, and how we put together the conference for you.

**[00:34](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=34s)** Uh, this is a c- this is one of those combined talks. I- I'm trying to answer every single question you have about the conference, about AI News, about where this is all going, and we'll just dive right in.

**[00:47](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=47s)** Okay, so, um, 3,000 of you, all of you registered last minute. Uh, thank you for that stress. [laughing] Um, I actually can quantify this. I call this the Gini coefficient for, uh, the AI o- uh, AIE organizer stress.

**[01:01](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=61s)** Um, this is compared to last year. Uh, it is... Uh, please just buy tickets earlier, like, I mean, you know you're gonna come. Just, just do it, okay? Um,

**[01:09](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=69s)** we also, uh, like to use this conference as a way to track the evolution of AI engineering. Uh, that's-- Those are the tracks from last year. We've just doubled every single track for you.

**[01:19](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=79s)** Um, so basically, it's basically, you know, like double the value for whatever you, uh, get here. And I think like, uh, you know, I think this is a m- as much concurrency as we wanna do.

**[01:29](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=89s)** Like I know, I, I hear that people have decision fatigue and all that, uh, totally, but also we try to cover all of AI, so deal with it.

**[01:38](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=98s)** Um, we also pride ourselves in doing well by being more responsive than other conferences like NeurIPS, and being more technical than other conferences, uh, like TED or whatever, what have you.

**[01:49](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=109s)** So we asked you what you wanted to hear about. These are the surveys. Uh, we tried all sorts of things. We tried computer-using agents, we tried AI and crypto. [chuckles]

**[01:58](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=118s)** It's always a fun one. And, uh, but you guys told, told us what you wanted, and we put it in there. Um, for all-- for more data, um, we would actually like you to, to finish out our survey.

**[02:07](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=127s)** The survey's not done. So if you wanna head to that URL, um, we will present the results in full tomorrow. We would love all of you to, to fill it out so we can get a representative sample of what you want, and, uh, that'll inform us next year.

**[02:20](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=140s)** Okay. Um, you know, I think the other thing about AI engineering is that we also have been innovating as engineers, right? We-- We're the first conference to have an MCP.

**[02:28](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=148s)** We're the first conference to have an MCP talk accepted by MCP. [chuckles]

**[02:33](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=153s)** We're... [clears throat] Shout out to Sam Julien from Writer for working with us on the official chatbot, and Quinn and John from Daily for working with us on the official voice bot, as well as Elizabeth Trykin from, uh, Vapi.

**[02:45](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=165s)** I need to give her a shout-out because she originally, uh, helped us, uh, prototype, uh, the, the, the voice bot as well. So we're trying to constantly improve the experience.

**[02:54](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=174s)** Uh, the other thing I think I want to emphasize as well is, like, these are the talks that I give. Like, in 2023, uh, the, the very first AIE, I talked about the, uh, the three types of AI engineer.

**[03:06](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=186s)** In 2024, I talked about, um, how AI engineering was becoming more multidisciplinary, and that's why we started the World's Fair with, with, uh, multiple tracks. In 2025, in, in New York, we talked about the evolution and the focus on agent engineering.

**[03:20](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=200s)** So where, where are we now in sort of June of 2025? Um, that's where we're gonna focus on. I think we- we've come a long way regardless. Like we, you know, we...

**[03:28](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=208s)** People used to make fun of AI engineering, and, and I anticipated this. We used to be low status. People just deride GPT wrappers. And look at all the GPT wrappers now.

**[03:36](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=216s)** All of you are rich. Um, so we're gonna hear from some of these folks, uh, in the room. Um, and, uh, thank you for sponsoring as well. [chuckles]

**[03:46](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=226s)** Um, but, uh, you know, I think the other thing that's also super interesting is that, like, you should, we-- The, the consistent lesson that we hear is to not overcomplicate things.

**[03:54](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=234s)** From Anthropic on the Latent Space Podcast, uh, we hear, we hear, we hear from, uh, Erik Schluntz about how they beat, uh, SWE-bench with just a very simple scaffold.

**[04:03](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=243s)** Uh, same about Deep Research from Greg Brockman, who you're gonna hear later on, um, in the, uh, sort of closing keynotes, as well as Amp Code. Where's the Amp folks here?

**[04:12](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=252s)** Amp? Amp? Amp? Uh, I think they're probably back in the other room. [chuckles] But, um, also, you know, there's, there's a sort of emperor has no clothes. Like there's-- It's still a very early field, and I think the, um, AI engineers in the room, like, should be very encouraged by that.

**[04:23](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=263s)** Like there's, there's still a lot of alpha to mine.

**[04:27](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=267s)** Um, if you watch back all the way to the start of this conference, we actually compare this moment a lot to, uh, the time when sort of physics was in, was in full bloom, right?

**[04:35](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=275s)** This is the Solvay Conference in 1927 when Einstein, Marie Curie, and all the other household names in physics were all gathered together, and that's what we're trying to do for this conference.

**[04:43](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=283s)** We've gathered the entire, the best, um, sort of AI engineers in the, in the world, um, and, and researchers and, and, and all that, uh, to, to build and push the frontier forward.

**[04:53](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=293s)** Um, the thesis is that there's, this is the time, this is the right time to do it. I said that two and a half years ago. Still true, still true today.

**[05:01](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=301s)** But I think, like, there's a very specific time when, like, ba- basically what people did in, in that time of the formation of an industry is that they set out all the basic ideas that then lasted for the rest of that industry.

**[05:12](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=312s)** So this is the standard model in physics, and there was a very specific period in time from like the '40s to the '70s where they figured it all out, and the, the next 50 years, we haven't really changed the standard model.

**[05:22](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=322s)** So the question that I want to phrase here is, what is the standard model in AI engineering, right? We have standard models in the rest of engineering, right? Everyone knows ETL.

**[05:31](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=331s)** Everyone knows MVC. Everyone knows CRUD. Everyone knows MapReduce. And I've used those things in like building AI applications, and like it's pretty much like, yes, RAG is there, but I heard RAG is dead.

**[05:43](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=343s)** I, I don't know. You guys can tell me. Um, this day it's like long, long context killed RAG. The other day it's fine-tuning kills RAG. I don't know. But I, I don't think, I definitely don't think it's the full answer.

**[05:53](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=353s)** So what other standard models might emerge to help us guide our thinking? And that's really what I wanna push you guys to.

**[06:00](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=360s)** So, uh, there are a few candidates, standard models in AI engineering. I'll pick out a few of these. Uh, I, I don't have time to talk about all of them, but definitely listen to the DSPy talk from Omar later, uh, tomorrow.

**[06:10](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=370s)** Um, so we're gonna cover, uh, a, a, a few of these. So first is the LLM OS. Uh, this is one of the earliest standard, standard models, um, basically, uh, from Karpathy in 2023.

**[06:20](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=380s)** Um, I have updated it for 2025, um, for multimodality, for the standard set of tools that have come out, um, as well as, um, uh, MCP, which, uh, is, is, has become the default protocol for, uh, connecting with the outside world.

**[06:34](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=394s)** Um, second one would be the LLM SDLC, software development lifecycle. Um, I have two versions of this, one with the intersecting concerns of all the tooling that you buy.

**[06:44](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=404s)** Uh, by the way, this is all on the Latent Space blog if you want, and I'll tweet out the slides. So, uh, you- and it's live streamed, so whatever. [laughs]

**[06:51](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=411s)** Um, but I think, uh, for me, the most interesting insight and the aha moment when I was talking to Ankur of Braintrust, who's gonna be keynoting tomorrow, um, is that, you know, the early parts of the SDLC is in- are increasingly commodity, right?

**[07:05](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=425s)** LLM's kind of free, you know, um, monitoring kind of free, and RAG kind of free. Obviously, there's- it's just free tier for all of them, and you only, you only get start paying.

**[07:14](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=434s)** But, like, when you start to make real money from your customers is when you start to do evals, and you start to add in security orchestration, then do real work, uh, that is real hard engineering work.

**[07:24](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=444s)** Um, and I think that's- those are the tracks that we've added this year, um, and I'm very proud to, you know, I guess, push AI engineering along from demos into production, which is what everyone always wants.

**[07:34](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=454s)** Another form of standard model is building effective agents. Uh, our last conference, we had, uh, Barry, one of the co-authors of Building Effective Agents from Anthropic, give an extremely popular talk about this.

**[07:44](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=464s)** Um, I think that this is now at least the, the received wisdom for how to build an agent, and I think, like, that's, like, that is one definition. OpenAI has a different definition, and I think we're, we're just sort of continuing to iterate.

**[07:56](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=476s)** I think Dominik yesterday, uh, released another improvement on the Agents SDK, which builds upon the swarm concept that OpenAI is pushing. Um, um, w- the way that I approach sort of the agent standard model has been very different, so you can refer to my talk from the previous conference on that.

**[08:12](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=492s)** Um, basically trying to do a descriptive, uh, top-down, uh, model of what people use, the words people use to describe agents, like intent, um, you know, control flow, um, uh, memory, planning, uh, and tool use.

**[08:28](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=508s)** So there's all these like, there's all these, like, really, really interesting things. But I think that the thing that really got me, um, is, like, I don't actually use all of that to build AI News.

**[08:36](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=516s)** Um, by the way, who here reads AI News? I don't know if there's, like, a... Yeah? Oh my God, like, it's half of you. [laughs] Thanks. Uh, uh, it's, it's a really good tool I built for myself and, you know, hopefully, uh, now over 70,000 people are, are reading along as well.

**[08:49](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=529s)** Um, and the thing that really got me was Soumith [laughs]

**[08:52](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=532s)** at the last conference. Uh, you know, he's the lead of PyTorch, and he says he reads AI News, he loves it, but it is not an agent. And I was like, "What do you mean it's not an agent?

**[08:59](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=539s)** I call it an agent, and sh- you should call it an agent." Um, but he's right. Um, it's actually, uh, uh, it's actually... I'm gonna talk a little bit about that.

**[09:07](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=547s)** But, like, like, why does it still deliver value even though it's, like, a workflow and, like, you know, is that still interesting to people, right? Like, why do we not brand every single track here, voice agents, uh, you know, like, uh, uh, like workflow agents, computer-use agents, like, why is every single track in this conference not an

**[09:24](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=564s)** agent? Well, I think basically we want to deliver value instead of argue about terminology. So the assertion that I have is that it's really about human input versus valuable, um, AI output.

**[09:37](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=577s)** And you can sort of make a mental model of this and track the ratio of this, and that's more interesting than arguing about definitions of workflow versus agents. So for example, in the Copilot era, you had, uh, sort of like a debounce input of, like, every few characters that you type, then maybe it would do an autocomplete.

**[09:52](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=592s)** Um, in ChatGPT, every few queries that you type, it would maybe output a re- responding query. Um, and it starts to get more interesting with the reasoning models, uh, with, like, a one-to-ten ratio.

**[10:01](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=601s)** And then obviously with, like, the new agents, now it's like more sort of Deep Research, NotebookLM. Uh, by the way, Raiza Martin also speaking on the product, uh, product management track.

**[10:10](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=610s)** Um, she's, she's incredible on, uh, talking about the story of NotebookLM. Um, the other really interesting angle, if you wanna take this mental model to the stretch, to stretch it, is the zero-to-one, the ambient agents with no human input.

**[10:23](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=623s)** What kind of interesting, uh, AI output can you get? So to me, that's, that's more a, a useful discussion about input versus output than what is a workflow, what is an agent, how agentic is your thing versus, versus not.

**[10:35](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=635s)** Um, talking about AI News, uh, so you know, it, it is, it is, like, a bunch of scripts in a, in a, in a trench coat. Um, and I realize I've written it three times.

**[10:43](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=643s)** I've written it for the Discord scrape. I've written it for the Reddit scrape. I've written it for the Twitter scrape. And basically, it's just, it's always the same process.

**[10:50](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=650s)** You scrape it, you plan, you recursively summarize, you format, and you evaluate. Um, and, and yeah, that's the three kids in a trench coat. [laughs] Um, and that's really how, what it is.

**[10:59](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=659s)** I run it every day and, like, we improve it a little bit, but then I'm also running this conference. Um, so if you generalize it, that actually starts to become an interesting model for building AI-intensive applications where you start to make thousands of AI calls to service, to serve a particular purpose.

**[11:16](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=676s)** Um, so you sync, you plan, and, and you sort of parallel process. You analyze and sort of reduce that down to, uh, from, from many to one, and then you, uh, deliver, uh, you deliver the contents, um, to the, to the user, and then you evaluate.

**[11:30](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=690s)** And to me, like, that conveniently forms an acronym, SPADE, um, which is, which is really nice. There's also sort of interesting AI engineering elements that are, that are fit in there.

**[11:40](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=700s)** So you can process all these into a knowledge graph. You can, um, turn these into, like, structured outputs, and you can generate code as well. So for example, um, you know, ChatGPT with Canvas or Claude with, um, Artifacts is a way of just delivering the output as a code artifact instead of just, uh, text output.

**[11:58](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=718s)** And I think it's, like, a really interesting way to think about this. So this is my mental model so far. Um, I, I wish I had the space to go into it, but ask me later.

**[12:05](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=725s)** This is what I'm developing right now. But I think what I, what I would really emphasize is, you know, I think, like, there's all sorts of interesting ways to think about what the standard model is and whether it's useful for you in, in taking your application to the next step of, like, how do I add more intelligence

**[12:20](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=740s)** to this in, in a way that's useful and not annoying? Uh, and for me, this is it. Okay, so I've, I've thrown a bunch of standard models in here, but that's just my current hypothesis.

**[12:30](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=750s)** I want you at this conference when, in all your conversations with each other and with the speakers, to think about what the new standard model for AI engineering is.

**[12:36](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=756s)** What can everyone use to improve their applications, and I guess ultimately build products that people want to use, which is what Laurie, uh, mentioned at the start. So, um, I'm really excited about this conference.

**[12:47](https://www.youtube.com/watch?v=IHkyFhU6JEY&t=767s)** It's so, it's such, such an honor and a joy to get it together for you guys, and I hope you enjoy the rest of the conference. Thank you so much. [audience applauds] [outro music]
