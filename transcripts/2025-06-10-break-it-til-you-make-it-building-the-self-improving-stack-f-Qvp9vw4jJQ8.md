---
title: "Break It 'Til You Make It: Building the Self-Improving Stack for AI Agents - Aparna Dhinakaran"
video_id: "Qvp9vw4jJQ8"
url: "https://www.youtube.com/watch?v=Qvp9vw4jJQ8"
upload_date: "2025-06-10"
date_precision: "exact"
duration: "14:25"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2682
---

# Break It 'Til You Make It: Building the Self-Improving Stack for AI Agents - Aparna Dhinakaran

[Watch on YouTube](https://www.youtube.com/watch?v=Qvp9vw4jJQ8) · uploaded 2025-06-10 · 14:25 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Qvp9vw4jJQ8-break-it-til-you-make-it-building))

## Transcript

**[00:02](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=2s)** Hey everyone, my name's Aparna. I'm one of the founders of Arize, and today we're gonna talk about agent evaluation. At Arize, we build development tools to help teams build agents and take them all the way to production.

**[00:14](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=14s)** We focus on everything from evaluation to observability, monitoring, and in tracing your application so you can see every single step that your application took. Uh, let me tell you a little bit about why we got into this, and then I'll jump into, uh, some concrete tips about how we think about evaluating agents.

**[00:34](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=34s)** First, building agents is incredibly hard. There is a lot of iteration that goes on at the prompt level, at the model level, at iterating on the different tool call definitions.

**[00:44](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=44s)** And for a lot of teams, this is what their experience looks like. They're in an Excel sheet, they're swapping out different prompts. They're trying to figure out, did one prompt give them a better output than another prompt?

**[01:00](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=60s)** Often a lot of this is just based off of how it felt on a couple different examples, and then they go live into production with that prompt. Part of this is that it's, it's pretty difficult to actually systematically track where is this new prompt doing better than your previous prompts?

**[01:18](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=78s)** Where is this model doing better? Um, and it's hard to actually include other people, especially if you have your product managers or your SMEs actually a part of this iterative evaluation-driven process to how you actually want to think about improving your application.

**[01:35](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=95s)** Um, and so it's hard to consistently figure out what makes your agent better, and it doesn't get easier once you actually deploy into production. It's pretty hard to understand, well, where's the bottlenecks in my application?

**[01:48](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=108s)** Is there a specific sub-agent or tool call that is kinda, kind of consistently creating, you know, poor responses? How do I wanna actually identify those bottlenecks? And then what do I actually need to do to go fix it? [clears throat]

**[02:04](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=124s)** And so today I'm gonna be diving into a little bit of the different components of how I think about agent evaluations. We're gonna talk about some of the most common components, which is evaluating at the tool call level, um, taking that one step further, going all the way to the trajectory and looking at did it actually, um,

**[02:22](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=142s)** maybe across an entire trace or, or, you know, did it actually call, for example, all the tool calls in the right order? We're gonna then not only look across a single trace, but then across, um, multi-turn conversations because these, the- these interactions are no longer just kind of a single-turn experience.

**[02:39](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=159s)** They're often multi-turn, keeping track of what happened in the previous, um, interaction and keeping that in mind as context for the next, um, eh, next turn of the conversation.

**[02:49](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=169s)** Uh, so we're gonna talk a little bit about that. And then I'm gonna jump into kind of a, a, you know, approach that we've been really excited about, which is how do we get these agents to self-improve?

**[02:58](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=178s)** And that starts with not just thinking about the agent improving, but also your evals consistently improving. So with that, let's jump in. I'm gonna do a little bit of slides, and then I'm gonna h- jump into actually a, a real example so you guys can actually see it in, in practice.

**[03:13](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=193s)** So first we're gonna talk a little bit about tool calling evals. Um, anyone who's building agents is probably writing a lot of different tools, um, and making sure that your agent has access to call all these different tools, uh, depending on the action it needs to take.

**[03:27](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=207s)** And pretty consistently, it's your, your agent needs to probably make the decision of what's the right tool call to call in this specific scenario? I have, you know, potentially context from a previous part of a conversation or previous actions it's taken, and what do I actually need to call in order to kinda next continue whatever's happening in

**[03:47](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=227s)** that, in that interaction? Um, so not only do you have to pick the right tool call, but you also have to figure out from that conversation or, or context, what's the right arguments to pass into that tool call?

**[03:59](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=239s)** Um, and so it's pretty important to actually evaluate, did it call the right tool, um, and did it pass the right arguments into that tool call itself? And I'm gonna go into a little bit of depth of this and show you how we think about evals, uh, actually from, from a product perspective.

**[04:15](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=255s)** Um, this is the Arize product. You can see here I'm actually, uh, tracing and looking at the traces of our own actually copilot here. So this is our own copilot and our own, um, agent that actually...

**[04:27](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=267s)** think about it almost like an insights, um, uh, a tool where teams can come in and ask all sorts of different questions about whether their application is doing well or not doing well, and use this to actually troubleshoot their, their application and, and suggest improvements.

**[04:43](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=283s)** And, you know, like any great product, we actually dogfood our own tooling, and so these are actually the traces of different questions that users have asked us. Um, and we actually evaluate, uh, these interactions so we can understand where our copilot's doing really well and where it's actually not doing well.

**[05:00](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=300s)** Um, one thing that we, we actually like to look a lot at is not just kind of the individual traces, but actually starting at a little bit more of a higher level view where we can look across all the different paths that, you know, all the different, you know, trajectories that our agent actually, um, can, can go

**[05:20](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=320s)** down. So in our case, this is actually the architecture of our agent. You can see here we, we follow a little bit of an orchestration worker-type pattern where there's, at the very high level, a, a planner that decides, based off of the information, um, what to go down, and there's all sorts of different tools that it can

**[05:38](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=338s)** then call. And sometimes, depending on the output of those tools, it might need to call even another, um, router or orchestrator to figure out, um, you know, what next tool call to actually call.

**[05:49](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=349s)** And so there's kind of multiple levels to this to actually make sure that ultimately we respond to the user in kind of a, a, a good, a good way.

**[05:58](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=358s)** Um, with this specific agent of ours, um- You can see here that, you know, for me, what I really think of a lot about is, well, at the planner level, the, the very beginning, uh, is, y- you know, all-- across all the different paths that this agent could go, where is it kinda doing really well, and are

**[06:17](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=377s)** there any bottlenecks in performance? And as I can look through some of this, it's, you know, there's evals around questions that, that are just related to, [clears throat] you know, generic questions that the user's asking.

**[06:28](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=388s)** Um, it looks like we're actually not doing so well on search. I can see here we're, we're almost pretty consistently doing, you know, it's about half and half of times we're getting it correct as we're getting it incorrect, which is not that great.

**[06:40](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=400s)** So this is probably an area that I would dive into and look at kind of the bottlenecks, uh, of, you know, where we're not doing so well when the user's asking search questions.

**[06:50](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=410s)** Um, and it looks like there's other questions that we're actually doing, doing pretty good on. So this type of high-level view first is just giving me a view of all the different paths that my agent can go down and really kind of pinpointing to me what I should go focus on specifically.

**[07:05](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=425s)** So now when I go look inside of my traces, I can actually, uh, start with something like the

**[07:11](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=431s)** Q&A correctness and look at something like, well, I, I should probably care about, um, [clears throat] in this case it was specifically the search Q&A correctness. So what I should probably go look at is for search Q&A correctness, when it's incorrect, let me go take a look at some of the examples of that and try to understand where...

**[07:32](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=452s)** what I'm doing wrong here. And so in this case, when I'm looking at these, I can actually now drill and go into specific, um, traces. And at this level, I have evals across the entire trace.

**[07:45](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=465s)** I have evals on the individual tool calls. Um, and at the tool call level, I also have, um, you know, not only did it call the right tool call, it says the function call is correct, but I also have evals on did it actually pass all the right arguments.

**[08:02](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=482s)** In this case, it looks like that's where it's going wrong. It says, "Therefore, the arguments do not align with the required parameters, leading to the conclusion that the arguments are incorrect."

**[08:10](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=490s)** So I probably have an issue here where even though I'm calling, it looks like the right tool call, um, out of all the different ones that I have, it looks like maybe I'm not passing in the right arguments inside of my tool call based on the context of the conversation.

**[08:24](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=504s)** So that's something that I should go fix. Um, so this is kind of the first big one that, that we think a lot about. Um, the next one that's pretty interesting is also, you know, for a lot of these, it's not just a single tool call that's made, it's m- many actually.

**[08:40](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=520s)** And you can kind of see that when, when I was showing you the way that our architecture is built. There's actually a lot of different... Even within the Q&A correctness, uh, when we go down the search correctness path, there's actually a lot of different sub-tools that are even called here.

**[08:54](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=534s)** So it's pretty important to not only get, uh, y- you know, if it's individually calling a single tool correctly, but also is it getting the order of the tools that it's supposed to call correctly.

**[09:04](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=544s)** And that's really what, as, as we think about trajectory eval starts to, uh, starts to... it starts to become about is really is it calling tool calls in the right order?

**[09:15](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=555s)** Um, if across a series of steps as needed for an agent to complete a task, is it consistently calling and, and executing them in the same set of steps or...

**[09:28](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=568s)** and, and eventually converge on, you know, X number of steps to complete the section, or does it sometimes veer off and call it in a different order and therefore require me to, A, have to spend a lot of tokens in order to do the same ask, um, and then, B, is it kind of messing up and providing

**[09:46](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=586s)** wrong kind of outputs because of that? And so we recommend teams to actually drill in and look at, you know, across not just an individual kind of a tool call, but actually looking across, um, an entire trace and looking at the order of the tool calls to see if that's actually done well, and then evaluating kind of

**[10:05](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=605s)** is overall, in this case, I have it incorrect. And so in this case, is it actually consistently getting the tool calling order correctness, uh, uh, correct? Um, the next step here is, well, you can look across a single individual trace or interaction, but a lot of these interactions we're seeing with agents actually ends up being multi-turn.

**[10:25](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=625s)** So in this case, I have like a three back and forths between a human and an agent, and there's a lot of interesting questions you can actually ask at this stage.

**[10:33](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=633s)** You can ask questions like, is the agent consistent in tone? Um, is the agent maybe asking the same question and again and again, um, in which case it's not really learning anything from the previous interactions that it's had with the human?

**[10:48](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=648s)** Um, and, and part of that is really does it keep track of context from the previous kind of N minus one turns in order to be able to answer the Nth, uh, turn of that conversation really well?

**[10:59](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=659s)** And so these are all the types of questions to think about when you have something that, that is multi-turn. And I'll actually show you an example from another project here where I do have kind of some of that multi-turn interaction.

**[11:13](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=673s)** Um, this is maybe one where I have kind of this back and forth with, with an agent. And what I care about here across this entire conversation is, did I actually correctly answer all the questions?

**[11:26](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=686s)** Did I actually make sure I kept context so that I wasn't kind of missing context that was made earlier in the conversation? And so deeply recommend folks to actually think about session evaluations as part of their evaluating of agents.

**[11:40](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=700s)** Um, and then lastly, I'll kind of go through this, and, um, I think this will be kind of a good spot for us to, um, deep dive into, which is

**[11:50](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=710s)** we spend a lot of time, even just now on the tool calling trajectory session, a lot talking about how to think about evaluating the agent or the application prompt.

**[12:01](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=721s)** And this is really important. I mean, I... we could spend a whole deep dive on this itself, but- It's really important to evaluate it correctly, identify where does it go wrong, so that you can annotate or, you know, refine those outputs and use those to actually improve your existing prompt.

**[12:20](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=740s)** And I think a lot of teams actually totally get this and are doing this all the time to improve the agent prompt. Um, but what's really important is that the evals that you're actually using, just kind of the crux of how you identify those failure cases, end up becoming crucial to calling out what you need to improve.

**[12:40](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=760s)** And you don't want those evals to remain static, the prompts for those evals if you're using LLM-as-a-judge. And so there really is kind of another loop going on here, which is about improving the evals and the eval prompts.

**[12:54](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=774s)** And part of this is you're collecting, um, consistently checking the, the eval outcomes as well to make sure it's not just the application that got it wrong, but it could have been the eval that, you know, miscorrectly labeled it as wrong.

**[13:10](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=790s)** Um, and start to identify where the eval itself might need some improvements. And similar to the process you did for the agent application, do a workflow where you're iterating on the eval prompts, um, you know, building up a golden dataset, consistently refining it.

**[13:28](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=808s)** And there really are kind of two iterative loops kind of going on at the same time, one for the agent evaluations, one for, um, your, your agent application prompts, and then one for your eval prompts.

**[13:40](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=820s)** And as you think about this, both of them kind of go hand-in-hand to actually create a really good product experience, um, for teams. Um, there's a lot more in here that, you know, I, I think we, we can dive into, but, um, hopefully this gives you a little bit of a primer about how to think about agent

**[13:58](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=838s)** evaluations. And, uh, check out Arize Phoenix. It's a completely open source, um, product that you can use to learn a lot about what we just went through and test it out in your own applications.

**[14:10](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=850s)** Um, you can check out Arize X if you wanna, um, think about how to run a lot of these evaluations on your own data. Um, so feel free to check it out, and hopefully you guys got something out of this.

**[14:23](https://www.youtube.com/watch?v=Qvp9vw4jJQ8&t=863s)** Thanks everyone for the time.
