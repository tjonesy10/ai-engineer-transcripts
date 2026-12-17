---
title: "Why Eval++ Is the Next Great Compute Primitive — Sunil Pai & Matt Carey, Cloudflare"
video_id: "SKDJo2CopRs"
url: "https://www.youtube.com/watch?v=SKDJo2CopRs"
upload_date: "2026-06-08"
date_precision: "exact"
duration: "24:51"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5048
---

# Why Eval++ Is the Next Great Compute Primitive — Sunil Pai & Matt Carey, Cloudflare

[Watch on YouTube](https://www.youtube.com/watch?v=SKDJo2CopRs) · uploaded 2026-06-08 · 24:51 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/SKDJo2CopRs-why-eval-is-next-great-compute-primitive))

## Transcript

**[00:00](https://www.youtube.com/watch?v=SKDJo2CopRs&t=0s)** [upbeat music] Uh, yeah, well, uh, welcome.

**[00:16](https://www.youtube.com/watch?v=SKDJo2CopRs&t=16s)** Um, uh, I'm Matt, and this is Sunil. Um, we work on agents at Cloudflare. This, this thing. Um, so yeah, maybe you wanna introduce yourself a little better than me.

**[00:25](https://www.youtube.com/watch?v=SKDJo2CopRs&t=25s)** Uh, this is Matt Carey. Uh, I only hire my friends for our team. [laughs] Uh, say something. Make sure it's on the microphone.

**[00:32](https://www.youtube.com/watch?v=SKDJo2CopRs&t=32s)** Yeah, yeah.

**[00:33](https://www.youtube.com/watch?v=SKDJo2CopRs&t=33s)** Okay, yeah. Uh-

**[00:33](https://www.youtube.com/watch?v=SKDJo2CopRs&t=33s)** Mine's, mine's... Is mine on?

**[00:34](https://www.youtube.com/watch?v=SKDJo2CopRs&t=34s)** Like, I keep thinking about Cloudflare as a friends and family company. Uh, we love doing favors. All our closest friends- [laughs] ... no one pays for Cloudflare bills, which is already dirt cheap, by the way.

**[00:44](https://www.youtube.com/watch?v=SKDJo2CopRs&t=44s)** It's ridiculous. Um, so we started building out AI agents seriously a little over a year ago, and it's gone remarkably well. Uh, how many folks here are, like, Orange pilled?

**[00:55](https://www.youtube.com/watch?v=SKDJo2CopRs&t=55s)** Which is to say Durable Objects. Okay, yeah, like-

**[01:00](https://www.youtube.com/watch?v=SKDJo2CopRs&t=60s)** Oh, yeah

**[01:00](https://www.youtube.com/watch?v=SKDJo2CopRs&t=60s)** ... worst named technology-

**[01:02](https://www.youtube.com/watch?v=SKDJo2CopRs&t=62s)** One

**[01:02](https://www.youtube.com/watch?v=SKDJo2CopRs&t=62s)** ... but incredible, right? [laughs] Everyone's like, "It's a database?" I'm like, "No, but it has a database," and I'm like, "Ugh," but... Uh, but we started using that, and it turned out to work out really well.

**[01:12](https://www.youtube.com/watch?v=SKDJo2CopRs&t=72s)** There are some unique capabilities about it. Uh, some might call it vendor lock-in, some might call it innovation. [laughs] Uh, but, uh, like, and ever since then, the team has grown.

**[01:23](https://www.youtube.com/watch?v=SKDJo2CopRs&t=83s)** Uh, we are based in, like, most of us are in London. Well, you're, uh, [REDACTED:origin], but you just moved to Lisbon, which is amazing, by the way. Folks have...

**[01:30](https://www.youtube.com/watch?v=SKDJo2CopRs&t=90s)** Uh, you spend your days drinking wine, and you do fish, potatoes, bread. It's just- [laughs] ... king's life. Uh, I live in Newcastle. The weather is way worse, uh, uh, but I do like it.

**[01:41](https://www.youtube.com/watch?v=SKDJo2CopRs&t=101s)** Uh, I tried watching Geordie Shore, and I regret doing that. I will... No, that's not what I think of. Anyway, so we've been building agents and-

**[01:48](https://www.youtube.com/watch?v=SKDJo2CopRs&t=108s)** Back on topic

**[01:49](https://www.youtube.com/watch?v=SKDJo2CopRs&t=109s)** ... Uh, sorry, yes, of course. Uh, and, uh, I don't know, uh, we can tell you about our journey so far, some of the tech we're using, some of the new upcoming stuff.

**[01:57](https://www.youtube.com/watch?v=SKDJo2CopRs&t=117s)** Uh, thankfully, none of this is recorded, so we can tell you about some secret features that are, uh, coming out. Uh, but, uh, I'd love to put it out there for a couple of minutes if you have any questions.

**[02:07](https://www.youtube.com/watch?v=SKDJo2CopRs&t=127s)** Otherwise, we have, like, five, like, topics we thought would be interesting to talk about. But what do you wanna know about Cloudflare and AI agents?

**[02:15](https://www.youtube.com/watch?v=SKDJo2CopRs&t=135s)** Tell us about this.

**[02:17](https://www.youtube.com/watch?v=SKDJo2CopRs&t=137s)** Amazing. So, uh, so it starts with Durable Objects, okay? So you know how everyone believes the way you build servers nowadays is you write a function that takes a request and returns a response, right?

**[02:31](https://www.youtube.com/watch?v=SKDJo2CopRs&t=151s)** Simplest model. And you decide you want to do, you want to build a hit counter for your website. So what you do is you say, uh, let x equal zero or let counter equal zero, and for every request, you say counter plus plus.

**[02:44](https://www.youtube.com/watch?v=SKDJo2CopRs&t=164s)** And it works locally, and you deploy it, and it immediately fails. Why does it fail?

**[02:50](https://www.youtube.com/watch?v=SKDJo2CopRs&t=170s)** No state.

**[02:51](https://www.youtube.com/watch?v=SKDJo2CopRs&t=171s)** There's no state. Like, it spins up, it does the thing, and it disappears. Counter will always be zero, most times at least. Like, like, on traffic, it might reuse the isolate.

**[02:59](https://www.youtube.com/watch?v=SKDJo2CopRs&t=179s)** So now you have to use a database to store state. You need to do a whole bunch of things. Instead, for a given ID, what if you could have a class that spun up once for a given...

**[03:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=191s)** Like, spun up once, and then every future request, every WebSocket connection lands in the same place. So we call this stateful serverless, which is the most confusing thing, because servers are stateful.

**[03:22](https://www.youtube.com/watch?v=SKDJo2CopRs&t=202s)** Uh, but it works like serverless in that it's, uh, it scales across the planet, uh, and because of the Cloudflare magical planetary network, it means... Like, in London, you get, like, fifteen-millisecond lat-latency.

**[03:34](https://www.youtube.com/watch?v=SKDJo2CopRs&t=214s)** Uh, for contrast, uh, sixty FPS is sixteen milliseconds, a little over sixteen milliseconds, which means if you are using, uh, if you folks have used tldraw, it's built on this tech.

**[03:44](https://www.youtube.com/watch?v=SKDJo2CopRs&t=224s)** Uh, if you open up a bunch of phones on the same shared screen and you start, like, drawing on it, you'll see in, like, perfect sync on all phones.

**[03:52](https://www.youtube.com/watch?v=SKDJo2CopRs&t=232s)** It's, ugh, I know I'm biased, but so good. Anyway, so we just... It turns out that that's the perfect compute unit for building AI agents as well. They're addressable.

**[04:02](https://www.youtube.com/watch?v=SKDJo2CopRs&t=242s)** You can run long-running things in it, even if there are no requests going to it. They can run in the background. They hibernate. They go to sleep. They have persistence.

**[04:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=251s)** Uh, and they can connect to, like, everything else. So that was the original bet we made, and I wonder if I can scroll down. I wonder if, like, the API is available on this page.

**[04:24](https://www.youtube.com/watch?v=SKDJo2CopRs&t=264s)** Something, something marketing, marketing, marketing. Oh, yeah, see, that's kind of, like, what it looks like. You basically make a cla- you import from agents. Please don't ask us how much we paid for this npm package. [laughs]

**[04:35](https://www.youtube.com/watch?v=SKDJo2CopRs&t=275s)** Uh, you extend it, and you can add. You're like, "Oh, when it starts up, schedule these things." Uh, you can make little callables. So, uh, agents also comes as a full stack thing.

**[04:44](https://www.youtube.com/watch?v=SKDJo2CopRs&t=284s)** We give you, like, React hooks and, like, for... It doesn't have to be React, but I assume, eh. Uh, uh, we have plain JavaScript clients as well. Uh, you can define things that are actually called from clients.

**[04:56](https://www.youtube.com/watch?v=SKDJo2CopRs&t=296s)** You can run things in the background. There's, like, like, scheduling is my favorite thing because it means you can say stuff like, "Every, every Friday at nine PM, look through my entire Git history and my, uh, Wiki and Notion, compile it, and send it to my manager.

**[05:12](https://www.youtube.com/watch?v=SKDJo2CopRs&t=312s)** Uh, uh, uh, make sure you mess up the spelling so it looks like I wrote it." [laughs] So you can do all of this. Like, it's nice. You can, and you can...

**[05:20](https://www.youtube.com/watch?v=SKDJo2CopRs&t=320s)** Like, it spins up to millions, trillions, some absurd Cloudflare number. Uh, that's, uh, that's where it starts. And over the last year, we have built a bunch of things.

**[05:30](https://www.youtube.com/watch?v=SKDJo2CopRs&t=330s)** So we have a first-class, uh, backend for Vercel's AI SDK. And it turns out the AI SDK is great. Is Nico around here somewhere? No. Anyway, um, we don't allow Vercel employees into our, uh, chat rooms. [laughs]

**[05:44](https://www.youtube.com/watch?v=SKDJo2CopRs&t=344s)** Uh, so, uh, it turns out there's a lot more to make it production ready to do tool calls, to do synchroni- to do resumability, things across tabs, make... So we have the world's best backend for, like, the AI SDK.

**[05:56](https://www.youtube.com/watch?v=SKDJo2CopRs&t=356s)** I'm, I'm saying a lot of things.

**[05:57](https://www.youtube.com/watch?v=SKDJo2CopRs&t=357s)** That's-

**[05:57](https://www.youtube.com/watch?v=SKDJo2CopRs&t=357s)** So we have that. We have-- I wanna talk to you about Code Mode, which is, by the way-

**[06:01](https://www.youtube.com/watch?v=SKDJo2CopRs&t=361s)** About maybe this point in the, in the journey, uh, like MCP got mega popular around April last year, and so it turns out Durable Objects are actually a great way to do MCP servers, 'cause if you know anything about MCP, uh, when it was originally launched, you needed to have, um, a stateful connection between client and server.

**[06:19](https://www.youtube.com/watch?v=SKDJo2CopRs&t=379s)** And this was one of the most annoying things about deploying MCP servers to production to the cloud. And Durable Objects maintain a stateful connection, like very, very easy. That's kind of the whole point.

**[06:28](https://www.youtube.com/watch?v=SKDJo2CopRs&t=388s)** And so we, we like jumped on that really early. We had some of the, like first MCP servers like PayPal, Sentry, Twilio.

**[06:35](https://www.youtube.com/watch?v=SKDJo2CopRs&t=395s)** All the big ones are on this.

**[06:36](https://www.youtube.com/watch?v=SKDJo2CopRs&t=396s)** All of the ones.

**[06:36](https://www.youtube.com/watch?v=SKDJo2CopRs&t=396s)** Linear, Intercom. Um-

**[06:38](https://www.youtube.com/watch?v=SKDJo2CopRs&t=398s)** Yeah

**[06:38](https://www.youtube.com/watch?v=SKDJo2CopRs&t=398s)** ... name it. Yeah.

**[06:39](https://www.youtube.com/watch?v=SKDJo2CopRs&t=399s)** All of them. Um, some we can't name. Uh, [laughs]

**[06:43](https://www.youtube.com/watch?v=SKDJo2CopRs&t=403s)** and, uh, and yeah, so it turns out MCP was like really, really good for this and this, this led us down like very many more rabbit holes really, where, um, I think this is all leading to Code Mode really.

**[06:53](https://www.youtube.com/watch?v=SKDJo2CopRs&t=413s)** Sure, yeah.

**[06:54](https://www.youtube.com/watch?v=SKDJo2CopRs&t=414s)** Yeah. And then, so then we have, so we have Durable Objects. We have Workers, which is sort of like a serverless function as a service. Like a Lambda you think.

**[07:03](https://www.youtube.com/watch?v=SKDJo2CopRs&t=423s)** Like imagine a Lambda was designed 10, 15, 20 years later, something like that, like it's better. Um, then,

**[07:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=431s)** then we have this, this new, this new primitive, which we're calling Dynamic Workers, where it's like a Worker, but instead of having to deploy the Worker to the cloud, you can go from one Worker and be like, "I have this string of code that a customer sent me, or a user sent me, or an LLM generated, and

**[07:27](https://www.youtube.com/watch?v=SKDJo2CopRs&t=447s)** I'm gonna run that pi- piece of code in its own isolated Worker." So from a string, you can run, you can run the code, and this is like, kind of breaks a lot of people's brains.

**[07:37](https://www.youtube.com/watch?v=SKDJo2CopRs&t=457s)** I was at MCP Dev Summit last week, and there was a startup next to me, and th- th- this [REDACTED:gender] was just trying to convince me that no enterprise environment would allow people to run generated code an- that they'd never seen.

**[07:48](https://www.youtube.com/watch?v=SKDJo2CopRs&t=468s)** And then someone from Lockheed Martin came up to me and was like, "Oh, we love co- we love this like, uh," [laughs] "... generated code." And just like the dichotomy was really funny.

**[07:55](https://www.youtube.com/watch?v=SKDJo2CopRs&t=475s)** But basically you can run people's code that they generate in this thing called a Dynamic Worker, and we think it's a very, very good sandbox, um, in the sandbox used to the world.

**[08:06](https://www.youtube.com/watch?v=SKDJo2CopRs&t=486s)** Not a VM, not a full... It doesn't have a full file system. It doesn't have like all of the, the VM-like heaviness, but it is an isolate that you can spin up, and you can spin up billions of them on demand.

**[08:19](https://www.youtube.com/watch?v=SKDJo2CopRs&t=499s)** And so that's kinda cool. So anywhere where you want to have like user-generated code, or you previously would use something like a DSL, like you would have some JSON file that was generated or was built from some front ends, from some big form, and then you would take that and you would convert that to code.

**[08:35](https://www.youtube.com/watch?v=SKDJo2CopRs&t=515s)** Now just write code, at least I hope this is it. Yeah. Perfect.

**[08:38](https://www.youtube.com/watch?v=SKDJo2CopRs&t=518s)** So I lo- uh, uh, so, uh, I hate being that [REDACTED:gender] who's like, "Oh, you should read my blog," but you should read our blog, by the way. [laughs] The Cloudflare blog, really nice.

**[08:45](https://www.youtube.com/watch?v=SKDJo2CopRs&t=525s)** Incredibly technical. Like, the only part where we try to sell you something is where the marketing folks ask us to put a CTA at the, like very bottom. You can ignore that bit, but everything else is dope.

**[08:56](https://www.youtube.com/watch?v=SKDJo2CopRs&t=536s)** We go into details about this. So you know how like sandboxes start like from a VM or a container, and then you try to add security like from around it?

**[09:04](https://www.youtube.com/watch?v=SKDJo2CopRs&t=544s)** So like we start the complete opposite way. The only thing you can run is JavaScript in it, but it has no access to fetch, no APIs, nothing. And from the outside you can decide, okay, here are like four APIs, uh, and, um, only outgoing fetches to github.com are allowed.

**[09:18](https://www.youtube.com/watch?v=SKDJo2CopRs&t=558s)** Hell, [REDACTED:url] or math.random. I don't know, some requests fail. You can write code that does it. And the way we recommend it is don't just block outgoing fetches. You give the sandbox explicit capabilities that you can run in, no environment variables exposed to any of this code.

**[09:35](https://www.youtube.com/watch?v=SKDJo2CopRs&t=575s)** Uh, you should check this out. Should I do a demo of the MCP server? Like, can I show the MCP server a bit?

**[09:40](https://www.youtube.com/watch?v=SKDJo2CopRs&t=580s)** No, no, no, no, no. 'Cause I'm gonna do it in my talk. We can tease our talks now.

**[09:42](https://www.youtube.com/watch?v=SKDJo2CopRs&t=582s)** Okay. Oh, we get to tease our talks.

**[09:44](https://www.youtube.com/watch?v=SKDJo2CopRs&t=584s)** Yeah, we can tease our talks.

**[09:44](https://www.youtube.com/watch?v=SKDJo2CopRs&t=584s)** Okay, perfect.

**[09:45](https://www.youtube.com/watch?v=SKDJo2CopRs&t=585s)** So, so basically using this, we kinda claimed that we fixed MCP, not once, maybe twice. Um, and that is both of our talks, uh, yours is this evening.

**[09:54](https://www.youtube.com/watch?v=SKDJo2CopRs&t=594s)** That's right. Uh, 5:40 PM, I'm giving a talk about Code Mode, what we call Code Mode. I have the, I have the hat. Uh, for people who are asking where you can get Code Mode hat, we have a careers page on cloudflare.com. [laughs]

**[10:08](https://www.youtube.com/watch?v=SKDJo2CopRs&t=608s)** Uh.

**[10:08](https://www.youtube.com/watch?v=SKDJo2CopRs&t=608s)** Uh, and I'm doing a talk tomorrow about how you can use Code Mode in your MCP server to give access, uh, to all, uh, 2,600 API endpoints of Cloudflare in, uh, just only, only 1,000 tokens.

**[10:21](https://www.youtube.com/watch?v=SKDJo2CopRs&t=621s)** So Code Mode, like this, this idea of being able to generate code that you then run is super, super powerful. I don't think we have enough time here to like fully explain how that works, so I would just ask to come to our talks.

**[10:31](https://www.youtube.com/watch?v=SKDJo2CopRs&t=631s)** Yeah, you should ab- like, so the way I've been telling it to people is for the last 30 years, 30? [REDACTED:age] odd years, uh, you go to being such an old [REDACTED:gender] in the room so fast.

**[10:40](https://www.youtube.com/watch?v=SKDJo2CopRs&t=640s)** Uh, they've told you never to use eval in code. In fact, on Cloudflare Workers, eval, you, you don't have eval. It's dangerous. Uh, but we took it, and Dynamic Workers are like Eval++.

**[10:53](https://www.youtube.com/watch?v=SKDJo2CopRs&t=653s)** So I think about it how there's an entire branch of the tech tree that we haven't explored in like 30 years, and now we are giving you a fast, secure, and cheap way.

**[11:02](https://www.youtube.com/watch?v=SKDJo2CopRs&t=662s)** Is there such a thing as fast, good, fast, and cheap?

**[11:06](https://www.youtube.com/watch?v=SKDJo2CopRs&t=666s)** Yeah.

**[11:06](https://www.youtube.com/watch?v=SKDJo2CopRs&t=666s)** Che- maybe it's not good. I don't know. You have to try it out and let, uh, and let us know. Uh-

**[11:10](https://www.youtube.com/watch?v=SKDJo2CopRs&t=670s)** It's, I know it's fast

**[11:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=671s)** ... and, and you get to reconsider the way you build interfaces and how things happen, especially in a world where all your users can write code, right? That's, uh, so that's, that's Dynamic Workers.

**[11:23](https://www.youtube.com/watch?v=SKDJo2CopRs&t=683s)** That's like... It's really cool, man. Like [laughs] I, I've been having a lot of fun playing with this. It's very new.

**[11:30](https://www.youtube.com/watch?v=SKDJo2CopRs&t=690s)** Yeah. Should we tease some stuff, or do you wanna talk about... We had, we had some other releases previous, recently. Go on, yeah. Question.

**[11:36](https://www.youtube.com/watch?v=SKDJo2CopRs&t=696s)** Just a quick one on that, 'cause I think it sounds like you guys are like, I mean, you obviously are like super ex- you know, maybe this is just me.

**[11:42](https://www.youtube.com/watch?v=SKDJo2CopRs&t=702s)** I'm struggling to find a way to like map all the things that I'm building to this world. I'm not quite sure whether it's just me. I'm, I'm trying to find a bridge.

**[11:49](https://www.youtube.com/watch?v=SKDJo2CopRs&t=709s)** I'd just love to hear sort of like what you think people are building in the, in the industry that like they really shouldn't be-

**[11:56](https://www.youtube.com/watch?v=SKDJo2CopRs&t=716s)** Like that, they should be building it this way or-

**[11:58](https://www.youtube.com/watch?v=SKDJo2CopRs&t=718s)** I, I've got a good anecdote

**[11:59](https://www.youtube.com/watch?v=SKDJo2CopRs&t=719s)** ... I think that would be very helpful too.

**[12:01](https://www.youtube.com/watch?v=SKDJo2CopRs&t=721s)** Oh, I'd love to give examples. Okay.

**[12:02](https://www.youtube.com/watch?v=SKDJo2CopRs&t=722s)** Yeah. Let's, let's give examples. We do one each?

**[12:04](https://www.youtube.com/watch?v=SKDJo2CopRs&t=724s)** Uh, sh- I mean, we'll do five each. Go ahead. [laughs] [laughs]

**[12:08](https://www.youtube.com/watch?v=SKDJo2CopRs&t=728s)** Okay. So, um-

**[12:09](https://www.youtube.com/watch?v=SKDJo2CopRs&t=729s)** I mean, we are here to shill, bro. Like, that's-

**[12:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=731s)** Yeah [laughs]

**[12:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=731s)** That's why we're here.

**[12:14](https://www.youtube.com/watch?v=SKDJo2CopRs&t=734s)** So my favorite example is, uh, the... There's a big thing going around about generative UI at the moment, and people are g- basically, have you heard of json-render?

**[12:23](https://www.youtube.com/watch?v=SKDJo2CopRs&t=743s)** Yeah.

**[12:23](https://www.youtube.com/watch?v=SKDJo2CopRs&t=743s)** You're, like, generating JSON that then you render. It's kind of in the name. Why are you generating JSON? Why don't you just generate HTML or even generate React and then just render that?

**[12:33](https://www.youtube.com/watch?v=SKDJo2CopRs&t=753s)** Well, why, why, why can't you do that? Well, some platforms don't have a primitive to render untrusted code. Well, if... what happens if you did? You could literally get your users, get your, get your customers, get your clankers, get your agents living in the cloud to generate code that they run that then is rendered in a UI.

**[12:51](https://www.youtube.com/watch?v=SKDJo2CopRs&t=771s)** Like, a- a- anyone tried Claude Artifacts?

**[12:54](https://www.youtube.com/watch?v=SKDJo2CopRs&t=774s)** Yeah.

**[12:54](https://www.youtube.com/watch?v=SKDJo2CopRs&t=774s)** That's basically... Yeah, that's it, right? It's just HTML, but it's rendered on your browser. So people don't care so much about that security. What they care about is when they're rendering it on their servers.

**[13:03](https://www.youtube.com/watch?v=SKDJo2CopRs&t=783s)** That's, that's when it starts getting a little bit dodgy, and now they're like, "Right, you need JSON." You don't need JSON anymore. You could render React, and that's... this is how you build it.

**[13:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=791s)** So this is like... There's one fun thing here. Um, yeah, do you wanna go to the next one? Uh-

**[13:16](https://www.youtube.com/watch?v=SKDJo2CopRs&t=796s)** Wait, which, which feature?

**[13:17](https://www.youtube.com/watch?v=SKDJo2CopRs&t=797s)** Uh, Dynamic Workers.

**[13:18](https://www.youtube.com/watch?v=SKDJo2CopRs&t=798s)** Dynamic Workers.

**[13:19](https://www.youtube.com/watch?v=SKDJo2CopRs&t=799s)** Yeah, yeah.

**[13:19](https://www.youtube.com/watch?v=SKDJo2CopRs&t=799s)** Dynamic Workers.

**[13:20](https://www.youtube.com/watch?v=SKDJo2CopRs&t=800s)** Uh, I'll go, like, a little simpler. Okay. So because our agent thing is, like, not, uh... is more the execution environment than the library use, like, you can use LangChain, AI SDK, anything with our Agents SDK.

**[13:30](https://www.youtube.com/watch?v=SKDJo2CopRs&t=810s)** We give you that. But because they're this Durable Object model, it means, uh... Let's say you wanted to build resumable streaming. Okay? So you tell the LLM, "Give me a long story," and you hit refresh in the middle of it.

**[13:43](https://www.youtube.com/watch?v=SKDJo2CopRs&t=823s)** Uh, how, how do you make sure it continues streaming in a serverless world? Okay, now you need to do a database, you need to do replication, you need to do sticky sessions.

**[13:54](https://www.youtube.com/watch?v=SKDJo2CopRs&t=834s)** Uh, in the Durable Objects world, in the Agents SDK world, you just reconnect to it, and if there's a stream going on, it just says, "Well, here's the beginning of the stream, and I'm just going to continue giving you bytes."

**[14:05](https://www.youtube.com/watch?v=SKDJo2CopRs&t=845s)** Uh, it means that you automatically get multi tabs, multi browser sync. Like, you're looking at your phone and the laptop same time. All of these things come out of the box for you.

**[14:13](https://www.youtube.com/watch?v=SKDJo2CopRs&t=853s)** Uh, in fact, like, the killer use case where we started with Durable Objects was for building real-time collaborative sync. Now, I'm a believer that AI should be a multiplayer game.

**[14:24](https://www.youtube.com/watch?v=SKDJo2CopRs&t=864s)** You know, have you noticed? Like, why can I not share a link to my ChatGPT chat with you, and both of us work in the same conversation? Uh, it's because OpenAI hasn't, like, built that, and they're like, "Oh, we have, like, bigger problems to solve.

**[14:38](https://www.youtube.com/watch?v=SKDJo2CopRs&t=878s)** Half our people quit, like, every three weeks," or something like that. [laughs] Uh, it turns out, like, with primitives like this, you don't have to patch it in user land and become this crazy distributed systems engineer.

**[14:49](https://www.youtube.com/watch?v=SKDJo2CopRs&t=889s)** You make it Cloudflare's problem. Well, our problem. Well, I say our problem, but we take credit for the people who actually build it.

**[14:55](https://www.youtube.com/watch?v=SKDJo2CopRs&t=895s)** Yeah.

**[14:55](https://www.youtube.com/watch?v=SKDJo2CopRs&t=895s)** We do the JavaScript on top of it. Uh, so I really like that. Like, the fact that you get sync, streaming, et cetera, out of the box, it just...

**[15:03](https://www.youtube.com/watch?v=SKDJo2CopRs&t=903s)** It means you can play with... You can build your own. You can focus on the things that, like, you care about.

**[15:08](https://www.youtube.com/watch?v=SKDJo2CopRs&t=908s)** Yeah. That's the killer demo, isn't it?

**[15:10](https://www.youtube.com/watch?v=SKDJo2CopRs&t=910s)** I j- I like it so much. Like, just showing, like, the sync is just so fun because then it, like, unlocks. They're like, "Oh, okay, fine. If you can do that, I'm going to worry about making money."

**[15:19](https://www.youtube.com/watch?v=SKDJo2CopRs&t=919s)** It's- [laughs] ... it's a fun thing to do.

**[15:20](https://www.youtube.com/watch?v=SKDJo2CopRs&t=920s)** So, like, would, would it be fair to say you could rebuild a Claude Code cloud interface, which is just-

**[15:29](https://www.youtube.com/watch?v=SKDJo2CopRs&t=929s)** Uh, should we start leaking secrets?

**[15:31](https://www.youtube.com/watch?v=SKDJo2CopRs&t=931s)** Yeah, we can start leaking secrets now. [laughs] Okay. Um, yes.

**[15:33](https://www.youtube.com/watch?v=SKDJo2CopRs&t=933s)** You have the problem of starting a VM-

**[15:35](https://www.youtube.com/watch?v=SKDJo2CopRs&t=935s)** Yes

**[15:36](https://www.youtube.com/watch?v=SKDJo2CopRs&t=936s)** ... and killing the app and resuming the app-

**[15:37](https://www.youtube.com/watch?v=SKDJo2CopRs&t=937s)** Yes

**[15:37](https://www.youtube.com/watch?v=SKDJo2CopRs&t=937s)** ... and it's always hot loading.

**[15:39](https://www.youtube.com/watch?v=SKDJo2CopRs&t=939s)** Yeah. So, so there's some cool things you can do here. Um, because imagine an agent loop that ran in the Agents SDK that did the back end of Claude Code.

**[15:49](https://www.youtube.com/watch?v=SKDJo2CopRs&t=949s)** Now, you have a server that runs, that's persistent, and you can connect to it from any client, so a terminal, from a chat, from a phone, from an iOS app, from, from a web app.

**[16:01](https://www.youtube.com/watch?v=SKDJo2CopRs&t=961s)** It doesn't really matter. Like, like, e- everything is synced between all, between all of your clients. Everything is resumable. Everything is stateful. And, and I guess that-

**[16:10](https://www.youtube.com/watch?v=SKDJo2CopRs&t=970s)** So I guess it's up to Cloudflare to now build a harness- [laughs] ... right? A coding agent that runs purely on Workers and Durable. Hmm, should we build that, Matt? [laughs]

**[16:20](https://www.youtube.com/watch?v=SKDJo2CopRs&t=980s)** Should we, should we be building this? We're... Oh, we are building it, just so we're clear. [laughs] Uh, if I wasn't obvious enough, uh, we hope to ship it imminently.

**[16:31](https://www.youtube.com/watch?v=SKDJo2CopRs&t=991s)** Uh, it ju- Like, the, the conference is taking my time away from burning tokens is what it is. [laughs] Uh, as quickly as I can go back to that. No, but no, we believe in that world.

**[16:41](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1001s)** Look, everyone's building a harness, and everyone's leaning into the benefits of their infrastructure or their philosophy. This is ours, where not only do you have these spin up, spin down stateful agents, but with capabilities of generating code on the fly and running it, like, instantly, uh, really fast, uh, resumability, et cetera, out of the box.

**[17:00](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1020s)** And if you want to delegate to a big container, you should absolutely be able to do that. We ha- uh, well, our team also handles Sandbox, Cloudflare Sandbox SDK.

**[17:10](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1030s)** Uh, you want to run it in a browser? Well, we have a browser. You don't really have to use our stuff. You want to use Daytona? Great product, by the way.

**[17:16](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1036s)** Love their Sandbox stuff. Uh, you wanna use Browser Use, or you want to run... What's the... Lightpanda, is that what it's called?

**[17:23](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1043s)** Yeah.

**[17:23](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1043s)** You can do that. But Workers and our Agents SDK becomes the, the nexus of where, like, it connects around all of the things. That's the vision we have. It's, uh,

**[17:34](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1054s)** happening sooner than later on this.

**[17:35](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1055s)** And particularly, how would you then create a cloud bot, particularly one that can, like, create its own skills? 'Cause I think that, for me, is the, the thing I love the most. [laughs]

**[17:44](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1064s)** Is the ability to just say, like, send it a voice message, and it starts... I've got a cron that does-

**[17:49](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1069s)** Yeah

**[17:49](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1069s)** ... a really great thing now.

**[17:50](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1070s)** So, so we have, um, we have a bunch of storage solutions. Uh, we have one in the Durable Object. So we have, uh, like, SQLite directly in the Durable Object.

**[18:01](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1081s)** So you can store stuff there. You can store stuff in, uh, R2. Um, and all of that, at the moment, you have to kind of wire up.

**[18:09](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1089s)** Mm-hmm.

**[18:09](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1089s)** But imminently, you won't.

**[18:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1091s)** Closer.

**[18:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1091s)** All right, so here's the thing. What is OpenClaw? You want a thing that has a heartbeat-

**[18:15](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1095s)** Yeah

**[18:15](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1095s)** ... you want a thing that has a virtual file system-

**[18:17](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1097s)** Yeah

**[18:17](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1097s)** ... and you want a thing that's connected to services.

**[18:19](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1099s)** And then I control secrets, I can say I, I-

**[18:22](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1102s)** Exactly. And you want extensions.

**[18:24](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1104s)** Yeah.

**[18:24](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1104s)** Which means you want to generate code that's run in a safe sandboxed environment.

**[18:28](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1108s)** Exactly. [laughing] Yeah.

**[18:30](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1110s)** Uh, I implemented extensions, uh, this morning. It works really well, uh, on our thing. Uh, by the way, I'm friends, like, with Mario. Hi, Mario. Uh- [laughing]

**[18:40](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1120s)** Uh, and, uh, yeah, 100%. We love pi, by the way, the pi coding agent. In fact, we want to run pi directly on Workers as well. We've been talking to him about it, because why not?

**[18:49](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1129s)** Uh, but this is the future. Yes, we are, we are working, I'm, we are working nonstop on this right now. If it wasn't for you people, I'd be burning tokens.

**[18:59](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1139s)** Do you have any more questions? How much time do we have? I don't even know how long we've got.

**[19:02](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1142s)** I think we're maybe done.

**[19:03](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1143s)** There's a lot of, um, JavaScript and React love. Um, what about other languages?

**[19:08](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1148s)** Would you like Python?

**[19:09](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1149s)** Sure.

**[19:09](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1149s)** Amazing, so we'll do Python as well. The, uh, Dynamic Workers, our Workers itself supports Python. We just need to spend a little time, like, polishing the rough edges.

**[19:17](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1157s)** Is it first class or...?

**[19:18](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1158s)** Uh, Python is first class, JavaScript is first class, everything else is Wasm. Uh, the thing we have been playing with lately is Zig. Uh, our [REDACTED:gender] here as well.

**[19:26](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1166s)** I think you're the first person to bring Zig into production in Cloudflare Workers-

**[19:30](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1170s)** Yeah

**[19:31](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1171s)** ... for a bunch of things that we actually cannot talk about today. Uh, but Zig, the nice thing about Zig is the Wasm bundles are, like, tiny compared to, like, Go and Rust.

**[19:40](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1180s)** Uh, so other languages do, we do Wasm, or if it is that important to you to run it, like, natively, you spin up a container instead. Again, like, we have a first class SDK that lets you spin it up and do things.

**[19:51](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1191s)** That being said, brother, your LLM is writing code at this point. Like, why does it matter, right? Like, whether it's JavaScript or not.

**[19:58](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1198s)** That's, that's kind of my point as well. Like, why, if, if it can write whatever it wants and-

**[20:03](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1203s)** Yeah

**[20:03](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1203s)** ... you get to write whatever you want.

**[20:04](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1204s)** Yeah, yeah. So the infrastructure right now, first class is JavaScript, Python. Uh, and, uh, y- as you could tell, I'm a React programmer, so I'm like, "Eh, Python too hard."

**[20:12](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1212s)** Uh, but no, we'll polish off those rough edges and we'll do that as well. Hell, we have a thing which lets you run a bundler inside a Worker right now.

**[20:20](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1220s)** It's literally called Worker Bundler. It pulls down dependencies from npm, strips out types, JSX, TypeScript, all of that, and generates, like, the thing that you would, like, run inside it.

**[20:30](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1230s)** So fun because then it uses the Cloudflare cache for dependencies instead of worrying about npm, uh, downtime. It's quite nice.

**[20:40](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1240s)** Hi. Uh, when you said you have to wire up the SQLite storage right now and soon you won't, what, what do you mean by soon you won't?

**[20:49](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1249s)** Um, oh, no, it actually works. It's called @cloudflare/shell. Uh, the APIs shouldn't break, uh, but it's usable today. Uh, it gives you a full file system inside, uh, layered on top of both Durable Object SQLite and R2 for, like, bigger files.

**[21:03](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1263s)** I see.

**[21:04](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1264s)** It works today. You can use it today.

**[21:07](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1267s)** That's awesome.

**[21:07](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1267s)** Actually, that's just it. I, I don't want to talk about the history of that project. Uh, anything else? [laughing]

**[21:13](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1273s)** If you search Sunil's name on Twitter, you'll find the history of that project.

**[21:16](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1276s)** Yeah, it was a little dramatic. Uh, anything else we can help you folks with? Anyone want free credits and shit? Like I said, friends and family company, so [laughing]

**[21:27](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1287s)** Uh, we, uh, I don't know if you wanted to, uh, talk otherwise about the new CMS that we launched last week. Uh, it's called EmDash. Great name for a product in this day and age.

**[21:38](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1298s)** Uh, it runs fully on Workers Durable Objects, et cetera. And, like, the nice thing about EmDash is the plugin system is built fully on Dynamic Workers. So un- so you know how, like, WordPress has a bunch of security incidents because of its plugins?

**[21:52](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1312s)** Well, you just lock down where you run the plugins, and it just works out of the box. EmDash otherwise deploys actually completely on any platform. It's not Cloudflare specific, and we are working on other platform support for this Dynamic Worker bit that we, that we have right now.

**[22:08](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1328s)** Yeah.

**[22:09](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1329s)** Uh, other things-

**[22:10](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1330s)** It's live

**[22:10](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1330s)** ... is vinext. We have a version of Next.js that runs fully on Vite, and it's so fun to use. Uh, what else do we, what, what do we do, bro?

**[22:19](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1339s)** What do we do?

**[22:21](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1341s)** Uh-

**[22:21](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1341s)** Well, the problem is it's like next week is our, in a, one of our, is our agents week, so you'll be seeing a lot from us next week.

**[22:27](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1347s)** Oh, yeah, like twice a year we have these announcement weeks where we get really noisy, and next week's is gonna be particularly noisy, where we announce a bunch of fun stuff.

**[22:38](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1358s)** Yeah. Any more questions? Go on.

**[22:41](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1361s)** How do we become friends and family, us across the-

**[22:43](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1363s)** Uh, send account ID and optionally bribes. [laughing] [laughing] See, it's, it, it, you can consider it a bribe or protection money. Like, I'm trying to also develop a little, like, mafioso vibe around our relationship. [laughing] [laughing]

**[22:57](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1377s)** Uh, but no, dude, like we l- we...

**[23:01](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1381s)** The way that Cloudflare is constructed, the reason it's so cheap is because of decisions made 10 years ago. We don't build massive data centers. Instead, we, uh, install hardware near ISPs.

**[23:11](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1391s)** We buy bandwidth in bulk from, uh, level zero, uh, like top level ISPs, and we do agreements where bytes that cross boundaries, you don't really pay for it and stuff.

**[23:22](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1402s)** So our free accounts aren't marketing expenditure. It's just how the business is constructed. Uh, and I need more people to know that. Like, I spent a sh- a bunch of time, I was like, "How do they give it out for so cheap?"

**[23:33](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1413s)** So it's otherwise $5 a month, and we know people building multimillion dollar, like, SaaSs on top of that. But if you want less than $5, well- [laughing] [laughing]

**[23:43](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1423s)** ... you become friends, friends with us.

**[23:46](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1426s)** Yeah. That's cool. I think we are-

**[23:48](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1428s)** Uh, other fun stuff we have-

**[23:50](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1430s)** We are at time.

**[23:51](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1431s)** Uh, is that time? Oh, well, I guess we are at time. How is no one knocking at... Oh, you're, you're... I'm so sorry. [laughing] [laughing] Uh, especially after we made a-

**[23:59](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1439s)** Yeah. [laughing]

**[23:59](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1439s)** ... thing about the previous session. Thank you so much. We have a booth on the expo floor. I'm speaking today at 5:40 PM. He's speaking tomorrow. You should watch both talks.

**[24:08](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1448s)** Uh, like, look at us, like, uh, I got a haircut for this, you guys. Like, it, it's like- [laughing] Uh, it's gonna be fun. Also, just come hang with us.

**[24:15](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1455s)** We love just, like, chatting with people. Uh, agents.cloudflare.com or developers.cloudflare.com/agents for all the docs. Uh, [REDACTED:url] agents, you can file issues. We love... That, that's just it, like, have your clanker talk to our clankers.

**[24:32](https://www.youtube.com/watch?v=SKDJo2CopRs&t=1472s)** Uh, and, uh, looking forward to seeing what you build. [upbeat music]
