---
title: "Benchmarking semantic code retrieval on Claude Code — Kuba Rogut, Turbopuffer"
video_id: "zKk7sDMGDEQ"
url: "https://www.youtube.com/watch?v=zKk7sDMGDEQ"
upload_date: "2026-06-03"
date_precision: "exact"
duration: "16:08"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3451
---

# Benchmarking semantic code retrieval on Claude Code — Kuba Rogut, Turbopuffer

[Watch on YouTube](https://www.youtube.com/watch?v=zKk7sDMGDEQ) · uploaded 2026-06-03 · 16:08 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/zKk7sDMGDEQ-benchmarking-semantic-code-retrieval-on-claude))

## Transcript

**[00:00](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=0s)** [upbeat music] Hi, everyone.

**[00:16](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=16s)** Uh, welcome to Benchmarking Semantic Sear- or Semantic Code Retrieval on Claude Code. Uh, my name is Kuba. I- I'm here from turbopuffer. For those unfamiliar with turbopuffer, we are a serverless full text and vector search database built from first principles on top of object storage.

**[00:29](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=29s)** Uh, we serve some of the fastest growing AI companies in the world. And if you'd like to know more about the talk or any question about turbopuffer or anything, just find-- feel free to find me after.

**[00:38](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=38s)** Uh, so let's get started. So for those of you who are unaware, uh, Claude Code by default, or I mean, yeah, by default doesn't use semantic code search. Uh, there's actually a tweet from Boris.

**[00:47](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=47s)** Uh, those unfamiliar with Boris, he's essentially like the founding father of Claude Code, and he talks about how Claude-- the early versions of Claude Code did actually use semantic search with a local vector DB, but they just kinda found agentic search, essentially, you know, grepping through your file system kinda worked better and, you know, seems to work

**[01:02](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=62s)** simpler for, for Claude Code. However, uh, one of turbopuffer's customers, actually, fun fact, one of our very first customers, Cursor, uh, does use semantic code search and does in-index codebases into turbopuffer.

**[01:14](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=74s)** And you may think, like, this seems like a lot of work, and it kind of is. But the reason they do this is because they see r-real performance gains because of this.

**[01:23](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=83s)** Uh, they have this amazing blog post, uh, about their semantic search. They also have one about indexing codebases, which I highly recommend as well. Uh, but you can see on the right, the kind of performance gains they see with a Composer model is like twenty-four percent, uh, increase in an- or relative improvement in answer accuracy.

**[01:38](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=98s)** And I think it's like twelve and a half or thirteen percent across, uh, all models. And, you know, I, I-- This benchmark came up, uh, before Composer 2, but you can probably imagine there's some sort of similar performance gains with that, that new model as well.

**[01:49](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=109s)** And in the bottom right, you can see, uh, this is from-- So this same blog post, uh, they talk about how in-- they performed an online A/B test where they found that adding semantic-- either allowing or disallowing semantic, uh, code search led to, like, a two point six percent increase in code retention in large codebases and an

**[02:05](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=125s)** n-two point two percent decrease in dissatisfied user requests. And you may also think, like, these numbers seem kinda small, like what, two point six percent, two point two percent?

**[02:14](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=134s)** Um, well, keep in mind that, you know, out of a hundred queries, not all queries will ever really need semantic search or, like, benefit from it. Uh, so these-- They even state in the blog post that these numbers look small because not every-- You know, you could imagine a very simple tool call or very simple query would

**[02:29](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=149s)** not really use semantic search. Um, so what we think about here at turbopuffer and why we kind of really, uh, think vector search and why Cursor probably sees this, like, real performance gain is we think about how embeddings are cached compute.

**[02:44](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=164s)** And you could also, you know, what does even-- what do you mean cached compute? This sounds like a bunch of baloney you're throwing at me. Um, you know, if we would, like, walk through, like, a Claude Code trace and, like, a Cursor s-type trace of kind of the same thing, you can imagine that, uh, on the left

**[02:56](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=176s)** side, there's kind of like a, you know, grepping through the file system or what they call agentic search, um, how it just has, like, grep through. Uh, this is for finding metadata filtering and understanding it in your codebase.

**[03:05](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=185s)** It essentially grep through, read the files, grep through more if it doesn't find the right things. And again, this is repeated on every session across, you know, every agent, um, running in, you know, uh, for the same codebase so that even if you're asking the same question or trying to do the same thing multiple times, you always

**[03:21](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=201s)** have to do this compute again. And you can see, like, in this case, six thousand tokens isn't a lot in one time, but across every session and every agent, this really starts to add up.

**[03:29](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=209s)** And if we-- You know, on the right, if this is more of a, like, Cursor style or Cursor level trace, where you have this upfront cost, where we have to, like, chunk, embed, and index the codebase.

**[03:37](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=217s)** But then you essentially have this cache of the semantic meaning so that when a f-when an agent wants to understand, you know, where or how does metadata filtering work, uh, it can simply query, you know, how is metadata filtered and get a lot, uh, get the chunks it needs and kinda the understanding it needs a lot faster

**[03:54](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=234s)** and, uh, with token savings. And again, this doesn't-- It's not a lot of savings in one time, uh, but we all, you know, we're not really running one agent anymore.

**[04:03](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=243s)** Like, I'm running, like, three at one time. So, um, there's definitely some l-long-term savings. So, uh, what we did, what we did is we built a simple CLI tool for Claude Code.

**[04:12](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=252s)** Is-- We call it TurboGrep. Um, it's essentially, you can imagine, it's just a simple way of, um, using a tree-sitter library to essentially parse through your codebase, uh, chunk it, embedding using the Voyage code model, and then upload it to turbopuffer.

**[04:26](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=266s)** Um, this is just a simple, um, file system walkthrough. Uh, there is an open source library for the V1 version, and then soon the V2 version will be, uh, open sourced.

**[04:37](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=277s)** Um, here there's a little video of example a, a tool call trace for a Claude Code where you'll see, uh, it will call the TPuff tool. Now, it's called TPuff Search Password Reset Token Generator.

**[04:49](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=289s)** This is in the, uh, Django repo. This is one of the, the repos I was testing it on. And you can see that, uh, it gets the content and then is able to kind of give the full, um, explanation to the user.

**[05:02](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=302s)** And, you know, it's very easy to say, like, "Oh, this works better," but the important thing is obviously benchmark. Let's see for real, what, what-- how much better does it work?

**[05:10](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=310s)** Uh, Cursor has their own internal, uh, context bench, and there's this paper, this public paper called Context Bench, um, where essentially the benchmark is not really testing whether or not the coding agent solved or didn't solve a problem.

**[05:22](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=322s)** It tests when it-- In the process of solving the problem, did it find certain files? Did it s-find certain lines and did it find certain symbols? Because they, you know, they kind of have this, uh, this thesis that, like, it, you know, it's also important how you get there, not just, um, like, the end goal.

**[05:39](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=339s)** The process really matters for understanding, like, are agents actually looking for the right files? So essentially, it's a human-labeled data set of, like, in order to complete this task, the, the agent should have looked at this file, these few lines, and these few symbols in order to, like, actually complete the task well.

**[05:54](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=354s)** Uh, and I tested it with three conditions. Uh, essentially raw Claude Code out of the box. Uh, then I tested it with Claude Code with a fa- uh, the max of fifty line reads at a time.

**[06:03](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=363s)** And then, uh, the same thing with the windowed reads, uh, with the TPuff Search tool. Uh, you may ask me, like, why this, like, fifty line read, uh, thing.

**[06:10](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=370s)** ... or limit. It's because it's, it became really noisy really fast. If it's just reading, like, long files, it's really hard to, like, understand, uh, and get a difference because it all ...

**[06:19](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=379s)** If it just reads a whole f- like, a thousand line file, it doesn't really make a lot of difference in the numbers.

**[06:24](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=384s)** So we'll start with the first result of it. Uh, this is precision. Precision is essentially the, [coughs] the measure of, of how many files did it read, like, in its total process, how many of them were actually golden files.

**[06:37](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=397s)** So if there was ... If the, if Claude read 10 files and eight of them were needed, it hits 80% precision. Uh, you can see the baseline, it hit, like, 65% precision, 33% on line precision, and 43% on symbol, and it kind of goes up as we add windowed grep.

**[06:52](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=412s)** And then windowed grep plus semantic search got it to, like, 87% file precision, for example. Uh, and this is also due to the fact, like, Claude Code by default, like, is really exploratory.

**[07:00](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=420s)** It loves to read as much as it can and, like, try to read everything, for example, and it kind of shows up in the 65% precision. Um, and, like, it's hard to, like, translate these numbers, but a more, like, English or, like, human version of it is that, you know, Claude Code, one in every three file reads

**[07:15](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=435s)** is actually just a completely wasted file. Um, and with windowed grep, it was one in five reads was a irrelevant file. And then with semantic search, it was only one in eight files was a, you know, quote, unquote, "wasted or irrelevant file."

**[07:27](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=447s)** And it kind of, like, scales up as you kind of add these tools.

**[07:30](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=450s)** And, you know, obviously this, this is already, like, pretty good. Uh, then we have recall. Recall is essentially how many of the needed files did it find. So for example, if there was 10 files in the task that it should have found, if Claude found five of them, five files in its total trajectory, and only three of

**[07:46](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=466s)** them were actually these golden files, it would hit 30% recall. Um, by default, again, uh, Claude Code actually does win the file recall. And again, part of this is because it just loves to explore every single file it can.

**[07:58](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=478s)** Um, then we have line recall, where it drops a lot more. This is kind of a ... Because it loved to read a lot of files, but also read to le- read a lot of files that didn't have a lot of, uh, golden context lines.

**[08:10](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=490s)** So you can kind of see that even though it did explore a lot, it also kind of explored the wrong things a lot. And then with grep and grep plus semantics, or windowed grep and windowed grep plus semantic search, kind of about the same recall.

**[08:20](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=500s)** Uh, you can kind of see on the right, like, kind of the, what happened with the behavior between these three conditions. Uh, and you may be thinking like, "Well, you know, semantic search didn't really, like, add improvements here.

**[08:29](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=509s)** Like, what, what, what went wrong?" Like, actually some decreases. And we can, like, dig in a little further into the recall numbers for certain tasks. This was across, uh, 50 tasks by default.

**[08:38](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=518s)** Uh, but if we break it down into where semantic search won, you know, quote, unquote, "won," and where just, like, windowed grep won, we see some stark differences between, like, certain tasks performed a lot better with semantic search, uh, allowed, and then certain tasks performed a lot better with, with no semantic search.

**[08:54](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=534s)** And this kind of proves, um, you know, certain tasks require s- different types of tools. For example, when semantic search won, uh, it was really good at finding a lot of behavior adjacent files that didn't have the same kind of keywords.

**[09:06](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=546s)** For example, it was like ... I think one example off the top of my head was with trying to, like ... It was, like, multi... Like, first handle lots of different ORMs that have to, like, handle across, uh, different libraries, and it didn't by default, the keyword search didn't by default find all of them, but behaviors, uh,

**[09:19](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=559s)** semantic search was able to kind of, like, understand these are all related files. Uh, and then grep won when it was really good at just ... The task was a lot about, like, tracing through imports, and if it, like, was able to find the keywords in, like, the first or second, uh, tool call, it was able to,

**[09:34](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=574s)** like, just keyword search through that and find the relevant files. So again, it's like two different types of, uh, how to find files, but they kind of lead to, like, really different results.

**[09:43](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=583s)** So in summary, like, what does this mean? Well, we, we saw semantic search, like, did boost precision quite a bit. Uh, and we, like, kind of understand, like, grep and semantic search kind of find different code different ways.

**[09:55](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=595s)** Um, and an interesting thing to note as well was, um, these numbers weren't as great as Cursor's because part of, like, part of Claude Code is it's built for just grepping.

**[10:05](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=605s)** Like, that's, that's what Anthropic kind of focuses it on. Like, it's not built to under- like, to really understand, like, when to call semantic search or how to call it.

**[10:14](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=614s)** Uh, we kind of, like, add it as an extra tool, and it's like, "Hey," like, "here's this cool tool. You probably should use it sometimes," but it's very hard for it to have a true understanding of when to use it, why to use it, uh, versus, like, like, for example, Cursor's Composer model, they understand this is a

**[10:27](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=627s)** built-in tool that, um, it knows when and how to use it, and that's why they saw this, like, 23 and a half perfor- uh, percent, uh, performance gain. Uh, so, like, in summary, uh, you know, we think long-term winners will find con- kind of provide these lightweight tools to find the right context in various different ways, and

**[10:43](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=643s)** I think it's something important to think about. Uh, you can't just, like, grep through everything, unfortunately, in a file system. Uh, we think there's a lot of different ways to access lots of different types of information, uh, and the people that provide these, like, easy tools to provide, to shrink down these billion context windows into the right

**[10:58](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=658s)** million, uh, will win in the long term. Um, that's the general talk. Thank you. If you have any questions, feel free to come up. [audience applauding]

**[11:07](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=667s)** I have my own idea of what semantic search is, but could you define what you, what your definition is of semantic search?

**[11:13](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=673s)** Sure. Uh, so this was just, uh, just doing vector search. It was just performing vector searching, uh, embedding it using Voyage's code model, and then just embedding the th- the, the query, um, query sentence or, uh, query tokens, and just sending them back to Tur- to turbopuffer.

**[11:28](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=688s)** Yeah.

**[11:29](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=689s)** Uh, sorry. But which, uh, embedding model are you using?

**[11:32](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=692s)** Uh, voyage-code-3.

**[11:34](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=694s)** Okay. And which vector DB?

**[11:36](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=696s)** turbopuffer.

**[11:37](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=697s)** Ah, okay. [laughs]

**[11:38](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=698s)** Yeah.

**[11:38](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=698s)** Sorry. [laughs]

**[11:39](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=699s)** Oh, no worries. Yeah, yeah. Yeah, for those, for those who are unfamiliar with turbopuffer-

**[11:43](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=703s)** That's all right

**[11:43](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=703s)** ... we are the, we are the vector database that powers companies like Cursor, Anthropic, Notion. So when you use something like Cursor, uh, you have by proxy used turbopuffer.

**[11:53](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=713s)** Um, so you may know us just not by name, I guess.

**[11:58](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=718s)** So...

**[11:58](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=718s)** I just wanted to ask, you may not have a benchmark for this, but how does it perform on shit code?

**[12:04](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=724s)** Oh, that's, that's tough. I mean, it's hard to say.

**[12:08](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=728s)** Is grepping better or is semantic better for code that- That sort it out

**[12:12](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=732s)** Uh, so I think it works best when there's a lot of d- like, comments-

**[12:17](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=737s)** Mm-hmm

**[12:17](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=737s)** ... on code, uh, because it kind of provides that semantic meaning

**[12:20](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=740s)** So working alongside, like, documentation that's kind of inline?

**[12:22](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=742s)** Yeah, if it's like inline documentation, that was like a big, um, boost. I believe, uh, one of the repos I remember, like, looking through some trajectories and, like, asking Claude, be like, "Why did it perform so well here versus not?"

**[12:32](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=752s)** And it was when it, it kind of explains to me like, um, when I was looking through as well, like, those with, like, really good comments, for example, just, like, comments about the function, it's able to, like, really understand a lot more 'cause you, you kind of give this context to the model and the embedding model so

**[12:45](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=765s)** then it can, like, actually search better. Um, 'cause that's, that's part of it. Like, the, the embedding i- and, uh, is not the hard part. It's, like, figuring out what meaning really is of that chunk.

**[12:56](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=776s)** Yeah.

**[12:58](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=778s)** Okay.

**[12:58](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=778s)** Yeah, you may have, you have, you've mentioned some of it now, but of course semantic search is just similarity search, so if your query doesn't really match the format of what you're querying against, then you get some kind of innate distance.

**[13:12](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=792s)** Do you do any kind of pre-processing of what your, uh, of the target data before you... Like, do you do any parent-child where the parent is query-ish and the child is the real code?

**[13:23](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=803s)** Or how do you-

**[13:24](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=804s)** In, in this case, it was just simple, just-

**[13:26](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=806s)** Yeah

**[13:26](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=806s)** ... just the code.

**[13:26](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=806s)** Just the raw code?

**[13:27](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=807s)** Yeah, just the raw code, just as a thing. But, um, uh, I can't speak for, like, how these more complicated and sophisticated customers use this, but I can imagine it's definitely something of providing not just code level meaning, but, you know, as you said, at least a parent-child relationship of like-

**[13:40](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=820s)** Yeah, like the authentication flow. Like, that could be a good query to do a similarity search against, but the code itself is more, like, raw code, so.

**[13:47](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=827s)** Yeah. Yeah. Like, Cursor has their own embedding model, which I think kind of helps with this, of like how do you translate code into more of, like, a human level-

**[13:54](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=834s)** Yeah

**[13:55](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=835s)** ... like, query. And I mean, they're kind of been experts on that. I can't speak for how they do it, but I just know they do do that.

**[14:01](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=841s)** Yeah.

**[14:01](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=841s)** Yeah.

**[14:01](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=841s)** I think they actually do what you said, like they create fake comments on top your, of your code, and they embed the code with the comments.

**[14:09](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=849s)** Yeah.

**[14:09](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=849s)** So that's how they can have, like, the higher recall when, uh-

**[14:14](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=854s)** Oh, okay. Yeah

**[14:15](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=855s)** ... they search all the code.

**[14:15](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=855s)** So they add, they kind of inject comments?

**[14:17](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=857s)** Yeah. Yeah.

**[14:18](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=858s)** Yeah, something like that I think definitely could work, yeah.

**[14:21](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=861s)** Interesting.

**[14:21](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=861s)** In the back?

**[14:22](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=862s)** Yeah. I was gonna ask, like, how do you see, uh, I guess, the vector database, uh, kind of working with the Rennis and, and how, like, when do you encode, like, long term memory to reduce the size of the, uh, database?

**[14:38](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=878s)** I mean, I think it depends. Like, obviously the easiest way, like, people love grepping because it's zero cost. Like, if you're able to, like, download everything to your local file system and just, like, grep through it, like, yeah, that works.

**[14:48](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=888s)** Um, I think vector DBs are built for essentially, like, multiplayer and, like, this, like, super [cough] maybe in a sense, like, hard to understand or, uh, complicated relationships between lots of data.

**[14:58](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=898s)** For example, like a knowledge base, like a Notion. Like, you can imagine kind of hard to, like, really grep through that really easily on your local machine. Like, it's in a sense best to, like, have that vectorized, uh, for the agents.

**[15:09](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=909s)** Um, and even stuff, like we have customers doing stuff like with multimodal data. Like, you can't really grep through a video file. You can't grep through an audio file.

**[15:15](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=915s)** You can't grep through an, an image file. Like, maybe you can glob on the, on the filename, um, but to, like, get a true understanding the kind of multimodal datas as well is, that's something that we find a lot of customers are doing.

**[15:26](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=926s)** Um, so and it just kind of depends on the workload and, um, I, I, yeah, if you're, if you're hitting qu- like at some sort of even, like, miniature scale, like a vector DB kind of like helps offload a lot of this, this work into, like, you know, cached compute- cache this semantic meaning.

**[15:42](https://www.youtube.com/watch?v=zKk7sDMGDEQ&t=942s)** Um, any other questions? Perfect. Thank you all. [audience applauding] [upbeat music]
