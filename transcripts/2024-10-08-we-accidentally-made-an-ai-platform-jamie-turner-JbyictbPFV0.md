---
title: "We accidentally made an AI platform: Jamie Turner"
video_id: "JbyictbPFV0"
url: "https://www.youtube.com/watch?v=JbyictbPFV0"
upload_date: "2024-10-08"
date_precision: "exact"
duration: "5:36"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 950
---

# We accidentally made an AI platform: Jamie Turner

[Watch on YouTube](https://www.youtube.com/watch?v=JbyictbPFV0) · uploaded 2024-10-08 · 5:36 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/JbyictbPFV0-convex-launch))

## Transcript

**[00:00](https://www.youtube.com/watch?v=JbyictbPFV0&t=0s)** [upbeat music] So, uh, originally I had this very fancy title for this talk, Deterministic Workflow and, uh, I don't know.

**[00:19](https://www.youtube.com/watch?v=JbyictbPFV0&t=19s)** But what I really wanna title it is, We Accidentally Made an AI Platform and What Are We Gonna Do About It? [clears throat] Convex's true mission, my company, is to replace traditional back-end engineering, uh, all the kinda stuff that we do on back-end engineering.

**[00:35](https://www.youtube.com/watch?v=JbyictbPFV0&t=35s)** Generative AI, by the way, thinks that fate limiting is one of those things. It's kinda cool. Um, sounds ominous, but, um, it is onimus- ominous, right? So we glue things to things.

**[00:45](https://www.youtube.com/watch?v=JbyictbPFV0&t=45s)** We configure stuff for, uh, different systems. We map data formats constantly, and a lot of times teams are spending a lot of their time, like half their time on this stuff.

**[00:55](https://www.youtube.com/watch?v=JbyictbPFV0&t=55s)** It has nothing to do with your product. Your users don't care, and they don't benefit. Um, so we wanna replace all this stuff with a high-level API, kind of functional interface that feels native to your application, similar to something like Firebase or Parse before it.

**[01:10](https://www.youtube.com/watch?v=JbyictbPFV0&t=70s)** So if you were doing this in the twenty twenties and it was a design exercise, what would you replace all that stuff with? What would that API look like?

**[01:18](https://www.youtube.com/watch?v=JbyictbPFV0&t=78s)** Well, for us, we took heavy inspiration from React and really more generally, the way that kind of all applications are starting to have this functional reactive data flow relationship to state.

**[01:29](https://www.youtube.com/watch?v=JbyictbPFV0&t=89s)** Um, if you're not familiar with React, here's a little baby example. You can create a state variable. It has the setter. And what React really empowers is it makes sure that whenever that state changes, all the places that depend on it are updated, re-rendered, um, refreshed.

**[01:46](https://www.youtube.com/watch?v=JbyictbPFV0&t=106s)** And so in this case, our app would have, "Hi, Olivia," in all caps. The problem is this paradigm breaks down when the server gets involved. The server doesn't play the game this way.

**[01:55](https://www.youtube.com/watch?v=JbyictbPFV0&t=115s)** You still have to poll the server. You have to invalidate caches. You have to invent your own push mechanisms. So Convex fixes that. So Convex has queries and mutations like other frameworks you may be familiar with.

**[02:06](https://www.youtube.com/watch?v=JbyictbPFV0&t=126s)** But in Convex's case, it completely tracks pervasively data flow and dependencies through the back end. And so it extends the reactive paradigm into the back end. Um, queries are these universally subscribable app, um, entities that applications can, uh, get updates from as soon as updates are available.

**[02:27](https://www.youtube.com/watch?v=JbyictbPFV0&t=147s)** So you might say, "What does this have to do with AI?" [chuckles]

**[02:31](https://www.youtube.com/watch?v=JbyictbPFV0&t=151s)** So what it has to do with is that some of the reacting entities are actually server-side actions. It's not just the application. This may be a kind of architecture you've thought through before or played with, so something like a note-taker.

**[02:43](https://www.youtube.com/watch?v=JbyictbPFV0&t=163s)** You know, maybe you're doing Automatic speech recognition, and then you summarize it, and you generate Embeddings, and find related notes or whatever. And along the way, th-these different checkpoints, the application sometimes needs to be brought in, show the summary, you know, show related notes, et cetera.

**[02:59](https://www.youtube.com/watch?v=JbyictbPFV0&t=179s)** Um, but in practice, we find that apps are actually a lot more sophisticated than this. This is a developer named [REDACTED:username] who's building an application on Convex that kinda like generates a first project plan given a prompt.

**[03:10](https://www.youtube.com/watch?v=JbyictbPFV0&t=190s)** So in this case, he is, uh, an app to track recipes, and when he creates-- hits Create Plan, it's running on Convex. This is sort of like, uh, let's get a bunch of, like, project names.

**[03:21](https://www.youtube.com/watch?v=JbyictbPFV0&t=201s)** Let's get first features requests, color palettes, icon ideas. All of these, as you can imagine, are kind of concurrent chains that are running in the background, um, and all of them kind of flow into the application as they have results.

**[03:35](https://www.youtube.com/watch?v=JbyictbPFV0&t=215s)** It ends up that Convex's kind of combination of, like, seamlessly syncing state between these back-end steps, and the application is incredibly useful for a lot of generative AI apps.

**[03:45](https://www.youtube.com/watch?v=JbyictbPFV0&t=225s)** And for that reason, post-ChatGPT boom, like ninety-plus percent of projects on Convex are generative AI, um, and a lot of generative AI startups. So here's what we're doing about it. [chuckles]

**[03:56](https://www.youtube.com/watch?v=JbyictbPFV0&t=236s)** So the first thing we did is we got a lot of feedback from developers that one of those steps was always vector indexing or quite often ven- vector indexing.

**[04:04](https://www.youtube.com/watch?v=JbyictbPFV0&t=244s)** So the developer said, "This is how you make a schema on Convex." It's just TypeScript, type completions, all that good stuff. They said, "Well, you already allow us to add indexes to our fields like this.

**[04:15](https://www.youtube.com/watch?v=JbyictbPFV0&t=255s)** Could you allow us to add vector indexes?" And so we said, sure. We rolled that out late last year, and it's being used very broadly now by projects on Convex.

**[04:24](https://www.youtube.com/watch?v=JbyictbPFV0&t=264s)** Uh, the second thing we just did, um, which just kind of announcing right now, is we started a Convex for Startups program. Discount program, kind of access to startup-only forums and events and stuff like that.

**[04:37](https://www.youtube.com/watch?v=JbyictbPFV0&t=277s)** Um, and the first batch, we just admitted tons and tons of generative AI companies in it. So [chuckles] again, this is sort of like, uh, the, the most engaged, excited, uh, customers right now.

**[04:49](https://www.youtube.com/watch?v=JbyictbPFV0&t=289s)** And then very soon we're releasing these kind of high-level components. We have this Convex Components framework, which kind of encapsulates whole state machines in these building blocks, so you can easily drop into your app to have your back end encompass these sophisticated workflows that we've de-- co-developed with customers, um, very easily and rapidly.

**[05:07](https://www.youtube.com/watch?v=JbyictbPFV0&t=307s)** So anyway, that's us. If you're building something cool in generative AI and you wanna sort of ship with confidence and quickly, check us out at convex.dev. Thank you. [upbeat music]
