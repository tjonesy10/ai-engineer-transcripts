---
title: "Agentic Workflows on Vertex AI: Rukma Sen"
video_id: "n0qemluQDtQ"
url: "https://www.youtube.com/watch?v=n0qemluQDtQ"
upload_date: "2025-02-08"
date_precision: "exact"
duration: "18:06"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2945
---

# Agentic Workflows on Vertex AI: Rukma Sen

[Watch on YouTube](https://www.youtube.com/watch?v=n0qemluQDtQ) · uploaded 2025-02-08 · 18:06 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/n0qemluQDtQ-level-up-your-automation-game-agentic-workflows))

## Transcript

**[00:00](https://www.youtube.com/watch?v=n0qemluQDtQ&t=0s)** [upbeat music] I'm Rukma. I work at Google Cloud on our Vertex AI product.

**[00:18](https://www.youtube.com/watch?v=n0qemluQDtQ&t=18s)** Um, and at towards the end of the talk, for those of you who don't know what that is, I will discuss it, uh, just a little bit more. But where I wanna start today is with agents.

**[00:31](https://www.youtube.com/watch?v=n0qemluQDtQ&t=31s)** So this slide, you're like, "Understatement much," right? You're like, "Yeah. Yeah, right." That's why we're here at this conference because generative AI is transforming how we interact with technology.

**[00:42](https://www.youtube.com/watch?v=n0qemluQDtQ&t=42s)** And if any of you are wondering, "Hey, is this-- is the rest of this person's talk filled with such groundbreaking insights?" Maybe, maybe not. Stick around and find out.

**[00:52](https://www.youtube.com/watch?v=n0qemluQDtQ&t=52s)** I kid, I kid. Um, the interesting thing about this statement that I wanna think about is what is the interface of that interaction? Where do all of these, all of us, whether we're dev- developers, employees, parents, students, interface with AI?

**[01:12](https://www.youtube.com/watch?v=n0qemluQDtQ&t=72s)** Um, I would posit that for the vast majority of many of our use cases that we actually want to accomplish, that interface of interaction with generative AI is going to be an agent of some kind.

**[01:26](https://www.youtube.com/watch?v=n0qemluQDtQ&t=86s)** So the power of generative AI, as I'm sure I don't need to belabor this point to you guys, is immense, but it can be kind of intimidating and is inaccessible to many people.

**[01:37](https://www.youtube.com/watch?v=n0qemluQDtQ&t=97s)** Perhaps many people who are not in the room right now with us, but we can think about these personas, people we wanna help, people we wanna build for, right?

**[01:47](https://www.youtube.com/watch?v=n0qemluQDtQ&t=107s)** Um, and that's kinda where I think agents come in and where they're really powerful. They're the bridge between the models and everyday users, so they help you go from speaking model language to speaking natural language.

**[02:02](https://www.youtube.com/watch?v=n0qemluQDtQ&t=122s)** Funny joke. No? No? No. I'm very sad. You guys, give me a laugh. [laughing] [laughs]

**[02:11](https://www.youtube.com/watch?v=n0qemluQDtQ&t=131s)** No? All right. All right, all right, all right. I'll try, I'll try, I'll try.

**[02:15](https://www.youtube.com/watch?v=n0qemluQDtQ&t=135s)** Yes. [laughs] Bring it in.

**[02:17](https://www.youtube.com/watch?v=n0qemluQDtQ&t=137s)** We'll, we'll, we'll make it there. We'll make it there. [laughs] Um, what I think is actually really cool, though, is that for actually all of us in this room, we speak both languages, so we're gonna be the ones developing these agents, right?

**[02:33](https://www.youtube.com/watch?v=n0qemluQDtQ&t=153s)** So we're gonna be designing how they interact with people, what kinds of limits and frameworks we're putting around them to make sure that, you know, we're being ethical, we're being helpful, we're being humane, we're being safe, and that I think is kind of magical.

**[02:49](https://www.youtube.com/watch?v=n0qemluQDtQ&t=169s)** Think back to the days before the internet existed, right? What was the human interaction interface with technology? It was machines. It was things like appliances in the home. And then the internet came about, and the whole way human beings and technology interact completely changed.

**[03:09](https://www.youtube.com/watch?v=n0qemluQDtQ&t=189s)** We're all looking at our screens. We use gestures like swiping and zooming and scrolling. Think about how cool it could be if you were the one building the next interface, the next kind of boundary of interaction between human beings and technology.

**[03:27](https://www.youtube.com/watch?v=n0qemluQDtQ&t=207s)** Um, I'm wearing a little necklace that says "wizard in training" because I think this is actually kind of magical. That one got a better reaction. Okay, we like wizards in this room. [laughs]

**[03:42](https://www.youtube.com/watch?v=n0qemluQDtQ&t=222s)** Given that, though, to quote my favorite spider-person, "With great power comes great responsibility." We all know who to attribute this to, Uncle Ben in every version of every Spider-Man ever.

**[03:55](https://www.youtube.com/watch?v=n0qemluQDtQ&t=235s)** I promised Spider-Man to someone in this room. I did say there was Spider-Man coming up in my talk, and I'm hoping I delivered on that promise. He's here. He's here.

**[04:03](https://www.youtube.com/watch?v=n0qemluQDtQ&t=243s)** Um, but the point Spider-Man is making, I think, is actually serious and something we should, we should be thinking about. So with the power to really shape how people are interacting with AI does come responsibility.

**[04:17](https://www.youtube.com/watch?v=n0qemluQDtQ&t=257s)** We must ensure that these interactions are, like I said, safe, humane, and helpful. When you think about, like, what is this responsibility, I would say there are several kind of sources, but some I would just highlight for everybody to think about are, first, ethical considerations.

**[04:35](https://www.youtube.com/watch?v=n0qemluQDtQ&t=275s)** What are our moral obligations to protect users who are using these technologies that have really great unlimited powers in some ways? How can we build guardrails that protects people, that keeps them safe, um, s- prevents kind of the spread of misinformation, um, and make it really clear when, let's say, an agent is producing something that's generated versus

**[04:58](https://www.youtube.com/watch?v=n0qemluQDtQ&t=298s)** when it's producing something that sh- is t- should be taken as a true fact? We should also think a good bit, I think, [laughs] about safety, cybersecurity, data privacy. Where are we storing the data that we reason over with these models?

**[05:14](https://www.youtube.com/watch?v=n0qemluQDtQ&t=314s)** W- how are we thinking about making sure that we're safeguarding people's privacy? Um, with the rise of a lot of things like wearables, um, and kind of just a lot of what I like to think about as, like, unobtrusive compute, where it's just out there in the world, these become, I think, even more important, um, you know,

**[05:35](https://www.youtube.com/watch?v=n0qemluQDtQ&t=335s)** things to think about. So great. I talked a lot about agents and how we should think about making them, but let's talk really quickly about what an agent is.

**[05:48](https://www.youtube.com/watch?v=n0qemluQDtQ&t=348s)** Now, real talk, the reason this talk was supposed to be open models is because we did have a last-minute schedule shift. And fully true story, before I knew I was gonna deliver this talk, and I was, you know, one week ago registering for this, and they asked, "Hey, what is it you really wanna learn?"

**[06:06](https://www.youtube.com/watch?v=n0qemluQDtQ&t=366s)** I said, "What's an agent, really?"

**[06:10](https://www.youtube.com/watch?v=n0qemluQDtQ&t=370s)** So, so actually really curious about this, but this talk is not actually gonna focus on kind of the philosophies and ontologies of agents. If you wanna chat with me about it, please drop by the Google Cloud booth.

**[06:21](https://www.youtube.com/watch?v=n0qemluQDtQ&t=381s)** I would be happy to discuss this with you. Can we appreciate that I got a Spider-Man reference and ontology in the same talk? I'm very proud of myself. [laughs]

**[06:32](https://www.youtube.com/watch?v=n0qemluQDtQ&t=392s)** Okay, so given that, we're just gonna move forward with a working definition. And what is a working definition? [laughs] This is probably the kind of broadest, most overarching definition you can think about.

**[06:44](https://www.youtube.com/watch?v=n0qemluQDtQ&t=404s)** Um, for our purposes, an AI agent simply is a system that's designed to achieve specific goals by interacting with its environment. So let's break that kind of down into what its key components are.

**[06:57](https://www.youtube.com/watch?v=n0qemluQDtQ&t=417s)** So at the heart of every AI agent is a powerful model. Often, this is based on large language models, right? This is the model that's responsible for reasoning over what are the goals of this agent, kind of determining what the next best plan of action is, and then guiding its behavior.

**[07:14](https://www.youtube.com/watch?v=n0qemluQDtQ&t=434s)** Think about it as your agent's brain or executive center, if you will. Then let's think tools. So an AI agent doesn't just think, it also acts. And I think this is actually a key piece of the definition where you can separate it from something where, um, the primary function is just thinking or reasoning or generating.

**[07:35](https://www.youtube.com/watch?v=n0qemluQDtQ&t=455s)** With an AI agent, you do wanna have an action included. So this is where tools come in. Tools are if the, if the model was the brain, tools are your AI agent's hands.

**[07:46](https://www.youtube.com/watch?v=n0qemluQDtQ&t=466s)** This is where you get to interact. You can do things like fetch data from the internet, more complex action, calling external APIs to do things like, say, book flights, process payments, et cetera.

**[07:58](https://www.youtube.com/watch?v=n0qemluQDtQ&t=478s)** And then orchestration is the glue that kind of holds everything together. It maintains memory and state, which is really important. It keeps sort of track of the goals, and if in this analogy of brain and hands, orchestration is really the nervous system tying it all kind of together.

**[08:15](https://www.youtube.com/watch?v=n0qemluQDtQ&t=495s)** So these three components work together, kind of allowing the AI agent to function autonomously and accomplish tasks. That being said, I really quickly wanna say that there are different types of AI agents, and some of these, you could say, have existed for a very long time, way before generative AI really, you know, boomed in the marketplace.

**[08:36](https://www.youtube.com/watch?v=n0qemluQDtQ&t=516s)** So there are deterministic agents, generative agents, and obviously kind of hybrid agents. Deterministic agents are basically following a fixed set of rules or algorithms to make decisions. So given a specific input, that type of agent is always consistently going to return the same output.

**[08:57](https://www.youtube.com/watch?v=n0qemluQDtQ&t=537s)** So I'm sure you can tell this is quite different from when you're, say, prompting with a generative agent. An example, a very simple example [laughs] of this could be a calculator.

**[09:08](https://www.youtube.com/watch?v=n0qemluQDtQ&t=548s)** When you give it the input of two plus two, it will always return four unless something's deeply wrong and you're in a mirror dimension. Let's hope not. Generative agents, on the other hand, are more creative.

**[09:21](https://www.youtube.com/watch?v=n0qemluQDtQ&t=561s)** They kind of will work best in use cases where you want to be creative, you want to combine rules in ways that they haven't been combined together before, and they are capable of a much wider range of diverse outputs kind of based on the input they receive.

**[09:41](https://www.youtube.com/watch?v=n0qemluQDtQ&t=581s)** So an exam-- A simple example of a generative agent is a chatbot designed to answer kind of customer questions, a customer service chatbot. When asked about kind of a product, it will gener-generate an hopefully helpful and informative answers based on whatever data source it has about your company's products, et cetera.

**[10:00](https://www.youtube.com/watch?v=n0qemluQDtQ&t=600s)** And hybrid agents combine sort of the strengths of the two. An example of this could be like a financial advisor that uses deterministic agents to analyze the market and predict the right places to invest, but then uses a generative agent to actually, uh, communicate this or go out and talk about this strategy to customers.

**[10:20](https://www.youtube.com/watch?v=n0qemluQDtQ&t=620s)** Okay, so this is, I think, where things get really interesting. So given the different types of agents, you can actually architect them quite differently across the spectrum. So from single agent to multi-agent architecture, I think increases the kind of sophistication and complexity that your agent is capable of very, very quickly.

**[10:44](https://www.youtube.com/watch?v=n0qemluQDtQ&t=644s)** So just to like kind of very quickly go over the single agent one, this is not, I think, hopefully new to most people. This is where a single model is just responsible for everything, reasoning, planning, acting, super straightforward architecture to implement.

**[10:59](https://www.youtube.com/watch?v=n0qemluQDtQ&t=659s)** You just provide it with instructions and a set of tools to kind of achieve a goal, right?

**[11:05](https://www.youtube.com/watch?v=n0qemluQDtQ&t=665s)** So what is the problem here? Great, like, you know, great.

**[11:10](https://www.youtube.com/watch?v=n0qemluQDtQ&t=670s)** Tell it what to do, it's gonna do it. It's gonna return the output. Well, have you ever tried to prompt like count how many instances of the letter A are in the word banana?

**[11:20](https://www.youtube.com/watch?v=n0qemluQDtQ&t=680s)** And the model will say four. And then you say, "Hey, can you check that?" And then it will say two. And then you say, "Hey, can you check that?"

**[11:27](https://www.youtube.com/watch?v=n0qemluQDtQ&t=687s)** And then it'll say one. So in cases where you're trying to deploy a production-ready app, something like this can, you know, really be a problem.

**[11:38](https://www.youtube.com/watch?v=n0qemluQDtQ&t=698s)** So now we get to a much more powerful way to design agents, which is multi-agent architecture. So just like complex human systems, like let's say a company you work at, have people specialized in different roles working together to achieve a common goal, that's what multi-agent architecture does.

**[11:56](https://www.youtube.com/watch?v=n0qemluQDtQ&t=716s)** As an example of this is a customer service system. So let's say there's three levels of agent. Level one, you have a dispatcher agent. The job of this agent is simply to triage everything that comes in, assess the customer's issue, and determine where they're routed.

**[12:12](https://www.youtube.com/watch?v=n0qemluQDtQ&t=732s)** So it triages.

**[12:13](https://www.youtube.com/watch?v=n0qemluQDtQ&t=733s)** Second level agents, subject matter experts. These agents are trained in specific subject matters, but maybe specific product lines or specific regions, if that's how your company functions. Um, and when they are assigned a case by that first agent, they have the expertise to respond.

**[12:30](https://www.youtube.com/watch?v=n0qemluQDtQ&t=750s)** And then finally, as a level three check, you also have a supervisor agent that quality checks the work against a predefined data set. It, it-- That agent has the ability to go in and solve some issues, for example.

**[12:43](https://www.youtube.com/watch?v=n0qemluQDtQ&t=763s)** Um, fun story, I created a multi-agent kind of architecture once, and the supervisor agent was supposed to return the, the sentence, "This is not good enough. Please try again," if it wasn't happy with the [chuckles] output, and it just kept doing that.

**[12:59](https://www.youtube.com/watch?v=n0qemluQDtQ&t=779s)** And it did not like anything my first agent did until I went back and, like, recreated the whole, whole thing. Okay. So

**[13:08](https://www.youtube.com/watch?v=n0qemluQDtQ&t=788s)** as agents are becoming more and more common across industries, we're largely kind of seeing development in four types, and I just wanted to give-- like, show you really quickly, like, what a set of use cases for agents could look like.

**[13:21](https://www.youtube.com/watch?v=n0qemluQDtQ&t=801s)** So with customer, uh, I already talked, for example, through what it would look like for a customer support agent, um, but also things like e-commerce, being able to support B2B, supporting travel if you are a travel vendor, for example.

**[13:37](https://www.youtube.com/watch?v=n0qemluQDtQ&t=817s)** There's also internal-facing employee agents, HR, things like enrollment, benefits questions, those things. Sales, of course, as I'm sure you can see, would be a great opportunity. Payable, supply chain.

**[13:50](https://www.youtube.com/watch?v=n0qemluQDtQ&t=830s)** So those are kind of thinking about who the agent is targeted to. And then knowledge agents, um, are specialized agents in terms of what exactly is their subject matter of expertise.

**[14:02](https://www.youtube.com/watch?v=n0qemluQDtQ&t=842s)** So you could have an agent that's specifically very good at answering legal questions, for example.

**[14:08](https://www.youtube.com/watch?v=n0qemluQDtQ&t=848s)** Um, and then finally, we are also seeing, um, through the use of multimodal use cases, a huge uptick in voice agents, especially in scenarios like, say, a fast food drive-through.

**[14:21](https://www.youtube.com/watch?v=n0qemluQDtQ&t=861s)** So I'm sure you can imagine what, what-- like, where a voice agent would come in here. You go in, you make that order using your voice, and the agent basically transcribes that and sends it through to the ordering system so that the person at the delivery window can go ahead and serve you.

**[14:38](https://www.youtube.com/watch?v=n0qemluQDtQ&t=878s)** Okay, so we're more than halfway through this talk. So quick moment. So we looked at why we should care about agent design. Then we kind of peeked under the hood really quickly to talk about what, what the kind of components of agents are.

**[14:51](https://www.youtube.com/watch?v=n0qemluQDtQ&t=891s)** Then we thought through our architecture a little bit and kind of looked at what the top use cases are. So just before wrapping up, the last thing I'm going to do, so you can see my shirt, I'm going to talk about tooling and specifically Google Cloud's developer platform, Vertex AI.

**[15:10](https://www.youtube.com/watch?v=n0qemluQDtQ&t=910s)** So Google Cloud's developer platform, Vertex AI, offers essentially a full lifecycle AI development platform. So whatever it is you want to do, whether it's things I didn't talk about today, like, uh, calling models and fine-tuning them, or it is stuff like I talked about today, such as building agents, we offer you a spectrum of ways to enable

**[15:32](https://www.youtube.com/watch?v=n0qemluQDtQ&t=932s)** that, whether that's super low code, even no code in some cases, all the way up to very high customization, high code methods to do it. Vertex offers you access to one fifty plus models, obviously all of our first-party Google Cloud models, but we also have, um, all of Anthropic's models on there, Llama 2 and Llama 3, as

**[15:51](https://www.youtube.com/watch?v=n0qemluQDtQ&t=951s)** well as a whole bunch of open source models. Um, we try to make it easy to prototype, so you can get APIs for all of this and start experimenting, start building, um, without having to, you know, go through a whole bunch of setup.

**[16:04](https://www.youtube.com/watch?v=n0qemluQDtQ&t=964s)** We also want to make it very simple to kind of be able to deploy and have peace of mind that your security and all those enterprise concerns I was talking about earlier when it comes to things like data privacy, et cetera, are taken care of.

**[16:17](https://www.youtube.com/watch?v=n0qemluQDtQ&t=977s)** So we back all of this with Google Cloud-level enterprise readiness, security, uh, you know, things like compute orchestration, so you're not ending up paying too much for something if you don't have to, and all of that.

**[16:32](https://www.youtube.com/watch?v=n0qemluQDtQ&t=992s)** Um, I wanted to quickly flash Model Garden for you, since this is the piece of Vertex AI I did not cover in today's talk. But Model Garden is where you can go in, pick your model, get, y- you know, fine-tune it.

**[16:44](https://www.youtube.com/watch?v=n0qemluQDtQ&t=1004s)** We have a couple of model eval workflows that you can run to try to match the model to your specific use case as well. And then finally, Agent Builder, as I said, all the way from no code to kind of full code ways to build those cool, exciting agents that I was just telling you about.

**[17:04](https://www.youtube.com/watch?v=n0qemluQDtQ&t=1024s)** Um, the last thought I want to leave you with is this: We're building for builders. Vertex AI is designed with developers first in mind, and all the choices we make as we build this, from training and kickstart resources all the way through to deployment, is for you.

**[17:23](https://www.youtube.com/watch?v=n0qemluQDtQ&t=1043s)** So we love feedback. Please stop by our booth. Tell us if you've used the product, what you love, what you hate. We would love to learn from all of you.

**[17:33](https://www.youtube.com/watch?v=n0qemluQDtQ&t=1053s)** With that, I will ask you to please do me a giant favor and take a quick survey to tell us how we did. And Maeveen, my colleague in the green skirt there, will give you a cute Vertex AI branded water bottle if you show her you completed the survey.

**[17:51](https://www.youtube.com/watch?v=n0qemluQDtQ&t=1071s)** That's it. Thank you, guys. [clapping] [outro music]
