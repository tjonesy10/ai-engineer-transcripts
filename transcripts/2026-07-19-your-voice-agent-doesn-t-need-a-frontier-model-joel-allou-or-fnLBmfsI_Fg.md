---
title: "Your Voice Agent Doesn't Need a Frontier Model - Joel Allou & Ornella Bahidika, Microsoft"
video_id: "fnLBmfsI_Fg"
url: "https://www.youtube.com/watch?v=fnLBmfsI_Fg"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "5:45"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 885
---

# Your Voice Agent Doesn't Need a Frontier Model - Joel Allou & Ornella Bahidika, Microsoft

[Watch on YouTube](https://www.youtube.com/watch?v=fnLBmfsI_Fg) · uploaded 2026-07-19 · 5:45 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/fnLBmfsI_Fg-your-voice-agent-doesnt-need-frontier-model))

## Transcript

**[00:00](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=0s)** Hi. I'm Ornella, and that's Joel. And we built Ace, a live AI voice tutor. It run on a small model on purpose, and I want to tell you more why that's not a compromise.

**[00:14](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=14s)** Quick gut check. That silence on a voice call, that's the difference between a tutor and a broken app. When a voice agent pause for even a second, your brain says it's dead.

**[00:31](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=31s)** So when the answer feel a little off, every instinct says reach for the smartest, biggest model. In voice, that instinct is actually backwards.

**[00:44](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=44s)** Because our budget was never IQ, it's millisecond.

**[00:49](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=49s)** The AI model need to start talking in about 950 milliseconds. A frontier model that think for a full second has already lost the room, no matter how good the answer is.

**[01:04](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=64s)** So we made the model small and took the hardest po- jobs away from it. It doesn't decide when happen... what happened in the lesson. It ha- it doesn't track what the student knows.

**[01:17](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=77s)** It doesn't plan what's next. We have a system in place to do that, and it hands the model a summary every turn. What's left for the model is one thing it's really good at, talking, and that's it, right.

**[01:32](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=92s)** Joel, go on and show them what it actually feel like.

**[01:36](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=96s)** Yeah. If maybe I can add some color to what Ornella was mentioning. So if you think about the models of today, especially the frontier model, let's take Claude 4.7, which is, uh, from Anthropic.

**[01:49](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=109s)** The model is really good at reasoning. You can give it a problem, in this case a lesson, and it can reason through it, it can reason through what the student is asking, and it can come up with the answer.

**[02:00](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=120s)** But that is actually precisely the problem because the reasoning can take couple of seconds, and those seconds are really valuable when you are building voice applications. So what we are doing is saying, "Hey, let's extract all of the thinking away from the model so that the model focuses on only what matters," which is speaking, in our

**[02:24](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=144s)** case. So all of the thinking is extracted into a state machine. So for Ace, we have thought about all the scenarios that are needed for a lesson. We have built a state machine that is able to coordinate each step to the next, and we've also added intelligent layer on top to derive some of the mastery that a

**[02:45](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=165s)** student might need for the lesson to be complete. So everything, when it comes to what happens next, when it comes to what needs to be displayed, when it comes to how to actually answer a question, it's all done outside of the model, and we simply feed that output to the model to speak out.

**[03:07](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=187s)** And so let's go ahead and look at an example and see how that works in real time. So the first video here is without the implementation we've done. So it's a simple Opus 4.7.

**[03:19](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=199s)** We ask a very simple question, and as you can see, the model is thinking, it's reasoning, and it takes couple of seconds to return the answer back to the user.

**[03:28](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=208s)** In this video, we've added everything we just talked about on Haiku 4.5, which is a much smaller model. Same question, but now you see that the answer comes in about 900 milliseconds.

**[03:42](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=222s)** And so that's the beauty of building around the model. So by removing all of the thinking, all of the logic, all of the reasoning from the model and actually putting it within the code, we actually saved a lot of time and allows us to use smaller models, which are cost effective and actually better at real-time voice applications.

**[04:04](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=244s)** And as you can see, this feels almost instant. And again, that's because all of the smart parts have already happened prior to the model actually speaking.

**[04:15](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=255s)** But I have to be honest because this isn't necessarily free. It has a cost, right? A small model like the Haiku 4.5, if it doesn't have any scaffolding, tend to drift on long structure and really needs strict rules in order to be able to stay organized.

**[04:35](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=275s)** So the scaffolding piece is the price. But the good thing is you pay it once and in code, right? Not on every single turn. So here's the rule: pick the fastest model that your latency budget allows, and then spend the rest of your time actually building the scaffolding.

**[04:54](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=294s)** So in our case, right, maybe you build a state machine. You build the reasoning process. You think about scenarios. What happens if this happens? How should your model handle it?

**[05:04](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=304s)** Everything that comes with the logic, everything that comes with the reasoning, you do that outside of the model and then allowing the model to focus on that one thing that it's really good at.

**[05:16](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=316s)** And so that's true for voice applications like Ace. That's true for real-time applications where latency is of priority, and that's really true for anything that is high volume, right?

**[05:28](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=328s)** In those cases, the model is the smallest part of the system. So this is Joel and Ornella, and we are building Ace again. And if you have any questions, let us know.

**[05:41](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=341s)** Thank you.

**[05:42](https://www.youtube.com/watch?v=fnLBmfsI_Fg&t=342s)** Thank you.
