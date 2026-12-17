---
title: "The Future of Evals - Ankur Goyal, Braintrust"
video_id: "MC55hdWLq4o"
url: "https://www.youtube.com/watch?v=MC55hdWLq4o"
upload_date: "2025-08-09"
date_precision: "exact"
duration: "5:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 866
---

# The Future of Evals - Ankur Goyal, Braintrust

[Watch on YouTube](https://www.youtube.com/watch?v=MC55hdWLq4o) · uploaded 2025-08-09 · 5:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/MC55hdWLq4o-future-evals))

## Transcript

**[00:00](https://www.youtube.com/watch?v=MC55hdWLq4o&t=0s)** [upbeat music] [audience applauding] Awesome.

**[00:22](https://www.youtube.com/watch?v=MC55hdWLq4o&t=22s)** Uh, so today we're gonna talk a little bit about evals to date and where we think evals are gonna be going in the future.

**[00:32](https://www.youtube.com/watch?v=MC55hdWLq4o&t=32s)** Also, for those of you who saw my brother earlier, um, I'm gonna do my best to live up to his energy and, uh, and charisma. [laughs]

**[00:42](https://www.youtube.com/watch?v=MC55hdWLq4o&t=42s)** But, um, yeah, you know, it's been an amazing almost two-year journey for us at Braintrust. We have had the opportunity to work with some of the most amazing companies building, um, I think, the best AI products in the world.

**[00:55](https://www.youtube.com/watch?v=MC55hdWLq4o&t=55s)** Uh, I'm blown away by how many evals people actually run on the product. The average org that signs up for Braintrust runs almost thirteen evals a day. Some of our customers run more than three thousand evals a day.

**[01:11](https://www.youtube.com/watch?v=MC55hdWLq4o&t=71s)** Uh, and some of the most advanced companies that are running evals are spending more than two hours in the product every day working through their evals. And I think one of the things that stands out to me is while we have customers building some of the coolest, most automated, um, AI-based products and agents in the world, evals

**[01:33](https://www.youtube.com/watch?v=MC55hdWLq4o&t=93s)** are such a manual process. Um, you know, to date, every time you run an eval, the best thing you can do is look at a dashboard, and I think we have a pretty cool dashboard in Braintrust.

**[01:44](https://www.youtube.com/watch?v=MC55hdWLq4o&t=104s)** But still, it's just a dashboard that you look at and you walk away and think, "Okay, what changes can I make to my code or to my prompts so that this eval does better?"

**[01:55](https://www.youtube.com/watch?v=MC55hdWLq4o&t=115s)** Um, and I actually think that is all going to change.

**[02:00](https://www.youtube.com/watch?v=MC55hdWLq4o&t=120s)** Uh, so today I'm excited to talk about something called Loop. Loop is an agent that we've been working on for some time now that's built into Braintrust, um, and it's actually only possible because of evals.

**[02:12](https://www.youtube.com/watch?v=MC55hdWLq4o&t=132s)** Every quarter for the last two years, we've run evals on the frontier models to see how good they are at actually improving prompts, improving datasets, and improving scorers. And until very, very recently, they actually weren't very good.

**[02:27](https://www.youtube.com/watch?v=MC55hdWLq4o&t=147s)** In fact, we think that Claude 4, in particular, was a real breakthrough moment, um, and it performs almost six times better than the l- the previous leading model before it.

**[02:39](https://www.youtube.com/watch?v=MC55hdWLq4o&t=159s)** So Loop runs inside of Braintrust, and it can automatically optimize, uh, your prompts all the way to very complex, uh, agents. Um, but just as importantly, it also helps you build better datasets and better scorers because it's really the combination of these three things that make for really great evals.

**[03:00](https://www.youtube.com/watch?v=MC55hdWLq4o&t=180s)** This is a little preview of, of the UI. Um, you can actually start using it today if you are an existing Braintrust user or you sign up for the product.

**[03:08](https://www.youtube.com/watch?v=MC55hdWLq4o&t=188s)** There's a feature flag that you can just flip on called Loop and start using it right away. Um, by default, it uses Claude 4, but you can actually pick any model that you have access to and start using it, whether it's an OpenAI model, a Gemini model, or maybe some of you are building your own LLMs.

**[03:24](https://www.youtube.com/watch?v=MC55hdWLq4o&t=204s)** You can use those as well. Um, and as you can see, it runs directly inside of Braintrust. One of the things that we, uh, learned from working with a lot of users is how important it is to actually look at data and look at prompts while you're working with them, and we didn't want that to go away,

**[03:43](https://www.youtube.com/watch?v=MC55hdWLq4o&t=223s)** uh, when we introduced Loop. So every time it suggests an edit to your data, or it suggests a new idea for scoring, or it suggests an edit to one of your prompts, you can actually see that side by side directly in the UI.

**[03:56](https://www.youtube.com/watch?v=MC55hdWLq4o&t=236s)** Um, of course, for the more adventurous among you, there's also a toggle that you can turn on that says, like, "Just go for it," and it will go and optimize away, um, which actually works really well.

**[04:10](https://www.youtube.com/watch?v=MC55hdWLq4o&t=250s)** So just to recap, uh, to date, evals have been a critical part of building some of the best AI products in the world, but the task of actually doing evaluation has been incredibly manual.

**[04:23](https://www.youtube.com/watch?v=MC55hdWLq4o&t=263s)** And I'm excited about how over the next year, uh, evals themselves are going to be completely revolutionized by the latest and greatest that's coming out, um, from, you know, the frontier models themselves.

**[04:34](https://www.youtube.com/watch?v=MC55hdWLq4o&t=274s)** And we're very excited to incorporate that into Braintrust. Please, if you're not already using the product, try it out. Uh, try out Loop. Give us your feedback. Uh, we have a lot of work to do, um, and we'd love to talk to you.

**[04:46](https://www.youtube.com/watch?v=MC55hdWLq4o&t=286s)** We're also hiring, uh, so if you're interested in working on this kind of problem, whether it's the UI part of it, the AI part of it, or the infrastructure, uh, side of it, we'd love to talk to you.

**[04:56](https://www.youtube.com/watch?v=MC55hdWLq4o&t=296s)** Um, you can scan this QR code. Uh, it should be over there. Yeah. You can scan the QR code and, and get in touch with us. Uh, we'd love to chat.

**[05:04](https://www.youtube.com/watch?v=MC55hdWLq4o&t=304s)** Thank you. [audience applauding] [upbeat music]
