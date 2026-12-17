---
title: "Mergeable by default: Building the context engine to save time and tokens — Peter Werry, Unblocked"
video_id: "5ID22ACI7IM"
url: "https://www.youtube.com/watch?v=5ID22ACI7IM"
upload_date: "2026-05-03"
date_precision: "exact"
duration: "1:41:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 15306
---

# Mergeable by default: Building the context engine to save time and tokens — Peter Werry, Unblocked

[Watch on YouTube](https://www.youtube.com/watch?v=5ID22ACI7IM) · uploaded 2026-05-03 · 1:41:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/5ID22ACI7IM-mergeable-by-default-building-context-engine-save))

## Transcript

**[00:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=0s)** [upbeat music] All right. Thanks everyone.

**[00:15](https://www.youtube.com/watch?v=5ID22ACI7IM&t=15s)** Sorry about the wait. Um, [chuckles] this is gonna be a, a, a bit of a strange session because, um, there is a workshop component to this, so, uh, I guess everyone will be coding on their laps. [chuckles]

**[00:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=27s)** Sorry. Um, but anyways, sorry, I'm Peter, and, uh, this is my colleague, Brandon.

**[00:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=32s)** Hey.

**[00:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=33s)** Um, so we're, we're gonna break this, this session into two different parts. One is a, um, sort of a talk that I'm gonna give about what context engines are, are useful for and, and how you might go about building one, what to think about.

**[00:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=46s)** Um, and then we'll, we'll launch into the, uh, the second part of it. So, um, just briefly, um, quick, quick agenda. We're gonna talk about three myths that are circulating, uh, right now about, about context engines.

**[01:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=61s)** And then w- I'll, I'll go over a couple of less- or a few lessons, uh, that we learned along the way building one of these things. Um, and then finally, we'll do this.

**[01:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=71s)** So we're gonna build a social engineering graph. Uh, this is a component that is super useful in a context engine. And first, just a show of hands, does everyone know what I mean by context engine, or does anyone want clarification on that?

**[01:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=87s)** Yes, please.

**[01:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=87s)** Okay. So, uh, in the world of AI agents, uh, you have agents that, uh, when you start off and you start coding, they are basically at ground zero. They have no context about your code, your organization, nothing.

**[01:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=103s)** Okay? So typically, what happens is, the first thing they do is they start to rip around your code base, uh, based on the task that you give them to try to gain some understanding, uh, sort of background understanding before they start to do their task.

**[01:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=117s)** So context engineering is, is kind of the art of supplying, uh, all the context that you need, and most importantly, none of the context that you don't need, in a highly optimized way, so that when the agent starts to run, it executes the task, uh, in a streamlined way that's in line with your organization's best practices and

**[02:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=139s)** expectations and so on. Okay. So we'll get to this after.

**[02:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=146s)** So not long ago, [chuckles] as in, like, four years ago or less, uh, you were the context engine. Okay? So when, when your agent needed something, um, you would prompt it, you'd grab the, the issue ticket, you'd hand it all of the information that it needed to start its task.

**[02:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=165s)** And in many cases, even when it was ripping around getting background context, when it got to the end of its task, sometimes it, it got it wrong. In fact, many times it did, and you'd have to kind of, like, reset it, um, re-guide it towards the solution that you were thinking of.

**[03:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=181s)** Um, or if it completely missed the mark, you'd have to be like, "No, not the, not the JavaScript, dummy. It's the Python source code that I want you to look at."

**[03:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=189s)** Um, so let's just remember how you built context in an organization. Uh, so we're, we're taking AI out of the picture for it, for, for just a sec. I just want you to pretend that pre-AI, uh, you just joined an organization.

**[03:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=207s)** Let's remember how we built it up. So over time, you would accumulate this kind of context through experience, right? You would start a job, maybe start code spelunking a little bit to figure out, um,

**[03:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=221s)** uh, how things work. You'd maybe latch on to a mentor. Um, and eventually you'd, you'd experience real things like incidents and outages and things like that. Those are sort of the, the pain things that stick with you.

**[03:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=236s)** Those are the battle scars, right? And that is what constitutes organizational context. It's the, um, it's the learnings along the way, the why did we do things the way we did it.

**[04:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=253s)** And now you're good at your job because, uh, after all of that experience of pain, now you know what questions to ask. You know where to look when an incident happens.

**[04:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=264s)** And this is the goal. This is what we want to get for our AI agents.

**[04:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=271s)** So, um, [clears throat] I'm gonna just lift this adoption curve from Bassem Eldef, and, uh, I, I may have butchered his last name, but sorry, sorry, uh, Bassem, if you see this.

**[04:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=282s)** Um, so let's, let's start at the beginning here. This was, like, four years ago in twenty twenty-two. Everyone, everyone remem- remembers fancy autocomplete, right? Um, so back in those days, context windows in AI were pretty limited.

**[04:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=299s)** I'm not sure if everyone even remembers this, but it was, like, eight kilobytes or s- or eight K tokens, I should say. And that's not a ton. And so tokens were highly optimized and, um, agentic IDEs like Cursor focused just on the code that surrounded, uh, the code that you wanted to go in and autocomplete.

**[05:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=319s)** So basically, they took some code before, they took some code after, they put it into a model, and they said, "This user is working on this piece of code.

**[05:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=326s)** What's the most likely next thing?" And that's what was printed out. Um, it got progressively better than that. ASTs were, uh, were integrated, uh, language servers, and then it...

**[05:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=338s)** You, you were able to basically pull, like, callers of source code and pull all that into context. And then the LLMs were really good at, at completing, uh, code.

**[05:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=347s)** Um, so at those levels, you were the context engine, and, uh, in, in many, in many circumstances here, this is kind of where most people are here. They're at the, uh- Uh, parallel agents hooked up with MCP and skills, okay?

**[06:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=368s)** Just super curious, has anyone gone beyond curated context into the, the last, uh, few degrees of, of agentic freedom, shall we say, where you have background agents running in the cloud doing stuff in YOLO mode?

**[06:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=385s)** Has anyone, anyone experimenting with that? Okay, cool. That's, that's very cool. That's bleeding edge. Um, but let's just take a moment to recognize [chuckles] that bleeding edge today is, like, yesterday's news in six months, okay?

**[06:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=400s)** So the, the puck-- I'm [REDACTED:origin], so I'm gonna say this. The puck is going down, down the line towards background agents for sure. Um, and one of the things that we run into right now is this, uh, w- we're becoming the bottleneck as humans, right?

**[06:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=416s)** I'm not sure if, if people have tried managing parallel agents and, uh, working on several tasks at once, but everyone's starting to feel this, like, cognitive disconnect 'cause you're context switching all the time, and it's just g- it's just really, really painful.

**[07:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=429s)** Um, it is very difficult to move from that mode, where you're the human managing context, into the background agents mode unless you have some kind of context engine that knows how your code operates, how your organization works, and understands the motivations for historical changes and things like that.

**[07:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=451s)** So Andrej, he nailed it. Um, systems are intelligent. We're reaching the exponential on, on intelligence for code pretty soon. Everyone's seen the, the release about Mythos, um, even though we all haven't had a chance to really try it out yet.

**[07:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=468s)** Uh, the promise is that from a code intelligence perspective, this thing is, like, pretty much close to, to perfect. Um, but so now the bottleneck is context, of course.

**[08:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=480s)** Without, um, without context, I'm just gonna reemphasize this point, you'll probably end up in doom loops. Does everyone know what a doom loop is? [chuckles] A doom loop is, like, when you're, uh, you're struggling with the agent.

**[08:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=493s)** It's, it's not quite doing what you want, and you have to keep iterating on it. The worst-case scenario is you run this thing in YOLO mode and it, it finishes the entire task and it's completely wrong, and you have to go back and correct, you know, various stages.

**[08:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=507s)** Um, so when you have a context engine, you can get there faster. The problem [clears throat] is that access doesn't equal understanding. So w- we have customers that are on various parts of-- I'm just gonna go back to here.

**[08:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=521s)** We have customers that are on various parts of this journey.

**[08:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=524s)** Um, and one of the, one of the interesting things that we've noted is that, uh, people feel that, you know, they're, they're-- they understand their organization best. So when it comes to feeding the right context to these agents, people will try to build some semblance of what a context engine actually is.

**[09:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=544s)** They'll maybe build a RAG system or they'll build some way to, like, feed organizational data to an agent. Um, so unfortunately though, uh, access doesn't mean understanding. So what that means is you could just wire up a bunch of MCP servers, um, and it's not gonna be able to understand what the relationships are, uh, between all that

**[09:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=566s)** data, how it was-- how it got there, and how-- why it is the way it is. Um, and then there's another problem, which I'll talk about a, a little bit later called satisfaction of search.

**[09:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=576s)** So just remember that term. I'll come back to it. Um, okay.

**[09:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=583s)** So I just wanted to show you this. Um, this was something that, uh, we actually implemented, and we did it in, in two parts. One was just, uh, without any context engine but wired up to a bunch of MCP servers.

**[09:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=597s)** It did a pretty good job, um, but then when we reached the end, um, it, it, it missed the fact that we had some legacy stuff that depended on this old, um, method of, um, of intelligence size to, to Anthropic.

**[10:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=613s)** So they have adaptive thinking now, but it used to be you had to supply a, uh, a token budget, and that's how, like, you could increase the size of the thinking window.

**[10:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=623s)** Um, so we, we had some code that kind of, like, depended on this, and there were reasons for that, um, that the agent didn't understand or see, and so it just basically clobbered all that code.

**[10:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=634s)** Um, but when we added the context engine, then it saw all those reasons and implemented it the right way. So it made the appropriate changes in the right places, included backwards compatibility for the code that was using the old method.

**[10:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=648s)** Okay, so now for the myths. Myth one: Naive RAG over my docs is a context engine. Um, so if you implement, um, say, like, vector search, um, or just a couple of search methods, uh, you're gonna run into this-- you're gonna run into a few issues.

**[11:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=668s)** One is the satisfaction of search problem, where, uh, the agent will search like crazy, consume your tokens, and then in the worst case, you'll reach compaction, okay? So, um, without being able to find the, the end game.

**[11:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=683s)** Um, there are a few different other techniques. Like, you, you need to have personalization when you build a retrieval system because if you just RAG all your data, especially for very large organizations, there's gonna be things like conflicts that you have to resolve in the data.

**[11:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=699s)** Um, it won't be focused on the task that you're trying to perform. It might pull in, you know, relevant code from other parts of your organization that, especially if, uh, if you have a really big org and you've got tons of different repos, um, it's, it's just gonna create a huge mess.

**[11:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=715s)** So you need to have some element of personalization.

**[11:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=719s)** And then here again, uh, connect a bunch of MCPs. I'm just gonna reiterate this point. I'm done. No, definitely not. Um, so that, that is the thing that h- that really, um, puts an emphasis on the satisfaction of search point, and I'll explain that in a sec.

**[12:15](https://www.youtube.com/watch?v=5ID22ACI7IM&t=735s)** And finally, a bigger context window will solve this. Um, so way back, you know, when the models were starting to get big, people were really excited about a million tokens in your context window.

**[12:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=749s)** Uh, the first models that tried this, I think it might have been Claude, actually. Was it Claude? I think it was Codex. Oh.

**[12:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=756s)** Oh. Or Gemini. Or OpenAI? Okay. Okay. Gemini. Gemini. Yes. Sorry. That's right. I'm so sorry. Um, so yeah, Gemini first pr- first model to try this, and it was really good at finding needle in a haystack.

**[12:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=766s)** So you could feed, like, a huge document to it, and as long as you, you knew what you were looking for ahead of time, it could find it. Um, but it wasn't good at all at reasoning across different data sources, um, understanding the real meaning behind a problem, and then recommending the appropriate solution.

**[13:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=785s)** So none of that was possible. Um, obviously things have, things have gotten much better. Now, the problem is, most organizations have more than a million tokens worth of context, so trying to fit all that into their context window isn't gonna work anyways.

**[13:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=800s)** Let's project out to the future and imagine that you could fit, like, ten million tokens, fifty million tokens. Um, at the current, uh, rate of memory consumption, um, just to operate the models, that's not gonna be possible for a really long time.

**[13:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=814s)** Even if it was, and you fit all that context into your context window, you're still gonna run into problems with understanding what's true, what's false,

**[13:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=824s)** um, how to select the right information. Okay? So now I'm gonna come back to this second point here, satisfaction of search. This is a, a term that actually comes out of, uh, the medical field in radiology.

**[13:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=838s)** And the idea is that, um, when techs are looking at X-rays, uh, and they're looking for, uh, the cause of, of, of symptoms, they might find something on the X-ray that explains those symptoms, and then they stop.

**[14:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=853s)** Um, and i- that's, that's kind of like a dangerous thing medically because, uh, there might be other indicators for things like cancer that get missed.

**[14:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=864s)** So, uh, satisfaction of search is a, is a real problem in radiology, and there's lots of protocols to prevent just stopping as soon as you find the first thing.

**[14:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=872s)** Um, this is what happens with agents. When they search around in, say, uh, Notion, in your code, uh, Confluence, they'll stumble across what looks like the, the thing they're looking for, and they'll stop.

**[14:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=886s)** And then they'll, they'll proceed. But the, the real, like, golden nuggets of information might be in a different place that the agent wouldn't think to look, like in a, in a past Slack conversation or in an incident report, something like that.

**[15:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=901s)** So here's the, the classic iceberg meme. [chuckles] Um,

**[15:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=905s)** code that compiles, that's like the baseline. Does the agent produce code that compiles? Um, but everything that, that is actually important is-- happens underneath here. So understanding the user's original intent, um, what was rejected in the past by the team and tried before but failed.

**[15:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=923s)** Uh, how are you gonna surface that kind of content just by looking at docs and, and code and stuff? Um, so you need to understand that somehow.

**[15:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=934s)** Um, and e- even worse, like it, it's, it's sometimes hard to know, uh, when things were deleted, like in the absence of information. So you need history as well leading up to decisions.

**[15:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=948s)** So this is why we think you need a context engine. Uh, a context engine understands who you are, what team you work on, who you work with, who the experts are in your organization, um, and, and what the decisions were that led up to the current iteration of your code base.

**[16:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=969s)** It's able to resolve conflicts. Uh, so this is like a truth and false type situation, what's true, what's not. Um, sometimes that truthiness is a gray area, right? So the context engine needs to also understand when to instruct the agent, um, that it wasn't able to resolve the conflicts and then, uh, learn from additional user input.

**[16:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=994s)** Um, this third point is super important, of course, in any large organization or enterprise. Um, there's often, you know, repositories that not everybody can access, secret projects, that sort of thing.

**[16:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1006s)** So, uh, it's really important that you flow the access controls up. We have-- I'll give you a, a, an example that everyone will appreciate, which is Slack. Um, our context engine integrates with Slack or Microsoft Teams.

**[16:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1019s)** Um, and when you have, uh, private channels, that, that's really highly sensitive, right? Like, you could be discussing HR information or, uh, maybe something that you just really don't want, um, everyone else to see.

**[17:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1032s)** And so when, when Unblocked answers questions, uh, it will use private channel information, but it won't-- it, it will only use that information if the person that's asking the question has access to it.

**[17:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1043s)** And then those answers are not public. Okay? So they're, they're, they're private to you.

**[17:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1050s)** Um, and then finally, of course, delivering the right context at the right time, and this is about token efficiency. It's about getting to the answer as quickly as possible.

**[17:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1061s)** So here's a kind of a high-level overview of how, how a context engine might work. Um, on the left we've got data source inputs, so things like planning tools, docs, conversations, code PRs, basically like anything that's relevant to getting work done at the engineering level.

**[17:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1078s)** Um, and then on the right side we have the outputs. So, you know, th- this all can flow to coding agents, MCP, or CLI tools. Um, you can custom build apps through the API.

**[18:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1092s)** We've got a-- We have a code review, uh, component that just plugs right into your SCM and provides code reviews and, of course, uh, integrations with social messaging apps.

**[18:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1104s)** So the-these are the kind of, like, broad six requirements that we think are important. There's actually much more than this, but these are the high-level things. So again, unified system context.

**[18:37](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1117s)** Um, this is about building relationships between data. Okay? But it's more than just, um, recognizing when, uh, one piece of data is related to another. Like, for example, in, in Slack, you might have conversations about PRs.

**[18:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1134s)** That's an easy linkage because you're posting links back and forth, so that's easy. Um, what's less easy is understanding, uh, the reason why decisions were made or your organization's best practices, right?

**[19:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1148s)** So to understand that, you have to go a little deeper, um, do, do things like distill, um, historical pull request comments on PRs and, uh, try to distill those down to the-their core essence.

**[19:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1162s)** And then when you see repeated patterns, uh, you can pull those patterns together and store them as, you know, quote-unquote, memories, so that when, uh, someone is working on a similar piece of code, you can load those memories, and then the agent can see that and go, "Oh, yeah.

**[19:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1178s)** Right. Uh, this is the way this organization does this particular thing."

**[19:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1183s)** Um, [clears throat] conflict resolution. Super important. Um, we took a, uh, initially a kind of a naive approach to this at first and based it just on recency, right? So we, we would bias towards newer stuff.

**[19:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1199s)** Uh, unfortunately, when you have in the fullness of all your context, recency is not enough. Um, often you have people, um, writing documents or chatting in, in s- in their messaging platforms, and they might be saying things that are not, like, completely aligned with, uh, how the, the system works.

**[20:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1222s)** Um, [tsks] uh, so, you know, then we started to bias towards code. So we had recency, and we're like, the main branch is definitely your source of truth, but not always.

**[20:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1232s)** Because sometimes, um, what's important is what happens next, not the way a system currently works. Like, when you, when you're working on a task, um, what you really want is for the agent to understand where you're going, not necessarily where you've been.

**[20:49](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1249s)** Where you've been helps it understand what not to do. Where you're going helps it understand what you should do. Okay? So in, in the Slack case, looking at the conversations that your organization's experts are having is more important than just understanding what, you know, every random engineer is talking about.

**[21:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1270s)** Um, targeted retrieval and personal relevance are very related, so I'll just talk about them, uh, together briefly. So, um, again, like, when you're pulling context in, it's important that, uh, you're only pulling context in for the relevant task at hand and probably relevant to you.

**[21:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1291s)** So here's a technique that's kind of interesting. Um, you can understand what repos a person works on most by the number of PRs they submit and contributions. And then if you do a-- if you're doing vector retrieval, you can do a, uh, deep retrieval on those focused repositories and then a wider retrieval on, you know, the rest

**[21:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1312s)** of the source code and then sort of bias the, the selection towards, uh, the focused repositories 'cause that's more likely where someone's going to be working and spending their time.

**[22:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1324s)** Um, and then, you know, we've talked about data governance, so I don't think I need to go over that again. Super important, though. [coughs]

**[22:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1333s)** This was just a, a, a little experiment that we ran, uh, with a larger task. Um, I'm-- I fully admit that some of these numbers are a bit wonky.

**[22:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1342s)** This is basically like Claude outputting numbers, so don't, don't trust it. Just trust the, the vibe of the thing and not necessarily the numbers. Um, basically, what it's saying is that when we started out, uh, without the MCP server ac- or sorry, without the context engine active, um, it, it really missed the mark on a lot of

**[22:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1361s)** stuff. Uh, and that's just because it didn't understand how, um, the existing implementation really worked and why it was the way it was, what was tried before and failed.

**[22:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1373s)** Um, and so it made a lot of those same mistakes. Uh, with the context engine turn-turned on, obviously, it, it, um, it nailed it. The, the key numbers, though, are the, the time and the tokens that it took.

**[23:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1385s)** So without, um, the context engine, it took two and a half hours to finish this task with twenty-one million tokens, which is a lot of tokens. Um, but with the context engine, it took only twenty-five minutes and ten million tokens.

**[23:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1400s)** So it's, it's a pretty dramatic difference. Um, okay, so the hard lessons. These are just samples, by the way, but the-these are ones that we thought were kind of interesting.

**[23:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1411s)** So first of all, uh, initially, we optimized for access, not understanding. So w- our, our first premise was if we just wire up a bunch of tools,

**[23:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1421s)** um, and provide a, a knowledge graph, it will be able to traverse the knowledge graph and, uh, execute a bunch of retrieval-specific tools for particular integrations and so on and figure everything out.

**[23:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1435s)** Um, that does not work. So, uh, you'll have to go a little bit deeper than that. [chuckles]

**[24:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1444s)** Uh, second one is we hid conflicts instead of surfacing them. So, um, by con- by hiding conflicts, I don't mean that we just ignored the conflicts. What we did instead was we tried to resolve those conflicts using those naive strategies.

**[24:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1460s)** And we didn't surface the conflicts that we weren't able to resolve. So this was a, a really good learning, is that, um, a context engine, I mean, we'll get there eventually probably, but, uh, it can't always tell, uh, what the truth elements are.

**[24:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1475s)** And when it can't, you should surface that and learn from it. That's the key thing.

**[24:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1482s)** And then finally, uh, [laughs] I think a, a, a lot of folks try this. It-- this is a really bad idea. So when, when a context engine supplies an answer, um, do not cache the answer and try to serve that same answer up again, uh, to a similar question.

**[24:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1497s)** The reason is obv-- is, is fairly obvious in retrospect, but, um, s- everything changes constantly, right? Code changes, docs change, the reason for things change. So this just doesn't work.

**[25:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1509s)** Um, the other thing is, if you try to, uh, use the, the previous answers as context for new answers, you regress towards a mean. So if the model is, like, misbehaving or doing something bad, and you continuously bring that into context, you're obviously gonna pollute, uh, the context.

**[25:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1532s)** And this is what happens. Okay. So let's now talk about where AI forward teams like, like those that are doing this, like, cloud-based agent thing are, are using and taking advantage of context engines.

**[25:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1547s)** Um, definitely and especially during the planning phase, okay? This is where you get the biggest bang for buck unquestionably. Um, get the context engine involved, use a skill to bring it in, um, connect it to the MCP server, and, and watch it do its thing.

**[26:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1564s)** It-- this is where you get the biggest bang for buck. It's also useful to do this during review. So you get planning and review at the end. Um, because, you know, if, if you get an agent to do review, it's basically just gonna pay attention to the code and try to understand where the break points are, um,

**[26:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1583s)** security concerns, that kind of thing. But without the organizational context, it doesn't understand the motivation for it. So that's the really important thing.

**[26:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1592s)** Ticket enrichment. Um, this is a, a super cool use case. So you create a ticket for a new feature, and then you just ask the agent that's connected to a context engine to fill in the blanks.

**[26:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1604s)** Works. Triage. Uh, I use this all the time. When I see an issue in production, I just whack it into, and my agent connects to the context engine, and it just, like, [snaps finger] instantly brings up all the past issues related to this and, um, starts operating right away.

**[27:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1624s)** Increasingly, we're seeing this one, incident management. Okay? So we, we just, uh, wired up, uh, Datadog. And this-- Sorry?

**[27:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1633s)** Sentry.

**[27:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1633s)** Sentry and Datadog, sorry. Um, and this is already proving, like, super cool use case. It, uh, it, it can see the signals, and then it can act on all the signals and relate that to code, uh, relate it to past incidents that you...

**[27:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1649s)** and, and discussions that you've had in Slack. Having all those things come together at once is, is almost, like, magical. And finally, I think this one's actually my favorite one, and it's the one that customers use the most, is, uh, customer success and sales and engineering support.

**[27:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1665s)** So what, what a lot of big teams do is they have engineering support channels where other teams can come in and ask questions. If you put a context engine into one of these things, you can have it automatically answer a lot of questions and save engineers a ton of time.

**[28:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1683s)** All right. So how teams make a context engine their own. Skills. So definitely build, uh, skills that you can use to curate context in a GitHub repo. [clears throat]

**[28:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1694s)** Um, and it-- you can build other skills around it like typing ticket enrich, give it the issue ID, and then it n- uh, it, it can use the context engine to build the enrichment.

**[28:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1708s)** Uh, workflows like this one, prepare, prepare an incident timeline, um, and then you can just send it off to your agent again, context engine, blah, blah, blah. It brings everything together.

**[28:37](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1717s)** Magical. And this thing here, um, you can wire this up to all kinds of agents. I've got, um, uh... One, one of the things that a lot of customers like to do is wire this up to Claude Code in their CI system.

**[28:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1731s)** Um, we actually do have a code review component, so you don't have to do this if you're using Unblocked. Um, but people use this for other things, not just code review.

**[29:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1740s)** As soon as you wire up a context engine in the background, give it an API key, let it, let it run on its own, it, it can do some pretty insane stuff.

**[29:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1749s)** Um, so I'm just gonna show a quick,

**[29:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1752s)** um, example of what wiring up a context engine can do. So this is a PR that, uh, my colleague wrote, and, uh, it, it-- Unblocked, like, went through and provided a, a kind of review to this thing.

**[29:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1769s)** And at the bottom of this review, here's the review part, um, you can see that Richie, who was the author of this PR, was like, "Very cool. This is something I would say."

**[29:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1780s)** Uh, now the reason for the comment, which was you've basically duplicated a bunch of tests, you can, you can kind of DRY that up a little bit, is because, um, this was a best practice that was distilled from a bunch of other PRs.

**[29:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1794s)** And the, the funny part is that the author of those PRs was Richie. [laughs] So he's the one that actually instilled the best practice in the organization. Uh, so that was, that was just a cool little moment when we discovered that.

**[30:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1808s)** Um, here's another example. So this was a-- It's a fairly long transcript. I'm not gonna, like, show the whole thing. But we, we sent it on a, on a mission to do a big, large task.

**[30:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1819s)** Without, uh, Unblocked, it, it, uh, took quite a while. Like, you can see the transcript's quite long. Um, and it, it missed a whole bunch of stuff. With Unblocked, uh, it was a lot more compact.

**[30:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1832s)** It, it got to the answer, like, very quickly and correctly. And just because we're now AI forward and lazy, um, [chuckles] we took both of those transcripts and ran them into Claude and just said, "Hey, Claude, why don't you just do a- an analysis of both these things and, and give us your, give us your result?"

**[30:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1850s)** Um, so it, it went through-- I won't, you know, bore you with the details, but just to say that at the end, the verdict is that, uh, the context engine plan is, is what I'd ship with.

**[31:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1861s)** This other one is good for a prototype, but it's missing a whole bunch of stuff that is important to this organization that was previously discussed. Okay?

**[31:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1874s)** So this is essentially what, what I've been trying to say. Uh, AI-generated code should just feel like it was written by someone that's been in your team for, like, 20 years, okay?

**[31:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1886s)** Um, it doesn't-- If it doesn't yet, that's fine. Uh, it will. Um, your-- If you wire up Unblocked, you'll, you'll see, like, a, a huge difference in performance of agents.

**[31:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1898s)** And if you're building one of these things, the- absolutely. Like, take all these things and, and build and, and let's see where that goes.

**[31:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1907s)** So just before we get into the workshop component, um, maybe we'll just have, like, five, 10 minutes of Q&A.

**[31:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1917s)** What up? I'm Brandon.

**[31:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1918s)** And this is Brandon. So he'll, he'll help with Q-

**[32:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1920s)** I, I swear I'm on this. [laughs] Well, not maybe. Is that recording?

**[32:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1923s)** Yes.

**[32:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1924s)** Oh, thank you. Sorry.

**[32:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1925s)** Okay. You're fine.

**[32:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1925s)** Thanks. Um, so it's clear what it does for you and what kind of problems it solves. But to me, a big question mark is: What is the thing? What is the artifact that, uh, uh, that fits the bill?

**[32:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1937s)** Is it, like, a program you install, an API that's hosted remotely or an MCP server? What is it?

**[32:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1945s)** It's, it's all of those things. So a, a context engine-- I, I'll explain what Unblocked is. Maybe I can just show a quick demo of it. Um, so

**[32:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1954s)** broadly speaking, there's a bunch of different surfaces to a context engine. You wanna get it into your agent flow, and you can do that with an MCP server. You can do that with a CLI tool, for example.

**[32:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1967s)** Um, we also have this dashboard surface where you can ask questions about your code. Um, this is a pretty basic one, but you can see it understands who I am and what I've been working on.

**[32:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1978s)** Um, and then, uh, we have a Slack, we have Slack connectivity as well. So you can bring Unblocked into Slack, um, drive it in conversations, and have it auto-answer things.

**[33:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1990s)** Does that make sense? Did that answer your question or-

**[33:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1992s)** Um, I think my question will get answered in the demo or in the-

**[33:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1998s)** Okay.

**[33:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1998s)** Yeah.

**[33:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=1999s)** But yes, API, CLI, MCP-

**[33:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2001s)** Yeah

**[33:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2001s)** ... and products.

**[33:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2003s)** Mostly API.

**[33:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2004s)** Yeah.

**[33:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2005s)** Oh, sorry. I got to carry the mic around. I forgot. [laughs]

**[33:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2008s)** It's okay.

**[33:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2009s)** Thank you. Um, so my question is-- So as, as far as I understand, it's like a knowledge management and retrieval, um, application.

**[33:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2019s)** Yeah.

**[33:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2019s)** And does this relate somehow to things like, um, LLM Wiki, like it was made popular recently by Andrej Karpathy, or the decision traces, uh, and context graphs-

**[33:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2033s)** Yeah

**[33:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2033s)** ... which was discussed a lot, uh, a few months ago?

**[33:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2036s)** Yeah. So you can think of all of those things as kind of, uh, useful components to a context engine. A context engine has to do much more than that because, um...

**[34:07](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2047s)** So agents are really good at recursing through a wiki, for example. It depends on how you build this wiki 'cause there's a bunch of things like organizational memories, best practices, you know, experts in your organization and-- that are used as pivot points for context retrieval.

**[34:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2064s)** So a, a wiki doesn't solve those problems unless it has, like, a, you know-- Y- you could build a structure with it. And I think, uh, Karpathy discovered that if you treat a wiki as, um, kind of like a file system, you can break it down and have the agent, uh, whack through it like a file system.

**[34:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2082s)** They're, they're-- By the way, agents are, like, highly optimized for file system traversal.

**[34:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2087s)** The compilation step.

**[34:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2088s)** Yeah, the compilation step. Exactly. Yeah.

**[34:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2091s)** Yeah. Sorry. Everyone else is ready, but-

**[34:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2094s)** Okay.

**[34:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2094s)** Sorry. Uh, uh, maybe the same question, but is it, is it a, a general purpose, uh, context engine-

**[34:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2099s)** Yes

**[34:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2099s)** ... or is it targeted against, uh, code? Because will it be useful as a, say, uh, as a business domain expert, uh, or sort of building up a business domain and then having this context engine use, uh, my-- So I could-- All my other AI agents could use this as context for their business.

**[35:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2120s)** Uh, or would you say that is more like f- just for the code part of it?

**[35:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2124s)** Uh, so it, it's definitely engineering-focused. The, the integrations are focused on engineering activities, so, you know, SCM integrations and other, and, and other tools that engineers use. Um, we are increasingly seeing customers using it for other purposes.

**[35:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2142s)** So business intelligence is a key thing. Uh, and that's usually useful when, uh, people in, in business functions are trying to get an understanding of the product and its function.

**[35:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2154s)** Um, we don't have, uh, like, say, Salesforce integrations wired up for that. So you couldn't use it to understand, um, you know, any- anything that's sales related. It's, it's really just primarily an engineering-focused context engine.

**[36:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2169s)** That's not to say that that won't change.

**[36:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2171s)** True that. [laughs] Uh, more questions?

**[36:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2177s)** Yeah.

**[36:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2179s)** On the governance thing-

**[36:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2180s)** Yeah

**[36:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2180s)** ... if you're, um, respecting- Access rights, how can it do sort of synthesis across stuff and then develop new knowledge inter- in- internally that it could then surface to people?

**[36:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2193s)** So the... Y- yes, you're correct to point that out. The, the synthesis, um, is compartmentalized, so there are, you know, places that are compartmentalized, like r- individual repositories. That's kind of the level of access.

**[36:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2206s)** So if you can synthesize, uh, historical data based off of that, um, and then correlate that with public Slack information, then that's, that's one way to do synthesis without crossing the, the organizational boundaries.

**[37:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2220s)** Um, so, uh, the o- you know, the other way is to look at and tag when, um,

**[37:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2229s)** i- synthesized information crosses those organizational boundaries, and you can take something like a group ID approach to that problem, where you attach group ID tags to the synthesized information and then only retrieve it if the person that, uh, has access to that can, can build it out.

**[37:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2247s)** So first take the compartmentalized approach because that's the-- where you'll get the, the most mileage, and then you kind of build up from there. I mean, this is the core problem with using a technology like GraphRAG, right?

**[37:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2259s)** Because GraphRAG is like a pyramid where it builds up in layers and then basically summarizes at each layer. But that, uh, like unavoidably crosses, uh, permissions boundaries. So you have to be...

**[37:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2272s)** you have to create compartmentalized pockets. Yeah.

**[37:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2278s)** More questions.

**[37:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2278s)** That's a good question.

**[38:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2281s)** Time to hack after this, I think.

**[38:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2283s)** Yeah.

**[38:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2284s)** Uh, yeah. So you've talked a lot about like all the different sources of information that you consume and putting them all together. When it's like synthesizing those down, is that still sort of like naive RAG vector search, all of that stuff under the hood?

**[38:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2298s)** Or is it like agents deciding what is appropriate them-- like what, what... Or probably like combinations of all of them, but what is that sort of step?

**[38:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2306s)** Um, yeah, you're right. It is a combination of all of them. So knowledge graph, like knowledge graph buildup happens in a bunch of different ways.

**[38:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2314s)** Yeah.

**[38:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2314s)** Um, the, the PR thing that I showed you, for example, is like, uh, uh, first you build a, a naive knowledge graph procedurally, and then from there you can use an LLM to distill down and summarize and build up, um, those types of techniques.

**[38:49](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2329s)** Um, our context engine builds first like a knowledge graph from the base, uh, using-- trying to leverage like all the different entities. It's kind of like a PageRank thing where it builds up the relationships procedurally.

**[39:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2344s)** And then, of course, it vectorizes data. Um, and then there are procedural tools that fetch data at runtime. Um, a lot of the distillation for, uh, you know, conflict resolution happens in two places.

**[39:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2359s)** So one is like during data ingestion time, there's, there are tags that relate data to each other so that we can see if we can deconflict at that level and then like rank against each other at that level.

**[39:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2371s)** And then, of course, at runtime, you have to pass the thing to a judge with the criteria, um, and then it does additional deconfliction in, in real time.

**[39:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2381s)** Does that make sense?

**[39:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2382s)** Yeah.

**[39:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2382s)** Okay.

**[39:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2383s)** One more question and then we'll-

**[39:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2385s)** So, uh, I was curious, you said conflicts, but at some point you get conflicts that something means revenue for one company and means revenue for another company is in a totally different meaning, how you can recognize that.

**[39:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2396s)** So how do you get humans in the loop? How, how do you use their ontologies, and how can you-- uh, do you use it when you run into it?

**[40:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2404s)** So I'm very curious about that, actually, how, how you use it in the loop.

**[40:07](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2407s)** Yeah. So if you-- I can show you just a quick thing here. So, um, you'll notice that at the bottom, the, the references that were used for answers are delivered both like to the human in this interface, but also to the agent.

**[40:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2420s)** Yeah.

**[40:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2420s)** So, um, if the agent-- if the context engine isn't able to do the deconfliction, then at this point here, the human can step in and guide the agent when there are, uh, enough si-

**[40:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2433s)** How does it do that then? So you-

**[40:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2435s)** So you can, you can literally just reply and say like, "That's not correct," or you can come here-

**[40:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2439s)** Oh, okay. Yeah

**[40:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2440s)** ... and-

**[40:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2441s)** I'm just seeing.

**[40:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2441s)** Oh, yeah. Sorry, the cursor went down.

**[40:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2442s)** Yeah. Or you can, y- you can do this, like not helpful and, and give the reason why. Um, like it, it is a bit of a manual process at this stage, but the signals that build up over time-

**[40:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2453s)** It, it's funny, right? So you use it for production, but some companies you might have-- you catch a lot of human intelligence by this, right?

**[41:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2460s)** Yeah.

**[41:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2461s)** That's amazing. Uh, yeah. Okay.

**[41:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2462s)** It's... Yeah.

**[41:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2463s)** For, for, for a typical customer, how much-- do you have this volume of data, the metric of the capture?

**[41:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2468s)** Oh, it's huge. It's, it's, it's amazing. Like I, I was actually really surprised by how willing people are to give feedback. Um, yeah, no, it's-

**[41:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2477s)** Can you give an example, one project that you catch the thousands or hundreds of, of, of these human feedback things?

**[41:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2485s)** I mean, at, at small team size, it's, you know, in the hundreds at... So small team size being like twenty, thirty people.

**[41:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2492s)** Yeah, yeah.

**[41:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2492s)** At large team size, a, a hundred to two hundred people, it's like hundreds and hundreds of-

**[41:37](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2497s)** Oh, wow

**[41:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2498s)** ... of feedback. Yeah.

**[41:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2499s)** That's cool.

**[41:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2500s)** People just really like to interact with agents and tell them in natural language what's wrong. It's, it's just a totally natural thing to do. Yeah.

**[41:49](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2509s)** Good for us.

**[41:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2511s)** Cool. All right. Um, are we, are we good for Q&A?

**[41:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2517s)** And then we can get on-

**[41:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2517s)** You can always ask us questions as we hack, but [laughs]

**[41:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2519s)** Yeah. Let's, let's get onto the, let's get onto the workshop part of this. So, um, we have created a, um... Actually, what I'll do is I'll just do this first.

**[42:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2530s)** So you can do this now if you'd like. Um, I will come back to this slide in a sec. So the idea here is we're gonna get everyone to join a Slack workspace that we created, and then we're gonna get, uh, everyone into a repo where this, um, where this sample code lives, and then we'll just start

**[42:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2547s)** hacking away on it together. Okay?

**[42:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2554s)** Hopefully this is working. Declare endurance.

**[42:37](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2557s)** Yeah.

**[42:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2558s)** Light mode. Thank you. The one time I need it, I'm like...

**[42:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2568s)** Hopefully that's working.

**[42:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2570s)** Yeah.

**[42:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2570s)** Oh, I got some people coming in here.

**[42:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2572s)** Nice.

**[42:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2572s)** When you drop in, you'll see an AI Engineering London channel, hopefully. Hopefully.

**[42:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2577s)** Ah, there we go.

**[42:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2578s)** Uh, there's a, there's a link to click there.

**[43:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2581s)** And please, in this thread, drop your, uh, GitHub URL-

**[43:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2585s)** The-

**[43:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2585s)** -name, and I'll invite you

**[43:07](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2587s)** ... the Unblocked link will not work until you do step two-

**[43:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2590s)** Yeah

**[43:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2591s)** ... to get into the GitHub org.

**[43:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2593s)** Mine opened the... This might be a network problem.

**[43:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2597s)** Oh, no.

**[43:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2598s)** I've got, I've got many people coming in, so I'm really hopeful that [laughs]

**[43:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2602s)** Is it network? Yeah.

**[43:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2604s)** It might be network.

**[43:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2605s)** We will find out.

**[43:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2606s)** Um, okay. While, while folks are doing that, I'm just gonna show you what we're getting into here. So this is the, uh, GitHub organization. Um, what we're, what we're working on is a social graph builder.

**[43:37](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2617s)** So what this is gonna do is look at a source code repository. So you can run this on your own repo. It's not gonna upload anything. It's all local.

**[43:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2626s)** Um, so that you can see this thing building up against your own organization. Um, and it's going to do a bunch of things. We're gonna get basically a social graph out of it, and I'll show you what that looks like.

**[43:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2639s)** And we're gonna understand who the experts are and which parts of the code they work on. Um, and then there's gonna be a little, like, interactive visualization thing. So what, what the goal of this exercise is, is to get this thing up and running and start-- just start hacking away on it.

**[44:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2654s)** So, like, start submitting PRs as soon as, uh, we get this going. Um, so this is what it looks like.

**[44:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2665s)** This graph here is our organization, Unblocked, and, uh, what you're seeing here is a, a relationship graph that shows who's reviewing whose PRs, um, and who's c- who's getting reviewed, essentially.

**[44:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2680s)** The, uh... This thing is a distillation of all the different teams within Unblocked. So this is roughly accurate, actually. Well, not roughly. It is pretty accurate. Um, we've got...

**[44:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2694s)** I, I did this all the way back to the start of '25, 2025. When you run the thing, I'd recommend maybe doing it for a shorter timeline 'cause it will be a little bit slow, uh, if you go all the way back to '25.

**[45:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2706s)** Could take, like, 15 minutes. Um, but it's es- effectively distilled who the teams are, and, um, y- the only AI step in this is to label the teams. You don't have to run the AI step if you don't want to.

**[45:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2719s)** It'll just use the, the parts of the code that people work on the most.

**[45:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2724s)** Um, this tab here will show the experts in the organization and what they work on. So this is just broken down by, uh, project area and path, um, and shows, like, what areas of the code have good coverage.

**[45:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2739s)** Coverage is defined mostly by whether a, a high contributing organizational expert is present and whether, uh, it's, it's an actively contributed to part of the code.

**[45:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2751s)** And then finally, uh, we'll have this interactive graph that, um, breaks things down by team area and will show, like, you know, who the major contributors are. I'm over here on the AI team.

**[46:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2764s)** Um, yeah. So that's it. Let's get everybody in, and we'll start hacking away at this.

**[46:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2772s)** Are you sure the GitHub, uh, URL-

**[46:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2773s)** Yes, absolutely.

**[46:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2774s)** Let's put that back.

**[46:15](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2775s)** Yeah.

**[46:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2778s)** Many of you should have an invite who have put your GitHub already in. So please, please give it a check. GitHub is the worst. Makes me-

**[46:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2785s)** So the private repo, right?

**[46:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2786s)** Yeah.

**[46:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2787s)** Yeah.

**[46:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2787s)** We will, um... It is an MIT license, so we will be making it public later. But for now we needed it locked down.

**[46:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2792s)** No, but I can't get into Slack.

**[46:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2795s)** Oh, did you... Oh, are you still not invited? That's crazy. All right. What's your @? Just what's your-

**[46:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2800s)** Nothing

**[46:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2800s)** ...@ and I'll invite you.

**[46:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2801s)** K-A-S. K-A-S.

**[46:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2802s)** K-A-S. [laughs]

**[46:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2804s)** Okay. Um, M. M.

**[46:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2807s)** Oh, thank you. But you should have an invite.

**[46:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2815s)** Oh, yeah. Yeah, of course.

**[46:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2817s)** Julian Haske.

**[46:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2818s)** Sorry.

**[47:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2821s)** Oh, just-

**[47:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2822s)** Julian?

**[47:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2822s)** Julian?

**[47:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2823s)** Yeah.

**[47:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2823s)** Got it.

**[47:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2825s)** From stage, uh, S-

**[47:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2833s)** Oh, there. Uh, yeah. [laughs] Probably faster.

**[47:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2841s)** I'll show you.

**[47:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2841s)** I'm coming over.

**[47:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2842s)** I won't put it in. [laughs]

**[47:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2844s)** What have you done? [laughs] Let me, let me type this out.

**[47:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2848s)** The, the name looks weird. [laughs]

**[47:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2850s)** I thought it was... I, I keep trying to type TV and it's not the right-

**[47:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2853s)** Yeah. No, it's Guus for... This is Dutch. [laughs]

**[47:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2856s)** Oh, thank you.

**[47:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2859s)** I also have a site with dogs. It's my daughter, so I just took it that.

**[47:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2863s)** It's yours. All right, you got it. I'm at Julian in that list by the way, teams.

**[47:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2873s)** So if I'm-

**[47:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2874s)** So I think the, the rest of this session is gonna be now just, like, hacking away. So, um, in a sec here, I think I'll, I'll take this, this down if everyone's got it, um, so that Brandon and I can concentrate on working with you guys to build features.

**[48:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2889s)** It's gonna be fun.

**[48:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2904s)** Oh, when you submit PRs, by the way, you'll notice that Unblocked is sitting there as a code reviewer, so don't, don't feel badly if it, uh, sprays on your PR a little bit. [laughs]

**[48:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2916s)** Depends on how much slop you want

**[49:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2950s)** Abdel, you got one heck of a username. Good work.

**[49:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2953s)** Slack.

**[49:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2961s)** Is, is everyone good with this? I take it down? Okay, cool.

**[49:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2966s)** That is it. Brandon, you're, you're on top of the invites?

**[49:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2978s)** Yeah.

**[49:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2978s)** Okay, cool.

**[49:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2979s)** There's a, there's a few more. I'm, I'm onto, uh, Chris.

**[49:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2985s)** Chris has given two names, so-

**[49:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2987s)** Oh, yeah.

**[49:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2988s)** That's okay. I'm gonna send both. Don't worry. [chuckles]

**[49:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2990s)** Amazing.

**[49:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=2990s)** Yeah. [chuckles] That's just where I am in this list.

**[50:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3041s)** Oh, forgot to mention a couple of things here, actually. Yeah.

**[50:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3051s)** Oops. Coming back live? Yeah. Good. Um, just a couple of things. So if, if, uh, you're looking for something to implement and starting with, with any-- with coming up with ideas and stuff, there is a, uh, a set of sort of predefined issues that you can hack away on, so you can just grab one of these, [chuckles]

**[51:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3073s)** whack it into Claude and see how it does when it's connected to the context engine.

**[51:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3086s)** Um, the MCP server for Unblocked is here, so if you want instructions on how to wire this up to, uh, Claude Code or another agent, then you can grab it from the instructions from here.

**[51:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3113s)** All right. So I'm at Lars. There's two more in here, so I'm, I'm still going by the way, for those just adding their names.

**[52:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3123s)** What's

**[53:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3201s)** going on, Brandon?

**[53:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3203s)** Oh, sorry. Just one of the usernames is invalid.

**[53:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3205s)** Oh, okay.

**[53:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3209s)** I'm sending a new. All right. Cat, you should have an invite. Andre, I'm co- you're coming next.

**[53:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3223s)** I'm just two, two behind it, looks like.

**[53:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3227s)** Christopher, did you not get the invite yet?

**[53:49](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3229s)** No. No, I didn't, so-

**[53:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3230s)** Oh, that's weird

**[53:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3231s)** ... I didn't get it yet.

**[53:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3231s)** Let me double-check. You should have one, but... [chuckles]

**[53:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3235s)** So you said is it through Claude?

**[53:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3237s)** Yeah, I should. You should have an email. Um, I'm up to like [REDACTED:age] of you, [chuckles] so-

**[54:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3243s)** Hard work

**[54:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3244s)** ... hopefully you'll get it. It's like five clicks to add a member from like GitHub. We need to talk.

**[54:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3249s)** There are agents doing that for you.

**[54:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3251s)** I was gonna say it.

**[54:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3252s)** You know they're-

**[54:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3252s)** You should be able to use the CLI for this. What's going on?

**[54:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3254s)** You don't have the agents for it yet.

**[54:15](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3255s)** That's right. My bad. No, they keep putting it in my PR, and I don't want it there. [chuckles] Copilot's gonna review for me.

**[54:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3263s)** Very poorly, but it will review. Uh, Andre, you're good. Simon Lake. Let me double-check. Yes. Okay, wow.

**[54:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3276s)** Can I ask a question real quick?

**[54:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3283s)** Yeah, for sure. Do-- Hold on, let me grab you the mic.

**[54:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3290s)** Sure. Hopefully that's on.

**[54:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3296s)** Does it work? Yes. Um, so I guess that context engine works very well for asynchronous agents so that you don't need to specify things on your keyboard because they can fetch what they need.

**[55:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3309s)** Yeah.

**[55:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3309s)** That's one of the main uses, I, I guess. And, um, so it plays very well, uh, I think with agents like Copilot on GitHub. Do, do you see, uh, uh, if you can share it, uh, which agents are used most, uh, with Unblocked?

**[55:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3326s)** Whether it's more... Because on the wild, as, uh, developers with our laptops, I think Claude Code is much more used than Copilot, but maybe you see a different picture.

**[55:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3336s)** Okay. So I'm gonna take this off the screen for a sec [laughs]

**[55:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3341s)** and try to see if I can pull that up for you.

**[55:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3345s)** Um, but the answer is yes, we do know roughly what that breakdown looks like. So let me grab that.

**[55:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3359s)** Uh.

**[56:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3373s)** Okay.

**[56:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3402s)** I think this gives you kind of the rough picture.

**[56:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3415s)** Okay. So this is kind of the rough, the rough picture here. Um, uh, I... unfortunately, because of the way that this is, I, I should probably like-

**[57:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3425s)** Dark mode

**[57:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3425s)** ... extend the screen, but I'll just step over here. So, uh, Claude Code is by far the most used, um, followed... This is the, the next one is Cursor, so that, that seems fairly obvious.

**[57:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3439s)** This last one here is kind of a catch-all, but what's really interesting is that a lot of people use Claude Desktop, which, which was very unexpected, but this is the case.

**[57:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3449s)** Um, so, and then VS Code and Codex account for a much smaller component. But yeah, it seems like everyone's using either Cursor or Claude Code.

**[57:37](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3457s)** I would have expected more of, you know, totally as asynchronous agents, like something that people would-

**[57:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3463s)** Well-

**[57:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3463s)** ... just run from a, a PR.

**[57:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3465s)** Yeah.

**[57:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3466s)** Okay, you can run Claude from a PR, but it's less common. Maybe sometimes you use Copilot because it's built in.

**[57:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3472s)** Yeah. Actually, this, this one here, Claude Code, um, may inc- may capture some of that traffic. So that, that's probably what you're seeing, 'cause people will wire up Claude Code in CI-

**[58:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3482s)** Yeah

**[58:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3483s)** ... and do things like that.

**[58:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3484s)** Thanks.

**[58:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3485s)** No problem.

**[58:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3500s)** I've, I've got a potentially dumb question.

**[58:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3503s)** There's no dumb questions.

**[58:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3504s)** This... Well, we'll see. [laughs]

**[58:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3507s)** Actually, you know what, you know what?

**[58:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3508s)** Don't judge too soon.

**[58:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3508s)** I, I, I had a teacher in grade three that used to tell me there are no dumb questions, only dumb people. Go on.

**[58:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3515s)** I could, I could be one of them. [laughs] Um, how, like, from, from your point of view, right, you've got-- you've, you can use like sub-agents from like an exploratory standpoint.

**[58:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3525s)** Yeah.

**[58:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3527s)** How, how, how does like that plus memory plus just like storing snippets of information that might be able... I, I'm thinking of the like social graph that you just showed, right?

**[58:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3538s)** Yeah.

**[58:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3539s)** E-even in an organization that's like several thousand people, you would be able to store that in a very small file.

**[59:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3544s)** No.

**[59:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3544s)** Um, you, you would as the graph that you showed.

**[59:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3548s)** Uh, oh, I see. Uh, d- the social graph component, yes.

**[59:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3551s)** Yeah.

**[59:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3552s)** It, it can be compacted.

**[59:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3552s)** Um, I'm trying to understand how this compares, like what's the kind of like USP compared to the exploratory agents and repeating that.

**[59:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3561s)** I, I see what you're saying. Okay. Um,

**[59:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3564s)** so there, there are two, there are two components to that. One is that, uh, an exploratory agent would have to do this every time. So when it starts from ground zero, yes, it might be possible for it to reconstitute, uh, a sort of social graph hierarchy, but it would have to do two things in order to do

**[59:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3583s)** that. One is it would actually have to write code in order to constitute the, the graph. At least the way that agents are today, or the way that the models are today, you wouldn't be able to just have it like run basic tools around, um, the, the organization and figure out the who's who.

**[1:00:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3602s)** Um, it would have to write kind of like what that social graph algorithm is, run it, and then get the distillation out the back end. So, um, at that point, you're basically getting close to that component anyways, so the-- you short-circuit it and just run it and use it.

**[1:00:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3619s)** Um, may-maybe I should explain some of the motivation for that thing, actually. I, I realize now that I may not have done that effectively. Um, social graph is not just about conveying information about who the experts are.

**[1:00:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3633s)** It's used within the context engine as a pivot point, um, into more like important context. So understanding who the experts are in a particular code area acts as a jump point because, um, another part of, uh, a context engine which happens at the ingestion and processing layer is, um, distilling the, um, we call it bottling the

**[1:00:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3658s)** expert But it's essentially distilling what that individual has worked on in the past, uh, where they sit in the, in the kind of hierarchy of the organization, um, the dec- the decisions that they've made based on Slack conversations that they've had, based on their PR comments, all this kind of stuff.

**[1:01:15](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3675s)** Um, when you distill that down, it's-- and you pass it to the agent, then what happens is, like, let's say that I'm a new employee and I'm coming to work on a particular area of code.

**[1:01:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3687s)** Um, there are a bunch of different ways of loading context for that code. One is, you know, semantic search via vector search, right? So that's kinda layer one. Another layer is, uh, pre-built memories.

**[1:01:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3701s)** And then the, the third layer is bottling-- unbottling the expert for that area of code. And getting that expert's learnings into context is, is a really powerful mechanism. It helps drive the rest of the retrieval in an agentic loop, and it helps, um, the agent, uh, directionally, like where to go next.

**[1:02:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3723s)** Does that make sense?

**[1:02:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3723s)** Right.

**[1:02:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3724s)** Yeah.

**[1:02:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3724s)** I think everybody's in now.

**[1:02:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3725s)** Awesome.

**[1:02:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3726s)** So let's, uh-

**[1:02:07](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3727s)** Okay. So I think we're-- If we're all in, then,

**[1:02:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3732s)** uh, the next thing here is, once I get this back up on the screen.

**[1:02:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3738s)** I'm still s- I'm still sending invites. I saw someone just put-- So please keep coming and, but, uh, we'll, we can keep going as-

**[1:02:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3744s)** Yep. So, um, feel free to basically just fire this repo at your agent and get it to, like, run it. If you, if you literally just say to Claude Code, "Run this against my repo," um, be sure to give it a time range or a PR limit, otherwise it'll go off the rails and take a really long

**[1:02:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3765s)** time to finish. So just say, like, "Process the last, like, three hundred PRs," or, "Process up till, you know, September twenty twenty-five," or something like that.

**[1:02:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3776s)** Um, there's enough information in the README that it should be able to just do it and just run it against your repo.

**[1:03:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3786s)** This morning I Git cloned, said, "Read the README and make it happen, Claude," and it did. So [laughs]

**[1:03:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3791s)** Yeah.

**[1:03:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3792s)** Can I, can I ask another que-

**[1:03:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3794s)** Yeah.

**[1:03:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3794s)** What's your roadmap, uh, for-- Do you have a roadmap? What, what's your plans for the coming-

**[1:03:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3799s)** Yeah

**[1:03:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3799s)** ... year or so into-

**[1:03:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3800s)** For, for Unblocked?

**[1:03:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3801s)** A year in AI time. [laughs]

**[1:03:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3803s)** Yeah. I, I'm, I'm speaking with long-term, uh-

**[1:03:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3806s)** Is it, is it about Unblocked or, or about this, this sort of side project? [laughs]

**[1:03:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3810s)** Uh-

**[1:03:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3812s)** This-

**[1:03:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3813s)** No, no, I mean Unblocked.

**[1:03:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3814s)** Yeah.

**[1:03:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3814s)** Yeah.

**[1:03:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3816s)** Um, so I mean, I've, I've sort of alluded to this before, but, like, where the puck is going is with fully autonomous agents. So we're very focused on making sure that autonomous agent flows are highly optimized.

**[1:03:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3832s)** You-- As I was saying at the beginning of the conversation, you cannot run those things effectively without, like, um, very finely tuned context.

**[1:04:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3842s)** Yeah. Yeah.

**[1:04:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3844s)** Yeah.

**[1:04:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3845s)** So when you think about it, it's like agent swarms. It's gonna be input, output. There will be an IOPS at some point on, like, a context engine. And then shaping that token efficiency helps with retrieval.

**[1:04:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3856s)** Af- I, I read things like tracing. What, what do a-a-agents-- And you get runbooks out of those. Is that, is that the path you're, you're investing in? Or what, what is it-

**[1:04:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3866s)** Yeah. What-

**[1:04:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3866s)** ... retrieval? What, what-

**[1:04:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3868s)** Are you s- talking specifically about incident management then or?

**[1:04:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3871s)** Sorry?

**[1:04:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3872s)** Are you, are you speaking specifically about incident management and that sort of thing?

**[1:04:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3875s)** No, I'm s- I'm speaking about your-- I, I'm thinking actually pr- more from a business perspective.

**[1:04:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3880s)** Yeah.

**[1:04:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3880s)** How can we extract business knowledge that's really deeply embedded into systems nobody knows anymore, and some people know-- think they know, but they don't know.

**[1:04:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3888s)** Yeah.

**[1:04:49](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3889s)** Uh, and, and documents, uh, human knowledge, right, tested knowledge.

**[1:04:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3893s)** Yep. So I mean, there's, there's two ways of servicing that, either at the product level or, um, through the context engine itself.

**[1:05:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3901s)** Yeah.

**[1:05:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3901s)** And increasingly what we see is that people leverage, uh, agents to do their work even at that level. So they'll, they'll go to Claude Code, they'll connect the Unblocked context engine.

**[1:05:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3912s)** They'll be like, "Do this thing for me." And then the context engine will find all the things that it needs to do that task, and then it'll surface that data.

**[1:05:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3920s)** Yeah.

**[1:05:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3923s)** Yeah.

**[1:05:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3923s)** For us, that means the, the first near-term roadmap is API.

**[1:05:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3926s)** Yes.

**[1:05:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3927s)** It's like CLI and-

**[1:05:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3928s)** CLI API

**[1:05:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3929s)** ... API endpoints and API layer to interact with it.

**[1:05:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3931s)** Yeah.

**[1:05:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3931s)** To your good question earlier about how you expose an-- this thing. It's like API, CLI-

**[1:05:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3936s)** Mm-hmm

**[1:05:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3936s)** ... HTTP, et cetera, and some first-class products, as you saw with the, um, sort of Q&A experience in Slack or-

**[1:05:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3941s)** Mm-hmm

**[1:05:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3942s)** ... dashboard. And then the code review is one of our first-class apps as well. But when you use these in your org, it's just good to basically make sure that that access is available to lots of humans and agents.

**[1:05:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3953s)** Most are-- It's over API at some point.

**[1:05:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3958s)** Cool. I'm gonna lift this off again, and hopefully people will start s-submitting some PRs, and we can-

**[1:06:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3963s)** Yeah. Rip, rip some PRs.

**[1:06:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3965s)** Yeah.

**[1:06:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3965s)** Ask those questions. Test the agent. Is the, uh-- Once, once you're in that GitHub org, let me actually repost it in the Slack channel

**[1:06:15](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3975s)** 'cause that link will...

**[1:06:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3978s)** So this, this org will stay up until the end of the week, um, at which point we'll basically bring it down and, um, release this, uh, as open source.

**[1:06:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=3988s)** And, uh, everyone that contributes obviously is gonna get credited. So, um, your, your name will be on it.

**[1:06:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4001s)** Should we, like, uh, set up the repo locally and then we then start doing work? Like, what's the, the first thing we should do, basically?

**[1:06:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4016s)** So I've just finished setting up-

**[1:06:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4017s)** Yeah. Just, just clone the repo. Um, you, uh-- The easiest thing to do is to take- Uh, an agent like Claude and point it at, um, just launch it from that repo, from that directory, and just say, "Please, uh, bootstrap and launch this, this product," and away it will go.

**[1:07:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4036s)** If, if you guys run into any kind of technical things, we'll-- we're here, obviously. Yeah.

**[1:07:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4040s)** I have one question. Back tracking on the,

**[1:07:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4044s)** on the

**[1:07:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4045s)** Let's-- Hold on. Let's get you the, the mic. Oh, you got it?

**[1:07:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4048s)** Yeah, I've got it.

**[1:07:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4048s)** Okay.

**[1:07:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4048s)** I've got, I've got a lapel now, so.

**[1:07:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4049s)** Awesome. Cool. Yeah.

**[1:07:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4052s)** Can you hear me? Yeah. Perfect.

**[1:07:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4054s)** Yeah.

**[1:07:34](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4054s)** Um, so on the, on the slide where you had, like, the performance and you guys were, like, 80% and without Unblocked, it was 20%.

**[1:07:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4062s)** Yeah.

**[1:07:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4063s)** Um, and now I, I see that while you're basically hooking up, like, Unblocked to Claude Code. So, in a way, is it a fair comparison to say

**[1:07:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4073s)** I will use vanilla Claude Code with access to the MCP and to the skills?

**[1:07:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4079s)** Yeah.

**[1:07:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4079s)** And then I will use Claude Code hooked with Unblocked with the same MCPs and the same skills.

**[1:08:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4086s)** Yeah.

**[1:08:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4086s)** And here you can do the performance comparison, and here you still have a lot of alpha from, I, I guess whatever you are cooking inside the Unblocked. Is it, is it-- Was it the comparison that was done?

**[1:08:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4098s)** Or-

**[1:08:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4098s)** Yeah. It's-

**[1:08:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4098s)** Was it done without-- Was it done with a vanilla Claude Code but without context?

**[1:08:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4103s)** No, it was done with MCP servers like GitHub and Slack wired up.

**[1:08:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4106s)** I see.

**[1:08:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4107s)** Yeah.

**[1:08:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4107s)** Cool, cool.

**[1:08:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4107s)** We, we basically got parity with all the MCP servers of every SaaS vendor in one. It was like vanilla Claude, all MCPs, and the other one was Claude with Unblocked only,

**[1:08:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4119s)** and then do the task.

**[1:08:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4120s)** And same context, like the same context file as-

**[1:08:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4122s)** Yeah.

**[1:08:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4123s)** Same, same, same prompt.

**[1:08:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4124s)** And same access. Yeah.

**[1:08:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4125s)** Yeah.

**[1:08:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4127s)** It's, it's pretty fun. Yeah. Oh, thank you.

**[1:08:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4130s)** Um, maybe two questions. So one is, uh, I see that, like, a lot of these, like, social graphs are built with, like, the traditional network, uh, kinda calculation and net statistical aspects of networks.

**[1:09:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4143s)** Um, is this, like, the approach that you began with and it already worked the best? Or, uh, did you like... 'Cause, 'cause most of memory systems, they work more on, like, filtering out, like, episodic memory, something else, something else, something else, and this is, like, really scoring, really nice scoring system.

**[1:09:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4158s)** Yeah.

**[1:09:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4159s)** Uh, that's first question. Is it, like, also with the Unblocked?

**[1:09:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4162s)** Yeah.

**[1:09:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4162s)** Second question, um, you mentioned that it works with Teams, uh, Microsoft environment. I wonder what the differences did you observe between building social graphs for different environments? 'Cause on GitHub, I imagine it's very different than on SharePoint, Teams, et cetera, et cetera.

**[1:09:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4178s)** Yeah.

**[1:09:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4179s)** Is it also, like, this network stats based, or is it something different, uh-

**[1:09:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4184s)** Um, so, uh, I mean, our first implementation was, was incredibly naive, right? It was just using, uh, the numbers of PR contributions and comparing that directly with, uh, the number of PRs reviewed by each person.

**[1:09:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4199s)** So just a simple, like, numbers game. Um, [clears throat] with-- That, that didn't produce accurate team clusters. So then we, we got onto, um, the algorithms that you see here. Um, Unblocked does a little bit more than, than this, so this is kind of like a middle road.

**[1:10:15](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4215s)** Um, another strategy that Unblocked uses is, um, like, experts by, by vector clusters. So when we ingest the source code and vectorize it, um, we understand, like, who the, the, the most contributors are for that piece of source code.

**[1:10:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4232s)** So when we look up individuals, we can see what they've been working on and what the, um, the clusters and proximity are, and then relate people based on their, their cluster proximity.

**[1:10:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4242s)** So that's more of like an ML type approach. Um, and then there's a, a final layer, which is, um, uh, an sort of AI, LLM-heavy layer that does distillations of, uh, a whole bunch of different context elements.

**[1:10:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4257s)** Things that people have worked on in the past, conversations that they've been having in Slack. Um, and then when, when you take all that and you weigh it against, uh, the, like, procedurally generated graph, you get a much more accurate distillation.

**[1:11:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4272s)** There-- This one here, you'll notice, like, some, some people will get pulled into team clusters that you know are, you know, operating across many different teams, for example, and this won't account for that.

**[1:11:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4285s)** Yeah.

**[1:11:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4287s)** And then for the differences between, uh, like, different environments like GitHub versus Microsoft versus Slack, like this, uh... Do you need, like, different algorithms, different weights, let's say, that you ascribe there?

**[1:11:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4301s)** I mean, I don't want to take out all the secrets-

**[1:11:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4303s)** This-- So, no, no. This algorithm is, like, purely SCM based. So the algorithms for-- You're, you're right, like, um, Slack, Teams, they're quite a bit different because you don't have these review points.

**[1:11:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4316s)** Yeah.

**[1:11:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4316s)** So then it becomes, you know, who's the most active in particular channels, and then you, you need a distillation or a summary of what that channel is about, and then you need to vectorize that, and then you need to score it against the, the most frequent contributors.

**[1:12:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4331s)** Um, but it's not enough. You have to relate that back to the SCM data in order to figure out who the real experts are. One of, one of the problems that I, I've personally experienced in some organizations I've worked at is that you get, like, the noisy junior engineer, right?

**[1:12:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4346s)** So they're, they're very noisy, they love to talk, but the signal-to-noise ratio is not great. [chuckles] And, uh, just because someone's not saying a lot of things doesn't mean that their messages are not impactful.

**[1:12:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4359s)** So part of this game is about assessing the impact of, uh, when people say certain things, you know, how does that relate to the PRs that get spawned off as a consequence?

**[1:12:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4370s)** How many of those PRs get merged? You know, that sort of thing.

**[1:12:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4374s)** Yeah.

**[1:12:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4374s)** Yeah.

**[1:13:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4380s)** I sent a message to Slack that-

**[1:13:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4381s)** Oh

**[1:13:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4383s)** I don't think there's write access to the repo, is there?

**[1:13:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4386s)** Oh, is there not?

**[1:13:07](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4387s)** There should be.

**[1:13:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4388s)** Okay.

**[1:13:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4388s)** I'll check that.

**[1:13:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4389s)** I don't have it.

**[1:13:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4389s)** Well, you should be able to open a pull request. You can't push to main.

**[1:13:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4392s)** Okay.

**[1:13:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4393s)** So if that, if that's the situ- we sh- but I mean, we'll check.

**[1:13:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4396s)** Yeah, you should, you should be able to create a branch.

**[1:13:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4398s)** Oh, uh, no, no. Can-- He can't fork the repo either.

**[1:13:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4402s)** Oh, um, yeah, forks m-might be disabled.

**[1:13:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4406s)** This will be open source, like, at the end of the week, um, and your, all your contributions will be on it. [clears throat]

**[1:13:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4419s)** What's really fun is using that social graph tool later against your own repo and, like, showing your team. Yeah. Oh, sorry.

**[1:13:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4427s)** You can find stuff.

**[1:13:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4428s)** Oh, I'll do it, yeah. Come out. [chuckles]

**[1:14:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4452s)** I like that Unblocked tried to answer you for that question. [laughs]

**[1:14:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4461s)** Oh. You see that? The Slack auto response?

**[1:14:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4470s)** Yeah, I was like- [coughs]

**[1:14:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4473s)** Sorry, excuse me. Um. Are you in here?

**[1:14:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4478s)** That's a camera. Sorry.

**[1:14:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4480s)** Sorry, did we send it?

**[1:14:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4482s)** Oh, it's okay. I was just, um... [coughs]

**[1:15:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4516s)** Oh, okay. Um, let me check to see. That should not be the case.

**[1:15:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4529s)** Okay.

**[1:15:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4531s)** Let me know if you still need a GitHub invite.

**[1:15:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4535s)** Let me just check the members. I think there might... Yeah, there might be an issue here. Just a second.

**[1:15:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4542s)** Sick. Sick, sick, sick. Oh, these were direct assignments, so I think we have to, like, pull people

**[1:16:07](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4567s)** into the-

**[1:16:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4568s)** Oh, my God

**[1:16:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4568s)** ... whole project 'cause they're not, they're not org assigned.

**[1:16:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4572s)** Oh, GitHub. I love you. Zero nines of uptime.

**[1:16:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4579s)** Yeah. Okay, we'll fix this one here.

**[1:16:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4581s)** Yeah, and slam everybody in. That's crazy. [laughs] Oh, come on.

**[1:16:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4605s)** You got it up?

**[1:16:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4606s)** I, I'm trying to, so... 'Cause now we just need to add people.

**[1:16:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4610s)** Go to Settings.

**[1:16:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4611s)** Yeah.

**[1:16:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4611s)** Go to Collaborators. And then-

**[1:16:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4615s)** Just start adding people here. It's, it's super painful.

**[1:17:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4622s)** Unblocked, you all have write access. [laughs]

**[1:17:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4645s)** It is the name of the company.

**[1:17:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4646s)** Just, just validate that for us, if you would. [laughs]

**[1:17:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4648s)** We-- Yeah, please let me know.

**[1:17:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4651s)** Yeah.

**[1:17:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4652s)** Oh. Ba, ba, ba, da, da.

**[1:17:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4658s)** Thank you. I'm okay. I'm sorry.

**[1:17:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4662s)** Perfect. [laughs] All right.

**[1:17:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4668s)** I think I was the most, the first one here.

**[1:17:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4671s)** It's a little box.

**[1:17:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4672s)** Yeah, but

**[1:17:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4678s)** All right. We're getting real PRs now. There we go. [laughs]

**[1:18:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4682s)** Nice. Nice.

**[1:18:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4691s)** Hell yeah. Now let's do fun things.

**[1:18:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4711s)** Okay, nice.

**[1:18:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4726s)** Looks good to me.

**[1:18:50](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4730s)** What?

**[1:18:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4736s)** I think we, we have our, our first approved PR. [laughs]

**[1:19:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4750s)** I'm send- I'm just sending ridiculous chats to Unblocked, so you can see it try to answer questions in Slack as, as PRs come up [laughs].

**[1:19:19](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4759s)** I'm gonna see what it says about this.

**[1:19:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4762s)** Ask it to-

**[1:19:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4763s)** It's like, "Oh, let me think about it." [laughs]

**[1:19:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4764s)** Oh, did you ask it about the PR?

**[1:19:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4766s)** Yeah, about the PR. I think you accepted, so let's-

**[1:19:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4767s)** Oh, okay

**[1:19:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4767s)** ... we'll see what happens. [laughs]

**[1:19:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4769s)** Yeah. I mean, it did, it did approve it, so you know, Unblocked was-

**[1:19:32](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4772s)** Unblocked's like, "This looks good to me, man."

**[1:19:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4773s)** Unblocked was down. Only visible to you? Oh, no.

**[1:19:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4782s)** Oh, it's such a good answer, though. Nice PR. Good job, Unblocked. Great answer. [laughs]

**[1:20:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4801s)** Yep.

**[1:20:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4801s)** Sorry. Can I, can I... I just joined in later.

**[1:20:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4803s)** Yeah.

**[1:20:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4804s)** Can you send me the link or-

**[1:20:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4805s)** Oh, yeah, yeah. I'll put it back up. I'll put it back up. One sec.

**[1:20:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4809s)** Uh, where did it go? Actually, I lost the... [sighs]

**[1:20:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4830s)** Okay. Okay, thanks. It was over here. Boom.

**[1:20:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4836s)** Thank you.

**[1:20:37](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4837s)** Yeah.

**[1:20:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4842s)** Can we have a sneak peek of how it looks, the, the SaaS inside? I mean, how we can, you know, handle the sources, uh, or maybe see something-

**[1:20:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4852s)** Do you want-

**[1:20:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4852s)** ... the app?

**[1:20:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4853s)** Yeah, for sure. Yeah.

**[1:20:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4854s)** If that's possible.

**[1:20:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4855s)** Oh, yeah, yeah.

**[1:20:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4856s)** Yeah, of course. [laughs] We were focused on you building, but yeah. [laughs]

**[1:21:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4860s)** Yeah, but like not... Oh, sorry. What am I supposed to do?

**[1:21:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4863s)** Oh, no, it's okay. I mean, let's go.

**[1:21:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4864s)** Oh, oh, you-

**[1:21:05](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4865s)** Okay, okay. Sorry.

**[1:21:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4866s)** Oh, I... Sorry. So this, this, uh, this thing that I showed before, it, it is the project that exists in that repo.

**[1:21:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4873s)** Yeah, I know about it.

**[1:21:15](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4875s)** Oh, so the idea is like, um, think, think about features that you wanna add or things that you want to, to fix or like new components, and then just, uh, hack away at it and submit a PR and-

**[1:21:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4888s)** Sorry, I didn't get that far.

**[1:21:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4889s)** Yeah. [laughs]

**[1:21:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4889s)** My bad.

**[1:21:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4889s)** All good.

**[1:21:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4891s)** Um, do you wanna open up like a terminal session and show the MCP?

**[1:21:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4895s)** Oh, sure. Yeah.

**[1:21:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4896s)** 'Cause I'm s- Like, people can obviously use it, but they don't have all our source.

**[1:21:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4900s)** Let me just to-

**[1:21:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4900s)** Yeah

**[1:21:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4900s)** ... first explain where I'm coming from.

**[1:21:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4902s)** Yeah.

**[1:21:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4902s)** I'm a consultant. I really like the idea, but if I wanted to try it or propose it to a client, I cannot show the, the, the context graph or maybe get an idea how it works in internal answer.

**[1:21:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4913s)** Because I really like the idea. This is a-

**[1:21:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4915s)** Thank you

**[1:21:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4916s)** ... big problem. [laughs]

**[1:21:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4916s)** Yeah.

**[1:21:57](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4917s)** And, um, but without seeing the product, it's hard, you know, to-

**[1:22:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4923s)** Well, I mean, w- like one thing that you could do, um, if you're visiting clients is, uh, you can ask them if they run the tool on their, uh, on their, um, repo, and then it will generate this result for them-

**[1:22:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4937s)** Oh

**[1:22:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4937s)** ... so they can see on their own project what the value is, right? I think-

**[1:22:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4941s)** Peter, I think he's just asking about our product specifically, not this.

**[1:22:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4945s)** Oh, Unblocked.

**[1:22:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4946s)** Yeah. [laughs]

**[1:22:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4946s)** You're asking about Unblocked. [laughs]

**[1:22:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4947s)** My bad, man. [laughs]

**[1:22:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4948s)** I can go to-

**[1:22:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4950s)** We're driving this way.

**[1:22:31](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4951s)** Yeah. Sorry, sorry. Single track mind. [laughs] Um, okay. So your, your question is how can you demonstrate the value of Unblocked to customers or-

**[1:22:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4960s)** See the value.

**[1:22:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4961s)** Exactly. I mean-

**[1:22:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4962s)** Yeah

**[1:22:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4962s)** ... I guess the one big question customers have is all of this information enable, for example, if there's a conflict how we can maybe do, uh, data sources that conflict information.

**[1:22:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4974s)** Yeah.

**[1:22:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4975s)** And I understood that you can make... Sorry.

**[1:22:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4979s)** Yeah.

**[1:23:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4980s)** You can make conflicts emerge in, in your app, but, uh, um... And then there is the compliance layer, which is very interesting for corporate clients.

**[1:23:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4989s)** Yeah.

**[1:23:09](https://www.youtube.com/watch?v=5ID22ACI7IM&t=4989s)** Uh, I was thinking how this, um, is translated to a UX, because you know, m- many people are non... I understand it's mainly for coding.

**[1:23:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5000s)** Yeah.

**[1:23:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5001s)** And whether this is for technical people or maybe, you know, people overseeing some, uh, engineers or the engineer itself. I mean, just see how your platform works. But if it is, is out of context, I mean, I...

**[1:23:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5015s)** It's, it's okay. I-

**[1:23:37](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5017s)** No, no, that's, that's totally fine. So this, this dashboard is kind of like the, um, the, the sort of front-end customer interface to the product. So, you know, you come in here and you can ask any question about your code base or your, or your organization and get an answer for it here.

**[1:23:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5036s)** Um, this is right now, you know, attached to... Sorry, I lost my cursor. This is attached to, um, this test org that we have, but I could use it against Unblocked and I could say like, you know,

**[1:24:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5050s)** um, well, I have a little hot thing here that I can show.

**[1:24:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5053s)** Yeah.

**[1:24:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5056s)** Sorry.

**[1:24:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5056s)** Whoops. Yeah. So the source mark engine is, uh, an internal component that we use to track source code changes through time, including like where, um, you know, changes move between files and so on.

**[1:24:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5070s)** Um, so as a demonstration, you know, you can show off... I mean, you can book your, your customers into a demo with us and we can demonstrate this, or you can wire it up to your own organization and demonstrate this flow to customers, um, and try to find, you know, use cases where data sources conflict and demonstrate

**[1:24:51](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5091s)** that. The, the challenge with context engines is that it's really hard to demonstrate the value to someone without actually wiring it up. So there, there is a little bit of overhead there where people have to connect it to all their integrations.

**[1:25:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5104s)** Now, the good thing is, um, Unblocked has, uh, a free enterprise trial period, so people can try out the product in its fullest form before, um- Uh, p-paying for it. [laughs]

**[1:25:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5116s)** Yeah.

**[1:25:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5117s)** Sure.

**[1:25:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5118s)** So if some of that information is incorrect, you can just reply in the chatbot or flag it in the references?

**[1:25:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5124s)** Yes, exactly. Yeah.

**[1:25:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5126s)** Several groups of tags and what kind of priorities and measurements-

**[1:25:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5129s)** Yeah. So you can just-- you can reply here or you can say, "Not helpful," and explain why, and then, uh, it will distill it for the next, the next round.

**[1:25:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5138s)** So it will adjust some weights or confidence scores internally?

**[1:25:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5142s)** Uh, well, internally, what it does is it constructs task memory.

**[1:25:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5145s)** Emotional memory.

**[1:25:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5146s)** So, um, it looks for those kind of repeated signals and, uh, it-- this is actually where the experts graph comes in. It's used a lot. Um, the experts graph provides, like, weight.

**[1:25:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5159s)** So when an expert comes in and says, "That's not correct," it's gonna get some, some more weight and distill a memory for it. Um, if, uh, if it's just a new engineer that says, "That's not right," then that's not really a trustworthy source yet.

**[1:26:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5173s)** So, uh, you have to have a, a trustworthy source to, to base that on. Does that make sense?

**[1:26:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5180s)** Yeah, it makes a lot of sense. It's like social network-

**[1:26:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5183s)** Exactly

**[1:26:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5183s)** ... somehow. [laughs]

**[1:26:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5185s)** Yeah. Yeah.

**[1:26:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5185s)** Thanks.

**[1:26:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5186s)** No problem.

**[1:26:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5190s)** Sweet.

**[1:26:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5193s)** Changes.

**[1:26:33](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5193s)** Cool.

**[1:26:38](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5198s)** What is your memory source look like? Is it files?

**[1:26:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5202s)** Oh, under the hood?

**[1:26:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5203s)** Yeah.

**[1:26:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5203s)** Um, well, when it's presented to the AI, it's presented as, as files. Um, but under the hood, we store it in, you know, database tables and stuff. Um, like, the memories are, are, are constituted from a bunch of different sources, so they're not just, like, flat file-based.

**[1:27:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5222s)** You know, they'll be-- the whole memory construct will be hydrated at runtime. So yeah.

**[1:27:07](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5227s)** And will you just give your agent tools to, like, query your database based on whatever criteria the user's updating?

**[1:27:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5234s)** Yeah. Well, for-- Yeah, so yes. Um, there are a bunch of tools for data retrieval. For memory specifically, um, you can't really leave it up to the agent to do memory hydration because that's kind of like part of the seed context.

**[1:27:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5249s)** In order to get the agent to go in the right direction, you have to seed it with the appropriate data, and experts context is a good jump-off point for the agent.

**[1:27:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5259s)** So yeah.

**[1:27:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5263s)** Thank you.

**[1:27:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5263s)** Yep.

**[1:27:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5265s)** Thank you. Uh, is there any official benchmark that kind of track the type of value you try to bring? Like, um-

**[1:27:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5272s)** Yeah.

**[1:27:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5273s)** Yeah, because it feel like it's not exactly coding.

**[1:27:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5275s)** Yeah.

**[1:27:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5276s)** Well, it is, but yeah, I'm curious if there's any, uh, public things that, uh-

**[1:27:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5279s)** It's-

**[1:27:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5279s)** ... you're tracking yourself against.

**[1:28:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5281s)** So we, we, we [laughs] we do have some internal benchmarks. Um, you're right, it's a little bit squishy. Um, so Anthro-- Th-- Have you, have you heard Boris Cherny talk, um, at Claude Code?

**[1:28:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5291s)** He's like-

**[1:28:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5292s)** Uh-

**[1:28:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5292s)** ... the creator of Claude Code.

**[1:28:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5293s)** The creator of Claude Code. Yeah. So he, um, [laughs] did this interview where they were talking about, like, how they measure success, uh, for Claude Code internally. This may have changed 'cause there's a lot of benchmarks now that they have.

**[1:28:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5307s)** Like, they, they have, like, the, the Shitpost benchmark. You guys have probably seen that one. [laughs] Um, but it-- but what that really distills down to is vibes. [laughs] And so the most important thing in, uh, systems like this is to capture sentiment.

**[1:28:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5320s)** And so if your sentiment is, uh, is trending upwards, then, um, that's a good thing. Our, our sentiment right now is, uh, on a scale of minus 100 to 100, somewhere around 60, uh, 60 score.

**[1:28:55](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5335s)** So on a normalized scale, that's like 0.75 to 0.8.

**[1:29:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5340s)** So, so the vibe would be captured by something like maybe less back and forth on the PRs or maybe, um, I don't know, you having less back and forth with Claude to get your stuff done, so-

**[1:29:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5352s)** Yeah

**[1:29:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5352s)** ... this type of-

**[1:29:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5352s)** So [laughs] the-

**[1:29:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5353s)** All right

**[1:29:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5353s)** ... the vibes are, like, they're, they're people satisfied, right? So satisfaction can come from a lot of different sources, and dissatisfaction can come from a lot of different sources.

**[1:29:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5364s)** So the way to think about that is that it, it encodes all of those things. Um, but you can capture specific metrics, and we do, how long things take, and we're actually currently working really hard to bring the, uh, response times down because, um,

**[1:29:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5381s)** uh, you know, even though agents are, um-- Here's the interesting thing. As we move towards a more autonomous universe, response times for MCP servers are actually less and less important.

**[1:29:53](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5393s)** The more important thing is that they get the answer absolutely bang on.

**[1:29:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5398s)** Yeah.

**[1:29:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5398s)** And the reason is because, um, the, the amount of time that a context engine spends collecting all that information and distilling it is a microcosm of what the full task takes to implement and to, and to traverse.

**[1:30:14](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5414s)** So if you can spend a little bit more time and cut the implementation down by, like, 60, 70, 80%, that's a huge win.

**[1:30:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5422s)** Right.

**[1:30:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5423s)** Yeah.

**[1:30:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5423s)** And-

**[1:30:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5424s)** Oh, go ahead.

**[1:30:24](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5424s)** Yeah, sorry. S-very small follow-up.

**[1:30:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5426s)** Yeah.

**[1:30:26](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5426s)** Actually, I'm curious, do you have any, uh, rough, uh, numbers on how much time does it spend retrieving context versus executing the task? Uh, to your point, like, is it 10% right now or 90%, or is it, uh-- I, I have no idea.

**[1:30:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5441s)** I mean, I have my own experience, but-

**[1:30:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5442s)** It's like, yeah, um, agent context collection is probably close to that number. It's like 90%. Um, the actual code writing part is really, really fast. If, if-- You can even just watch what an agent's doing, um, when it writes the code that output tokens are, by the way, the, the thing that drags down, um, the, the performance.

**[1:31:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5466s)** Everyone used to think it was input tokens. We've run tons of experiments with this. You can bring the input token size up and, you know, time to first output token now is, is pretty, pretty good.

**[1:31:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5476s)** Like, it's pretty highly optimized. The thing that really impacts performance is output tokens. So, um, you have to be, like, judicious with the way that you collect and supply context back to the agent, uh, so that it remains tight on its output loops as well.

**[1:31:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5495s)** For, um, for one benchmark that Peter mentioned in the talk, we, we gave an ambitious task, 'cause obviously it's prompt-dependent how much time you're adding and, like, with a context engine.

**[1:31:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5504s)** Um, but the ambitious task we gave was to implement the new adaptive thinking mode in Anthropic's tool chain when they introduced that, which as mentioned, it went from a twenty-five minute wall clock time to it with, with Unblocked, with a context engine.

**[1:31:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5519s)** The other case without was two and a half hours. It was two hours and twenty-five minutes. But the main reason for that was we gave it all the data, we ran the prompt, and then its first output was, like, totally wrong.

**[1:32:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5530s)** So you had to-- the human had to loop again and be like, "No, no, this, this, this." And the next output was wrong and the next output. So once you do four loops, you have like a two and a half hour wall clock time versus obviously the twenty-five minute when it did not need that, when there's no

**[1:32:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5543s)** corrections required.

**[1:32:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5545s)** Yeah.

**[1:32:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5545s)** Um, so as mentioned, it's g- think of it as a waterfall. The more high quality, correct, like, s- high signal context you have up front, the better every single thing the agent's gonna do until it says it's done [chuckles] whether it got it right or not.

**[1:32:39](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5559s)** Yeah.

**[1:32:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5562s)** Yeah.

**[1:32:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5564s)** Man's got it.

**[1:32:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5567s)** You also mentioned that, uh, the token usage on tool calls and like just information search really decreased. So-

**[1:32:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5576s)** Yeah

**[1:32:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5576s)** ... I know that a lot of these tools that provide, uh, or aggregators for tool use, they have insane, like, uh, token usage. So maybe you have like some estimations on how, like, let's say I need a Slack conversation, some summary from one conversation to another, or like how people interact there would be like sixty K tokens

**[1:33:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5597s)** on Composio. I wonder how many tokens it would be like using, uh, Unblocked.

**[1:33:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5603s)** Yeah. It, uh, lo-lower. [laughs] We're still very vibes there. Like, it's hard to get real data from other customer or people in the market. Um, but the, again, with that same ta-- I'm gonna keep talking to the same task as ZZ.

**[1:33:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5616s)** That one went from twenty-one million token total usage to ten million token with the context engine. So a part of that though is 'cause you didn't have to doom loop.

**[1:33:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5626s)** Mm-hmm.

**[1:33:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5627s)** So when, when the, of course, like that increased a lot of the tokens expense. Like, so we did drop it by fifty percent on a large task. Again, obviously, if you're like, "Yo, center a div," you're not gonna get a lot of gain. [laughs]

**[1:33:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5638s)** It's like probably in the training data. Um, but yeah, like any feature, uh, fix, like so a lot of like, again, a lot of what people are putting through Unblocked are what an engineer is doing every day.

**[1:34:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5648s)** It's very rare that you're doing a task that's like so, I don't know, minor that like... I mean, then again, I've asked, I've asked Claude to do git push, so I'm not the only one I bet. [laughs]

**[1:34:18](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5658s)** I was like, "You do it." It's like, why did that cost me thirty cents? [laughs]

**[1:34:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5662s)** I don't know.

**[1:34:22](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5662s)** It's running some type of-

**[1:34:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5663s)** Yeah. I put, I did all the effort to put my GPG keys in the right place, so I'm like, "Claude,

**[1:34:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5669s)** go." Any more questions while y'all ship? Any confusion? Anything I can unblock for you? It's my purpose in life.

**[1:34:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5681s)** Sorry, you may have answered this question already, but, um, so you're, are you using knowledge base, knowledge base RAG on, in Unblocked? Or what exactly is the tech that you are surfacing?

**[1:34:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5692s)** Oh, so many things. [laughs] Uh, I can come talk to you at the side. I'll take my mic off. I'm just gonna answer that question.

**[1:34:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5699s)** Sure.

**[1:35:00](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5700s)** That was just the-

**[1:35:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5706s)** See, incredibly talented individual. Oh, thank you.

**[1:35:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5711s)** What's, what's

**[1:35:30](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5730s)** the churn rate on the like data? Like the knowledge that you got-

**[1:35:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5746s)** Oh, it's, it's real time, basically. So, um, there, I guess there's, there's two parts to that question. One is like how much or how frequently Unblocked updates the data on the back end.

**[1:35:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5759s)** Um, so it's, it's real time for many of the integrations and then on a, a cron job for others because for those, for those particular integrations, they don't have web hooks, basically.

**[1:36:10](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5770s)** Yeah, I was gonna say push, pull, right.

**[1:36:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5771s)** Yeah. But the, the dis- so that means that rebuilding the graph data has to happen on a, on a very frequent basis.

**[1:36:20](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5780s)** Zero. Zero.

**[1:36:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5783s)** Yeah. Yeah.

**[1:36:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5789s)** If I, if I think of like good parts, it's almost like knowledge as a whole sort of thing. But, um, if I think of like hashing for example, like rehashing something-

**[1:36:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5800s)** Yeah

**[1:36:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5800s)** ... changing data-

**[1:36:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5801s)** Yeah

**[1:36:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5801s)** ... it's just like recomputing the whole thing.

**[1:36:43](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5803s)** Yeah.

**[1:36:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5806s)** Is that like similar?

**[1:36:47](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5807s)** No, it's, it's incremental. So our, our like, you know, social graph builder algorithm has an incremental component to it, so we don't have to rerun the whole thing. Um, but also, uh, social graphs are less sensitive to frequent changes in data because it's unlikely that, you know, a single change is gonna make a huge impact on the

**[1:37:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5832s)** experts graph unless your organization is brand new. So for-

**[1:37:16](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5836s)** There's gonna be attempts to kind of change essentially over time.

**[1:37:21](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5841s)** Yeah

**[1:37:23](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5843s)** Sometimes collecting data [background chatter]

**[1:37:25](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5845s)** Yes. Yeah. So as an example, um, we do best practices distillation on a much lower cadence, like basically w- uh, week by week because, uh, yeah, it just doesn't change that much.

**[1:37:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5861s)** Yeah. Yeah. [background chatter]

**[1:37:48](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5868s)** Do you get, do you get any pushback at all from like customers from like a privacy or, uh, yeah, so, so like how are you, uh, holding that data?

**[1:37:59](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5879s)** 'Cause that's what I was expecting.

**[1:38:01](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5881s)** Um, well, the... Oh, yeah. Re- r- repeat your question. That's a good question, so I wanna make sure we get that one down.

**[1:38:08](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5888s)** Um, yeah, in terms of-

**[1:38:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5893s)** Oh.

**[1:38:13](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5893s)** In, in, in terms of customer privacy, data retention, um, kind of-

**[1:38:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5897s)** Yeah

**[1:38:17](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5897s)** ... from, from my point of view, I'm thinking of like enterprise SaaS or even like on-premise type deployments, which I'm, I'm not suggesting that you... I'm, I'm just thinking of that customer kind of-

**[1:38:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5907s)** Yeah

**[1:38:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5907s)** ... modality.

**[1:38:27](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5907s)** Yeah.

**[1:38:28](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5908s)** Um, yeah. Do you get, do you get pushback? Do you... How do they feel about you holding data? It's another processor in the loop.

**[1:38:36](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5916s)** Um, well, so the, the, the privacy discussions happen at the organizational level, so it, um, uh, we don't actually run into a lot of friction. Um, there are definitely environments like in government and at banks that have, uh, super sensitive needs.

**[1:38:54](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5934s)** And, and so for those needs, we have an on-prem solution. But it's definitely not the path that I would recommend. Like staying cloud-based, like we, we have very large enterprise organizations, uh, that are entirely cloud-based, like fully cloud-based.

**[1:39:11](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5951s)** Um, the, you know, the, the secret sauce is kind of like less encoded in source code now and more encoded in, um, uh, the reasoning. So organizations tend to be a little bit more sensitive around things like Slack data, for instance.

**[1:39:29](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5969s)** But, uh, the way that we store, uh, data, like we have a whole white paper about how we protect customer data. Um, and it's never been a problem.

**[1:39:40](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5980s)** Yeah.

**[1:39:42](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5982s)** Can you run on-prem?

**[1:39:44](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5984s)** Pardon me?

**[1:39:45](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5985s)** Can you run on-prem?

**[1:39:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5986s)** Yes. We, we do have an on-prem solution, but a- as I say, like it's, it's not the recommended approach, [laughs] but for sensitive environments, for sure. Yeah.

**[1:39:56](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5996s)** I missed why it wasn't recommended. Sorry.

**[1:39:58](https://www.youtube.com/watch?v=5ID22ACI7IM&t=5998s)** Oh, why it's not recommended? Um, well, the cloud-based integrations, um, g- you know, get updated more frequently, and so there's software patches. It's a little bit harder to maintain within an organization.

**[1:40:12](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6012s)** Uh, there's, there's one customer, it's a bank, um, where administering, uh, the platform becomes quite difficult because they have network isolation. And so like now one of us has to, you know, sit within that network and administer the platform, or we have to train, uh, individuals within the company to administer the platform.

**[1:40:35](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6035s)** So it's just, it's more of a, a maintenance and, um, hand-holding exercise.

**[1:40:41](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6041s)** But yeah.

**[1:40:46](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6046s)** Makes sense. Yeah.

**[1:40:49](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6049s)** Yeah, exactly. That's exactly right.

**[1:40:52](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6052s)** Thank you so much for the talk.

**[1:41:02](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6062s)** Yeah. Thank you.

**[1:41:03](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6063s)** Really nice.

**[1:41:04](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6064s)** Thanks for coming.

**[1:41:06](https://www.youtube.com/watch?v=5ID22ACI7IM&t=6066s)** Thanks. [outro music]
