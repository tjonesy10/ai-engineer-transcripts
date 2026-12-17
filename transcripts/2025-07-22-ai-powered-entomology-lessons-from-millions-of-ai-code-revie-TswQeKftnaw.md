---
title: "AI powered entomology: Lessons from millions of AI code reviews — Tomas Reimers, Graphite"
video_id: "TswQeKftnaw"
url: "https://www.youtube.com/watch?v=TswQeKftnaw"
upload_date: "2025-07-22"
date_precision: "exact"
duration: "10:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2260
---

# AI powered entomology: Lessons from millions of AI code reviews — Tomas Reimers, Graphite

[Watch on YouTube](https://www.youtube.com/watch?v=TswQeKftnaw) · uploaded 2025-07-22 · 10:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/TswQeKftnaw-ai-powered-entomology-lessons-from-millions-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=TswQeKftnaw&t=0s)** [upbeat music] Thank you all so much for coming to this talk.

**[00:16](https://www.youtube.com/watch?v=TswQeKftnaw&t=16s)** Um, thank you for being at this conference, generally. My name's Tomas. I'm one of the co-founders of Graphite, and I'm here to talk to you around AI-powered entomology. If you don't know, entomology is the study of bugs.

**[00:26](https://www.youtube.com/watch?v=TswQeKftnaw&t=26s)** It's something that we do-- we-- It's very near and dear to our heart and part of what our product does. So Graphite, for those of you that don't know, builds a product called Diamond.

**[00:34](https://www.youtube.com/watch?v=TswQeKftnaw&t=34s)** Diamond's an AI-powered code reviewer. You go ahead, you, uh, you connect it to your GitHub, and it goes ahead and finds bugs. The project started about a year ago.

**[00:42](https://www.youtube.com/watch?v=TswQeKftnaw&t=42s)** What we started to notice was that the amount of code being written by AI was going up and up and up, but so was the amount of bugs. And after really thinking about it, we thought that, you know, this might actually be part and parcel, and what we need to do is we need to find a way

**[00:55](https://www.youtube.com/watch?v=TswQeKftnaw&t=55s)** to better address these bugs in general. Uh, given the technological advances, the first thing we turned to was AI itself, and we started to ask, "Well, maybe AI is creating the bugs, but can it also find the bugs?

**[01:08](https://www.youtube.com/watch?v=TswQeKftnaw&t=68s)** Can it help us?" Um, we started to go ahead and do things like ask Claude, "Hey, here's a PR, can you find bugs on this PR?" And we were pretty impressed with the early results.

**[01:18](https://www.youtube.com/watch?v=TswQeKftnaw&t=78s)** Here's an example actually pulled from this week from our codebase, where it turns out that in certain instances we'd be returning one of our database ORM classes uninstantiated, which would go ahead and crash our server.

**[01:29](https://www.youtube.com/watch?v=TswQeKftnaw&t=89s)** Here's an example that came up on Twitter this week from our bot that found that, um, in certain instances, there would be math being done around border radiuses that would lead to a division by a negative number and would then go ahead and crash the front end.

**[01:42](https://www.youtube.com/watch?v=TswQeKftnaw&t=102s)** So to answer the question, it turns out AI can find bugs. That's the end of the talk. I'm kidding. If you've tried this, [laughing] um, you know you've probably had a really, really frustrating experience.

**[01:51](https://www.youtube.com/watch?v=TswQeKftnaw&t=111s)** Um, we also went ahead and saw things like, "You should update this code to do what it already does," "CSS doesn't work this way when it does," or my favorite, "You should revert this code to what it used to do because it used to do it." [laughing]

**[02:04](https://www.youtube.com/watch?v=TswQeKftnaw&t=124s)** Um, getting those lost us a lot of confidence, but we started to think, well, we're seeing some really good things, and we're seeing some really bad things, a-and maybe there's actually more than one type of bug.

**[02:15](https://www.youtube.com/watch?v=TswQeKftnaw&t=135s)** Maybe there's more than one type of thing an LLM can find. And so we started with the most basic division of, well, there's probably stuff that LLMs are good at catching and things that they're not good at catching.

**[02:25](https://www.youtube.com/watch?v=TswQeKftnaw&t=145s)** At the end of the day, LLMs ultimately try and mimic the thing that you're asking them to do, and if you ask them, "Hey, what kind of code review comments would be left on this PR?"

**[02:33](https://www.youtube.com/watch?v=TswQeKftnaw&t=153s)** It goes ahead and leaves everything, both those that are within its capability and things that are not within its capability. And so we started to categorize those. What we found, though, was even when we categorized those, the LLM would start to leave comments like this:

**[02:46](https://www.youtube.com/watch?v=TswQeKftnaw&t=166s)** "You should add a comment describing what this class does," "You should extract this logic out into a function," or, "You should make sure this code has tests." While these are technically correct, to developers they're really frustrating, and I think this was actually one of the most, like, insightful moments for us in building this project, was when we

**[03:03](https://www.youtube.com/watch?v=TswQeKftnaw&t=183s)** sat down with our design team and we started to actually go through past bugs, um, both those left by, uh, our bot and by humans in our own codebase.

**[03:13](https://www.youtube.com/watch?v=TswQeKftnaw&t=193s)** The developers were all pretty much on the same page of like, "Yep, I'd be okay if an LLM left that. No, I would not be okay if an LLM left that.

**[03:19](https://www.youtube.com/watch?v=TswQeKftnaw&t=199s)** Yes, I'd be okay." And our designers were actually kind of baffled by it. They were like, "Well, but, like, that kinda looks like that other comment." And I think that what's happening here in the mind of the developer is if you go ahead and you read a type of comment like this, um, maybe you find it pedantic,

**[03:34](https://www.youtube.com/watch?v=TswQeKftnaw&t=214s)** frustrating, annoying when it comes from an LLM, and you're much more welcoming to it when it comes from a human. And so as we started to think more around sort of that classification of bugs, we started to think around actually a second axis here, which was there's stuff LLMs can catch and LLMs can't catch, but there's also

**[03:49](https://www.youtube.com/watch?v=TswQeKftnaw&t=229s)** stuff that humans want to receive from an LLM and humans don't want to receive from an LLM.

**[03:55](https://www.youtube.com/watch?v=TswQeKftnaw&t=235s)** And so what we went ahead and we, uh, what we went ahead and did was we went ahead, and we actually took ten thousand comments from our own codebase, from open source codebases, uh, open source codebases, and we fed them to various LLMs, and we asked them to car-- uh, categorize them.

**[04:10](https://www.youtube.com/watch?v=TswQeKftnaw&t=250s)** And we did that not just once, but we did that quite a few times, and then we went ahead, and we summarized those comments. And what we ended up with was actually this chart, uh, where it says there's actually quite a few different types of bugs that you see left on codebases in the wild.

**[04:24](https://www.youtube.com/watch?v=TswQeKftnaw&t=264s)** Ignoring LLMs for a second, just talking around humans, you see things which are bugs. Those are logical inconsistencies that lead the code to behave in a way it doesn't want to behave.

**[04:32](https://www.youtube.com/watch?v=TswQeKftnaw&t=272s)** There's also accidentally committed code. This actually shows up more than you would expect. Um, there are performance and security concerns. There's documentation where the code says one thing and does another, and it's not clear which one's right.

**[04:43](https://www.youtube.com/watch?v=TswQeKftnaw&t=283s)** Um, there's stylistic changes. Things like, "Hey, um, you should update this comment," or, "In this codebase we follow this other pattern." And then there's a lot of stuff outside of sort of that top right quadrant.

**[04:53](https://www.youtube.com/watch?v=TswQeKftnaw&t=293s)** So in the bottom right, where humans want to receive it, but the LLMs don't seem to be able to get there yet, are things like tribal knowledge. Uh, one class of comment that you'll see a lot in PRs is, "Hey, we used to do it this way.

**[05:06](https://www.youtube.com/watch?v=TswQeKftnaw&t=306s)** We don't do it this way anymore because of blank." This documentation doesn't exist. It exists in the heads of your senior developers. And that's wonderful, but it's really hard for an AI to be able to mind-read to that.

**[05:18](https://www.youtube.com/watch?v=TswQeKftnaw&t=318s)** On the left side, where LLMs definitely can catch it but humans don't want to receive, are those things I showed you earlier, code cleanliness and best practice. Examples of these that we've found are, uh, comment this function, add tests, extract this type out into a different type, extract this logic out into a function.

**[05:34](https://www.youtube.com/watch?v=TswQeKftnaw&t=334s)** While this is always correct to say, I think it's really hard to know when to apply to an LLM. I think as a human, you're applying some kind of barometer of, well, in this codebase, this logic is particularly tricky, and I think someone's gonna get tripped up, so we should extract it out, versus, well, in this codebase

**[05:50](https://www.youtube.com/watch?v=TswQeKftnaw&t=350s)** it's actually fine. But what-- A bot can pretty much always leave this comment. I'd actually make the argument a human can pretty much always leave this comment and it be technically correct.

**[05:58](https://www.youtube.com/watch?v=TswQeKftnaw&t=358s)** The question is whether it's welcome in the codebase. And one thing I'm gonna say sort of like outside of all of this is as you add more-

**[06:06](https://www.youtube.com/watch?v=TswQeKftnaw&t=366s)** This area seems to become larger of what people are comfortable with. But for now, given the context that we have, given the code base, the past history, the, uh, your style guide and rules, we are what we have.

**[06:18](https://www.youtube.com/watch?v=TswQeKftnaw&t=378s)** We have what we have. And so we end up with this idea of, well, it turns out that these are basically the classes of comments that we think that human-- that LLMs can both create and humans want to receive.

**[06:33](https://www.youtube.com/watch?v=TswQeKftnaw&t=393s)** Now, if you've worked with LLMs, you know that these kinds of offline passes and first passes are great for initial categorizations. But the much harder question is: How do you know that you're right continuously, right?

**[06:44](https://www.youtube.com/watch?v=TswQeKftnaw&t=404s)** We can-- So a-as the story goes, we went ahead, we basically started to characterize comments that LLMs leave. We updated our prompts to only prompt the LLM to do things that were in its capacity and that humans wanted to receive.

**[06:56](https://www.youtube.com/watch?v=TswQeKftnaw&t=416s)** And people anecdotally started to like it a lot more. But as we started to then think around, well, how can we get this LLM to... How do we know that this is going right?

**[07:05](https://www.youtube.com/watch?v=TswQeKftnaw&t=425s)** As we think around new LLMs, as we got into Claude 4 or Opus instead of Sonnet, how do we know that we're actually staying in this top right quadrant?

**[07:13](https://www.youtube.com/watch?v=TswQeKftnaw&t=433s)** And as we increase the context, how do we know that this, that this isn't growing on us? And actually, maybe there are even more types of comments that we could be leaving that we're not leaving already.

**[07:24](https://www.youtube.com/watch?v=TswQeKftnaw&t=444s)** And so first and foremost, we started by just looking at what kinds of comments is the thing currently leaving. Your mileage may vary. For us, this is roughly the proportion we see of comments being left by the LLM right now based just on what we've seen.

**[07:39](https://www.youtube.com/watch?v=TswQeKftnaw&t=459s)** But the, the deeper question for us was how do we, how do we measure the success, right? Like, given this quadrant, how do we know that in the-- we're in the top right?

**[07:47](https://www.youtube.com/watch?v=TswQeKftnaw&t=467s)** The first one was easy for us. So think around what they can catch and they can't catch. What we started to do was we started to actually add upvotes and downvotes to the product.

**[07:55](https://www.youtube.com/watch?v=TswQeKftnaw&t=475s)** So we let you go ahead and emoji react in these comments, and they pretty much tell us when the LLM's hallucinating. When we start to see an upvote-- When we start to see a, when we start to see a downvote spike, we know that, okay, we might be trying to extend this thing beyond its capabilities.

**[08:08](https://www.youtube.com/watch?v=TswQeKftnaw&t=488s)** We, we need to tone it down. But the second one was a lot harder. That humans want to receive and humans don't want to receive was something that we weren't really sure how to get at.

**[08:18](https://www.youtube.com/watch?v=TswQeKftnaw&t=498s)** And so upvote, downvote, we implemented it. We see about a less than a four percent downvote rate these days. We felt pretty good about that. The second one, as we started to think around it, well, what we realized was, well, what's the point of a comment?

**[08:30](https://www.youtube.com/watch?v=TswQeKftnaw&t=510s)** Why do you leave a comment in code review? You leave a comment in code review ultimately so that someone actually updates the code to reflect that. And so our question was, well, can we measure that?

**[08:38](https://www.youtube.com/watch?v=TswQeKftnaw&t=518s)** Can we measure what percent of comments actually lead to the change that they describe? And so we started to do that. We started to ask that question of, on open source repos and on the variety of repos that Graphite, which is a code review tool, has access to, can we actually start to measure that number?

**[08:52](https://www.youtube.com/watch?v=TswQeKftnaw&t=532s)** And I think one of the most fascinating things we found, um, was that only about fifty percent of human comments lead to changes. And so we started to ask the question of, well, could we get the LLM to, to at least this, right?

**[09:04](https://www.youtube.com/watch?v=TswQeKftnaw&t=544s)** Because if we get it to at least this, it's at least leaving, uh, comments on the level of fidelity that humans are. Now, you might be sitting in the audience and being like, "Well, why don't a hundred percent of, uh, comments lead to, lead to action?"

**[09:15](https://www.youtube.com/watch?v=TswQeKftnaw&t=555s)** I wanna, I wanna caveat this number. I'm saying lead to action within that PR itself. And so a lot of comments are sometimes fixed forward, where people are like, "Hey, I, I hear you, and I'm gonna fix this in a follow-up."

**[09:26](https://www.youtube.com/watch?v=TswQeKftnaw&t=566s)** A lot of comments are also like, "Hey, as a, a heads-up, in the future, if you do this, maybe you can do it this other way," but don't need to be acted on then.

**[09:34](https://www.youtube.com/watch?v=TswQeKftnaw&t=574s)** I think there's a, there's a fair-- And some of them are just purely preferential of, "I would do it this way." Someone disagrees. In healthy code review cultures, that space for disagreement exists.

**[09:43](https://www.youtube.com/watch?v=TswQeKftnaw&t=583s)** And so we started to measure this, and we started to say, "Could we get the bot here?" Um, over time, we actually have. So as of March, we're at fifty-two percent, which is to say that if you start to actually prompt it correctly, you can get there.

**[09:54](https://www.youtube.com/watch?v=TswQeKftnaw&t=594s)** And I think our, our sort of broader thesis is that, um, this measuring, uh, getting, uh, bugs via an LLM does actually work. Um, if you wanna try any of these findings in production, um, Diamond is our product that, uh, offers it.

**[10:10](https://www.youtube.com/watch?v=TswQeKftnaw&t=610s)** We have a booth over there. Um, thank you. [audience applauding] [upbeat music]
