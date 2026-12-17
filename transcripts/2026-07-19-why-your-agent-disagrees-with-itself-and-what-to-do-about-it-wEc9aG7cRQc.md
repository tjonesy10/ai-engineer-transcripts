---
title: "Why Your Agent Disagrees With Itself (And What To Do About It) - Diane Lin, Datadog"
video_id: "wEc9aG7cRQc"
url: "https://www.youtube.com/watch?v=wEc9aG7cRQc"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "25:38"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2875
---

# Why Your Agent Disagrees With Itself (And What To Do About It) - Diane Lin, Datadog

[Watch on YouTube](https://www.youtube.com/watch?v=wEc9aG7cRQc) · uploaded 2026-07-19 · 25:38 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/wEc9aG7cRQc-why-your-agent-disagrees-itself-what-do))

## Transcript

**[00:03](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=3s)** Hello. This session is about why do your AI agents disagree with itself, and what to do about it. And this is Die Huang Lin, and you can call me Diane.

**[00:19](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=19s)** A little bit about my background. My journey with AGI started from my PhD at Imperial College London, where I was working on continual learning. Later, I worked with Professor Josh Tenenbaum at MIT on one-shot learning, meaning learning from one single examples.

**[00:42](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=42s)** Afterwards, I was lucky that Alexa was launching. I was the first three applied scientists on the question answering team at Alexa.

**[00:53](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=53s)** Later, attracted by a, a startup working on AGI at Silicon Valley called Vicarious. So today, Vicarious is part of the Google DeepMind. There, I got to work on the exciting frontier research on zero-shot transfer learning.

**[01:13](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=73s)** After working on AGI for a few years, I decided to pivot to the applied world at Zscaler, which is cybersecurity company.

**[01:25](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=85s)** There, I got to apply a variety of different machine learning model to address the cybersecurity challenge.

**[01:34](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=94s)** There, for five years, uh, I decide to co-found my own company because the pain point I have seen at Zscaler.

**[01:44](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=104s)** So Culminate is building AI agent to auto triage your security alerts

**[01:50](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=110s)** and which make your SOC more efficient. Uh, we are super proud that Culminate has been acquired by Datadog earlier this year. So now I'm part of the Datadog and leading the development of self-evolve agent.

**[02:14](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=134s)** So today, I'm going to share with you the problem you're probably seeing in your day-to-day building AI agent, the inconsistency.

**[02:24](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=144s)** And then we'll discuss about where this inconsistency come from in order to figure out the solutions.

**[02:33](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=153s)** And we will discuss a few trade-off among the different solutions, and then eventually we'll show you the experimental results to show how feasible they are.

**[02:46](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=166s)** You probably see this. Same model, same input, but different output. Here, I don't mean the wording different, I mean semantically different output.

**[03:01](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=181s)** You might be thinking that's the stochastic nature of LLM.

**[03:07](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=187s)** Hold on to that thought. Let's look at a few concrete examples.

**[03:13](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=193s)** So here, imagine you're giving a task for sentiment analysis, where we are supposed to label each review of a hotel either positive or negative.

**[03:26](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=206s)** This is typical NLP task, and today's LLM is really good at this.

**[03:33](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=213s)** However, there's one problem. When you pipe this input to the same LLM model,

**[03:42](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=222s)** occasionally, you will see different verdict coming out of it when you run multiple times.

**[03:49](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=229s)** That means a single evaluation run didn't tell you the whole story. You need to repeat your evaluation multiple times in order to get a holistic picture

**[04:05](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=245s)** by the average over the different runs results.

**[04:10](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=250s)** And this sounds like a technical inconvenience, but the reality is, it's way more problematic than just inconvenience. Let me show you an example in a different domain in cybersecurity.

**[04:26](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=266s)** Imagine you're a security analyst, where your day-to-day job is triage the security alerts and decide whether it's malicious, that you need to take certain actions to stop the attack, or it's false alarm, meaning it's actually benign, which you could ignore.

**[04:47](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=287s)** So here, example alert you got is there's a failed login attempt to Gmail account detected from suspicious IP.

**[04:58](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=298s)** And if we give such similar tasks to this one to AI agent and run it different times,

**[05:06](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=306s)** you will see sometimes it stay consistently benign, sometimes it stay consistently suspicious across different runs. However, there are cases where it flip-flop between benign, suspicious.

**[05:24](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=324s)** Now, your customer will have a difficulty using such product because they will wonder which one should I trust?

**[05:34](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=334s)** So the inconsistency is causing a trust issue in your product.

**[05:42](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=342s)** Imagine if you were in a POC bake-off, one vendor gave the consistent verdict all the time, while the other

**[05:55](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=355s)** vendor have this flip-flop verdict. You can imagine which one will win the deal.

**[06:04](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=364s)** Now, I'm pretty sure you want to solve this problem

**[06:12](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=372s)** First, we ha- we have to figure out where the inconsistency come from.

**[06:21](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=381s)** The good news is the data points tend to flip-flop, actually concentrate around

**[06:29](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=389s)** the decision boundary, the so-called gray zone. Let me illustrate with the earlier example. Here, in the sentiment analysis, we have two reviews. The first one, actually, no matter how many times you run through the LLM model, it will always give you the positive label.

**[06:54](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=414s)** In this case, it's pretty obvious it's... the review is super positive.

**[07:00](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=420s)** However, the second case is the one tend to flip.

**[07:05](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=425s)** If we look closer, it's kind of on the boundary. Sometimes this certain word is kind of, uh, relative positive, but sometimes it's a little bit negative.

**[07:20](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=440s)** In this case, you will find that even human experts will have a disagreement on these cases. In fact, there's no right or wrong answer. It really depends on particular company's policy and their preference.

**[07:38](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=458s)** For hotel thinking that the... such a review is not something I can do to improve the memorial kind of experience, [laughs] memorable experience, then that mean not to label as negative because there's nothing I can do.

**[07:55](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=475s)** But some hotel might care about it and want to label them as negative so they can improve. So that comes down

**[08:04](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=484s)** your preference. Let's look the other cybersecurity example.

**[08:11](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=491s)** Here is another case on the boundary, and why it's in the boundary is here there's a few attempts.

**[08:22](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=502s)** Indeed, there's attacker knocking on the door, but

**[08:28](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=508s)** attacker might not get in yet. So for enterprise customers who always have attacker knocking on the door, while if they haven't get in in environment, they don't want to worry about it, otherwise they'll be flooded by this type of alerts.

**[08:45](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=525s)** There's nothing they need to do because they are blocked outside already.

**[08:52](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=532s)** However, if attacker did manage to guess the correct password and pass MFA and they manage getting the environment, then it become very seriously and you need to take certain actions.

**[09:04](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=544s)** So almost similarly at the beginning behavior, but very different outcome and different response needed

**[09:14](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=554s)** depends on whether it's truly attack or attacker is still outside. So here,

**[09:23](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=563s)** whether we label them malicious or benign depends on company preference, whether they wanted to be notified about such a situation.

**[09:33](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=573s)** So again, this is an example where it depends on your preference

**[09:41](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=581s)** and additional information to disambiguate between the two different scenarios.

**[09:50](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=590s)** So from these two very different domains, you will see that

**[09:55](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=595s)** actually the data points tend to flip-flop are the one close to the decision boundary, where it need your clarity to disambiguate which side it should really belongs to.

**[10:14](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=614s)** So these data points are where human experts tend to make a mistake, and the traditional machine learning classifier will also struggle with. So in other words, it's not your AI agent's fault.

**[10:31](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=631s)** Your ag- AI agent simply point out the ambiguity that already exist.

**[10:38](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=638s)** So now we know where the root cause or the inconsistent is. The next step is identify where exactly they are, who are they, and fix them.

**[10:59](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=659s)** Surprisingly and not surprised, the solution to identify the gray zone actually exists already in machine learning, and it's called active learning.

**[11:13](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=673s)** So the idea of active learning is you have a lot of data point to be labeled. Imagine you have in your initial model and you put it in production, maybe in the monitor mode,

**[11:29](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=689s)** and you wanted to check the quality, but you don't have bandwidth to check all of them. Otherwise, it lose the point of having agent to do the work.

**[11:39](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=699s)** But you still want to identify where the model didn't do well.

**[11:46](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=706s)** And the active learning is to find a way to select the data points where tend to make a mistake,

**[11:56](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=716s)** and that way tells you where to pull your attention.

**[12:03](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=723s)** So let's go over the traditional, uh, machine learning models, active learning pipeline, and see how it's different in the case of the new LLM or AI agent era.

**[12:16](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=736s)** So first, you train your initial model, and then you make predictions on the unlabeled data set. It could be the production online data.

**[12:29](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=749s)** And then from there, you see there's certain cases where the model wasn't sure because the probability is close to point five. And those data points are the high informational one that your model is going to learn the most.

**[12:46](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=766s)** The uncertainty is a type of a signal to tell you where the model tend to make the mistake.

**[12:53](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=773s)** Another popular type of way to figure out the problematic one is query by committee, meaning that it, by a few different models or even the same model multiple times, and then you identify the disagreement, and that's where the model tend to make the mistake as well.

**[13:13](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=793s)** And that's where you need human clarification on the label, so the model can learn it from.

**[13:23](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=803s)** The... after you surface these problematic data points and for human to take a second look to make sure the label is actually correct or do it, does it need additional information to disam-ambiguate those cases, meaning adding new features.

**[13:42](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=822s)** And then you can add those label data set or potentially additional features to the next round of training. Then you retrain the model and proceed, uh, continue the cycle.

**[13:54](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=834s)** So then you can see in this particular active learning cycle, you spend very little, uh, amount, or at least another way, it's very efficient way to identify the problematic data points and spend your attention on those point where your model tend to learn the most.

**[14:18](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=858s)** So that's the traditional one. The good news is the LM way is not very different.

**[14:27](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=867s)** There's a major two part which we need some refinement. One is on this selection strategy, the other part is about retraining.

**[14:38](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=878s)** On the selection strategy one, um, here we suggest you use the one about identify disagreement. At least from what we have tried so far, the uncertainty score from LM is not very reliable.

**[14:55](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=895s)** It's kind of, uh, the LM model doesn't know what it doesn't know. So when it's very confident, it doesn't mean that it was to-- it w- is correct. So that, however, the, the disagreement from different runs or from different models actually give you a more reliable signal where the model actually not sure about its verdict, and it

**[15:19](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=919s)** need human guidance. And then after you identify this group or the, uh, disagreement and n-need attention, you label them and provide the feedback like what you did before.

**[15:37](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=937s)** Then afterwards, you might be thinking, "Oh, time to retrain the model." Yes and no. Yes, one option is retrain the model, but fine-tuning model is expensive. Here we are proposing a more lighter weight solution, easier to iterate.

**[16:01](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=961s)** It's about augment your agent with semantic and episodic memory.

**[16:21](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=981s)** Let's use the previous example to illustrate what I mean here. Um, as we talk about, in this case, they tend to flip. It's mainly missing the information

**[16:33](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=993s)** about y- particular company policy or preference. Here we can add it to the, um, the, the knowledge base. If this customer complain about something outside the hotel's control, then classify as positive because you don't want to pay attention to this.

**[17:00](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1020s)** And then in the cybersecurity example, something similar, you can put in, in that the password spray, meaning that the attacker trying to guess your password and try diff- with different times, even fail and continuously.

**[17:16](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1036s)** So if without successful login, then that should be benign. But in contrast, if it succeed with final login, then that should be malicious. So here you actually identify the additional information to help disambiguate the two and then label them separately.

**[17:36](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1056s)** And that's a clarity that help your model to learn, also help your human experts to label more consistently.

**[17:48](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1068s)** So this type of domain knowledge sharper your decision boundary and also help the human beings. Uh, this type of knowledge is like factual knowledge, is part of actually belong to your semantic memory.

**[18:02](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1082s)** And this is in contrast with the episodic memory. Episodic memory is in the case where

**[18:09](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1089s)** you haven't got around to distill the reasoning behind the earlier case, why it should be on malicious or the benign side. Instead, you said that I have seen these similar cases before, and it was labeled as benign, and let me leverage those past similar cases, and they made the decision accordingly.

**[18:33](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1113s)** And the advantage of the, this episodic memory way is, it's relative automatically. It has less human intervention. I mean, the human intervention was done in the past already. When's it-- During-- When you're doing a job online, um, you can reference them, at least your AI agent can reference them automatically and can making decisions without waiting for you

**[18:57](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1137s)** to distill the reasoning and putting in the semantic knowledge. So the idea is that the-- identify a similar case to the one under examination and then leverage their past decision as a reference.

**[19:13](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1153s)** And then imagine there's a new case which is kind of in the middle, doesn't belong to any past group, and that's the one you still need human attention. And this is also, um, where episodic memory resolve recurring case

**[19:31](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1171s)** automatically. And this particularly useful in the case of cybersecurity alerts because a lot of noise, especially those false positive noise, are the one keep recurring, and that's the one are the low-hanging fruit you can automate away.

**[19:48](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1188s)** And with that human review, which is a precious attention, the bandwidth you have, now you can concentrate on those where episodic memory fail to address. And this is also how

**[20:03](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1203s)** we chose between semantic memory and episodic memory. The two are actually not contradicting. In fact, they are complementary. Basically, you use episodic memory to address those recurring situations automatically.

**[20:18](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1218s)** And then for what's remain, still flip-flopping after the reference from the past or no reference to be able to use, then you pass on to human review. And then human review distill the domain knowledge and put it in the semantic memory to be used next time.

**[20:38](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1238s)** So here we talk about a solution actually brings three benefits. First,

**[20:45](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1245s)** we identify this data point near the decision boundary and use the domain knowledge in semantic memory and this past similar case in the episodic memory. We're able to improve the incon-- the consistency significantly.

**[21:04](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1264s)** So now you have a more trustworthy AI agent for your user to use. And two other by-product of this solution is you have a very efficient quality control.

**[21:19](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1279s)** You don't need to check every agent output, but instead, a subset of them which

**[21:28](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1288s)** your algorithm from active learning think is potentially problematic, and you check them, either provide additional information or clarify the label, and your model will learn from there.

**[21:44](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1304s)** So most importantly, your labeling effort is very small but high return.

**[21:56](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1316s)** Last but not least, now you are gathering your customer feedback along this way. You not only have a trustworthy, consistent model and high efficacy one, you also have one adapt to your customer environment.

**[22:12](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1332s)** I'm pretty sure your customer will love your product if you, your AI agent listen to them and adapt to them. So here are some experiment results from, uh, real data points.

**[22:26](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1346s)** So here we collect, uh, ninety-three alerts, cybersecurity alerts, and then we run them three times.

**[22:35](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1355s)** If without the solution we are proposing here, a quarter of them will flip-flop the verdict.

**[22:43](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1363s)** In contrast, after applying our solution or using episodic memory, about fifteen of percent of them become consistent. However, there's still ten percent of them remaining inconsistent.

**[22:59](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1379s)** They still flip, sometimes because there's no reference, similar cases in past to be ref-- used. Sometimes even there's a reference to be used, they still disagree after the second thought.

**[23:15](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1395s)** But not a problem. The episodic memory do the automatic knockdown of the inconsistency for fifteen percent, the remaining ten percent, human review and provide the additional knowledge to disambiguate those tricky cases.

**[23:34](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1414s)** After that, you also adapt to the customer environment that you want to learn.

**[23:46](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1426s)** So the three takeaways that I hope you have after this talk is, number one, inconsistency isn't usually your model problem. Stop blaming your model, but instead focus your energy on label issue and potentially insufficient information and help your AI agent with this

**[24:11](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1451s)** additional clarity. Second, the model disagreement isn't a bug, but a feature.

**[24:22](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1462s)** Treat each disagreement as a opportunity for your model to learn.

**[24:29](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1469s)** Third, fine-tuning isn't your only option. Arm your agent with semantic and episodic memory.

**[24:40](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1480s)** I hope you enjoy seeing your model keep improving and adapting to your customer environment.

**[24:50](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1490s)** Last but not least, I want to thanks to my colleagues and wonderful friends at Datadog. Special thanks to Zhichun, Santhosh, Anna Chu, and Stefan, Sai, and Matty to give me a lot of enjoyable discussions and helped me to clarify some of, um, the concept.

**[25:14](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1514s)** And also thank you for everyone in the BIDS Security Analyst team to make this journey enjoyable.

**[25:22](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1522s)** And thank you for listening. Hope you're enjoying training your model and having it improving.

**[25:31](https://www.youtube.com/watch?v=wEc9aG7cRQc&t=1531s)** Thank you. Bye.
