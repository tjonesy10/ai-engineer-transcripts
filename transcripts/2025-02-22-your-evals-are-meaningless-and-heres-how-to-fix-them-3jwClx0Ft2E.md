---
title: "Your Evals Are Meaningless (And Here’s How to Fix Them)"
video_id: "3jwClx0Ft2E"
url: "https://www.youtube.com/watch?v=3jwClx0Ft2E"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "18:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3004
---

# Your Evals Are Meaningless (And Here’s How to Fix Them)

[Watch on YouTube](https://www.youtube.com/watch?v=3jwClx0Ft2E) · uploaded 2025-02-22 · 18:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/3jwClx0Ft2E-your-evals-are-meaningless-heres-fix-them))

## Transcript

**[00:03](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=3s)** Hey, everyone. Really excited to present today at the AI Engineering Summit. Uh, before we dive into the topic of LLM evaluations, let me set the stage for what we're gonna be covering, uh, why your evals might be meaningless, and more importantly, how can we fix them?

**[00:20](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=20s)** Now, some of you might be thinking, "My evals are fine. We've got a robust testing framework." And you know what? I had the exact same thoughts when I was building the ML systems platform at Templafy.

**[00:33](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=33s)** But after working with hundreds of teams, I've seen patterns emerge that completely changed how I think about evaluation. So let me tell you why this matters.

**[00:44](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=44s)** Though, first of all, a bit about me and why I'm obsessing over this problem.

**[00:50](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=50s)** I co-founded HoneyHive in late twenty twenty-two to build evaluation tooling for AI engineers. Before that, I was leading the data and ML platform team at Templafy, a Series D enterprise startup.

**[01:03](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=63s)** But then something really interesting happened. At HoneyHive, we started working with teams across the entire spectrum of AI. We're talking hundreds of teams, from two-person startups to Fortune one hundred enterprises.

**[01:17](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=77s)** And the use cases, they really span from everything you can imagine: multi-agent systems, text-to-SQL, RAG, so on and so forth. And across all these different teams, we kept seeing the same problems with evaluation coming up again and again, problems that standard testing frameworks just weren't equipped to handle.

**[01:39](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=99s)** Today, I'm going to share what we've learned. We'll look at traditional evaluation approaches, why exactly they fall short, and more importantly, what can you do about it, right? 'Cause here's the thing, like getting your evaluation right isn't just about catching bugs, measuring accuracy, et cetera.

**[01:56](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=116s)** I think it's really just about building AI systems that actually deliver ROI in the real world, and they're not just fancy demos. So let's start with the fundamentals, right?

**[02:07](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=127s)** What exactly is an evaluation? The fundamentals date back to unit integration testing in traditional software. Just like you wouldn't want to push changes to production without any tests in traditional software, you wouldn't want to push changes to your AI application without any evals.

**[02:25](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=145s)** And what's really funny is, like, when I talk to teams and ask them about their evaluation strategy, I often get responses like, "Oh, yeah, we test things before production," or, "We have some automated test setup."

**[02:38](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=158s)** But when we dig deeper, there's really a lot of uncertainty about what makes a good evaluation framework. So let's just break this down piece by piece, right? To test quality before production, we need three key components.

**[02:54](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=174s)** First, we need an agent. Here, this is basically whatever you are evaluating. It could be an end-to-end agent, it could be a small function within an agent, it could be just your retrieval pipeline, so on and so forth.

**[03:08](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=188s)** Now, an agent itself could be many things. It could be a customer service chatbot you've built, maybe it's a Q&A agent that is parsing through legal contracts, and so on and so forth.

**[03:18](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=198s)** Each of these has its own unique requirements, challenges, and such. Like for instance, if you're building a document Q&A system, it needs to not just be accurate, but it also needs to be compliant with regulations, let's say if it's financial Q&A.

**[03:34](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=214s)** You want to be able to explain its reasoning. It needs to have some level of nuance around financial accounting standards, and so on and so forth. Your evaluation needs to account for all these different aspects.

**[03:46](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=226s)** Second component in this sort of piece of evals is a dataset, and it's the most important in my opinion. Really, this is what you're evaluating against. This is where I see a lot of teams stumble.

**[03:58](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=238s)** They'll show me a couple of test cases, maybe they've built fifty queries, all handwritten by their developers, and they say, "Oh, well, yeah, this covers all our use cases," right?

**[04:08](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=248s)** But does it really? I don't think so. Your dataset really needs to include both your inputs, the kinds of queries and requests your system will actually receive in production, and the ideal outputs, what good responses your ideal responses should look like.

**[04:24](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=264s)** And these need to cover not just the happy path, but also the tricky edge cases where things might actually go wrong. And these are the sort of examples that really need to be written by domain experts, people who understand the necessary business context to be able to judge quality and really just define what should be the requirements

**[04:44](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=284s)** for this agent. What exactly is the contract that we're building here? Third, this is really crucial, right? We need evaluators. This is essentially how exactly are you measuring quality.

**[04:57](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=297s)** Now, traditionally, this meant human evaluators. You have subject matter experts reviewing outputs, scoring them, providing feedback. This kind of works, but it's very slow and expensive. Then you have code-based evaluators, great for objective things like response time, latency.

**[05:14](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=314s)** Could even be metrics like ROUGE-L, which don't really work, but that's a whole another story and a talk in and of itself. And now we have LLM evaluators, which promise to combine the best of both worlds, right?

**[05:26](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=326s)** You have nuanced reasoning with, uh, that can really understand humans and the human nuance and context behind these applications with the speed and scalability of automated systems. So when you sort of break it down into three components, really it's agent, dataset, and evaluators, you can start asking the right questions.

**[05:45](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=345s)** What aspects of your system does really matter? How representative is your test set? Are your evaluation methods really measuring what you think they're measuring, right? And here's the thing, these components aren't static in nature.

**[06:01](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=361s)** They need to evolve over time. As your agent improves, your dataset might need to include more challenges case-- challenging cases. As your evaluation criteria becomes more sophisticated, you might need different kinds of evaluators.

**[06:15](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=375s)** It's a very dynamic system. Now, let's talk a little bit about why LLM evaluators have become so popular, and I really mean popular, right? I'm seeing teams who are switching their entire evaluation stack to rely upon LLMs as a judge.

**[06:32](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=392s)** The main promise here is really compelling. They're cheaper, faster, and more scalable than human evaluation. But why does this actually matter, and what does this mean in practice? First off, it's speed.

**[06:45](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=405s)** We are seeing evaluations that used to take roughly about eight to ten hours with human evaluators. They can now be completed in under an hour. So imagine thousand test cases that you're processing.

**[06:56](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=416s)** With human evals, like something like Mechanical Turk, it might take roughly about a full day of work. So you're talking about eight hours, right? With something like an LLM evaluator, it could be about fifty to sixty minutes, assuming you're executing these evals sequentially and not parallelizing them.

**[07:13](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=433s)** That's not just an incremental improvement, right? It's, it's a huge improvement. Cost is another factor. Now, just to throw some real numbers here, uh, a traditional human eval through Mechanical Turk, you're looking at several hundred dollars for about a thousand ratings.

**[07:30](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=450s)** LLM evaluators, we've seen costs roughly in the thirty to hundred twenty dollar range, depending on what model you choose. Now, that's a ten X reduction in cost. Huge ROI.

**[07:40](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=460s)** And here's where things get really interesting. It's the consistency. We are seeing over eighty percent consistency with human judgments. And I know some of you are thinking, "Okay, it's only eighty percent," but here's the thing, right?

**[07:54](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=474s)** When we measure agreement between different human evaluators, we often see similar response rates and similar levels of consistency. Humans don't necessarily agree with each other a hundred percent of the time either, and we see that with LLM-as-a-judge as well.

**[08:09](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=489s)** The research backing this is substantial. There are papers like NLG-Eval and SPADE that showed really strong correlations between human judgments and LLM scores. And major model providers like OpenAI, Anthropic are increasingly pursuing this direction for alignment as well.

**[08:28](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=508s)** Now, all of this sounds amazing, right? It's almost too good to be true. Hold that thought for a sec, because this, this is where things really get very interesting.

**[08:38](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=518s)** I think the most uncomfortable truth that we need to face is that LLM evaluators have two very major problems, right? I think the first one is what I consider criteria drift, and it's a very sneaky one.

**[08:53](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=533s)** If you're using a popular framework, like let's say RAGAS, promptfoo, LangChain, you're likely relying on their built-in evaluation criteria, and it seems pretty reasonable, right? These tools are very established.

**[09:06](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=546s)** They have hundreds of thousands, if not millions of downloads. But here's the thing, their evaluation criteria is designed for generalizability. It doesn't necessarily measure what's important to your unique use case.

**[09:20](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=560s)** So here's a very real-world example that, that I have personally faced working with a customer. We started with a, uh, working with a company, uh, an AI startup building an LLM-based recommendation system for e-commerce websites.

**[09:34](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=574s)** Their evaluator was checking things like all the standard boxes, context relevance on the retrieval side, uh, answer relevance on the generation side of things, and things really look great in testing, right?

**[09:47](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=587s)** But when they pushed this to production, that's where things started breaking. There were a lot of user complaints. The evaluator just completely missed the user's requirements for relevance. Their evaluator indexed too hard on keyword relevance without really thinking about the larger context of what the product description means, how is it relevant to the user query, so on

**[10:10](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=610s)** and so forth. And as a result, their evals couldn't really catch any real relevance issues, right? And I've also seen, uh, the grading of, uh, the, these evaluators where it might work fine on just a single test case, but then it stops grading the user query on the same test case, uh, consistently because, you know, they were

**[10:33](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=633s)** using maybe an LLM that the underlying model just changed. They weren't using a stable version of OpenAI. So this is what we consider criteria drift. Essentially, when your evaluator's notion of what is good no longer aligns with the user's notion of good.

**[10:49](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=649s)** Shreya Shankar and team at Berkeley, they published this paper called EvalGen, which really exposed this concept in depth. They found that evaluation criteria basically needs to evolve over time.

**[11:01](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=661s)** And the main challenge is how you balance true positives with false positives and basically maximize your F1 score when you're measuring alignment against human judgments.

**[11:12](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=672s)** So this is a huge problem, but there's another one here. This is the-- what I like to call dataset drift. This is essentially your datasets basically lack test coverage, right?

**[11:24](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=684s)** So picture this. You spent weeks creating the perfect test cases, clear queries, obvious right answers and wrong answers. Your test suite is golden, right? And then you launch in beta, and then real-world users start using your system.

**[11:41](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=701s)** And then suddenly they type vague, context-dependent, messy inputs, and your beautiful test cases that you spent so hard writing, they just don't hold up. They don't represent reality anymore.

**[11:53](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=713s)** This is a usage pattern that we see everywhere. Users are constantly asking about topics way broader than your actual test cases. Users sometimes ask data that requires you to use real-world user queries, like let's say SERP API results.

**[12:08](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=728s)** Sometimes user ask and combine multiple questions in ways you didn't really anticipate. So this is what really makes, you know, datasets particularly dangerous. Uh, your metrics might still look good, your [REDACTED:username] happily scoring on these test cases.

**[12:25](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=745s)** Uh, it's like practicing for a marathon, right? And you're sort of running on the treadmill. You might think you're getting really good at it, but that's where not the race happens.

**[12:35](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=755s)** You're ultimately not accounting for things like incline, surface traction, and whatnot. Like, your test cases no longer just represent what the reality actually looks like.

**[12:45](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=765s)** And so how do we go about this, right? Uh, how do we fix these problems, and how do we actually make evals work for ourselves? The very simple insight that changed everything for us is this: evaluators and datasets, they need to be iteratively aligned.

**[13:03](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=783s)** Pretty much like how you align your actual LLM application. So here's a three-step approach that I found that I really wanna break down, and this has worked for a lot of our customers, and folks like Hamilton Online have also written extensively about this.

**[13:18](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=798s)** But really, first off, you need to align your evaluators with domain experts. This is crucial. Have your experts regularly grade outputs, not just once during setup, but continuously. Have them critique the evaluator results itself.

**[13:34](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=814s)** What is it missing? What is it overemphasizing? Use the critiques as few-shot examples in your evaluator prompt, and further ground your evaluator with a real-world notion of what's good, what's bad, right?

**[13:46](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=826s)** There's a lot of massaging and iteration that just needs to be done on the evaluator prompt itself. So don't just go ahead and rely on a templated library of metrics, but look at the underlying prompt, actually iterate upon it, see if you agree with the outputs yourself, and keep that process going until there's some level of agreement

**[14:05](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=845s)** that feels satisfactory. Second, really keep your datasets aligned with u- real-world user queries, right? It all starts by logging. Really, your test bank, it needs to be living, breathing thing, right?

**[14:19](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=859s)** When you see underperforming queries in prod, automatically flow them back into your test suite. You can do this manually, or you can set up automations using the various LLM ops tools that are out there.

**[14:30](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=870s)** Third, this is where most teams really drop the ball. Measure and track alignment over time. Use concrete metrics like F1 score for binary judgments or correlation coef- coefficients for Likert scales.

**[14:44](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=884s)** Track how well your evaluator matches human judgment with every iteration. This will really inform you whether your evaluator is truly improving over time or are you regressing over time, so on and so forth.

**[14:56](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=896s)** And it's a lot of work. It sounds like a lot of work. But here's the thing, right? It's far less work than dealing with the consequences of a meaningless eval that doesn't really tell you anything and doesn't measure anything meaningful.

**[15:10](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=910s)** In practice, the most important step I personally found is to actually customize the LLM evaluator prompt. I think a lot of teams today are relying on these templated metrics that are rather meaningless.

**[15:22](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=922s)** You want to carefully tune your evaluation criteria. Add few-shot examples of critiques provided by domain experts. Pay attention to whether you're actually using binary scales or Likert scales for ratings.

**[15:34](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=934s)** Highly recommend binary, by the way. And make sure you're measuring something which is actually meaningful instead of just relying on out-of-the-box metrics that, you know, don't really measure what's important to your use case, your application, your business context.

**[15:51](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=951s)** Next, you want to involve domain experts as early as possible and get them to evaluate the evaluator. Doing this in spreadsheets is a really good start. You can start with even, like, twenty examples, and it will give you a good sense of whether your evaluator judgments are actually in line with your domain experts or not.

**[16:08](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=968s)** This will also help inform what changes you should make next as you're improving your evaluator prompt.

**[16:15](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=975s)** Putting this all together in practice, really, I'd recommend to start with logging. Like, as Hamel really likes to say, "Just read your logs," right? Every time your system u- underperforms in production, that's an opportunity to improve your test bank.

**[16:32](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=992s)** These are real-world failures that are just golden because these are the exact kinds of problems that your application needs to be improving upon. They show exactly where your evaluation system is falling short, and you should continuously add these test cases to your test bank and add the ground truth datasets as well, uh, ground truth labels, so you

**[16:51](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1011s)** can continuously improve your test bank over time. Next, iteration. Your LLM evaluator prompts, they, they aren't sacred texts, right? They need to evolve over time. Test new versions against your expanding test bank.

**[17:06](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1026s)** Make them more specific to your use case. Invest in a eval console sort of tool. Build this internally if you have to, just to allow domain experts themselves to iterate on the evaluator prompt and get a sense of whether they agree with the evaluator critiques and judgments or not.

**[17:22](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1042s)** Finally, measurement. You can't really improve what you don't measure, so tracking your alignment scores over time is extremely important. We recommend setting up a simple dashboard to track your alignment score.

**[17:35](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1055s)** It could be F1 if you're using simple binary judgments. It could be correlation metrics if you're using Likert scales. Really, this will just allow you to track in a more systematic manner as you're improving your evaluator template, whether it's improving over time or not.

**[17:51](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1071s)** Very similar to how you might be testing your own original prompt for your LLM application as well, right? And remember, the goal here isn't perfection, it's continuous improvement. And here's what I want you to take away from this talk ultimately.

**[18:07](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1087s)** Your LLM evals are really only as good as the alignment with real-world usage. So please don't fall into the trap of static evaluation. Don't treat tests like static tests in traditional software.

**[18:20](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1100s)** LLMs don't work that way. Don't just set it and forget it, right? Build these iterative feedback loops into your development process. The payoff is huge, especially when you're trying to improve your eval over time.

**[18:32](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1112s)** Yep, that's it. Thank you for all your time. Feel free to connect with me on LinkedIn if you want to discuss this more in depth. And if you're looking for tools to implement this workflow inside your team, uh, check out our platform, HoneyHive, at honeyhive.ai.

**[18:47](https://www.youtube.com/watch?v=3jwClx0Ft2E&t=1127s)** Thank you.
