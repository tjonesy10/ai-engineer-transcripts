---
title: "Building State of the Art Open Weights Tool Use: The Command R Family: Sandra Kublik"
video_id: "vNssL4u5jb8"
url: "https://www.youtube.com/watch?v=vNssL4u5jb8"
upload_date: "2024-08-26"
date_precision: "exact"
duration: "15:03"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1898
---

# Building State of the Art Open Weights Tool Use: The Command R Family: Sandra Kublik

[Watch on YouTube](https://www.youtube.com/watch?v=vNssL4u5jb8) · uploaded 2024-08-26 · 15:03 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/vNssL4u5jb8-building-sota-open-weights-tool-use-command))

## Transcript

**[00:00](https://www.youtube.com/watch?v=vNssL4u5jb8&t=0s)** [on-hold music] What if I told you that we have just handed you the keys to state-of-the-art model,

**[00:21](https://www.youtube.com/watch?v=vNssL4u5jb8&t=21s)** which excels at structured advanced RAG at sequential reasoning,

**[00:31](https://www.youtube.com/watch?v=vNssL4u5jb8&t=31s)** and you can run it locally on your machine.

**[00:35](https://www.youtube.com/watch?v=vNssL4u5jb8&t=35s)** It's competitive against GPT-4 Turbo, Claude Opus, and it's much smaller.

**[00:44](https://www.youtube.com/watch?v=vNssL4u5jb8&t=44s)** We've been really hard at work at Cohere, working on our family of models, and today, I'd like to talk to you about some of the stuff that we've done,

**[00:56](https://www.youtube.com/watch?v=vNssL4u5jb8&t=56s)** the decisions that we've made when it comes to the model design, and also what we're cooking when it comes to the future of the models.

**[01:08](https://www.youtube.com/watch?v=vNssL4u5jb8&t=68s)** So this year, we've been working really hard to push the boundaries of what's possible with LLMs, and

**[01:18](https://www.youtube.com/watch?v=vNssL4u5jb8&t=78s)** here's a quick look at our timeline. Three months ago, on March eleventh, we've released Command R. We opened the weights to the model.

**[01:29](https://www.youtube.com/watch?v=vNssL4u5jb8&t=89s)** Command R is a model optimized for retrieval-augmented generation, and it's scalable. It's small enough to be scale-friendly.

**[01:41](https://www.youtube.com/watch?v=vNssL4u5jb8&t=101s)** We followed it up with Command R+, and this model

**[01:48](https://www.youtube.com/watch?v=vNssL4u5jb8&t=108s)** is optimized for tool use, advanced retrieval-augmented generation, and has become a very popular model in the open source community. Within few days of the release, we've climbed the LMSYS Arena.

**[02:06](https://www.youtube.com/watch?v=vNssL4u5jb8&t=126s)** We're really proud of that. Really great achievement. Mm,

**[02:11](https://www.youtube.com/watch?v=vNssL4u5jb8&t=131s)** your response as a community using the model has been incredible.

**[02:18](https://www.youtube.com/watch?v=vNssL4u5jb8&t=138s)** Some of the zeitgeists. We started trending at OpenRouter.

**[02:23](https://www.youtube.com/watch?v=vNssL4u5jb8&t=143s)** Within two weeks of the release, the model has been downloaded a hundred and fifty thousand times from Hugging Face, which is wild.

**[02:34](https://www.youtube.com/watch?v=vNssL4u5jb8&t=154s)** Folks at Hugging Face actually like the model so much, especially when it comes to the tool use, that they decided to use it as a base model for HuggingChat.

**[02:44](https://www.youtube.com/watch?v=vNssL4u5jb8&t=164s)** So now you can play with HuggingChat. It has a doc parser, an image editor. It even has a calculator. It had it before the iPad. So today, almost, um, almost half a million of developers and researchers are using the R family.

**[03:06](https://www.youtube.com/watch?v=vNssL4u5jb8&t=186s)** We're really proud of that. It looks like you guys got really excited to get your hands on the model and to be play with the weights and look under the hood.

**[03:21](https://www.youtube.com/watch?v=vNssL4u5jb8&t=201s)** We keep hearing your feedback, and the love and support keeps pouring in. It really gets us going.

**[03:28](https://www.youtube.com/watch?v=vNssL4u5jb8&t=208s)** And I've seen some super cool stuff built with R+ since then. Some of my favorite ones I wanna shout out here are the Coding Assistant by Daniel San and a new generative search demo by Complexity.

**[03:44](https://www.youtube.com/watch?v=vNssL4u5jb8&t=224s)** I'll try to demo it later. We'll see how the tech goes, but I'll give you a sneak peek.

**[03:50](https://www.youtube.com/watch?v=vNssL4u5jb8&t=230s)** Another one that's my favorite is two Discord server bots that are powering, um, our Discord community. I invite you to go and check it out. One of them is fine-tuned to be playful and to demo the model capabilities, and the other one is made to be helpful.

**[04:11](https://www.youtube.com/watch?v=vNssL4u5jb8&t=251s)** It's grounded in our docs, and it's focused on the information coming from the API.

**[04:20](https://www.youtube.com/watch?v=vNssL4u5jb8&t=260s)** So I want to share the journey of building the R models, the decisions we've made along the way,

**[04:29](https://www.youtube.com/watch?v=vNssL4u5jb8&t=269s)** and to show you that we've committed ourselves to build the top RAG tools for AI builders.

**[04:40](https://www.youtube.com/watch?v=vNssL4u5jb8&t=280s)** We know firsthand that building RAG is excruciatingly hard. Tough word. When you set out to do that, um, you're going to face challenges, and

**[04:54](https://www.youtube.com/watch?v=vNssL4u5jb8&t=294s)** they are numerous. Challenge number one is that models are highly prompt sensitive, and when you, mm, want to use the model in the RAG context, you need to prompt it to not only look for the information

**[05:10](https://www.youtube.com/watch?v=vNssL4u5jb8&t=310s)** but also know where to look and know how to differentiate between the conversation history that the model has with the user and the retrieved information. It's not a trivial task.

**[05:23](https://www.youtube.com/watch?v=vNssL4u5jb8&t=323s)** Another problem is overcoming model's natural bias towards focusing on the beginning of the document. You've seen it with multiple RAG benchmarks and, um, evaluation tests, needle in the haystack and whatnot, that are really showing the problem of models not focusing on the most accurate information retrieval but rather

**[05:47](https://www.youtube.com/watch?v=vNssL4u5jb8&t=347s)** becoming a little bit lazy and focusing on the beginning mostly.

**[05:54](https://www.youtube.com/watch?v=vNssL4u5jb8&t=354s)** Another challenge is steering an ongoing battle that's happening within the model

**[06:01](https://www.youtube.com/watch?v=vNssL4u5jb8&t=361s)** between its pre-training knowledge and what it encounters in prompts.

**[06:08](https://www.youtube.com/watch?v=vNssL4u5jb8&t=368s)** For RAG use cases, you want the model to be able to tap into the knowledge that's not baked into the model parameters and

**[06:17](https://www.youtube.com/watch?v=vNssL4u5jb8&t=377s)** temporal information is a great example. When you're answering... When you're asking the model about who is the current president of the United States, you want the model to be able to tap into the up-to-date information.

**[06:33](https://www.youtube.com/watch?v=vNssL4u5jb8&t=393s)** So through post-training, we've been able to optimize the model behavior to be able to address these and to decide when the external information is needed in the first place.

**[06:48](https://www.youtube.com/watch?v=vNssL4u5jb8&t=408s)** Sometimes it isn't. Sometimes the pre-trained knowledge is enough.

**[06:53](https://www.youtube.com/watch?v=vNssL4u5jb8&t=413s)** Then operate the retrieval system smoothly to be able to run search queries successfully, retrieve the information,

**[07:03](https://www.youtube.com/watch?v=vNssL4u5jb8&t=423s)** hopefully the most accurate one, and then use that information as a grounded context for the conversation that the model is having with the user.

**[07:13](https://www.youtube.com/watch?v=vNssL4u5jb8&t=433s)** We optimize all of this for you, the model behavior, so that you don't really have to think about it. It's really good at it out of the box, but it was hard work. [laughs]

**[07:25](https://www.youtube.com/watch?v=vNssL4u5jb8&t=445s)** Our major focus was working on citations. We're big on cite-citations. We believe that allowing the user to verify where the information comes from and whether it's trustworthy, it's really important.

**[07:39](https://www.youtube.com/watch?v=vNssL4u5jb8&t=459s)** So we're spending extra time to make these citations very fine-grained and thanks to that, you can experience low hallucination and reliable context use.

**[07:52](https://www.youtube.com/watch?v=vNssL4u5jb8&t=472s)** We tested Command R and R+ on some standard RAG datasets like KILT, and they exhibit best-in-class performance. They're small enough to be affordable, but powerful enough to cover a lot of your use cases.

**[08:09](https://www.youtube.com/watch?v=vNssL4u5jb8&t=489s)** They have a great balance of token efficiency. And

**[08:15](https://www.youtube.com/watch?v=vNssL4u5jb8&t=495s)** to achieve this level of performance, normally you would, you would have to line up a big pipeline of LLMs.

**[08:22](https://www.youtube.com/watch?v=vNssL4u5jb8&t=502s)** We've also heard from you that creating a UX and UI for RAG and tool use is super painful.

**[08:31](https://www.youtube.com/watch?v=vNssL4u5jb8&t=511s)** It's not a small feat, and we know it firsthand because we've spent considerable amount of time working on it ourselves.

**[08:40](https://www.youtube.com/watch?v=vNssL4u5jb8&t=520s)** We're really proud of it at the moment. I think it has everything a modern UI, modern chat UI needs to have. So you're able to have a conversation history, you're able to have fine-grained citations, you're able to upload documents there, you're able to plug it into different types of tools.

**[09:04](https://www.youtube.com/watch?v=vNssL4u5jb8&t=544s)** So spending so much time on it and knowing how much you're struggling either way, we decided that it's going to be a good idea to open source the UI, and that's what we did in April 24th.

**[09:17](https://www.youtube.com/watch?v=vNssL4u5jb8&t=557s)** I feel like not many people know about it, but our UI is out there and you can download it and start building with it.

**[09:26](https://www.youtube.com/watch?v=vNssL4u5jb8&t=566s)** So this is a Toolkit repo. That's how we call it. It has plug-and-play components and source code for an interface app that we've built with Next.js. It has a small SQL database for conversation history.

**[09:42](https://www.youtube.com/watch?v=vNssL4u5jb8&t=582s)** There is a model component which lets you customize how you're accessing Command R models. You can do it via cloud providers. You can do it via Cohere platform. You can do it locally.

**[09:54](https://www.youtube.com/watch?v=vNssL4u5jb8&t=594s)** You can do it via Hugging Face. Your pick.

**[09:57](https://www.youtube.com/watch?v=vNssL4u5jb8&t=597s)** Then there is retrieval component, and here you can customi-- you can customize access to tools and data sources. Out of the box, we've built an example data retriever buil-built off of LangChain.

**[10:11](https://www.youtube.com/watch?v=vNssL4u5jb8&t=611s)** It has document upload and it's using web search, but honestly, you can add support for any tools and any data sources that you're interested in.

**[10:23](https://www.youtube.com/watch?v=vNssL4u5jb8&t=623s)** Lately, we've been focused on optimizing tool use, particularly in the enterprise context. That's our game.

**[10:33](https://www.youtube.com/watch?v=vNssL4u5jb8&t=633s)** It's kind of extension of this RAG formula I mentioned earlier where we began by training the models to be really good with vector databases and retrieval systems, and then it naturally progressed into broader tool use.

**[10:49](https://www.youtube.com/watch?v=vNssL4u5jb8&t=649s)** Training the model to use any tools and ideally in a zero-shot context. That's kind of our ideal scenario that we're working towards.

**[11:02](https://www.youtube.com/watch?v=vNssL4u5jb8&t=662s)** Tool use comes in two flavors. There is single-step. It's really useful for situations where you have a single action to be performed or a set of independent actions. It could be searching for a document or sending out an email.

**[11:23](https://www.youtube.com/watch?v=vNssL4u5jb8&t=683s)** Multi-step, on the other hand, it's really good for scenarios where you have to carry out a sequence of actions with each action building on top of the previous ones.

**[11:35](https://www.youtube.com/watch?v=vNssL4u5jb8&t=695s)** So in the same example, it would be searching for that document, being able to compare it against another document, creating a summary of that comparison, and then sending it out via an email.

**[11:50](https://www.youtube.com/watch?v=vNssL4u5jb8&t=710s)** That's possible with multi-step tool use today. In sequential reasoning in multi-step, you want the system to be able to reflect and correct errors if there are any on the way, and we are teaching the models to retrieve the information many times over from these different data sources.

**[12:10](https://www.youtube.com/watch?v=vNssL4u5jb8&t=730s)** It's kind of a loop to be able to do that.

**[12:14](https://www.youtube.com/watch?v=vNssL4u5jb8&t=734s)** You know this behavior from the term agents. Most of the time when people use the term agents and multi-step, they mean the same thing. It's essentially a scenario where software is performing a sequence of actions with each action building on the previous steps.

**[12:33](https://www.youtube.com/watch?v=vNssL4u5jb8&t=753s)** Last week, we released multi-step API. Super hyped about it.

**[12:37](https://www.youtube.com/watch?v=vNssL4u5jb8&t=757s)** Um, we want it to be user-friendly and so all you need to do is you need to describe the tools that the model has on their hands, what these tools do, and then some parameters.

**[12:51](https://www.youtube.com/watch?v=vNssL4u5jb8&t=771s)** After user request is made, the model is going to create a plan, um, and it's going to figure out how to use these tools to fulfill the user request.

**[13:02](https://www.youtube.com/watch?v=vNssL4u5jb8&t=782s)** And once it calls each tool, it's going to reflect on the contents and it's going to adapt the initial plan if it's necessary. So for example, if the model is calling an API and it returns an error, it's going to automatically retry calling it again and coming up with a new plan.

**[13:21](https://www.youtube.com/watch?v=vNssL4u5jb8&t=801s)** We've outlined this behavior in this huge multi-step preamble. You can find it on Hugging Face. Um, essentially, it's a massive prompt that explains the model what it needs to do in order to get the job done.

**[13:37](https://www.youtube.com/watch?v=vNssL4u5jb8&t=817s)** Unique advantage, um, here is the transparency. We've trained Command R and R+ to generate claims that are verifiable through citations and again, big on citations. We really believe that when you can explain which tool has been used by the model for each response, it's going to make a difference and it's going to make the system

**[14:02](https://www.youtube.com/watch?v=vNssL4u5jb8&t=842s)** better. Command R+ has competitive, uh, performance to Claude Opus, GPT-4 Turbo, but it is three to five times cheaper, so that's a massive difference when it comes to scalability and being able to use it in production.

**[14:22](https://www.youtube.com/watch?v=vNssL4u5jb8&t=862s)** We test the R family on standard complex reasoning benchmarks and Command R+ is close to or on par with GPT-4 Turbo.

**[14:34](https://www.youtube.com/watch?v=vNssL4u5jb8&t=874s)** I'm super excited for the upcoming releases. We're gonna keep hammering on the multi-step, um, and yeah, stay tuned. Thanks a lot. [applause] [outro music]
