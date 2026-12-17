---
title: "The Benchmarks Game: Why It's Rigged and How You Can (Really) Win - Darius Emrani"
video_id: "EnT4Wej5M5k"
url: "https://www.youtube.com/watch?v=EnT4Wej5M5k"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "11:20"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1650
---

# The Benchmarks Game: Why It's Rigged and How You Can (Really) Win - Darius Emrani

[Watch on YouTube](https://www.youtube.com/watch?v=EnT4Wej5M5k) · uploaded 2025-06-03 · 11:20 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/EnT4Wej5M5k-benchmarks-game-why-its-rigged-you-really))

## Transcript

**[00:01](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=1s)** I'm about to show you how the AI benchmarks game is rigged, and why the biggest players have every incentive to keep it that way. I'm Darius Emrani, CEO of Scorecard.

**[00:11](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=11s)** I built evaluation systems at Waymo and Uber ATG for self-driving cars, which are really the OG AI agents, and for rockets at SpaceX. I also have patents from Waymo on how to evaluate autonomous systems.

**[00:22](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=22s)** Now, my team and I work with leaders in AI across legal tech, health tech, and finance, and we've seen every eval trick in the book. Here's what we'll cover.

**[00:30](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=30s)** First, why benchmarks control billions in market value and mind share. Second, the three most common ways companies game the system. And third, how to build evaluations that actually work.

**[00:45](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=45s)** First off, what is a benchmark? A, a benchmark is composed of three components, a model you're testing, a set of questions we call the test set, and a metric, how we keep the score.

**[00:58](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=58s)** But here's what's important to understand. A benchmark is actually composed of many individual evals bundled together, and the key insight is that benchmarks standardize the test set and metrics across these models, and that's what makes them comparable.

**[01:12](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=72s)** Think of it like the SAT, the same questions, same scoring system, just different test takers.

**[01:19](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=79s)** But here's two things. These con-- scores control billions in market value, investment decisions, and public perception.

**[01:31](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=91s)** Simon Willison said it best, "Billions of dollars of investment are now being evaluated based on these scores."

**[01:37](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=97s)** When OpenAI or Anthropic claims the top spot, it's not just about funding. It's about enterprise contracts, developer mind share, and market dominance. When Andrej Karpathy tweets about your benchmark to his millions of followers, that shapes entire ecosystems.

**[01:53](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=113s)** Recently, Sonar acquired AutoCodeRover. Uh, why? AutoCodeRover showed strong results on SWE-bench. So we have a system where a single number can define market leaders and destroy competitors. What could possibly go wrong?

**[02:10](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=130s)** Well, when the stakes are this high, people find creative ways to win. Let me show you the most common tricks.

**[02:19](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=139s)** The first trick is simple. You make apples to oranges comparisons. Here is a recent example. xAI released benchmark results for Grok 3. Beautiful graphs showing them beating everyone. The AI community went wild.

**[02:34](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=154s)** But then, OpenAI engineers started looking closer. They noticed something interesting. xAI was comparing their best configuration against other models' standard configurations. It's like comparing your sports car with nitrous booster against regular cars without it.

**[02:48](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=168s)** Specifically, they didn't show OpenAI o3's model's high performance at consensus-64. That's when you run the model 64 times and take the consensus answer. Now, consensus at 64 is much more expensive.

**[03:01](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=181s)** You're literally running the model 64 times. But if you're claiming performance leadership, you need to compare the best to the best or standard to standard, not the best against their standard.

**[03:14](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=194s)** And this selective reporting is just the tip of the iceberg.

**[03:21](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=201s)** The second trick is more controversial, getting privileged access to test questions. FrontierMath was supposed to be this super secret, impossible to game benchmark for advanced mathematics. The creators made a big deal about how, um, it's really protected.

**[03:37](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=217s)** But here's what actually happened. OpenAI funded FrontierMath and got access to the entire dataset. Now, to be fair, there's a verbal agreement that they won't train on the data, and OpenAI employees have publicly called it a strongly held out evaluation set.

**[03:56](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=236s)** But you have to think about the optics here. The company funding the benchmark gets to see all the questions, evaluate their models internally, and announce their scores before there's independent verification.

**[04:06](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=246s)** When OpenAI announced that o3 had scored, um, a surprisingly strong 25%, people were surprised. Uh, even if everything is above board, and it might be, this creates a trust problem.

**[04:19](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=259s)** When benchmark creators take money from the companies they're evaluating, it undermines the whole system.

**[04:26](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=266s)** But even this isn't the most subtle trick. That honor goes to trick number three.

**[04:33](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=273s)** This one's really fascinating. So models can optimize for style over substance. Here's a real example. Meta released Llama 4 Maverick to the public, but behind the scenes, they entered 27 different versions into LLM Arena, each one tweaked to maximize appeal, not necessarily accuracy.

**[04:52](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=292s)** One of the private versions was asked to make a riddle with the answer 3.145. It gave a long, emoji-filled, flattering response that made absolutely no sense, but it beat Claude's correct answer.

**[05:04](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=304s)** Uh, why? Because it was chatty and engaging, not because it was right. This is happening right now. Companies are literally training models to be wrong, but charming. Researchers at LLM Arena proved we can control for this.

**[05:17](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=317s)** When they filtered out style effects, length, formatting, personality, the rankings completely changed. GPT-4o Mini and, and Grok 2 dropped out, and Claude 3.5 Sonnet jumped up and, and tied for, uh, first.

**[05:30](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=330s)** We're really not measuring which model is most accurate. We're measuring which model is most charming. It's like choosing a surgeon based on bedside manner instead of surgical skill. Even human SATs have this problem.

**[05:42](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=342s)** 39% of score variance in SAT scores is just essay length. If you write more, you score higher. We have the technology to measure what matters, but the industry prefers measuring what sells.

**[05:54](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=354s)** And this brings us to the fundamental problem.

**[05:58](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=358s)** All of this is a natural outcome of Goodhart's, Goodhart's law. When a measure becomes a target, it ceases to be a good measure.

**[06:08](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=368s)** We've turned benchmarks into targets worth billions, so of course they've stopped measuring what actually matters. The incentives guarantee it. Speaking of which,

**[06:18](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=378s)** this isn't just my opinion. Listen to what the experts, the people who create these benchmarks are saying. Andrej Karpathy, co-founder of OpenAI, "My reaction is that there is an evaluation crisis.

**[06:30](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=390s)** I don't really know what metrics to look at right now." Let that sink in. The co-founder of OpenAI doesn't know which metrics to, to trust. John Yang, who created SWE-bench, "It's sort of like we kind of just made these benchmarks up."

**[06:44](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=404s)** Maarten Sap from CMU, "The yardsticks are, like, pretty fundamentally broken."

**[06:50](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=410s)** Uh, um, and many more. When the people who build the benchmarks say they're broken, when the leaders of AI say they don't trust the metrics, we have a serious problem.

**[07:02](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=422s)** So how do we fix this? To fix public benchmarks, we need to address all three components: the model comparisons, the test sets, and the metrics. For model comparisons, we need to require apple-to-apple comparisons.

**[07:18](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=438s)** You need to have the same computational budget, same constraint, no cherry-picking of configurations. You also need to show cost performance trans-, uh, trade-offs transparently. So on the right here, we see, uh, the ARC Prize, where they've done just that.

**[07:32](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=452s)** For test sets, we also need complete transparency. We need to open source the data and have methodologies and clo-- uh, code with no financial ties between the benchmark creators and the model companies.

**[07:44](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=464s)** In addition, we need to have regular rotation of the test questions to prevent overfitting.

**[07:50](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=470s)** Finally, for metrics, we need to be able to control for style effects so that we can measure substance, not just engagement. And we also need all attempts to be, uh, required public so that there's no possibility of cherry-picking your best run.

**[08:10](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=490s)** The good news is we're seeing progress. LLM Arena style, uh, controlled rankings gives us some, um, ability to remove styles of, uh, as a component, and we're also seeing the emergence of more and more independent benchmarks in specific domains.

**[08:25](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=505s)** These open source efforts to create, uh, benchmarks include LegalBench, MedQA, and FinTech, as well as, uh, the cross-cutting efforts of AgentEval and BetterBench to actually benchmark benchmarks.

**[08:41](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=521s)** But if you really want to vin- win the evaluation game, there's a better way.

**[08:47](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=527s)** You can't win a rigged game, so you stop playing it.

**[08:53](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=533s)** Instead of chasing public benchmarks, you should build a set of evaluations that actually matter for your use case,

**[09:00](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=540s)** and here's how. Step one, you gather real data. Taking five actual queries from your production system is worth

**[09:13](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=553s)** way, way more than 100 academic, uh, questions. These real user problems beat synthetic benchmarks every time. Step two, choose your metrics. Quality, cost, latency. Pick what matters for your application.

**[09:28](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=568s)** A chatbot needs different metrics than a medical diagnosis system. Step three, test the right models. Don't just go by the leaderboards. Test the top five models to-- on your specific data.

**[09:40](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=580s)** GPT-4 might top generic benchmarks but fail on your legal documents. Step four, you systematize it. You need consistent, repeatable evaluation. Build it yourself or use a platform like Scorecard.

**[09:54](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=594s)** Step five, keep iterating. Models improve, your needs change. Make evaluation a continuous process, not a one-time event.

**[10:04](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=604s)** At Scorecard, this is how we do it. We've built a complete workflow. You identify issues, you build improvements, then you run evaluations before deployment. It's a continuous cycle. You run evals, you get feedback, you improve, and then you only deploy when you hit your quality bar.

**[10:22](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=622s)** Then you monitor and start again. This pre-deployment evaluation loop is what separates teams that, that ship reliable AI from teams that are constantly firefighting production issues. Yes, this takes m-more work than just checking the leaderboard, but it's the only way to build AI that actually serves your users.

**[10:44](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=644s)** And here's the bottom line: the benchmarks game is rigged because there's too much at stake for it not to be. Market caps, acquisitions, developer mindshare, it all hinges on these numbers.

**[10:55](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=655s)** But you don't have to play their game. You can build evaluations that actually help you ship better products. Measure what matters to your users, not what matters to Twitter.

**[11:05](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=665s)** All benchmarks are wrong, but some are useful. The key is knowing which ones.

**[11:11](https://www.youtube.com/watch?v=EnT4Wej5M5k&t=671s)** Thanks for watching. Now go build evals that mean something.
