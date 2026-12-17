---
title: "Build AI Systems for Discernment, Not Approval - Angel Ortmann Lee, Duolingo"
video_id: "CDqzWpwkSls"
url: "https://www.youtube.com/watch?v=CDqzWpwkSls"
upload_date: "2026-07-07"
date_precision: "exact"
duration: "25:53"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4381
---

# Build AI Systems for Discernment, Not Approval - Angel Ortmann Lee, Duolingo

[Watch on YouTube](https://www.youtube.com/watch?v=CDqzWpwkSls) · uploaded 2026-07-07 · 25:53 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/CDqzWpwkSls-build-ai-systems-discernment-not-approval))

## Transcript

**[00:00](https://www.youtube.com/watch?v=CDqzWpwkSls&t=0s)** Hello, my name is Angel Ortmann Lee, and I'm a software engineer at Duolingo. I work on security for the Duolingo English Test. Today's talk is The Human in Your Loop Isn't Thinking: Build AI Systems for Discernment, Not Approval.

**[00:15](https://www.youtube.com/watch?v=CDqzWpwkSls&t=15s)** So let's get started with some background. What is human-in-the-loop AI? Human-in-the-loop AI is a framework where a system or process is actively involving a human, uh, who is participating in the operation, supervision, or decision-making for an automated system.

**[00:31](https://www.youtube.com/watch?v=CDqzWpwkSls&t=31s)** Humans are involved because they're able to ensure the accuracy, safety, or ethical decision-making for that system. Uh, they are a piece of that decision-making where, uh, AI normally falls short.

**[00:43](https://www.youtube.com/watch?v=CDqzWpwkSls&t=43s)** You can kind of think of this as a linear process where a model provides some sort of output, and a human sees that and makes the decision.

**[00:52](https://www.youtube.com/watch?v=CDqzWpwkSls&t=52s)** Now, in the age of AI, trust is a big part of the conversation. Recently, as technology has developed, uh, a lot of things that used to be manual cognitive tasks are now part of technology, so no one really memorizes phone numbers anymore.

**[01:06](https://www.youtube.com/watch?v=CDqzWpwkSls&t=66s)** They're just sitting in our contacts list on our smartphones. When you're driving over somewhere, you just put the directions into your GPS, and you don't really think about the details of that route.

**[01:15](https://www.youtube.com/watch?v=CDqzWpwkSls&t=75s)** Instead, you just trust the GPS to come up with the optimal way for you. When you're searching something in the search engine, you used to look at the top results, and now as AI is becoming more increasingly integrated into our day-to-day life, you might be seeing some AI summaries at the top instead.

**[01:32](https://www.youtube.com/watch?v=CDqzWpwkSls&t=92s)** Here's an example of Googling, uh, COVID-19 symptoms, and you see that Gemini summary at the top. And instead of looking at the CDC website or the WHO website, you might actually look to that as your final answer to the question that you are asking to the search engine.

**[01:49](https://www.youtube.com/watch?v=CDqzWpwkSls&t=109s)** And as these pieces of AI are becoming more integrated into your day-to-day life in these atomic little things like searching for an answer or getting a result from an app, your trust of AI systems will increase and caution will decrease.

**[02:04](https://www.youtube.com/watch?v=CDqzWpwkSls&t=124s)** And this is something that's happening across all of society. A study at Wharton was looking exactly that. How is AI reshaping human reasoning, and what does it mean for us as we continue to use it day to day?

**[02:17](https://www.youtube.com/watch?v=CDqzWpwkSls&t=137s)** They've observed an interesting phenomenon called cognitive surrender, when a human forgoes deliberation and adopts AI output as their own with minimal scrutiny. They saw this in a study where humans were asked to look at reasoning exams, and they were given AI resources to answer those questions.

**[02:35](https://www.youtube.com/watch?v=CDqzWpwkSls&t=155s)** They realized that AI can either supplement or supplant a human's thinking, and the human might not even know it's happening. For example, for questions where the AI was right, the human performance increased by twenty-five percentage points, whereas when the AI was wrong, it decreased by fifteen.

**[02:53](https://www.youtube.com/watch?v=CDqzWpwkSls&t=173s)** This suggests that the humans were taking in that AI cognition and not really thinking critically about what that answer is, and instead using those answers as part of their own, uh, reasoning, uh, together with their human instinct and deliberate reasoning, amplifying those results.

**[03:13](https://www.youtube.com/watch?v=CDqzWpwkSls&t=193s)** Most interestingly, they saw that eighty percent of participants were an- accepting those AI answers even when it was wrong. So they were lowering that barrier to entry and just trusting the AI, uh, even if they weren't really critically examining the correctness of that result.

**[03:31](https://www.youtube.com/watch?v=CDqzWpwkSls&t=211s)** So at the Duolingo English Test, we wanted to look at the same thing, and we published some research titled When Machines Mislead. It was a case study on the English exam, specifically in AI-human interaction.

**[03:45](https://www.youtube.com/watch?v=CDqzWpwkSls&t=225s)** So for context, what is the DET? The DET is a high-stakes exam for-- that measures your English proficiency, and it's fully online and remotely pro- proctored. You can take it on your own machine in the comfort of your home, and it still provides high-quality results that six thousand programs worldwide are trusting day to day.

**[04:06](https://www.youtube.com/watch?v=CDqzWpwkSls&t=246s)** Uh, as you can imagine, with a fully online assessment, there are some interesting things that, uh, from a technological standpoint that have to happen to ensure good quality security.

**[04:16](https://www.youtube.com/watch?v=CDqzWpwkSls&t=256s)** This includes identity verification, a lockdown testing environment, as well as a variety of ways in which AI-assisted monitoring is happening to predict different types of cheating. Lastly, we have a final te- uh, round of, uh, scrutiny where we have human proctors review all of the video footage of the exam as well as all of those AI results.

**[04:40](https://www.youtube.com/watch?v=CDqzWpwkSls&t=280s)** Specifically for the study, we wanted to target one of our AI che- cheating detection, detection systems, which is copy-typing. Copy-typing is a form of cheating where you're writing down, uh, information that you're reading currently as opposed to something that you're thinking right now at this moment.

**[04:57](https://www.youtube.com/watch?v=CDqzWpwkSls&t=297s)** So as you can imagine, your typing patterns differ when you're transcribing versus composing, and this is something that our custom model is measuring. It's looking at anomalies in keystroke patterns, and it's flagging them for, uh, sessions that are unusual.

**[05:13](https://www.youtube.com/watch?v=CDqzWpwkSls&t=313s)** So our model is highly conservative, and so we're prioritizing fairness for our test takers. Uh, so this is not a very common flag. However, when humans are-- human proctors are taking a look at these, they're well trained to, um, properly examine those segments and see if this is a flag.

**[05:34](https://www.youtube.com/watch?v=CDqzWpwkSls&t=334s)** So for our experiment, we wanted to answer the question: Would a skilled reviewer catch a false alarm, or would they just rubber-stamp it? So we know that our proctors are highly accurate at detecting various forms of cheating.

**[05:46](https://www.youtube.com/watch?v=CDqzWpwkSls&t=346s)** We wanted to see specifically if we give them a fake signal, how well would they be able to discern that this is a totally legit session? The way we did that is by selecting sessions that had no cheating whatsoever.

**[05:59](https://www.youtube.com/watch?v=CDqzWpwkSls&t=359s)** They were totally okay, and we made it look like they have this AI signal that says, "Hey, check if there's copy-typing behaviors present at a specific moment." We presented them to the proctors as part of their normal workflow.

**[06:14](https://www.youtube.com/watch?v=CDqzWpwkSls&t=374s)** They thought it was just another session that they were taking a look at, um, and this did not impact our test takers in any way. The results were quite interesting.

**[06:23](https://www.youtube.com/watch?v=CDqzWpwkSls&t=383s)** So we found that despite the fact that our human reviewers are consistently scoring above 90% on their accuracy calibration metrics, they actually accepted 50% of these fake signals, meaning they were falsely accusing people of cheating half the, half the time.

**[06:41](https://www.youtube.com/watch?v=CDqzWpwkSls&t=401s)** And this coin flip rate is something that is a strong suggestion of automation bias. This means that they're deferring their judgment to AI, uh, without giving a second thought to whether or not that there's evidence to corroborate this, and if this is a true, uh, cheating session.

**[07:00](https://www.youtube.com/watch?v=CDqzWpwkSls&t=420s)** Uh, again, to reiterate, these were not sessions that were actually going to our test takers. These were historical sessions, so there was no impact to our customers. However, this is something that was definitely very alarming to the team because in a high-stakes exam where these results are going to influence college admissions and visa decisions, this is not

**[07:20](https://www.youtube.com/watch?v=CDqzWpwkSls&t=440s)** something that we can take, uh, we can just accept. We knew that the problem was not the model. Our model has a 1% false positive rate, and also these were sessions that were negatively predicted.

**[07:32](https://www.youtube.com/watch?v=CDqzWpwkSls&t=452s)** We knew that our problem was not the people. Our people are highly skilled and very experienced with detecting cheating, so we wanted to take a look at the interface, and that's where we targeted our solution.

**[07:44](https://www.youtube.com/watch?v=CDqzWpwkSls&t=464s)** So we decided to take a look, a look at the human-AI interaction loop. Specifically, our proctors are given a series of guidelines about how to interact with the system that they have, and we wanted to just update that proctoring guideline to emphasize two things.

**[08:00](https://www.youtube.com/watch?v=CDqzWpwkSls&t=480s)** First, the AI signal is just a preliminary alert. They're the final decision-maker. And second, when they're making that decision, they must find independent evidence in the video footage before upholding a flag.

**[08:12](https://www.youtube.com/watch?v=CDqzWpwkSls&t=492s)** This simple copy change led a 21% increase in rejection rates, meaning that from 50%, uh, only half of se- sessions that were rejected, uh, the majority, 71%, were now determined to be totally okay.

**[08:29](https://www.youtube.com/watch?v=CDqzWpwkSls&t=509s)** And this is really good because it is more closely matching, uh, sessions in production.

**[08:36](https://www.youtube.com/watch?v=CDqzWpwkSls&t=516s)** And for an engineer, this means that we didn't have to tweak the model, and we didn't have to tweak, uh, the UI in some way. We simply had to take a look at the copy change, and this really changed the way that people were interfacing with that AI result.

**[08:51](https://www.youtube.com/watch?v=CDqzWpwkSls&t=531s)** So what are the implications of this? As an AI engineer, your interaction loop determines how effective your AI system is and also what you can learn from it. The way that you measure efficacy and the way that you can...

**[09:07](https://www.youtube.com/watch?v=CDqzWpwkSls&t=547s)** uh, and the data that you collect from that to then drive your next iteration are really important. Earlier, we talked about the, uh, human-in-the-a- human-in-the-loop AI as a linear interaction where a model goes to a human, goes to a decision.

**[09:23](https://www.youtube.com/watch?v=CDqzWpwkSls&t=563s)** However, in reality, that process isn't linear, it's cyclical. Models y- provide some sort of output that goes into an interaction, that goes into a human behavior, which yields data for your evals and then later on your model.

**[09:38](https://www.youtube.com/watch?v=CDqzWpwkSls&t=578s)** You can't really change the way a human behaves unless you are that human, but what you can do is tweak that interaction such that it can elicit different results from that human behavior.

**[09:48](https://www.youtube.com/watch?v=CDqzWpwkSls&t=588s)** And that data is golden. It leads to better analytics, model improvements, and future iterations, including your next generation of your model or maybe some different product.

**[10:00](https://www.youtube.com/watch?v=CDqzWpwkSls&t=600s)** Now, zeroing in on that interaction por- portion, we can look at how to evaluate your system. Ask yourself the question, "How can I measure and improve the efficacy of my AI system?"

**[10:11](https://www.youtube.com/watch?v=CDqzWpwkSls&t=611s)** Looking at structured interactions that were designed intentionally, you can see that those interactions yield good data that are labeled signals that can then become training data and evals for a better model.

**[10:24](https://www.youtube.com/watch?v=CDqzWpwkSls&t=624s)** And that is a flywheel that compounds. As you have the better model, you can have better data that then, uh, has better interactions with your human, which then continues to cycle.

**[10:34](https://www.youtube.com/watch?v=CDqzWpwkSls&t=634s)** Think of your structured interactions as a system property that specifically yields high-quality data. That high-quality data is unlocking meaningful insights and quicker development iterations. You're not gonna be spending, uh, days cleaning your data or trying to find useful insights.

**[10:51](https://www.youtube.com/watch?v=CDqzWpwkSls&t=651s)** Instead, you're gonna have structured data that is directly impacting your next iteration loop.

**[10:58](https://www.youtube.com/watch?v=CDqzWpwkSls&t=658s)** And this is a compounding effect, uh, and it's cyclical. If you are not being intentional with that design, you can get stuck in a vicious cycle where your model is making confident calls, and because your in- interface is not actually, uh, eliciting that deliberation from a human, they just end up rubber-stamping it, and that positive signal is

**[11:19](https://www.youtube.com/watch?v=CDqzWpwkSls&t=679s)** logged as truth. So over time, your model becomes more confident, and the human is not encouraged to think further, so they continue to defer to the AI, and the AI becomes the person in the driving seat.

**[11:31](https://www.youtube.com/watch?v=CDqzWpwkSls&t=691s)** Uh, instead, what you want is a virtuous cycle. Uh, if you have an interface that forces independent judgment, uh, this allows the human to really think critically about the decisions they're making and have real disagreements surface.

**[11:44](https://www.youtube.com/watch?v=CDqzWpwkSls&t=704s)** That means that you have true positive and negative labels that are honest and get logged to then continue to have model improvements that are targeting exactly where the model goes wrong.

**[11:56](https://www.youtube.com/watch?v=CDqzWpwkSls&t=716s)** So let's take a look at some examples.

**[11:59](https://www.youtube.com/watch?v=CDqzWpwkSls&t=719s)** For example, we have other cheating flags that are driven by AI. As an example, we have headphone detection. On the left, you can see, uh, a bad pattern that we had where we were saying, "Hey, the model detected headphones at this moment."

**[12:14](https://www.youtube.com/watch?v=CDqzWpwkSls&t=734s)** Can you flag it here? And it was just asking a simple yes or no question. We realized that there's actually two questions hidden in this single, uh, single CTA.

**[12:25](https://www.youtube.com/watch?v=CDqzWpwkSls&t=745s)** Uh, one, we're asking, "Headphones were detected. Is that true or false?" Uh, did the model correctly predict that at this video segment there are some set of pixels that look like headphones?

**[12:37](https://www.youtube.com/watch?v=CDqzWpwkSls&t=757s)** And secondly, are we applying a flag that this person had a violation for i- not correctly using headphones at this moment? Why is this important? For example, if there's somebody who has a hearing aid, that means that the model correctly predicted that there are headphones or earbuds detected.

**[12:56](https://www.youtube.com/watch?v=CDqzWpwkSls&t=776s)** Uh, that is a true signal. However, we don't actually want to penalize this person for wearing, uh, hearing aids, so we don't want to flag them for a violation.

**[13:06](https://www.youtube.com/watch?v=CDqzWpwkSls&t=786s)** Previously, as to not falsely accuse somebody of cheating, we would select no, but that would be a bad signal to give to our model. So breaking this up into two pieces is really important because we actually get more data and it's better quality, and we're not harming the model in the long run.

**[13:23](https://www.youtube.com/watch?v=CDqzWpwkSls&t=803s)** Another example is a writing tutor. On the left here, you see a pattern where the interaction's overwhelming, and on the right, delightful. So this is an example of me talking to an LLM.

**[13:36](https://www.youtube.com/watch?v=CDqzWpwkSls&t=816s)** I asked it to o- act as a writing tutor and provide feedback for a passage that I wrote. The passage was specifically written as if it was a English-language learner, so it had a few mistakes or awkward sentences.

**[13:48](https://www.youtube.com/watch?v=CDqzWpwkSls&t=828s)** It was a relatively brief paragraph, and instead, uh, this LLM decided to give me 400 lines of text and, uh, it was very overwhelming and hard to parse. Uh, first it decided to praise me, then give some sort of feedback, and then completely rewrite my passage even though I never asked it to.

**[14:07](https://www.youtube.com/watch?v=CDqzWpwkSls&t=847s)** The feedback was not direct. It was hard to tie feedback to specific parts of the input, and it was so large that it would be difficult to actually improve your writing through this sort of inter- interaction.

**[14:20](https://www.youtube.com/watch?v=CDqzWpwkSls&t=860s)** And most importantly, this did not feel natural. If you were to send an email to your friend saying, "Hey, can you take a look at this thing that I wrote?"

**[14:28](https://www.youtube.com/watch?v=CDqzWpwkSls&t=868s)** You would not expect them to send you an essay double the length telling you all the things that you did right and wrong and then also give you a whole new version.

**[14:35](https://www.youtube.com/watch?v=CDqzWpwkSls&t=875s)** Instead, you would probably want it to look something like this. Here you have a screenshot of a Duolingo-style writing tutor where the text is directly marked up. Uh, the green is simpl- uh, signifying that this is something that was good and also providing some sort of feedback when you hover over it.

**[14:53](https://www.youtube.com/watch?v=CDqzWpwkSls&t=893s)** Yellow signifying something is awkward or a little bit off, and red being direct mistakes. When you hover over all of these markups, you can get direct, actionable feedback that's concise, and you can accept the suggestions in line.

**[15:07](https://www.youtube.com/watch?v=CDqzWpwkSls&t=907s)** Most importantly, all the feedback is directly tied to a portion of text. This is more closely mimicking human behavior. Specifically, like in an academic setting, if you are handing your essay to a classmate, you would expect feedback in line as they mark up your text rather than an essay back.

**[15:26](https://www.youtube.com/watch?v=CDqzWpwkSls&t=926s)** This is useful because over time, if you get these sorts of feedback points, you can improve m- uh, in incremental steps in your writing, and this is really important for surfacing the exact same AI output.

**[15:41](https://www.youtube.com/watch?v=CDqzWpwkSls&t=941s)** Lastly, and probably most applicably to an engineering audience, is a coding agent. Now, there are a lot of coaching... coding agents out there, and there's a lot of different UIs.

**[15:51](https://www.youtube.com/watch?v=CDqzWpwkSls&t=951s)** People have their personal preferences. But I've seen that there's two patterns that a lot of, uh, out-of-the-box coding agents are falling into. So one pattern is that if you ask it to do something, it's gonna touch a lot of files and give you a giant diff, basically doing the thing that you requested all in one go.

**[16:09](https://www.youtube.com/watch?v=CDqzWpwkSls&t=969s)** This leads you probably to approve all the changes and then take a look at them maybe on GitHub, uh, so that you can see all the things that it did.

**[16:18](https://www.youtube.com/watch?v=CDqzWpwkSls&t=978s)** Another approach is that it will ping you a notification every single time it's changing some sort of file or function, and you have to keep clicking yes, yes, yes just so that you can get to the result.

**[16:30](https://www.youtube.com/watch?v=CDqzWpwkSls&t=990s)** Either way, in both of these cases, you're just becoming a rubber stamp. You're accepting all of the changes and then you're taking a look at them all in one go and debugging later.

**[16:40](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1000s)** Anything that went wrong is your responsibility to then identify, fix, re-prompt, or do manually. And it's not a very delightful experience. Instead, you probably want a coding agent that acts like a junior developer.

**[16:54](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1014s)** You wouldn't want a junior developer to come onto your team and just be like, "Oh, sure, I can do that," and disappear for a day and then give you a 1,000-line PR.

**[17:03](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1023s)** You also probably don't want a junior dev who's asking you a question every five minutes at your desk. Instead, you want someone who's able to plan, ask good questions, and document those design decisions, giving you a good spec and breaking up their PRs in meaningful and reviewable ways.

**[17:20](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1040s)** This means that it's delightful for you as a mentor or, in this case, uh, a developer who is partnering with a coding agent to experience things in a way that is easily reviewable.

**[17:33](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1053s)** You can highlight assumptions and maybe answer questions about them and you can easily see, uh, a plan and the things that... the decisions that it's making before things go wrong.

**[17:44](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1064s)** Also, the steps are manageable and you're not being pinged too many times.

**[17:50](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1070s)** And then going a little bit into the data of... side of this, if you have a agentic co- coder and it's leading an interaction where a developer is encouraged to just quickly skim everything and not really discern, this means that you're just collecting these, uh, binary signals of accepted and rejected, usually skewing towards accepted, and, uh, that

**[18:11](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1091s)** doesn't really give you that much information because it's just on some coding block. Instead, if an agent is acting as a partner with a developer steering, you can get rich data because it's structured specifically around different parts of the development cycle, and it's capturing nuanced and structured decisions about the different parts of, uh, the tasks that it's

**[18:32](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1112s)** doing. For example, it can look at assumptions that were bad, the trade-offs that it made, stylistic preferences, and approaches that the developer is taking. And all of those pieces of data can then continue to make your experience as a s- like, as your AI system, coding system better.

**[18:51](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1131s)** So let's look at some design principles. First, you can engineer the reasoning. Think about what reasoning pattern do you want to elicit from a human, and how does your interface a ch- challenge that?

**[19:03](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1143s)** So if you have a system that is specifically optimizing for independent judgment, reframe your system to think of the human as an investigator, not just a validator. Don't just give a, "Hey, is this looking good?"

**[19:16](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1156s)** But instead, have it be a more thoughtful, engaged effort.

**[19:21](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1161s)** Surfacing assumptions is something that's very valuable when you care about, a lot about the quality, uh, of a long-running task. If the model is stating them earlier on and asking for a sign-off, you can prevent any future miscommunication or having to go back and fix certain assumptions.

**[19:37](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1177s)** Weighing trade-offs is also very important because very often, um, an LLM might give you some sort of option, and it thinks it's best without having to actually weigh the different op- uh, the different, uh, trade-offs, the design decisions that it's making in the background.

**[19:52](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1192s)** Presenting those options and the reasoning for why allows the user to continue to be in control over the output, and they can opine earlier on so that they can get the thing that they actually want.

**[20:05](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1205s)** Lastly, for sustained attention, you want to build in friction exactly where the stakes are high. If you want the person to slow down and think deliberately, friction is your friend, which leads us to the next principle, to match the friction to the stakes.

**[20:19](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1219s)** In a high-stakes ex- uh, example like ours, where the Duolingo English Test really matters, uh, for people and their livelihood, we want our human reviewers to be deliberately slow and very thoughtful with the decisions that they make.

**[20:33](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1233s)** This means that we want to be adding review gates that are well structured and friction so they can slow down and think about these things so that they can never become a rubber stamp.

**[20:43](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1243s)** You want these people, the people to slow down, and you want the output to remain high quality. You don't want noise, and you want clarity. So this means that you have to be actively thinking about what friction, um, like, what speed bumps do you want to put along the road, and how and what checkpoints.

**[21:02](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1262s)** For systems where you have low oversight, for example, something delightful where you're just chatting with an AI, you want to make sure that it's relatively frictionless. Your design has to optimize for a happy, someone who's happy with that output and doesn't really feel like there's a lot of stopping points or scenarios where it's kind of difficult to

**[21:25](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1285s)** interact with the system. Instead, you want it to be absolutely seamless.

**[21:31](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1291s)** Next principle is every interaction is already a label. Instead of having to select a portion of your data and have human annotators, um, get you a better, cleaner data set, you can kind of already start thinking about that specific interaction piece as already providing you labels and signals for your next iteration.

**[21:53](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1313s)** So if the agent plan was approved or a suggestion was accepted, this means that you did something right and your output matched the intent of the user. However, if the output was modified or a recommendation was overridden, that probably signifies something bad.

**[22:08](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1328s)** However, a lot of systems don't really capture that diff, and the model falls short because what you get on that decision is a yes or no, and the human clicked yes, then manually went in and changed something or erased it completely.

**[22:23](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1343s)** If you don't capture that diff, which could be something f- the A- the AI falling short or maybe completely being wrong, you actually capture a false signal that then can pollute your data sets.

**[22:35](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1355s)** Instead, think about how can you measure that diff.

**[22:39](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1359s)** Lastly, there are also questions that a human might be asking, for example, explanations or follow-ups, and this could mean that the human has a low trust in the system or there was something wrong with the AI.

**[22:51](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1371s)** Uh, so take a look at the kind of questions that are being asked and what sentiment they have.

**[22:58](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1378s)** Another principle is to stop asking how to evaluate the model. Instead of building your system and then being like, "Hey, what kind of data can I capture to see if this is good?"

**[23:09](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1389s)** Proactively think about what defines success for your AI system. Think about how you can be measuring that with concrete metrics and what data will you need to improve the system from the start.

**[23:21](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1401s)** Those decisions will be informing the way you design that interaction such that you can ensure that you have the hard evidence for that next step. Every interaction should be helping the user to teach them how to improve the system and be a partner with the AI.

**[23:40](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1420s)** This leads me to my final point, which is all of those things are leading you to engineer that interaction. There are different ways to engineer that interaction, which I've covered briefly, but some of the principles are this.

**[23:53](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1433s)** First, you can have structured inputs and outputs. That way you don't just have vibes or giant walls of text. Instead, you have specifics. You can think of this in terms of forms that the user is filling out, structured output in forms of tables, markup UIs, for example, that, uh, writing tutor or maybe it's a design thing where

**[24:13](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1453s)** you can highlight specific elements. All of those ways are having targeted interactions between the human and the AI, ensuring a better result. Next, highlighting that, uh, those assumptions. If you are having assumptions being made by the model, if you surface them proactively and ask if it's legit, that's gonna save you some tokens down the line so that

**[24:33](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1473s)** the human is not having to fix or argue or correct with the, correct the model output. Instead, it's being proactive and h- having those things that are core, uh, pieces of information that are gonna inform later decisions.

**[24:48](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1488s)** Next is building in friction and review gates. That deliberate slowing down so that you can have good quality thought and dec- uh, re- required for good quality decision-making and good quality data is all important because if you're bringing in that friction and review gates, people are going to start thinking clearly as if it's really their own thing

**[25:10](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1510s)** rather than just something that AI is sup- uh, supplanting.

**[25:14](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1514s)** Lastly, collecting explicit feedback is really important because as we've covered, every one of those interactions is a piece of data, so all of those signals are going into your next generation of the model, and collecting explicit feedback, not just a thumbs up, thumbs down, but instead feedback at the correct touchpoint, uh, with the correct amount of nuance

**[25:36](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1536s)** is something that can really drive improvements directly.

**[25:41](https://www.youtube.com/watch?v=CDqzWpwkSls&t=1541s)** So yes, uh, you should be designing for discernment. Sometimes the fix is not a better model or more oversight. It's just engineering the interaction itself. Thank you.
