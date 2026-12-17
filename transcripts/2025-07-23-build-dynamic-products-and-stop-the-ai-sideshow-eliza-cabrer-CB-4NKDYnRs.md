---
title: "Build Dynamic Products, and Stop the AI Sideshow — Eliza Cabrera (Workday) + Jeremy Silva (Freeplay)"
video_id: "CB-4NKDYnRs"
url: "https://www.youtube.com/watch?v=CB-4NKDYnRs"
upload_date: "2025-07-23"
date_precision: "exact"
duration: "18:10"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3121
---

# Build Dynamic Products, and Stop the AI Sideshow — Eliza Cabrera (Workday) + Jeremy Silva (Freeplay)

[Watch on YouTube](https://www.youtube.com/watch?v=CB-4NKDYnRs) · uploaded 2025-07-23 · 18:10 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/CB-4NKDYnRs-build-dynamic-products-stop-ai-sideshow))

## Transcript

**[00:00](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=0s)** [on-hold music] All right.

**[00:16](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=16s)** Well, thank you for joining us. We are here to talk AI products, and specifically dynamic products, which we'll unpack in the next twenty minutes or so. A little bit about us before we jump in.

**[00:29](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=29s)** I am Eliza Cabrera. I'm a principal AI product manager at Workday. I'm currently building with an incredible team, our financial audit agent. I also led go-to-market for our policy agent, as well as early access for our assistant, which is more like a copilot, as well as some of our early days kind of GenAI, uh, features as well.

**[00:49](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=49s)** My name's Jeremy Silva. Uh, I come from a data science machine learning background. Been building language models since the Dark Ages, pre-GPT-3 that is. Um, and now I lead product at a company called Freeplay, which exists to help teams build great AI products.

**[01:03](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=63s)** Awesome. Let's get into it. So if there's one thing that we want you to take away from this session, it's to stop the AI sideshow, which I know sounds a little bit counterintuitive.

**[01:17](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=77s)** We're all at an AI conference. All of us are talking about agents and AI. It's all over the place, right? So what exactly are we talking about here? Having AI leading your products, your go-to-market, your strategy, this was a really great approach when we were all trying to communicate that we were at the forefront of this technological

**[01:38](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=98s)** disruption, right? But now everyone is really kind of saying the same thing.

**[01:45](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=105s)** And if we look at the different products that have resulted, in hindsight, which hindsight's kind of twenty/twenty, right? We're able to see that what we've been doing is building product to try to figure out what these different technological breakthroughs can do for us.

**[02:03](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=123s)** So let's unpack what we're talking about here a bit.

**[02:08](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=128s)** So let's go back maybe post-ChatGPT, maybe for some of us in the room pre-GPT, but whenever your sort of aha moment was with LLMs, trying to figure out what you can do with the tech, what you can't, what the boundaries are.

**[02:22](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=142s)** We ended up using chat UIs, content UIs, existing applications, right, to be able to really test the boundaries of these LLMs. We were also using multimodal to see what different kinds of inputs and outputs we could use the technology for.

**[02:40](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=160s)** Then we realized we could ground the models. We had vector databases and RAG. We were trying to get to accuracy and truth, if we can agree on that. Um, we had larger context windows and increased memory.

**[02:56](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=176s)** We also weren't super, um, I would say, comfortable with having AI do work for us. So everything was a copilot, right? A buddy next to us who can help us get things done, but we don't want to be taking anybody's jobs away.

**[03:11](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=191s)** We don't want to be, um, sort of automating work until we realize that might actually be kind of nice [chuckles] to be able to have agents that can do things for us, to reason, to be able to use tools and various APIs to orchestrate across different business problems.

**[03:31](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=211s)** And this is the state and sort of space I would say that we're in right now. We're not saying that these different approaches are wrong, but they're an approach to understand the technology, and it's not going to build you a differentiated strategy because everyone is doing the same thing.

**[03:51](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=231s)** So why do we see these kind of like bolt-on, non-differentiated AI products persist?

**[03:58](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=238s)** By working across dozens of enterprise companies at Freeplay, we've noticed a common trend emerge, which is companies know they rightly need to prioritize AI, but the way they do that is via creating this sort of centralized AI strategy.

**[04:10](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=250s)** And what happens is this centralized AI strategy starts running as this sort of sidecar to their core product strategy rather than the two be deeply integrated. There's different initiatives, sometimes even different teams, and then naturally these sort of like bolt-on, non-integrated AI features and products start to proliferate.

**[04:28](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=268s)** So what are some of the causes of this sort of AI sideshow that we're talking about here? The first is that companies seek to mitigate the risk associated with AI by quarantining it to specific corners of the product.

**[04:40](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=280s)** Albeit there, like, is new risk here, right? There's this new reliability question you have to ask yourself, which is like, "Can I even get this feature to work reliably enough to drive value for customers?"

**[04:52](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=292s)** Second, we see teams prioritizing the technology over their customer needs. They become the hammer in search of the nail. Rather than trying to solve their customer problems by harnessing the technology, they're just trying to find any manifestation of that technology.

**[05:07](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=307s)** And we see this manifest in a bunch of predictable ways. We see teams building chatbots because chatbots demonstrate AI capability, not because customers are actually struggling with support. We see companies building document summarization, again, because it demonstrates capability, not because their users are suffering with information overload.

**[05:26](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=326s)** And finally, we see companies creating this kind of top down-- They're pushing solutions out from the top down rather than setting that top-level strategy and letting the bottoms-up discovery process, um, be the manifestation of that priority.

**[05:41](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=341s)** So how do you avoid the AI sideshow here? The key is to integrate and align your AI and your product, and integrating AI risk into planning is a critical part of that.

**[05:53](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=353s)** There is this new risk we're talking about, but instead of being-- shying away from that risk and trying to quarantine AI to specific corners of the product or specific teams, you need to deeply integrate that into your product planning.

**[06:04](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=364s)** And this will require, like, some new muscles here, right? Like, you need to kind of build these systems for evaluation, for testing, 'cause if you're doing good prototyping and testing, you can at least kind of wrap your arms around that risk and know how to handle it.

**[06:18](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=378s)** And then second, start with the customer problem. If you're inventing new problems to go solve with the advent of AI, you're probably gonna stray here. And finally, like we talked about, enable that bottoms-up discovery process for AI products.

**[06:31](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=391s)** It's likely your product folks who are boots on the ground every day, who understand the right solutions here, give them the space to experiment, prototype, and importantly, fail fast, but set that top-line strategy, and then allow the bottoms-up discovery process to take place.

**[06:47](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=407s)** This is how you ultimately manifest AI products that feel a nat- like a natural and cohesive part of the product experience, rather than feeling bolt-on. And that's alt- ultimately the, like, the hallmark of good, successful AI integration are AI products that need not announce themselves as AI, but rather just solve the customer problem better than what came

**[07:07](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=427s)** before. So the North Star that Eliza and I are talking about today are AI products that are deeply and dynamically integrated into your product ecosystem, but the only way you get there is by aligning your, your strategy, your teams, and your roadmaps accordingly, and importantly, avoiding the AI sideshow.

**[07:27](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=447s)** This is admittedly like an audacious North Star, and especially if you're kind of stuck in this sideshow model, like, how do you find your way out? This is where we think this crawl, walk, run approach comes into play.

**[07:40](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=460s)** We're all new to building generative AI products. Like, to some degree or another, we're all building the plane while we're flying it. The most successful teams we see here are those that crawl, walk, run their way into this new era of kind of generative AI products.

**[07:56](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=476s)** 'Cause what that allows you to do is it allows you to sort of build the capability iteratively while laying the fun- the foundation of that AI functionality throughout your product suite.

**[08:06](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=486s)** So I wanna, like, walk through an example here. Um, with an example, we'll take, like, an, a customer support SaaS company. Let's say they have, like, a shared inbox feature, um, that customer support teams come on to work out of.

**[08:18](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=498s)** Mature product, um, but they wanna start integrating AI. So in this crawl phase, you're starting to build embedded AI experiences. You're likely, in this phase, not building a whole lot of new product surface area.

**[08:31](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=511s)** Rather, you're just, like, adding AI on the back end and starting to kind of accentuate and accelerate the existing functionality you have. If we take that customer support example, that might look something like, you know, building a feature that uses semantic search to, like, surface previous similar questions to help the c- the user ground when they, like,

**[08:48](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=528s)** are responding to their customer. And then in the walk phase,

**[08:53](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=533s)** this is where we're starting to build more contextual and personalized AI experiences. Here we might actually-- We are starting to build, like, new product surface area, but we're probably not at the point yet where we need to, like, fundamentally rethink our core app architecture and our UX.

**[09:07](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=547s)** If we go back to that example, that might look something like, um, you know, building a feature that will, like, suggest a draft ahead of time so that when the, the user comes in, there's already a draft there ready to go for them to start from.

**[09:20](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=560s)** And then finally, where we land, when we really start to run, this is where we're building those dynamic, interoperable, and integrated AI experiences throughout our product suite. This is the stage where you do start needing to, like, re- fundamentally rethink your UI, your UX, and your app architecture because now your AI features, like, if we go back

**[09:40](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=580s)** to our customer support example, it might look like an autonomous agent that can triage issues, respond to customers, but importantly, it's operating across the product and, and feature set.

**[09:49](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=589s)** And in order to incorporate that kind of functionality, you do need to start rebuilding core surface area and, like, starting to revisit your UX. But importantly, along the way, you're not throwing out functionality.

**[10:02](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=602s)** It's building on top of each other. It's-- That functionality is building as you go, right? You're just extending on it. And importantly, even at the crawl phase, you're still building embedded functionality, not this sort of, like, bolt-on, non-integrated functionality.

**[10:16](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=616s)** So I'll pass it to Eliza now.

**[10:18](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=618s)** Yeah. So let's walk through a tangible example here, 'cause it-- there's a lot to unpack. So this problem space, I feel like everyone knows this. I've been living and breathing it for a few years.

**[10:29](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=629s)** But HR service delivery or employee self-service is all of us work in jobs or you're running a company. Your employees need to be able to get their questions answered quickly, and if they can't get those questions answered, they need help from a, a, a support person.

**[10:45](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=645s)** So through a case, this could be a live agent, et cetera. So we've spent a lot of time working in this space. This is also where some products have found product market fit, especially with early sort of GenAI solutions.

**[10:57](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=657s)** So where we started to, I would say, crawl with the technology, um, this was within our Help product. So Help has two components. There's a knowledge-base solution. There's also a case management solution.

**[11:10](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=670s)** And so early days, we took a look at the tech and said, "Where can we use GenAI really to affect change with customers?" And so I know knowledge base has become, like, the back end for GPTs and just a best practice.

**[11:22](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=682s)** But at the time, we said, "Okay, we've got content gen in here. We've got translations in here." This is the content that's fueling the answers to all of those questions that employees are asking.

**[11:31](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=691s)** And so there were two key features. So one was actually content authors. So they might come into an editor like this. They are going to upload, say, a policy doc.

**[11:40](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=700s)** So imagine a benefits policy, like, twenty-plus pages long. They don't wanna necessarily write that article, right? But they could have the AI ingest it, create an employee FAQ. In this case, we had talking points for managers, and they're able to get a consistent format.

**[11:55](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=715s)** So the other thing I would mention is we're thinking about content at scale. So this isn't for small sort of SMBs. This is large enterprise who have content teams of, say, like, three to fifteen people.

**[12:06](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=726s)** And so you need to have a united sort of voice around that content that's coming out. So- On top of that other feature, we put this translations, which you can see in the GIF here.

**[12:16](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=736s)** In just a couple of clicks, I can go in and translate into one of the thirty-four different languages that we support. And you see we added on the left-hand panel here, um, the ability to actually manage versions as well.

**[12:29](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=749s)** So I might have my base article, I'm generating talking points in English, and then I want to translate into French and Spanish, um, maybe Japanese. And you can see that you're managing those versions as well.

**[12:42](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=762s)** A couple of things I want to call out here. Yes, we're using GenAI and translations, but this isn't in your face sparkles and chatbots and text fields all over the place.

**[12:54](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=774s)** This was built for users who didn't know about GenAI, this is twenty twenty-three, wanted to be able to kind of get in and use the features without actually understanding the functionality.

**[13:05](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=785s)** And it also, you know, keeping that human in the loop, we want to have the disclaimer around AI, and so we make sure that we've got enough little purple sparkles [laughs] to let them know what they're using.

**[13:16](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=796s)** Um, but it's not the entire experience here. So this allowed us to go GA, um, in, uh, twenty twenty-four, um, R2, or August, I should say, um, and sort of, I would say, kind of crawling with the functionality.

**[13:31](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=811s)** So on top of that, so that's our, our content teams. So then we moved into what I would say is walking. This was, now we have our content drafted, but we actually need to solve the self-service problem.

**[13:45](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=825s)** So as a manager, I might need to come in, Elaine, in this case, is trying to do a location change to San Francisco, and she knows a lot of the fields, but not all of them.

**[13:55](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=835s)** And so she now has this sort of contextually aware co-pilot, Workday Assistant, that lives across Workday that she can sort of prompt. A lot of us are familiar with this functionality, but a couple of points I want to make here.

**[14:08](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=848s)** One, we have the contextually aware suggestions, so it knows what's happening when I'm on the page. Also, around the data processing, if you're looking at a help article, it's generally customer content, which is sensitive, but not nearly as sensitive as PII or personally identifiable information.

**[14:24](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=864s)** Think about these tasks more on, say, pay or compensation, things that are really sensitive, where employees are putting really sensitive information in. So this is the next level of, um, sort of walking with the capabilities.

**[14:38](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=878s)** The other piece I'd mention is that this was a platform capability, meaning that we had to be working across our suite. So we have HCM and financials, think benefits, procurement, um, core HCM, et cetera.

**[14:50](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=890s)** And so there's a higher level of sort of top-down and bottoms-up alignment that had to happen to get these capabilities out the door. Then finally, um, running. So extending the same use case here, you may have seen a few months back, we announced our Agent System of Record.

**[15:09](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=909s)** A subset of that functionality targeted towards, again, those employees and managers, was really around the agentic capabilities behind the Workday Assistant. So again, our users don't necessarily want to know or have the sort of technical expertise around agents, but we still have that work happening behind the scenes, where our assistant becomes a lot more autonomous, proactive, listening

**[15:34](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=934s)** to policy changes, notifying us with suggestions as well. And so you can see just thinking through this at scale, there's a much higher level of, I would say, sort of top-down strategy with bottoms-up e-execution that then happens, threading the needle across, um, these different product experiences.

**[15:52](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=952s)** So you can see here we've kind of gone from a single product within a SKU all the way across our sort of core platform, which, um, some of you may know or not, but we serve, uh, like sixty percent of the S&P 500, so a, a pretty broad group.

**[16:08](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=968s)** So where we would land with all of this, when we talk about not making AI a sideshow, we're not telling you to stop working on agents or stop caring about AI.

**[16:20](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=980s)** But understand that these are stepping stones in terms of teaching your organization, training up your organization, on what it means to actually be building impactful AI experiences. And so as you sort of, I would say, mature as an organization, ideally, where we want to get to is building dynamic products.

**[16:41](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1001s)** I'm hearing some of this today in some of the talks, if you heard Sarah or Brian talking earlier, about building purposeful, sort of vertical-specific, um, products. I think it's really interesting when we start thinking about dynamic products in terms of new problem spaces.

**[16:58](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1018s)** I don't know if anyone else feels this way, but sometimes I feel like we're solving yesterday's roadmap with just, like, a much more powerful technology. And so as we digitize new data, new inputs in terms of our environment and spaces, we can see the problem space of the products that we're creating really sort of extend.

**[17:17](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1037s)** Um, I think especially with multimodal, this is where this gets really compelling as well. When we have frictionless multimodal experiences that interoperate... I would say interoperability and RL are still pretty relevant within the agent sphere.

**[17:31](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1051s)** But when we think about dynamic products that are sort of responsive to your environment, um, this is where we really start to see, I would say, the next generation of products come into play.

**[17:42](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1062s)** So hopefully, this sparked a few thoughts, maybe some questions. Um, if you want to connect, feel free to, um, scan our QR codes. Happy to, uh, connect if you want to drop us a note.

**[17:54](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1074s)** We'll also be around the rest of the week, so happy to chat. And we are right at time.

**[18:00](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1080s)** Look at that.

**[18:01](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1081s)** Okay.

**[18:01](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1081s)** Thanks, everyone.

**[18:02](https://www.youtube.com/watch?v=CB-4NKDYnRs&t=1082s)** Thanks. [applause] [outro music]
