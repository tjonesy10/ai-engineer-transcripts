---
title: "Agent Output Is Not UX: Rendering Layer Your LLM Pipeline Is Missing - Bala Ramdoss, Amazon Lens"
video_id: "maTp79FD9gI"
url: "https://www.youtube.com/watch?v=maTp79FD9gI"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "14:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2047
---

# Agent Output Is Not UX: Rendering Layer Your LLM Pipeline Is Missing - Bala Ramdoss, Amazon Lens

[Watch on YouTube](https://www.youtube.com/watch?v=maTp79FD9gI) · uploaded 2026-07-19 · 14:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/maTp79FD9gI-agent-output-is-not-ux-rendering-layer))

## Transcript

**[00:01](https://www.youtube.com/watch?v=maTp79FD9gI&t=1s)** I asked my AI assistant to help me reserve a table at a popular restaurant. Here's what it gave me.

**[00:09](https://www.youtube.com/watch?v=maTp79FD9gI&t=9s)** Now, it's not wrong. The phone number is there. The hours are right. It even knows the walk-in oyster bar at the front. The model did the real work, but look at the outcome.

**[00:24](https://www.youtube.com/watch?v=maTp79FD9gI&t=24s)** I have to do my research and work towards actually booking that table. Like, we have been here for a while. Now, imagine if you were to build something like this for your customers.

**[00:35](https://www.youtube.com/watch?v=maTp79FD9gI&t=35s)** What would you want it to do? Same answer rendered like this instead. A date, a time, a couple of taps, and then you're done. The agentic product you're building already has all the tools to support your customers' needs.

**[00:53](https://www.youtube.com/watch?v=maTp79FD9gI&t=53s)** The only thing that you need to focus on is the layer between the model and something that a human can interact with.

**[01:00](https://www.youtube.com/watch?v=maTp79FD9gI&t=60s)** That layer is what I'm gonna talk about. The models and agents are here to stay, and we should learn how to make it friendly to the humans.

**[01:09](https://www.youtube.com/watch?v=maTp79FD9gI&t=69s)** Hello, welcome to my talk. I'm Bala Ramdoss. I have been building customer-facing apps for over a decade, and the past six years I have spent, uh, building Amazon Lens.

**[01:22](https://www.youtube.com/watch?v=maTp79FD9gI&t=82s)** Amazon Lens is our suite of camera features powered by AI. It enables you to shop using images, screenshots, and barcodes to discover visually similar products. If you have Amazon app installed, I encourage you to try.

**[01:37](https://www.youtube.com/watch?v=maTp79FD9gI&t=97s)** This talk comes from my experience building, um, customer-facing products that are in millions and millions of mobile devices. Uh, quick dis-disclaimer before I go further, I am giving this talk on my own.

**[01:50](https://www.youtube.com/watch?v=maTp79FD9gI&t=110s)** The opinions in this talk are mine and not my employer's.

**[01:56](https://www.youtube.com/watch?v=maTp79FD9gI&t=116s)** When you think of building UX for an agentic AI, obviously ChatGPT comes into mind. How do you draw these cards? How do you choose carousel versus list? How do you craft this so the human can understand and interact better?

**[02:12](https://www.youtube.com/watch?v=maTp79FD9gI&t=132s)** When you attempt to build something like this, you run into a wall. There are problems that need to be solved from the very early stages of your system. Is that experience going to be snappy or slow?

**[02:26](https://www.youtube.com/watch?v=maTp79FD9gI&t=146s)** Do we get all the information at first or one thing at a time?

**[02:32](https://www.youtube.com/watch?v=maTp79FD9gI&t=152s)** And how do you scale this for mobile apps where versions and device capabilities are fragmented? Like if you notice, none of these problems are due to the model itself.

**[02:42](https://www.youtube.com/watch?v=maTp79FD9gI&t=162s)** The model does its job well. Um, these are delivery problems, and they live in between the model output and what's on the screen. That is the layer that decides whether your product succeeds or not.

**[02:56](https://www.youtube.com/watch?v=maTp79FD9gI&t=176s)** So, uh, for this delivery problem, if, if you had asked me about, uh, about this layer two years ago, I wouldn't have had a name for it. I'd built a couple of AI features by then, and every single time, I solved this part from scratch.

**[03:12](https://www.youtube.com/watch?v=maTp79FD9gI&t=192s)** A bespoke pattern shaped around whatever system I was in. Uh, there was no shared vocabulary for any of it.

**[03:22](https://www.youtube.com/watch?v=maTp79FD9gI&t=202s)** What gets me is that this thing now has a name, Generative UI, and there's an open spec for it, A2UI from Google. Instead of the agent handing you a raw text or HTML, it describes the UI as data, a list of components, and the client renders them with its own native widgets.

**[03:43](https://www.youtube.com/watch?v=maTp79FD9gI&t=223s)** A problem I used to solve alone is becoming something teams get to start from, and that's exactly what I'm excited to dig into.

**[03:52](https://www.youtube.com/watch?v=maTp79FD9gI&t=232s)** Um, normal API returns data, uh, and the client decides how to draw it. Like, your model is good at tool use, uh, coding, and even other complex tasks. It can do UI too, and that is what the Generative UI is about.

**[04:08](https://www.youtube.com/watch?v=maTp79FD9gI&t=248s)** And it's, it's a spectrum. Uh, CopilotKit, a company that does this primarily, lays out, um, uh, in three rungs. At the bottom, uh, we have controlled. The model picks a pre-built component, like a product card.

**[04:25](https://www.youtube.com/watch?v=maTp79FD9gI&t=265s)** It never invents anything. In the middle, um, declarative. The model composes UI, uh, from a catalog, uh, date field, a time field, or a submit button. Um, that's where A2UI sits.

**[04:41](https://www.youtube.com/watch?v=maTp79FD9gI&t=281s)** And at the top, it's fully open-ended. The model generates a novel UI on the fly, like, uh, MCP apps. The higher you go, the more, uh, your client has to trust whatever the model hands it.

**[04:56](https://www.youtube.com/watch?v=maTp79FD9gI&t=296s)** Uh, most production mobile apps live in the bottom two rungs because, you know, that's where you stay safe, and that's what we'll focus on.

**[05:06](https://www.youtube.com/watch?v=maTp79FD9gI&t=306s)** Um, adding to the complexity of UX building, m-mobile apps play an important part. Um, on the web, if a renderer breaks, you know, you ship a fix, and it's live in minutes.

**[05:18](https://www.youtube.com/watch?v=maTp79FD9gI&t=318s)** Uh, mobile apps cannot do that. Like, you're looking at hundreds of millions of installs, and you don't control, uh, when any of them update.

**[05:28](https://www.youtube.com/watch?v=maTp79FD9gI&t=328s)** So when a client meets a content type it's never seen, it doesn't gracefully degrade. It crashes, and it keeps crashing for days or weeks, um, in the hands of people who haven't updated.

**[05:41](https://www.youtube.com/watch?v=maTp79FD9gI&t=341s)** So one rule holds everything that follows for mobile clients. You cannot meaningfully patch the client.

**[05:48](https://www.youtube.com/watch?v=maTp79FD9gI&t=348s)** Um, how does this system look when you zoom out?

**[05:53](https://www.youtube.com/watch?v=maTp79FD9gI&t=353s)** Um, here's a whole simplified pipeline. Uh, version-aware context phase that feeds the model. Uh, yes, that is context engineering. The model outputs typed UI intent, uh, that flows through a BFF, Backend for frontend, and to a client renderer that draws it and, uh, falls back safely when it cannot.

**[06:17](https://www.youtube.com/watch?v=maTp79FD9gI&t=377s)** We'll break it into three patterns. Pattern one, the rendering contract. Pattern two, streaming. Uh, that's the flow in between them. Pattern three, uh, the BFF that sits in the middle.

**[06:30](https://www.youtube.com/watch?v=maTp79FD9gI&t=390s)** Uh, we'll take them one at a time, starting with the contract.

**[06:35](https://www.youtube.com/watch?v=maTp79FD9gI&t=395s)** Uh, the contract is all about making the model be aware of what the client capabilities are. You ensure it, it stays true to the client that the model is trying to draw the UI for.

**[06:48](https://www.youtube.com/watch?v=maTp79FD9gI&t=408s)** Um, what it ensures is that the onus is not on the client or the rendering layer to infer what to show by looking at the token output.

**[06:59](https://www.youtube.com/watch?v=maTp79FD9gI&t=419s)** Um, you also maintain a repository of version map with the capabilities. For example, you introduced a new flight, uh, card UI in version 2.0. Uh, make sure to surface it to the model only from version 2.0 onwards, um, when you build the context.

**[07:20](https://www.youtube.com/watch?v=maTp79FD9gI&t=440s)** The takeaway here is that the model is going to choose the CX, and you provide the right information in its con-context.

**[07:29](https://www.youtube.com/watch?v=maTp79FD9gI&t=449s)** Um, let's take a look at this example. And this, this is usually the hard part of building the system.

**[07:36](https://www.youtube.com/watch?v=maTp79FD9gI&t=456s)** This is the model-facing half of the contract.

**[07:40](https://www.youtube.com/watch?v=maTp79FD9gI&t=460s)** Uh, y-you don't want the model to send back text. Like, you want it to stream, uh, blocks of UI components. Um, a conversation block for what it says in text and a UI block for what, what it wants the client to render.

**[07:58](https://www.youtube.com/watch?v=maTp79FD9gI&t=478s)** The contract even encodes layout rules. In this example, o-one to three flights, a swipeable carousel. Four or more, a vertical list. The model picks the intent. And notice what the model never does.

**[08:16](https://www.youtube.com/watch?v=maTp79FD9gI&t=496s)** It never invents a component. It chooses from a fixed menu that you provide to it. Obviously, it won't be in the millions. It would be a handful. It turns out that it gets significantly harder as you scale your features to more surfaces.

**[08:34](https://www.youtube.com/watch?v=maTp79FD9gI&t=514s)** I'll let you think about how to engineer that context to make sure the model succeeds in, uh, picking one.

**[08:42](https://www.youtube.com/watch?v=maTp79FD9gI&t=522s)** So, uh, that's the contract. Now, let's move on to the streaming part. This was eye-opening to me when I first encountered it. Traditionally, apps make an API call and wait for something to happen.

**[08:58](https://www.youtube.com/watch?v=maTp79FD9gI&t=538s)** When LLMs are involved, um, this pattern becomes ineffective, as often the latency is higher due to the model themselves. And on top of it, there are tons of additional checks to ensure safety and whatnot.

**[09:12](https://www.youtube.com/watch?v=maTp79FD9gI&t=552s)** And we also introduce a new layer that it's gonna be a little bit complex to do the dynamic UI.

**[09:20](https://www.youtube.com/watch?v=maTp79FD9gI&t=560s)** Um, streaming helps here, uh, by not making the client wait for the whole response. It renders things in chunks at a time.

**[09:31](https://www.youtube.com/watch?v=maTp79FD9gI&t=571s)** Take a look at the illustrative example when you have to surface information one chunk at a time. First, you show a skeleton, then partially filled it, then complete it.

**[09:43](https://www.youtube.com/watch?v=maTp79FD9gI&t=583s)** It may take three to four seconds, uh, to get there, but the wait is bearable.

**[09:50](https://www.youtube.com/watch?v=maTp79FD9gI&t=590s)** That kind of changes what you measure for an app, right? You stop chasing the total latency, which we have done for over a decade.

**[10:00](https://www.youtube.com/watch?v=maTp79FD9gI&t=600s)** You start chasing time to first chunk, you know, the first useful thing that your user sees.

**[10:07](https://www.youtube.com/watch?v=maTp79FD9gI&t=607s)** For this reason, the traditional loading spinner won't work for AI features.

**[10:13](https://www.youtube.com/watch?v=maTp79FD9gI&t=613s)** Sometimes you have to get creative and design your feature around it. This may not work for all, but here's a product example. When you know it's going to take time to render something, keep the user engaged.

**[10:26](https://www.youtube.com/watch?v=maTp79FD9gI&t=626s)** The Lens Live allows the user to focus different things, um, tap on an object that they are interested in while they wait for the results.

**[10:36](https://www.youtube.com/watch?v=maTp79FD9gI&t=636s)** Uh, if you don't have the full screen in your control, you can show the thinking CX, but please use it sparingly. The overall AI users have, uh, moved out of the forgiving phase, and now they expect to know what is happening.

**[10:53](https://www.youtube.com/watch?v=maTp79FD9gI&t=653s)** Now that you have a way to stream back different states, you know how to show what your agent is doing. Um, here's an example I copied from Gemini. When, when it starts to work on a task, it gives a glimpse into what the agent is doing.

**[11:08](https://www.youtube.com/watch?v=maTp79FD9gI&t=668s)** Even though it takes 10 seconds, I'm okay if I know what's happening and, uh, be able to trust the agent's final output.

**[11:18](https://www.youtube.com/watch?v=maTp79FD9gI&t=678s)** We have covered streaming. Let's move on to the final and most important part, your new BFF. Pattern one was about how UI gets picked. Pattern two was about how the chunks are delivered.

**[11:33](https://www.youtube.com/watch?v=maTp79FD9gI&t=693s)** Pattern three is all about how the chunks become meaningful UI elements.

**[11:39](https://www.youtube.com/watch?v=maTp79FD9gI&t=699s)** This is a concept of server-driven UI, and it's a spectrum of server control, and the more the server controls, the more you build. The BFF is a subset of it and decides how to render.

**[11:53](https://www.youtube.com/watch?v=maTp79FD9gI&t=713s)** It owns the platform-specific rules like Android versus iOS, that kind of stuff. Uh, it also helps the client to make less decisions and draw what's handed to it. That's the whole idea.

**[12:08](https://www.youtube.com/watch?v=maTp79FD9gI&t=728s)** The BF- BFF doesn't just ship layout. It does a little more. In addition to the format and context, it does the hydration and adds actions.

**[12:23](https://www.youtube.com/watch?v=maTp79FD9gI&t=743s)** Every rendered element carries an action payload to handle what, what a tap does, what the deep link it opens. It, it could even name the impression metric to log.

**[12:34](https://www.youtube.com/watch?v=maTp79FD9gI&t=754s)** It carries this conversational context across turns, so the next response know what came before.

**[12:42](https://www.youtube.com/watch?v=maTp79FD9gI&t=762s)** And the good thing about this is that you can actually do this to your existing apps. You can reuse the existing CX units you already have. Uh, the flight row, the product card, the components your app already shipped in production.

**[12:58](https://www.youtube.com/watch?v=maTp79FD9gI&t=778s)** You're not building a new agentic look into your app, and that's a good way to build for humans. Same brand, same density, same familiar feel. It looks and feels native.

**[13:13](https://www.youtube.com/watch?v=maTp79FD9gI&t=793s)** And that brings to our takeaways. One, the models are highly capable already. You feed a properly typed, versioned contract so it can pick and choose the right CX.

**[13:29](https://www.youtube.com/watch?v=maTp79FD9gI&t=809s)** Two, stream into typed components, not text. Let the user know what your agent is doing.

**[13:38](https://www.youtube.com/watch?v=maTp79FD9gI&t=818s)** Three, let the BFF absorb the model output so the client can stay dumb and safe.

**[13:47](https://www.youtube.com/watch?v=maTp79FD9gI&t=827s)** No-- none of these are about the model. The model was fine.

**[13:52](https://www.youtube.com/watch?v=maTp79FD9gI&t=832s)** This layer is what ships the product. Bringing back to where we started, your agent output is not the CX. You build on it. Thanks for watching. If you'd like to learn more or connect with me, here's a QR code.
