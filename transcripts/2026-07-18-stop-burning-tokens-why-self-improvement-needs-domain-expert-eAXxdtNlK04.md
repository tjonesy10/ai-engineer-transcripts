---
title: "Stop Burning Tokens: Why self-improvement needs domain expertise first - Annabell Schäfer, Langfuse"
video_id: "eAXxdtNlK04"
url: "https://www.youtube.com/watch?v=eAXxdtNlK04"
upload_date: "2026-07-18"
date_precision: "exact"
duration: "17:39"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3419
---

# Stop Burning Tokens: Why self-improvement needs domain expertise first - Annabell Schäfer, Langfuse

[Watch on YouTube](https://www.youtube.com/watch?v=eAXxdtNlK04) · uploaded 2026-07-18 · 17:39 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/eAXxdtNlK04-stop-burning-tokens-why-self-improvement-needs))

## Transcript

**[00:00](https://www.youtube.com/watch?v=eAXxdtNlK04&t=0s)** Hi, everyone. My name is Annabell. I'm a growth engineer at Langfuse, and we're the largest open source observability and evaluation platform for your AI system. And today, I'm gonna share about how you should stop burning your tokens and why you should start building in domain expertise early in into your loop design, but also into your overall, um,

**[00:18](https://www.youtube.com/watch?v=eAXxdtNlK04&t=18s)** application design, uh, to make sure you're continuously improving and updating your application.

**[00:24](https://www.youtube.com/watch?v=eAXxdtNlK04&t=24s)** It is June 2026, and the whole internet is about, uh, loops right now. So we have Boris Cherny saying he doesn't write any prompts anymore. He has loops, and Peter Steinberger being like, "You should be designing loops and not prompt your agents."

**[00:37](https://www.youtube.com/watch?v=eAXxdtNlK04&t=37s)** And I mean, the whole Karpathy autoresearch and auto-improvement topic blew up earlier this year already. But all of them are coming a little bit from the devel-developer perspective and, um, coding is one for, for good reason, one of the cases where this whole, um,

**[00:53](https://www.youtube.com/watch?v=eAXxdtNlK04&t=53s)** automatically reaching a goal, uh, worked quite well because they've always had, uh, at least one, um, target function that was qui-quite clear, and this was, uh, does the code compile or not?

**[01:02](https://www.youtube.com/watch?v=eAXxdtNlK04&t=62s)** And of course, just because code compiles doesn't mean it's great and doesn't mean, um, that all the features are exactly how you wanted them, but you at least know that you shipped something that worked.

**[01:11](https://www.youtube.com/watch?v=eAXxdtNlK04&t=71s)** And of course, this was then expanded over time to, to expand this target function. But essentially, it's, uh, does it work or does it not? In all other fields, and especially if you're building AI applications for some kind of domains like medicinal compliance or healthcare or all kinds of chatbots, these target functions are, uh, not nearly as

**[01:33](https://www.youtube.com/watch?v=eAXxdtNlK04&t=93s)** clear. And a target that you give an agent is actually also always incomplete. So, um, you might initially think that you're trying to head down here, uh, but actually, your optimized end destination is up there.

**[01:45](https://www.youtube.com/watch?v=eAXxdtNlK04&t=105s)** And to get there and to understand this takes quite some time and to figure this out. And it's... Yeah, it's just inherently a, a difficult problem, especially if you're in a field where a clear yes or no, like does the code compile, um, doesn't really, uh, cut it.

**[02:00](https://www.youtube.com/watch?v=eAXxdtNlK04&t=120s)** So it is very difficult, but at the same time, we at Langfuse see that the teams who are investing heavily here in the middle, so, uh, making sure they capture what they actually want to work, so the target function, uh, and build this out and make sure they have good evaluators that are evaluating this, are the

**[02:15](https://www.youtube.com/watch?v=eAXxdtNlK04&t=135s)** ones who manage to continuously upgrade and improve their application over time, and also ship with confidence. Because if you know, um, it's working as you intend it to, uh, then you can also sleep, um, well at night in case you push a code change.

**[02:28](https://www.youtube.com/watch?v=eAXxdtNlK04&t=148s)** Okay. So now we know it's super important, and you should be doing it, but at the same kind, uh, time, it's almost impossible to actually, uh, get it right.

**[02:37](https://www.youtube.com/watch?v=eAXxdtNlK04&t=157s)** Uh, so we were setting out and wondering, "What's the clearest cut target function we can find, um, for an agent to use?" And also, if you run an auto optimization on it, uh, what can we learn about the role of target functions from, from running it on it?

**[02:51](https://www.youtube.com/watch?v=eAXxdtNlK04&t=171s)** And the clearest cut target function we could find was a single label classification task that has a, has a very clear cut yes or no. So for example, let's say we have an item to categorize.

**[03:01](https://www.youtube.com/watch?v=eAXxdtNlK04&t=181s)** There's a true label, for example, oh, it's an order, and then we have a set of available labels, order, complaint, inquiry, and our classifier then assigns, um, one label, and you can very clearly say, is the true label equal to the predicted label?

**[03:13](https://www.youtube.com/watch?v=eAXxdtNlK04&t=193s)** And if yes, um, then this one is right, and the next one might be wrong. And overall, you can calculate, uh, an accuracy value and get a very clear signal from here.

**[03:23](https://www.youtube.com/watch?v=eAXxdtNlK04&t=203s)** So we put this target function together with an agent and also with an optimizer, and how this minimal loop looked like, I'm gonna share with you now. So here's our minimal self-optimization loop.

**[03:36](https://www.youtube.com/watch?v=eAXxdtNlK04&t=216s)** Up there in the first two rows, we can see our target function. In our case, we opted for classified, um, arXiv papers. So it's a set of papers that based on their primary, um, uh, based on their title and abstract, uh, got a primary label from the author, um, to categorize it for the other, uh, people in

**[03:54](https://www.youtube.com/watch?v=eAXxdtNlK04&t=234s)** research. And, um, yeah, we're gonna, uh... We have the, the ground truth here, and we have it in 200, um, items in a fit dataset, 100 in a validate dataset, and 300 in a test dataset, um, just to also make sure we're not overfitting.

**[04:07](https://www.youtube.com/watch?v=eAXxdtNlK04&t=247s)** Then we have our agent, which is more or less just a, a simple prompt, um, based on GPT-5.4-Nano, because we wanted to see how a, a very small and cheap model performs on the auto-improvement, because the good ones actually got really, really good but also very expensive, um, over time.

**[04:23](https://www.youtube.com/watch?v=eAXxdtNlK04&t=263s)** And we have this flat list of labels, and then we have our optimization process that runs through, uh, Claude Code, uh, leveraging Claude Opus 4.8, so one of the frontier models, and it proposes the prompt updates and has this context reference, the GPT-5.4 prompting guide, as well as a task MD that is describing the loop.

**[04:40](https://www.youtube.com/watch?v=eAXxdtNlK04&t=280s)** Looking a little bit closer on how this looks like, here we can see our target function, in this case, especially our, uh, fit dataset, uh, within Langfuse. So we see an input column where the title and the abstracts are inside, as well as an expected output column, so what kind of, uh, label should be applied.

**[04:56](https://www.youtube.com/watch?v=eAXxdtNlK04&t=296s)** And, um, on the, those three different datasets, the, the idea is on the fit dataset, you run it, you look for the errors and especially error clusters, and, um, Opus should then formulate hypothesis for prompt updates.

**[05:09](https://www.youtube.com/watch?v=eAXxdtNlK04&t=309s)** In the validation set, uh, we then check if those prompt updates actually also generalize to unseen data. And then finally, when we're, like, reaching a plateau or our stopping criteria, um, then, uh, we're running it on a test set to see how well we actually, um, generalize for untouched data that was not part of the training process.

**[05:28](https://www.youtube.com/watch?v=eAXxdtNlK04&t=328s)** Our base prompt is a very flat list of labels and just a simple task, classify this paper with a label. Um, of course, if, uh, if we would write the prompt, we would probably add some prose, how to think about it and all of this, but we just wanted to see what happens if we use the very

**[05:42](https://www.youtube.com/watch?v=eAXxdtNlK04&t=342s)** base version, um, of this prompt, uh, and how the, the system is dealing with it.

**[05:48](https://www.youtube.com/watch?v=eAXxdtNlK04&t=348s)** And our leap, uh, loop- Is a step-by-step instructed, uh, loop, um, done through a task, uh, markdown file. Uh, so the overall idea of the loop is first you run the base prompt on the fit and then the validate set to get, like, a baseline accuracy.

**[06:02](https://www.youtube.com/watch?v=eAXxdtNlK04&t=362s)** You score it per item and overall. Then on the fit dataset, you do this error analysis. So you really look into what kind of categories frequently are done right, what kind of, um, uh, item pairs are maybe often confused, and also what's then the, uh, underlying abstract and title, um, belonging to it so we can maybe find

**[06:20](https://www.youtube.com/watch?v=eAXxdtNlK04&t=380s)** patterns there. Then the, uh, then Claude, um, proposes an update, uh, for the biggest error category and pr- publishes a new prompt change, and then reruns and only ac- um, accepts if this, uh, also improves on the validation set.

**[06:34](https://www.youtube.com/watch?v=eAXxdtNlK04&t=394s)** And we have two stopping criteria, either it's 15 runs, uh, completed or we have 92% accuracy reached. And as soon as this is happening or, um, it stops for some other reason, then we perform a final, uh, run on a test dataset to see it.

**[06:48](https://www.youtube.com/watch?v=eAXxdtNlK04&t=408s)** So yeah, here on the right you can see all of this is described in a markdown. We point at the datasets and we not even give it the test dataset link, um, so it, uh, will not look into it before we want it to.

**[07:00](https://www.youtube.com/watch?v=eAXxdtNlK04&t=420s)** So what happened? Um, yeah, I mean, overall we can see here that there's a, a tendency to increase, uh, but also we can see that, um, yeah, we reached a 15% uptick, uh, from our baseline, which is actually quite solid.

**[07:12](https://www.youtube.com/watch?v=eAXxdtNlK04&t=432s)** And the first run, uh, ended at, uh, 68, uh, percent accuracy. And on our fourth, fourth iteration, um, we went, uh, all the way to 83%, which then also afterwards, um, plateaued a bit.

**[07:25](https://www.youtube.com/watch?v=eAXxdtNlK04&t=445s)** Overall it kept this level around 80% and we're wondering, okay, actually we wanted the perfect clear-cut target function. Uh, but then looking deeper into the data and how those labels are chosen, uh, we realized, okay, there's, um, some creative freedom for the authors to choose what kind of label they want.

**[07:42](https://www.youtube.com/watch?v=eAXxdtNlK04&t=462s)** Uh, so even though our description might make sense, uh, they might have chosen in that moment, uh, that they actually wanna go for a different label and that's, uh, then also of course not, uh, recorded in here.

**[07:52](https://www.youtube.com/watch?v=eAXxdtNlK04&t=472s)** And we also saw this, uh, improvement then generalized to the, um, test dataset on a, yeah, to 80.2%. Um, so the generalization was also on the 300, uh, item unseen data, um, quite good and, uh, in a way that you could say, "Okay, this actually worked."

**[08:10](https://www.youtube.com/watch?v=eAXxdtNlK04&t=490s)** And, um, the most interesting thing, uh, we thought is that the first iteration immediately gained 10% and then it was only a little bit movement. So, uh, it somehow got a lot of information from this very first run already and made a, made a big uptick, uh, that we can, can see here, um, up until the, yeah,

**[08:27](https://www.youtube.com/watch?v=eAXxdtNlK04&t=507s)** very close to the final result also. And we, um, wanted to look closer into what it actually did here. So here we can see on the left side the, um, flat label list prompt.

**[08:37](https://www.youtube.com/watch?v=eAXxdtNlK04&t=517s)** Uh, so here on the left, again, a screenshot from our platform where we, we managed the prompt and on the right side we can see what happened. So the very first thing it, um, added is a general classification approach.

**[08:50](https://www.youtube.com/watch?v=eAXxdtNlK04&t=530s)** So how should the model think about, um, the behavior of, uh, choosing one of these labels? So when-- W- what's, what's the main goal of doing so? Then there's some information on how to decide between two very similar classes and then also some, um, related confused patterns.

**[09:07](https://www.youtube.com/watch?v=eAXxdtNlK04&t=547s)** So it's, uh, basically telling it, um, when to choose which and under which conditions and how to go about it, and to rather go for the more specific label than for the more broad label, because there's some implicit nesting in the label structure as well.

**[09:21](https://www.youtube.com/watch?v=eAXxdtNlK04&t=561s)** And then it also added some, um, examples for the, the item pairs that it, um, yeah, frequently missed or frequently misclassified. So this is what, uh, we can see here.

**[09:32](https://www.youtube.com/watch?v=eAXxdtNlK04&t=572s)** Uh, so overall the approach was, um, improvement loop, added rules and examples. And, uh, I would've probably, I was surprised, I would've probably, um, spontaneously added descriptions to the labels.

**[09:42](https://www.youtube.com/watch?v=eAXxdtNlK04&t=582s)** Uh, but the prompting guide or the model together with the prompting guide, um, decided that actually the right approach is here and I mean it worked. So, uh, I'm not gonna, gonna interfere here.

**[09:53](https://www.youtube.com/watch?v=eAXxdtNlK04&t=593s)** Um, yeah. What we wanted to dive deeper a bit more then is what actually happened in this one 10% uptick, uh, that we have. So let me remove myself a little bit because we need the bottom right corner.

**[10:05](https://www.youtube.com/watch?v=eAXxdtNlK04&t=605s)** So this is the, um, the reasoning step that Claude Opus 4.8 took, uh, in this one jump from 68% to 78%. And what we can see here is that it has a very clear, "Okay, we have 64 errors.

**[10:18](https://www.youtube.com/watch?v=eAXxdtNlK04&t=618s)** These are the dominating patterns. These are some number one answer sink, and this is the biggest confusion." So also what are the two labels that are most frequently confused and where there's, like, um, issues coming up.

**[10:30](https://www.youtube.com/watch?v=eAXxdtNlK04&t=630s)** And then it's forming a hypothesis and saying, "Okay, this loop will extract, uh, exactly address, uh, this pattern." So it got a very clear cut, um, clearly quantifiable and reliable failure mode, uh, because they were just wrong, uh, on a yes/no, right/wrong basis.

**[10:47](https://www.youtube.com/watch?v=eAXxdtNlK04&t=647s)** Um, they also had, it had a lot of data to look at. We had a 200 item, um, fit dataset, which probably in most real cases, um, yeah, it takes some time to get there and to also, like, make sure that it was only 10 labels, so each of them got covered, like, um, enough times that, that

**[11:04](https://www.youtube.com/watch?v=eAXxdtNlK04&t=664s)** it can get a signal from it. Um, yeah, and like this it could form a data-backed, uh, hypothesis and ended up, uh, returning a 10% gain on the first, uh, run.

**[11:14](https://www.youtube.com/watch?v=eAXxdtNlK04&t=674s)** And then, I mean, it was a bit of movement and we also found a better version then, uh, but the biggest jump was, uh, just the very first one from a very clear-cut signal.

**[11:21](https://www.youtube.com/watch?v=eAXxdtNlK04&t=681s)** We could have probably stopped there and already have very good baseline.

**[11:27](https://www.youtube.com/watch?v=eAXxdtNlK04&t=687s)** So, um, given this right/wrong high signal feedback works really, really well on this classification test, but also knowing that this is not, um, the case for all others, like there's barely any deterministic yes/no target functions.

**[11:39](https://www.youtube.com/watch?v=eAXxdtNlK04&t=699s)** In most cases you will run it this time and next time you get a different, um, next time you run the same evaluator you get a different answer from the same kind of evaluation r- you ran.

**[11:50](https://www.youtube.com/watch?v=eAXxdtNlK04&t=710s)** Um, just because, yeah, LLM-as-a-judge is also non-deterministic. We were wondering how can we translate this right, wrong, high signal feedback into other applications? So how can we try to shape this in a way it also works for your, um, vertical domain expert AI agent or for your, uh, automation of requirements extraction in medical device, um, compliance or

**[12:12](https://www.youtube.com/watch?v=eAXxdtNlK04&t=732s)** whatever your use case might be. And, um, for this, um, we overall see the approach working that, um, while the market for, for good reason likes those, um, evaluators like correctness or helpfulness or hallucination, which like early in the days, um, were, were a good, um, thing to go for.

**[12:32](https://www.youtube.com/watch?v=eAXxdtNlK04&t=752s)** Um, this is actually if you're trying to, um, im- auto-improve against this, a rather low signal, especially also because it's, uh, put on a, often on a scale out of like between zero and ones, one and 10, one and five.

**[12:45](https://www.youtube.com/watch?v=eAXxdtNlK04&t=765s)** And for this to really work properly, you need to define each of those numbers. What does it mean? In which context would you need which number? Uh, which kind of criteria need to be met?

**[12:54](https://www.youtube.com/watch?v=eAXxdtNlK04&t=774s)** Uh, but this is most of the time also not done, so it's just choosing a number between zero and one, and, um, depending on the, uh, context, it might just, uh, totally change perspective and is therefore a rather low signal and also probably inconsistent, um, across runs.

**[13:09](https://www.youtube.com/watch?v=eAXxdtNlK04&t=789s)** What we see, uh, working instead is, uh, really looking into, um, what are the quality criteria that you want to work, uh, for your application. So what does good mean?

**[13:20](https://www.youtube.com/watch?v=eAXxdtNlK04&t=800s)** Uh, so for example, instead of correctness, the answer is based on a knowledge base, yes/no. So for example, if there's a snippet about internal information in the answer, and you can check, is it actually also in the retieve- retrieved context we did in the previous step?

**[13:34](https://www.youtube.com/watch?v=eAXxdtNlK04&t=814s)** Or also, if you're frequently struggling with cor- using your correct brand voice, you could look into, okay, um, is it this time correct? Did we make sure that our name was written correctly?

**[13:45](https://www.youtube.com/watch?v=eAXxdtNlK04&t=825s)** I've also seen companies that have English names that are checking for, did we not accidentally translate our name to Spanish? Things like this. And also, um, uh, one thing that works well because it's also this categorization, yes/no, is maybe some known failure mode.

**[14:01](https://www.youtube.com/watch?v=eAXxdtNlK04&t=841s)** So which out of these five types of failures, uh, happened here, and, um, can you categorize it? And these are only a few examples. Um, we usually see that these are created by looking into the data, understanding what good means, what are the things that are important to you and especially to your domain experts, and creating these

**[14:21](https://www.youtube.com/watch?v=eAXxdtNlK04&t=861s)** high signal, um, feedback loops. Um, because if you can't do code compiles, you need to wrap your head a little bit differently around, um, what is good and what is not.

**[14:31](https://www.youtube.com/watch?v=eAXxdtNlK04&t=871s)** So, um, this is the one side. The other part is, of course, um, the volume that you need. We had a, like, uh, luckily we could have used thousands of examples.

**[14:39](https://www.youtube.com/watch?v=eAXxdtNlK04&t=879s)** There's so many papers out there. Uh, we opted for like 200 train, 100, uh, validate, um, 300 test, um, just because we wanted to see that it properly generalizes.

**[14:48](https://www.youtube.com/watch?v=eAXxdtNlK04&t=888s)** Um, but we made the experience that this already go- gave back a lot of, um, high signal feedback. Um, so depending on the complexity of your application and the steps in there, of course it might differ.

**[14:58](https://www.youtube.com/watch?v=eAXxdtNlK04&t=898s)** Um, but having the volume there and having the high signal feedback, um, loops are the foundation. So how do you get there? So the most important thing we see is working with your experts.

**[15:08](https://www.youtube.com/watch?v=eAXxdtNlK04&t=908s)** And this is like repeated advice and everyone's saying it and everyone's saying, "Talk to your customers." Um, but here it's something you can actually start to encode the domain expertise into very concrete examples.

**[15:21](https://www.youtube.com/watch?v=eAXxdtNlK04&t=921s)** So use them to create examples. What should come out of it? Look at those samples run, sample runs together with them and also ask, "Okay, but why is it like this here and here, um, the other way?"

**[15:31](https://www.youtube.com/watch?v=eAXxdtNlK04&t=931s)** Uh, because like this, you can often also get information out of them that they implicitly think is clear and also, um, really understand, um, how the decisions are taken there and like this identify failure modes of your application and also define what good m- means because you probably need both, and then use them to find these high

**[15:48](https://www.youtube.com/watch?v=eAXxdtNlK04&t=948s)** signal evaluators. Then, um, as soon as you have this baseline and, um, you might hit production, um, review this data and don't review it only with your coding agents but review it as a human.

**[15:59](https://www.youtube.com/watch?v=eAXxdtNlK04&t=959s)** Look through it, understand like what is the, the scope initially and, um, uh, what is then being done with this application. This can shift over time. The failure modes can change.

**[16:11](https://www.youtube.com/watch?v=eAXxdtNlK04&t=971s)** Um, people might try to do other things and its potential for feature, um, expansion and to really understand how the system works and fails in production, um, is necessary to, to cover the typical failure modes and catch them, uh, before your customers do.

**[16:26](https://www.youtube.com/watch?v=eAXxdtNlK04&t=986s)** And then, um, finally, um, think about the whole thing as a system that generalizes. So you're trying to build up examples that are res- representative of what you might want to hit, uh, in production at some point.

**[16:38](https://www.youtube.com/watch?v=eAXxdtNlK04&t=998s)** And, um, for this to properly generalize, you need to, uh, bake in mechanisms for validation. Uh, so like in traditional machine learning context, um, the validation approach is actually quite typical.

**[16:49](https://www.youtube.com/watch?v=eAXxdtNlK04&t=1009s)** So people, um, all the time make sure that they're actually validating if, uh, things don't overfit. And, um, this combined with like a real mechanism, combined with like the instructions in your loop and giving the system an escape hatch instead of having it work for hours and hours, uh, hitting a wall and, uh, burning tokens, um, yeah,

**[17:09](https://www.youtube.com/watch?v=eAXxdtNlK04&t=1029s)** are very important levers, um, to actually, uh, make sure that you're not, um, just burning tokens but actually looping towards, um, a system where a human and your agent together collaborate on an improving system.

**[17:23](https://www.youtube.com/watch?v=eAXxdtNlK04&t=1043s)** Perfect. Thank you so much for, uh, listening to me. I'm very excited that you took the time and if you want to know more about Langfuse and also how we think about these topics, you can find more on langfuse.com and I'm super excited to meet some of you at some point in person.
