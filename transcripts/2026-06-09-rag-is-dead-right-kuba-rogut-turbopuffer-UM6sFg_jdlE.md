---
title: "RAG is dead, right?? — Kuba Rogut, Turbopuffer"
video_id: "UM6sFg_jdlE"
url: "https://www.youtube.com/watch?v=UM6sFg_jdlE"
upload_date: "2026-06-09"
date_precision: "exact"
duration: "11:13"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2298
---

# RAG is dead, right?? — Kuba Rogut, Turbopuffer

[Watch on YouTube](https://www.youtube.com/watch?v=UM6sFg_jdlE) · uploaded 2026-06-09 · 11:13 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/UM6sFg_jdlE-rag-is-dead-right-kuba-rogut))

## Transcript

**[00:00](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=0s)** [upbeat music] Hi, welcome everyone.

**[00:15](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=15s)** Uh, thanks for coming out. I see it's a full room, so appreciate everyone coming out. Uh, so welcome to the talk about RAG is Dead, right? Um, so my name is Kuba.

**[00:24](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=24s)** I'm a deployed engineer [REDACTED:username] [REDACTED:username]. So for those that don't know what [REDACTED:username] is, we are a full-text search and vector search database, uh, built from first principles on top of object storage.

**[00:34](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=34s)** Um, if you would love to learn more, uh, just come find me after the talk if you have any questions. So let's get started. So, um, this talk I get-- is a, [clears throat] sorry, about how RAG is dead, how hybrid tool, tool-rich retrieval is becoming a default for serious agentic search.

**[00:49](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=49s)** So, if you guys have been on Twitter or other social media platforms, or I guess X as they call it now, um, you might have seen a lot of tweets like this about how RAG is dead.

**[00:57](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=57s)** You can see there's lots of tweets, especially in the last, you know, end of twenty twenty-five and in the early of this year about how, you know, RAG is dead, agentic file search is all we need, and there's kind of a, a lot of tweet and a lot of kind of content about this now.

**[01:11](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=71s)** But, you know, interestingly, if we're to look [REDACTED:username] something like the Google, uh, Google search volume over the last two years or the last couple of years, you can see that, you know, in twenty twenty-three, kind of as AI starts, we have this kind of this, this, uh, you know, increase, kinda caps out a little bit in

**[01:25](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=85s)** twenty twenty-four, settles down for about a year, and then about midway through twenty twenty-five, we hit this new inflection point where search volume just goes through the roof. Um, so take that Twitter.

**[01:37](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=97s)** Um, so let's clarify first. What is RAG and what is agentic search? These are kind of the two terms a lot of people are throwing out these days. Um, so RAG.

**[01:45](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=105s)** What a lot of people think RAG is, is just simple vector search. They just think that this is, um, just simply, you know, embedding a bunch of, you know, a corpus of content, passing an embedding vector and getting it back, passing it through your LLM.

**[01:57](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=117s)** And what [REDACTED:username] [REDACTED:username], what we think this actually means, you know, if we break down RAG into retrieval-augmented generation, you know, retrieval is not just vector search. It's a lot of different things.

**[02:07](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=127s)** It could be vector search, uh, full-text search using stuff like BM25, grepping, globbing, using regex, using other just basic filters. Um, and then the augmented generation is obviously just passing it into your LLM cho- of choice.

**[02:20](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=140s)** And then agentic search. This is kind of the terms people are throwing around a lot these days. And generally, when people start talking about agentic search, what they usually talk about is essentially just file system grep.

**[02:31](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=151s)** So if you guys are familiar with something like Claude Code, um, and kind of that's what-- or Claude Code, Codex, um, you know, a lot of people call this agentic search, and this just essentially is grepping through your file system, and this is kind of why these terms are so correlated.

**[02:45](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=165s)** Um, and what we actually believe it is and, you know, kind of the definition we wanna bel- we wanna give it is, it's really giving the agents a set of tools to kind of progressively and iteratively find and reason over context.

**[02:55](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=175s)** So with Claude Code, you can, you know, if you guys have-- are familiar with it, it can read your file, you can start grepping through your file system and read a file, decide that it hasn't found what it needed, what it, what it needed to actually complete the task, and it will, you know, find something again, and

**[03:10](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=190s)** it keep doing this until it's happy, you know, it's reached a happy state where it can continue on with the task. So we're gonna take a step back, um, and talk about one of the companies that use [REDACTED:username], uh, that we believe is doing an excellent job with agentic search.

**[03:23](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=203s)** This is a company called Cursor. You might have heard of them. Um, fun fact, they're actually one of, uh, [REDACTED:username]'s very first customers. Um, and they have this excellent blog post that came out in the beginning of twenty twenty-six about how they index codebases.

**[03:35](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=215s)** So for those unaware, when you open up a new codebase or a new branch in Cursor, what happens is that Cursor will start embedding your codebase. So what they'll do is, you know, chunk out your parse, chunk and embed your codebase, and make it available for semantic search.

**[03:47](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=227s)** And this blog post goes into an excellent, um, kind of excellent technical detail of how they do this. Um, just to give you the gist, essentially the cool thing they do, um, is that they found that, you know, most people working on a team, let's say there's a hundred engineers, uh, when they open up codebases, they're normally

**[04:03](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=243s)** the same codebase, you know, ninety-nine percent of the time because you can have a team of a hundred people most of the time working on one, two, maybe a few codebases, right?

**[04:11](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=251s)** Um, and it's really expensive to have to, like, re-chunk, re-embed, and re-upload these codebases every single time. Uh, so they essentially use like Merkle trees, which essentially is this crypto hash tree, um, to calculate similarities between codebases people open on the same team.

**[04:26](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=266s)** And if they're similar enough, uh, they will essentially copy over the data and then only update the, uh, and re-chunk and re-embed the files that have changed and use [REDACTED:username] in order to make sure this is done securely.

**[04:38](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=278s)** And, um, yeah, it's j-just excellent blog post. They, they do some really cool stuff. Uh, and you may think like, "This is a lot of work. Uh, why do they do this?"

**[04:46](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=286s)** Well, the reason they do this is also covered in a, in a different blog post, uh, about how they use semantic search. Again, they use [REDACTED:username], [REDACTED:username] for this.

**[04:54](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=294s)** Uh, and what they find is on average across models, I think it's like a twelve and a half or thirteen and a half percent increase in answer accuracy. Um, this is across, across their internal Cursor Context Benchmark.

**[05:05](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=305s)** Um, so, you know, not, not a public benchmark, but, uh, you can trust the numbers they give us. And you can see on, on the right side, uh, their Composer model, so this is, this is before Composer 2, uh, they had a almost a twenty-four percent increase in answer accuracy.

**[05:19](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=319s)** So giving semantic search to these tools and, uh, to these models is really can drive real performance gains. And you can see on the, on the bottom right, um, this is from an online A/B test they did, which is also covered in their thing, uh, in, in their blog post, um, about how it's almost like a two

**[05:36](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=336s)** point six percent retenti- uh, code retention in large codebases, and there's a two point two percent decrease in dissatisfied user request. And you may be thinking like, "Oh, well, these numbers aren't that big, like two point six percent, two point two percent, not that large."

**[05:49](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=349s)** But they also cover that, um, semantic search isn't used in every single query. So in their online A/B test, you know, if you give it-- if you give these tools to a hundred quer- a hundred random queries, not every hundred query will actually benefit from the existence of a semantic search tool, so that's why these numbers look

**[06:06](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=366s)** kinda small Um, and now let's talk a little bit about Claude Code. Uh, so Claude Code doesn't use vector search, as covered, uh, by this tweet from Boris Cherny.

**[06:15](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=375s)** Uh, so those unfamiliar with Boris, he's essentially the founding father of Claude Code. Um, and he says that in early iterations of Claude Code, they actually did use RAG in a local vector DB, but they found that it just didn't really work out for them.

**[06:30](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=390s)** But this is something that, uh, is important to understand, and something we like-- we've kind of like taken on a lot internally, uh, understanding, um, here [REDACTED:username] [REDACTED:username], is this idea that like embeddings and semantic search are kind of cached compute.

**[06:44](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=404s)** Um, and you may be thinking like, "Cached compute?" Like, kind of throwing out a lot of terms [REDACTED:username] me right now, like I don't know what exactly what that means.

**[06:50](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=410s)** Um, and I think it's like best to walk through an example, um, of essentially almost like a Claude Code-looking trace and a Cursor-looking trace, um, of how some, how these agents will understand your code base.

**[07:03](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=423s)** So on the left is kind of a per session discovery of Claude Code. So for example, if we were to ask the agent to understand how metadata filtering works, what it would have to do is grep, read, assess, and repeat, and try to find the files it needs in order to gain this understanding on a per session

**[07:20](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=440s)** basis. So what this means is you could have, you know, ten agents on ten different days, um, across ten developers, and you, they can be asking the same question multiple times, you know, in day, uh, every day.

**[07:32](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=452s)** And every time, the agent's gonna have to kinda repeat these same exact steps, uh, to gain kind of the like same understanding of, of this code base. Um, and this could, you know, cost quite a few tokens.

**[07:42](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=462s)** Uh, you know, six thousand doesn't seem like a lot here, but just remember this is like one sub-step of an agent. And then on the right is kind of like a more Cursor-looking trace where there's this upfront cost of indexing, but then we're able to allow for this like lightweight tool to help the agent kind of retrieve

**[07:57](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=477s)** this information [REDACTED:username] runtime. Um, so obviously there's this like upfront cost of, uh, parsing a code base, embedding it, uh, and making it available, but this is like a one-time cost.

**[08:06](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=486s)** Uh, and then [REDACTED:username] runtime, the agent can just query something like, "How is metadata filtered?" Uh, it can get some simple results, and it would save a lot of tokens, a lot of time, and just a lot of money.

**[08:16](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=496s)** Um, and this just helps the agent to become a lot faster. Um, you know, a lot of people on the team now that maybe were big Claude Code users here [REDACTED:username] [REDACTED:username], um, they've, you know, they've actually started switching to Cursor just because of how fast it's becoming, uh, especially with their Composer 2 models and also the

**[08:32](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=512s)** semantic understanding. Uh, it's just become we're, we're finding really, really good.

**[08:38](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=518s)** So from RAG to agentic retrieval. Um, so what we're finding now is that a lot of people are no longer doing the simple RAG, you know, the, the Twitter quote, unquote, "RAG" of just, um, doing a vector search once and throwing it into the context windows.

**[08:55](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=535s)** Uh, what we're finding, um, is that this worked, you know, back in twenty twenty-three or early twenty twenty-four [REDACTED:username] kind of the beginnings of AI, but a lot of the more sophisticated customers are doing agentic search and it's giving like real, real big performance gains, uh, and kind of un-unlocking like new products.

**[09:12](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=552s)** Um, and it, what we're finding is, you know, they're doing a ton of calls. They're reasoning, these agents are reasoning through several steps. They're searching semantically or through full text, et cetera, as needed, and they're only fetching what's needed for that specific, uh, specific use case.

**[09:28](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=568s)** But the important thing to know is that, you know, retrieval is no longer just this like simple one-time call to a vector DB. It's becoming super iterative, and these agents are really understanding what they're searching and searching to understand more in a sense.

**[09:42](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=582s)** Um, and it's kind of this like interesting loop. Uh, you know, Google's Jeff Dean, he went on a, I, I forget if it was a show or a podcast or whatever, and he had this really good quote that, that we like to use, um, that w- we also we thought was super interesting.

**[09:55](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=595s)** Uh, he was talking a little bit, I believe, about how Gemini's models were kind of having these really big context windows. Uh, and I forget the exact question the, the host asked him, uh, but he was saying, you know, big context windows, it doesn't matter if you get to a trillion context window size, um, what you really

**[10:11](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=611s)** need is stage retrieval, like a lightweight mechanism to narrow down these trillion tokens into essentially millions [REDACTED:username] a time. Um, and like the exact quote is, "You don't need a trillion [REDACTED:username] once.

**[10:20](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=620s)** You need the right million." Um, this is something we think a lot about turb-- uh, here [REDACTED:username] [REDACTED:username]. Um, you know, we have customers that embed, you know, have trillions of tokens, um, inside [REDACTED:username], and as we see, like the really important part is just getting down to this right hundred thousand, right ten thousand, right million, uh,

**[10:40](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=640s)** in order to pass into these context windows.

**[10:43](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=643s)** Uh, that's about it for a talk. Um, if you have any questions about any specifics, I'd love to, you know, either ask, have them asked now, or you can find me after the talk.

**[10:52](https://www.youtube.com/watch?v=UM6sFg_jdlE&t=652s)** Uh, but appreciate you guys coming out. [audience applauding] [upbeat electronic music]
