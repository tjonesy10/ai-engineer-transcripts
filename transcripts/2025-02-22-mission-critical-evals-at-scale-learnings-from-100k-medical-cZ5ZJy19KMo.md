---
title: "Mission-Critical Evals at Scale (Learnings from 100k medical decisions)"
video_id: "cZ5ZJy19KMo"
url: "https://www.youtube.com/watch?v=cZ5ZJy19KMo"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "12:15"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2537
---

# Mission-Critical Evals at Scale (Learnings from 100k medical decisions)

[Watch on YouTube](https://www.youtube.com/watch?v=cZ5ZJy19KMo) · uploaded 2025-02-22 · 12:15 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/cZ5ZJy19KMo-mission-critical-evals-at-scale-learnings))

## Transcript

**[00:00](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=0s)** Hi, my name is Christopher Lovejoy, and I'm a medical doctor turned AI engineer. And in this talk, I'm gonna consider what it means to build an eval system that works at scale, and in particular, one that supports mission-critical decisions like in healthcare where there's no room for error.

**[00:14](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=14s)** Now, this is something we've had to figure out at Anterior as we've scaled to now serve insurance providers covering fifty million American lives. So I'll share what we've learned in the last eighteen months, why real-time reference-free evals can be the special sauce that enables customer trust, and how you can build them for your company.

**[00:30](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=30s)** So we've all seen that it's pretty easy to create an MVP product powered by LLMs, and it's getting even easier as models get more and more powerful. But what about going from MVP to serving customers at scale?

**[00:40](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=40s)** Now, there are a lot of problems that you just won't see until you hit scale. And as request volume increases, so does the number of edge cases that you've never seen before.

**[00:49](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=49s)** So let's look at an example from the medical industry. At Anterior, our core product supports prior authorization decisions around whether a treatment request should be approved or reviewed by a clinician.

**[01:00](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=60s)** We receive medical records and guidelines which contain various questions. So an example question might be whether a patient has had a previous brain MRI suspicious for multiple sclerosis, and this is then being used to determine whether the patient should receive an MRI of their cervical spine.

**[01:14](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=74s)** So our AI may show something like this, that the medical record shows a brain MRI from this date that demonstrates hyperintensity in the infratentorial, juxtacortical, and periventricular white matter, which is noted to be consistent with multiple sclerosis.

**[01:28](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=88s)** And this confirms prior brain MRI findings suspicious for MS. And on the surface, this looks pretty reasonable, but the problem is that this is missing some key medical nuance.

**[01:38](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=98s)** Now, in a medical context, if I as a doctor say that something is suspicious, I'm implying that the patient doesn't already have a confirmed diagnosis. But in this case, the patient actually did have an existing diagnosis, and therefore, this is not just suspicious, it's confirmed, which means that this answer is actually wrong.

**[01:53](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=113s)** Now, this kind of mistake might happen every thousand cases or even every ten thousand cases. But if you're processing more than a hundred thousand cases every day, then that's a lot of mistakes that you need to pick up.

**[02:04](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=124s)** And the problem is, we just can't make mistakes like this. There are many organizations in US healthcare that are being sued right now for using AI automation inappropriately. So how do you identify and handle failure cases?

**[02:16](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=136s)** Well, the first thing you should consider is performing human reviews of AI outputs. At Anterior, we've built out an internal clinical team and created internal tooling to make this as easy and effective as possible.

**[02:27](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=147s)** So this is our review dashboard, which we've called Scalpel. And on the right-hand side here, we have all of the context that our reviewer needs surfaced in an accessible way without any scrolling required, so they can see the medical record, and they can also see the guideline.

**[02:41](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=161s)** And then on the left-hand side, we have the question that we're answering and the required context, and this empowers our reviewers to review a high number of questions very quickly.

**[02:49](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=169s)** So continuing our example from before, we can ask our reviewers to add a critique saying why this is wrong and label it as incorrect, and then save that into our system.

**[02:59](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=179s)** And one thing we can do with these critiques, which are a statement of what's wrong, is we can generate ground truths, which are a statement, a description of what the correct answer is.

**[03:08](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=188s)** So using that critique and the original answer, we can then generate these ground truths, and we can use those ground truths in offline evaluations, which I'll talk about shortly.

**[03:18](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=198s)** But there's a problem with human reviews, and it's the following. Let's say we've created an MVP. We have our first customer, and we're making around a thousand medical decisions per day.

**[03:27](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=207s)** Well, we want to know how we're doing, so let's say we'll review half of those cases to give us a good estimate.

**[03:33](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=213s)** Um, now reviewing half of those means five hundred re-- human reviews per day. And if every clinician on our team can re-- do about a hundred reviews per day, that means we need five clinicians to do all of these reviews.

**[03:43](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=223s)** And that's okay. That can work. But the problem is when we go beyond MVP and we, you know, we start doing ten thousand medical decisions a day, to maintain the same percentage, we would now have to do five thousand human reviews every day.

**[03:55](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=235s)** So maintaining the same ratio, we now need fifty clinicians, and that's bigger than our entire company is at the moment. Okay, so what we might do is say, "Well, maybe let's, you know, review a smaller subset of cases.

**[04:06](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=246s)** Let's only review five percent." That gets us back down to five hundred human reviews a day, which can be done by five clinicians. But the problem comes as we scale even further.

**[04:15](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=255s)** Let's say we now grow to a hundred thousand medical decisions per day, which is still a very conservative number. Again, we're back at five thousand human reviews and fifty clinicians.

**[04:24](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=264s)** So the problem here is clear. This just doesn't scale. And we're left with these two questions, which is, firstly, which cases should we review? And secondly, of all the cases that we didn't review, what-- how did we perform?

**[04:38](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=278s)** So another component of this is offline eval datasets. And by offline here, I'm referring to datasets that we build that live outside of our product, and we can keep on running evals against them and getting scores.

**[04:49](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=289s)** So we can take the ground truth that we generated from our human reviews to build these datasets. And this can be helpful. We can define some gold standard datasets.

**[04:57](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=297s)** We can segment them by enterprise, by, uh, specific medical type, medical conditions, you know, tough questions, complex cases, ambiguous outcomes. And we can plot those performances over time. We can use them for iterating our, our AI pipelines against, and, and it's helpful.

**[05:11](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=311s)** But the problem is that if you wait until new edge cases are represented in this dataset, which you're building kind of downstream of actually giving this to the customer, it could be too late.

**[05:21](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=321s)** So relying only on offline evals is playing with fire. Um, and the input space for medical records is huge. There's very high heterogeneity. So at scale, you're continually going to see new edge cases that you need to identify and respond to.

**[05:38](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=338s)** And the solution for that, for these two problems, is real-time reference-free evaluation system. So reference-free, also known as label-free, means that you evaluate before you know the true outcome, i.e., before you have done a human review.

**[05:52](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=352s)** And that enables the system to be real time. It enables you to respond to issues immediately as they arise.

**[05:59](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=359s)** So we saw we had these two questions: Which cases should we review? And how did we do on the cases that we couldn't do a human review on?

**[06:07](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=367s)** Well, a great starting point here is using an LLM-as-judge. The way this works is the following. So we have our inputs, they go into our LLM pipeline that we're evaluating, and it gives some kind of outputs.

**[06:16](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=376s)** We then feed that output into an LLM-as-judge along with a scoring system. And this scoring system can be many different things. It could be, uh, how helpful is the output?

**[06:26](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=386s)** How concise is the output? Is the tone of the output on brand? It could be how confident are we that the output is correct? If our, if our output is a binary or a multi-class classification, we can give that confidence level.

**[06:38](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=398s)** So in our case at Anterior, we do have a binary output. Our generated output is either approval, that we think this treatment should be approved, or it's an escalation for review.

**[06:47](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=407s)** And we can take that, we can put that into our reference-free out-- evals, which could be an LLM-as-judge, but can also be other methods, such as confidence estimation using logic-based methods.

**[06:57](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=417s)** And using those methods, either alone or in combination, we can then give an output. And in our case, we use it to give us a confidence grading. How confident are we that our LLM outputs from our actual pipeline here is correct?

**[07:10](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=430s)** We can go all the way from high confidence that it's correct, down to such low confidence that we actively think this is wrong. And then we can use that score and use a threshold to convert that into what the predicted correct output is.

**[07:21](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=441s)** So what do we think the, the right answer is? And these are two pieces of information that we can then use in different ways.

**[07:28](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=448s)** The first thing we can do is we can predict the estimated performance on all of the cases real-time as we're processing them. So we get our medical decisions coming in, we put them to our reference-free evals, and we get our predicted correct outputs.

**[07:40](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=460s)** We can then see across all of these cases, not just the ones that we're doing human reviews on, how do we think we performed? And that's useful because we can then respond to that, and we can feed that back to customers.

**[07:49](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=469s)** We can then take our cases where we did do human reviews, as well as reference-free evals, and we can compare those outputs. Based on that, we can compute an alignment and see how well is our system doing and how much can we trust it.

**[08:02](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=482s)** And another thing that we can do is we can take our confidence grading rather than our predicted outputs from our reference-free evals, and we can combine those with contextual factors, things like the cost of procedure, the risk of bias, the previous error rates, and we can use those to dynamically prioritize the order for cases.

**[08:18](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=498s)** So we can identify the most relevant cases with the highest probability of error to then prioritize those for human review.

**[08:26](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=506s)** And this creates this virtuous cycle where we can keep on using the human reviews to validate and improve our performance, and then we can prioritize cases dynamically and keep on feeding that back.

**[08:35](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=515s)** So our reference-free evals surface the cases, and then our human review determines accuracy. And we can keep on doing this in a process that's often described as validating the validator.

**[08:44](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=524s)** And over time, the number of edge cases that we've never seen before gets smaller and smaller, and our ability to detect them improves. And now we've built something that's really hard to replicate.

**[08:52](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=532s)** So while a competitor may be able to make a similar product, you can only build this system by processing high volumes of real data and going through a number of data-driven iterations.

**[09:01](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=541s)** And once we're confident in the performance of our system, we can then actually incorporate it into the pipeline itself. So now it looks like the following. We have our inputs, we pass it through our original pipeline, and we generate our outputs.

**[09:11](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=551s)** And we then pass it into our reference-free evals. And depending on what the reference-free eval output is, we can either give it back to the customer because we're confident in the response that we're giving, or we can decide to take a further action.

**[09:22](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=562s)** And this further action might be that we send it off to another LLM pipeline, perhaps with more expensive models. It might be that we want to do a human review internally and give it to an on-call clinician to review it and then return it to the customer.

**[09:33](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=573s)** Or it might be that we want to actually surface it into the customer's review dashboard so that their team can review it. But all together, this becomes a powerful mechanism for us to really ensure that our customer can trust the outputs that we're giving to them.

**[09:45](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=585s)** So what's the impact been for us at Anterior? How has this helped us? Well, the first thing it's enabled us to not do is to hire out an ever-expanding team of expert clinicians to review these cases.

**[09:55](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=595s)** One of our biggest competitors has hired over eight hundred nurses to perform reviews. Now, we haven't needed to do this. Instead, we're able to review tens of thousands of cases with a review team of less than ten clinical experts.

**[10:09](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=609s)** We've been able to achieve very strong alignment after several iterations between our AI and human reviews to a level that is comparable with the alignment we see between our human reviewers.

**[10:19](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=619s)** And we're now able to quickly identify and respond to errors. So using this example from earlier, we can quickly go from this incorrect answer to a correct answer. This means we're able to respond quickly and still meet customer SLAs around time expectations, and we can be confident in the results that we're returning to them.

**[10:35](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=635s)** And the ultimate impact of this is that we now have provably industry-leading performance at prior authorization, with an F1 score of nearly ninety-six percent in a recent study. And this has enabled us to gain customer trust, and beyond even customer trust, this has led customers to love our product.

**[10:52](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=652s)** In a recent case study, we saw that one of the nurses, after they were told they could keep on using Florence, our AI, said, "Thank God, we're the lucky ones."

**[11:02](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=662s)** So the principles that we followed for building our system and what we would recommend is firstly, make sure you build a system. You know, think big. Don't just use review data to, to audit your performance.

**[11:14](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=674s)** Use it to build, audit, and improve your auditing system, your evaluation system. The second thing is evaluating on live production data. Don't rely on offline evals. Identify problems immediately so that you can respond to them quickly.

**[11:27](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=687s)** And thirdly, get the best reviewers and empower them. Prioritize the quality of reviews over quantity, and build your own tooling if that helps you to move faster. This is how we built an evaluation system that gives real-time performance estimates, enabling us to respond, is accurate, that can scale to meet demand while maintaining a low cost, all powered

**[11:47](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=707s)** by a small, focused team of experts. And it's enabled us to go from our MVP to now serving customers and maintaining their trust at scale. And it's how we think you can too.

**[11:58](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=718s)** So thank you for your attention. Um, would love to talk more about this. If you have any thoughts or ideas, please reach out to me. My email here is, is [REDACTED:email_address].

**[12:05](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=725s)** And we're also hiring at the moment, so if you want to be at the cutting edge of LLM application in healthcare, then check out our open posts at anterior.com/company.

**[12:13](https://www.youtube.com/watch?v=cZ5ZJy19KMo&t=733s)** Thank you.
