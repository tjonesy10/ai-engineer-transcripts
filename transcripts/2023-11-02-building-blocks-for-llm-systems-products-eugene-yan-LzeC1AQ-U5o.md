---
title: "Building Blocks for LLM Systems & Products: Eugene Yan"
video_id: "LzeC1AQ-U5o"
url: "https://www.youtube.com/watch?v=LzeC1AQ-U5o"
upload_date: "2023-11-02"
date_precision: "exact"
duration: "17:24"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3056
---

# Building Blocks for LLM Systems & Products: Eugene Yan

[Watch on YouTube](https://www.youtube.com/watch?v=LzeC1AQ-U5o) · uploaded 2023-11-02 · 17:24 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/LzeC1AQ-U5o-building-blocks-llm-systems-products))

## Transcript

**[00:00](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=0s)** [upbeat music] Thank you.

**[00:15](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=15s)** Thank you, everyone. Um, I'm Eugene Yan, and today I want to share with you about some building blocks for LLM systems and products. Like many of you here, I'm trying to figure out how to effectively use these LLMs in production.

**[00:29](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=29s)** So a few months ago, to clarify my thinking, I wrote some patterns about building LLM systems and products, and the community seemed to like it. There's Jason asking for this to be seminar.

**[00:39](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=39s)** So here you go, Jason. [laughs] Today, I'm going to focus on four of those patterns. Evaluations, retrieval-augmented generation, guardrails, and collecting feedback.

**[00:50](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=50s)** All the slides will be made available after this talk, so I ask you to just focus. Buckle up, hang on tight, because we'll be going really fast. [laughs] All right, let's start with evals, or what I really consider the foundation of it all.

**[01:05](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=65s)** Why do we need evals? Well, evals help us understand if our prompt engineering, our retrieval augmentation, or our fine-tuning, is it doing anything at all, right? Consider eval-driven develop, uh, development, where evals guide how you build your system and product.

**[01:19](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=79s)** We can also think of evals as test cases, right? Where we run these evals before deploying any new changes. It makes us feel safe. And finally, if managers at OpenAI take the time to write evals or give feedback on them, you know it's pretty important.

**[01:38](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=98s)** But building evals is hard. Here are some things I've seen folk trip, trip up on. Um, firstly, we don't have a consistent approach to evals. If you think about more conventional machine learning, regression, we have root mean square error, classification, precision and recall, even ranking, nDCG.

**[01:54](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=114s)** All these metrics are f- pretty straightforward, and there's usually only one way to compute them. But what about for LLMs? Well, we have this benchmark whereby we write a prompt, there's a multiple choice question, we evaluate the model's ability to get it right.

**[02:07](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=127s)** MMLU is a example that's widely used, where it assesses LLMs on knowledge and reasoning ability, you know, computer science questions, math, US history, et cetera. But there's no consistent way to run MMLU.

**[02:20](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=140s)** Less than a week ago, Arvind and Sayash from Princeton, "Evaluating LLMs is a minefield." They ask, "Are we assessing prompt sensitivity? Are, are we assessing the LLM, or are we assessing our prompt to get the LLM to give us what we want?"

**[02:35](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=155s)** On the same day, Anthropic noted that the simple MCQ may not be as simple as it seems. Simple formatting ch- changes, such as different parentheses, lead to different changes in accuracy.

**[02:46](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=166s)** And no one is-- There's no consistent way to do it, to do this. As a result, it makes it really difficult to compare models based on these academic benchmarks.

**[02:55](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=175s)** Now, speaking of academic benchmarks, we may have outgrown some of them. For example, this task of summarization. On the top, you see the human evaluation scores on the reference summaries, and on the bottom, you see the evaluation scores for the automated summaries.

**[03:10](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=190s)** You don't have to go through all the numbers there, but the point is that all the numbers on the bottom are already higher than the numbers on top. Here's another one that's more recent on the XSum dataset, extreme summarization, where you see that all the human evaluation scores are lower than InstructGPT.

**[03:27](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=207s)** That-- And that's not even GPT-4. Now, finally, with all these benchmarks being so easily available, we sometimes forget to ask ourselves, "Hey, is it a fit for our task?"

**[03:37](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=217s)** If you think about it, does MMLU really apply to your task? Maybe if you are building a college-level chatbot, right? But here's Linus reminding us that we should be measuring our apps on our tasks and not just rely on academic evals.

**[03:54](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=234s)** So how do we do evals? Well, I think as an industry, we are still figuring it out. Bar pointed out it's the number one challenge out there, and we, we hear so many people talking about evals.

**[04:02](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=242s)** I think there are some tenets emerging. Firstly, I think we should build evals for a specific task, and it's okay to start small. It may seem daunting, but it's okay to start small.

**[04:12](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=252s)** How small? Well, here's Teknium. You know, he releases a lot of open source, uh, models. He starts with an eval set of forty questions for his domain expert task.

**[04:21](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=261s)** Forty evals. That's all it takes, and it can go very far. Second, we should try to simplify the task as much as we can. You know, while LLMs are very flexible, I think we have better chance if we try to make it more specific.

**[04:34](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=274s)** For example, if you're using an LLM for content moderation task, you can fall back to simple precision and recall. How often is it catching toxicity? How often is it catching bias?

**[04:43](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=283s)** How often is it catching hallucination? Next, if it's something broader like writing SQL or extracting JSON, you know, you can try to run the SQL and see if it returns the expected result.

**[04:54](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=294s)** That's very deterministic. Or you can check the extracted JSON keys and check if the JSON keys and the values match what you expect. These are still fairly easy to evaluate because we have expected answers.

**[05:07](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=307s)** But if your task is more open-ended, such as dialogue, you may have to rely on a strong LLM to evaluate the output. However, this can be really expensive. Here's Jerry saying, you know, sixty evals, GPT-4, it costs him a lot.

**[05:21](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=321s)** Finally, even if you have automated evals, I think we shouldn't discount the value of eyeballing the output. Here's Jonathan from Mosaic. I don't believe that any of these evals capture what we care about.

**[05:33](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=333s)** They have a prompt to generate games for a [REDACTED:age] and a [REDACTED:age], and it was more effective for them to actually just eyeball the output as it trains through all the epochs.

**[05:44](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=344s)** Okay. That's it for evals. Now, retrieval-augmented generation. I don't think I have to convince you all here why we need retrieval-augmented generation, but, you know, it lets us add knowledge to our model as input context where we don't have to rely solely on the model's knowledge.

**[05:59](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=359s)** And second, it's far more practical, right? It's cheaper and more precise than continuously fine-tuning to add new knowledge.

**[06:06](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=366s)** But retrieving the right documents is really hard. Nonetheless, we have great speakers, Jerry and Anton, sharing about this topic tomorrow, so I won't go into the challenges of retrieval here.

**[06:16](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=376s)** Instead, I'd like to focus on the LLM side of things, right? And discuss some of the challenges that remain even if we have retrieval-augmented generation. The first of all is that LLMs can't really see all the documents you retrieve.

**[06:30](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=390s)** Here's an interesting experiment, right? The task is retrieval-augmented question answering, you know, historical queries on Google and hand-annotated answers from Wikipedia. As part of the context, they provide twenty documents.

**[06:42](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=402s)** Each of these documents are at most one hundred tokens long, so that means two thousand tokens maximum. And one of these documents contain the answer, and the rest are simply distractors.

**[06:52](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=412s)** So the question they had was this: How would the position of the document containing the answer affect question answering? Now, some of you may have seen this before. Don't spoil it for the rest.

**[07:03](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=423s)** If the answer is in the first retrieved document, accuracies, accuracy is the highest. If it's in the last, accuracy is decent.

**[07:12](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=432s)** But if it's somewhere in the middle, it's actually worse accuracy than having no retrieval-augmented generation. So what does this mean? It means that even if context window sizes are growing, we shouldn't allow our retrieval to get ba- get worse, right?

**[07:30](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=450s)** Getting the most relevant documents to rank highly still matters, regardless of how big the context size is. And also, even if the answer is in the context and in the top position, accuracy is only seventy-five percent.

**[07:44](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=464s)** So that means even with perfect retrieval, you can still expect some mistakes.

**[07:49](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=469s)** Now, another gotcha is that LLMs can't really tell if the retrieved context is irrelevant. Here's a simple example. So here's, here are twenty top sci-fi movies, and you can think of these as movies that I like.

**[08:03](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=483s)** And I ask the LLM if I would like Twilight. So for folks not familiar with Twilight, you know, it's romantic fantasy, girl, vampire, werewolf, something like that. [laughing] [chuckles]

**[08:14](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=494s)** But I, I think I've never watched it before, so... [laughing]

**[08:17](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=497s)** But I have a really important instruction. If it doesn't think I would like Twilight because I've watched all these sci-fi movies, it should reply with not applicable. And this is pretty important in recommendations.

**[08:28](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=508s)** We don't wanna make bad recommendations. So here's what happened. First, it notes that Twilight is a different genre and not, not quite sci-fi, which is fantastic, right?

**[08:39](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=519s)** But then it suggests E.T. because of interspecies relationships. [laughing]

**[08:44](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=524s)** Um, I mean, I'm, I'm not sure how I feel about that. Uh. [laughing]

**[08:51](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=531s)** Yeah. I mean, how would you feel if you got this for a movie recommendation? The, the point is, these LLMs are so fine-tuned to be helpful, and it's really smart.

**[09:00](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=540s)** And they try their best to give an answer, but sometimes it's really hard to get them to say that something is not relevant, especially something that's fuzzy like this, right?

**[09:09](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=549s)** So how do we best address these limitations in RAG? Well, I think that there are a lot of great ideas in the field of information retrieval. Search and recommendations have been trying to figure out how to show the most relevant documents on top, and I think it worked really well.

**[09:23](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=563s)** And there's a lot that we can learn from them. Second, LLMs may not know that a retrieved document is irrelevant, right? I think it helps to include a threshold to exclude irrelevant documents.

**[09:34](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=574s)** So in the Twi- Twilight and sci-fi movie example, I bet we could do something like just measuring item distance between those two, and if it's too far, we don't go to the next step.

**[09:44](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=584s)** Next, guardrails. So guardrails are really important in production. We wanna make sure we, what we deploy is safe. What's safe? We can look at OpenAI's moderation API, hate, harassment, self-harm, all that good stuff.

**[09:58](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=598s)** But another thing that I also think about a lot is guardrails on factual consistency, or we call that hallucinations. I think it's really important so that you don't have trust bust- trust-busting experiences.

**[10:10](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=610s)** You can also think of these as evals for hallucination.

**[10:13](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=613s)** Fortunately [chuckles] or unfortunately, the field of summarization has been trying to tackle this for a very long time, and we can take a leaf from their playbook. So one approach to this is via the natural language inference task.

**[10:27](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=627s)** In a nutshell, given a premise and a hypothesis, we classify if the hypothesis is true or false. So given a premise, John likes all fruits, the hypothesis that John likes apples is true, therefore it's entailment.

**[10:39](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=639s)** Because there's not enough information to confirm if John eats apples daily, it's neutral. And finally, John dislikes apple is clearly false, therefore contradiction. Do you see how we can apply this to document summarization?

**[10:53](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=653s)** The premise is the document, and this hypothesis is the summary, and it just works. Now, when doing this though, it helps to apply at the sentence instead of the entire document level.

**[11:05](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=665s)** So in this example here, the last sentence in the summary is incorrect. So if we run the NLI task on the entire document and summary, it's gonna say that the entire summary is correct.

**[11:15](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=675s)** But if you run it at a sentence level, it's able to tell you that the last sentence in the summary is incorrect, and they include a, a really nice ablation study, right, where they inc- they check the granularity of the document.

**[11:27](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=687s)** As we got finer and finer from document to paragraph to sentence, the accuracy of detecting factual inconsistency goes up. That's pretty amazing. Now, another approach is sampling, right? And here's an example from ChatGPT.

**[11:41](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=701s)** Given an input document, we generate a summary multiple times. Now, we check if those summaries are similar to each other, n-gram overlap, BERTScore, et cetera. The assumption is that if the summaries are very different, it's probably means that they're not grounded on the context document and therefore likely hallucinating.

**[11:59](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=719s)** But if they're quite similar, you can s- you can assume that they are grounded effectively and therefore factual. And the final approach is asking a strong LLM. You know, conceptually it's simple.

**[12:09](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=729s)** Given an input document and summary, they get the LLM to return a summary score, and this LLM has to be pretty strong, and we have seen that strong LLMs are actually quite expensive.

**[12:18](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=738s)** Um, but in the case of factual consistency, I've seen similar, simple, simpler methods outperform LLM-basi- based approaches at a far lower cost. So try to keep things simple if you can.

**[12:32](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=752s)** Okay, now to close the loop, let's touch briefly about collecting feedback, and I'm gonna need audience, audience help here. So why is collecting feedback important? Because we want to understand what our customers like and don't like.

**[12:45](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=765s)** And then the magic thing here is that collecting feedback helps you build your evals and fine-tuning data set. New models come and go every day, but your evals and fine-tuning data set, that's your transferable asset that you can always use.

**[13:00](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=780s)** So, but collecting feedback from users is not as easy as it seems. So explicit feedback can be sparse. Sparse means very low in number, and explicit feedback is feedback we ask users for.

**[13:10](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=790s)** So here's a quick thought experiment. How many of you here use ChatGPT? Okay, I see a lot of you. How many of you here actually click the thumbs up and thumbs down button?

**[13:21](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=801s)** Accidentally. Accidentally. Okay, but these are the beta, beta testers, right? But you can see it's very small in number. So even if you include this thumbs up, thumbs down button, you may not be getting the, the feedback you expect.

**[13:32](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=812s)** Now, if the ex- if the issue with explicit feedback is sparsity, then the issue with implicit feedback is noise. So implicit feedback is the feedback you get as users organically use your product, right?

**[13:43](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=823s)** You don't have to ask them for feedback, but you get this feedback. So here's the same example. How often do you c- click the copy code button?

**[13:51](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=831s)** The rest of you just type it out like a madman? [laughs] Right. Okay. So, but does clicking the copy code button mean that the code is correct? In this case, no.

**[14:02](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=842s)** nrows is not a valid argument for pandas.read_parquet. But if we were to consider all code snippets that were copied as positive feedback, we would have a lot of bad data in our training.

**[14:14](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=854s)** So think about that. So how do we collect feedback? I don't have any good answers, but here are two apps I've seen do it really well. First one, GitHub Copilot or any kind of coding assistant, right?

**[14:23](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=863s)** For people not familiar with it, you type some functional signature, some comments, and it suggests code. You can either accept the code, reject the code, move on to the next suggestion.

**[14:33](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=873s)** We do this dozens of times a day. Imagine how much feedback they get from this, right? Here's a golden data set. Another example is Midjourney. For folks not familiar, Midjourney, you write a pro- you write a prompt, it suggests four images.

**[14:47](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=887s)** And then based on those images, you can either rerun the prompt, you can either vary the prompt, that's what the V stands for, or you can either upscale the image, uh, that's what the U stands for.

**[14:58](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=898s)** But do you know what an AI engineer sees?

**[15:02](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=902s)** Rerunning the prompt is negative reward, where the user doesn't like any of the images. Varying the image is a small positive reward, where the user is saying, "This one has potential, but tweak it slightly."

**[15:15](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=915s)** And choosing the upscale image is large positive reward, where the user likes it and just wants to use it. So think about this. Think about how we can build in this implicit feedback data flywheel into your products that you quickly understand what users like and don't like.

**[15:30](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=930s)** Oh, sorry. You can take your phone out.

**[15:33](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=933s)** All slides available after the talk. So that's all I wanted to share. If you remember anything from this talk, I hope it's th- these three things.

**[15:43](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=943s)** You need automated evals. You need automated evals. Just annotate thirty or a hundred examples and start from there, right? And then figure out how to automate it. It will help you iterate faster, right?

**[15:55](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=955s)** On your prompt engineering, on your retrieval augmentation, on your fine-tuning. Help you deploy safer. I mean, this is a huge conference of engineers. I don't, I don't think I have to explain to you the need for test- testing.

**[16:07](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=967s)** Eyeballing doesn't scale. It's good as a final vibe check, but it just doesn't scale. Every time you update the prompt, you just want to run your evals immediately, right?

**[16:15](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=975s)** I run hundreds of-- I run tens of experiments every day, and the only way I can do this is with automated evals. Second, reuse your existing systems as much as you can.

**[16:25](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=985s)** There's no need to reinvent the wheel. BM25, metadata fetching, uh, metadata matching can get you pretty far, and so do the techniques from recommendation systems, right? Two-stage retrieval and ranking, filtering, et cetera.

**[16:38](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=998s)** All these information retrieval techniques are optimized to rank the most, the most relevant items on top. So don't forget about them. And finally, UX plays a large role in LLM products.

**[16:51](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=1011s)** I think that a big chunk of GitHub Po- Copilot and ChatGPT is UX. It allows you to use the LLMs in your context without calling an API. You can use an IDE using a chat window.

**[17:03](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=1023s)** Similarly, UX makes it far more effective for you to collect user feedback.

**[17:09](https://www.youtube.com/watch?v=LzeC1AQ-U5o&t=1029s)** Okay. That's all I had. Thank you, and keep on building. [audience clapping] [upbeat music]
