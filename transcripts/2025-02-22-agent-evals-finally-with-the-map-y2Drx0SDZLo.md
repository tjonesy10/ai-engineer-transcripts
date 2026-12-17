---
title: "Agent Evals: Finally, With The Map"
video_id: "y2Drx0SDZLo"
url: "https://www.youtube.com/watch?v=y2Drx0SDZLo"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "13:31"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2002
---

# Agent Evals: Finally, With The Map

[Watch on YouTube](https://www.youtube.com/watch?v=y2Drx0SDZLo) · uploaded 2025-02-22 · 13:31 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/y2Drx0SDZLo-agent-evals-finally-map))

## Transcript

**[00:01](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=1s)** Hi, this is Ari Heljakka from Root Signals, uh, presenting agent evaluations finally with the map. So, the agent evaluation is rather art than science, and ultimately it is nonetheless required to actually ensure that your agents do what you expect them to do, especially when you're launching them in production.

**[00:26](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=26s)** So, without further ado, let's just, uh, dive right there into the map and start to get an understanding of what are all the things involved if you want to evaluate all the aspects of your agents.

**[00:42](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=42s)** Uh, so the agent evaluation can be actually neatly divided to the semantic and behavioral parts of what the agents do. The semantic part is all about how do the representations, uh, of the reality that the agent has actually relate to the reality.

**[01:02](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=62s)** Whereas the behavioral parts, uh, are all about how do the actions and the tools that the agent is using actually contributing to the achievement, uh, of the agent's goals in its environment, and ultimately what kind of effects it will have on its environment as well.

**[01:23](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=83s)** The semantic part, uh, is, uh, further divided into what could be called the single step or single turn, uh, items, which are, uh, like coherence, consistency, et cetera, so various semantic virtues, and what can be called the multi-turn

**[01:42](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=102s)** aspects of the same, so these relate to chat and reasoning. Whereas in the behavioral part, you also have this distinction whether you're looking at the task progression and planning or then individual selection and usage of tools.

**[01:57](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=117s)** So let's, uh, dive into each of these and paying also attention to the fact that truthfulness, uh, is ultimately achieved by grounding, uh, the representations in your data, often with RAG.

**[02:14](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=134s)** Whereas, uh, the goal achievement is what actually, uh, is achieved by grounding to the tools that the agent has available. And this is sort of a symmetry that is not accidental because in a sense, there is similarity and analogy between, uh,

**[02:39](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=159s)** representations and behaviors because representing the world is a kind of activity, so you can see that, uh, that the representations are, are in a sense a special case of tools, special case of, uh, uh, of behaviors.

**[02:58](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=178s)** And, uh, let's then dive into these individual parts of the map.

**[03:08](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=188s)** So first, looking at the semantic quality for the single-turn case. So here we have these universal virtues. There's a long list of these that you can look at, uh, and these are actually non-agentic in a sense, and we are only covering them here because of completeness, so that you can sort of understand these agentic parts through this

**[03:29](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=209s)** contrast. So these are things like, uh, uh, is the,

**[03:36](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=216s)** uh, the reply that the agent is giving to the user, is this consistent? Is the, is the content actually safe? And so on and so on. And then there's the inter-interesting and important part of whether whatever the agent is actually saying, if it's, uh, aligning, uh, with the values of, uh, of the organizations or people, uh, who

**[03:58](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=238s)** are the stakeholders, and also whether it adheres to the policies of the same.

**[04:04](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=244s)** RAG, or what could be more generally called the at-attention management,

**[04:10](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=250s)** uh, is then something that need to measure through specific evaluators, such as those looking at whether the retrieved context, uh, was correct, whether all of it was comprehensively recalled, uh, and so on and so on.

**[04:23](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=263s)** And ultimately relating the answers, uh, to the external reality through what is often called the faithfulness, which is then separate from, uh, from the both the answer-question relevance and also from the notion of factfulness in general, which, uh, relates to the reality beyond just the reference data that the RAG is using.

**[04:46](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=286s)** So now moving forward, uh, we should also pay attention to the fact that the RAG evaluations actually come, uh, in many forms, and they're, they also have certain symmetries, uh, that are not that difficult to understand when you look at them, uh, through, uh, a map like this.

**[05:06](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=306s)** So they are all just, uh, essentially looking at different relationships between the parts of the RAG pipeline. But this is not the, the main topic of the presentation, so you can look, look up more information through the, uh, background material links that we provide.

**[05:23](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=323s)** So then moving to the multi-turn case. The multi-turn in the semantic qua-quality sense means essentially chat, conversation histories, how do these develop, what sort of things we want to look for in these, consistency, etc., adherence and sticking to the topics when that is actually necessary.

**[05:41](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=341s)** Sometimes we want to allow changing topics if the, for example, the chatbot, uh, user is, if user wants to change the topic, or sometimes we don't, but we need to be able to, uh, be aware of this.

**[05:53](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=353s)** Then super important, uh, and almost groundbreaking progress has been achieved by

**[06:00](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=360s)** uh, by, uh, investments in reasoning. So you can also, uh, actually evaluate the reasoning traces, the reasoning, uh, chain of thought, uh, uh, if, if allowed to use that term here.

**[06:12](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=372s)** And that's sort of another way of looking at the kind of, uh, sequential or mul- well, multi-turn and sequential, uh, kinds of activities that the agent is just doing in the course of its reasoning and representations of the world

**[06:26](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=386s)** before even taking any kind of actions. And now we move to the action side. So here we have, uh, things to evaluate, such as whether the agent's actually following instructions.

**[06:37](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=397s)** Is it extracting the, the tool characteristics, uh, correctly? Is it selecting the right-- Is the right tool being selected? Is the output quality of the tools correct? Are the errors it uses handled correctly?

**[06:50](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=410s)** Are the structures, co- in the JSON tool usage, uh, format, are they, uh, correct? So these are all, all the things that relate to, uh, to the behaviors, even before you have a chain of, uh, behaviors.

**[07:04](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=424s)** And when you move to this chain of behaviors or multi-step or, uh, multi-turn, uh, cases, so then you actually start to look at, like, are, are the actions that the a- agent is taking converging towards actually achieving its goal?

**[07:20](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=440s)** And, uh, is the plan that the agent might have actually consistent, and is it actually, uh, high quality in whatever sense you want to measure that? Uh, so then both of these are actually grounded, uh, on external reality.

**[07:36](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=456s)** So, uh, like mentioned, the representations are grounded on truthfulness, and, uh, the activities and behaviors are ultimately grounded by goal achievement and utility.

**[07:50](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=470s)** Uh, and this is, uh, what sort of, uh, is the ultimate, uh, metric to everything else and, uh, that the agent is trying to do, and all these other things along the way are sort of just proxy metrics, so to speak.

**[08:08](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=488s)** Uh, moving to other practical considerations, we can only scratch the surface here, so I'm just sort of listing not to leave these out, but they don't neatly fall into this, uh, general map that I presented, but should also be taken into account on the background.

**[08:23](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=503s)** So most important of which is the cost and latency optimization. So generally, you want to-- the agent to progress towards its goal as quickly as possible and as cheaply as possible.

**[08:34](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=514s)** So cost and latency optimization, the number of steps optimization, and then moving to the, what you often are going to need, which is the tracing and debugging, so being able to actually see where did the agent go wrong.

**[08:49](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=529s)** Error management here refers to, to dealing with the, with the errors of the tool usage, so not the actual, like, semantic errors that, that the agent is doing in the course of its, uh, inference and thinking processes.

**[09:04](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=544s)** Uh, very important distinction to keep in mind is the offline versus online testing. So what are the things that, uh, that you can actually, uh, try out a- and evaluate during development, and what are the things that you can do and must do or should do, uh, during the actual online activities of the agent?

**[09:24](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=564s)** And these are actually going to become like, uh, two very distinct di- dimensions that could be also included on the map, but, uh, but that would make the map, map more complicated, so that's why I'm just mentioning them here now separately.

**[09:40](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=580s)** And then we have various special cases that I don't have time to cover. Some of these, uh, are, uh, more refined and more advanced than others, and, and some of these things are sort of, uh, more research-y, and there's a lot of papers on each of these topics.

**[09:55](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=595s)** And, uh, uh, depending on what you're doing, some tool-specific metrics might actually be useful to add to the mix, even, uh, uh, and they might even be rather simple to implement because the tools are often something as easy, a- as straightforward as, like, API calls and, uh, and such things that can actually be just measured separately, uh,

**[10:19](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=619s)** uh, using more traditional software testing methodologies. Uh, one important part to mention here is that a lot of these measurements are going to be implemented with LLM-as-judge techniques.

**[10:33](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=633s)** And now the caveat, uh, behind this is that, that quite often when people start implementing these evaluation methodologies, they are looking at this kind of a single-tier approach. Single tier here means that you're focusing on optimizing this operative LLM flow, meaning that you're optimizing your agent, which makes sense.

**[10:54](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=654s)** But if you only are concerned of, uh, with getting some scores on what the agent is doing, then you're sort of forgetting that what about all the cost, latencies, uncertainty related to the judge itself, the judge that is on the background.

**[11:09](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=669s)** So you should be actually, uh, taking into account as early as possible that you are going to need to also optimize the judge itself, and this is what, uh, what we could call double-tier.

**[11:22](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=682s)** So you need to optimize both the operative LLM flow that powers your agent and then this judgment flow that actually powers your evaluations. And, uh, this is a rather complex situation in general, and we are calling this EvalOps because, uh, this seems like a, like a separate kind of thing that involves, uh, evaluations that themselves are so

**[11:46](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=706s)** complicated, uh, so expensive and slow that they sort of earn their own, uh, category of, uh, of activities. And this is, uh, something that, uh, that, uh, we have written about, and, uh, and you can also find more about this on the source materials.

**[12:04](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=724s)** Uh, the general, general gist of it is that, that, uh, EvalOps is, uh, kind of a special case of LLMOps and, and actually operates on different kinds of entities that the, that the LLMOps, uh, uh, in general.

**[12:20](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=740s)** And, uh, and then it also requires different ways of thinking, different kind of software implementations, and also, uh, essentially a different kind of resourcing to, to get those evaluations right.

**[12:33](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=753s)** So thank you very much. This was only a brief glimpse on the, on the general landscape. I hope the map is helpful to you. And, uh, please take a look at the source materials, which will give you more depth to each of these, uh, these topics.

**[12:48](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=768s)** And, uh, happy to discuss any of these things, and let me, uh, know if I'm forgetting something crucial. And, uh, this, uh, presentation will of course be obsolete by the time, uh, it, it goes out.

**[13:01](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=781s)** So, uh, probably when, when you're watching this, there's already some major developments have happened. But that's, uh, that's how it is on this general life of, uh, of, uh, AI engineers.

**[13:13](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=793s)** Uh, so let's go out there and make our agents measurable, controllable, and let's make sure they are actually doing our bidding and, uh, not, not rebelling against our, uh, ultimate intentions.

**[13:27](https://www.youtube.com/watch?v=y2Drx0SDZLo&t=807s)** Thank you very much.
