---
title: "Code Mode: Let the Code do the Talking - Sunil Pai, Cloudflare"
video_id: "8txf05vVVl4"
url: "https://www.youtube.com/watch?v=8txf05vVVl4"
upload_date: "2026-04-19"
date_precision: "exact"
duration: "19:40"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3375
---

# Code Mode: Let the Code do the Talking - Sunil Pai, Cloudflare

[Watch on YouTube](https://www.youtube.com/watch?v=8txf05vVVl4) · uploaded 2026-04-19 · 19:40 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/8txf05vVVl4-code-mode-let-code-do-talking))

## Transcript

**[00:00](https://www.youtube.com/watch?v=8txf05vVVl4&t=0s)** [upbeat music] Our next presenter created PartyKit, the open source tool for real-time multiplayer apps.

**[00:22](https://www.youtube.com/watch?v=8txf05vVVl4&t=22s)** For his day job, he builds AI agents at Cloudflare. Please join me in welcoming to the stage, Sunil Pai. [upbeat music]

**[00:58](https://www.youtube.com/watch?v=8txf05vVVl4&t=58s)** 20 minutes to the pub. [audience chuckles] Uh, hi, uh, my name is Sunil Pai. Uh, I work at Cloudflare. Uh, I build agents over there, uh, for the Agents SDK. I'm trying very hard for this not to be a Cloudflare talk, but I think we are on the sponsor board, so that's nice.

**[01:16](https://www.youtube.com/watch?v=8txf05vVVl4&t=76s)** Uh, this is a talk about something we call Code Mode. Uh, I've been wearing the hat, uh, and, uh, there's some prior art to it. We don't claim to have invented it, but this is a talk about the implications of something new that we're, we're discovering.

**[01:31](https://www.youtube.com/watch?v=8txf05vVVl4&t=91s)** So, um, you guys have built, uh, AI applications, and tool calling gets weird at scale. When it's just a couple of tools and very short runs, it's fine, but the moment you start stuffing in, uh, your Google services, your Jira, your Wiki, et cetera, and you have like hundred, hundreds of tools filling up the context, it starts

**[01:51](https://www.youtube.com/watch?v=8txf05vVVl4&t=111s)** breaking. Um, and uh, the composition is weird, and there's this back and forth that you have to do with, uh, the model that's really slow.

**[02:03](https://www.youtube.com/watch?v=8txf05vVVl4&t=123s)** Uh, we decided to take a different tack. Instead of doing this JSON back and forth thing, we asked the model to generate code, usually JavaScript, that we could run against an environment.

**[02:18](https://www.youtube.com/watch?v=8txf05vVVl4&t=138s)** Uh, and some of the benefits seem a little obvious to us. Uh, with code you get a typed API, you can do type checking, there are syntax errors. Uh, models are trained on gigabytes, if not terabytes of data already in the training set.

**[02:34](https://www.youtube.com/watch?v=8txf05vVVl4&t=154s)** Uh, and instead of doing this back and forth, you could write code that executes it all in one run, just one execution.

**[02:43](https://www.youtube.com/watch?v=8txf05vVVl4&t=163s)** So, uh, so this is what I mean, like there are f- uh, fundamental capabilities of code. You're able to do looping, you're able to hold state, uh, you're doing sequencing, paralleliz- parallelization, things that you would normally do with code anyway as an engineer.

**[03:01](https://www.youtube.com/watch?v=8txf05vVVl4&t=181s)** So the first place we applied this, uh, my colleague Matt Carry, who's actually going to be speaking about this a little more tomorrow, you should watch his talk. Uh, the Cloudflare API surface is about 2,600 API endpoints.

**[03:14](https://www.youtube.com/watch?v=8txf05vVVl4&t=194s)** If we exposed a tool for every single one of them, it's about 1.2 million tokens in your first call. Like it just blows. There's no way to create an MCP server for the entire Cloudflare API surface.

**[03:27](https://www.youtube.com/watch?v=8txf05vVVl4&t=207s)** And he had a very clever idea where he exposes just two tool calls, uh, search and execute. Both of these endpoints accept code as an input, literally a string of code.

**[03:41](https://www.youtube.com/watch?v=8txf05vVVl4&t=221s)** For search, the input to the function that you pass to it is the entire OpenAPI, uh, JSON spec. And once it does that execute gives, gives you a whole bunch of functions that you can call against the things that you called.

**[03:55](https://www.youtube.com/watch?v=8txf05vVVl4&t=235s)** And it reduced that 1.2, 1.5 million token thing down to 1,000 tokens. Kind of unheard of. I think it's like 99.9% reduction. Uh, this is gonna be scary. I actually ha- I have a live demo of this, and, um, demos don't usually do me well on stage.

**[04:12](https://www.youtube.com/watch?v=8txf05vVVl4&t=252s)** But, uh, but the point being that we were able to take a wide, super wide API surface and make it incredibly fast.

**[04:21](https://www.youtube.com/watch?v=8txf05vVVl4&t=261s)** Uh, the prompt itself can be, uh, fairly generic. So I should have kicked up the font size on this one. The prompt here is, as a customer you come in and say, "We are getting DDoS-ed.

**[04:34](https://www.youtube.com/watch?v=8txf05vVVl4&t=274s)** I want you to find every offending IP that's like attacking us and block them."

**[04:41](https://www.youtube.com/watch?v=8txf05vVVl4&t=281s)** In a moment of panic when your website is going down, you don't have the time to do menu diving. Uh, the Cloudflare dashboard is famously a little cumbersome to handle.

**[04:53](https://www.youtube.com/watch?v=8txf05vVVl4&t=293s)** Uh, and you just want the thing done, and you can't even get an A, it's like 3:00 in the morning.

**[04:59](https://www.youtube.com/watch?v=8txf05vVVl4&t=299s)** Uh, with a regular MCP thing, and this isn't even talking about stuffing 1.2 million tokens, it would be about eight round trips to do each of those API calls.

**[05:09](https://www.youtube.com/watch?v=8txf05vVVl4&t=309s)** Instead, the model can generate this string of code, run it immediately right next to the API surface and do it in one shot. And it's just running JavaScript. It's just functions and, um, just things that you're exposing on the API surface.

**[05:29](https://www.youtube.com/watch?v=8txf05vVVl4&t=329s)** Okay, live demo. This is a demo of our mythical server. Uh, I hope I'm logged in because if I'm not, I'll need all of you to close your eyes while I enter a password.

**[05:39](https://www.youtube.com/watch?v=8txf05vVVl4&t=339s)** Let's say I just want to like list my workers.

**[05:46](https://www.youtube.com/watch?v=8txf05vVVl4&t=346s)** Oh, there it is. List my workers. I say send.

**[05:50](https://www.youtube.com/watch?v=8txf05vVVl4&t=350s)** Oh, uh, okay, and there's no password required. [audience chuckles] Okay, fine. That's fine. Okay, I give it only read-only access for this demo.

**[05:56](https://www.youtube.com/watch?v=8txf05vVVl4&t=356s)** Uh, do the thing. Yes, allow. Sure, whatever.

**[06:00](https://www.youtube.com/watch?v=8txf05vVVl4&t=360s)** Ba, ba, ba, ba, ba. Nice. Okay, it comes back. And, uh, you'll see it'll start executing tool calls. I should be able to open this up. It has sent- Saying, "Hey, find me all API endpoints that just say the words list workers," or something like that.

**[06:15](https://www.youtube.com/watch?v=8txf05vVVl4&t=375s)** Uh, it then runs code, uh, which, hey, yeah, it's like one single request for the API endpoint to get all the workers. Uh, it must have received a whole bunch of these.

**[06:27](https://www.youtube.com/watch?v=8txf05vVVl4&t=387s)** It's actually going through JavaScript errors now. This is gonna be fun to see if it actually succeeds. [laughs]

**[06:35](https://www.youtube.com/watch?v=8txf05vVVl4&t=395s)** Yikes. Or is it trying to do it like per p- It's trying to paginate through the thing. Assume that this worked anyway, and I'll keep talking while it does this. [laughs]

**[06:46](https://www.youtube.com/watch?v=8txf05vVVl4&t=406s)** Uh, love that this is happening to me on stage because I did test it 10 times before coming on. Uh, I need to pay for the Mythos, uh, uh, model to make this work accurately. [laughs]

**[06:58](https://www.youtube.com/watch?v=8txf05vVVl4&t=418s)** Uh, by the way, you can actually see it is actually, like, listing workers over here. It might just be having trouble, uh, rendering it over here. Um, the point being, uh, we are able to shrink that down.

**[07:08](https://www.youtube.com/watch?v=8txf05vVVl4&t=428s)** Now, if this was a talk about optimizing MCP servers, I would be done and dusted. I was like, "Hey, you should throw this, and trust me, it works when you're not staring at it and have 800 people looking at you on the stage."

**[07:20](https://www.youtube.com/watch?v=8txf05vVVl4&t=440s)** But it did give us an idea that there's something deeper going on here. The ability to, like, run this code and, uh, feels like there's a new way of interacting with systems, with LLMs.

**[07:35](https://www.youtube.com/watch?v=8txf05vVVl4&t=455s)** Um, here's what I think. Like, everyone here is a programmer, and I give you a problem statement like, "You have 200 photos on your desktop. I need you to categorize and rename them."

**[07:48](https://www.youtube.com/watch?v=8txf05vVVl4&t=468s)** First thing you do is you lo- you're going to open up an IDE. You're going to write a little script. Maybe you're going to pass every image to a vision model now because you get a nice caption for it.

**[07:56](https://www.youtube.com/watch?v=8txf05vVVl4&t=476s)** Uh, rename it, and you're done and dusted. That is how you interact with systems. Uh, my mother's not going to do this. Her options are to, well, call me up or usually, like, buy an app, either a desktop, phone.

**[08:09](https://www.youtube.com/watch?v=8txf05vVVl4&t=489s)** And no one's made an app that does exactly just that. There's going to be, like, lowest common denominator apps for photo management, and it's $7 a month. And for some reason, you have to install a daemon which is stealing your crypto or some such stuff.

**[08:24](https://www.youtube.com/watch?v=8txf05vVVl4&t=504s)** Uh, and there's been this dichotomy, and it's fine. Like, until now, this has been an acceptable, uh, this has been an acceptable trade-off that non-technical people will have custom-made interfaces built for their needs and desires.

**[08:39](https://www.youtube.com/watch?v=8txf05vVVl4&t=519s)** LLMs are breaking this boundary. They... Every human being on the planet now has access to a buddy that can spit out code that can interact with systems. Uh, it takes, it takes a line like, "Rename these files by date and location," and generates code and can run it on your, uh, on whatever system you expose to it.

**[09:03](https://www.youtube.com/watch?v=8txf05vVVl4&t=543s)** Uh, I say executed safely here, and that's the bit that I do want to talk about in a minute. The other example I have, so this is Kenton. Kenton is the creator of Cloudflare Workers.

**[09:12](https://www.youtube.com/watch?v=8txf05vVVl4&t=552s)** Uh, famously, I'm... So he does the work, and I like taking credit for his work. This is our relationship in the company. Uh, so he, he had a thread a little while ago where he built, he's built a little vibe coding environment for himself because no one else does that in the world right now.

**[09:27](https://www.youtube.com/watch?v=8txf05vVVl4&t=567s)** So unique. Build your own little vibe coding thing. Uh, the, the thing he asked it to generate was a canvas, one of these tldraw, Excalidraw style canvases. Uh, and it did it.

**[09:40](https://www.youtube.com/watch?v=8txf05vVVl4&t=580s)** It did a little canvas with little brushes and colors. And the first thing Kenton did was draw a Tic-Tac-Toe board on it with a little X in the corner.

**[09:48](https://www.youtube.com/watch?v=8txf05vVVl4&t=588s)** This is the finished state, and I'll get to that in a second. He did that,

**[09:52](https://www.youtube.com/watch?v=8txf05vVVl4&t=592s)** and, uh, what he told the model then is, "I want you to play Tic-Tac-Toe with me." The model, as you can guess, it started generating a Tic-Tac-Toe app. Okay?

**[10:05](https://www.youtube.com/watch?v=8txf05vVVl4&t=605s)** Kenton stopped it immediately. He's like, "Nope. You have access to the entire state of the system." And the state of the system here is an array of strokes. You know, like, just a whole bunch of points, grid line, grid line, X stroke, et cetera.

**[10:21](https://www.youtube.com/watch?v=8txf05vVVl4&t=621s)** He said, "Inspect that and play it with me."

**[10:26](https://www.youtube.com/watch?v=8txf05vVVl4&t=626s)** Uh, immediately, the model started. It output the state into its own context, and it's like, "I recognize what this looks like. It looks like a Tic-Tac-Toe board, and I can see that you put an X in the top left.

**[10:40](https://www.youtube.com/watch?v=8txf05vVVl4&t=640s)** Let me draw a perfect circle in the middle of the app." To be clear, there is no Tic-Tac-Toe code anywhere in the system. The, the emergent behavior is that the model has, like, sure, I now know how to interact with the system with a set of strokes.

**[10:57](https://www.youtube.com/watch?v=8txf05vVVl4&t=657s)** Uh, also, it lost. Uh, by the way, it lost the game, and then when we saw the reasoning traces, we noticed that Opus let Kenton win. [laughs] Which is a whole other weird area of alignment we're not talking about.

**[11:10](https://www.youtube.com/watch?v=8txf05vVVl4&t=670s)** Anyway, so this actually generated a lot of conversation internally, and that's why, like, this talk is a little weird. It's a little woo-woo. I'm not even sure where we are going, and I want to, like, spread the idea to you and have you folks, like, uh, integrate it.

**[11:21](https://www.youtube.com/watch?v=8txf05vVVl4&t=681s)** So the, the phrase we have started using is it stopped generating a program, and it instead started inhabiting the state machine. Uh, there's a Ghost in the Shell reference here.

**[11:31](https://www.youtube.com/watch?v=8txf05vVVl4&t=691s)** For anyone who's over the age of [REDACTED:age], you need ibuprofen, uh, you should go back home. Uh, but no, like, it, it was a very strange thing to, for us not to have a separate app generation stage that you then, like, interact with.

**[11:43](https://www.youtube.com/watch?v=8txf05vVVl4&t=703s)** That is entirely the part of the thing. So what does this new software architecture look like? Uh, everyone's building what they call a harness. Uh, it's because over the last three to six months, everyone has realized that these coding agents are great general purpose computing machines.

**[12:00](https://www.youtube.com/watch?v=8txf05vVVl4&t=720s)** It's why they're running Claude Code. Claude Code? No, they're running Pi on a Mac mini, which is the wrong machine for this, by the way. You don't have to spend $400 for a thing that makes API calls.

**[12:09](https://www.youtube.com/watch?v=8txf05vVVl4&t=729s)** Uh, it's been driving me mad. If you check all the secondhand prices of Mac minis have, like, shot up. I got one before it, but I bought it because I'm special that way.

**[12:17](https://www.youtube.com/watch?v=8txf05vVVl4&t=737s)** Uh, you b- everyone's building this harness, and this architecture of the harness is not just that it can generate code, but it has a safe space to execute this code into which capabilities are, uh, exposed.

**[12:31](https://www.youtube.com/watch?v=8txf05vVVl4&t=751s)** Uh, and there are some attributes to this sandbox. We're calling it a sandbox, which is again, another completely overloaded term, and I have friends in the industry, everyone's building a different kind of sandbox.

**[12:42](https://www.youtube.com/watch?v=8txf05vVVl4&t=762s)** Uh, we have a Sandbox SDK which uses containers and VMs, but that's not even what I'm talking about right now. Um, there are some capabilities to it. Unlike a container, which comes with all sorts of features that you surround with security, you know, you do a bunch of things from the outside, you start with something that has

**[12:59](https://www.youtube.com/watch?v=8txf05vVVl4&t=779s)** no capabilities. The only thing it can do is execute code. It can't do fetches. There's no exposed APIs, no nothing. And then you grant capabilities to it explicitly. Uh, we have something called Dynamic Workers.

**[13:12](https://www.youtube.com/watch?v=8txf05vVVl4&t=792s)** I told you, um, it's not really a Cloudflare talk. Someone else build something better if you think it's better, it's fine. Uh, but this is what we use. We use V8 isolates because they start up really, really quickly, and, uh, it's about 10 years of security hardening.

**[13:25](https://www.youtube.com/watch?v=8txf05vVVl4&t=805s)** Uh, it's in our DNA. We ca- we care a lot about that. Anyway, so we-- you start exposing capabilities as APIs, A, and we also can control all outgoing fetches and any network connections.

**[13:37](https://www.youtube.com/watch?v=8txf05vVVl4&t=817s)** In fact, the default way we recommend you use this is no outgoing fetches, only APIs. It has to be fast, and you need absolute full observability into it. You need to know why last Tuesday it made a trade for $2.3 million for, I don't know, man, like llama poop or something, right?

**[13:54](https://www.youtube.com/watch?v=8txf05vVVl4&t=834s)** You need to go back to that code. You need absolute observability on these systems. It can be V8 isolates like we use. Uh, you could use, I don't know, a web as- WebAssembly, a custom JavaScript interpreter.

**[14:07](https://www.youtube.com/watch?v=8txf05vVVl4&t=847s)** Uh, that's not the main story here. You just want something that's able to execute, that you're able to expose capabilities to and run really quickly. From here, you can start getting really ambitious.

**[14:17](https://www.youtube.com/watch?v=8txf05vVVl4&t=857s)** The example that I showed you was a one-off, take some code, run it on an API, expand. Now, what if you could ex- uh, generate long-running workflows that run for days, months, years?

**[14:30](https://www.youtube.com/watch?v=8txf05vVVl4&t=870s)** Uh, what if each of those instances has some state that it can carry with it, uh, through, um, through its lifetime? What if, in this world of generative UI, you can start generating a perfect, perfectly custom UIs for every single user that you have?

**[14:50](https://www.youtube.com/watch?v=8txf05vVVl4&t=890s)** Everyone who does e-commerce knows this problem. The more popular you get, the more UI becomes this bland thing that has to work for every single user. And then you bring in the ML people and like, "Oh, what if we change the color button this way if it's somebody else?"

**[15:04](https://www.youtube.com/watch?v=8txf05vVVl4&t=904s)** No. You can go absolutely custom. So, um, I, I, I like the fact that I got Opus to generate generative UI for a slide where I'm making a point about generative UI, and it still looks a little bit like shit.

**[15:18](https://www.youtube.com/watch?v=8txf05vVVl4&t=918s)** Uh, but the idea is everyone-- Like ecom-- Uh, let me talk about that e-commerce. Like you have context about everything about the user, the things they like, the orders they have in their cart, the things that might be making them mad.

**[15:29](https://www.youtube.com/watch?v=8txf05vVVl4&t=929s)** You can surface these things as actions. The UI doesn't have to be a blank chat box, though honestly, blank chat box e-commerce might be a lot of fun. Uh, h-here I have two different use cases.

**[15:40](https://www.youtube.com/watch?v=8txf05vVVl4&t=940s)** In the first one, it's, uh, I need to return these shoes and find something similar under $100. If the product engineers have not implemented this, how are-- it's go- it's going to kind of suck and s- but you can generate something on the fly versus what is happening with my, uh, delayed order.

**[15:58](https://www.youtube.com/watch?v=8txf05vVVl4&t=958s)** Point being, we are now in a world where we can generate completely different programs backed by a system that you built on your back end for every single user.

**[16:07](https://www.youtube.com/watch?v=8txf05vVVl4&t=967s)** It's a new kind of software we're building. And this harness idea isn't just built into the product. A lot of people are finding power by running the harness closer to the user simply because then they get to start mashing up all their different services.

**[16:22](https://www.youtube.com/watch?v=8txf05vVVl4&t=982s)** This is an anti-Cloudflare talk at this point. I'm like, you should be running the software on your iPhone, like not so much on our servers. Please run it on our servers.

**[16:30](https://www.youtube.com/watch?v=8txf05vVVl4&t=990s)** Uh, but you-- But there you start getting to stitch together different systems in this safe environment, and you get to do it on a task-by-task basis.

**[16:41](https://www.youtube.com/watch?v=8txf05vVVl4&t=1001s)** Um, I put this in here because I'm a React programmer, and I don't want to freak out the React people by saying no one really wants to build UI anymore.

**[16:48](https://www.youtube.com/watch?v=8txf05vVVl4&t=1008s)** But really, it's a hearkening back to rethinking everything that we have thought about UI and for this new age. I keep thinking about it as part of the tech tree we have not really explored for thirty years because eval wasn't around, but now we have a safe eval, and we have these things that generate code for you.

**[17:06](https://www.youtube.com/watch?v=8txf05vVVl4&t=1026s)** But you do need to be in a place where you understand that your next billion users are these little robots that are generating code for you. To be clear, your customers are still humans, but things interacting with your systems, uh, if you really love your users, you need to find out where they hang out.

**[17:23](https://www.youtube.com/watch?v=8txf05vVVl4&t=1043s)** And they don't hang out in the pub. They hang out in registries. They dream in types and syntax errors, you know? Uh, you need to be thinking about what is the developer experience for these agents.

**[17:35](https://www.youtube.com/watch?v=8txf05vVVl4&t=1055s)** This is something a bunch of companies are already doing really well, by the way. You know? Docs which are Markdown, uh, errors that let the agent know what to do next, uh, discoverability via search.

**[17:46](https://www.youtube.com/watch?v=8txf05vVVl4&t=1066s)** Uh, the big one that I do want to talk, that I want you to

**[17:50](https://www.youtube.com/watch?v=8txf05vVVl4&t=1070s)** embed in your head, I guess, is this idea of capability-based security.

**[17:55](https://www.youtube.com/watch?v=8txf05vVVl4&t=1075s)** This isn't even a JavaScript talk. It can be in Python. It can be in WASM. Uh, I hope it brings a resurgence of Lisp. It's how I kind of learned how like ASTs work.

**[18:05](https://www.youtube.com/watch?v=8txf05vVVl4&t=1085s)** It kind of breaks your brain. Uh, but the, but the attributes are still very much the same, events, sandboxing, capability-based security, embeddable so that it's really fast to start up and run ephemerally.

**[18:18](https://www.youtube.com/watch?v=8txf05vVVl4&t=1098s)** Uh, React programmers simply be-- Well, UI programmers, simply because they have so much, uh, they've been so close to users, I suspect that they'll do particularly well here, and that feels really good to me, by the way.

**[18:29](https://www.youtube.com/watch?v=8txf05vVVl4&t=1109s)** I feel happy about it. So to end,

**[18:33](https://www.youtube.com/watch?v=8txf05vVVl4&t=1113s)** for the longest time, programmers like us, we got code. We had infinite power to interact with any system that we could and complain about it on Twitter because our documentation doesn't have the right CSS or something.

**[18:48](https://www.youtube.com/watch?v=8txf05vVVl4&t=1128s)** JavaScript programmers, super entitled, by the way. Uh, everyone else got buttons and forms. That distinction is breaking. In a world like this, you need to let the code do the talking.

**[18:58](https://www.youtube.com/watch?v=8txf05vVVl4&t=1138s)** The code is the thing that interacts with all your systems. Uh, come talk to me about it at the pub. Like, this is like, it feels like it's opening up a whole new area of research for us, uh, and we have a lot of ideas, and I get to finish my talk and the day with six seconds

**[19:13](https://www.youtube.com/watch?v=8txf05vVVl4&t=1153s)** left. How good is that? [audience laughing] Thank you very much. Appreciate it. [audience applauding] [upbeat music]
