---
title: "How to build world-class AI products — Sarah Sachs (AI lead @ Notion) &  Carlos Esteban (Braintrust)"
video_id: "6YdPI9YbjbI"
url: "https://www.youtube.com/watch?v=6YdPI9YbjbI"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "1:43:46"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 18375
---

# How to build world-class AI products — Sarah Sachs (AI lead @ Notion) &  Carlos Esteban (Braintrust)

[Watch on YouTube](https://www.youtube.com/watch?v=6YdPI9YbjbI) · uploaded 2025-06-27 · 1:43:46 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/6YdPI9YbjbI-build-world-class-ai-products))

## Transcript

**[00:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=0s)** [upbeat music] Wow, look at this turnout.

**[00:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=16s)** It's kinda crazy how many people are excited to, to listen to Sarah and hear what Notion AI has been building. Uh, so just gonna do some quick introductions before handing it over to her.

**[00:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=26s)** My name is Carlos Esteban. I'm a solutions engineer here at Braintrust. Uh, so we're gonna... Doug and I are gonna share a bit about Braintrust after Sarah presents. Um, just wanted to say hi.

**[00:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=38s)** You'll see me talk a bit more [laughs] today. Uh, I've been at Braintrust for six weeks. Previously I was at an infra company. [laughs]

**[00:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=47s)** Yeah, the, the six weeks may be funny, but also I'm the, the veteran on the team, so Doug here, it's his third week.

**[00:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=52s)** Third week. [laughs]

**[00:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=53s)** So we're, we're up here in front of you and gonna teach you about Braintrust and, and evals. Um, yeah, if you wanna go ahead.

**[00:59](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=59s)** Yeah, sure. Uh, solutions engineer also, alongside Carlos. Like he mentioned, been here a full three weeks at this point. Actually, not even full. It's, like, my- [laughs] ... I don't know, 11th or ninth day.

**[01:10](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=70s)** Um, but yeah, this is, this is incredibly exciting to, to be here. Obviously a lot of interest in, in Sarah's talk, uh, and hopefully we can teach you a little bit about Braintrust in the process.

**[01:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=80s)** So yeah, just wanna present Sarah. She's the lead of Notion AI. Uh, they've been customers pretty much since the, the beginning of Braintrust. Definitely pioneered the platform. And yeah, super exciting to hear what she has to say about their journey.

**[01:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=92s)** Awesome. Thanks. I've been using Braintrust for 10 months, so I might be the most experienced Braintrust user on the panel. [laughs] Just kidding. Um, no, I mean, I think, uh...

**[01:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=103s)** I wanna save time for questions, too, before we dig into the workshop. I think at a higher level, um, what I tell the team and what I tell people who are also building is, like, all of the rigor and excellence that comes from building great AI products comes from observability and good evals.

**[01:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=118s)** And that's how you scale an engineering team. That's how you build good product. And ultimately, we spend maybe 10% of our time prompting and 90% of our time looking at evals and iterating on our evals and looking at our usage in Braintrust.

**[02:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=132s)** And that, I believe, is the right balance of work in order to know that you're not just shipping something that worked well in a demo with your VP, or that you'd got working, you know, um, on the Caltrain to work and finally it did what you wanted that one time, but actually worked consistently and for the, for

**[02:30](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=150s)** the users you were curious about. So I'll, I'll speak a little high level, save some time for questions, and then I hope everyone, um, sees value in the workshop as well.

**[02:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=157s)** Because, um, it's really a tool that is accessible to all different levels. Like, you know, I have tech leads on our team that, you know, themselves are true experts in Braintrust.

**[02:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=166s)** Someone like me that might not be necessarily executing experiments, but I'm in the platform every day. And then a whole host of data labelers and specialists that work out of the platform as well, which we'll talk about.

**[02:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=176s)** So, um, who here has used Notion? Okay, love it. Who here has used Notion AI? Okay. Some sales opportunities. [laughs]

**[03:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=189s)** Um, so what is Notion AI? Oh, that's me. Um, I've been at Notion for about 10 months, as I said. Um, Notion, just to give you an idea, for those of you that didn't raise your hand, is a connected workspace.

**[03:21](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=201s)** What are we connecting? We're everything from, um, project management, asynchronous work, documents, um, but we also connect to third-party tools like Slack and Jira and Google Drive. Um, we have 100 million users, um, over 100 million users now.

**[03:36](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=216s)** And, uh, something that's really important to note about Notion AI is we offer a free trial of all of our AI products, almost all of them. Um, and what does that mean?

**[03:44](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=224s)** It means that the scale that we build for has to support that scale. So if you looked at the balance of who raised their hands, right? Maybe not every user is an active Notion AI user, but the scale in which we support Notion AI, we wanna offer it.

**[03:57](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=237s)** So a new feature, for instance, like currently might have far more users than paid enterprise plan users or people on our business plan. And I like to think we're known for our exceptional customer experience.

**[04:08](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=248s)** Um, we're certainly a design-driven company, um, which is to say that we care deeply about our product, and there's a lot of polish that's associated with the brand. And polish is not often associated with gen AI experiences. [laughs]

**[04:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=260s)** So how do you add that level of polish and care into what you're building, um, while still building at the speed and rate of acceleration that exists in the industry, right?

**[04:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=271s)** Um, for instance, we're very proud that we partner with a lot of foundation model providers. We also fine-tune our own models. Anytime a new model is released, within, um, usually less than a day, we're able to give that to all of our users in production.

**[04:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=285s)** Um, in order to move at that pacing, um, but still have a polished product, you need to have evals and you need to have integration with a, with a product like Braintrust.

**[04:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=294s)** So here's, um, our latest launch. This was, uh, two weeks ago, a suite of products that we just launched with AI. [jazzy music]

**[05:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=303s)** Okay. No audio, but I'll give you a little voiceover. Um, so AI meeting notes is kind of our first...

**[05:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=316s)** So we now have text to speech... Or speech to text, excuse me, along with transcription, AI-generated summaries, and fairly soon you'll be able to see this also interact with your task database, your whole workspace, workspace awareness when talking about action items.

**[05:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=332s)** Um, w- we have an enterprise search product that when you're searching, can search across everything. I use this constantly, particularly in standups when they're talking about Slack threads that are, like, 50 messages deep that I stopped following at 10:00 PM, right?

**[05:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=345s)** I can use Notion AI. And for much deeper searches, we have a deep research tool. Um, that deep research executes parallel searches, serves a lot of our fine tune agentic capabilities, um, and is kind of our first transition out of workflows into agents, where rather than having, like, a set list of, um, tasks or flows that your

**[06:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=364s)** AI, um- Program is running through, uh, now we're giving it the reasoning capability to decide on different tools and, and spend longer on the work that it's doing. So that's Notion AI for work.

**[06:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=376s)** Um, that's the latest suite that we built. Um, and I'll talk a little bit about what we've learned, um, as we've built, um, this latest suite and as well older generation Notion AI products.

**[06:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=387s)** Let's see. [buzzer] No, we already watched that. Okay. So believe it or not, Notion AI actually came out before ChatGPT. Um, that's kind of its own story that none of you are here to hear about, but we had early access to the generative models and always believed that content generation was core to how Notion worked.

**[06:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=409s)** So our first product launched right around the same time. It was called the AI Writer. It allowed you to generate just in line, you know, write a sentence about X, Y, Z, right?

**[06:59](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=419s)** From there, we started building Autofill. Autofill is our AI kind of agent that lives in every database property. Notion allows you to have databases. Now all of a sudden the AI is not just acting on the page, but is acting across the database and is triggered frequently and is doing things like translating things so that every column

**[07:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=436s)** is in a different language. This is where we started seeing a lot of usage that was more unpredicted from our users, and it's around the same time that we also started building, um, a core AI team.

**[07:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=447s)** Then we built kind of an actual RAG solution. This was kind of the, um, uh, I should say like the first time that we had like a full data platform AI full collaboration, and this is where we started offering, for instance, Q&A to like free users.

**[07:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=463s)** So we have to have embeddings for everyone. We have to think about multilingual workspaces, things like that.

**[07:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=469s)** And then now we get to the era where we started working with Braintrust. So you saw you could search across all apps. We launched the ability to have attachments.

**[07:57](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=477s)** Um, so a lot of people use Notion as file storage or they'll upload things to Notion. We can search over those attachments. And finally, the things that we just talked about.

**[08:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=484s)** So one thing I wanna note is that we didn't start with what I just showed you, and I think that would've been quite naive. Obviously, with the technology we have today, that would've been quite easy, but we also knew that we didn't have the technology to build those things yet, and we worked really with where the models

**[08:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=498s)** were most capable. Um, what makes it hard to evaluate? So number one, um, these are exceptionally large datasets. Notion's really lucky because we use Notion constantly when we work on Notion, and so we can generate a lot of training data or evaluation data just from our own dogfooding.

**[08:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=517s)** Um, I think that's actually one of the unique advantages that allows us to be one of the more fast-paced enterprise AI solutions. Um, similarly, our human evaluators were just exceptionally overwhelmed.

**[08:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=526s)** Like, how do they look at... I think we were, like they were working in Google Sheets. I think we hired them even before we onboarded Braintrust. We have data specialists, and they were looking at this like dump in Google Sheets and trying to figure out how to parse the prompt with like a Google Sheet formula, right, and

**[09:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=541s)** figure out what did the user actually say? How do I play with a few shots? It's very, um, involved, and I think anyone that utilizes human labelers well, um, and it's also been proven in research, is that particularly when it comes to fine-tuning but also iteration, quality is much more important than quantity, um, in terms of the

**[09:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=558s)** insights and things that you extract. Um, and so we definitely needed a scalable, efficient solution to support how we were looking at our data and also keeping track of user feedback, all of the thumbs downs that we were getting in the development usage.

**[09:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=571s)** So this is kind of what our iteration cycle looks like. So let's say that we wanna decide on an improvement. So for instance, let's say that we wanted to launch a Jira connector in our universal search product, right?

**[09:44](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=584s)** What does it mean to query on Jira? How do I have my AI even figure out what's a task, what's a sprint, um, how to query from the Jira workspace?

**[09:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=593s)** Um, we then curate targeted datasets from that workspace. Um, you'll hear me keep mentioning these data specialists. Uh, for much smaller enterprises, that might be your PM. That might...

**[10:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=603s)** I would highly encourage it to also be your engineer. It should be the people that are closest to the data. We're at a scale now where we have a specialty.

**[10:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=611s)** That's kind of like an LLM trainer that's a mix of a PM and a data analyst and a data annotator. Those are our data specialists. But they are creating just from logs and using a product and prototype handcrafted datasets.

**[10:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=624s)** Um, those can be 10 things, right? But I would actually... Let's pause. Make it 10 things first and make sure that it's formatted the way that you want. We have definitely done the bad thing of creating lots and lots and lots of dummy data, and it's not structured the way we want, and that's a real pain.

**[10:39](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=639s)** So first is like making sure everything is structured and your data flywheel is set up successfully to get insights that you might want. Then we tie them to scoring functions.

**[10:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=649s)** Um, scoring functions should come after you've looked at the data for a long time. There are a lot of out-of-the-box scoring functions. We don't use them frequently. Um, we tend to use things that are specific to the product.

**[11:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=660s)** Um, I'll talk a bit about the LLM-as-a-judge process that we use. That's probably what we rely on the most. But there are also a lot of things that are heuristic-based.

**[11:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=667s)** So for instance, if I have, um... If I wanna make sure that my reasoning model triggers querying from Jira appropriately, everything in that dataset, that tool call should have in its query must be Jira, right?

**[11:21](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=681s)** And so we can also make deterministic functions. Um, similarly, we have a dataset of places where there are multiple languages happening, and we know what the output language should be.

**[11:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=691s)** So for instance, Toyota's a large com- customer of ours. Toyota might be working in Japanese and English. Someone might be asking questions in Japanese, but the output might be like, "Write me a paragraph about X, Y, Z."

**[11:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=701s)** They're asking in Japanese, and like the lucky job of the product [chuckles] team is to figure out what language they actually want the response to be, right? It's a hard problem to have.

**[11:50](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=710s)** We'll have a dataset of those as a curated Braintrust dataset, so we can, before we ship anything, run that eval and make sure that we don't break the multilingual language context switching experience, right?

**[12:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=722s)** So for certain experiences, we actually run the eval as kind of like an ad hoc CI- Um, experience. I think there are some companies that actually integrate in CI. We don't do that currently, but you could.

**[12:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=732s)** Um, that's more just to do with how long it takes to run the evals and how CI's built at Notion. Everyone submitting code would run evals, and that'd be a lot.

**[12:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=740s)** Um, we, we inspect the results, and then we keep working. Um, the other thing I'll say is it's not just engineers that are on Braintrust. Because of that, we often will have, like, our PMs in Braintrust working very closely.

**[12:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=753s)** So for instance, for that research mode product, we found that people were trying to draft reports much more than they were just trying to do research, and we found that by looking through all of that thumbs down data that was propagated into Braintrust, um, from internal dev usage.

**[12:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=766s)** That's something that we could escalate to our, um, PM, but we also want the product thinkers and the designers to be thinking about that as, like, a first-class citizen.

**[12:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=774s)** You can think of this as your version of UXR, right? Um, is to actually see what the model's doing well and how people end up wanting the model to do different things for them.

**[13:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=784s)** Um, and then in terms of that feedback by development, I want to talk a little bit about the LLM-as-a-judge system. There's kind of two components that I've seen, uh, pretty prominently in industry.

**[13:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=794s)** One is LLM-as-a-judge in which you have one prompt which judges everything in your dataset. So for instance, uh, is this information concise? Um, is this information faithful? Those are very common types of LLM-as-a-judge prompts.

**[13:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=808s)** There's another version of it, um, which is a little bit more laborious, um, from a creation standpoint, but I find to be far more insightful, which is for every single element in your dataset or trace or whatever it is that you're, um, evaluating, um, you have a particular prompt.

**[13:42](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=822s)** So for instance, I might write a prompt that says, "This answer should be in Japanese. The bullets should be formatted this way, and it should answer XYZ and point to page A," right?

**[13:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=833s)** This is because obviously Levenshtein distance isn't gonna do a very good job of capturing the expected value to what we want, but we actually know exactly what we want the output to look like, and we don't wanna have too conservative of a prompt that will always break.

**[14:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=845s)** For instance, just having a golden piece of data saying, "This is what the output should look like." We actually just say, like, what are the rules for what we want?

**[14:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=852s)** This works really well with search evals actually, um, because our index is always changing. Um, when we wanna reevaluate how search retrieval goes, we say the first result should be the most recent element in the list about the Q1 offsite, right?

**[14:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=864s)** And maybe since we redid that-- maybe since we created that element in our dataset, there's a new document about the Q1 offsite that wasn't what was in our golden set.

**[14:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=872s)** This allows your golden set to be much more up to date and current. Um, yeah, and so I highly suggest that. Um, and that's actually what our, um, data specialists run.

**[14:42](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=882s)** And what's really nice about it, as I mentioned earlier, our ability to switch to new models, um, this can output a score that's far more reliable. Um, and from that score, we can quickly understand if a new model has any serious regressions.

**[14:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=895s)** Um, and this allows us to, um, given, like, our modular infrastructure of different prompts for different tasks and different models for different prompts, we can really quickly say, "Okay, Nano came out."

**[15:06](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=906s)** Um, Nano was a fairly effective model that's very fast, maybe lower reasoning, and very cheap. What are kind of the high-frequency use cases where we don't need advanced reasoning, but we do want it to be able to run quickly?

**[15:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=918s)** Let's gather those and, with one button, run all of the evals on them, see which prompts it does or doesn't do well on, and then quickly just change to those prompts, you know.

**[15:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=927s)** And, and that cycle can become very fast. Um, and that allows us to stay at the top of the frontier in a way that I think has really been advantageous for us as a customer and, more importantly, um, for our users.

**[15:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=938s)** Um, and the outcomes have been crazy. Um, I don't think that we could exist without Braintrust or a similar type of software today. It is critical to our iteration flow, and it actually is our IP.

**[15:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=949s)** So everything that we build, the IP comes from how we evaluate it and how we build it, and that comes from where we build on top of Braintrust. Obviously, we have prompts that are like a series of strings, and obviously we have code that navigates through them, but how we decide if those work well is just as

**[16:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=964s)** critical in how we decide on model selection, and all of that lives inside of Braintrust. Um, similarly, our AI product quality has skyrocketed because now we have observability. Sixty percent of Notion Enterprise users aren't speaking English.

**[16:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=977s)** I will tell you a hundred percent of Notion AI engineers are speaking English. [laughs] So how do we build something that works for a majority non-English speakers? We have to use rigorous evaluation metrics that understand that multilingual experience.

**[16:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=991s)** I think that was the last slide I prepared. I wanna save some time to answer any questions that you guys might have. Um, yeah, I think there's a mic if you wanna-- or you can just scream it, and I'll repeat it.

**[16:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1001s)** That might be faster. Uh, you had a question?

**[16:44](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1004s)** So for the LLM-as-a-judge, so what you're saying is actually you guys have multiple judges and each responsible for a finer or tiny thing to check?

**[16:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1014s)** Like-

**[16:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1014s)** Yeah. The question was, um, for LLMs as a judge, do we, we have-- she wanted to clarify that we have multiple judges each responsible for a smaller thing. The answer is yes.

**[17:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1023s)** Uh, let's think about it in terms of, um, scope of what they're evaluating and magnitude of number of samples that they're evaluating. Um, usually we have a variety. Sometimes we have like a one-to-one mapping, where for a single thumbs down output, we just have a prompt that is shared with no one else, and that's what we engineer.

**[17:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1042s)** We have some layers on top of Braintrust that make that easier for our data specialists to write that work with the Braintrust, um, SDK. But we have that, and then we also have LLMs as a judge that will operate on top of everything, um, that's in that dataset.

**[17:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1057s)** You'll learn more in the workshop the distinctions with like datasets themselves and logs. But datasets are hand-curated, and it can be just one aspect of your trace. So in an AI interaction, you can have like five, five LLM calls that happen between the user and, like, the Notion AI response.

**[17:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1072s)** We can extract just one of those and put it in a dataset. Yeah. Yeah.

**[17:57](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1077s)** Have you tried doing any like, uh, automated prompt optimization, or is it generally like you, you'll have to go manually through a person to look at the results and then update them?

**[18:06](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1086s)** The question was about automated prompt optimization. The answer is yes. We have played with it. I'm not sure that a majority of our problems are as solved by that as they could be in other workplace contexts.

**[18:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1096s)** I've been to like dinners and events where I've heard massive success from it. Maybe we haven't cracked it yet. Um, a lot of people have, but we've played with it.

**[18:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1104s)** Yeah

**[18:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1105s)** One quick question, question

**[18:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1106s)** Yeah

**[18:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1107s)** Uh, what's your process of aligning the thumbs up, thumbs down with the scoring function?

**[18:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1112s)** Yeah. The question was about aligning thumbs up, thumbs down with scoring functions. Um, they don't... I mean, so a majority of things in our data set were things that are either thumbs up or thumbs down.

**[18:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1123s)** Sometimes it's just legally how it works because we have a process with some alpha users where that's the only way they give us permission to look at their data for evaluation purposes.

**[18:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1132s)** Uh, we don't really rely on thumbs up for anything except for maybe internal Notinos thumbs upping things as, like, good golden data for fine-tuning, but we don't really rely...

**[19:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1141s)** There's, like, no consistency in what makes someone thumbs up something, so we don't look at that that closely. And for thumbs down data, um, it's more just that this is a functionality that we know we didn't do our best work on.

**[19:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1151s)** Um, but that thumbs down could have been given in September of 2023. Um, and so we don't perform how we did in September 2023, so it doesn't necessarily align with the LLM-as-a-Judge because that's judging a particular experiment, not, um, what the production user experience was at that time.

**[19:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1168s)** And that's what makes this really powerful because we don't just need to look at what our output was in September 2023, right? Our data can be far more robust and last much longer because really what we're getting from the thumbs down is the natural language request from the user.

**[19:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1181s)** Everything else we can re-modify. We know the state of their workspace and what their request was. Everything else, you know, we, as our server code changes, changes the output of the LLM and the engine.

**[19:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1195s)** Any other questions? Yeah.

**[19:57](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1197s)** Yeah. Uh, for the LLM-as-a-Judge, uh, is the scoring more, like, binary or is it on a scale?

**[20:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1201s)** Yeah. The question was if LLM-as-a-Judge scoring is binary or a scale. I'll tell you, like, the honest answer in practice. I believe that we do it as a scale, and I don't think that scale is very well, uh, calibrated, and I believe that we just grab everything that's less than a certain score and look at them as

**[20:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1216s)** all equal. Um, that's just, like, how we do it. I'm sure that there are technical ways that... I've read about people that run it multiple times and calibrate their LLMs-as-a-Judge.

**[20:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1225s)** For us, we still have humans look through those outputs. We actually will take the failures and pass them into another LLM and ask them to summarize what the failures are, so that we can write a quick report for the engineer working on it to see, because we have thousands of samples.

**[20:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1238s)** So then we actually look at those deltas and pass it to another LLM to tell us what the biggest themes and difference were. Um, yeah, that's how we do it.

**[20:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1246s)** I actually think there's been a lot of academic research on that calibration, but it has not been necessary for us from an investment perspective, um, so we haven't worked on it much.

**[20:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1255s)** Okay. A follow-up question for that. Uh, so when you change models or when you change prompts, there, uh, there are two types of e-evaluation. One is you can subjectively say, "Hey, is this, uh, safe?

**[21:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1264s)** Is this trustworthy?" Or, um, or, like, binary yes or no. Uh, another thing is when you change prompt, uh, the results you can compare in pairwise, like, is this result better or-

**[21:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1274s)** Mm

**[21:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1274s)** ... is this result better? Do you use a combination of both?

**[21:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1276s)** Yeah. The question was about pairwise combinations, um, versus just saying yes or no. Um, it depends on the experiment that we're doing. Um, oftentimes if we're experimenting between two methodologies, yes, or if the control is particularly important, like this is what's in prod and I don't want to break prod, um, then we will use that kind of

**[21:36](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1296s)** A/B, um, setup. If it's the development cycle that I talked about earlier, where we're still in dev or we're still just with alpha customers and we don't know what the golden experience is and we're far more comfortable breaking things, we're much more...

**[21:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1308s)** we're much less likely to use that type of setup. But Braintrust actually has a great UI for letting you do both.

**[21:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1314s)** Okay, thanks.

**[21:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1314s)** Yeah. Yeah.

**[21:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1316s)** Curious if you have a, a process around figuring out what criteria to judge-

**[22:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1321s)** Mm

**[22:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1321s)** ... for a given feature. Um, like, is there any best practices, or is it thinking-

**[22:06](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1326s)** The question was about criteria to judge a feature. Um, I mean, there... I'm sure there are best practices. I think for us, the reminder... So, like, you know, there's thousands of these, and then they live in this ether, and it's maintained by the people that wrote them, and then they take on a lot of power, right?

**[22:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1344s)** And very few people actually investigate the losses, and that's really risky for building a robust enterprise application. Um, so things that we've learned, lessons that we've learned, because that...

**[22:35](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1355s)** And I, I see some people nodding. You can imagine how that's a little bad sometimes. For instance, we used to use them just to catch specific regressions. Like, we have a special markdown format that works with Notion.

**[22:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1366s)** We just used them for formatting at first. Um, and we'd be like, uh, "Has to, you know, be consistent with our markdown and use bullet points, and has to talk about this topic."

**[22:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1376s)** All of a sudden, we weren't catching that it would, like, switch languages, because that's true in that prompt, right? And so then when you start relying on it to catch everything or to be, like, a yes for something, then you have a problem where you're over-reliant on it and you're not catching regressions.

**[23:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1391s)** So there's kind of two approaches that I would suggest that make that successful. One actually goes back to your very intuitive question, which is, um, having it for a particular task.

**[23:21](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1401s)** So we have a particular task of markdown formatting. We have a particular task of language following. Um, we don't assume that they can do everything. Or you have a very small set and commit yourself to looking at the losses.

**[23:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1413s)** The problem is you don't commit to the losses, and you know that they're lossy. Um, I think that's, like, a trap that we certainly, um, fell into when we were first developing this concept about nine months ago, um, before they were called LLMs-as-a-Judge.

**[23:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1426s)** Um, we just... LLM graders, right? Um, I would say that's, like, kind of the two biggest pitfalls. Yeah. Um, do we have time for more, or it's up to you?

**[23:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1435s)** Yeah, we can do a couple more.

**[23:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1436s)** Okay.

**[23:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1436s)** Yeah.

**[23:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1436s)** Um, yes.

**[23:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1438s)** Um, how do you isolate RAG, uh, versus generation? How do you, like-

**[24:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1444s)** How do we isolate RAG versus generation is a very good question. Um, are you asking about... Well, do you mean, like, in terms of how we evaluate it, how we evaluate changes?

**[24:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1454s)** Yeah. How do you-

**[24:15](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1455s)** Yeah. So, um- This has more to do with, like, an... What you're experimenting against. So for instance, there are times where, um, the index itself changes when you're doing an evaluation, and things like recent docs.

**[24:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1468s)** Particularly for retrieval, freshness of the index or the index at time of evaluation are exceptionally important and can definitely change the downstream results, which can be unobservable and confusing to the rater or to anyone looking at the evaluation.

**[24:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1481s)** So when is our next offsite? You know, maybe I did that before our Q3 offsite, and it's, it's Q1 right now, right? So, like, the answer would change. One approach is to create a technology that freezes that index.

**[24:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1493s)** That's actually really expensive because you don't know what elements of that index you wanna freeze. You don't know what the query is. It's a lot of storage. What we have found is that we freeze the retrieval and take the retrieved results and operate on, like, did this retrieval actually retrieve the right thing?

**[25:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1507s)** We operate on that as its own evaluation that has its own evaluation framework that has much more to do with, like, our vector databases and Elasticsearch setups. And then we have a retrieval that s- says, like, presume that this is what was retrieved, execute everything else, but, like, what was actually returned as frozen.

**[25:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1524s)** And then the point at which the index... The point at which, like, the actual answer wasn't in that index and the eval can't be done, we just get rid of that sample.

**[25:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1533s)** I see.

**[25:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1533s)** So we either assume that retrieval worked or just do the re-retrieval. We don't really merge them very much for that exact reason. Yeah.

**[25:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1541s)** Uh, just one follow-up.

**[25:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1543s)** Yeah.

**[25:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1543s)** Um, so do you, do you s- uh... Do you isolate the retrieval at the time of creating the golden dataset?

**[25:51](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1551s)** Yeah. Do we isolate retrieval at time of creating? Um, it kinda depends on what we're building and what we have, like, access to. The answer is the majority of the time we try really hard not to find what the index looks like at that period of time.

**[26:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1562s)** That's very technically difficult and brings up privacy questions. Um, for instance, the permissions of that object could have changed. Um, we try not to do that. Yeah. But we also get enough feedback where it doesn't become as frequent of a problem, again, because we're, we're lucky in that we use Notion so much that we get a lot

**[26:19](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1579s)** of natural, particularly for retrieval and natural use cases. Let's do maybe one more, two more.

**[26:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1585s)** Yeah.

**[26:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1585s)** One more?

**[26:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1586s)** One more. Sure.

**[26:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1586s)** Let's do someone from the back. Yes.

**[26:29](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1589s)** Um, how many prompts do you have, and how do you, um, manage their dependencies?

**[26:35](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1595s)** How many prompts do we have? Um, I don't think this is private. Um, let me- [laughs] ... think about if it would be. We've over 100, like hundreds. Um,

**[26:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1606s)** how do we manage dependencies? Um, I mean, some of them... Well, we have our evals for them, and that helps a lot. A lot of them are different variations of things.

**[26:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1616s)** Um, for instance, like there's some model-specific variations on our prompts. Um, we have a large team. Uh, it, it hasn't really come up. I think the only time that managing a large number of prompts has been a problem is when a particular, um, model provider has an outage, and we need to switch traffic over to other model

**[27:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1633s)** providers. It's not like all 4o mini traffic can just go to Sonnet 3.7, um, for a variety of reasons. Obviously, that works for a lot of it. It's like, okay, I'm willing to pay more for a small amount of time until OpenAI comes back up.

**[27:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1647s)** But for some of them, like our database autofill, uh, you know, it's 12 times more expensive. We'd have like millions and millions of dollars of, of debt for that decision in that s- in that period of time.

**[27:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1657s)** Um, and we can't make that. And so I think it comes more to, like, ownership over prompts and making sure that a fallback mechanism is up to date, um, so that whoever's on call, they can just say, like, you know, uh, 4o is down, and we can automatically, for the owner of that product or that prompt, they've

**[27:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1673s)** already determined what to switch to instead in like a code-driven or config-based mechanism. Um, I would say that's been the most laborious aspect, is like getting everyone together and creating that system.

**[28:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1685s)** I wish we did that from day one. We did it more recently. Um, and that was kind of like a tribunal of elders. Everyone that's ever written a prompt, please come and fill out this config.

**[28:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1694s)** Um, but otherwise, it hasn't been a problem yet.

**[28:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1698s)** Yeah.

**[28:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1698s)** Great.

**[28:19](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1699s)** Okay.

**[28:19](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1699s)** Thank you.

**[28:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1700s)** Thank you, everyone.

**[28:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1700s)** Thank you, Sarah Sachs. [audience applauding] Yeah, Notion AI is my lifeline. It's great to search on there. It gives me all the answers I need.

**[28:35](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1715s)** She did not endorse this. [laughs] Okay, great. So we are the Braintrust speakers, uh, the, the two left here on the, on the podium. And, uh, we'll be going over some lectures, then jumping into the platform.

**[28:50](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1730s)** You'll do an activity, then we'll come back,

**[28:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1733s)** uh, cover a new topic, and, uh, so on. So we're gonna start with just covering why eval, what is an eval, what is an eval, excuse me. Then we'll talk about running the same thing via the, the code, via the SDK, in this case, in TypeScript.

**[29:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1749s)** Then we'll move into production. So day two, how are you logging? How are you, uh, looking at the data points that you're collecting in your production application? And then, uh, finally covering human-in-the-loop.

**[29:21](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1761s)** So how do you incorp- incorporate user feedback or, uh, actual human annotators to improve the quality of your prompts, improves, improve the quality of your dataset? And if we have time at the end, we'll do some remote evals, stuff which extends what the UI is capable of in the playground specifically.

**[29:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1781s)** I think we have a poll in the Slack that's currently pinned. If you're part of the Slack channel, feel free to add your response there.

**[29:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1792s)** So jumping into evals and getting started. These are some of the curated, uh, tweets that we've seen notable people, uh, talk about online. So just something to, to think about why it may be so, so useful for them.

**[30:10](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1810s)** Well, it helps you answer questions. So again, you know, is my change regressing, uh, the performance in production? Am I using the best model for my use case, the cheapest model for my use case?

**[30:23](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1823s)** Does it, like, have brand consistency in its responses? Am I learning from the data that I'm capturing from the logs? Uh, and am I able to debug and troubleshoot some of the responses that- Are underperforming.

**[30:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1841s)** This is a trend across the whole industry. Everybody's dealing with hallucinations and, uh, performance degradation. And so we're here to, to try to set up a system using statistical analysis to catch these mistakes, uh, proactively and also with online evals reactively on that online traffic.

**[31:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1861s)** This can help, help your business by allowing you to move faster, helping you reduce costs and, uh, scale teams. It's really helpful to have non-technical people collaborate with technical people, uh, to build the best AI apps possible by, uh, using the playground for non-technical people and then having that SDK, like compatibility and everything centrally managed in one

**[31:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1882s)** place. Moving to the core concepts of Braintrust, so you can think of it in these three slivers. Uh, starting off with prompt engineering, right? You want to keep track of the versions of the prompts that you're, uh, iterating on.

**[31:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1897s)** Uh, you want to do this rapidly. So having a playground or a place where you can quickly go through these changes and identify improvements or regressions is, is really crucial.

**[31:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1907s)** Uh, then you want to have evals that are automated ideally, right? And this can be kicked off via the SDK. Uh, you'll have a score that is from zero to one as a percentage that will give you a signal of, is this going up?

**[32:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1922s)** Is this going down? What needs attention? What doesn't? And then finally, observability. What's happening in production? Are users, uh, thumbs-upping or thumbs down? Are they providing, uh, ideal output that I can then use in my dataset to keep improving the evals or keep improving my AI feature?

**[32:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1942s)** So jumping into, you know, what, what even is an eval? Well, the definition that we came up with is that it's a structured test that checks how well your AI system is performing.

**[32:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1951s)** It helps you measure quality, reliability, and correctness across scenarios. Again, the, the criteria is really up to you. As we heard Sarah say, uh, the LLM-as-a-judge can be across whatever dimension you want to, to test.

**[32:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1967s)** There are three components that go into an eval. Uh, so you have your task, which is the thing that you wanna test. Uh, this is the code or prompt, uh, that you're evaluating.

**[32:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1976s)** Uh, it can be a simple, you know, one-time call to an LLM or a full agentic workflow. The complexity is really up to you. Uh, we'll see some simpler versions in the UI, and then in the SDK, it's really, you know, the complexity is up to you.

**[33:10](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=1990s)** You can, you can go crazy there. Uh, the next piece is the dataset. So this is the set of real-world examples, the test cases that you're gonna be throwing at the prompt and seeing how it's performing based on the score output, right?

**[33:23](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2003s)** So the score is the logic behind the eval. This is outputting from zero to one hundred a score. Uh, you can use LLM as a judge or full heuristic functions.

**[33:34](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2014s)** Uh, so it's, it's great to use a combination of the two and try to meet in the middle.

**[33:40](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2020s)** There are two mental models to think through. Offline evals, which are evals in development. As you're iterating on the prompt, figuring out what works best or what model to go with, uh, you're writing these structured tests and running them through these predefined datasets, right?

**[33:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2036s)** You're not using live traffic in this scenario, uh, but on the online eval side, you are. So this is real-time tracing. You're monitoring that live production application, and you're also getting scores from those real outputs.

**[34:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2051s)** And that will allow you to diagnose problems, monitor performance, and j-- and capture that user feedback, so you can keep improving and, and close that, that feedback loop.

**[34:21](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2061s)** So we'll show how you can use both of these types of, of evals, offline and online.

**[34:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2068s)** This matrix here is really helpful to understand what should I even be improving, you know? The-- And it-- You have to look at two things, right? W- The score that's being output by your evals and using your own eyes, looking at the output of the LLM, do I think this is a good or bad output?

**[34:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2086s)** If both match, you look at the prompt, it's good, high score, great. You-- That's, that's where you wanna be. But if not, you have to decide, okay, do I wanna improve my evals, the actual score, or do I wanna improve my AI app?

**[35:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2100s)** And this is not very trivial. You-- There, there does require, uh, some thinking of, of what, what requires, um, my focus, improving the eval, improving the, the actual app.

**[35:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2113s)** So now zooming into each of these components. So s-- uh, the task, this is the thing that you wanna test. Uh, so starting off with a prompt, right? This is, uh, a screenshot from the UI.

**[35:23](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2123s)** It's the input that you're going to give to the LLM, right? Uh, you can set up a system prompt in Braintrust and then pass, uh, user prompts as Mustache temp-templating, and that's something that we'll see in the activity shortly.

**[35:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2138s)** Uh, so, you know, this is, um, great for getting started. You may have some multi-turn use cases where you're having a whole conversation and you wanna evaluate that, uh, with a tool like Braintrust.

**[35:51](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2151s)** So that's where extra messages comes in, and you can provide the, the system prompt followed by the user message, the assistant response, the user response, the system response, maybe a tool call thrown in there, right?

**[36:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2163s)** All of that prepackaged and given at once to your eval system, uh, that will then output a score.

**[36:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2172s)** Tools are also used, uh, with Braintrust, and they should be for, you know, RAG applications or for agentic applications. Uh, so this can live in Braintrust. You can push your tools to the Braintrust library, and they'll become accessible to anybody playing in the playground or running experiments.

**[36:29](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2189s)** Um, and the last piece here on-- in the task are agents in the UI. So now you can have prompts chained together where the output of the first prompt becomes the input of the next.

**[36:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2205s)** This is gonna keep, uh, increasing in, in scope within Braintrust. You'll-- We'll have branching and more capabilities. Uh, this is currently a beta feature. Uh, but really exciting to be able to do end-to-end evals on prompts being chained, uh, as many as you'd like.

**[37:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2223s)** So now moving into datasets. So there are three fields, right, three columns in a dataset, one of which is required, the input field. Uh, so this is what's, like, gonna be passed into the prompt.

**[37:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2234s)** This is the, the user, uh, input into your AI feature application, right? Uh, the other two columns are optional. You can have your expected column, which would be that anticipated output or that ideal response.

**[37:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2248s)** Uh, this is difficult to create initially, uh, and we see a lot of customers leave this blank at first, and then start to fill it in with, uh, human annotation or user feedback.

**[37:39](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2259s)** Um, if you're doing a RAG bot, it's common to have, like, assertions. So what do you want to be included in the output? Providing that in the expected column will help, uh, make sure that, that it's using that as the ground truth.

**[37:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2274s)** And then metadata is for any additional information that you wanna track at that specific, uh, dataset row, so with the specific user prompt.

**[38:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2285s)** So some tips here. Uh, we recommend for you to just get started. The-- You don't need to create two hundred rows in a dataset to run your first eval.

**[38:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2293s)** You know, five, ten rows is great. Just start small and get some feedback. And, you know, the next thing is don't stop iterating. Keep adding rows or tweaking rows, using logs as that, that source of truth, right?

**[38:30](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2310s)** How are your users interacting with the feature that you're developing?

**[38:35](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2315s)** Of course, at first, th- you may not be capturing logs, uh, but there's still that, that process, whether it's via synthetic data or with internal testing, that you can, uh, help yourself improve the dataset.

**[38:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2327s)** Human reviews is another way of establishing ground truth. Very much needed in certain industries. Uh, if you're dealing in the medical space, you need doctors to look at the output, or you need lawyers or people with highly specialized skills.

**[39:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2343s)** Cool. So now moving into the score types. Uh, so this is the last piece. So we covered tasks, we covered datasets, and now scores. Uh, so there's, uh, two types, right?

**[39:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2352s)** We covered the LLM-as-a-judge a little bit. So this is subjective, non-deterministic, more of a qualitative assessment, uh, that will be done on the output. And then on the other side, there's a full code base heuristic score.

**[39:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2366s)** This is very exact, deterministic, objective. Uh, so you wanna try to use a combination of the two, uh, and like I said, meet in the middle, right? Uh,

**[39:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2377s)** there are some organizations that will choose to go one way or the other, but we found that most will typically incorporate both as much as they can. Uh, I know Sarah mentioned that LLM-as-a-judge has been crucial for her.

**[39:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2392s)** So some tips here. So we recommend for you to use a higher model in the LLM-as-a-judge to evaluate the smaller ones. Uh, just something that we've noticed could be useful.

**[40:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2403s)** Uh, then you wanna make sure that the, the judge is scoped to a specific criteria. Uh, we want it to, to be focused and not be a broad, uh, decision that it has to make across five or six different criteria.

**[40:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2420s)** You wanna make sure that you're evaling the score. This is probably the, the most crucial piece, but you want to put the score prompt, the LLM-as-a-judge prompt, through the same rigor that your other prompts are receiving, right?

**[40:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2431s)** So you wanna make sure that you're testing it on a human-annotated feedback. So what would a human think looking at the same outputs? Is it matching the LLM-as-a-judge? If not, probably needs some improvement.

**[40:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2448s)** This is a little, uh, tidbit about the Braintrust UI. So we have two views, Playgrounds and Experiments. They look very similar. Uh, this wasn't always the case historically, but they've now grown to be very similar because of customer requests.

**[41:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2463s)** Uh, the Playground, a way to think of it is a quick iteration. It's more ephemeral, right? So what you do in the Playground won't necessarily stick around and be part of the historical view.

**[41:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2473s)** Uh, but you can always save a snapshot of it to the Experiments view and, and sort of bring it over, and that will then kick off the more traditional experiment, uh, which is the same thing that happens when you run an experiment via the, the SDK, right?

**[41:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2486s)** So you run an eval via the SDK or from your CI pipeline. That will end up in the Experiments view. And the benefit of that is that you have everything in one place that you can review and compare across weeks and months.

**[41:39](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2499s)** Uh, so you can compare your performance with the new model that dropped today with, uh, a prompt from three weeks ago in the Experiments view and see the scores change over time.

**[41:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2512s)** Cool. So th- that was probably a lot, but now you understand the components and ingredients behind, uh, running an eval. So now we're gonna jump into the activity. There should be a document pinned in the Slack channel.

**[42:06](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2526s)** If not, we can also pull up the, um, uh, QR code quickly. But if you can, uh, pull that up and try to follow along. I know the Wi-Fi has been a little spotty.

**[42:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2537s)** If you can't follow along, no, no worries at all. Uh, Doug here will be leading through, uh, those steps. [clears throat]

**[42:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2547s)** All right, let's have a little fun here, um, actually getting our hands dirty with the, the Braintrust platform. As Carlos mentioned, we have, uh... Sorry, wrong button. Uh, the, the, uh, the document guide out here that'll, uh, walk you through the setup of, uh, the, the workshop.

**[42:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2566s)** Um, I'll, again, I'll walk through it. It'll give you, sort of enumerate, uh, the different requirements that you'll have to have at least for how it's set up today, just as like a Uh, call out here, we're using OpenAI here under the hood.

**[42:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2578s)** That certainly doesn't mean that Braintrust only works with OpenAI. You can use any sort of cus- um, AI provider, uh, custom AI provider. Uh, you can sort of, uh, bring your own here as well.

**[43:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2587s)** But just wanted to call out we're gonna use OpenAI here to, to do this. Another thing to call out, uh, somebody ran into this in our last workshop, is the particular version of Node that you're using.

**[43:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2597s)** Uh, just don't be on version 23. Uh, 22, 20 are, are generally pretty good ones to, to use. And then, uh, let's get going. Uh, so you can, you can start here at the top by installing Node, Git, and TypeScript.

**[43:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2611s)** I've already done this here on my machine, but, uh, you can get a sense for, uh, for what this looks like. Um, obviously we, we need a Braintrust, uh, uh, organization and a project here to actually go and play with that playground, uh, create some evals, um, run some experiments.

**[43:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2628s)** So if you go to www.braintrust.dev, this is where you can create your, your organization and your project.

**[43:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2638s)** Uh, we're calling our project Unreleased AI today. You could certainly call it something different. You would just see multiple projects be created inside of your account, and I'll show you why in just a second.

**[44:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2647s)** Uh, but this is where all of this activity is going to, uh, to be, uh, happening underneath. You can almost think of as a project as, like, a particular feature, right?

**[44:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2656s)** So you have feature A, B, C, and they, they may each have their own, uh, unique projects. To speak very high level about the use case here, Unreleased AI, what we're trying to do is build sort of an application that looks at a, a GitHub URL and looks at the, uh, the commits that have happened since the

**[44:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2672s)** most recent release. And the idea is to inform us as developers what's coming in maybe a, a subsequent release. [sniffs]

**[44:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2681s)** Once we've created our account, uh, I'll come out to the Braintrust platform here.

**[44:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2688s)** So I'm gonna kind of follow along with all y'all. Uh, I'll create a project, right? Unreleased

**[44:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2695s)** AI. Uh, then you're gonna need to configure your AI provider, right? And so this will be the, the OpenAI API key that you'll configure. Uh, again, here are the different AI providers that, that you can, uh, you can configure within the platform.

**[45:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2709s)** You also can use, uh, default cloud providers and then, like I mentioned, bring in your own custom providers to the platform as well. Uh, configure that, and then we'll come back to the guide.

**[45:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2725s)** Uh, this is where the repo exists, right? It's a, it's a public repo in our Braintrust org. You just clone this locally.

**[45:36](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2736s)** Let's zoom in a little bit. Um, obviously I have it here, uh, locally. The, the next thing that we'll do is, uh, we're gonna copy this, uh, .env.local.example file to a .env.local.

**[45:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2752s)** Uh, you're gonna replace the Braintrust API key and OpenAI API key with your specific keys. Optionally, you can, uh, include this GitHub token. This will allow you to not hit sort of, like, rate limits on the GitHub side.

**[46:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2765s)** Not super important for, for this. We're probably not gonna hit that here with, uh, just running a couple examples, but that's essentially what you do, right? We're just gonna run that cp command, and you, you have that there.

**[46:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2776s)** Fill in your, uh, your API keys. [sniffs] Okay. Let's do this now. Uh, so the first thing that I'll do is run pnpm install, right? This will install all of the, the dependencies for this application.

**[46:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2792s)** The other thing to call out here is it's gonna run this command, uh, after installation. So this is going to actually create some of those resources that, that Carlos was just talking about.

**[46:42](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2802s)** Uh, it's gonna create a couple different prompts. It's gonna create some scores and actually create a dataset within that project that we just created. Uh, so this is, uh, I think just to highlight here, one of the really unique things about Braintrust is being able to connect the things that we're doing within our code to what's happening

**[46:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2818s)** within the platform itself. Couple different ways to actually utilize or use the, uh, the Braintrust platform, whether you are kind of maybe strictly code-based using our SDKs, or you are using a lot more of the platform itself, you can do a lot of these things and, and share code and, and so on.

**[47:15](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2835s)** But just to kind of scroll through here, this is how I'm creating my prompt. Maybe you scroll down a little bit further, here's another prompt. But when I run this, this is gonna actually go and push all of these resources into that project that we just created.

**[47:42](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2862s)** Okay, cool. So we have our prompts, we have our datasets, uh, we even have some, some scores here down below. So let's just kind of investigate some of these different things that we created.

**[47:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2873s)** So here's my prompt. Uh, as Carlos mentioned, we have that sort of, uh, mustache syntax here that allows us to, uh, inject certain things based on, uh, you know, whatever our dataset looks like.

**[48:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2885s)** Maybe to, to back up, thinking a little bit about what Sarah said in her talk, thinking more about, like, that, that data structure that you, that you want, and then this is how we will then create that, that underlying dataset.

**[48:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2896s)** But this is really gonna map to, uh, the dataset that we've created within that repo, right? So again, what we're trying to do is we're trying to get that list of commits, summarize them, and give them, uh, give sort of that, that summary to that developer of what's coming in that next release.

**[48:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2913s)** Uh, the other thing t-to highlight here are our scores. A-and luckily, um, I was able to follow most of Sarah's, uh, best practices, being very targeted in what we're doing with these individual scores.

**[48:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2925s)** Uh, to highlight a couple, I'll, I'll, I'll just open up my, uh, completeness score

**[48:51](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2931s)** So this is really, uh, just being able to understand, did I-- did the LLM do a, a good enough job, uh, when it looked at the commits, is the summary complete, right?

**[48:59](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2939s)** When it-- did it summarize all of the, the breaking changes? Did it summarize all of the net new features? Right. So this is where we can actually start to, uh, create that criteria that, uh, that, that meets the expectations that we have of what is excellent, what is good, and so on.

**[49:15](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2955s)** And then this then maps to individual scores between zero and one. Uh, the other one here I'll highlight here is this formatting score, right? This is actually just, um, you know, more of that heuristic, uh, just being able to understand is it following a particular format that we've laid out.

**[49:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2972s)** Uh, and this is a little bit more binary, just a zero or one. But just to give you a sense of the, the different scores that we can add to the project.

**[49:42](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2982s)** Uh, last one I'll highlight is just the, the dataset. Uh, if you, if you look through here, maybe I'll zoom in a little bit further, right, you should start to see some of these things actually map, uh, what we have within, within that prompt.

**[49:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=2994s)** And so this is how we're gonna be able to pull those things in and actually run our evals.

**[50:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3003s)** All right. Come back here, make sure I haven't, uh, skipped any steps.

**[50:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3009s)** So now that we have a sense for what we just put within the platform, let's actually start, uh, playing around with it. Uh, so we're gonna go into our, uh, eval playground.

**[50:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3020s)** So this is where we can actually create sort of evals on the fly. Um, I'll create an initial playground here.

**[50:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3028s)** Feel free to name it something better than that.

**[50:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3031s)** And, uh, here's what we can do. So let's, let's load in our two prompts that we've created. So we have our, uh, changelog one and our changelog two. Uh, thinking back to what Carlos was talking about of, like, the, the different sort of components of, uh, of an eval, right?

**[50:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3046s)** We need our task, right? In this case, it's our, our prompts. Uh, we need a dataset, and then we need a, an ability to score it. And so we can actually include all of these different scores here.

**[50:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3058s)** And now we have all of the different components to run an eval here within the, the platform. Uh, so I'll click Run, and then you'll actually start to see all of these different rows within this dataset actually run in parallel, and then we're gonna, uh, generate those scores against the output that the LLM, um, created for those

**[51:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3077s)** individual prompts. And we should start to see some of these scores come back, uh, pretty soon. Lots of different ways to actually go in and, you know, you can, uh, highlight each one of these different things.

**[51:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3087s)** You're able to actually, if-- once this starts to come back, look at the, the rationale that the LLM gave to providing the score that it, that it gave. But this allows you to, like, you know, and then you can even look at, at a diff, again, once this, uh, some of this stuff comes back.

**[51:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3103s)** Or we can maybe get a more of a summary type layout, and I can look at, like, okay, so my, uh, accuracy score for my base prompt up here or my base task, how does it compare relative to my comparison task?

**[51:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3115s)** So very, very quickly I got some, um, some scores here that give me a sense for how well these particular prompts fare against the scores that I've defined against, a-against them.

**[52:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3127s)** Um, maybe another really quick thing to, to highlight here is, is up here at the top, right? We were talking a little bit about, like, maybe understanding over time how are these things faring as I start to change these prompts.

**[52:19](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3139s)** That's where, uh, experiments come into play. Uh, so I can create an experiment, again, very quickly. It's gonna use what I've configured within the playground. This will actually create, uh, again, yeah, we'll back up a little bit here to experiments.

**[52:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3153s)** But now I can start to track over time these scores. Uh, I can change the model of these. There's a lot of different ways to start to view, uh, this data.

**[52:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3161s)** Uh, maybe I wanna understand what does cost look like, uh, for these particular tasks over time. I'm able to look at that. If I change the underlying model, I'm a- I'm able to group it by that model and see how those models affect that score.

**[52:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3174s)** But this becomes a very trivial thing now.

**[52:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3178s)** All right, going back to that playground, maybe I wa- I wanna test here with GPT-4.1, how does this, uh, impact my scores, and then how does it impact my scores relative to the cost maybe that I'm current- incurring to do that?

**[53:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3192s)** So run, run that experiment. Again, now I can track these things over time. Um, maybe, maybe really quickly as sort of a, a bonus to this, um, going a little bit

**[53:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3204s)** off grid here, uh, just because I've actually heard this numerous times at this conference, and we just had a question over here was like, how can we, like, automatically optimize prompts?

**[53:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3213s)** This is something that we are thinking about internally, uh, and hopefully within a, a couple weeks or so we can release this, this feature to our customers. But this loop here allows you to, uh, either optimize prompts or generate net new dataset rows.

**[53:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3226s)** And then the kind of unique thing here is that i-it-it has all of the context of this playground. What are the, uh, the evaluation results the last time it ran?

**[53:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3235s)** How can we, uh, change this prompt to ensure we beat those results? And so you can see it's-- y- I'm guessing most of you all are familiar with, uh, something like Cursor.

**[54:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3244s)** So sort of a similar type of interface here, but it will actually, again, use those results, start to change the prompt. Uh, pretty soon it'll, it'll, uh, give me like a diff here.

**[54:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3253s)** Here is maybe a, a better prompt that we can accept.

**[54:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3257s)** And then it'll again, it'll run those scores for that new task, and it'll, it'll give us a sense for whether or not we are better or worse because of that.

**[54:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3267s)** But now this becomes a little bit easier to do that iteration when we have sort of AI layered here, um, in the mix. And, and another question that we got in the, in the previous, uh, workshop is, are we using Braintrust to actually evaluate this?

**[54:40](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3280s)** And, and we certainly are.

**[54:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3286s)** Yeah, this is really cool. This can also improve the dataset, right? You could ask it to enhance- The dataset, add another row, maybe even highlight some of the dataset rows and be like, "Can you improve the prompt based on these specific scores?"

**[55:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3302s)** Yep, absolutely.

**[55:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3303s)** Yeah.

**[55:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3304s)** Yeah.

**[55:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3304s)** Okay, cool. Any questions that you guys may have? Yeah, we can open it up.

**[55:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3311s)** Yeah. How do we add... If, let's say, if we have a homegrown model, how do we add it in the list in here?

**[55:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3318s)** Yeah, that's a good question. Uh, custom AI models being-

**[55:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3322s)** Yeah

**[55:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3322s)** ... used in Braintrust. In the settings here, in the AI providers, you can add your own custom model. Uh, so if it speaks OpenAI, you should be able to add it in here or choose whichever one you want if you have it in Inference.

**[55:50](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3350s)** Yeah.

**[55:50](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3350s)** What if your score does not have, like, upper bound that you can con- convert into percentages? So how do you calculate score then?

**[56:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3360s)** So what, what kind of score would you be thinking about here?

**[56:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3362s)** So for example, I'm building fi- finance, uh, ticker, right? Offering, like, buy some kind of stocks, and I use score as how much money I made. So that could range, you know, from $10 to, like, $10,000, right?

**[56:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3378s)** How can I convert this, like, in a percentage score?

**[56:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3382s)** Is that value relative to something that's expected, though? Like, you're, you're talking about, like, an unbounded range. That's not necessarily what I think these scores are designed to do.

**[56:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3393s)** Right. But I can engineer my prompt and try to maximize some kind of score that I can get, right? But that does not mean that I have a range in which I try to operate.

**[56:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3403s)** I'm just trying to optimize a function, some generic that I am, you know, defining my score.

**[56:51](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3411s)** Hm. Yeah, it's definitely something we've heard before. Um, I think that's part of the, the struggle of writing scores, is trying to normalize them and, and bring them into that range of zero to one.

**[57:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3422s)** So up to you of, of what you decide the floor and ceiling are.

**[57:08](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3428s)** Yeah.

**[57:08](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3428s)** Um, do you have anything for evaluating multi-turn conversations?

**[57:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3433s)** And as part of that, would you be able to review the agent's features?

**[57:19](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3439s)** I, I think you kinda went through that earlier, right?

**[57:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3442s)** Yeah. Yeah. In the playground, we can just...

**[57:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3447s)** So here at the bottom, you can add more messages. So the idea is that you could provide a whole back and forth in, in context, and then evaluate that multi-turn conversation at once.

**[57:39](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3459s)** You could do it as well in the SDK. And then for the,

**[57:44](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3464s)** the agents here, uh, the idea is that you can chain multiple prompts together.

**[57:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3472s)** Uh, so here we could just grab the two. But the idea is that the output of the initial prompt will become the input of the next, and so on, and then you can evaluate them as a unit, right?

**[58:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3482s)** And as opposed to the, the multi-turn, right, you're providing all the context at once, whereas here it's, you know, making multiple LLM calls.

**[58:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3492s)** And just piggybacking on this question. For a multi-turn scenario, do we score each turn versus the entire conversation? Also, how about if the conversation has, let's say, 100 messages in between the agent and the user, um, what about the memory?

**[58:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3508s)** Do, do we retain the context for the message one versus the message 90th message? Or how does this all play out? Do we score the entire conversation versus each turn?

**[58:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3518s)** With the multi-turn extra messages approach, you're providing everything at once to the LLM, so it's one LLM call. So yeah, you would need to comply with the context window of the model that you're working with.

**[58:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3529s)** Uh, the agent feature, though, each prompt is its own LLM call.

**[58:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3535s)** I think maybe just speaking also more generally, um, if I come back over here, I just wanted to highlight something 'cause I think it's relevant to the question.

**[59:06](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3546s)** Um, do, do you, do you evaluate sort of like the, the individual turns? Um, to me, like, it, it's always, like, somewhat dependent, but if I look at these logs here, uh, this is sort of like this, uh, this application where there's multiple steps that have to be taken for the user to get the, the output that

**[59:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3564s)** it needs. So you can see here, uh, that the first step is actually rephrasing a question, right? So there's actually this chat history that is needed and then the, the most recent input, and we need to be able to rephrase that question into something that the user actually means.

**[59:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3578s)** And if the, uh, the rephraser here, the task that we have for this, falls down, it means the rest of the, the application is gonna fall down. So I think one of the, the things that becomes really powerful here is the ability to actually score these individual calls as they're happening.

**[59:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3593s)** So I have a rephrased question. From there, I'm gonna determine the intent. But if I scroll down a little bit further, I can actually create scores for those individual spans, so I can understand the...

**[1:00:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3605s)** Like, the, the application has all of these different steps. I wanna make sure that, like, if something does not work, if the output doesn't match what I would expect, I need to be able to go back through there and figure out where it fell down.

**[1:00:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3617s)** I don't know if that helps at all, but-

**[1:00:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3618s)** Almost like a session trace then, right?

**[1:00:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3620s)** Yeah.

**[1:00:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3620s)** You're going back to the session and seeing what happened and where does this fall through the cracks.

**[1:00:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3624s)** Yeah. Yeah. And then you're able to configure scores for these individual spans that are created.

**[1:00:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3632s)** Um, does Braintrust support, uh, evaluating speech-to-speech models, like for real-time or Gemini multimodal, like, multimodal evaluations, voice, etc.?

**[1:00:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3646s)** Yeah, that's a good question. We have a cookbook about evaluating a voice agent that you should check out. Uh, it would be through the SDK.

**[1:00:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3654s)** Yeah. Any questions?

**[1:01:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3660s)** Cool.

**[1:01:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3661s)** Are you guys able to follow along in the activity? Like, the internet's working, everything's okay?

**[1:01:06](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3666s)** Sorta, kinda.

**[1:01:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3667s)** Sort of. [laughs] Yeah.

**[1:01:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3672s)** Do you, do you guys offer Braintrust as for on-prem installation?

**[1:01:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3678s)** We have a hybrid deployment, so we would manage the control plane, you would manage the data plane. Everything meets in the browser, similar to the Databricks model. So yes, our response is, is you would have the data fully in your VPC.

**[1:01:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3705s)** Yes, question over here?

**[1:01:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3706s)** There's a lot of similarities with LangSmith. Uh, how do you compete or not compete, but how are you different from LangSmith? I know you have more features it seems.

**[1:01:57](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3717s)** Yeah, that's a good question. So the, uh, the question is how do we compare to LangSmith since we're both in the eval space? And, you know, I think you're right in that we're do very similar things, and maybe if you're looking from a distance, it looks like it's the same.

**[1:02:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3732s)** But up close, what we hear is that our UI/UX is more intuitive, cleaner, easier to work with, and, uh, crucially, the, the performance and scale of Braintrust is unmatched due to our underlying, uh, infrastructure.

**[1:02:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3746s)** Brainstore was actually developed in-house, and it was only possible because of the technical team, um, especially Ankur and the founding engineers that have, you know, deep database knowledge from working at SingleStore, MemSQL and having built many databases before.

**[1:02:42](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3762s)** Uh, so they were able to increase the, the full-text search capabilities and yeah.

**[1:02:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3774s)** Cool. So finished with activity one. Again, this will be available for you guys to, to do at your own pace at home whenever you want. Uh, there's also a, a free tier available for, uh, Braintrust, so you'll-- you have still a bunch of credits to use.

**[1:03:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3789s)** So moving into the second lecture. So now doing the same thing that we did, uh, via the, the SDK. So we got to see a little bit of the code, right?

**[1:03:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3798s)** We cloned the repo. Uh, we s- uh, pushed the prompts, the scores into the Braintrust, so we could use them in the playground. Uh, but here we'll actually do an experiment via code.

**[1:03:30](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3810s)** Uh, so just wanted to quickly go over high level how this works. Uh, so you know, the, the top row we went through. Uh, you didn't really get to see the assets defined in code, uh, but we talked through the Braintrust push and then how they ended up in the Braintrust library.

**[1:03:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3826s)** So the second row is what we'll go over now, where you're defining the evals in the code. You're running a Braintrust eval command. This can occur via the CLI or in a CI pipeline.

**[1:03:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3838s)** That's very common, right? So when you're trying to, to open a PR and merge it into main, you would trigger this eval process, and then all the experiments would appear in Braintrust.

**[1:04:10](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3850s)** Uh, and you know, Sarah was mentioning that they have their own process that looks at those experiment scores, summarizes them with an LLM, and then writes a report. Uh, so you can get creative with this pipeline.

**[1:04:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3864s)** So pushing to Braintrust, very similar, right? The, the key here is defining the assets as code. Uh, so you would just follow the pattern, uh, to the right here, project.prompts.create, or it would be project.scores.create.

**[1:04:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3878s)** And then you would just define, uh, what would appear in Braintrust and, and this could be used in production. Uh, you could, you know, a lot of people will either push their prompts into Braintrust or pull them.

**[1:04:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3889s)** Uh, really, the, the prompt management style is up to you.

**[1:04:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3893s)** But it's, it is really helpful to have that, uh, source-controlled prompt versioning in place. Uh, depends if you wanna go push or pull.

**[1:05:06](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3906s)** Running an eval via the S-SDK is very similar to what we saw in the UI. You need the three things again, right? So you need a task, a dataset, and one or more scores.

**[1:05:15](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3915s)** Uh, so we'll show you what that looks like in the actual code, and then we'll, we'll run the command and we'll, and we'll see what that looks like in the, in the UI.

**[1:05:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3924s)** And then we'll come back and, and do some of the logging day two, uh, moving into production stuff.

**[1:05:34](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3934s)** Cool. Um, back to the guide here. Uh, if you're looking on activity two, uh, we'll start again with just kind of understanding what we have within the code base, and then we'll actually run some evals.

**[1:05:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3945s)** You'll, you'll, again, like Carlos mentioned, you'll see some similarities with what we did within the platform, but now we're just kind of strictly within the code. Again, just trying to like hammer home here there, there's like multiple ways to actually, uh, interact with the Braintrust platform, uh, trying to meet you all where you want to be.

**[1:06:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3961s)** Uh, but if I come over to the code base, uh, again, this is where the resources.ts, this is where all of this will be defined, all of our pro- uh, prompts, scores and such.

**[1:06:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3973s)** Uh, I have this eval folder. Uh, I'm gonna open up my changelog.eval.ts. One thing to kind of highlight here, um, if you, uh, if you name your files with that .eval.ts and then you pass just a folder, we can pick up all of those evals a-and run those within the platform.

**[1:06:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=3991s)** But, uh, let me open this up a little bit. So this is really all we're doing, right? So we have this eval, right, which is coming from the Braintrust SDK.

**[1:06:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4001s)** Here's our dataset that we've created. Uh, the task that, um, you know, that lives over, uh, here from, uh, from Braintrust. And this is really like, again, all we're doing from the, the repo side to run evals within the platform.

**[1:06:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4018s)** So I'll clear this and then run pnpm eval Uh, this is again just another command that is, uh, unique to this repo. All we're doing under the hood is running this braintrust eval and then giving it the name of this file.

**[1:07:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4032s)** But you can actually see the experiments, uh, running right now within the platform. Here is the link that you can go out to, and this should look very similar to what you just saw when we ran the experiments within the, the UI specifically.

**[1:07:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4046s)** But, but now again, this, this becomes, uh, part of the, uh, the history of our experiments for this particular feature and can track this over time, but now we are kind of strictly within the code while we are, while we are running this.

**[1:07:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4067s)** Um, maybe just a-another thing to kind of highlight, I, I think I did last time, but I didn't really, um, pull anything in here, is, is different ways in which we can start to, um, compare this.

**[1:07:59](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4079s)** So, uh, maybe we're, we're really worried about sort of like the, the duration or we are worried about sort of the, the number of, um, completion tokens. There are different ways in which we can start to view the, the data here.

**[1:08:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4093s)** Uh, again, I didn't change-- Or actually, I did change the model, right? This is another way in which we can start to, uh, understand the, the scores for the particular model.

**[1:08:21](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4101s)** But again, like, this all just happened via, via code, uh, some simple commands that, that we just, uh, wrote on our command line a-and pushed that into the Braintrust platform.

**[1:08:36](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4116s)** Cool. Any questions about running evals with the SDK and that Eval, uh, class that we showed and the Braintrust Eval command?

**[1:08:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4127s)** Yeah.

**[1:08:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4128s)** Just wanted to confirm with you, uh, like there is, uh, image like, like vision models and stuff. Does that work with the UI or is that only SDK?

**[1:08:59](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4139s)** Yeah, that should work with the UI images, yeah.

**[1:09:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4141s)** And can I do non-LLM like models? Like if I have like a mo- like a grounding model as part of my pipeline?

**[1:09:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4151s)** Yeah, that's a good question. Um, I'm not sure if it will let you add it as a custom model. Um,

**[1:09:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4160s)** yeah, I can't-- I, I would say go try it and see and, and if there's any issues, we have a Discord channel and, you know, we could add it to see if more people want that feature.

**[1:09:30](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4170s)** Sure.

**[1:09:30](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4170s)** Yeah.

**[1:09:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4171s)** Thank you.

**[1:09:36](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4176s)** Yeah. Yes.

**[1:09:36](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4176s)** Python-based SDK?

**[1:09:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4178s)** Yeah, we have a Python and TypeScript-based SDK, and then we have some additional ones in, in other languages like, like Java or Kotlin that, um, Ruby that are created with Stainless, so they're just wrappers of the API.

**[1:09:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4194s)** We're, uh, creating a Go SDK as well.

**[1:10:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4203s)** Great. Any other questions about activity two? Uh, ready to move into, uh, production and we can talk about logging.

**[1:10:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4214s)** All right. Let's do it. So why should you even set up logging? Well, you know, there's a few reasons here. Uh, the main reason is to measure the quality of your live traffic.

**[1:10:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4224s)** Uh, so this will allow you to, to set up alerts, if you'd like, of when it starts to dip, right? If you're putting out less than your best work and users are noticing, maybe they're providing feedback or, you know, maybe they, um, you know, the scores that you have o-on those specific logs are just dipping, uh, you

**[1:10:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4245s)** can notify the right teams. You can debug, troubleshoot a lot faster by having that visibility into all of the functions that are running, all of the, the LLM calls going back and forth.

**[1:10:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4256s)** Um, and crucially, you can close the feedback loop. So you can capture the feedback and, you know, we hear a lot of customers that are doing that, uh, but they're not implementing it into their, uh, iteration process.

**[1:11:08](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4268s)** They're not changing the prompts or, or, uh, adding it to datasets and, and closing that loop, so this can really help you do that.

**[1:11:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4277s)** So what does logging into Braintrust, uh, look like? Uh, we have a very easy path, which is wrapping your LLM client. Uh, so y- if you're using OpenAI, uh, you can just use the, the wrapOpenAI function around it.

**[1:11:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4291s)** Uh, if you're using the Vercel AI SDK, we have a very similar thing. So this is essentially like one line of code and then now everything is, is getting tracked, all your metrics, right, the, the amount of tokens, your latency, uh, all the cost, all of that is getting populated in, in Braintrust.

**[1:11:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4308s)** Uh, you can also trace arbitrary functions. We have the same sort of wrapping approach where you, you d- use a traced decorator or wrapTraced, and it will, uh, track everything occurring within that function.

**[1:12:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4320s)** If you wanna be more specific or more granular or have more flexibility, you can also do that. We integrate with OTel, and we have a span.log support, which can allow you to add any additional information, metadata that you wanna track, uh, and add it to, to that interaction.

**[1:12:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4337s)** And initializing the logger, right? That's important 'cause it tracks which project you want this to be synced to, and it authenticates you into Braintrust. So that's part of the process.

**[1:12:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4345s)** And, uh, in the code repo that you clone, you'll see that if you go to the, uh, generate/route.ts, you'll be able to see all of these, uh, steps, uh, in the code and, and understand what's needed to, to get it into Braintrust.

**[1:12:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4363s)** So now that you have the logging and real user traffic entering Braintrust, you wanna have that, uh, assurance of quality or you wanna have that visibility into, into quality of responses, and a great way of doing that is through online scoring.

**[1:12:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4378s)** Uh, so this is going to use the scores from your playground or from your experiments, right, from your offline evals and bringing them into that production environment, into that live traffic and, uh, giving you scores that you can then use to, to filter down the logs, grab the, you know, underperforming use cases and add them to a

**[1:13:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4398s)** dataset, keep iterating, keep improving.

**[1:13:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4402s)** You can also do some A/B testing, right? You, you tag, uh, certain, uh, logs in different ways, and you can compare the online scores, uh, for each one of those.

**[1:13:34](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4414s)** So we'll show you in the activity how you can, uh, set up s- online scoring rules and, uh, which spans you can, uh, enforce them to be on and, uh, the sample size.

**[1:13:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4425s)** So you could choose to, to online score 100% of the logs or 1%. It's up to you. We do recommend for you to start with a low sampling rate, uh, and then work your way up as you trust the metrics more and more.

**[1:14:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4440s)** Uh, so this is a bit of the process, and then Doug here will show you in the platform how you can go about creating the, the rule.

**[1:14:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4453s)** So once you have online scoring set up, it's really helpful to have one-click lenses of what matters to you or to your team, so you can think-- You know, if you've used Notion, you've probably realized that they have, uh, views, right?

**[1:14:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4467s)** You can customize the filters, save it to a view. Same idea in Braintrust. Uh, you can filter, sort, do whatever you want, save it to the view. It'll, uh, retain that, those settings, and then your team can just use that.

**[1:14:39](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4479s)** So it's a great way of moving quickly, defining, uh, the, the filters that matter to you.

**[1:14:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4487s)** Great. So now back to the platform, back to the repo, and go over logging and online scoring.

**[1:14:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4494s)** Awesome. Let's, uh, let's configure some, uh, some online scoring. [clears throat]

**[1:15:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4501s)** All right. Uh, before, before we do that, obviously, we need to, like, get some, some logs into our Braintrust project. Uh, to do that, we'll come back to our application, and we're gonna spin this up.

**[1:15:10](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4510s)** So I'm gonna run pnpm dev, and this is gonna run this, uh, localhost three thousand. So again, the, the use case that we're building for is that, that change log generator.

**[1:15:21](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4521s)** Uh, the idea here is you, you provided that GitHub URL, and we're gonna give you, um, you know, the, the LLM will give you the summary of those commits and then maybe categorize them into different, uh, different categories.

**[1:15:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4531s)** So, uh, I'll click that. This should go through the process. Actually, while it does that, let me come back here just to kind of, um, highlight where this is all happening.

**[1:15:40](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4540s)** So, uh, just kind of connecting what, what Carlos was talking about, like how we can start to instrument our application. There's a few different things here, right? We have our, uh, Braintrust SDK from-- or for TypeScript, obviously, and we're gonna wrapAISDKModel.

**[1:15:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4556s)** Uh, so this is really gonna give us a lot of, uh, goodness out of the box, uh, being able to understand, like, uh, the, the metrics, right? What are the, the completion tokens?

**[1:16:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4564s)** What is the cost? All of that stuff happens simply by just wrapping your, uh, the, the LLM client with that. Uh, that's again, like, really the, the easy way to do it.

**[1:16:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4573s)** Then there's, uh, being able to, like, m- uh, you know, instrument your application with a little bit more granularity. And so, uh, maybe you wanna use this trace function from the logger to actually be able to specify what that input is, what that output should be, and then add some metadata.

**[1:16:29](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4589s)** The reason you might want to do something like this is now this maps to the, the data structure, right? That becomes really powerful to set up those scores against, right?

**[1:16:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4597s)** So we start with something that's very basic, where we get something very easy out of the box, and then we can go down to the, the actual like, you know, the individual tool calls, if you will, uh, and then actually create the inputs and outputs for that so that we can then create scores on top of those.

**[1:16:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4614s)** Uh, back to the application here. Right here is the, you know, essentially the response from the large language model. Uh, coming back into Braintrust,

**[1:17:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4624s)** we should now see a, a log. And then this is essentially what just happened, right? Because of what we configured with that wrapAISDKModel, uh, as well as the, the different logs that we had set up, right?

**[1:17:15](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4635s)** So there's this top level. Uh, think of this as a, as a trace, and all of these, uh, sort of under the hood or underneath it are the individual spans that we actually wanna understand.

**[1:17:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4644s)** This a- this allows us the visibility into the multiple steps that the application will take and allows us, uh, like I s- like I, uh, s- showed you in that previous example, to create scores for these individual spans as well.

**[1:17:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4657s)** Uh, but you can see here, right at the top level, Generate request. Here is my input, right? What are my commits for this repo? Here's the URL, and then here is the output.

**[1:17:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4667s)** But then being able to drill down into these individual things, right? So what are my commits? What are my-- what is my latest relea-- excuse me, release. Uh, and then again, being able to, uh, to drill down into these becomes really beneficial as we start to need to understand how our application is performing.

**[1:18:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4684s)** From there, right, just gonna come back here. Uh, we now want to s- maybe set up some online scoring. So, uh, we walked through both, uh, within the platform running experiments.

**[1:18:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4693s)** Wa-walked through the SD-SDK running experiments as well. This is pre-production, right? This is, uh, now when we have our logs running in production, we wanna understand how our application is performing, uh, relevant or, excuse me, uh, relative to the scores that we've already configured.

**[1:18:30](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4710s)** So I'm gonna come back into Braintrust, click on the Settings, and then the...

**[1:18:39](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4719s)** Where am I? Excuse me. Just Configuration over here on the left, and then Online scoring.

**[1:18:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4735s)** So this is where we can now create the rule. Uh, let's say this is...

**[1:19:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4743s)** Um, this will allow you s-to select the different scores that you've configured within your project. Now, uh, I could select all of these, or maybe I have, like in that example, uh, that I showed to you previously, I really just wanna apply this to a particular, uh, span, right?

**[1:19:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4758s)** And this allows you to get very granular. Uh, right now we'll just configure all of these for the, the overall trace, and we'll do it for 100% of the, uh, the samples.

**[1:19:29](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4769s)** Oh. Okay. So now when we come back to our application,

**[1:19:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4785s)** and when we generate this, we'll have the same sort of workflow, right? We're gonna generate this. Uh, the, the logs will look the exact same as they did previously, but now we are gonna score this.

**[1:19:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4794s)** Uh, we're gonna understand the things that are happening with- within production. How does this output fare to the, the scores that we've, um, uh, configured for this particular task?

**[1:20:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4805s)** This allows us to understand, we could even create automation rules here, so maybe a score drops below fifty percent. Whatever it is, we can now create sort of an automation that allows us to understand, uh, when something like that happens.

**[1:20:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4820s)** So you could see here, uh, we have, uh, our scores ran. Again, you can, you can drill down into these things, uh, and you can see, you know, what is the rationale for that particular score in that instance.

**[1:20:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4837s)** Um, maybe the other thing here, and then because we had, uh, some good outputs, but this is where, like, we would wanna think about, um, how do we give users the ability to, to traverse through these logs in a really, uh, scoped-down way.

**[1:20:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4852s)** Uh, this is where what Carlos was talking about with, with views. And so maybe it's being able to understand, um, let's-- if I open this up and I create a filter on my completeness score, and I'm just gonna modify this slightly.

**[1:21:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4862s)** I'll say less than, uh, fifty percent. This now can become a view that I save, uh, to

**[1:21:12](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4872s)** this project. And now it becomes really easy for somebody to come through and look through these logs, and they can start to understand the inputs and the outputs. And if, if it makes sense, we can add these spans to the dataset.

**[1:21:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4886s)** That's another thing that, uh, I think when you think about, like, the, the, the, the sort of feedback loop, uh, that we need here, we were- we're kind of like, uh, in pre-prod, right?

**[1:21:35](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4895s)** Where we're developing, uh, evals in the UI or, uh, in our code base. We push it into production. How do we create that flywheel effect from those two different places?

**[1:21:44](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4904s)** This is part of it, right? Being able to, uh, enable sort of like the, the humans, uh, looking at these things, and then being able to add those really unique or relevant spans to the existing datasets or even creating net new datasets from them.

**[1:22:02](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4922s)** Cool. That's, uh, activity three. Questions?

**[1:22:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4925s)** Yes. Can you aggregate those scores?

**[1:22:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4929s)** Aggregate-

**[1:22:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4929s)** Like average or...

**[1:22:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4933s)** If you go to the Settings. Aggregate scores here. So you can do that. So, uh, like... Yeah, you could create a true north, right? And just based on the aggregate score, decide if it's improving or regressing.

**[1:22:31](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4951s)** So, so the SDK is meant to be pushed to production then to get those data logs?

**[1:22:36](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4956s)** If you wanna do online scoring, you'll need to push scores into Braintrust, right? So that they can then be referenced, 'cause online scoring, if you're using the SaaS model, right, we're running that compute.

**[1:22:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4968s)** We're, we're ex-- you know, we're grading the, the logs.

**[1:22:54](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4974s)** Um, so yeah, I think the-- when you would wanna push to Braintrust is for online scoring. If you have teammates that are using the playground and they want access to the prompts or the tools that you've made in your SDK, that's when it makes sense.

**[1:23:10](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4990s)** Uh, but you don't need to, right? Like, you could still do everything with code and get value from, from Braintrust.

**[1:23:18](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=4998s)** Um, maybe just m- to highlight really quick, um, we also have just sort of scores out of the box that you can, that you can configure. Uh, so if I go to

**[1:23:29](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5009s)** the playground, like if you don't wanna push up certain things. Now, th- there's not as much flexibility in this as, as there are with your custom scores, but there is an autoevals package that is developed internally by us that you can use to, to add to these, uh, these tasks as well, and then you can use,

**[1:23:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5026s)** uh, an online scoring also.

**[1:23:53](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5033s)** Any other questions about logging or online scoring?

**[1:24:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5040s)** Okay, cool. Now we're gonna move into the human section. Human in the loop.

**[1:24:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5047s)** My favorite part. I'm needed. All right. Let's get, let's get into it. So, uh, yeah, it's, it's honestly really helpful for certain companies to implement human in the loop, right?

**[1:24:19](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5059s)** Uh, not all AI mistakes are created equal. Depending on the industry that you're in, like healthcare, finance, or legal tech, a single failure can have, you know, huge, serious consequences.

**[1:24:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5072s)** Uh, so that's where you may want to have and invest more resources in putting humans in front of those AI responses and making sure that they're up to par.

**[1:24:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5083s)** This can be really helpful for catching hallucinations, especially in, uh, specific fields that require specific knowledge, establishing ground truth. So if you're gonna start filling out that expected column in the dataset of ideal outputs or, you know, ideal responses, it may be helpful to have a human help create that.

**[1:25:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5101s)** Uh, and, um, you know, you also w- wanna capture user feedback and make sure that that's being incorporated in your feedback loop and, and, uh, being used in,

**[1:25:13](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5113s)** in the prompt iteration. So this is great for quality, reliability, providing that ground truth, and aligning with what human, uh, humans need i- in specific areas where the, the LLM just doesn't have as much, uh, visibility.

**[1:25:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5133s)** There are two types of human-in-the-loop that we're gonna cover. Human review, uh, so this is a, an annotator and a subject matter expert that's gonna come into Braintrust. They're gonna manually label a specific dataset or a specific log, right?

**[1:25:47](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5147s)** They'll score it or they'll audit outputs. Uh, and this is really useful for, uh, ground truth to the dataset. Uh, they can audit certain edge cases, and they can also help, uh, an, uh, eval the LLM as a judge.

**[1:26:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5161s)** So based on what that human annotator determined was a good response, you could train the LLM as a judge to also label it the same.

**[1:26:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5171s)** And then for user feedback, that's, you know, closing the feedback loop. You're incorporating what your real users are thinking. If they keep thumbs downing a certain edge case, you can incorporate that feedback and add it into a specific dataset, you know.

**[1:26:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5185s)** And that is then used to, to help improve, uh, that s- that problem that you're dealing with.

**[1:26:34](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5194s)** So that's it. You know, now we're gonna jump back in and show you how you can enable user feedback and set up human review. And at the end, we'll, we'll do some questions.

**[1:26:44](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5204s)** Uh, we also have a bonus lecture and activity about remote evals that if you stick around, we'll probably have time to get to.

**[1:26:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5215s)** Cool. Uh, let's jump into activity four. Obviously, we're gonna look at, uh, user feedback and human review, the c- the sort of like two different, uh, routes here with human-in-the-loop.

**[1:27:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5225s)** Maybe to give a little, uh, background here or just to give you, uh, show you where some of this is happening,

**[1:27:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5231s)** uh, if you look at api/feedback/route.ts, the, the one thing I'll highlight is this log feedback. So this is really all the, like, what we need on the Braintrust side, again, using the, the Braintrust, uh, SDK.

**[1:27:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5245s)** Uh, we know of the span that we wanna log this to from, uh, the current span that we are in. This is the user feedback score, right? So this is, like, essentially what we're calling it, user_feedback, and then the score.

**[1:27:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5258s)** In our case, it's really just gonna be a thumbs up or thumbs down, so a zero or a one. We also optionally have the ability to add a comment.

**[1:27:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5265s)** So if the user, uh, like your application has the ability for the user to define, uh, you know, free text, you can also put that in here as well, and then also, of course, using metadata.

**[1:27:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5276s)** Metadata is-- becomes really powerful from the filtering aspect. Uh, so, like, we can use this within our custom views to filter on these different metadata, uh, keys.

**[1:28:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5289s)** Uh, coming back to the app, and you may have seen this, uh, at the bottom when we ran this last time,

**[1:28:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5296s)** um, but we have at the bottom the, the thumbs up and the thumbs down. Uh, this will allow, uh, the application here to, to log this particular user's feedback.

**[1:28:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5306s)** So based on what they think, we can, you know, obviously do a thumbs up.

**[1:28:32](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5312s)** We can submit with comment. And now if we go back into the Braintrust application, we have that net new log. We have, uh, over here on the right, we have our comment from the user, and then we should see a net new column here within our, uh, within our logs for that user feedback.

**[1:28:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5329s)** But again, as, as Carlos pointed out, we can now use this in a lot of different ways to help augment the, the workflows that we've already created. This can help, um, you know, create custom views on top of this.

**[1:29:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5340s)** This can now, uh, feed into a workflow for our, like, human annotators to understand what that user feedback is and whether or not we should incorporate it into other datasets.

**[1:29:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5349s)** Again, being able to click here, add a span to a dataset, and so on.

**[1:29:15](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5355s)** Uh, that's the, the sort of user feedback route. Um, the other one is the, the human review. So back in our configuration pane over here,

**[1:29:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5368s)** uh, we have the ability to create different human review scores. So again, this will be a little bit more specific to, uh, your, your use case and what you want your, uh, humans to, to review or the scores that they should, they should create.

**[1:29:40](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5380s)** Uh, it could be a, an option, it could be a slider, or it could be sort of free-form, uh, text.

**[1:29:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5388s)** Um, so we could say something like, "What's a, a better score?" Uh, and then give it sort of an option, you know, uh, thumbs up

**[1:30:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5400s)** and thumbs down. So sort of like, uh, the, the human now can sort of look at what the output was and give their own sort of, uh, thumbs up, thumb down of this.

**[1:30:10](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5410s)** And now if you come back into the logs UI, uh, users have a different-- uh, users that are doing human review can have a different, uh, interface into those logs where maybe something like this is a little bit too much for what they're, what they're trying to do.

**[1:30:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5426s)** Let's give them a little bit more pared down, uh, look at the, um, at the inputs and outputs of this particular span. And then they have the different scores that we've configured over here, right?

**[1:30:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5437s)** And so maybe this is a thumbs up. They'll go through, and they can do that review. Again, this now, uh, can add to that, that sort of flywheel effect that we need to create to build this, this GenI- GenAI app.

**[1:30:51](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5451s)** Um, of course, yeah, I think I mentioned this a, a few different times, but being able to now, uh, add some of these spans to the, the dataset, uh, we can do that, uh, here as well.

**[1:31:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5467s)** So now we, we should have, you know, uh, if you look at the, the sample data, we had seven rows. Through this process, we've added two net new rows to this dataset.

**[1:31:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5476s)** This now can help our offline evals and really create a, a rigorous sort of, uh, workflow to building a robust AI app.

**[1:31:28](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5488s)** Cool. Uh, any, any questions?

**[1:31:30](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5490s)** Yes. So those human evaluators, they have to have their own-

**[1:31:35](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5495s)** Yes.

**[1:31:36](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5496s)** Yeah, but how do you sh- how will they see those, uh, evals that they need to evaluate?

**[1:31:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5503s)** Yeah. So you can add them to the specific project that you would want them to, to annotate. You could assign them. Uh, so we have the ability to add comments under specific-- under datasets, under experiments, or a specific trace.

**[1:31:59](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5519s)** You would tag them in something that you would want them to see. We have sometimes, you know, you'll create an experiment, and you'll assign it to a specific annotator, and they'll go in and fill out everything, uh, in that experiment or in a dataset.

**[1:32:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5534s)** Yeah.

**[1:32:14](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5534s)** But the f- uh, sorry. The first one is developed by the client, though, right? 'Cause it's shown in that webpage where you have thumbs down and thumbs up.

**[1:32:23](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5543s)** Yeah. So the actual op-- like, the text box that you want them to fill out or, you know, the, the categories that you want them to thumbs up or thumbs down, you would define initially, and then you would let them go in and, and they would say, "Okay, based on completeness, I would give this a thumbs down,"

**[1:32:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5561s)** or, you know, uh, "What w- what is the ideal output? Let me use this text box and, and type it all out." Uh, so, so yeah, you would essentially create the form that they would then go and fill out.

**[1:32:56](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5576s)** Any other questions? Yeah.

**[1:33:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5581s)** Um, this isn't so much about the human evals, but I saw on your documentation that you support, like, writing tools and uploading those as well and kinda like injecting those in your, um, in like the evaluation prompt, right?

**[1:33:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5596s)** Um, is there a way to like version the tools as well? Because like tools will also like continue to over time, and so, like, how can we keep track of that as well in the system?

**[1:33:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5605s)** Yeah, that's a good question. Yeah, I believe it supports versioning. Um,

**[1:33:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5613s)** I guess this project doesn't have any tools.

**[1:33:35](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5615s)** No.

**[1:33:41](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5621s)** I'm gonna give you a soft like, yes, it should be versioned. Same with the prompts and, and scores. Like, they all-- At the very bottom, if you create a tool and add a new version of it, at the very bottom...

**[1:33:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5632s)** W-we can show you with the prompts, potentially if...

**[1:33:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5638s)** Yeah, so at the very bottom, we see this one version that was initially created, but if we were to go in and make a change,

**[1:34:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5649s)** save version, now we'd have that new version. So I, I believe the same thing would happen with the tools.

**[1:34:15](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5655s)** So like you would like add a tool to this, and that would just be like a new version of the eval?

**[1:34:20](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5660s)** Yeah, yeah, exactly. Y-yeah, if you were to add a tool or change the prompt at all, it would be a new version of the prompt. You'd save it. It would now appear at the bottom.

**[1:34:29](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5669s)** And your question was specifically like in tools, right? Like, if you change a tool, would it be versioned?

**[1:34:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5673s)** Yeah, I guess-

**[1:34:34](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5674s)** Yeah

**[1:34:34](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5674s)** ... because you have like different... Oh, thanks. [laughs] Um, I guess you have like different prompt versions, and then you have different tool versions, and then you're going to like evaluate those, like mix and match those together, right?

**[1:34:45](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5685s)** To like-

**[1:34:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5686s)** Mm-hmm

**[1:34:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5686s)** ... see which performs the best.

**[1:34:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5689s)** Yeah. So there would be a scenario where the tool doesn't change, just the version that you're using and the prompt changes, and how would you then version the prompt?

**[1:34:58](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5698s)** Right.

**[1:34:59](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5699s)** Yeah. That's an interesting scenario. I, I think we version it correctly today, but if there's any issues, you know, the, the SE team is here to help, so feel free to, to reach out.

**[1:35:10](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5710s)** Great. Thank you.

**[1:35:11](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5711s)** Yeah. Any other questions? Human in the loop?

**[1:35:21](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5721s)** Okay, cool. All right, so now we're into the bonus session, I believe. Oh, not this one, I guess. Let's see.

**[1:35:35](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5735s)** No bonus for you guys. [laughs] No, uh, this one has it.

**[1:35:44](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5744s)** And it's... Oh my God. [laughs] Okay, we can just do it this way.

**[1:35:59](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5759s)** All right, so the new bonus session. Look at this. Extending playgrounds with remote evals.

**[1:36:07](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5767s)** So as you've seen, right, the playground can handle one LLM call being made. It can handle multiple LLM calls chained together, right? The agent feature. But if you wanted to have intermediate code steps, uh, in between the prompts, not supported, right?

**[1:36:25](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5785s)** You'd have to go via the SDK. Or if you wanted it to talk to, uh, these external systems that are part of your VPC, that also wouldn't work. Or essentially, if your task gets too complex, it is not-- it doesn't fit into the mold of the playground at the moment.

**[1:36:43](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5803s)** Uh, so that's where Remote Evals comes in. It allows you to expose that local environment that you've set up in your laptop that has all the bells and whistles, has everything that you want set up, uh, you can now make that available in, in the playground.

**[1:37:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5821s)** Uh, so if you have custom internal tooling, intermediate code steps, you know, a dynamic R&D environment that's constantly changing and you don't wanna keep pushing tools or pushing scores, everything into Braintrust, then you can just set up a remote eval and it will become available to anybody in the playground.

**[1:37:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5837s)** Uh, so this is a great way of bridging the gap between very complex technical teams building crazy tasks in the SDK and non-technical people, maybe PMs, SMEs, that still wanna be hands-on, still want to, to iterate on the prompt, change certain parameters, and see how that impacts the scores.

**[1:37:38](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5858s)** Uh, so the remote evals can really help there.

**[1:37:44](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5864s)** So how this works, right? Braintrust will send an eval request to your remote server. This can be localhost, or you can set it up somewhere else. Uh, your server will then run the task and the score logic all locally.

**[1:37:57](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5877s)** So you-- All the intermediate steps, crazy business that you have going on, it'll all work 'cause it's occurring on that server. Same with the scores. You could have crazy complex scores, that would all work as well.

**[1:38:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5889s)** Um, and then it will return the outputs, the scores, metadata to Braintrust, and it'll populate the playground.

**[1:38:19](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5899s)** To start this, it's very simple. You do the same Braintrust eval, and then point to a specific eval.ts file. Uh, the difference is that you use the --dev flag.

**[1:38:30](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5910s)** Uh, so this will start that remote eval server. It will default to localhost, but you, you can change it. Um, and it will allow it to bind to, to all the-- It will allow it to listen to all the network interfaces, so you could access it, uh, via...

**[1:38:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5928s)** Yeah, access remote servers out in the world.

**[1:38:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5932s)** Cool. So now we can get into the activity. We have something to, you know... In-- If you follow along with the activity document, you could set this up yourself.

**[1:39:00](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5940s)** Uh, but if not, we can just show you quickly.

**[1:39:04](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5944s)** All right, let's first look at the, the code. It's gonna look very similar, uh, to what I showed the, the first time. Uh, slightly different prompt. Just trying to layer in a little bit more complexity here within this task.

**[1:39:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5956s)** We now have all these different parameters that we want the user to be able to define and don't yet necessarily have the ability to do that within, uh, or in a great way within, within Braintrust.

**[1:39:27](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5967s)** Again, this can, this can be very, very complex. Uh, whatever sort of like, you know, the, the intermediate steps that you wanna create, uh, certainly allowed here. Um, I'm gonna take down this server and I'm gonna run, uh, this command, pnpm remote eval, which just under the hood is running that Braintrust eval, and it's giving the, the

**[1:39:49](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5989s)** location of that file that we're running the remote eval on.

**[1:39:55](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=5995s)** Back in the Braintrust Playground, this now is exposed as something that we can, um, we can load in here.

**[1:40:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6003s)** So let me remove this. I'll remove this here as well. And now if you look down here, we have this, this other option for remote eval, and this should link out to my changelog generator eval.

**[1:40:17](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6017s)** Here are the different parameter, excuse me, parameters that I'm able to now configure, uh, that I've sort of exposed in that prompt. But again, now think of like the, the more complex type of workflows that, that you may have, uh, within your code base, and you don't, uh, have the ability necessarily to push those into Braintrust.

**[1:40:34](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6034s)** We can still leverage this platform with that existing code base via remote evals, and this sort of like, uh, interaction works very similar to, to what I showed earlier with, uh, the evals locally via the SDK as well as the, the playground.

**[1:40:51](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6051s)** Um, we should... Oh, well, probably have to... Oh, we need to configure that. My scores. Uh, I'll switch this to the grid layout so we can start to see what the, uh, the output is.

**[1:41:03](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6063s)** Uh, but this is how we can really, uh, meet a maybe more technical team with a more complex task, and they're not necessarily wanting to push all of these things into the Braintrust platform, but still leverage it i-in some way.

**[1:41:16](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6076s)** This is how we can sort of, uh, bridge that gap.

**[1:41:22](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6082s)** And grounding this in the Notion use case, they use a lot of services, right? They have a lot of tools that will retrieve different user information, and they run all their evals via the SDK.

**[1:41:37](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6097s)** And if they notice that there's an issue, right, it's underperforming in a certain area, a certain edge case isn't great, maybe they isolate a certain row that they wanna keep rerunning.

**[1:41:48](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6108s)** Currently, they have to go to the SDK and run everything over and over again. Uh, so if they were to use remote evals, they could bring that custom task into the playground, and they could isolate just one row and run it on one specific thing that they're working on.

**[1:42:05](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6125s)** They'd save money, and they'd move faster. Uh, so that's something that we're gonna discuss shortly with them and a lot of our other customers. This is a brand-new feature, and it's something that we've been hearing, um, a lot of excitement around.

**[1:42:19](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6139s)** Uh, so I hope you, you see the vision of where this could be effective. Um,

**[1:42:24](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6144s)** and yeah, feel free to, you know, if you have any questions about remote evals or about anything else in the presentation, we've pretty much reached the end. And thank you for sticking around.

**[1:42:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6153s)** I know it's, uh, been a long day- [chuckles] ... to say the least. [laughing] [clapping]

**[1:42:42](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6162s)** For the remote, do you need to put your IP in public?

**[1:42:46](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6166s)** I'm right here. I'm right here. For the remote, for the re- Hi.

**[1:42:52](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6172s)** Yeah, it's okay. For the remote, uh, call, do you need your IP address publicly available so Braintrust can hit it or?

**[1:43:01](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6181s)** Uh, yes. Or you can use localhost. Um, so I mean, I guess, yeah.

**[1:43:09](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6189s)** I, I can't imagine. Like, if, if it's, uh, private, then Braintrust wouldn't be able to, to connect to it.

**[1:43:15](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6195s)** Okay. All right.

**[1:43:26](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6206s)** Any other questions? Great. Well, thanks everyone.

**[1:43:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6213s)** Thanks all.

**[1:43:33](https://www.youtube.com/watch?v=6YdPI9YbjbI&t=6213s)** Hope you have a, a good night, and we'll see you, uh, tomorrow, day two. [upbeat music]
