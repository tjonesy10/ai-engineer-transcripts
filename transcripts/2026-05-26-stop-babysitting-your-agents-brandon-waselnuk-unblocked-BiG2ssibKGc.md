---
title: "Stop babysitting your agents... — Brandon Waselnuk, Unblocked"
video_id: "BiG2ssibKGc"
url: "https://www.youtube.com/watch?v=BiG2ssibKGc"
upload_date: "2026-05-26"
date_precision: "exact"
duration: "18:54"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3956
---

# Stop babysitting your agents... — Brandon Waselnuk, Unblocked

[Watch on YouTube](https://www.youtube.com/watch?v=BiG2ssibKGc) · uploaded 2026-05-26 · 18:54 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/BiG2ssibKGc-stop-babysitting-your-agents-building-context))

## Transcript

**[00:00](https://www.youtube.com/watch?v=BiG2ssibKGc&t=0s)** [upbeat music] Hello, everybody.

**[00:16](https://www.youtube.com/watch?v=BiG2ssibKGc&t=16s)** It's good to see you. I'm Brandon. I work at Unblocked. It's a great place. Uh, and my goal is to make it so that you don't have to babysit your agents anymore.

**[00:24](https://www.youtube.com/watch?v=BiG2ssibKGc&t=24s)** Um, I'm sure we all have a different take on what that means. What I think of is care and feeding. Basically, agents, whenever you spawn it by typing claude in your CLI, let's assume, whatever tool you may use, they exist, and it's like a brilliant software engineer has just spawned, and it knows nothing about what it needs

**[00:39](https://www.youtube.com/watch?v=BiG2ssibKGc&t=39s)** to do, and knows nothing about your org. It's completely zero context in its head. So typically what happens is people have to move through building that context, which we'll go through in the beginning.

**[00:50](https://www.youtube.com/watch?v=BiG2ssibKGc&t=50s)** But first, what I'm gonna cover today pretty quickly is three myths about how you can stop babysitting your, uh, your agents, and then three lessons that we learned the hard way building a context engine at Unblocked.

**[01:01](https://www.youtube.com/watch?v=BiG2ssibKGc&t=61s)** So our product basically provides this context for agents, and we'll tell you a bit about how we built that, techniques to care about, and I'll show you a repo we actually constructed at our workshop yesterday that will be open source at the end of the week, uh, which has one component of what's in a context engine, which

**[01:16](https://www.youtube.com/watch?v=BiG2ssibKGc&t=76s)** you can lift for yourself and bring into your org if you'd like.

**[01:19](https://www.youtube.com/watch?v=BiG2ssibKGc&t=79s)** So not long ago, you were the context engine. If you think about that when you're writing code, you thought about everything. You knew everything. You figured it all out.

**[01:28](https://www.youtube.com/watch?v=BiG2ssibKGc&t=88s)** You were dealing with that. And now what's weird is you're in a weird state where you are actually the context engine for your agents. So a useful way to think about this is: how did you build context when you showed up at a company?

**[01:39](https://www.youtube.com/watch?v=BiG2ssibKGc&t=99s)** So day one, you had probably nothing, but you were really smart. You finished school. I don't know, maybe some self-learning. Then over time, you accumulate context by doing stuff at work, meeting market, meeting your team, being like, "Here's a PR," getting it rejected, all these good things built up a lot of your capabilities.

**[01:56](https://www.youtube.com/watch?v=BiG2ssibKGc&t=116s)** And then finally, you became very good at your job because you asked good questions, and you knew how to gather accurate context and shred stuff that wasn't helpful for you.

**[02:07](https://www.youtube.com/watch?v=BiG2ssibKGc&t=127s)** This is where we're at right now. Most people here, if you look at the bottom, is in the you-are-the-context-engine stage because you're either dealing with the early phases of AI, which was just fancy autocomplete, or you're in an agentic IDE where you're triggering every job.

**[02:22](https://www.youtube.com/watch?v=BiG2ssibKGc&t=142s)** What we see with all these businesses that work with us in their AI adoption is it's usually at a varying level of this. This has been adapted from Basim Eldes' work.

**[02:30](https://www.youtube.com/watch?v=BiG2ssibKGc&t=150s)** Um, if you check him out later, great engineer. But basically, this is the type of ladder that we're dreaming for, and far on the side is, like, a dreamy future that maybe Codex figured out, I think.

**[02:40](https://www.youtube.com/watch?v=BiG2ssibKGc&t=160s)** I didn't see Ryan's talk, unfortunately. But everyone else is kind of trying to get there. In order to move through this, you want to get to the curated context layer.

**[02:49](https://www.youtube.com/watch?v=BiG2ssibKGc&t=169s)** That is typically what a lot of teams are doing by creating static repos. So static stores of a bunch of context that says key things about their company. These can include, of course, CLAUDE.md files, AGENTS.md, that-- those types of tooling.

**[03:01](https://www.youtube.com/watch?v=BiG2ssibKGc&t=181s)** But usually, people start to put a bunch of other key corporate context into an area that agents can access to pull data from. The issue with that is those are static content pieces, of course, so someone has to maintain and up them or, sorry, update them.

**[03:14](https://www.youtube.com/watch?v=BiG2ssibKGc&t=194s)** As well as they don't have, uh, the availability of, you know, actual raw runtime data. There's just a bunch of information that engineers obviously need that don't go into these static layers that you're starting to see, which typically look like a file system.

**[03:26](https://www.youtube.com/watch?v=BiG2ssibKGc&t=206s)** Wow. Context engine. What this needs to do is basically have all that static content, of course, but also be able to, at runtime, when a query comes through from the software engineer, typically, "How do I implement this feature?"

**[03:39](https://www.youtube.com/watch?v=BiG2ssibKGc&t=219s)** At runtime, it's able to pull all that static source across your entire corporate knowledge corpus, essentially, whether it's in many SaaS apps, different systems of record, and pull in the runtime signals in order to analyze, reason across all those surfaces, all those different data stores, and then run exhaustively to actually find all of the things that are

**[03:59](https://www.youtube.com/watch?v=BiG2ssibKGc&t=239s)** important and then send a token-optimized, AKA small, response to the agent with all the details it needs to then execute its next steps. So you'll see through this, but typically that means getting the best context up front makes all agent choices and actions after that even better.

**[04:17](https://www.youtube.com/watch?v=BiG2ssibKGc&t=257s)** So if you give it, for example, a key research packet of like, "Hey, I want to do a new integration," and it-- you drop a packet so that it creates a good plan and that information says, "Here's our patterns.

**[04:27](https://www.youtube.com/watch?v=BiG2ssibKGc&t=267s)** We use factory pattern. We do these things," like all the things about your organization, it's then able to trigger its background agent jobs to go grep your code base to do the things it needs to with higher accuracy, which means it's more token efficient and it gets the job done faster.

**[04:42](https://www.youtube.com/watch?v=BiG2ssibKGc&t=282s)** This is the problem from our, our friend Karpathy. The gap is not intelligence at this point [chuckles], it is context.

**[04:49](https://www.youtube.com/watch?v=BiG2ssibKGc&t=289s)** Though mythos sounds pretty cool. Um, so the problem is people think that access is the answer, but it is not understanding. So providing your agent tools with MCPs, with pipes to different sets allows it to access that.

**[05:04](https://www.youtube.com/watch?v=BiG2ssibKGc&t=304s)** But you have to remember, you day one when you showed up at work, you don't know where things are, and you definitely don't know what you don't know. So there's probably some service over there you've never heard of before in your life.

**[05:16](https://www.youtube.com/watch?v=BiG2ssibKGc&t=316s)** You're working on a thing. Your agent's like, "Oh, I did it. I wrote the whole code from scratch." And then your senior engineer is like, "Hey, bro, we have a service," and denies you. [chuckles]

**[05:26](https://www.youtube.com/watch?v=BiG2ssibKGc&t=326s)** So one thing you'll see is we actually triggered this task that's a real prompt. You'll see data later in this, uh, slide about the outcomes. We did it with Unblocked, a context engine, and then without one, but it had an MCP access to each SaaS tool that was required to get the job done.

**[05:41](https://www.youtube.com/watch?v=BiG2ssibKGc&t=341s)** And I'll show you the differences. The short story is you kind of get this. The naive run, which just had the MCP access, basically passed all the code checks it compiled, but the senior engineer was like, "This is totally wrong, and what it tried to do would have broken our entire system if we had shipped it."

**[05:58](https://www.youtube.com/watch?v=BiG2ssibKGc&t=358s)** So three myths about building context. The first, if I do naive RAG over my docs, that is context. Unfortunately, that does not work. [chuckles] Naive RAG picks a bunch of things.

**[06:09](https://www.youtube.com/watch?v=BiG2ssibKGc&t=369s)** It puts a data store there, and the agent can then crawl across that data store. But it typically falls down because there's something known as satisfaction of search. This is a known phenomenon in radiology, but the short story is, if you get an X-ray, because let's say you have a lung problem, the radiologist will scan, and when

**[06:25](https://www.youtube.com/watch?v=BiG2ssibKGc&t=385s)** they find something, they're like, "Oh, there's something on your lung." They stop looking 'cause they think they found the answer to the symptoms you have told them, and this is very bad in medical health, of course, 'cause there may be other things wrong.

**[06:37](https://www.youtube.com/watch?v=BiG2ssibKGc&t=397s)** So what happens with an agent is if you say, "Make a Zendesk integration," it will go, it might call an MCP, and the first piece of data it finds, it goes, "Oh, this, this must be the pattern."

**[06:47](https://www.youtube.com/watch?v=BiG2ssibKGc&t=407s)** It stops looking. So the issue is if it's not exhaustive, it will not find the actual root cause, or it may not find the correct best way to implement, and just a bunch of other problems can happen.

**[06:57](https://www.youtube.com/watch?v=BiG2ssibKGc&t=417s)** And basically, by the time the agent output is done, you read it as an engineer and go, "No." And then you're in a doom loop, where you're like, "Let me correct you.

**[07:04](https://www.youtube.com/watch?v=BiG2ssibKGc&t=424s)** It's actually over here. I'm gonna point to file." And so you're babysitting again. If I just connect enough MCPs, I'm done. I think I've spoken to that. They're there.

**[07:12](https://www.youtube.com/watch?v=BiG2ssibKGc&t=432s)** They're pipes. That's great, but they don't provide understanding or reasoning across it. And then finally, we did think this for a while. We dreamed of the one million context window.

**[07:22](https://www.youtube.com/watch?v=BiG2ssibKGc&t=442s)** It's here. I don't know if anyone's ever whacked it full with something and then tried to get the agent to do anything. [chuckles] It can't. Um, it basically just can't reason over that much data.

**[07:31](https://www.youtube.com/watch?v=BiG2ssibKGc&t=451s)** It's just not super helpful. It just sits there as there's no entities and relationships, and there's all these things that we need for these agents to be most effective.

**[07:39](https://www.youtube.com/watch?v=BiG2ssibKGc&t=459s)** Um, so the bigger context window does not solve it. There's a bunch of compute reasons why even if we got to a hundred million in a context window, it's still not gonna help other than needle and haystack problems, if you're obviously like find, find Wal-Waldo.

**[07:53](https://www.youtube.com/watch?v=BiG2ssibKGc&t=473s)** So basically, this is what we see. The classic waterfall. Code that compiles is what the agent can see. But typically today, they miss all of this 'cause it can't see it.

**[08:03](https://www.youtube.com/watch?v=BiG2ssibKGc&t=483s)** It doesn't know if it's there. It would have to run for so long grepping in a session to actually get your factory patterns or other things across your code base that you burn a bajillion tokens.

**[08:12](https://www.youtube.com/watch?v=BiG2ssibKGc&t=492s)** And then when you close that terminal window, buh-bye. [chuckles] You gotta just do it again, and no one wants to repeat this cost.

**[08:19](https://www.youtube.com/watch?v=BiG2ssibKGc&t=499s)** So this is why you need a context engine. It understands who you are and what information actually matters. So a key component of this is a social graph because you use that as a pivot point.

**[08:30](https://www.youtube.com/watch?v=BiG2ssibKGc&t=510s)** Because if I ask how to do a Zendesk integration, the context engine should know which code bases I work in, where my PR history is, who I work with, and what I mean when I say that.

**[08:40](https://www.youtube.com/watch?v=BiG2ssibKGc&t=520s)** Because at a large org, we deal with companies that have twenty thousand members that are-- that are customers of ours. It's very different. [chuckles] So you need to be able to reason that.

**[08:50](https://www.youtube.com/watch?v=BiG2ssibKGc&t=530s)** And by the way, a context graph is an incredibly useful technique for building these things. We'll talk about it. It should resolve conflicts. I don't know how many times I've looked at source code that's running in main, and we go, "Yeah, that's the source of truth."

**[09:01](https://www.youtube.com/watch?v=BiG2ssibKGc&t=541s)** But there's a Slack conversation where the CTO says that was implemented wrong. Which is right? The context engine must be able to settle that debate. And by the way, a con-- a graph of-- social graph helps with that because if you see the CTO saying in the [chuckles] Slack thread, "That's wrong," the CTO is probably right.

**[09:18](https://www.youtube.com/watch?v=BiG2ssibKGc&t=558s)** So the context engine reasons about that and goes, "Well, the code says this. Slack says this. That's the CTO. We should probably tell the agent what the CTO said, and of course, provide it the source code," et cetera.

**[09:29](https://www.youtube.com/watch?v=BiG2ssibKGc&t=569s)** So it parses what's true. So it handles truthiness. That's a tough problem. We have a lot of techniques in our product to solve it. It is not fully solved. [chuckles]

**[09:37](https://www.youtube.com/watch?v=BiG2ssibKGc&t=577s)** It should respect permissions and governance. This is pretty basic. It's one of the reasons this is delivered over MCP is you can carry the OAuth model through for data governance and a bunch of other reasons that matter in scaling businesses.

**[09:48](https://www.youtube.com/watch?v=BiG2ssibKGc&t=588s)** I mean, as soon as you're [REDACTED:age], typically this matters 'cause some data should not be accessible to others. So when you build your engine, you do not wanna put everything in there, especially when you think about we ingest Slack conversations and Microsoft Teams convos.

**[10:01](https://www.youtube.com/watch?v=BiG2ssibKGc&t=601s)** So if it's you, we will return responses from private chats. But if someone else asks a question, we will never show them private chats that aren't theirs. That's just one easy way to think about it.

**[10:12](https://www.youtube.com/watch?v=BiG2ssibKGc&t=612s)** Ooh. And it should deliver the right context to the right model at the right time in a token optimized way. This is how ours works. So the short is we ingest a bunch of data sources.

**[10:21](https://www.youtube.com/watch?v=BiG2ssibKGc&t=621s)** It sits in our engine. We have six key differentiators, which I'll go into in a sec. And then on the output side, there should be many surface areas where agents and humans are able to interact with the context engine.

**[10:31](https://www.youtube.com/watch?v=BiG2ssibKGc&t=631s)** One of ours is simple. Human engineers in Slack just chat with it and ask it questions all the time to get data they need. I'll show you an example.

**[10:39](https://www.youtube.com/watch?v=BiG2ssibKGc&t=639s)** Um, but then, of course, agents. As you move to background agents, they need a context engine in order to run headlessly or to run in the background or run in the cloud because they have to be able to ask questions of a machine, not a person.

**[10:51](https://www.youtube.com/watch?v=BiG2ssibKGc&t=651s)** 'Cause otherwise you're not gonna wake up to a PR. You're gonna wake up to a, "Am I allowed to use this tool?" And that's not helpful. So these are the six.

**[10:59](https://www.youtube.com/watch?v=BiG2ssibKGc&t=659s)** We're gonna move at pace. But the short is, I've talked to a lot of these, but these are kind of marketing terms. Unified system context, so it should be able to reason across all of your systems of records.

**[11:08](https://www.youtube.com/watch?v=BiG2ssibKGc&t=668s)** It has to be able to do targeted retrieval.

**[11:12](https://www.youtube.com/watch?v=BiG2ssibKGc&t=672s)** Conflict resolution, as described, there are many times [chuckles] where the docs and this and that are conflicting, so how do you settle that? That data governance problem, so secure access model, personalized relevance, building social graphs, knowing who you are, who you work with, and finally, of course, token optimization.

**[11:26](https://www.youtube.com/watch?v=BiG2ssibKGc&t=686s)** This is becoming a pretty big issue. A lot of benefits you get on token optimization is just by having a context engine 'cause you don't rerun those greps for the agent to know.

**[11:36](https://www.youtube.com/watch?v=BiG2ssibKGc&t=696s)** But also with an engine, if you reason across everything, it's then able to compress the response into exactly what the agent needs and only send that back as an answer.

**[11:47](https://www.youtube.com/watch?v=BiG2ssibKGc&t=707s)** That task I talked about, I'm not gonna lie, we asked Claude to do the comparison, so it made these bar charts and numbers, but it did pull out all the key points of this.

**[11:56](https://www.youtube.com/watch?v=BiG2ssibKGc&t=716s)** That same prompt, one was naive. It had all the MCPs it needed to get the data, and the other had our context engine only. This is the difference across key principles of engineering.

**[12:07](https://www.youtube.com/watch?v=BiG2ssibKGc&t=727s)** But these are funny. It, like, didn't catch that we used Bedrock as a, a fallback. It shipped, like, bugs. There was one that broke the custom callers. The short story is, if you're working at any form of scale, again, twenty plus, agents are just gonna try to mock things, and it'll look like prototype.

**[12:22](https://www.youtube.com/watch?v=BiG2ssibKGc&t=742s)** It's not mergeable. If you get a context engine, when I put up this PR, our senior engineer for the one with the engine basically gave me a nitpick and was like, "Yep, you can merge this.

**[12:31](https://www.youtube.com/watch?v=BiG2ssibKGc&t=751s)** Just, just fix that." Great. These are some of our hard lessons. [laughs]

**[12:38](https://www.youtube.com/watch?v=BiG2ssibKGc&t=758s)** We did try to optimize for access. Now understand, we're like, "The model will handle this." Like, the agent's totally gonna figure it out. It'll collapse into mythos or whatever.

**[12:45](https://www.youtube.com/watch?v=BiG2ssibKGc&t=765s)** It, it hasn't. It's been years. So we were like, "We have to solve this problem another way." And I think that's correct based on actually Anthropic's launch last night with cloud agents and Ryan's talk this morning.

**[12:54](https://www.youtube.com/watch?v=BiG2ssibKGc&t=774s)** You have to get context into the harness, and an engine is the way to do that. We hid conflicts instead of surfacing them. The agent would actually just pick when we found conflicts at first 'cause we were like, "It can't be that bad."

**[13:05](https://www.youtube.com/watch?v=BiG2ssibKGc&t=785s)** It's that bad. So solving, [laughs] solving conflicts is an important problem. And then finally, this is a really fun one. We thought as good answers happened, we actually got feedback loops on those, so we were caching them for latency.

**[13:16](https://www.youtube.com/watch?v=BiG2ssibKGc&t=796s)** If you cache a good answer, basically it's like when you write docs, right? The moment you write it, it's no longer valid because things are changing. So if you cache a correct answer, and then tomorrow someone asks the same question and you answer it, you, you probably lied to them now because things probably changed in a twenty-four

**[13:30](https://www.youtube.com/watch?v=BiG2ssibKGc&t=810s)** hour clock, so the system is not the same. Obviously, some questions I'm sure are stable, but this led to a lot of problems, so I highly recommend against even if it's optimized.

**[13:40](https://www.youtube.com/watch?v=BiG2ssibKGc&t=820s)** This is where AI forward teams are. They're using context engines in all of these cases. So I know we're all engineers, but I'm sure that we support others in our orgs, like a ask engineering channel.

**[13:53](https://www.youtube.com/watch?v=BiG2ssibKGc&t=833s)** Our context engine, it sits in every customer's ask engineering channel. It detects if a question is asked, it scores confidence, and then it responds automatically. So when support teams, sales teams, whoever's like, "Hey, what's running in prod?

**[14:06](https://www.youtube.com/watch?v=BiG2ssibKGc&t=846s)** What's this?" The context engine just answers them and deals with the issue, just like it would answer an agent asking for data. Um, so there's a lot of ways like that use case I just talked about, but then ticket enrichment, triage, incident management, obviously working with your agents and coding.

**[14:22](https://www.youtube.com/watch?v=BiG2ssibKGc&t=862s)** These are all great ways that you get tons of leverage out of getting one of these into place.

**[14:29](https://www.youtube.com/watch?v=BiG2ssibKGc&t=869s)** Teams then customize them, so most fork. We have like a cookbook. They take that repo. The cookbook's full of skills. Um, but then you dev- devise your skills with your standard operating procedures.

**[14:38](https://www.youtube.com/watch?v=BiG2ssibKGc&t=878s)** You obviously can build your own workflows, whether you do that as a skill or some other technique. And then, of course, custom agents. All of these can leverage that same context engine, so you just get a huge amount of leverage.

**[14:50](https://www.youtube.com/watch?v=BiG2ssibKGc&t=890s)** This is what I'm trying to leave you with. An agent should write code that feels like it was written by someone who's been on your team for years. Like, that's just like we should expect that by now, and this is one of those techniques to get you there.

**[15:02](https://www.youtube.com/watch?v=BiG2ssibKGc&t=902s)** I can do a brief QA and I can give a demo. I have three minutes left, so what's your preference? [laughs] Demo. Cool. So this is the tool I talked about at the workshop.

**[15:12](https://www.youtube.com/watch?v=BiG2ssibKGc&t=912s)** We're gonna open source it. This is one component of a key-- of a social graph. And so

**[15:19](https://www.youtube.com/watch?v=BiG2ssibKGc&t=919s)** when you run it, this will be available, I think it's Monday, we're gonna actually open source. It's closed source right now. There's a whole setup, but we had a bunch of teams hack against it and ship code.

**[15:27](https://www.youtube.com/watch?v=BiG2ssibKGc&t=927s)** But basically it will build you one of these. Uh, I'm gonna zoom in. This is our engineering org. As you can see, there's different nodes and edges, a basic graph, but it's a social graph.

**[15:37](https://www.youtube.com/watch?v=BiG2ssibKGc&t=937s)** Rasheen is a goddamn machine. So he-- that's how much he ships is by the size of the node. If we go look at-- This is algorithmic, procedurally generated, so you'll see the tool.

**[15:46](https://www.youtube.com/watch?v=BiG2ssibKGc&t=946s)** But in short, you can see on the right who he's working with. Sorry, this screen is, like, kind of small.

**[15:52](https://www.youtube.com/watch?v=BiG2ssibKGc&t=952s)** Great. Kind of worked. Um, so you can see who he works with, whose code he reviews, what area, uh, he worked in. We use labeling with an API key from Anthropic.

**[15:59](https://www.youtube.com/watch?v=BiG2ssibKGc&t=959s)** Oh God, now it looks terrible. Let's zoom in.

**[16:03](https://www.youtube.com/watch?v=BiG2ssibKGc&t=963s)** A little better. Um, sorry. It's a fun tool. But basically this expert graph would allow you to, when a query comes across, we go, "Oh, you're Rasheen. You work with these people."

**[16:13](https://www.youtube.com/watch?v=BiG2ssibKGc&t=973s)** Great. It'll pivot on that data. It'll then zoom into the code bases that he's dealing with. So when you as an engineer ask maybe not the best prompt of all time, but you're like, "Hey, I gotta get this done.

**[16:24](https://www.youtube.com/watch?v=BiG2ssibKGc&t=984s)** There's a bug. Gotta fix it," it'll know who you are. It'll pivot on that. It'll probably find the bug that's, like, correct. And again, it'll use this component to do a bunch of things and make decisions as it traverses in order to reason to give the agent the exact answer that it needs.

**[16:38](https://www.youtube.com/watch?v=BiG2ssibKGc&t=998s)** So this, this tool, like, generates this for you. You just point it at your code repo. It'll do a construction. Um, but it do-- it does things like creates experts across, like, various areas in the business, so in our libs, our services.

**[16:50](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1010s)** I'm quick, quick scrolling. Apologies. We got time. You can check a heat map grid of who works with each other, like who reviews what, who authors what. You can check peer tables, you know, who Andre works with, [laughs] et cetera.

**[17:01](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1021s)** So this data available in a context engine, very useful. Uh, and again, this will be open source. Uh, if-- I think you got a badge scan, I'll, I'll just email you all as soon as it's open source if that's cool.

**[17:12](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1032s)** Another quick demo. Ghostty, my boy. So in this one, I actually used our MCP, and I just straight up said, "How do I con-- make a new first class integration to Zendesk?"

**[17:23](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1043s)** I just said use the MCP. It would probably have picked it up, but I wanna make sure for this demo that it did. It ran-- it just chose to use our research task tool.

**[17:31](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1051s)** You can see that it constructed a query, so the agent did that based on the shape of our MCP, so it wrote the right query, ran that. It did effort high for reasoning.

**[17:39](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1059s)** It got the data back, then it triggered its explore agents. This is key 'cause now they're exploring the right place after this research packet came in. Great research results.

**[17:47](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1067s)** Did the thing, did the thing, wrote me a plan. So if you look at this plan, you do not know my source. That's fair. But if we just scan it, like, it found all the things that matter, like registering our provider, obviously.

**[17:59](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1079s)** We have a factory pattern. Um, I'll just scroll through, but, like, the library modules, client. Like, this is, like, one hell of a plan is the short story, and it's, like, pretty correct.

**[18:08](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1088s)** I would probably prompt this a couple more times to get it totally right, but at any time while it's executing, it's able to keep calling our MCP. So typically what we see is use the engine for planning, run execution, and then basically as you get to code review, leverage your engine again, 'cause that engine is very good

**[18:25](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1105s)** at code review, and it's extremely good at planning.

**[18:29](https://www.youtube.com/watch?v=BiG2ssibKGc&t=1109s)** That's all the time I have, so thank you all very much. I appreciate it. Uh, I'm at a booth at G sixteen, so come by if you have questions. [audience applauding] [upbeat music]
