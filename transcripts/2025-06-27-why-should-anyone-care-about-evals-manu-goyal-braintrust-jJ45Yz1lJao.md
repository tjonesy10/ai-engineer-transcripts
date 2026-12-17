---
title: "Why should anyone care about Evals? — Manu Goyal, Braintrust"
video_id: "jJ45Yz1lJao"
url: "https://www.youtube.com/watch?v=jJ45Yz1lJao"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "5:41"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 788
---

# Why should anyone care about Evals? — Manu Goyal, Braintrust

[Watch on YouTube](https://www.youtube.com/watch?v=jJ45Yz1lJao) · uploaded 2025-06-27 · 5:41 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/jJ45Yz1lJao-why-should-anyone-care-about-evals))

## Transcript

**[00:00](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=0s)** [upbeat music] Woo. [clapping]

**[00:17](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=17s)** Woohoo. All right. Who's excited about evals?

**[00:23](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=23s)** Woo.

**[00:24](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=24s)** Woo. All right, what can I do to get those juices flowing? Uh, I'm Manu, and, uh, I work at Braintrust, where we build a platform to do evals and a whole bunch of other stuff.

**[00:36](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=36s)** Um, so I was thinking we could just start by, uh, talking a little bit my, about my own personal evals journey. Now, you might see this picture and say, "Ah, what an adorable little boy absorbed in his Nintendo 64 video game."

**[00:52](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=52s)** But if you look a little closer, you'll see a boy who's deeply disappointed with the state of technology in his society. [laughs] 'Cause this boy, he knows that technology is not meant to be shackled to the constraints of rule-based systems doomed to do the same thing over and over and over.

**[01:12](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=72s)** No, technology is meant to come alive, to grow and adapt, and really be a thought partner to mankind. So I knew this in this moment, which is why I decided to devote my career to being a software engineer in the AI industry. [laughs]

**[01:29](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=89s)** And so I dropped the Nintendo, and I started grinding away on LeetCode. [laughs] And soon enough, I landed a job in the self-driving car industry. Now, we can all learn a lot about self-driving cars, but the, the thing I took away was that, you know, you can spend all day tuning the model, changing the architecture, you know, adjusting

**[01:52](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=112s)** the loss function, all good stuff, but it's never gonna be enough for you to actually ship it to production, right? I can't say, "Oh, my image classification rate went from 98% to 99%, put it on the road."

**[02:07](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=127s)** Right? We need some way to, you know, contextualize this model and understand if it actually works for our real-world application. You know, does it avoid pedestrians? Does it negotiate traffic scenarios appropriately?

**[02:22](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=142s)** Does it obey the law? All this stuff we actually need to understand. And how we're gonna do that is with evals. Now, you know, the whole point here is, you know, evals aren't just unit tests for AI.

**[02:36](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=156s)** They're not just for finding regressions, right? If I didn't have evals, the only way I can get any signal on my changes is by shipping it to prod and then getting signal, you know, in the real world, but that's expensive, it's slow, and ultimately, it's pretty risky.

**[02:53](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=173s)** So what do evals do is, is kind of like if you invest in good evals, you're kind of building a laboratory that lets you run experiments to your heart's content and do 90% of the product iteration loop before going to prod, and then now you can ship much more quickly, much more confidently.

**[03:15](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=195s)** Um, now, furthermore, if you actually apply the same metrics from offline to your online production data, you now have data-driven signal about which examples in prod are gonna be most useful for that next iteration loop.

**[03:32](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=212s)** And so with, with all of this knowledge, I was ... I, my evals journey had completed, and I transformed from this guy to this guy. So, success. [laughs] Now, if this heartfelt childhood story isn't enough to do it for you, you don't have to take my word.

**[03:50](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=230s)** You can take the words of all of these tech luminaries. We have Kevin Weil, Gary Tan, Mike Krieger, Greg Brockman, all extolling the virtues and the necessities of evals.

**[04:05](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=245s)** And surely, if they're all saying it, there's gotta be something to it. It can't be a total scam. So there's gotta be some ... There's gotta be something worth checking out here.

**[04:18](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=258s)** So with all that buzz, I made my way to Braintrust, where our goal is to sort of build the dev platform to, of course, let you do evals, but also do all the things that go along with it.

**[04:31](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=271s)** So that involves, you know, tweaking prompts and experimenting in the playground. It involves logging data and sort of getting the observability component and kind of connecting all those together in this beautiful data flywheel, so that we can, we can let you build the data flywheel to let your AI dreams come true, 'cause that's really what, what we're

**[04:54](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=294s)** here for, for. Now, I know this was a dense and content-heavy presentation. [laughs] So I'll try to distill it with one simple message, which is that the key to industry transformation, the key to success is evals.

**[05:14](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=314s)** Evals. [clapping] Evals. Evals. Evals. Evals. Evals. Evals. Evals. Evals. Evals. Evals. Evals. Evals. Evals.

**[05:24](https://www.youtube.com/watch?v=jJ45Yz1lJao&t=324s)** Woohoo. [clapping] All right. Thank you. Please join the Evals track, Golden Gate Ballroom B. I'll see you there. [upbeat music]
