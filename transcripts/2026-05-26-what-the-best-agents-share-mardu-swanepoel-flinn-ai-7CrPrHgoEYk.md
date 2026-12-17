---
title: "What the Best Agents Share — Mardu Swanepoel, Flinn AI"
video_id: "7CrPrHgoEYk"
url: "https://www.youtube.com/watch?v=7CrPrHgoEYk"
upload_date: "2026-05-26"
date_precision: "exact"
duration: "10:21"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1837
---

# What the Best Agents Share — Mardu Swanepoel, Flinn AI

[Watch on YouTube](https://www.youtube.com/watch?v=7CrPrHgoEYk) · uploaded 2026-05-26 · 10:21 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/7CrPrHgoEYk-what-best-agents-share))

## Transcript

**[00:00](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=0s)** [upbeat music] All right.

**[00:15](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=15s)** Um, so before I jump into sharing with you what I believe the best agents share, um, I actually wanna share a quote with you. And this is a quote that I actually keep quite close to me when I personally develop, um, agents.

**[00:32](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=32s)** It's a quote that maybe a lot of you might be familiar with, although I do wanna dive into a little bit of what Pablo Picasso meant when he said, "Steal," um, in this quote.

**[00:43](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=43s)** He didn't necessarily mean stealing in the sense of taking something physically that is not your own and presenting it as your own. Um, but instead, he referred to going and looking at something, studying it deeply, really understanding it and making it your own, and then using that to come up with something better and something unique that you

**[01:03](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=63s)** wouldn't have been able to come up with had you not done this process. And that is really what I wanna do today in this talk. I wanna have a look at four of what I believe potentially to be some of the best agents that we have access to at the moment, um, go and study them deeply, understand

**[01:19](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=79s)** what they do, and see what we can learn from them in order to ourselves actually build agents in a much better way.

**[01:27](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=87s)** I'm gonna have a look at four specific patterns that these agents use. Uh, for each of these, I'm briefly gonna touch on what exactly this pattern entails, importantly, what is the value that it adds to you using them, and then thirdly, show you quickly how does that actually look in real life in these agents.

**[01:46](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=106s)** The first one is what I call focus modes, and focus modes is really where we put the agent in a specific mode where we constrain the action and the input space.

**[01:56](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=116s)** So we go into a planning mode or a research mode. Um, what do we get from this? Well, first of all, the biggest benefit is for us as engineers, we get the ability to improve the agent's output quality on this smaller constrained action space.

**[02:13](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=133s)** Um, we really can potentially go and say, "Let's drop a bunch of tools. Let's really refine our system prompt. Let's optimize our evals to do really well on this small space first before we just do anything."

**[02:26](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=146s)** Secondly, what is also really valuable actually is from a user perspective. Um, one thing in these kind of do anything, ask me anything agent, um, UIs is the fact that the user doesn't necessarily know what to do to get the best result out of the agent, and they also have very big expectations.

**[02:44](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=164s)** So by going into a specific mode, we actually say, "Let's align a little bit the user's expectations and also tailor their inputs and behavior, um, specific to this mode."

**[02:55](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=175s)** Cursor does this really well. So on the right-hand side, you can see the Cursor chat interface, and you can very easily switch between different modes by simply selecting a dropdown.

**[03:04](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=184s)** Um, and each of these modes then has specific behaviors and expectations that it sets for the user. Um, it then does very specific things. So in the middle, we see planning mode.

**[03:15](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=195s)** It actually doesn't write any code. It just comes up with a plan, and it asks you questions, and you should be fine with it because that's what you signed up for.

**[03:22](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=202s)** In debug mode, it has a very specific, like, hypothesis-driven approach towards, okay, what are the potential issues with your... with your code? Uh, let's spin up a dedicated debug server and push logs there and actually figure it out.

**[03:34](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=214s)** Um, so in my opinion, a really, really powerful way in which Cursor is using modes to actually do certain things really, really well.

**[03:42](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=222s)** The second pattern is transparent execution. And what we're trying to do in this instance is really trying to make what the agent is doing and using and thinking extremely clear to the users.

**[03:55](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=235s)** And the crux of what we're trying to achieve here is to shift from, uh, delegation to collaboration, to really making the user part of the process, um, and not just letting the agent come up with an end result.

**[04:09](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=249s)** The benefits we're getting here is, first of all, trust in the output. If I give you a task and you come back with just simply the results, I will have less of trust in the results than if you were to actually share with me your process, share the thoughts you had.

**[04:25](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=265s)** What did you read? What did you assume? What were the things you actually are uncertain about? Um, so we really use this process of transparency to build trust in the eventual outcome that the agent comes up with.

**[04:36](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=276s)** Um, additionally, it also enables the user to intervene at an earlier point in time if it sees the agent is really doing the wrong thing and thereby reducing waste.

**[04:45](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=285s)** If at step two of the agent, we saw the agent has just read from, I don't know, Notion, uh, docs A and B, and I shouldn't have-- I wouldn't have done that, then we can very easily say, "Hey, I think let's stop and take a different approach."

**[05:00](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=300s)** This is something that Claude Cowork for me does quite well. Um, top right, it has, like, a progress list or a to-do list of things that it has done and will be doing, so it makes it clear what's the step that it's about to take.

**[05:12](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=312s)** It gives you a good idea of the context that it's using, the skills that it's drawing from. Um, in terms of cool-- tool calls, it's actually showing you all of the tool calls that it's making and also the inputs and the outputs of those tool calls.

**[05:24](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=324s)** Um, and this really makes it quite clear to the user what is actually going on from an execution perspective of the agent.

**[05:31](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=331s)** Manus does something very similar. Uh, you also have your task progress where you can see the tasks completed and to be done, and it also ve-- gives you a very good idea of what it actually looked at and what it made of those things.

**[05:44](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=344s)** The third pattern is personalization. Um, and this is really where we try and give the agent the

**[05:51](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=351s)** thoughts and systems and knowledge and principles and patterns that we would've used if we were to do the task ourselves. And fundamentally, what we're trying to get to here is to optimize or rather increase the speed of understanding of the agent.

**[06:07](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=367s)** And this is a point that I think quite a few agents doesn't really get right in the sense that they optimize for speed to outcome, but not speed to understanding, in the sense that it's very easy to just generate an output for a user, but if it's not really in line with what the user wants in terms

**[06:23](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=383s)** of how they wanted it, it's gonna be useless. So optimizing for speed to understanding in the sense of really understanding all of the nuances and implicit things from the user, how it would've approached it, is really critical for an agent to do the right thing and not just something.

**[06:40](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=400s)** Um, personalization is for us a way of enabling a quicker speed to understanding for the agent and doing the right thing and not just something.

**[06:49](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=409s)** This is something we get in various flavors and different agents. Um, for me two, which is quite nice, is the one is Harvey. Harvey has this idea of a playbook, and a playbook is for legal firms, um, typically kind of the...

**[07:01](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=421s)** I'm not a legal expert, but as I understand, the methods and principles that they use to, for example, uh, review a certain contract. And you can create these playbooks in Harvey, and the agent would then do it in the same way as what your legal firm would've done it.

**[07:16](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=436s)** Harvey also uses a fairly common concept, which is memory, so it actually creates memories as we go along and as we instruct the agent, and it can then draw from that in subsequent interactions.

**[07:27](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=447s)** Um, Claude, like many others, also has the idea of skills and connectors and, uh, systems that you can connect to in order to, um, im- in- increase this knowledge base and, and improve the personalization of your agent.

**[07:42](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=462s)** And the last one is then reversibility. And reversibility is really the ability for the user to be able to reverse or undo the actions that the agent has done.

**[07:54](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=474s)** Um, and basically, the big thing that we are achieving from this is we're bounding the cost of our mistakes. So if we know what the worst case outcome is, or at least what the downside cost could be for me, it makes the ROI calculation much easier for me to actually say, "Happy if you go and do that,"

**[08:13](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=493s)** versus, "There could be fairly big consequences." This, number one, then results in users being bolder and much more prone to actually taking risks and tackling higher value, um, tasks and use cases for the agent to actually do.

**[08:28](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=508s)** This is done really, really well for me by Cursor as well. Um, Cursor actually enables this reversibility on different levels of granularity. So top left, you can actually roll back or, or choose on a line level what you wanna accept or reject based on what the agent did.

**[08:45](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=525s)** Bottom left, you can accept on a file level. Um, bottom right, you can actually go back into certain points of your conversation state. So you can say, "We've now had this conversation, but actually the last three messages, all of the changes you've done, undo those and jump back."

**[09:02](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=542s)** And then also, it actually gives the ability to really do multiple outputs with the same input in parallel using different models, and thereby the user basically is knowingly saying, "We will undo all but ideally one of our outputs, um, in order to actually reach something that is valuable."

**[09:19](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=559s)** So Cursor makes it really, I would say, easy for you to not have many... like, much downside and experiment with things and try things out knowing that you can worst case just undo and, and carry on.

**[09:31](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=571s)** Um, Harvey also does this quite well, and they actually use... So in this product, it's a Microsoft Word add-in that runs in Microsoft Word, and they actually integrate with the, uh, native Word API in order to have this, um, change, you could say doing of your changes and viewing of your changes in Microsoft Word as a reviewer

**[09:52](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=592s)** or editor would natively using, using Word. All right, um, thanks a lot. That was, I think, quite a lot for a short amount of time. I hope it was useful.

**[10:02](https://www.youtube.com/watch?v=7CrPrHgoEYk&t=602s)** Please reach out if there's more questions. [clapping] [outro music]
