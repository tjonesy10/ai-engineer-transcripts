---
title: "Don't Let the LLM Drive - Ornella Bahidika & Joel Allou, Microsoft"
video_id: "m24UKZomm7k"
url: "https://www.youtube.com/watch?v=m24UKZomm7k"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "6:08"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 989
---

# Don't Let the LLM Drive - Ornella Bahidika & Joel Allou, Microsoft

[Watch on YouTube](https://www.youtube.com/watch?v=m24UKZomm7k) · uploaded 2026-07-19 · 6:08 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/m24UKZomm7k-dont-let-llm-drive))

## Transcript

**[00:00](https://www.youtube.com/watch?v=m24UKZomm7k&t=0s)** Hi, I'm Ornella, that's Joel. And we built Ace, a live AI voice tutor that runs a full lesson, start to finish reliably. The trick is LLM is not in charge.

**[00:13](https://www.youtube.com/watch?v=m24UKZomm7k&t=13s)** If you have shipped a multi-step agent, you know this moment. It nails the demo, then a real user gets in, and halfway through, the agent decide it's done, or skip a state or even loops.

**[00:26](https://www.youtube.com/watch?v=m24UKZomm7k&t=26s)** The demo never show you that. And the first fix everyone reaches for is prompt it harder, add more rules. But reliability was never a prompting problem. It's a control problem.

**[00:41](https://www.youtube.com/watch?v=m24UKZomm7k&t=41s)** Think of it this way. The model is the talent, and the harness is the director. The model is brilliant at delivering a line, but it's really terrible at remembering if it's on step three of six.

**[00:53](https://www.youtube.com/watch?v=m24UKZomm7k&t=53s)** So we stop asking it to. A lesson is a small state machine with intro, teach, check, grade, advance, and wrap. Each steps hands the model a narrow contract. Do this one thing, return it.

**[01:10](https://www.youtube.com/watch?v=m24UKZomm7k&t=70s)** The harness validates what comes back, advance the state, and decide what's next. The model never decide where we are. That's the design. Joel is going to show you the harness thing.

**[01:24](https://www.youtube.com/watch?v=m24UKZomm7k&t=84s)** Yeah. So when we think about the frontier models of today, let's take for example, um, Opus 4.7 Claude from Anthropic, you see that oftentimes people leverage the model for essentially everything.

**[01:40](https://www.youtube.com/watch?v=m24UKZomm7k&t=100s)** For the thinking, for the processing, right? And for everything in between. While that can be good, it's not always effective in situation like ours where we are building a live AI tutor that is speaking back and forth with students, right?

**[01:57](https://www.youtube.com/watch?v=m24UKZomm7k&t=117s)** For something like this, we have a need to actually build something that is reliable, something that is cost-effective, and something that is fast, right? So this is where the idea of leveraging the concept of harness engineering has come in, where instead of having a model that is really intelligent sort of go through everything for us, we will

**[02:21](https://www.youtube.com/watch?v=m24UKZomm7k&t=141s)** build all of these steps that are needed and provide only the input required for the model to execute a specific scenario. So when we were building Ace, we actually thought very deeply about state machines, right?

**[02:35](https://www.youtube.com/watch?v=m24UKZomm7k&t=155s)** What is the step right now? And what is the possible steps that could come after? And within each of the steps, what are concrete things that we can provide to the model so that it is confined to that specific action, it is confined to that specific step at that particular moment and only execute what needs to be

**[02:55](https://www.youtube.com/watch?v=m24UKZomm7k&t=175s)** done. So by doing this, instead of having a very heavy model like a four point seven, we're actually able to rely on something like a Haiku four point five, which is a much smaller model, doesn't have as much reasoning capabilities, but because of the harnessing around it, is still able to perform at the level in which we

**[03:14](https://www.youtube.com/watch?v=m24UKZomm7k&t=194s)** expect, saving money, saving time, and saving latency. So let's go ahead and play this recording, which will show us logs, um, about a particular lesson. So as you can see in this video, especially on the right side, we see logs on all of the different harnessing that are happening, right?

**[03:35](https://www.youtube.com/watch?v=m24UKZomm7k&t=215s)** So for example, we see that there is harnessing for a section which provides input to the model about exactly what to speak about, what to do. We have harnessing about drawing on the whiteboard.

**[03:48](https://www.youtube.com/watch?v=m24UKZomm7k&t=228s)** We have harnessing that deals with clearing the queue. We have steps to how to end the lesson and everything in between, right? So everything that would allow us to actually build the lesson in a way that is reliable, even if there's a new scenario that comes in, we try to incorporate that in our state machine.

**[04:09](https://www.youtube.com/watch?v=m24UKZomm7k&t=249s)** We try to incorporate that with- within the lesson, right? So again, the model, all it worries about is given an input, it knows which action to take, and it provides the output of that action, right?

**[04:21](https://www.youtube.com/watch?v=m24UKZomm7k&t=261s)** And so the model never really, um, um, has to think. It proposes, but ultimately it is the harness that decides. And so for his-- Ace specifically, there are three things that we wanted to think about.

**[04:33](https://www.youtube.com/watch?v=m24UKZomm7k&t=273s)** Like when is the lesson done is one, right? Did the student actually get it right? Like, did they actually learn in the way they were supposed to? And what comes next, right?

**[04:41](https://www.youtube.com/watch?v=m24UKZomm7k&t=281s)** And so everything that comes within those three categories, all of the different questions, all of the different actions that the models needs to take, we have engineered that outside of the model, right?

**[04:52](https://www.youtube.com/watch?v=m24UKZomm7k&t=292s)** So again, it's an input. The model receives it and gives us an output, right? And so this is very, very important, and we have found this to be very remarkable, right?

**[05:02](https://www.youtube.com/watch?v=m24UKZomm7k&t=302s)** So again, the, the... This is applicable to really everything, right? It's applicable to something like Ace that is a voice model. It's applicable to coding agents, to apps, runbooks.

**[05:15](https://www.youtube.com/watch?v=m24UKZomm7k&t=315s)** Um, it's applicable to onboarding flows, right? The same rule applies, right? We want to find a way to not let the model think, but building abstractions around it. So a good way to, to remember on whether you should use this abstraction is essentially to think about the reliability of your agent, right?

**[05:35](https://www.youtube.com/watch?v=m24UKZomm7k&t=335s)** If it's somewhat of a coin flip, then you wanna take the control flow out of the model. You want the model to not make as many decisions as it could, and instead build those decisions around the model and simply feed an easy input so that the model can easily produce an output, right?

**[05:53](https://www.youtube.com/watch?v=m24UKZomm7k&t=353s)** So don't let the model talk, right? Or actually let it talk, but don't let it drive. So we're Joel and Ornella. This is Ace, and if you have any questions, please let us know.

**[06:05](https://www.youtube.com/watch?v=m24UKZomm7k&t=365s)** Thank you.

**[06:06](https://www.youtube.com/watch?v=m24UKZomm7k&t=366s)** Thank you.
