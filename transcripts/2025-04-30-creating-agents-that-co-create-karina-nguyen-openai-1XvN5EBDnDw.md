---
title: "Creating Agents that Co-Create — Karina Nguyen, OpenAI"
video_id: "1XvN5EBDnDw"
url: "https://www.youtube.com/watch?v=1XvN5EBDnDw"
upload_date: "2025-04-30"
date_precision: "exact"
duration: "24:22"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3381
---

# Creating Agents that Co-Create — Karina Nguyen, OpenAI

[Watch on YouTube](https://www.youtube.com/watch?v=1XvN5EBDnDw) · uploaded 2025-04-30 · 24:22 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1XvN5EBDnDw-creating-agents-that-co-create))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=0s)** [on-hold electronic music] Hey, everyone.

**[00:18](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=18s)** My name's Karina, and I'm an AI researcher at OpenAI. Before that, I worked at Anthropic for about two years, uh, working on Claude. So today, I would love to chat more about what kind of scaling paradigms that has happened in the past two to four years in AI research and how those paradigms

**[00:43](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=43s)** unlocked new frontier product research. I'm also gonna share some of the vignettes from some of the lessons learned by developing Claude and ChatGPT products, some design challenges and lessons, um, and how do I think about the future of agents as they become from collaborators to co-innovators,

**[01:08](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=68s)** um, in the future. I would also love to invite you to engage, um, in the conversation, so I'd be more than happy to answer some of the questions at the end.

**[01:20](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=80s)** Cool. So not sure if probably the majority of you know this, but I think there are two scaling paradigms that has happened in AI research over the past few years.

**[01:33](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=93s)** The first paradigm is the next-token prediction, and you might have heard this as called pre-training. And what's really amazing about the next-token prediction is that it's a world-building machine.

**[01:50](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=110s)** The model learns to understand the world by predicting the next word. And I think fundamentally, if you think about it, this is happening because certain sequence is caused by initial action and this is irreversible.

**[02:08](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=128s)** And so the model learns some of the phys-physics of the world to understand. And the token can be anything, right? The tokens that we pre-trained are strings, words, pixels.

**[02:19](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=139s)** It could be anything. And so to predict what will happen next, the model needs to understand how the world works, and this is why pre-training works. And so you can imagine the next-token prediction is the massive multi-task learning.

**[02:39](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=159s)** And what's amazing about this is that during pre-training, some tasks are really easy to learn, such as translation, right? Like the word boarding in French is...

**[02:53](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=173s)** The model also learns a lot about the world. The capital of France is Paris. And because some of the information is much more present on the Internet and in some of the knowledge artifacts, the model has much easier time to learn this.

**[03:10](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=190s)** But we... Actually, the reason why compute is so important and scaling compute in the pre-training stage is so, so important is because there is a new class. There is a class of tasks that is, uh, really, really hard to learn.

**[03:25](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=205s)** And for example, the model learns a lot about the physics. It learns so much about the problem-solving, generation, and the logical expressions. It learns some of the spatial reasoning, although it's not perfect.

**[03:40](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=220s)** Um, but we are getting to the complexity of the tasks, such as math. When the model has to compute this number during the next-token prediction is actually really hard.

**[03:53](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=233s)** So that's why you need chain of thought or might spend more compute on the chain of thought to help the model to reason through more computational such tasks. Another class of tasks that I was thinking a lot about is creative writing.

**[04:11](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=251s)** It's actually really, really hard. And the reason why it's so hard for the model is because, you know, you can predict very nicely the style of the writing, but a lot of the creative writing is actually world-building and storytelling and the plot, and it's much, much easier for the model to make a mistake for the next to-token

**[04:30](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=270s)** prediction in such a way where it will completely deteriorate the plot coherence, which is really important for the stories. And this is an open-ended, like, research problem, um, creative writing in itself.

**[04:44](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=284s)** And the reason why it's because it's really, really hard to measure what is a good creative writing, what is not a creative writing. And obviously we would love for the models to invent new forms of writing and be extremely creative in their generations.

**[05:00](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=300s)** But this is actually one of the hardest AI research problems today is, um, how do we make mo-models to, like, write novels and have coherent

**[05:13](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=313s)** stories over the long course of the period of time?

**[05:18](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=318s)** So I think the era of twenty-twenty to twenty-twenty-one, that was an era of pre-scaling, pre-training a lot, both at, at Anthropic and at, at OpenAI. And actually the first...

**[05:34](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=334s)** At that time, one of the first products was GitHub Copilot, and I thought it was completely interesting product, the autocomplete, because it's so... In pre-training, the model has learned so much about the code and the next-token prediction for the code by the billions code tokens using from GitHub, open source projects, et cetera.

**[05:57](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=357s)** And what has happened for the autocomplete tab, tab, tab in the Cursor or GitHub Copilot is that-

**[06:05](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=365s)** The researchers post-trained via RLHF, reinforcement learning from human feedback, and then reinforcement learning from AI feedback to make it extremely a little bit more useful to use. And this is where the era of post-training has gone off.

**[06:21](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=381s)** So in post-training, we teach the model how to complete function bodies, understanding docstrings, how to complete, generating multi-line completions, predicting the next diffs, apply the next diffs. And I think we are still in that era where there is so much more to be explored in the post-training stage of RLHF, RLAIF to push the capabilities of

**[06:46](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=406s)** models to reason through complex code ba- code bases.

**[06:52](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=412s)** The next paradigm in AI research, which has happened last year, um, and it was published by OpenAI with a new model, o1, is scaling reinforcement learning on chain of thought.

**[07:07](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=427s)** And this is why we call them... It's highly complex reasoning. And you can imagine you, you spend a lot more test-time compute

**[07:19](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=439s)** on training in r- to scale reinforcement learning. And the reason why it works is because the model learns how to think during the training and learn from the feedback by having really good signals in RL.

**[07:35](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=455s)** So on the left, you can see the output of normal GPT-4o or GPT-4, and on the right, you can see the entire chain of thought that has been... that the model has thought about to solve the complex problems.

**[07:52](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=472s)** And as we think about harder and harder tasks, if you want the model to go from, you know, translation towards solving medical problems, you actually need t-to spend... You actually need the model to, like, spend a lot of time just thinking through the problem and completely creating more complex environments with tools and other, other tools

**[08:17](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=497s)** and more complex environments to think through and verify its outputs during the chain of thought. So as you can see, the chain of thought itself is very interesting, and the model is, has certain words that it does.

**[08:33](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=513s)** Um, but, um, there is a lot of science to be done in terms of, you know, faithfulness in the chain of thought. How do you measure the faithfulness? What happens if the model goes into, like, wrong direction?

**[08:48](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=528s)** Can it backtrack itself? I think there is a lot of science around that, and we are only at the beginning of it.

**[08:55](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=535s)** One of the first projects that I've done at OpenAI is actually how do we...

**[09:03](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=543s)** W- Uh, the interaction paradigm is very different now. So the interaction paradigm is the models thinks a lot to solve the problem if the problem is hard. So but how do we create this interaction, new interaction paradigm with humans such that it'll be much easier so that humans don't have to wait for fifteen seconds or thirty minutes

**[09:25](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=565s)** for a model to come back? And one of the things that we did, um, as a simple approach is to have, like, a streaming model thoughts to a user, and that way we had to communicate what exactly the summaries of the thoughts for the model and communicate very wisely to human.

**[09:44](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=584s)** But I think it's still one of the design challenges. Like, as the model's capabilities and interaction paradigms change, you have, like, new design challenges that you need to solve, um, for these types of models.

**[09:58](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=598s)** So and I guess, like, this year at OpenAI is the year of agents, and the way we think about it is highly complex reasoners, such as models trained on RL and chain of thought using real-world tools such as browsing, search, computer use, uh, over a long horizon period of time, over a long context.

**[10:25](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=625s)** But what's the next stage? In my view, the next stage level is co-innovators. And the way I'm thinking about is it's agents that is built upon all the things that we've done with reasoning and tool use and long context, plus creativity.

**[10:43](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=643s)** And creativity is enabled only through human-AI collaboration. And I think this is where I'm really, really excited about in the future, is to

**[10:53](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=653s)** create new affordances for humans to collaborate better with AI such that we both can co-create the future that we want.

**[11:03](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=663s)** And so those two scaling paradigms in AI research has unlocked us new kind of product research. And, you know, you can imagine product research being, oh, we have API from the model, and now we have to integrate in the products.

**[11:20](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=680s)** But it's actually what's happening on the ground is we have, like, a very... now we have, like, a very nice rapid iteration cycle of the product development. And the reason why is because we can use those highly reasoning models to distill back to smaller models or the models that we can iterate very, very fast.

**[11:42](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=702s)** And we can use those highly complex reasoning models to synthetically generate new data such that we can create new post-training, new datasets, new reinforcement learning environments. So, okay, um,

**[11:56](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=716s)** so one of the things that we can do is creating new, completely new class of tasks. And, um, you know, if the task is Um, how do we create a multiplayer collaboration, uh, with a human and AI?

**[12:12](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=732s)** You might want to simulate different users. Uh, and how do you do that? You might wanna, like, synthetically generate datasets of different users, conditioned on the different users, and post-train on that.

**[12:26](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=746s)** So it actually highly depends on, like, what kind of product experiences that you want to create, and extrapolate that to a new class of tasks that you want to post-train the models.

**[12:37](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=757s)** Um, I think we are moving towards more complex reinforcement learning environments, uh, which means we can allow models to use search or browsing or much more collaborative tools like Canvas during RL, such that they can learn how to be-- how to become better ca- at collaborating.

**[12:58](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=778s)** Um, we can leverage things like in-context learning. I think models are extremely, extremely good. So you can essentially create something, a new tool, and then the model will learn just via a few-shot examples.

**[13:11](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=791s)** And this is extremely rapid iteration cycle for any developer.

**[13:16](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=796s)** As I mentioned before, synthetic data via distillation is another thing. I think we can also invent new model behavior and interactions to utilize user feedback. So now we're gonna go through some of the vignettes that, um,

**[13:32](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=812s)** that has happened, um, from Anthropic to OpenAI. Um, I think the first concept that I've learned, um, is how do we bring unfamiliar capability into a familiar form factor?

**[13:44](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=824s)** And the reason why 100K context, uh, was successful is because we found, you know, file uploads is extremely familiar form factor. Everybody is working on documents. But you can imagine we could have deployed 100K context via infinite chats, such that it's, like, one huge long chat that you can interact with.

**[14:05](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=845s)** But I think finding the simplest form factor sometimes for unfamiliar capability, uh, is one of the design challenges in this new era. The next project that I worked, uh, well, the second project I was, r- I worked on at OpenAI is called ChatGPT Tasks.

**[14:24](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=864s)** Um, and actually, I did not realize about this until it was shipped. Um, you know, reminders and tasks, scheduled tasks, is actually, is a very familiar thing that people do almost every day.

**[14:38](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=878s)** But what's amazing about this product is that you can scale this with new kind of capabilities of the models. So ChatGPT Tasks is not just scheduled reminders and to-do lists.

**[14:50](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=890s)** It's actually you can create... You can ask the model to continue the story every day for you. Uh, or you can ask the model to search

**[15:01](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=901s)** everything that you are interested in every day or every other, every other day. So in a way, you can also, like, help yourself to, like, learn new language by having, like, extremely multimodal and interactive visualizations that ChatGPT can create.

**[15:17](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=917s)** And so I, I think this concept of your product feature should enable modular compositions that will scale very nicely in the future as the models will develop much higher capabilities, um, is one of the, is, is something that I've learned by doing ChatGPT Tasks.

**[15:36](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=936s)** Um, I think another design challenge that we have here is how do we bridge together real-time interaction with models to asynchronous task completion, and where we can ask the model to go off for, like, ten hours to research or write code and then come back with a solution.

**[15:57](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=957s)** And the bottleneck here is trust. And I believe that giving trust can be solved by giving humans new collaborative affordances to verify, edit model outputs and having them to give models real-time feedback so that the model can self-improve.

**[16:18](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=978s)** And, you know, one of the first products, uh, from Anthropic was actually Claude+Slack, and it was the first attempt to have a virtual teammate in your organization. And it was an amazing concept because Slack had all the affordances with tools and image uploads and multiplayer collaboration that you can create.

**[16:39](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=999s)** And there is something in there that is still... I think there is still a lot of things that we can do here and take the lessons from Claude+Slack to the next generational products.

**[16:51](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1011s)** Um, again, the task was also, like, very much inspired by Claude+Slack prototypes when Claude could just summarize channels, Slack channels across the organization every Friday and have the summaries for everybody.

**[17:09](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1029s)** My first project at OpenAI was Canvas, and

**[17:15](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1035s)** I thought that human-AI collaborative affordances could scale and create new creative capabilities. And what I really loved about the Canvas and the way we operate in Canvas as a team is that it was extremely flexible interface that we could come up with, a-and here, here are some of the vignettes that we had.

**[17:38](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1058s)** So the Canvas itself can become like co-creator and co-editor, and you can have, like, a very, very fine-grained editing, uh, interaction. The model can also do search in order to generate the report, and then you can also ask a question back, "Hi, h-verify this output."

**[17:54](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1074s)** And you can imagine this interface scales to multiplayer when other people can join your document or even multi-agents. If, uh, I can create a model critic or an editor, they can use You have like a multi-agentic and multiplayer collaboration at the same time.

**[18:11](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1091s)** And so this is like a new design challenge that we need to navigate. How do we do that?

**[18:16](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1096s)** I'm also excited for personalized tutors. I think the models can-- are becoming extremely multimodal, extremely flexible, that you can learn new things in a new way, the way you like.

**[18:29](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1109s)** If I'm a visual learner and you're a more auditory learner, the model can adapt to your personalization. [instrumental music] Sorry. Um, one thing that, uh, I did [chuckles] yesterday is that, um, uh, I was on the plane, and actually I used Canvas to create me a game.

**[18:49](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1129s)** And so I really like this generative entertainment on the fly.

**[18:55](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1135s)** Anyone can create their own tools and web apps now, and I'm not sure what the future will be look like, but I think it will be extremely amazing if a non...

**[19:07](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1147s)** a person who never had to touch code ever before in their life, for the first time can create the tool that they really wanted and deploy that, um, for themselves or to start a business from scratch.

**[19:20](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1160s)** And I think there's something around pair programming and code creators that we can use in order to create the future that we want. And so Canvas has also become more of a pair programmer.

**[19:36](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1176s)** So the reason why Canvas is so flexible is because it was adap-- it was trained both to become collaborative for writing and coding.

**[19:46](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1186s)** Because it has tools, such as search, and can search for API documentation, it can become a data scientist too. And especially if you upload the entire CSV docs, um, it can generate a, a real-time, um, analysis.

**[20:08](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1208s)** And finally, what I'm really, really excited and what everybody is excited in AI is how do we actually help models to become better at research, um, and creating new knowledge.

**[20:22](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1222s)** And here you can see that the model, that the model and the human can co-create a document or co-create a new artifact that has never been h- happened before.

**[20:35](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1235s)** So here's a demo of the paper that, uh, I've co-published, and then, um, I'm asking the model to kind of reproduce it. And you can imagine this is like one of the, maybe one of the most common tasks in research is to reproduce or you can imagine reproduce like open source GitHub repo.

**[20:55](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1255s)** And you, you have like this very nice interactive

**[21:00](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1260s)** paradigm where because the model can also leverage its own internal knowledge, uh, you and a, you and a AI can work together to come up with new research hypotheses and verify certain like research, um, directions together.

**[21:20](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1280s)** And you can also handle, uh, delegate the tasks to an AI assistant to do that.

**[21:28](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1288s)** Finally, what I'm really excited about the future is that there will be this layer of invisible software creation for all. Um, and especially what I'm really excited is like f- from the mobile itself, people can just create their own software tools.

**[21:45](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1305s)** I think the way you interact with AI fundamentally changes in the way that the way you access the internet will also change. My prediction is that you will click less and less on the internet cl- links, and the way you will access the internet will be via models lens, which will be much cleaner and in a much

**[22:06](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1326s)** more personalized way. And, uh, you can imagine have like very personalized multimodal outputs. Let's say if I say, "I want to learn more about the solar system," instead of it giving me a text output, it should give you a three.js interactive visualization of the solar system, and you can have like highly richly interactive features to learn more.

**[22:30](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1350s)** And I think there is-- there'll be this like kind of cool future, like generative entertainment on the fly

**[22:36](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1356s)** for the people to learn and share new games with other people. I think the way I'm thinking about it is the kind of interface to AGI is, is blank canvas that kind of self morphs into your intent.

**[22:51](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1371s)** So for example, you come to the work today and your intention is to just write code. Then the canvas becomes more of an IDE, like a Cursor or like a coding IDE, although the future programming might change.

**[23:07](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1387s)** Or if you're a writer and you decided to write a novel together, the model can start creating tools on the fly for you, such that it would be much easier for you to brainstorm or edit the writing or create character plots and visualize the structure of the plot itself.

**[23:28](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1408s)** And finally, I think the co-innovation is actually gonna happen with co-direction, creative co-direction with the models itself, and it's through collaboration with highly reasoning agentic systems, uh, that will be extremely capable of superhuman tasks to create new novels, films, games, uh, and essentially new

**[23:53](https://www.youtube.com/watch?v=1XvN5EBDnDw&t=1433s)** science, new knowledge creation. [instrumental music] Cool. Um, thank you so much. I think that's the end of my talk. Um- [clapping] [instrumental music]
