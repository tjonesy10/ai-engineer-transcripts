---
title: "Prompt Engineering Tactics: Dan Cleary"
video_id: "7AYUCAuFYeA"
url: "https://www.youtube.com/watch?v=7AYUCAuFYeA"
upload_date: "2025-02-05"
date_precision: "exact"
duration: "5:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 889
---

# Prompt Engineering Tactics: Dan Cleary

[Watch on YouTube](https://www.youtube.com/watch?v=7AYUCAuFYeA) · uploaded 2025-02-05 · 5:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/7AYUCAuFYeA-prompt-engineering-tactics))

## Transcript

**[00:00](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=0s)** [upbeat music] Hey, how's it going?

**[00:15](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=15s)** I'm Dan. I'm co-founder of PromptHub, a prompt management tool designed for teams to make it easy to test, collaborate, and deploy prompts. Today, I want to talk to you a little bit about prompt engineering, going over three easy to implement tactics to get better and more accurate responses from LLMs.

**[00:33](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=33s)** But first, why prompt engineering? Can't I just say what I want to the model and I get something pretty good back? And while for the most case that's true, additional techniques can go a long ways in terms of making sure that your responses are always better.

**[00:48](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=48s)** The non-deterministic nature of these models makes it really hard to predict, and I've seen that having little changes in a prompt can have outsize effect on the outputs. And this is especially important for anyone who's integrating AI into their product, because one bad user experience or one time the model decides to go off the rails can result

**[01:08](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=68s)** in disaster for your brand or your product, resulting in a loss of trust.

**[01:15](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=75s)** Additionally, users, now that we all have access to ChatGPT and can really easily access these models, we have very high expectations of when we're using AI features inside of products.

**[01:25](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=85s)** We expect outputs to be crisp, exactly what we wanted. We should expect to see -- never see hallucinations, and in general, it should be fast and accurate.

**[01:36](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=96s)** And so I want to go over three easy to implement tactics to get better and safer responses. And like I said, these can be used in your everyday when you're just using ChatGPT or if you're integrating AI into your product, these will help go a long way to making sure that your outputs are better and that users

**[01:51](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=111s)** are happier. The first are called multi-persona prompting. This comes out of a research study from the University of Illinois. Essentially, what this method does is it calls on various agents to work on a specific task when you prompt it, and those agents are designed for that specific task.

**[02:11](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=131s)** So, for example, if I was to prompt a model to help me write a book, multi-persona prompting would lead the model to get a publicist, an author, um, maybe the intended target audience of my book, and they would work hand in hand in kind of a brainstorm mechanism with the AI leading this brainstorm.

**[02:32](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=152s)** They'd go back and forth, throwing ideas off the wall, collaborating till they came to a final answer. And this prompting method's really cool is 'cause you get to see the whole collaboration process, and so it's very helpful in cases where you have complex task at hand or it requires additional logic.

**[02:48](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=168s)** I personally like using it for generative tasks.

**[02:53](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=173s)** Next up is the according to method. What this does is it grounds prompts to a specific source. So instead of just asking, you know, "In what part of the digestive tube do you expect, uh, starch to be digested?"

**[03:06](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=186s)** You can say that and then just add to the end, "According to Wikipedia." So adding according to specified source will increase the chance that the model goes to that specific source to retrieve the information, and this can help reduce hallucinations by up to twenty percent.

**[03:21](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=201s)** So this is really good if you have a fine-tuned model or a general model that you know that you're reaching to a very s- uh, consistent data source for your answers.

**[03:31](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=211s)** This is out of Johns Hopkins University. Um, it was published very recently.

**[03:37](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=217s)** And last up, and arguably my favorite, is called EmotionPrompt. This was done by Microsoft and a few other universities, and what it basically looked at was how LLMs would react to emotional stimuli at the end of prompts.

**[03:52](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=232s)** So, for example, if your boss tells you that this project is really important for your career or for its -- for a big client, you're probably gonna take it much more seriously.

**[04:00](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=240s)** And this prompting method tries to tie into that, uh, cognitive behavior of humans. And it's really simple. All you have to do is add one of these emotional stimuli to the end of your normal prompt, and I'm sure you'll actually get better outputs.

**[04:12](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=252s)** I've seen it done time and time again, from everything from cover letters to generating change logs. The outputs just seem to get better and more accurate, and the experiments show that this can lead to anywhere from an eight percent increase to a hundred fifteen percent increase, depending on the task at hand.

**[04:33](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=273s)** And so those are three really quick, easy-hit methods that you can use in ChatGPT or in the, um, AI features in your product. We have all these available as templates, um, in PromptHub.

**[04:44](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=284s)** You can just go there and copy them. Um, it's prompthub.us. Um, you can use them there, run them through our playground, share them with your team, or you can have them via the links.

**[04:55](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=295s)** And so thanks for taking the time to watch this. I hope that you've walked away with a couple new methods that you can try out in your everyday. If you have any questions, feel free to reach out, and I'd be happy to chat about this stuff.

**[05:04](https://www.youtube.com/watch?v=7AYUCAuFYeA&t=304s)** Thanks. [upbeat music]
