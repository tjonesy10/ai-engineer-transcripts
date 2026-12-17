---
title: "Analyzing 10,000 Sales Calls With AI In 2 Weeks — Charlie Guo"
video_id: "dvft0Gp9sEE"
url: "https://www.youtube.com/watch?v=dvft0Gp9sEE"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "9:49"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1501
---

# Analyzing 10,000 Sales Calls With AI In 2 Weeks — Charlie Guo

[Watch on YouTube](https://www.youtube.com/watch?v=dvft0Gp9sEE) · uploaded 2025-06-03 · 9:49 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/dvft0Gp9sEE-analyzing-10-000-sales-calls-ai))

## Transcript

**[00:04](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=4s)** I want to start with a question. How many sales calls can you listen to and take notes on in a single day? If you assume each call is 30 minutes and you work an eight-hour day with no lunch break, that gives you 16 calls.

**[00:18](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=18s)** If you have absolutely zero work-life balance and only stop to sleep for eight hours a day, you might get to 32 calls. And if you do that every single day, you'll get to 224 per week, doing nothing but listening to sales calls over and over again.

**[00:35](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=35s)** Last year, our CEO wanted to analyze 10,000 sales calls in order to do a wide-ranging analysis of our ideal customer profile, and I had two weeks to do it.

**[00:47](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=47s)** Two years ago, this would have been impossible or would have at least required a dedicated team working for several weeks. Today, it's something a single AI engineer can accomplish in about a fortnight, and I want to show you exactly how I did it.

**[01:01](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=61s)** At Pulley, our ideal customer profile, or ICP, was venture-backed startups. It's a useful North Star from a product perspective, but much less helpful when it comes to marketing. We knew we needed to get more specific.

**[01:16](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=76s)** Think CTO of an early-stage venture-backed crypto startup instead of merely founder. And as every founder knows, when you're trying to understand your customers, there's really no substitute for talking to them.

**[01:29](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=89s)** In my case, I had the next best thing: thousands of hours of our sales reps talking to customers directly. The only problem was it was too much data. I want to paint you a picture of what a manual analysis of this sales call database would look like.

**[01:47](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=107s)** It would require downloading each transcript, reading the conversation, deciding if that conversation matches the target persona you wanted to analyze, scanning hundreds or thousands of lines of conversation for key insights, trying to remember everything while writing reports, uh, and compiling notes, as well as citations for future reference in a research report.

**[02:10](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=130s)** And then, of course, doing this 10,000 times in a row. Even if you wanted to do this manually, we're talking about 625 days of continuous work, nearly two years.

**[02:23](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=143s)** The human brain simply isn't wired to process that much information. It's like trying to read an entire library and then write a single book report about it. Before LLMs, traditional approaches to doing this kind of analysis generally fell into two categories:

**[02:39](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=159s)** a manual analysis that was high quality but completely unscalable, and a keyword analysis that was fast and cheap but would often miss context and nuance. This is where modern large language models come in.

**[02:54](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=174s)** This intersection of unstructured data and pattern recognition, it's a sweet spot for AI projects. But here's what I learned. What looks simple in hindsight, just use AI to analyze the sales calls, actually required solving several interconnected technical challenges.

**[03:12](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=192s)** Our first major decision was choosing the right model. At the time, GPT-4o and Claude 3.5 Sonnet were the most intelligent options that we had access to, but they were also the most expensive and the slowest.

**[03:26](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=206s)** The temptation to use smaller and cheaper models was pretty strong, but our experiments showed their limitations rather quickly. They produced an alarming number of false positives. They would classify transcripts as being related to crypto companies because a sales rep mentioned blockchain features on the platform, or they might decide that a prospect was actually the founder of a

**[03:49](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=229s)** company despite zero supporting evidence in the transcript. In our case, the worst outcome was a bad analysis. If we couldn't trust the model's data, the entire project would be pointless.

**[04:02](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=242s)** So we made the choice to shell out for the more expensive models since they produced a hallucination rate that was acceptable for our needs. In the end, we ended up going with Claude 3.5 Sonnet.

**[04:13](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=253s)** I mention the hallucination rate here because it also wasn't as straightforward as feeding the transcript in and asking for answers out. We ended up developing a multi-layered approach to reducing hallucinations in the system.

**[04:26](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=266s)** We started with the raw transcript data, which we then enriched via retrieval-augmented generation, both from third-party sources as well as other internal sources that we had access to. We employed some prompt engineering techniques like Chain-of-thought prompting in order to get the model to produce more reliable results.

**[04:45](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=285s)** And finally, we made sure to get structured JSON outputs where possible in order to generate citations. This, taken together, created a system that could reliably extract both accurate company details and meaningful insights.

**[05:00](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=300s)** And more importantly, it had a verifiable trail back to the original transcripts where it was pulling information from, meaning we could be confident about the final results. The main problem was doing all of this analysis and making sure we had low error rates drove up our costs pretty significantly.

**[05:18](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=318s)** We often hit the 4,000 token output limit for Claude 3.5 Sonnet, which would require multiple requests per transcript analysis. Luckily, we were able to leverage two features that were experimental at the time to dramatically lower our costs.

**[05:33](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=333s)** The first was prompt caching. A lot of the analysis that we did involved reusing the same transcript repeatedly, both to extract metadata and to extract insights. By caching the transcript content, we were able to reduce costs by up to 90% and latency by up to 85%.

**[05:51](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=351s)** The other feature we leveraged was extended outputs. At the time, Claude had an experimental feature flag that could give access to double the original output context.

**[06:03](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=363s)** Using this flag let us generate complete summaries in single passes rather than having to break the analysis into multiple turns and burning multiple rounds of credits. As a result, we turned a $5,000 analysis into a $500 one, and we got results in days instead of weeks.

**[06:22](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=382s)** But what ultimately surprised me the most about this project wasn't the take-- technical capabilities that we discovered or the challenges that we overcame. It was the wide-ranging impact of our analysis.

**[06:35](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=395s)** What started off as a project for the executive team to produce insights that would normally take tens, if not hundreds of hours, ended up being more useful across the organization.

**[06:46](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=406s)** The marketing team, for example, were able to pull customer quotes for branding and positioning exercises that they needed, and the sales team was able to automate transcript downloads on the back of this system, saving them dozens of hours every week.

**[07:02](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=422s)** On top of all this, teams started asking questions that wouldn't have been considered before because doing manual analysis like this would have been too daunting. In the end, we transformed our mountains of unstructured data from a liability into an asset.

**[07:18](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=438s)** So what did we learn from all this? I want to share three key takeaways. First, models matter. Despite the push for open source and smaller, cheaper models, Claude 3.5 and GPT-4o could handle tasks that other models simply couldn't.

**[07:35](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=455s)** We chose Claude for its prompt caching capabilities and its accuracy, but in the end, the right tool isn't always the most powerful one. It's the one that best fits your specific needs.

**[07:46](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=466s)** Two, I want to point out that good engineering still matters. Despite AI's capabilities, we gain significant wins from good old-fashioned software engineering, leveraging JSON structured output, good database schemas, and proper architecture for this system as a whole.

**[08:04](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=484s)** AI engineering is knowing how to build effective systems around large language models. That means that the AI can't just be bolted on or used as an afterthought. It needs to be thoughtfully integrated into existing systems and architectures.

**[08:19](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=499s)** And we learned that we needed to consider additional use cases for our tech. We didn't just stop at a single report or white paper. We built out an entire UX around our AI analysis with features like search, filters, and exports.

**[08:34](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=514s)** And by building a simple yet flexible tool, what could have been a one-off project actually became a company-wide resource. At the end of the day, this project showed how AI can transform seemingly impossible tasks into routine operations.

**[08:49](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=529s)** It's not about replacing human analysis. It's about augmenting it and removing human bottlenecks. To me, that's the real promise of tools like Claude, ChatGPT, Gemini, and all the rest.

**[09:01](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=541s)** Not just doing things faster, but unlocking entirely new possibilities.

**[09:07](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=547s)** So here's my challenge to you. What customer data are you sitting on right now? Sales calls, support tickets, product reviews, user feedback, and social media interactions. These are all valuable sources of insight that go untouched in most companies but are now very much accessible via large language models.

**[09:29](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=569s)** The tools exist today. The techniques work. The only question is, when will you stop ignoring your data and start turning it into gold?

**[09:39](https://www.youtube.com/watch?v=dvft0Gp9sEE&t=579s)** If you like this, you can read much more about it and other projects like it at my blog, Artificial Ignorance. Thanks for watching.
