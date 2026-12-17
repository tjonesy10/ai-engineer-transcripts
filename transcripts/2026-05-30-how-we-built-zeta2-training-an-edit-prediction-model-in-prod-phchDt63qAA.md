---
title: "How We Built Zeta2: Training an Edit Prediction Model in Production — Ben Kunkle, Zed"
video_id: "phchDt63qAA"
url: "https://www.youtube.com/watch?v=phchDt63qAA"
upload_date: "2026-05-30"
date_precision: "exact"
duration: "10:50"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1766
---

# How We Built Zeta2: Training an Edit Prediction Model in Production — Ben Kunkle, Zed

[Watch on YouTube](https://www.youtube.com/watch?v=phchDt63qAA) · uploaded 2026-05-30 · 10:50 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/phchDt63qAA-we-built-zeta2-training-edit-prediction-model))

## Transcript

**[00:00](https://www.youtube.com/watch?v=phchDt63qAA&t=0s)** [on hold music] I'm Ben Kunkle.

**[00:15](https://www.youtube.com/watch?v=phchDt63qAA&t=15s)** I'm the edit predictions lead at Zed. Um, we recently announced our models Zeta 2, and this is how we trained it. I'm gonna go through a lot. This is obviously a pretty short talk, so I'm gonna try and leave enough time for questions at the end.

**[00:27](https://www.youtube.com/watch?v=phchDt63qAA&t=27s)** But it's... If you're not familiar with training models, uh, it's gonna be a bit of a whirlwind tour. So if you're not familiar with edit prediction, it's essentially giving the model a region of code around the cursor, asking them to predict the next edit that you're gonna make.

**[00:41](https://www.youtube.com/watch?v=phchDt63qAA&t=41s)** We give it various data in, such as your recent edits, your cursor position, the type definitions and variable definitions or, of things around your cursor, as well as diagnostics, errors, et cetera.

**[00:52](https://www.youtube.com/watch?v=phchDt63qAA&t=52s)** It also needs to be very fast 'cause it runs on every keystroke, and so it's ideal for a small specialized model, fine-tuned. It can do this task and this task only.

**[01:02](https://www.youtube.com/watch?v=phchDt63qAA&t=62s)** Um, so that's what we've, we've done. So the pipeline, in essence, is taking these opt-in production data. Uh, this works really well 'cause it's snapshots, so all of that data that we have collected, related, like related types and definitions and et cetera, all of that gets captured, and then we're able to turn that into training data.

**[01:23](https://www.youtube.com/watch?v=phchDt63qAA&t=83s)** In order to do that, we use a process called distillation, where we take a frontier model, we give it all of that input, and we say, "What prediction would you make?"

**[01:31](https://www.youtube.com/watch?v=phchDt63qAA&t=91s)** This is a pretty difficult process as it turns out. Even though the frontier models are pretty smart, if you ask them 100,000 times, they're gonna give you 100,001 answers, right?

**[01:41](https://www.youtube.com/watch?v=phchDt63qAA&t=101s)** And so there's a bunch of problems there that we've had to like finely tune the prompt that we're giving that frontier model in order to get good things out.

**[01:51](https://www.youtube.com/watch?v=phchDt63qAA&t=111s)** One of the things we've done to try and get better, um, predictions to train off of is we run some offline or static evaluations. So, uh, we have some heuristics for, you know, is it just undoing what you just typed?

**[02:06](https://www.youtube.com/watch?v=phchDt63qAA&t=126s)** Is it ignoring that editable region boundary that we've given it, et cetera. And if it does, then we send it to another frontier model with a similar prompt like, "Hey, it failed in this way.

**[02:18](https://www.youtube.com/watch?v=phchDt63qAA&t=138s)** Can you fix it?" And so that, we call that the repair step, and then once we've repaired the bad predictions, then we can essentially turn what the teacher made into the expected output of the student model, or Zeta 2.

**[02:36](https://www.youtube.com/watch?v=phchDt63qAA&t=156s)** Um, up until that point is reusable across experiments. So this is stuff that we can cache. We can train multiple experiments on top of that by turning what the, uh, frontier model predicted into the format that we want the experiment to output.

**[02:53](https://www.youtube.com/watch?v=phchDt63qAA&t=173s)** And so that's the next piece, is this prompt formatting. This is experiment specific, i.e., are we including diagnostics this time? Are we not? How much of the edit history are we including?

**[03:04](https://www.youtube.com/watch?v=phchDt63qAA&t=184s)** Those are the kinds of experiments we're running. And so we'll turn what the teacher gave us into the prompt to, uh, distill and train our student model, and then we'll f- we'll do our, uh, final set of offline evaluations.

**[03:21](https://www.youtube.com/watch?v=phchDt63qAA&t=201s)** Um, the nice part about this whole process, we've designed it in such a way that it's all JSONL where a single line has a giant JSON object. These files get huge.

**[03:31](https://www.youtube.com/watch?v=phchDt63qAA&t=211s)** Um, but each stage just adds some more fields to it or moves some fields around, so it's a very like, uh, fluid and dynamic process. Um, we're generally doing 100,000 examples to train a model.

**[03:46](https://www.youtube.com/watch?v=phchDt63qAA&t=226s)** Like that's our peak. For the smaller experiments, we'll cut it down lower to 10 to 50K range.

**[03:53](https://www.youtube.com/watch?v=phchDt63qAA&t=233s)** Um, one interesting thing that we're trying right now is to use what we call settled data, which is the idea that eventually the user writes the answer, right? When you request a prediction as you're typing, eventually you're going to like write the code in the way that you wanted it.

**[04:11](https://www.youtube.com/watch?v=phchDt63qAA&t=251s)** And so we can wait, given that we're the editor, we can just wait until you stop editing that editable region that we gave the model, snapshot it and save it, um, and then use that to inform our training.

**[04:25](https://www.youtube.com/watch?v=phchDt63qAA&t=265s)** Uh, this is actually, this is very noisy because by waiting on the edit region to settle, you could change your mind. You could have an agent come in and rewrite it completely.

**[04:37](https://www.youtube.com/watch?v=phchDt63qAA&t=277s)** It could be completely different from what it looked like when the prediction was made. So what was maybe a reasonable prediction, it no longer looks reasonable. So we need some way to filter that out.

**[04:49](https://www.youtube.com/watch?v=phchDt63qAA&t=289s)** One way that we can do that is by having, generating 10 of the teacher predictions and seeing if any of them are close using like a Levenshtein s- distance type of thing.

**[05:01](https://www.youtube.com/watch?v=phchDt63qAA&t=301s)** See if any of those are close to the settled state, and if they are, we know a couple of things. We know it's predictable and that it's not noisy and, you know, completely different than what the input was, right?

**[05:14](https://www.youtube.com/watch?v=phchDt63qAA&t=314s)** 'Cause we're giving the same input that we gave for the original prediction for this new prediction. Um, that turns out to be quite expensive. For 100,000 examples, you're then doing, you know, a million frontier model requests.

**[05:29](https://www.youtube.com/watch?v=phchDt63qAA&t=329s)** That is prohibitively expensive. Fortunately, given that we've now trained models using the original teacher predictions, uh, our student models, or Zeta 2, is approaching the teacher in terms of quality of prediction.

**[05:43](https://www.youtube.com/watch?v=phchDt63qAA&t=343s)** So instead of running the teacher, we can run our student checkpoint or something 50 times. That costs us basically nothing, and we can s- do the same process, see if any of them are close to the settled region using Levenshtein or something similar.

**[05:59](https://www.youtube.com/watch?v=phchDt63qAA&t=359s)** Um- This gives ideal training examples, right? 'Cause there's a, by looking at the range of distance to the settled state, there's a region that are super far away, we can be confident that that's just noise.

**[06:14](https://www.youtube.com/watch?v=phchDt63qAA&t=374s)** There's a con- there's a region that's super close, that's like, it's super obvious what you're gonna be doing, right? You, you typed function add a+. It's obviously b, right?

**[06:27](https://www.youtube.com/watch?v=phchDt63qAA&t=387s)** Um, but then there's this interesting section in the middle where it's almost. That's like the ideal, what we want in our training examples. For example, the stuff that's past the training data cutoff of our student model.

**[06:42](https://www.youtube.com/watch?v=phchDt63qAA&t=402s)** So new functions, et cetera, that it's never seen before that you actually wanted, and that's gonna show up in these new training examples that we can then, um, train off of.

**[06:52](https://www.youtube.com/watch?v=phchDt63qAA&t=412s)** We generally don't train off of the actual settled state, just because it's still noisy, but we can train off of, you know, what was closest to the settled state.

**[07:03](https://www.youtube.com/watch?v=phchDt63qAA&t=423s)** So to run those offline evals, we're running on a held-out test set, um, just making sure we're not training the model on the same stuff we're testing it on.

**[07:13](https://www.youtube.com/watch?v=phchDt63qAA&t=433s)** Um, delta chrF is our Levenshtein. Essentially it does a, like, N-gram comparison of various sizes of N. Um, and then we're tracking this reversal ratio, reversals being it's undoing exactly what you just typed.

**[07:28](https://www.youtube.com/watch?v=phchDt63qAA&t=448s)** Um, then we can also look at kept rate in production. Uh, we're gen- when we're evaling, we're generally running against three teacher predictions, 'cause a lot of these have no one right answer.

**[07:40](https://www.youtube.com/watch?v=phchDt63qAA&t=460s)** And so by generating three distinct answers that were all generated by a frontier model, we can be pretty sure that if it's close to one of those, it's a pretty good prediction.

**[07:54](https://www.youtube.com/watch?v=phchDt63qAA&t=474s)** So for our experiments, um, this is the training and production part of it. Uh, those evals that we have, um, don't necessarily correlate to what users actually want in their editor.

**[08:08](https://www.youtube.com/watch?v=phchDt63qAA&t=488s)** And so we have this page set up of our experiments. These are the two that are live right now. You can see over here, we've got this one being sampled at 15%, and that's gonna get the rest of production traffic.

**[08:22](https://www.youtube.com/watch?v=phchDt63qAA&t=502s)** And so we have a dashboard that I can't show you of the acceptance rate, latency, all of that kinda stuff for these experiments. But this is a page that we created so that we can, you know, once we've deployed it, set it to 15% of traffic, set it to 20, make it our, our live running model.

**[08:40](https://www.youtube.com/watch?v=phchDt63qAA&t=520s)** Um, so this v0211 Seed-Coder, this is what we released as Zeta 2, uh, last week.

**[08:48](https://www.youtube.com/watch?v=phchDt63qAA&t=528s)** Um, and so yeah, like I said, we have these dashboards for, um, the acceptance rate. Uh, we're trying new diagnostics right now, which is kept rate and diagnostic error counts, essentially comparing, for kept rate, comparing, um, what was the original text after the prediction, and then that settled state, and see how many characters between the prediction and

**[09:14](https://www.youtube.com/watch?v=phchDt63qAA&t=554s)** the settled state were kept. Um, for diagnostic error counts, it's pretty much exactly what you'd think. We snapshot how many errors there are before the prediction, how many there are after, and then we're then trying to use that to judge the quality of the model.

**[09:27](https://www.youtube.com/watch?v=phchDt63qAA&t=567s)** So that's it. I... There was a lot. Happy to answer, uh, questions. I think we have five or eight minutes left, so yeah.

**[09:37](https://www.youtube.com/watch?v=phchDt63qAA&t=577s)** Uh, you said it was very noisy to determine, like, the settled state. Are there any signals that you can share that you use, like a, like Git commit, for example, or-

**[09:43](https://www.youtube.com/watch?v=phchDt63qAA&t=583s)** Sorry, what was the algorithm?

**[09:45](https://www.youtube.com/watch?v=phchDt63qAA&t=585s)** Uh, so like you said that, uh, determining the settled state, like when the user has, is satisfied with that block-

**[09:51](https://www.youtube.com/watch?v=phchDt63qAA&t=591s)** Mm-hmm

**[09:51](https://www.youtube.com/watch?v=phchDt63qAA&t=591s)** ... of code, for example, is very noisy. Are there any particular signals that you can use already that are useful, like for example, they Git committed something?

**[09:59](https://www.youtube.com/watch?v=phchDt63qAA&t=599s)** Sure, yeah.

**[10:00](https://www.youtube.com/watch?v=phchDt63qAA&t=600s)** Do you, do you look at any of that stuff?

**[10:00](https://www.youtube.com/watch?v=phchDt63qAA&t=600s)** Um, so we don't look at the Git commit. We could, but, uh, right now we just do, like, you stop editing that area for 10 seconds.

**[10:09](https://www.youtube.com/watch?v=phchDt63qAA&t=609s)** Gotcha.

**[10:09](https://www.youtube.com/watch?v=phchDt63qAA&t=609s)** And that, that serves as a rough enough heuristic that-

**[10:12](https://www.youtube.com/watch?v=phchDt63qAA&t=612s)** Okay

**[10:12](https://www.youtube.com/watch?v=phchDt63qAA&t=612s)** ... um, so it's only in the cases where you are, like, consistently editing that location for longer, um, without pausing for 10 seconds that we wouldn't snapshot it.

**[10:23](https://www.youtube.com/watch?v=phchDt63qAA&t=623s)** Gotcha.

**[10:24](https://www.youtube.com/watch?v=phchDt63qAA&t=624s)** Um, yeah. Any other questions? All right. I guess you guys get your time back. [laughs] Thank you for coming. [audience applauding] [outro music]
