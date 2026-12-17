---
title: "Evaluating Domain Specific LLMs for Real World Finance — Waseem Alshikh, Writer"
video_id: "pPvoLjYj_mY"
url: "https://www.youtube.com/watch?v=pPvoLjYj_mY"
upload_date: "2025-04-22"
date_precision: "exact"
duration: "12:01"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1673
---

# Evaluating Domain Specific LLMs for Real World Finance — Waseem Alshikh, Writer

[Watch on YouTube](https://www.youtube.com/watch?v=pPvoLjYj_mY) · uploaded 2025-04-22 · 12:01 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/pPvoLjYj_mY-building-trust-in-enterprise-ai-evaluating-domain))

## Transcript

**[00:00](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=0s)** [on-hold music] Hello, everyone.

**[00:18](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=18s)** My name is Waseem. I'm one of the co-founder and CTO at Writer.

**[00:23](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=23s)** Today, I'm going to just tell you a quick story about actually why we're building at Writer, what we're doing. But before we dive in, I would love just to give you a quick, uh, history of Writer.

**[00:34](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=34s)** So Writer's, we started the company in twenty twenty. We love to say the story of Writer is a story of the transformer. We started building those decoder encoder model in the early days, and we start-- we keep building those model, and we built a lot of them.

**[00:49](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=49s)** Today, we have a family of models, I believe around sixteen we published. We have another twenty coming in the way, and we keep building those models. And you're going to see from this list, those models come in, in two categories.

**[01:04](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=64s)** General model like Palmyra X, Palmyra three, four. We have a Palmyra five's coming soon. And we have a lot of what's called domain-specific model. Creative, financial services, Palmyra Medical.

**[01:19](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=79s)** Now, early twenty twenty-four, basically last year almost, we start seeing this trend with all the LLM basically get very high accuracy in general with any benchmark. We see the accuracy moving and just growing, and I believe everyone noticing this accuracy.

**[01:39](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=99s)** Today, average accuracy for a good general models between eighty, maybe close to ninety.

**[01:48](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=108s)** So that basically make a-- bring a question inside the company saying, "Is it worth it for us to start building and keep building domain-specific models?" If the accuracy today with general model achieving around ninety percent

**[02:05](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=125s)** and we have domain-specific model, should we just keep building general models, fine-tune it, maybe go direction with what you call reasoning or thinking models, and that will be more than enough actually.

**[02:17](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=137s)** Then we don't need those financial or what's called domain-specific model. Now, to answer these questions, we need data.

**[02:27](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=147s)** So whatever we're going to present next actually could be applicable to financial services domain-specific model... Sorry, to medical-specific model, customer support domain-specific model, and all different domain-specific model. Today, I'm going to talk specifically about the financial spec-- uh, what you call it, the financial benchmark for domain-specific model.

**[02:48](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=168s)** Uh, we have something similar for medical, but we believe we are-- but we start seeing similar result. Now, let me dive in.

**[02:59](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=179s)** Just to remind you, we're trying to answer these questions. General model, domain-specific model, should we keep build them? Where are we actually going from here? We start actually saying, "Great, we don't know the answer.

**[03:11](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=191s)** Let's actually do the evaluation. Let's create the data." And we create something called FailSafe. The idea behind it, let's create real-world scenario to evaluate those model, and let's see actually if those new model can really give you the accuracy that we promise or the accuracy that we see today from the benchmarking on domain-specific.

**[03:35](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=215s)** We created two type of categories in this evaluation. Something called query failure. In query failure, basically, we introduce three type of subcategories. Something called misspelling queries. You know, when you go ask the LLM questions, but you do some spelling error, segment error, you do some comma, common typo issues.

**[03:59](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=239s)** We introduce that to the eval set. We introduce something in, in, like in, in comp-- what called incomplete queries.

**[04:07](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=247s)** You're missing some keyword, some stuff not clear. We introduce what's called out-of-domain queries. If you are not expert in the field, or you decide to copy-paste some general answer, try to answer about something very specific.

**[04:22](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=262s)** And also introduce the second category is what we call the context failure. In the context failure, basically, and this gets very interesting, we introduce three subcategories. What's called basically missing context.

**[04:35](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=275s)** We basically ask the LLM question about context not exist in the q-- the request itself in the prompt. We introduce what's called OCR error. Today, when we do any kind of OCR or convert physical doc-document to text, we introduce a lot of errors like, you know, character i-issues, distance between them, the

**[05:00](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=300s)** word between when you do the OCR could be merged together. So introduce that type of errors. And also we did what's called an irrelevant con-context. Let's say you wanna ask question about specific document, and you end up basically uploading completely wrong document.

**[05:16](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=316s)** Does the LLM going to still answer? Is the LLM just actually figure out you have a completely irrelevant context? Now, when you put all this data together in domain spe-- in financial specific, financial service specific, you need some kind of diversity.

**[05:32](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=332s)** This is a quick screenshot, just tell you what amount of data, how much token. Something worth mentioning, the white paper, the data, the evaluation set, the leaderboard all actually open source today available in GitHub and Hugging Face.

**[05:47](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=347s)** So anyone, please check it out. And we introduce very simple, what you call it, evaluation ma-- key metrics. Basically, we need to look to two things. Either model give the correct answer

**[06:00](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=360s)** Can the model actually give good follow to the grounding or context grounding or basically what we call it here the context? This is quick or high-level way of how we do the calculation.

**[06:15](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=375s)** So to evaluate, we selected a group of models. Today we can see a lot of chat model and also thinking models. This is basically the two lists we have here.

**[06:28](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=388s)** I'm sure you're familiar with this list. And then we run the evaluation and we start seeing very interesting result. I'm going to dive in directly to the result. And basically we start getting something fancy.

**[06:43](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=403s)** With all this color, let me switch to the mo- what basically see.

**[06:49](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=409s)** What started getting very interesting, we're seeing really good behavior in all thinking models. Actually, they don't refuse to answer. This sound good most of the time. But in reality, when you give something those LLMs wrong context, when you give them wrong data, when you have a completely different grounding, those model actually fail, fail to follow this part

**[07:14](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=434s)** and they still give you an answer. And that basically get you way higher hallucination.

**[07:21](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=441s)** If you start focusing on the answer itself, can the model give me answer or not, you can see basically almost every model from the domain-specific to general model, they give you some kind of answer, all of them close to each other.

**[07:34](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=454s)** Actually reasoning or thinking model, they get you even higher score a little bit from there. But we get to the grounding and context grounding, this is when stuff get more interesting.

**[07:47](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=467s)** You can see specifically in task like text generation or question answering, it's just not performing well. Now all this chart look great. What I prefer is the numbers.

**[08:00](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=480s)** This is the same data we used to generate the chart. We can go through this really quick. And if you look at this number here, especially for example like the o1 or o3 or Palmyra Fin, you can start noticing the stuff those model doing amazingly.

**[08:15](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=495s)** And basically when you ask was it misspelled, when you got stuff incomplete out of, uh, domain, the numbers look amazing. The model can take a query with misspelling, wrong grammars or even out of domain and still can give you the answer.

**[08:31](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=511s)** But when you start going to grounding, this is when the stuff get very interesting. I'm going to hold this slide for a second here. If you-- do you notice something different?

**[08:45](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=525s)** Smaller is better.

**[08:47](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=527s)** Yep. And also those bigger more thinking give you the worst result. You're getting almost seventy-- fi-fifty percent to sixty percent, uh, worse in the grounding. Meaning the model is just not following.

**[09:03](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=543s)** You're attaching context, you ask the questions and the answers exist outside the context completely. Same thing coming to stuff around irrelevant context. So you can look at the data and see smaller model actually performing better than all this model overthinking at that side.

**[09:22](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=562s)** And this is basically will get us about is this thinking or just a chain of thought? You know, this could be a lot of argument. At least from the data we have in domain-specific task, those model not thinking at that stage.

**[09:39](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=579s)** Meaning hallucination is really high causing a lot of, a lot of issues especially in this fina- if, uh, in this resi- uh, benchmark we run here in fina- uh, financial use cases.

**[09:52](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=592s)** Also we can see there is a huge gap between what you call robustness and the hallucination and getting the answer correct. So definitely we still have a lot work to do to build those model and better performance.

**[10:08](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=608s)** But also that get me to, you know, to the main idea. If you go back real quick here, even with the best model between all the slide, we're still not getting between robustness and context grounding more than eighty-one percent.

**[10:24](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=624s)** Sounds a great number. If you think in reality, you're saying every hundred requests, twenty of them is just completely wrong. So that basically what we start seeing believe at least today with the technology we have, with the current model we have, until we have something completely different, we're seeing you need full stack.

**[10:47](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=647s)** You need the RAG system, you need the,

**[10:50](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=650s)** uh, grounding, you need everything from guardrails and the build around the system itself to actually have something reliable utilized today. In the same time,

**[11:03](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=663s)** I would love to go back and answer the first questions. And our first question here,

**[11:10](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=670s)** do you still need to build the models? At least today from the data we have from running those benchmark, the answer simply yes. We still need to build and continue domain-specific model at least with the today implementation.

**[11:24](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=684s)** Even accuracy is keep growing but the grounding, the context, following all the context correctly, it's still way, way, way behind from everything we see today in the market. [outro music]

**[11:38](https://www.youtube.com/watch?v=pPvoLjYj_mY&t=698s)** Thank you so much guys. [applause] [outro music]
