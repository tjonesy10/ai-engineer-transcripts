---
title: "Lessons From A Year Building With LLMs"
video_id: "qBHfQT3YtyY"
url: "https://www.youtube.com/watch?v=qBHfQT3YtyY"
upload_date: "2024-07-19"
date_precision: "exact"
duration: "35:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5614
---

# Lessons From A Year Building With LLMs

[Watch on YouTube](https://www.youtube.com/watch?v=qBHfQT3YtyY) · uploaded 2024-07-19 · 35:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/qBHfQT3YtyY-what-we-learned-from-year-building-llms))

## Transcript

**[00:00](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=0s)** [upbeat music] You're about to experience something of a strange talk, and not just because Bryan and I are strange, but because something kind of strange happened.

**[00:24](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=24s)** Over the last year, a bunch of us were posting things on Twitter. We were, uh, writing blog posts complaining about LLMs. And we formed a little group chat, and we were, you know, continuing to complain about LLMs to each other, uh, and sharing what we were working on when we realized we were all about to write the

**[00:42](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=42s)** exact same blog post: what we learned in the last year. So we, we got together, and we, uh, we turned what was initially a couple of short blog posts into a long whitepaper on O'Reilly, uh, combining our lessons across strategic, operational, and tactical levels of building LLM applications.

**[01:04](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=64s)** And the response to that whitepaper was overwhelmingly positive. We got, uh... We heard from everybody from people who contribute to Postgres to venture capitalists to tool builders saying, "We loved what you wrote in that article."

**[01:21](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=81s)** Um, uh, like, "I've felt that pain, too." And we were invited on the strength of that to give this keynote address. And so we faced a kind of funny challenge, which is part of the appeal of this blog post, uh, of this article, was that the six of us all came together to write it.

**[01:38](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=98s)** As, uh, Scott Conran put it, it was like the, an Avengers team-up. Uh, so we had to figure out a way to deliver, uh, one keynote talk from six people.

**[01:49](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=109s)** Uh, so we, we pulled the Avengers together [laughs] for, uh, one night only, uh, to sort of ex- like, deliver some of the most important insights from that 30-page article, uh, to add some of our spicy extra takes that ended up on the cutting room floor, and to respond to the allegations.

**[02:11](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=131s)** I'd like to state unequivocally that we are not, in fact, crypto bros who just found out that GPT-4 was the new Web3. Um, uh, we all trained our first neural networks back when you had to write the gradients by hand.

**[02:27](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=147s)** So, uh, we split the article up into three pieces, so we split the talk into three pieces. First, you're gonna hear from me and Bryan talking about the strategic considerations for building LLM applications.

**[02:38](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=158s)** How do you look to the future? How do you see around corners? How do you make big decisions?

**[02:44](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=164s)** Then we're gonna hand the clickers and the stage over to Hamel Husain and Jason Liu, who are gonna share the operational considerations. How do you put together processes? How do you put together teams?

**[02:57](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=177s)** How do you think about workflows around delivering LLM applications?

**[03:02](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=182s)** And then they will hand over the clickers and the stage to, uh, Shreya Shankar and Eugene Yan, who will talk about the tactical considerations for building LLM applications. What are the specific techniques, tactics, and moves that have stood the test of one year's time for building LLM applications?

**[03:23](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=203s)** All right. So Bryan, how do you build an LLM application without getting outmaneuvered and wasting everybody's time and money?

**[03:31](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=211s)** Ah, yes. Yes. Well, many of you may be thinking that there's really only one way to win in this new, exciting, dynamic, and very scary industry. And that, of course, is to train your own custom model.

**[03:46](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=226s)** Pre-training, fine-tuning, a little RLHF here and there. You better start from scratch, buddy. Eh, not quite. The model is actually not your moat.

**[03:58](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=238s)** For almost no one in this audience, the model is the moat.

**[04:04](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=244s)** You all, as AI engineering devotees, should be building in your zone of genius. You should be leveraging your product expertise or your existing product, maybe you've got one, and you should be finding your niche and digging into that niche, exploiting it.

**[04:25](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=265s)** You should be building what the model providers are not.

**[04:29](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=269s)** There's a high likelihood that the model providers have to build a lot of things for all of their customers. Don't waste your calories on building these things. The Sam Altman phrase of steamrolling is appropriate here.

**[04:44](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=284s)** And you should be treating the models like any other SaaS product. You should be quickly dropping them when there's a competitor that's clearly better. No offense to GPT-4o, but Sonnet 3.5 looking, looking pretty sharp. [laughs]

**[05:02](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=302s)** It's important to keep in mind that a model with high MMLU scores, that's not a product. 87% on SpiderSQL, that doesn't automate all data requests or even 87% of them.

**[05:16](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=316s)** You can't sell HumanEval pass at 67. At least my GTM team doesn't know how.

**[05:24](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=324s)** An excellent LLM-powered application is an excellent product.

**[05:30](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=330s)** It's well-designed. It solves a job to be done.

**[05:36](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=336s)** And it enhances your user. Why are we so excited about AI? Human enhancement.

**[05:45](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=345s)** So what should you build, if not all these things?

**[05:50](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=350s)** Things that generalize to smarter and faster models.

**[05:55](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=355s)** Things that help you maintain your product's quality bar under uncertainty.

**[06:02](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=362s)** And things that help you continuously improve.

**[06:06](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=366s)** Whoa, Bryan. Continuous improvement. That's, uh, that's my trigger phrase. [laughs]

**[06:14](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=374s)** The idea of continuous improvement has been brought to the world of LLM applications by, like, this shift in focus that we've all felt since the previous AI engineer summit to focus on evaluation and data.

**[06:32](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=392s)** It's nicely synecdochized by this diagram from our co-author Hamel Husain showing this virtuous cycle of improvement. It has evals and data at the center, but the core reason to create those evals, the core reason to collect that data, is to drive forward this loop of continuous improvement.

**[06:52](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=412s)** And despite what your expensive consultants or, uh, your... the, many of the, uh, LinkedInfluencers posting about LLM apps might say, this is not actually the first time that engineers have tried to tame a complex system and make it useful and valuable.

**[07:11](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=431s)** This same loop of iterative improvement was also at the core of MLOps at the operationalization of machine learning models before LLMs. This figure from our co-author Shreya Shankar's paper, uh, had that same loop of iterative improvement centered also on evaluation and on data collection.

**[07:34](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=454s)** MLOps was also not the first time that engineers faced this problem, the problem of complexity, the problem of nondeterminism and uncertainty. This-- The DevOps movement that gave MLOps its name also focused on this kind of iterative improvement and on monitoring, uh, information in production to turn into improvements to

**[07:59](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=479s)** products. But dear reader, DevOps was not the first time that engineers tackled this problem of uncertainty

**[08:09](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=489s)** and solved it with iterative improvement. DevOps built on the ideas of the lean startup movement, uh, from Eric Ries that s- that was focusing not just on building an application, not just on building an, a machine learning model or an LLM agent, but on building the entire business.

**[08:28](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=508s)** And it used this same loop centered on measurement and data, uh, to, to drive the improvement of and building of a business.

**[08:38](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=518s)** This idea itself was not invented in Northern California, despite what, uh, some people might say. It has its roots in the Toyota Production System and in the idea of Kaizen, or continuous improvement.

**[08:53](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=533s)** Genchi Genbutsu is one of the core principles from that movement that we can take forward into the development of LLM applications. It means real things, real places, and at Toyota, that meant sending executives out to factory floors, getting their khakis a bit dirty.

**[09:08](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=548s)** For LLM applications, the equivalent is looking at your data.

**[09:13](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=553s)** Look at-- The, that data is the real information about how your LLM application is delivering value to users. There's nothing that is more valuable than that.

**[09:25](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=565s)** Finally, it's-- there's lots of people selling tools at this conference, including myself. It's easy to get overly excited about the tools and the construction of this iterative loop of improvement and to forget where value actually comes from.

**[09:38](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=578s)** And there's a great pithy, earthy statement from the Toyota Production System from Shigeo Shingo that I really like: "Value is only created when metal gets bent." So we have to make sure that we don't get lost just building our evals and calculating concept drift, and we instead make sure that we continue to get out there and bend

**[09:58](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=598s)** metal and create value for our users.

**[10:01](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=601s)** Not gonna lie, I might have misunderstood earlier when you said, "Let's get bent." Okay. [laughs] So right off the bat, we need to spin that data flywheel, Bob. Oh, wait, sorry.

**[10:11](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=611s)** Wrong, wrong game show. Point is, we need to get this moving. We need to get this in front of users and human beings. We need to express the goals for our system.

**[10:20](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=620s)** And how do we do that? With evals. Remember, evals are not convenient, weird, bespoke, uh, metrics. Evals are objectives. They're what we want our system to do.

**[10:32](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=632s)** Any system for capturing this behavior is good enough. I don't have an evals framework to sell you, but what I do have to sell you is this idea that you should be getting out there.

**[10:44](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=644s)** You should be getting started. But wait, Bryan, I'm really nervous. What if this isn't good enough for my customers? Fear is the mind killer. [laughs]

**[10:56](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=656s)** Put it out there in beta. If it's good enough for these incredible companies like Apple Intelligence, Photoshop, and Hex, that's me, it's good enough for you. You need to collect this data.

**[11:07](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=667s)** You need to put something in the wild. You need to start looking at your user interactions, the real user interactions. LLMs responses deserve human eyes. You can give it some AI eyes too, but definitely look at it with your human eyes.

**[11:25](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=685s)** Binary human feedback is valuable. It's nice to add some rich feedback too. That can be interesting. But start with binaries. And finally, user requests will reveal the PMF opportunities that lie below your product substrate.

**[11:41](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=701s)** Where is your PMF? Everybody wants to know. It's in your user interactions. What are they asking your chatbot that you haven't yet implemented? That's a really nice direction to skate if that's where the puck's going.

**[11:57](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=717s)** And despite the focus on the user interactions that you can have today, the things that you can ship right now, it's important to also think about the future. The best way to predict the future is to look at the past, find people predicting the present, and copy what they did.

**[12:17](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=737s)** In designing the, many of the components of the personal computing revolution, Alan Kay and others at PARC adopted as a core technique projecting Moore's Law out into the future.

**[12:29](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=749s)** They built expensive, unmarketable, slow, and buggy systems themselves so they could experience what it was like and build for that future and it, and create it.

**[12:41](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=761s)** We don't have quite the industrial scaling, uh, information that, uh, that Moore had when he wrote down his predictions, but we do have the beginnings of those same laws.

**[12:54](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=774s)** There's been an order-of-magnitude decrease every twelve to eighteen months at three distinct levels of capability. At the capability of davinci, the original GPT-3 API that brought-- that excited a lot of us about the idea of building on foundation models.

**[13:10](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=790s)** The capabilities of text-davinci-002, the model lineage underlying ChatGPT that brought the rest of the world t-to excitement about this technology, and the latest and greatest level of capabilities with GPT-4 and Sonnet.

**[13:25](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=805s)** In each case, around fifteen months is enough time to drop the cost by an entire order of magnitude. This is faster than Moore's Law.

**[13:35](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=815s)** And so the appropriate way to plan for the future is to think what this implies for what applications that are not economical today will be economical at the time that you need to raise your next round.

**[13:49](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=829s)** Uh, so in twenty twenty-three, it cost about six hundred and twenty-five dollars an hour to run a video game where all the NPCs were powered by a chatbot. That's pretty expensive.

**[14:00](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=840s)** In nineteen eighty, it cost about six dollars an hour to play Pac-Man, inflation adjusted. That suggests that if we just wait for two orders of magnitude reduction or about thirty months from mid twenty twenty-three, it should be possible to deliver a compelling video game experience with chat-chatbot NPCs at about six dollars an hour, and people will probably

**[14:21](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=861s)** pay for it. So you can't sell it now, but you could live it and you can design it, and you can be ready when the time comes.

**[14:30](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=870s)** So that's how to think about the future and how to think strategically when building LLM applications. I'd like to call to the stage my co-authors, Jason Liu and Hamel Husain, to talk about the operational aspects.

**[14:42](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=882s)** Let's give them a hand. [audience applauding]

**[14:48](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=888s)** All right. Thank you, man.

**[14:52](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=892s)** Cool.

**[14:52](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=892s)** All right. So Hamel and I have basically been doing a lot of AI consulting in the past year, right? We've worked with about twenty companies so far, and, you know, we've done something from pre-seed all the way to public companies, and I'm pretty bored of giving generic good advice, especially because there's such a range of operators here.

**[15:10](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=910s)** And so instead, I'm gonna invert. My goal today is to tell you how to ruin your business. [laughing]

**[15:17](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=917s)** First of all, everyone knows that in the gold rush, you sell shovels. And so if you wanna get gold, you gotta buy shovels too, right? You know, if you wanna find more gold, keep buying shovels.

**[15:29](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=929s)** Where do I dig? Keep buying shovels. How do I know when to stop digging? The shovel will tell you. And how do I dig one deep hole versus making investments in a plenty of shallow holes?

**[15:39](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=939s)** Again, the answer is more shovels, clearly, right? And this might be generic, so I'll give you some more specific advice. If your RAG app doesn't work, try a vector database, a different vector database.

**[15:51](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=951s)** If the methodology doesn't work, implement a new paper. And maybe if you update the embedding model, you'll finally find product market fit. [laughing]

**[16:02](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=962s)** Because truth be told, success does not lie in developing expertise or processes. Try more tools. There's no need to balance between exploring and exploiting the mechanisms that work for you.

**[16:14](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=974s)** Change the tools. And the processes and the decision-making frameworks don't matter. The right tool will solve everything.

**[16:23](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=983s)** Number two, find a machine learning engineer who can fine-tune as quickly as possible. A two thousand dollar per month OpenAI bill is very expensive. And instead, hire someone for a quarter of a million dollars, give them one percent of their company to fight CUDA build errors and figure out server cold starts, right?

**[16:41](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1001s)** Because what's the point of growing your company if you're just a wrapper? And if your margins are too low, try fine-tuning. It's much easier than figuring out how to build something worth charging for.

**[16:53](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1013s)** It's really-- I cannot, I cannot reiterate this enough. It's very important to hire a machine learning engineer as quickly as possible, right? Even if you have no data-generating products.

**[17:04](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1024s)** They love fixing Vercel TypeScript build errors. And generally,

**[17:10](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1030s)** if you hire a full stack engineer who's really caught the LLM bug, they, they're gonna lack real experience.

**[17:17](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1037s)** And this is because Python is a dead language, right? Machine learning engineers, research engineers can easily pick up TypeScript, and the ecosystem that exists in Python could be quickly re-implemented in a couple of weekends, right?

**[17:30](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1050s)** The people who wrote Python code over the past ten years doing data analysis, they're gonna easily be able to transition their tools. And if anything, it's really easy to teach things like product sense and data literacy to the JavaScript community.

**[17:45](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1065s)** And most important of all, in order to find this kind of magic talent, we need to create a very catch-all job title. Thus use words like ninja and wizard or data scientist or prompt engineer, or even the AI engineer.

**[18:00](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1080s)** In the past ten years, we've known that this works really well, right? Every time we know exactly who we want, as long as we cast a very wide net of skills, it doesn't really un- matter whether or not we don't know what outcomes we're looking for.

**[18:15](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1095s)** Anyways, to dig me out of this hole, I'll, uh, have Hamel explain and, uh, you know, take a deep breath, think out loud, step by step.

**[18:24](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1104s)** Thank you, Jason. [audience applauding] So that was really good. I mean, let's just step back from the cliff a little bit, and let's kind of linger on the topic of AI engineer.

**[18:40](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1120s)** I heard, heard some booing in the audience. Um, and so I love the term AI engineer. Like much props to Swyx for kind of popularizing this term. Allows us all to get together and have conversations like this.

**[18:53](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1133s)** But I think that there's a misunderstanding of the skills of AI engineer. What is-- what skills you need to be successful, and there's a lot of inflated expectations.

**[19:05](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1145s)** As a founder or engineering leader, the talent is the most important lever that you have.

**[19:11](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1151s)** And so what I'm gonna do is I'm gonna talk about some of the problems and perhaps some solutions when it comes to this talent, uh, misunderstanding.

**[19:21](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1161s)** So just to review, what is an AI engineer? So this is a diagram that everyone has probably seen. Uh, there's a spectrum of skills in the AI space, and there's this API dividing line in the middle.

**[19:33](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1173s)** And kind of to the right of the API dividing line, we have AI engineer. The AI engineer skills are focused on things like chains, agents, tooling, and infra. And conspicuously missing from the AI engineer are tools like evals and data.

**[19:52](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1192s)** And I think a lot of people have taken this diagram too literally and taken it to heart and say, "Hey, we don't really need to know about evals," for example.

**[20:02](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1202s)** The problem is, is that you can go from zero to one really fast. In fact, you can go from zero to one faster than ever before with all the great tools out there just by using vibe checks and implementing the tools that we talked about.

**[20:16](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1216s)** However, without evals, you can't make progress. It quickly leads to stagnation because if you can't measure what you're doing, you can't make your system better, and you can't go beyond zero to one.

**[20:29](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1229s)** So what can we do about this? About this evals skill set and data literacy? So Jason and I have found that you can actually get really good at writing evals and data literacy with just four to six weeks of deliberate practice.

**[20:46](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1246s)** In fact, like very effective. And we think that these skills, evals and data, should be brought more into the core of AI engineer. And it really, it like helps solve this problem, and it's something that we see over and over again.

**[21:00](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1260s)** So the next thing I want to talk about is the AI engineer job title itself. And so vague job titles can be problematic. What we see over and over again in our consulting is that this kind of catch-all role have very inspla- inflated expectations.

**[21:19](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1279s)** Um, this-- anytime anything goes wrong with the AI, people look towards that role to fix it, and sometimes that role doesn't have all the skills they need to move forward.

**[21:28](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1288s)** And we've seen this before with the role of data scientists. Titles and names really matter.

**[21:36](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1296s)** Um, and what I wanna emphasize is I think AI engi-engineer is very aspirational, and you should keep learning, and it's a good thing to strive towards. But you need to have reasonable expectations.

**[21:48](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1308s)** And just to kind of bring it back to data science, we've seen this before in data science as well, where we had kind of a decade ago when this role was coined.

**[22:00](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1320s)** It was a unicorn that had all these skills, software engineering skills, statistics, math, domain expertise. And we found out as an industry that we had to unroll that into many other different roles, such as decision scientists, machine learning engineer, data engineer, so on and so forth.

**[22:17](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1337s)** And I think similar things may be happening with the role of AI engineer, and it's good to keep that in mind. And what I see, or what we both see in consulting, is that it's helpful to be more specific, to be more deliberate about what skills you need and at what time.

**[22:33](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1353s)** And depending on your maturity, it's very helpful to not only specify what the skills are, but what kinds of products you'll be working on. So these are some job titles from GitHub Copilot, um, that kind of are very specific about the skills you need at that time.

**[22:49](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1369s)** And really, it's important to hire the right talent at the right time on the maturity curve. So when you're first starting out, you only need application development, software engineering, and/or AI engineering to go from zero to one.

**[23:02](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1382s)** Then you need platform and data engineering to ca-capture that data. And then only after that, you should hire a machine learning engineer. Do not hire a machine learning engineer without having any data.

**[23:13](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1393s)** But again, you can get a lot more mileage out of your AI engineer with deliberate practice on evals and data. We usually find four to six weeks practice does the job.

**[23:24](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1404s)** So in recap, one of the biggest failure modes is talent. We think the AI engineer is often over-scoped but under-specified, but we can fix that by learning evals. Next, I wanna give it over to Shreya Shankar and Eugene Yan to talk about-- to dive into this evals and data literacy. [audience applauding]

**[23:52](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1432s)** Thanks. Question.

**[23:54](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1434s)** Thank you, Jason. Thank you, Hamel. Next up, Shreya and I are gonna share with you about the tactical aspects of building with LLMs in production, specifically evals, monitoring, and guardrails.

**[24:05](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1445s)** So here's a Hacker News quote: "How important evals are to the team is a differentiator between teams shipping out hot garbage and those building real products." I would agree.

**[24:16](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1456s)** I think here's an example of LLMs-- uh, of Apple's recent LLM, where they shared about how they actually collected seven hundred and fifty summaries of push notification and email sum-summarizations because these are datasets, they are representative of their actual use case.

**[24:32](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1472s)** So how do we build evals for our own products? Well, I think the same thing-- the simple thing is to just make it simpler. For example, if you're trying to extract product attributes from a product description, break it down into title, price, rating, and then you can just simple do-- simply do assertions.

**[24:50](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1490s)** Sim-similarly, for summarization, instead of trying to eval that amorphous blob of a summary, break it down into dimensions such as factual inconsistency, relevance, and informational density. And once you've done that, assertion-based tests can go a long way.

**[25:05](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1505s)** Are we extracting the correct price? Are we extracting the correct title? Or if you're doing natural language to SQL generation, is it using the expected table? Is it using the expected columns?

**[25:15](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1515s)** These are very simple to eval and reiterates what Hamel has mentioned about keeping it simple. Lastly,

**[25:23](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1523s)** assertions can't do everything, but they can only go so far. So therefore, consider evaluator models. May, may be training a classifier for factual inconsistency or reward model for relevance.

**[25:34](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1534s)** This is easier if your evals are classification and regression based. But that said, I don't know how I feel about LLM-as-a-judge.

**[25:41](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1541s)** What do you mean you don't like LLM-as-a-judge? I, I personally am super bullish on LLM-as-a-judge, and I'm curious how many of you are exploring LLM-as-judge or have implemented it.

**[25:56](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1556s)** No.

**[25:56](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1556s)** Yeah. There's a judge right here. You wanna stand up?

**[25:59](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1559s)** No.

**[26:00](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1560s)** Actual ju- uh, LLM judge here. Yeah. Anyways, we're gonna go through some points on what to consider when deploying LLM-as-judge. First of all, there-- it's no brainer. LLM-as-judge is the most easy to prototype.

**[26:14](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1574s)** You just have to write a prompt to check for the criteria or metric that you want, and you can even align this towards your own preferences by providing few shot examples of good and bad for that criteria.

**[26:26](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1586s)** On the other hand, fine-tuned models or LLMs that, you know, you have to collect a lot of data and set up a pipeline to train as your evaluator are not super easy to prototype and have a lot of upfront investment.

**[26:40](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1600s)** Yeah. But that said, LLM-as-a-judge is pretty difficult to align it to your specific criteria in the business. Who here has not had e-- Who here has not had any difficulty aligning the LLM-as-a-judge to your criteria?

**[26:53](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1613s)** No.

**[26:53](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1613s)** Anyone? Okay, we gotta talk later, Shreya. [laughs] Um, I think that if you just have a few hundred to a few thousand samples, it's very easy to fine-tune a simple model who can do it more precisely.

**[27:04](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1624s)** Second, if you wanna do LLM-as-a-judge and have it fairly precise, you sort of need to use chain of thought, and chain of thought is gonna be, I don't know, five to eight seconds long.

**[27:14](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1634s)** On the other hand, if you have a simple classifier or reward model, every request is maybe ten milliseconds long. That's two orders of magnitude lower and would improve throughput.

**[27:26](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1646s)** Next, we wanna think about technical debt. Okay? When we're implementing our validators in production, even if they run asynchronously or they run in the critical path, how much effort do we need to put in to keep these up to date?

**[27:39](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1659s)** With LLM-as-judge, if you don't make sure your few shot examples are dynamic or some way of making sure your judge kind of prompt aligns with your definition of good and bad, then you're toast.

**[27:52](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1672s)** And s- kind of-- The effect is not as pronounced for fine-tuned models, but if you don't continually fine-tune your validators on new data, on new production data, then they will also be susceptible to drift.

**[28:04](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1684s)** So overall, when do you wanna use LLM-as-judge? It's honestly a resources question and where you are in your application development. If you're starting to prototype it, um, you need quick evals with minimal dev effort and need something...

**[28:19](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1699s)** You have low-ish volume of evals, start with LLM-as-a-judge and kind of invest in the infrastructure to align that over time. If you have more resources or you know that your product is gonna be sticky, go for a fine-tuned model.

**[28:34](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1714s)** Next, I'm gonna talk about looking at the data. Eugene mentioned, you know, you should create evals on your custom or bespoke criteria, but how do you know what criteria you want?

**[28:44](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1724s)** Simple answer, look at your data. Great AI researchers, but we changed that to engineers. Great AI engineers look at their data. So how do we do this? The first question actually before how is when do you look at this?

**[28:58](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1738s)** I know people who never look at their data at all or people who look at it initially after deployment. Wrong answer. You wanna look at it regularly. I work with a startup that, you know, whenever they ship a new LLM agent, they create a new Slack channel with all of the agent's outputs that come in real time.

**[29:15](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1755s)** After a couple of weeks, they transition this to kind of daily batch jobs, um, and make sure that, you know, they're not running into errors that they didn't anticipate.

**[29:24](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1764s)** Second thing is what specifically are you looking for? You wanna find slices of the data that are pretty simple or easy to characterize in some way. For example, data that comes from a particular source or data that has a certain keyword or phrase or is about a certain topic, right?

**[29:39](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1779s)** Simply just saying all of these are bad, but having no way of characterizing them and then improving your pipeline based on that is not gonna help. Finally, some things to keep in mind throughout this whole kind of looking at your data experience is that your code base is very rapidly changing over time probably, your prompts, components of

**[29:58](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1798s)** the pipeline, and et cetera. So when you're inspecting traces, it's super helpful to be able to know, you know, what GitHub commit or what model version or prompt version did this correspond to.

**[30:08](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1808s)** I think this is one of the very successful things that traditional MLOps tools did, like MLflow, for example. They made it very easy to trace back, and then hopefully you could replay something.

**[30:18](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1818s)** Well-[laughs] I, I see the judge shaking his head, but [laughs]

**[30:22](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1822s)** great. Um, and finally, when using LLMs as APIs, pin model versions. Uh, LLM APIs are known to, you know, exhibit different behavior that is very hard to quantify for certain tasks.

**[30:35](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1835s)** So pin, you know, GPT-4 1106. Pin GPT-4o, whatever it is that you're using.

**[30:43](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1843s)** So Shreya mentioned that we need to look at our data, but how do we look at our data all the time? I think the way to do this is via an automated guardrail.

**[30:50](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1850s)** Here's Brandolini's law adapted. The amount of energy to catch and fix defects is an order of magnitude larger than needed to produce it. And that's true. It's really easy to call an M- LLM API and just get something.

**[31:02](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1862s)** But how do we know if it's actually bad? I think it's really important that we do have some basic form of guardrails, and some of them are just table stakes.

**[31:10](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1870s)** Toxicity, personally identifiable information, copyright, and expected language. Now, you may imagine that this is pretty straightforward, but sometimes you don't actually have control over the context. For example, if someone's posting an ad on your English website that's in a different language, and you're asking your LLM to extract the attributes or to summarize it, you may be

**[31:29](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1889s)** surprised that for some non-zero proportion of the time, it actually in a different language. Similarly, hallucinations happen more often than we would like. Um, so imagine you're trying to summarize a movie based on the description.

**[31:42](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1902s)** You just have a description for the trailer. It may actually include spoilers because it's trying so hard to be helpful, but that's actually a bad user experience. So sometimes it will include information that's not in there.

**[31:53](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1913s)** Here's a tip. If we spend a little bit more time building reference-free evals, we can use them as guardrails. So reference-based evals are when we generate some kind of output, and we compare it to some ideal sample.

**[32:06](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1926s)** This is pretty expensive, and you actually have to collect all these gold samples. On the other hand, if we have these labels, we can train and evaluate the model and just compare it to the source document.

**[32:15](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1935s)** So for example, if you're comparing summarizations, we can just check if the summary entails or contradicts the source document, and now we have a summarization-- I mean, a hallucination eval.

**[32:26](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1946s)** So therefore, if we spend some time building reference-free evals once, we can use it to guardrail all new output.

**[32:32](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1952s)** Cool. Thanks, Eugene. So we're gonna wrap up the next minute or so on some high level, bird's-eye view, 2,000-foot view, whatever you wanna call it, takeaways. First off, how many of you remember this figure from this pretty seminal paper in MLOps that came out maybe 10 years ago?

**[32:52](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1972s)** 2015, so nine years ago. Yeah. So I, I think this paper really communicated the idea that the model is a small part in when you're productionizing ML systems, right?

**[33:04](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1984s)** There's so much more around the model that you have to maintain over time. Data verification, uh, feature engineering, monitoring your infrastructure, et cetera. So you might be wondering, you know, we have LLMs.

**[33:17](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=1997s)** Does any of this matter? Yeah? That was-- Yeah, I'm seeing s- few nods here. Absolutely. Um, when we have LLMs, it-- all of these, you know, tech debt principles still apply.

**[33:33](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2013s)** And you can even think of the exact mapping for every single component in here to the LLM equivalent. For example, maybe we don't have feature engineering pipelines, but, you know, cast in a new light, they-- it's RAG, right?

**[33:46](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2026s)** We're looking at context. We're trying to retrieve what's relevant, engineer that to, you know, not distract the LLM too much. We have a ton of experimentation around that. All of this is something that needs to be maintained over time, especially as models change under the hood.

**[33:59](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2039s)** Similarly, for data validation and verification, right, we have evals. We have guardrails that need to be deployed, right? It's not just simply wrap your, uh, model or GPT, um, in some software and ship it.

**[34:12](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2052s)** No. There's, like, a lot of investment that needs to happen around the model.

**[34:17](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2057s)** All right. So I'd like to end with this quote from Karpathy senpai. There's a large class of problems that are really easy to imagine and build demos for, but it's extremely hard to build products out of.

**[34:28](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2068s)** For example, Charles dug up this paper of the first car driven by a neural network. That was 1988.

**[34:37](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2077s)** Twenty-five years later, Andrej Karpathy took his first demo drive of Waymo, 2013.

**[34:44](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2084s)** Ten years later, I hope all of you had a chance to try the Waymo. We got the first driverless-- We got a driverless permit for Waymo in San Francisco.

**[34:53](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2093s)** Maybe in a couple more years, we'll have it for the whole of California. The point is, going from demo to production takes time. That's all we had. Thank you.

**[35:03](https://www.youtube.com/watch?v=qBHfQT3YtyY&t=2103s)** Let's build. [upbeat music]
