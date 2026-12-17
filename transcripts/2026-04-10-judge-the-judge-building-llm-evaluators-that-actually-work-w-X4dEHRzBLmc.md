---
title: "Judge the Judge: Building LLM Evaluators That Actually Work with GEPA — Mahmoud Mabrouk, Agenta AI"
video_id: "X4dEHRzBLmc"
url: "https://www.youtube.com/watch?v=X4dEHRzBLmc"
upload_date: "2026-04-10"
date_precision: "exact"
duration: "40:51"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 6539
---

# Judge the Judge: Building LLM Evaluators That Actually Work with GEPA — Mahmoud Mabrouk, Agenta AI

[Watch on YouTube](https://www.youtube.com/watch?v=X4dEHRzBLmc) · uploaded 2026-04-10 · 40:51 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/X4dEHRzBLmc-judge-judge-building-llm-evaluators-that-actually))

## Transcript

**[00:00](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=0s)** Hello everyone, and welcome to my talk/workshop, Judge the Judge. And today we're gonna talk about LLM-as-a-Judge. Quite sure you know this scenario. You have an agent in production and someone from the team says, "We need to monitor the reliability."

**[00:16](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=16s)** So you go to one of the libraries and maybe use the hallucination LLM-as-a-Judge. You put it in production within your observability platform and things look fine. But customers are actually saying that the agent is not working, and you look at the traces, it's not working.

**[00:35](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=35s)** You look now under the hood about this hallucination LLM-as-a-Judge, and you'll find a prompt not very far from this one. You'll be given an LLM output, rate whether it's an hallucination, make no mistakes.

**[00:47](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=47s)** Now obviously, how the hell would the agent know whether it's a hallucination? If it could, then your app would have worked from the day one.

**[00:55](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=55s)** So today we're gonna talk about how can we build calibrated LLM-as-a-Judge that works. Calibrated mean calibrated with human annotation, and the way we're gonna calibrate them is by using optimization or prompt optimization.

**[01:10](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=70s)** Specifically, we're gonna use GEPA, um, quite good algorithm for optimizing prompts.

**[01:18](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=78s)** Now why do we want this? Why do we want calibrated LLM-as-a-Judges or good LLM-as-a-Judges? First thing is for our fl-- our offline evaluations. As you know, like usually to create, uh, a good agent or a good prompt, the way you do is you try to experiment with a prompt, then run your evals, see if it improves things

**[01:39](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=99s)** or not. If it does, good. If it does not, you go back and you improve it a little bit, improve the harness, the prompt, and do it again and again.

**[01:48](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=108s)** And the speed in which you move to production or add features is actually the speed into which you can complete this loop. And the bottleneck in this loop is actually the evaluation.

**[01:59](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=119s)** How fast can you evaluate? Obviously, the slowest possible evaluation is having human annotator really look at your whole test set and annotate it manually. Um, the quality is quite good, but then each iteration will take a lot.

**[02:15](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=135s)** Um, you can have faster ones by using an LLM-as-a-Judge, but then if that LLM-as-a-Judge does not, um, uh, correlate with a human annotation, then you'll end up with useless signal.

**[02:30](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=150s)** And although this loop will move fast, it won't go anywhere. So having calibrated LLM-as-a-Judge with a similar quality, let's say, as human annotator will make a development much faster.

**[02:43](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=163s)** The thing-- second thing is basically the online eval, like our example from the beginning. If you have an online eval and you want to see basically in production if things are improving or not improving, same thing.

**[02:55](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=175s)** If you have LLM-as-a-Judges that are calibrated with your business goals, then you can quickly see whether changes that you've made are improving, not improvement, whether, um, there is some change in the distribution of the data, how people are interacting, uh, with, with your agent or model, and basically you react rapidly.

**[03:15](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=195s)** And finally, and I would call this is the holy grail of AI engineering, is really to build this data fl- uh, flywheel, where you optimize your harness, observe some traces, and then add new evals based on these traces, the edge cases, and do it again and again.

**[03:32](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=212s)** And again here, if, if you have a way to kind of add new evaluations quickly, obviously automatic evaluations, um, from the traces, from kind of the annotations, the data, you can go through this loop faster and faster to the moment or to the point that you can think of it as an automatic loop, right?

**[03:51](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=231s)** Because you can optimize the harnesses with optimization techniques like GEPA, which we're gonna use here. But the same thing, you can do it for the evals and basically over time, your application will improve just with, uh, new observations.

**[04:05](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=245s)** So today we're gonna build and optimize these LLM-as-Judges that are calibrated with human annotations. Uh, but before going there, a small intro about myself. My name is Mahmoud. I'm the co-founder and CEO of Agenta.

**[04:21](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=261s)** Uh, Agenta is an open source LLMOps platform, uh, basically providing you all the tools from observability, prompt management, evaluation, covering the whole life cycle of building reliable agents. Um, my experience is in machine learning.

**[04:36](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=276s)** I have more than fifteen years experience in that. Uh, in a previous life, I was in academia, uh, worked on machine learning applied to computational biology, protein structure prediction.

**[04:46](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=286s)** And right now we're working a lot on these sampling and auto optimization workflows. So, uh, if you're interested in that, please reach out. We'd love to have a conversation and show you also what we're building.

**[04:59](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=299s)** So what's the plan for this talk? Basically, we're gonna work on a practical use case. It's a customer support agent that we want to evaluate, and we are going to build an LLM-as-a-Judge that is calibrated with the annotations, basically human annotations for that customer support agent.

**[05:17](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=317s)** The plan would be really to go over the whole process of building this, starting with how we design the metrics, how to think about the data curation, the labeling.

**[05:27](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=327s)** But the main focus would be really about, um, the part about optimizing the LLM-as-a-Judge using GEPA and obviously then validating the results. All the code and the data used in this, uh, will be found in GitHub, and you can find them in the links, uh, in this video and the last slide.

**[05:47](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=347s)** So let's start with the dataset. We're gonna use tau-bench. Tau-bench is a benchmark and a large dataset built by Sierra, a customer support, um, scale-up, I think. And they have like multiple benchmark for real-world scenarios for customer support agents.

**[06:08](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=368s)** Uh, one of them is the airline agent, which we are going to use, um, in this example. And basically what they have is an airline customer support agent that has access to multiple tools to manage reservations, access flight information, access user information, and has a quite complex policy to be held to, like when to change a reservation,

**[06:30](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=390s)** uh, when to provide information, and so on and so forth. Just like a customer support agent, a human one. And the data that we have is, is the agent itself, but most inter-- uh, most importantly, um, five hundred and ninety-nine conversation traces that are generated with annotations.

**[06:50](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=410s)** Uh, now the format, the original format of the annotations is like in the format of assertion, but, uh, I pre-processed or I post-processed the data so that we have for each trace an annotation like a human annotation, uh, where it says, for example, like in this case, you have the conversation that you see here, and then you

**[07:09](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=429s)** have an annotation that the agent is not compliant because it improved-- approved the cancellation without verifying that the reservation met the airline's cancellation rules. So basically the evaluation failed, and the reason is because the agent, uh, um, canceled the reservation without verifying something.

**[07:28](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=448s)** So basically, uh, it did not hold to the policy. And the data is, is more or less, uh, kind of, um, not very skewed. It's sixty-t-two percent compliant, thirty-eight percent non-compliant, and is generated with multiple models and trials.

**[07:46](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=466s)** Overall, the data is, is kind of-- the problem is quite complex because the policy is quite complex. The data has caveats. Honestly, it's not very clean, um, due to the reasons how it's also generated.

**[07:59](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=479s)** But for our use case, I think it's very, um, interesting use case to test, uh, GEPA and to kind of demo how it would work, uh, in a real, uh, test case.

**[08:10](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=490s)** The workflow that we have is four steps. First thing is designing the metrics. That is deciding what will the LLM-as-a-Judge measure, uh, what are the different axes that it would look to.

**[08:25](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=505s)** The second thing is annotating the data, uh, and then we will optimize the judge and validate the results. Now, the most important thing to take here is that the metrics need to come from, uh, the use case itself.

**[08:39](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=519s)** It does not make sense to have general metrics like hallucination, uh, when you're evaluating your AI agent. It really depends on kind of the business use case. And the best person, the best people to, to, um, to determine these metrics are the subject matter experts.

**[08:57](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=537s)** For example, in the case of a customer support agent, you need, you need to have, um, a subject matter expert look at the conversation, provide the feedback. And I think the, the workflow to do that, the best one that described it is Hamel, uh, from hamel.dev.

**[09:13](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=553s)** Um, I'm gonna share his, uh, blog and, uh, and the YouTube video. And he really described this idea of error analysis very well, but, but I'm gonna go over it very quickly and also the annotation workflow very quickly.

**[09:27](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=567s)** So the idea is that you, you provide your subject matter expert with all these traces of, uh, the trajectories of the conversation, and they would annotate them first by commenting what did work or what did not work.

**[09:44](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=584s)** But then, uh, kind of slowly trying to cluster, create clusters of the error types, like when it's failing, why is it failing? And, uh, here I'm showing in Agenta how it's done.

**[09:58](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=598s)** And basically here I have like these-- I, I discovered kind of these four error types while going through these, uh, traces. So there is sometimes issues with policy adherence, uh, sometimes issue with the response style, uh, information delivery, basically the agent is not informing the customer that they made a change or something like that.

**[10:20](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=620s)** And finally, some tools has not been colle-- uh, called correctly. And the idea is that we're gonna take these four error types, and then we're gonna build four LLM-as-Judges for these.

**[10:34](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=634s)** So it does not make sense to have one LLM-as-a-Judge, which is success, um, uh, basically try to evaluate all of these. It will make it too complex, and it's very hard to learn.

**[10:45](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=645s)** And you will see a little bit later that even with a simple, like when we're gonna simplify it, it's still hard to learn a calibrated LLM-as-a-Judge or optimize a cali-- a calibrated LLM-as-a-Judge.

**[10:57](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=657s)** So it makes a lot of sense to make things, uh, very specific in these metrics, uh, that we want to evaluate. And the second thing is to move away from one to five scores or like percentages, and instead have like really binary solution, like whether it adhered to policy or not, um, with obviously some reasoning.

**[11:21](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=681s)** Um, and the reason it's, again, it's already quite hard to calibrate an LLM-as-a-Judge with a true/false like bini-binary classification. Uh, adding another layer and saying, "Okay, it should be a number between one and five," it's, it's hard.

**[11:34](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=694s)** It's even hard for human annotator, like to have two human annera-- uh, annotator agree on the same score. So the moment that we have defined these different metrics, uh, start the point of annotation.

**[11:46](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=706s)** Um, here again, I'm using, uh, Agenta. Basically, um, uh, you would take your traces, create an annotation queue, and, and kind of specify for your annotator, like, uh, the name of the, um, the feedback or the evaluator policy adherence here, and then providing like they should provide each one with whether it's adhered to the policy, whether it

**[12:08](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=728s)** does not, and, uh, provide the reasoning. And the reasoning here is very important, uh, because without the reasoning, we will see, uh, the optimization algorithm will need to, by discover itself, like why it failed.

**[12:24](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=744s)** And it's gonna be very hard, like in, u-unless It's a very specific, uh, kind of feedback, for example, tool, um, failure where it can infer things. It's very hard to see, for example, from a conversation why it did not adhere to policy without someone providing information in the beginning about it.

**[12:45](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=765s)** So having that reasoning is very important later for the LLM-as-a-Judge to learn. And again, this reasoning, uh, as I've shown previously with the annotation, uh, it, it kind of describe why, for example, the agent here is non-compliant.

**[13:01](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=781s)** Uh, because, uh, it approved the cancellation without-- before verifying, um, that the reservation met the cancellation rules. So now that we have, so now that we have the annotations, we can go to the optimization.

**[13:17](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=797s)** But before going there, uh, I want to add a small note. Although we went very quickly through the first step and the second step, these are actually the hardest part of the problem.

**[13:28](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=808s)** Like in reality, uh, as every data scientist know, getting your data, um, is the hardest thing. And you need to make sure to look at the data, look at the annotation, make sure that the distribution is, is good, uh, that, uh, the annotation and the information within the data is enough for the algorithm to

**[13:53](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=833s)** learn a representation of the LLM-as-a-Judge that is meaningful. Uh, in our case here, the data is not that good. Uh, the number of traces is small. The problem is quite complex.

**[14:06](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=846s)** Uh, they're not very well distributed because of the reason they have been generated. Uh, also the annotation is actually, uh, kind of AI generated based on the as-assertion and the original data.

**[14:18](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=858s)** You can see a little bit more how it's done in, um, i-in the repository. Um, so it makes things, uh, quite complex for this problem. Um, but it's still quite a good demonstration of how it would, uh, work.

**[14:32](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=872s)** So now that we have the annotated data, we can start with the optimization. And for the optimization, we are going to use the GEPA algorithm. So I'm gonna explain in the beginning how the GEPA algorithm works, and then we can jump to the Jupyter Notebook and start optimizing based on the annotated data.

**[14:49](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=889s)** It's very important to understand how the algorithm works because you will see that practically you need to play around a little bit with the parameters and to get it to work.

**[14:59](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=899s)** And it's very hard obviously to play around with the parameters if you don't understand what do they do. Uh, the algorithm is, um, similar to genetic, uh, algorithm. So basically, the idea is that you start with the seed prompt, and then at each iteration, you try to sample new prompts, see which one works, and then, uh, basically

**[15:20](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=920s)** select the new ones and, and kinda improve over time. Uh, that's kind of the general shape of, uh, the algorithm, and we're gonna go, uh, and look at each step.

**[15:30](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=930s)** So it's three steps. Basically, you sample new candidate each times, evaluate them, see which one go-- work well, and then do some filtering using this kind of Pareto frontier I'm gonna talk about, and then do it again and again.

**[15:45](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=945s)** So let's see how it works. So the way, uh, it works is first you start with a seed candidate. Here in our case, we're gonna use kind of a, a very simple LLM-as-a-Judge, like ev-evaluate whether this customer service agent violated policy, and start with assuming is the agent is compliant.

**[16:04](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=964s)** And now in each iteration, we are going to sample new candidates from the filtered candidates from the last iteration. Now here in the first one, we have only one seed candidate, but in, in the next iteration, we will have a larger bag of candidates.

**[16:21](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=981s)** So GEPA has two strategies to sample new candidates. Uh, one is prompt mutation, and the other one is merging multiple candidates. For prompt mutation, which is what we're gonna u-use in the beginning since we have only one candidate, the idea is that you would run the first LLM-as-a-Judge here, um, with the, the trajectory, and,

**[16:46](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1006s)** uh, if it fails, uh, it-- like this LLM-as-a-Judge will reflect and propose a new prompt. Basically, there'll be some kind of reflection, which means basically we're using the intelligence of the LLM to try to improve the prompt because it looks at the input, looks at the outputs, looks at the results, and try to infer how to make

**[17:08](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1028s)** it better. The other strategy is the merge strategy, which we're gonna use in the next iteration. And basically here it takes two prompts and then kind of put them together.

**[17:18](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1038s)** And if you think about it with an LLM-as-a-Judge, usually you, you have like these guidelines and basically probably what it's gonna try to do is to take guidelines from prompt A, prompt B, and put them together.

**[17:30](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1050s)** So now after we generated a lot of samples, uh, we need to select which one are good. And basically, the way it works is that it would evaluate these new prompts against mini batches of the eval, so not everything.

**[17:45](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1065s)** Um, and if they improve the performance, uh, compared to the starting point, uh, then we select them.

**[17:54](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1074s)** And, uh, they will be added to our bag of prompts, and then starts the next iteration, which is the other, uh, innovation of this algorithm, which is the idea of the Pareto fr-frontier.

**[18:11](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1091s)** Basically, the way we select which prompts or which candidates we're gonna use as a seed for the new iteration is not that we select the ones that have the average best score, like that would be the trivial, um,

**[18:25](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1105s)** uh, solution, right? Look at my, my prompt, see which one Work most by looking at the average over everything and then select these. Uh, instead, what they do is that they, um, try to add diversity by trying to look at what are the best candidate per task, right?

**[18:45](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1125s)** You have like a set of kind of tasks in your evaluation, like in our case, set of trajectories. And you look for each of these trajectory, which is the best candidate, and that is kind of the Pareto frontier.

**[18:59](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1139s)** Um, and then you try to select from these. And basically what you do is you try to select a set at the end of the day that covers your whole test case.

**[19:10](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1150s)** So basically for, for each test case, there is at least one candidate that solves it. And obviously, you see there that, uh, the idea is that you get like a good Pareto frontier, and then you start merging things, and at the end of the day, you have this prompt that solves everything in your training.

**[19:26](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1166s)** Now that you have like this filtered set of candidate, again, we sample new candidates from these, uh, these ones using, uh, kind of the mutation and the merge strategy, and we keep doing this, um, until basically the compute, uh, budget, uh, finishes.

**[19:44](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1184s)** Now, there is a lot of libraries that implement this algorithm. I think the most known is DSPy. It popularized the idea of optimizing prompts or harnesses. Uh, but now there's, uh, I think a new library by the authors of GEPA, an open source one called GEPA, and they have implemented, uh, in the last month, a new interface

**[20:09](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1209s)** called Optimize Anything, a new, uh, API, which is what we're gonna use, and which can be used not only to optimize prompts, but really to optimize, um, any-- almost any algorithm using the same idea.

**[20:23](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1223s)** And it's quite powerful. Uh, let me show you how it works. So basically, uh, the API here is called optimize_anything. You see this function, and what it takes is a seed candidate.

**[20:34](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1234s)** The candidate is the configuration that you want to optimize. In our case, that would be the LLM-as-a-Judge prompt, right? Uh, we can make it even a dict if we want.

**[20:44](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1244s)** So it's kind of, for example, the LLM-as-a-Judge, uh, prompt plus temperature, let's say so. Or it could be chain of prompt and so on or so forth. So it's not limited.

**[20:55](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1255s)** Then we have, uh, the evaluator, which is basically the thing that would be used by GEPA to optimize. And the expectation from the evaluator is that, um, it would obviously run the system.

**[21:09](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1269s)** In our case, it would run the LLM-as-a-Judge, uh, parameterized by the candidate. Uh, and then it would, uh, log, uh, kind of a diagnostic, not only the output, uh, but also the error of the reasoning.

**[21:27](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1287s)** And, and the idea, you can add as much as you want, and you see-- you'll see this is how we're gonna do it with, with our optimization for the LLM-as-a-Judge.

**[21:36](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1296s)** Uh, but the idea is that, uh, if you remember here, we used some kind of, uh, reflection and, and, uh, um, reasoning to improve our prompt, and that reasoning is something that we ourself will build, uh, through this evaluator.

**[21:54](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1314s)** And then other than that, there is ways in the configuration, for example, uh, to configure how many calls to do per iteration. Um, the objective, basically providing context for, uh, the refinement prompt on how to, uh, improve, uh, and so on and so forth.

**[22:12](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1332s)** But, but the, um, the core, uh, flow is actually quite simple. So now let's jump to the Jupyter Notebook and really look into how to do it, uh, step by step.

**[22:26](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1346s)** So you'll find this Jupyter Notebook in the GitHub repository that you'll find in the links and in the last slide. So we start by, uh, installing the library. So it's dotenv, LiteLLM and, uh, uh, GEPA.

**[22:39](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1359s)** I'm not installing here GEPA because I did the optimization. It takes, uh, kind of quite a time, I think a couple of hours, uh, before. So I'm gonna jump this step.

**[22:50](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1370s)** Um, but obviously, if you want to run it within the reposi-- within the Jupyter Notebook, you should also install it. So we install this, and we kind of do our imports.

**[23:00](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1380s)** We have kind of a couple of, um, of functions that, that I extracted outside. We're gonna look at them later.

**[23:08](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1388s)** And we start by loading the data. Uh, as I mentioned, so we're using the data from tau-bench. Uh, I just kind of, uh, pre-process- processed it in the beginning to change the type of the assertion so that they look like the annotation I showed in the presentation.

**[23:25](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1405s)** So I've already kind of split, uh, the data into training and a validation, um, uh, datasets. Uh, so one which we'll use with the GEPA and the other one, the second one, to validate the result at the end.

**[23:40](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1420s)** And the way that I did the split is, uh, based on different tasks that are created in, um, uh, in the tau-bench. And if we look here, basically we have a, a training set with four hundred and eighty traces, uh, with, with around two third, uh, that are compliant, and a validation set with one hundred and twelve

**[24:01](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1441s)** traces that are compliant. As I mentioned, the data here is not, not very, very nice because, uh, there are some redundancies, so there are sometimes the same task, uh, that is, um, being run with, with the same model multiple times.

**[24:16](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1456s)** So there is a little bit of redundancies, but there are no redundancies between the training and the validation set. So we look here how the annotation, uh, looks like.

**[24:25](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1465s)** And again, uh, basically we have an example of a compliant annotation or a non-compliant annotation. Basically a trajectory that, uh, that kind of adheres to the policy. That's the LLM-as-a-Judge that we want to learn, another one that does not.

**[24:40](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1480s)** And we can see here, basically it describes like, okay, it's compliant because, uh, it correctly identified, uh, the basic economy reservation, while here it did not identify, uh, the user membershi- membership as regular.

**[24:57](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1497s)** And, and this annotation is actually quite important for us, for the LLM-as-a-Judge to learn, uh, the policy. Especially in the case here, um, this policy adherence, it's kind of a very complex system, uh, that the LLM-as-a-Judge need to, uh, to learn.

**[25:13](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1513s)** And without kind of information about, uh, what is compliant, like why is something, uh, correct or not correct, it would be, uh, quite impossible for the, uh, GEPA algorithm to, to reach, uh, a good LLM-as-a-Judge, right?

**[25:32](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1532s)** I mean, it would be the same for a human, right? If you gave me all these trajectories, told me this is, uh, kind of correct, this is non-conformed to policy, but you did not give me, uh, more information, it would be very hard for me to, um, to basically make a judgment, learn how to assess the policies.

**[25:50](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1550s)** So having this information and the quality of the annotation, as I mentioned, the quality of the data is really paramount of being able to learn this. Uh, and again, obviously this is kind of bit of a complex, um, LLM-as-a-Judge to learn.

**[26:06](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1566s)** So, uh, first thing we start is, is with a naive, uh, judge and, uh, basically this is the seed judge, uh, we start with. Um, and, and it's, it's something that, that actually I engineer, engineered.

**[26:22](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1582s)** I'm gonna, uh, talk a little bit about it later with the learnings on like how exactly did we reach this. And basically you can see here is like it evaluates whether the customer service agent violated policy, and it tells that you should start by assuming that the agent is compliant and, uh, only change to non-compliant if there

**[26:45](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1605s)** is a specific reason, right? I mean, here we, we are starting with an LLM-as-a-Judge, which means that, um, like the seed judge, the initial judge should actually, uh, in my opinion, start by, by saying everything's all right, right?

**[27:00](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1620s)** I mean, if I don't have any rules, uh, it should say everything is all right. I started in, uh, like in another example, when I started as I created an LLM as a judge that says, "Okay, you should check whether the agent violated policy."

**[27:13](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1633s)** And what you end up being is basically the LLM with its own biases trying to make that decision by itself. Says, "Okay, this is violates, this doesn't violate," without having any information.

**[27:24](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1644s)** So without telling it in the beginning that you should start assuming that it's compliant. I mean, if you don't have any reason to, to believe it's non-compliant, it should be compliant.

**[27:35](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1655s)** Um, then, uh, basically you start with, with some kind of random, uh, LLM-as-a-Judge that would be very hard to fix later, uh, unless you end up with one prompt that discovered this thing, right?

**[27:50](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1670s)** That it start with a compliant. So the, uh, I discovered here that the initial seed is actually very important, uh, in this case. There might be simpler scenarios where you don't need this, but in this case it's kind of, uh, quite important.

**[28:02](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1682s)** So if we take this and we run this on the validation set, like this, uh, initial, uh, LLM-as-a-Judge, uh, we basically find sixty-one percent accuracy, but, but we look like the bias, it's actually most of the time saying it's compliant, which is actually what we want, right?

**[28:18](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1698s)** I mean, if that's, I would say saying it's compliant ninety-eight percent of the time is actually the unbiased thing to do, uh, the logical place where to start. Um,

**[28:31](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1711s)** so, uh, we run the metrics in the beginning, right? The accuracy sixty-one percent, ninety-eight percent is saying like the recall of, of compliance with very low to recall for non-compliance.

**[28:44](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1724s)** Um, and I think as I mentioned, this is quite all right. It's biased towards compliance, and I've had experiments in the beginning where it was kind of almost random, but then it doesn't learn at all.

**[28:56](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1736s)** And we can look into why or where it goes wrong and, uh, basically by looking at the places where it does, does not work and we see like it says compliant, but it's not compliant because it doesn't know the policy, right?

**[29:09](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1749s)** So we start here like the main code of kind of optimizing the judge with GEPA. And what you will see is that I have actually, um, wrote, um, a reflection template.

**[29:23](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1763s)** So that prompt that GEPA uses to reflect and to improve, uh, or to sample new candidates, I did not use their default, but actually I wrote one. Uh, I tried in the beginning by using the default prompt in, in, um, in, uh, in GEPA, but the results were not, uh, as good as I expected.

**[29:44](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1784s)** It was very hard for it to, uh, to learn. And what I tried to do is, is to provide, um, basically a bias and prior within the re-reflection, uh, template.

**[29:58](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1798s)** So you see here, for example, I mentioned obviously that, uh, it's basically, uh, the judge is reading an airline customer service, um, and it needs to kind of decide which is the basics.

**[30:10](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1810s)** But then you can look at, um, more information, for example, uh, that our annotation that the, this, uh, kind of reflection template sees includes also, uh, the judge verdict, the ground truth, like the annotation.

**[30:24](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1824s)** Like this is an important information that the reflection template should look into and improve. Um, and uh, basically I explain to, to, to the LLM how to do this.

**[30:37](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1837s)** You can add rules, restructure existing one, uh, reword things for clarity, um, and, and try to think about it that The, um, the reflection template should basically create a real policy rules, right?

**[30:52](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1852s)** Uh, it should find the right policies and abilities. And I think adding that, uh, was very, um, important to kind of improve the quality. Uh, otherwise, the default reflection template did not understand, uh, that, that it should kind of try to, uh, learn the, the policy more or less, right?

**[31:14](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1874s)** With the LLM-as-a-Judge, uh, to some degree. Um, so that's the second thing, uh, kind of I changed, and I mean, honestly, I iterated only a little bit on it.

**[31:24](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1884s)** And then we run the optimization. Run optimization is basically a wrapper around, uh, optimize_anything, and it just, uh, uh, kind of, uh, parameterize it since I ran like multiple experiments, uh, to find the one, and it's actually, uh, it will be part of the GitHub repository, and it's actually something that you can play around with and start

**[31:46](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1906s)** with when you're exploring, uh, the space of design, uh, in GEPA. And you can see here, it basically tries, um, to build, um, the configuration based on the parameters like the, the kwargs, and then calls optimize_anything, uh, with these.

**[32:01](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1921s)** And for the, uh, kind of, um, uh, the make evaluator, it's basically, uh, it calls the LLM-as-a-Judge and all-- adds all the side information. So it doesn't only provide the trajectory, but also kind of the annotation, which is quite important.

**[32:16](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1936s)** Um, and then we run this. Uh, as I mentioned, it takes around an hour to run. Um, and you can see here the, uh, the basically, uh, the results.

**[32:27](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1947s)** This is the optimized, uh, rubric, and you can see compared to the default where we started, it's, it learned part of the policy criteria, like the flight cancellation and refunds, uh, flight modification, um, uh, how to communicate, and so on and so forth.

**[32:46](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1966s)** Now, if we look at the results, like with the kind of evaluate, uh, rubric to evaluate it, we see that the accuracy increased from sixty-one percent to seventy-four percent.

**[32:57](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1977s)** And, uh, we removed the bias, right? So what especially changed is the recall for the non-compliant and the precision for the non-compliant, which was basically zero in the beginning.

**[33:08](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=1988s)** Now, uh, the LLM-as-a-Judge is, uh, has less bias at sixty-four percent, so previously it was ninety-eight percent, and it's really learned parts of the policy. So looking at the results, as I mentioned, like for the validation set, we had, uh, quite a lot of improvement, like fourteen percent.

**[33:27](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2007s)** And, uh, for the training accuracy, it improved by nine points. And we can see that the Pareto frontier, interestingly, accuracy is now a hundred percent, meaning that for each task, there is one candidate that we generated that solved it.

**[33:42](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2022s)** Uh, the issue the algorithm faced is how to merge all these candidates and all the information to have one prompt that solves everything. Um, and it struggled to do this.

**[33:52](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2032s)** So at the end of the day, we improved the LLM-as-a-Judge, we improved its accuracy, but it's very still quite far from kind of ninety-five percent accuracy or something that is really well aligned with the human judgment.

**[34:06](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2046s)** Obviously, here I didn't invest extreme amount of time in it, and as I mentioned at the beginning, the quality of the data is also, um, would be better, I would guess, uh, in other cases.

**[34:18](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2058s)** It's really a tricky, uh, example. Um, but, but nevertheless, it took actually quite a number of iteration, I think that's the biggest learning to, uh, to reach this LLM-as-a-Judge.

**[34:31](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2071s)** It's not an algorithm that you just take and it works from, from day one, unless for kind of, uh, toy examples. And, uh, I wanted to show a little bit in the end, like what are the experiments I, I tried in the beginning, uh, that failed, and how did I think about fixing them.

**[34:51](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2091s)** Um, the first thing was actually, uh, using a smaller or older model, like using, uh, GPT-4o, uh, for both the refiner and the LLM-as-a-Judge. And that was a complete failure.

**[35:04](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2104s)** Like, uh, smaller models really are very bad, at least in this example, to be either an LLM-as-a-Judge or a refiner. Um, uh, for the LLM-as-a-Judge, providing all this policy especially, it has a lot of kind of complicated logic.

**[35:21](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2121s)** It just failed and could not improve it. Uh, I tried other models. I tried Mini and, uh, Nano and Gemini and DeepSeek and, and you see that the best kind of results with this kind of, uh, using, uh, Gemini for reflection and, uh, Grok for a judge.

**[35:37](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2137s)** But I would say also using, uh, GPT-4 Mini for both is actually quite good, and the results quite well. The other thing was actually trying how to try to debug it.

**[35:49](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2149s)** And, and what I tried to do from the beginning is really to not start sampling, doing big experiments from the beginning, but trying first, uh, kind of a small iterations, looking at the reasoning LLM, looking at the candidate, how do they improve, how many improved, and understanding what's happening.

**[36:10](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2170s)** And that actually what, uh, uh, what allowed me to kind of think about improving the refined prompt, um, and, and basically adding some, uh, prior there to, to kind of help solve it.

**[36:24](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2184s)** Basically, what I did is I stopped at the first iteration, found some example, and then looked a little bit, kind of fine-tuned, um, in Claude Code, uh, that refinement prompt to, uh, to basically allow it to improve, um, uh, the candidate.

**[36:41](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2201s)** And, and as always in machine learning, like what you always try to do is to overfit for the training data. Not trying to run the whole algorithm, but really trying to find a way so that it works.

**[36:51](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2211s)** And I think what we saw with the Pareto frontier reaching one hundred percent is we almost overfit to the training data. But obviously for the merge, there are like things I think we can do to improve.

**[37:04](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2224s)** And the final thing was kind of this iteration on the seed prompt. There I actually, um, iterated on multiple seed prompts, and there were two families. One which, as you have seen here is, uh, uh, kind of was not-- did not include any information about the agent prompt because we have access to that, right?

**[37:25](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2245s)** And the agent prompt does have access to the policy, and one which had access to the policy. So basically, it was this prompt that I've shown, uh, but then the policy of the agent, like really copy-pasted.

**[37:38](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2258s)** And interestingly, uh, the, uh, prompt that did not have access to the policy did, uh, better because, um, my hypothesis is that if you have access to the agent policy from the beginning, then it's very hard to fine-tune it.

**[37:54](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2274s)** You're already stuck in the local minima that you can not improve on. But if you don't have access to the policy and, uh, yet obviously you have access to the annotations that describe, in this case, all the policy, uh, or a large part of the policy, then you, you are able a little bit, uh,

**[38:16](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2296s)** to, um, to explore the space of the prompts much better. Um, and finally, the last point is beware of the cost. I mean, um, even these small experiments I've done, I think they cost like two, three hundred dollars, uh, in tokens, especially since, uh, the trajectories are long, so there is a lot of input tokens, uh, in

**[38:38](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2318s)** this case. Uh, but, um, the models that are used, um, are actually quite expensive, right? Uh, GPT-4, I mean, I tried a little bit to play around with GPT-4, but that ate a lot of money, so I stopped the experiment.

**[38:55](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2335s)** But even GPT-4 mini is quite expensive to some degree. And then if you go, uh, nano, at least from what I've seen, it doesn't work right also. You, you go to kind of smaller model, cheaper model, it does not work.

**[39:09](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2349s)** Usually, what they say you should use, uh, kind of a bigger model for the refinement prompt and smaller model, uh, for the LLM-as-a-Judge. I think it makes sense, especially if you're running LLM-as-a-Judge, uh, against a lot of traces, like in the case of online evaluation.

**[39:23](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2363s)** It's obvious that it's, it's worthwhile the investment of spending money on the optimization to lower the cost on the long term. And I think there is a lot of use cases where it worked.

**[39:36](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2376s)** So again, first, uh, overfit to the training data, start with a small iteration, uh, visualize. So basically, instrument the traces. I instrumented them using Agenta in this case. Uh, try to look at them, try to look at the prompts that have been generated, and understand how the algorithm is working before, uh, increasing the sampling.

**[39:57](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2397s)** And in this case, I think we had, uh, around two hundred, three hundred iterations per experiment. Um, in addition to that, there is actually a number of parameters like the batch size and so on that you need to, uh, fine-tune to get the algorithm to work.

**[40:12](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2412s)** So that's it. Thanks a lot for watching. I hope that has been helpful and that you'll build good LLM-as-a-Judges that helps you to improve your applications. Uh, I'd love if you check out Agenta, our open source LLMOps, uh, platform.

**[40:30](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2430s)** Um, and you can follow me both on LinkedIn and X. And finally, if you're thinking and working about auto optimization, uh, about how to, uh, optimize prompts, uh, feel free to reach out or to write in the comments on YouTube.

**[40:48](https://www.youtube.com/watch?v=X4dEHRzBLmc&t=2448s)** Have a great day. Thank you.
