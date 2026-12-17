---
title: "BotDojo Launch: Enhancing AI Assistants with Evaluations and Synthetic Data"
video_id: "PNjMwdCo_YM"
url: "https://www.youtube.com/watch?v=PNjMwdCo_YM"
upload_date: "2025-02-05"
date_precision: "exact"
duration: "5:47"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 914
---

# BotDojo Launch: Enhancing AI Assistants with Evaluations and Synthetic Data

[Watch on YouTube](https://www.youtube.com/watch?v=PNjMwdCo_YM) · uploaded 2025-02-05 · 5:47 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/PNjMwdCo_YM-botdojo-launch-enhancing-ai-assistants-evaluations))

## Transcript

**[00:00](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=0s)** [on-hold music] So hello, my name is Paul Henry.

**[00:15](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=15s)** I'm the founder of BotDojo, and as a previous CTO, I was working with teams deploying LLMs applications for hundreds of thousands of customers. And like many of you guys know, it's super easy to hook up a vector database, um, with an LLM over the weekend, but really hard to get it pr-production ready.

**[00:33](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=33s)** And so that's what we do. We are an AI enablement company, and we let companies deploy AI to prod.

**[00:41](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=41s)** Live demo time. All right, so today I'm going to show you a, a demo of our product. We're going to take, uh, synthetic data that we're gonna generate, and we're gonna combine it with e-evaluations to see how we can improve the performance of a chatbot.

**[00:56](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=56s)** Or at least that's what I hope happens. All right. So I'm gonna open up our template of our, uh, a chatbot, and we have customers live that are using this template.

**[01:07](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=67s)** It's kind of battle tested. Um, and so let's test it out.

**[01:14](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=74s)** How do I create a vector index in BotDojo?

**[01:23](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=83s)** Okay. And as you can see, all the little nodes are lighting up as they execute. Um, we're taking the question, we're looking at the chat history, we're going to the ve-vector database to retrieve the information, and then we're answering it with a AI model.

**[01:36](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=96s)** So if I pull this up, you can kind of see in our low-code, uh, editor, this is the prompt that we're sending to the LLM. We're getting the results out here.

**[01:45](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=105s)** And we also support, uh, JA- JSON Schema. So if the model, uh, supports JSON output like, um, Groq, um, Claude and all that stuff, then we just conform to that.

**[01:57](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=117s)** Um, one key thing is you can pull a trace of each node and see exactly what we sent to the LLM, what came from the retriever, the exact, you know, data, which has been super useful for debugging apps.

**[02:11](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=131s)** All right. And cool, we have an image. It's got citations. We should ship it.

**[02:17](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=137s)** That was supposed to be a joke, but all right. Um, [laughs]

**[02:21](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=141s)** so this is where evaluations come in. So I'm going to demonstrate, um, the evaluations that I previously ran. So we have a, a feature in BotDojo, uh, called Batches, which allow you to run a whole bunch of questions through your chatbot or your AI flow and, um, run evaluations to kind of see how things are doing.

**[02:40](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=160s)** So if you can see this, we have a few, uh, five evaluations that we ran. There's a little bit of red. Um, that's because, uh, we don't have enough information from our vector database.

**[02:49](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=169s)** Um, it also checks for things like hallucinations. So let's try to fix that. And so I'm going to clone this batch. I'm gonna rename it with generated data. I'm gonna increase the throughput a little bit because of time.

**[03:06](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=186s)** And, um, I had... I don't have enough time to generate all the data for this demo, so, um, the previous run was filtering out the generated data, and so I'm gonna remove the filter that we're passing into the, uh, flow so it, it takes in the generated data.

**[03:21](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=201s)** You can also change the model and all that kind of stuff to see how it performs.

**[03:26](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=206s)** All right. So while that guy is running, I'm going to open up another flow. And so this is the actual flow that we, uh, generated that, uh, synthetic data.

**[03:37](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=217s)** And so let me, uh, let me run this one real quick.

**[03:43](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=223s)** And so this particular flow takes in multiple inputs, and so I'm gonna paste in, uh, some JSON from a previous run.

**[03:52](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=232s)** And what this is gonna do is, is kind of a trick that's been working well for customers, is where you take, um, you extract questions and answers from support tickets, so these are live agents talking with customers, and you use this as a test data to send it through your chatbot.

**[04:07](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=247s)** And, um, we take relevant information from the existing index, and we have it write a document. Um, and so it, it uses the same writing style and it, um, you know...

**[04:18](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=258s)** And then we do a inline cite ta- uh, evaluation to where we check to see if the document has enough information to answer the question. And then we also have a code node here where, you know, a lot of times when you're using these low-code editors, there's like situations where you have forty thousand different, um, boxes.

**[04:34](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=274s)** And so when you have to do write code, we support, um, TypeScript and, um, and soon, uh, Python. But you can see that, hey, we're getting the information and we're writing to the vector index.

**[04:45](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=285s)** All right. Running out of time. Okay. Let me go back to the support chatbot. Yeah, moment of truth. So I'm gonna compare, um, the, the batch that we ran before with the new stuff in twenty seconds.

**[05:01](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=301s)** Oh, sh- [laughs] You do it, you do it fifteen times, and it doesn't work.

**[05:10](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=310s)** Ten, nine... We're also hiring, so if you're an AI engineer- [laughs] [laughs]

**[05:14](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=314s)** Help, help us fix this. All right, there it goes. Okay. Phew. All right. One second left. It's all green, so it improved the, uh, you know, [laughs] measurably improved something.

**[05:23](https://www.youtube.com/watch?v=PNjMwdCo_YM&t=323s)** So, uh, thank you. Um, BotDojo.com. Check us out. Thanks. [upbeat music]
