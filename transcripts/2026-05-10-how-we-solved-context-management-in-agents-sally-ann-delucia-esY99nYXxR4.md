---
title: "How we solved Context Management in Agents — Sally-Ann Delucia"
video_id: "esY99nYXxR4"
url: "https://www.youtube.com/watch?v=esY99nYXxR4"
upload_date: "2026-05-10"
date_precision: "exact"
duration: "16:17"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3623
---

# How we solved Context Management in Agents — Sally-Ann Delucia

[Watch on YouTube](https://www.youtube.com/watch?v=esY99nYXxR4) · uploaded 2026-05-10 · 16:17 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/esY99nYXxR4-we-solved-context-management-in-agents))

## Transcript

**[00:00](https://www.youtube.com/watch?v=esY99nYXxR4&t=0s)** [upbeat music] All right, welcome.

**[00:15](https://www.youtube.com/watch?v=esY99nYXxR4&t=15s)** Thanks so much for coming today. Um, I'm here to talk a little bit about context windows, and I'm really excited because I get to talk about something that my team and I have been building for honestly close to a year now, uh, which is our AI agent Alyx.

**[00:28](https://www.youtube.com/watch?v=esY99nYXxR4&t=28s)** Um, so I'm gonna talk a little bit about some of the lessons we learned about context management and, uh, escaping the context window. So who am I? I'm Sally-Ann.

**[00:36](https://www.youtube.com/watch?v=esY99nYXxR4&t=36s)** I am the head of product at Arize. I have a technical background. I started out in data science, and now I build products for teams. Um, I'm hands-on. I'm a core contributor of Alyx.

**[00:45](https://www.youtube.com/watch?v=esY99nYXxR4&t=45s)** I'm not only a PM, but I also function a little bit as a part-time AI engineer as well. So I know the pain of building these products firsthand, and it is not easy to build a successful agent.

**[00:54](https://www.youtube.com/watch?v=esY99nYXxR4&t=54s)** Uh, my job today really is to turn those pains into tools that may actually help AI eng and AI PMs.

**[01:01](https://www.youtube.com/watch?v=esY99nYXxR4&t=61s)** I'm gonna talk a little bit about Alyx. I don't wanna spend a lot of time on Alyx. If you wanna know more about what we built, come find me in the booth downstairs.

**[01:07](https://www.youtube.com/watch?v=esY99nYXxR4&t=67s)** I'll give you a demo, but basically what Alyx is is an AI harness. It's here to help you build your AI applications. We have advanced planning, forty-plus skills built into it, core workflows across prompt engineering, like prompt optimization, data gen, data augmentation, annotations, et cetera.

**[01:24](https://www.youtube.com/watch?v=esY99nYXxR4&t=84s)** Uh, that's just a screenshot from our product, but yeah, come find me if you'd like a demo.

**[01:29](https://www.youtube.com/watch?v=esY99nYXxR4&t=89s)** For today's talk, I'm gonna talk a little bit about the problem of context engineering, context management, tell you a little bit about a vicious loop that we got stuck in, how we escaped that loop, and then how long conversations can break agents, a little bit about what we learned about sub-agents, and then I'll tell you a little

**[01:43](https://www.youtube.com/watch?v=esY99nYXxR4&t=103s)** bit about what we're still working on 'cause we certainly haven't figured everything out. So the problem, I think like mid last year, this term context engineering started to become more and more popular.

**[01:52](https://www.youtube.com/watch?v=esY99nYXxR4&t=112s)** This is an X from Andrej Karpathy about plus one-ing context engineering over prompt engineering. I think very early on everybody was really, really focused on the prompts, but we started to realize that the context is what really made an agent fail or succeed.

**[02:06](https://www.youtube.com/watch?v=esY99nYXxR4&t=126s)** Um, and so the stack has really changed. We're no longer really focused just on the prompts. We're focused on the new engineering problem, which is context. So my little perspective is the best context strategy is one that lets your agents remember what it needs to, um, and forget what it doesn't.

**[02:21](https://www.youtube.com/watch?v=esY99nYXxR4&t=141s)** Hope we get a little bit of that. Thank you. And so we're gonna talk a little bit about how you do that, but first, let's talk about why context management even matters.

**[02:28](https://www.youtube.com/watch?v=esY99nYXxR4&t=148s)** So I think a lot of folks think, um, like context management is just like what fits in the window, but context engineering is really choosing strategically what the model sees.

**[02:37](https://www.youtube.com/watch?v=esY99nYXxR4&t=157s)** It's really important that you think about what the data is that is most important and not just think about, "Oh, I only have X amount of tokens. Let's shove as much as I can in there and see how it does."

**[02:45](https://www.youtube.com/watch?v=esY99nYXxR4&t=165s)** So it's not just staying under that token limit, it's being strategic about it, and that's why it really matters. All these different applications, a lot of the times it's running on top of your context, and so what you choose to let the model see really matters.

**[02:58](https://www.youtube.com/watch?v=esY99nYXxR4&t=178s)** It can make or break the experience there. And so our reality with Alyx is Alyx is built on, on top of Arize, which is our observability platform, so we have to deal with all of the traces that come with AI agents.

**[03:09](https://www.youtube.com/watch?v=esY99nYXxR4&t=189s)** And so when we have one trace, we are getting, you know, the input from the user, there's prompts, there's all of this metadata. Then the user is interacting with Alyx, and so it becomes really large, and that's just when we're talking about one trace.

**[03:19](https://www.youtube.com/watch?v=esY99nYXxR4&t=199s)** But what happens when they wanna see patterns across all of their traces? Well, this just continues to multiply and multiply and multiply. Um, so being strategic about context was a non-negotiable for us.

**[03:29](https://www.youtube.com/watch?v=esY99nYXxR4&t=209s)** We really had to figure out, okay, what was most important for Alyx to see, and how do we handle when it needs to kind of see everything? Um, and so this is the problem that we really aim to solve.

**[03:39](https://www.youtube.com/watch?v=esY99nYXxR4&t=219s)** And so I, as a product person, like to say that context management is, is a product and a UX problem, not just an engineering one. It's certainly one that the engineers are going to try to solve.

**[03:47](https://www.youtube.com/watch?v=esY99nYXxR4&t=227s)** There's gonna be a lot of different strategies that people try, but ultimately it comes back to the product and the UX because, uh, if an agent doesn't have the right data, it doesn't have the right context, it's going to give bad answers, and if you give bad answers, nobody's gonna wanna use your product, right?

**[04:00](https://www.youtube.com/watch?v=esY99nYXxR4&t=240s)** Um, and so that's why it really becomes a, a product problem and not just an engineering one.

**[04:06](https://www.youtube.com/watch?v=esY99nYXxR4&t=246s)** And this is the vicious loop that we got stuck in. So when we were building Alyx, basically what we decided to do is like if we can build an agent that makes our lives easier in building our application, we'll know we'll have something that our users really want to use.

**[04:17](https://www.youtube.com/watch?v=esY99nYXxR4&t=257s)** And so we built Alyx using Alyx, and this is the vicious loop that we kept getting stuck in, where Alyx would run on our tran-- our trace and span data.

**[04:25](https://www.youtube.com/watch?v=esY99nYXxR4&t=265s)** The spans would grow. There would be too much data. We'd hit a context limit. Alyx would fail. Then the span has that data, so it would try again. We'd add more data to it.

**[04:32](https://www.youtube.com/watch?v=esY99nYXxR4&t=272s)** It would run, and then it would fail. So we kept getting stuck in this loop where our context was growing and growing. We couldn't get Alyx to actually perform on it, and so we knew that we needed to come up with some kind of strategy.

**[04:43](https://www.youtube.com/watch?v=esY99nYXxR4&t=283s)** So the system analyzing the data was constrained by the data, and that was a major problem for us. Alyx was never going to be able to succeed unless it could understand and take in all of this data.

**[04:52](https://www.youtube.com/watch?v=esY99nYXxR4&t=292s)** So how did we solve that? Well, it's kind of a three-part thing, three things that we really learned here to escape this loop. So how to actually control context.

**[05:01](https://www.youtube.com/watch?v=esY99nYXxR4&t=301s)** Uh, separating the context from memory, I think there's something that's really important about building them together, but they are kind of separate. And then moving heavy work out of one agent into another.

**[05:09](https://www.youtube.com/watch?v=esY99nYXxR4&t=309s)** That was another lesson we learned. So I'm gonna walk through each of these and, and tell you a little bit about how we approached them.

**[05:16](https://www.youtube.com/watch?v=esY99nYXxR4&t=316s)** So I think the, the very first thing that came to mind was some very na-naive truncation, where it's like, okay, we have this long, long context blob. Uh, can we just take the beginning of it?

**[05:25](https://www.youtube.com/watch?v=esY99nYXxR4&t=325s)** Is just the beginning important? Is that enough information to give Alyx for it to actually perform the analysis that's needed? So we started off just taking the first hundred characters, and then we just dropped the rest.

**[05:34](https://www.youtube.com/watch?v=esY99nYXxR4&t=334s)** Pretty, pretty naive. Um, and it worked until it didn't. [laughs] So, um, in the beginning, it seemed like for really simple things that this would work out, but the agent ultimately just forgot everything.

**[05:45](https://www.youtube.com/watch?v=esY99nYXxR4&t=345s)** Uh, follow-ups looked like new conversations. If I st- asked one question, Alyx would respond, and then I said, you know, ask a follow-up like, you know, "What are the most common inputs?"

**[05:54](https://www.youtube.com/watch?v=esY99nYXxR4&t=354s)** "Okay, these are the most common inputs." "Okay, can you tell me a little bit more about input B?" It didn't understand what I was talking about. So we learned pretty quickly that this was not going to be successful, so we needed to start considering some other options.

**[06:07](https://www.youtube.com/watch?v=esY99nYXxR4&t=367s)** Um, so the, the The, the main takeaway from this was that over-truncation had broke the reasoning. It couldn't remember.

**[06:14](https://www.youtube.com/watch?v=esY99nYXxR4&t=374s)** We then thought, okay, well, summarization, we have all these LLMs, they're pretty good at summarizing. Can we just summarize all the context into a shorter, um, amount of tokens so that we can send that to the LLM and have, um, a better result?

**[06:26](https://www.youtube.com/watch?v=esY99nYXxR4&t=386s)** And that really sounded like the obvious solution, but it was too inconsistent, where there was no control over what was important. You know, we're just leaving it to the LLM to look at the data, decide what to do with it, um, and that was pretty unreliable.

**[06:37](https://www.youtube.com/watch?v=esY99nYXxR4&t=397s)** So we learned pretty quickly that summarization was not gonna work either. This was the second thing we, we tried. Um, and so next solution was the smart truncation and memory.

**[06:46](https://www.youtube.com/watch?v=esY99nYXxR4&t=406s)** This is what we actually use in Alyx today. Um, it is kind of this combination of truncation with a little bit, I guess, of, of compression here and storing in memory.

**[06:56](https://www.youtube.com/watch?v=esY99nYXxR4&t=416s)** Um, so we take the beginning, still a hundred characters. We also take a hundred off of the tail, um, and then we, we take out the middle, and we basically store that.

**[07:03](https://www.youtube.com/watch?v=esY99nYXxR4&t=423s)** So the agent still has access to this. So if there's any duplicate messages, um, tool calls can be really, really long in Alyx. It's making a lot, a lot of tool calls.

**[07:12](https://www.youtube.com/watch?v=esY99nYXxR4&t=432s)** Um, and so we're keeping the latest result. We don't reset the system prompt, and we truncate the middle, uh, keep the head and the tail, and then at any point, if Alyx feels like there's a tool call that was important or a message from the, the previous conversation that's important, it can always go back and grab that

**[07:25](https://www.youtube.com/watch?v=esY99nYXxR4&t=445s)** context. And so it gives Alyx a little bit more control, uh, over what context is actually important. Um, and we found this to be really, really successful. Um, we haven't had to, to touch this in, in a few months.

**[07:36](https://www.youtube.com/watch?v=esY99nYXxR4&t=456s)** We are getting to the point, I'll talk about a little bit later, that we are revisiting our strategy. Uh, but we've, we've found that this combination of truncation and memory has been really, really, uh, successful.

**[07:47](https://www.youtube.com/watch?v=esY99nYXxR4&t=467s)** So context decides what the model sees, memory decides what survives, and so this is kind of the system we've built with the, um, smart truncation there. Um, and again, this is working quite well for us.

**[07:57](https://www.youtube.com/watch?v=esY99nYXxR4&t=477s)** But we had another problem as we were kind of deciding how to, to handle context management, which is long sessions, and I think that this is something that a lot of people run into, which is users don't usually restart their chats.

**[08:09](https://www.youtube.com/watch?v=esY99nYXxR4&t=489s)** Um, uh, you know, I, I think there are different approaches to this. Some people I know, like if you're using Claude or Cursor, you know, you put everything in one chat.

**[08:15](https://www.youtube.com/watch?v=esY99nYXxR4&t=495s)** Some people like to have other ones. But we've really learned with Alyx, everybody kinda wants to stay in one chat as they're traveling t- pages to pages. So our conversations grow, and our failures appear late.

**[08:25](https://www.youtube.com/watch?v=esY99nYXxR4&t=505s)** So, uh, when we first did this munch-- smart truncation, it seemed like it was working, um, but then as we saw these longer and longer conversations, there were failures happening, and we didn't know about them till late, until like a user reported it or I was looking at the data and I realized that Alyx kind of started

**[08:39](https://www.youtube.com/watch?v=esY99nYXxR4&t=519s)** to forget things way late into the conversation. And so the solution that we came up here is long session evals, and I wanted to include this because, you know, it's maybe not rel- um, related exactly to how you handle context management, but it's a really helpful signal in understanding how your context management is doing, uh, because I

**[08:55](https://www.youtube.com/watch?v=esY99nYXxR4&t=535s)** think long sessions are something that naturally happen with these applications. Um, and so what we end up doing is we load ten turns, and then we test the 11th to understand how the context is doing.

**[09:04](https://www.youtube.com/watch?v=esY99nYXxR4&t=544s)** And so these bugs really become testable. I don't have to wait till I find it or a user reports it. So, uh, wanted to share a little bit, um, about that.

**[09:12](https://www.youtube.com/watch?v=esY99nYXxR4&t=552s)** And even still, with the testability and, um, the, uh, truncation here, um, there is still, you know, too much data sometimes for, for one agent. So, uh, one big realization that we also had is that not all context belongs in the same agent.

**[09:28](https://www.youtube.com/watch?v=esY99nYXxR4&t=568s)** Um, so I'm gonna give an example here, our search task. So this is where Alyx is trying to search over data in Arize. Um, this happens within like our main chase or even when we're just looking at, you know, one trace stack.

**[09:38](https://www.youtube.com/watch?v=esY99nYXxR4&t=578s)** You know, there can be hundreds of spans within it, and Alyx needs to figure out what data it should look at. So there's multiple queries happening, tons of data, lots of intermediate reasoning happening step to step.

**[09:48](https://www.youtube.com/watch?v=esY99nYXxR4&t=588s)** And we really came to the conclusion that not all this needs to live in the main conversation. So at once, we had one kind of main agent, uh, for our trace's, uh, skills, and we decided that that was not really necessary.

**[10:00](https://www.youtube.com/watch?v=esY99nYXxR4&t=600s)** So the solution that we had was sub-agents, and I think this is also something really important when we were talking about context and how we manage across, uh, these agents that need to have a lot of data, uh, which is offload the heavy task.

**[10:11](https://www.youtube.com/watch?v=esY99nYXxR4&t=611s)** The main conversation can stay small. Um, so before we had the main conversation, we had chat history, heavy data search all in one context. This was all handled in one agent.

**[10:19](https://www.youtube.com/watch?v=esY99nYXxR4&t=619s)** And then after, basically what we have is these-- this main agent plus a sub-agent. So we have the main conversation with the chat and light context only. We keep it pretty light.

**[10:27](https://www.youtube.com/watch?v=esY99nYXxR4&t=627s)** What it can do is it can delegate to the sub-agents, um, and that's where the heavy data st-stays. So we can keep all the heavy data context in our sub-agent, and then once it gets a result, we can kinda pass that over to the main cha-- uh, main agent again, and then the user can kind of share,

**[10:42](https://www.youtube.com/watch?v=esY99nYXxR4&t=642s)** um, or keep the conversation going. And of course, it can always retrieve from the memory store as well if it ever feels like it needs more context there. So I think this is something that was a game changer.

**[10:51](https://www.youtube.com/watch?v=esY99nYXxR4&t=651s)** We've, uh, rolled out a lot of sub-agents now that we kinda figured out this is the right way to h-handle all the really, you know, data-intensive operations.

**[11:01](https://www.youtube.com/watch?v=esY99nYXxR4&t=661s)** So that's a lot of what we figured out in terms of context management. It's working really well. I, I think I was surprised by-- the most by the fact that summarization didn't work.

**[11:08](https://www.youtube.com/watch?v=esY99nYXxR4&t=668s)** I think that was, again, like the obvious choice for us. But, uh, the combination of truncation along with being able to store it in memory, uh, is something that we found to be really successful.

**[11:18](https://www.youtube.com/watch?v=esY99nYXxR4&t=678s)** So what are we still figuring out? 'Cause there's quite a lot. Uh, huge context can still break things. I think it's still a problem for us. Very large prompts or inputs still hit provider limits.

**[11:26](https://www.youtube.com/watch?v=esY99nYXxR4&t=686s)** So because we're operating-- we have an agent operating on agent data, you can imagine all the system prompts, the user message, the conversation history, that is all what our customers are trying to use Alyx to understand.

**[11:36](https://www.youtube.com/watch?v=esY99nYXxR4&t=696s)** And so as their context is growing, we have a bigger context issue because we have to figure out how, um, to, to handle that. And the, the pattern we keep returning to is sub-agents, how we just keep breaking things up and having context handled by different parts.

**[11:50](https://www.youtube.com/watch?v=esY99nYXxR4&t=710s)** Um, and that is something that we are still, um, kind of learning about and, and seeing if there's anything that we need to do to evolve that strategy even more.

**[12:00](https://www.youtube.com/watch?v=esY99nYXxR4&t=720s)** Long memory is still hard. This is something actually that my engineers are working on right now. So long sessions are tricky. We are seeing conversations grow more and more.

**[12:07](https://www.youtube.com/watch?v=esY99nYXxR4&t=727s)** I think when we started, I was seeing like less than ten turns per conversation with Alyx, and now I'm seeing folks really go, you know, push the limits up to like twenty plus.

**[12:16](https://www.youtube.com/watch?v=esY99nYXxR4&t=736s)** Uh, what's really happening there is they're traveling across our application using Alyx, and so as they're trying to do these longer workflows, they're obviously asking more questions, and they're finding Alyx to be helpful.

**[12:25](https://www.youtube.com/watch?v=esY99nYXxR4&t=745s)** But that's a, a problem for us because we need to figure out how, um, to handle this. So I think what we're really focused on right now is like real long-term memory.

**[12:32](https://www.youtube.com/watch?v=esY99nYXxR4&t=752s)** It's not something that Alyx has. The memory is really just that c- um, kind of context with the memory store, uh, that Alyx can leverage, so we don't really have long-term memory.

**[12:41](https://www.youtube.com/watch?v=esY99nYXxR4&t=761s)** Um, I also think it's important because people want to reference issues that they've previously discussed with Alyx, and so if they're-- they do decide to start a new chat, Alyx really doesn't have context for that.

**[12:50](https://www.youtube.com/watch?v=esY99nYXxR4&t=770s)** So, uh, we're in the process of adding long-term memory, and I think that's something that'll be a real game changer for us.

**[12:57](https://www.youtube.com/watch?v=esY99nYXxR4&t=777s)** Context selection is also still a heuristic for us. Deciding what context stays in, um, is just that basic, like I said, like first hundred, last hundred. Um, but we do keep like asking ourselves, "Do we keep the right things?"

**[13:10](https://www.youtube.com/watch?v=esY99nYXxR4&t=790s)** Uh, we don't really have a principled context budget or clear metrics for context quality yet. We use our evals a lot of the time to measure whether our context was right or not.

**[13:18](https://www.youtube.com/watch?v=esY99nYXxR4&t=798s)** Um, but I think there's something a little bit more sophisticated that we're researching to figure out if this is the right heuristic. Um, something that was a little bit surprising to us is, you know, I don't know how many people read here, but the, the [chuckles] the Claude Code code was kind of released for all of us to

**[13:30](https://www.youtube.com/watch?v=esY99nYXxR4&t=810s)** read a little bit about. We were surprised that they're using kind of a similar truncation and compression strategy as we are. Uh, and we were kind of hoping to get a little bit of a, a secret from, [chuckles] from them, but I guess we'll all just have to keep, you know, doing our own research there.

**[13:42](https://www.youtube.com/watch?v=esY99nYXxR4&t=822s)** Um, and just some takeaways 'cause I want to leave some time for questions. Um, context management is iterative. Uh, we are still learning. I think everybody should continue to learn and lean in and try to optimize their context management.

**[13:56](https://www.youtube.com/watch?v=esY99nYXxR4&t=836s)** Um, the few things that I think are really c-clear is that context engineering really does matter, memory matters, and evaluation matters. If you're gonna take anything away from me or us at Arize, it's those three things, and that's, um, from our experience as well as our experience with all of our user base.

**[14:12](https://www.youtube.com/watch?v=esY99nYXxR4&t=852s)** And finally, uh, agents don't fail because of prompts, they fail b- uh, because of context. I think that's something that, uh, we've learned firsthand and that we're seeing more and more.

**[14:20](https://www.youtube.com/watch?v=esY99nYXxR4&t=860s)** In the early days, prompts were everything. Everybody was focused on prompt engineering. But ourselves and all of our users are really focused now on context engineering, um, and there's a lot of strategies, uh, that can go into that.

**[14:33](https://www.youtube.com/watch?v=esY99nYXxR4&t=873s)** If you wanna try out Arize, just wanna give a QR code to try it out. You can try out Alyx, um, our agent. Um, we're downstairs at the booth if you'd like to see a, a demo, especially of Alyx.

**[14:42](https://www.youtube.com/watch?v=esY99nYXxR4&t=882s)** I'd be happy to give it. But I wanted to just leave some time to honestly be able to have, you know, some Q&A and answer some questions. [audience applauding]

**[14:58](https://www.youtube.com/watch?v=esY99nYXxR4&t=898s)** Yeah, question.

**[14:59](https://www.youtube.com/watch?v=esY99nYXxR4&t=899s)** Uh, what were the big things that, uh, caused, uh, that came out-- Hi. Thank you. It was a great talk. Um, one of the things that came out with the Claude Code leak was how much effort they've put into not invalidating the cache with their context management.

**[15:14](https://www.youtube.com/watch?v=esY99nYXxR4&t=914s)** Are, are you doing work on that as well, or how are you thinking about that?

**[15:18](https://www.youtube.com/watch?v=esY99nYXxR4&t=918s)** Yeah. I think right now we're really trying to focus on the long-term memory stuff. We haven't gone too much into the cache. Basically, we have it saved off in a database with IDs.

**[15:26](https://www.youtube.com/watch?v=esY99nYXxR4&t=926s)** And so what Alyx can do is it has a tool where it has all the i-IDs and like where in the conversation it needs to access. So was it early on?

**[15:33](https://www.youtube.com/watch?v=esY99nYXxR4&t=933s)** How many messages? And it gets a little bit of a preview. Um, so that's how we've done it right now. I absolutely think we're going to have to get a little bit more sophisticated and invest in that.

**[15:40](https://www.youtube.com/watch?v=esY99nYXxR4&t=940s)** Uh, but right now it's working, so we're kind of focused more on the long-term memory 'cause I feel like that's where I'm getting the most complaints.

**[15:47](https://www.youtube.com/watch?v=esY99nYXxR4&t=947s)** Yeah. Any other questions? All right. Well, come find me downstairs if you have any questions. Thanks so much for the, the time. [audience applauding] [upbeat music]
