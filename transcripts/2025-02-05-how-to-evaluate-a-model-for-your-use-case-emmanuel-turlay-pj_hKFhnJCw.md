---
title: "How to evaluate a model for your use case: Emmanuel Turlay"
video_id: "pj_hKFhnJCw"
url: "https://www.youtube.com/watch?v=pj_hKFhnJCw"
upload_date: "2025-02-05"
date_precision: "exact"
duration: "7:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1090
---

# How to evaluate a model for your use case: Emmanuel Turlay

[Watch on YouTube](https://www.youtube.com/watch?v=pj_hKFhnJCw) · uploaded 2025-02-05 · 7:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/pj_hKFhnJCw-evaluate-model-your-use-case))

## Transcript

**[00:00](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=0s)** [upbeat music] Hi everyone, I'm Emmanuel, CEO of Sematic, the company behind Airtrain.

**[00:23](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=23s)** Today, I want to talk about a difficult problem in the language modeling space, and that is evaluation. Unlike in other areas of machine learning, it is not so straightforward to evaluate language models for a specific use case.

**[00:38](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=38s)** There are metrics and benchmarks, but they mostly apply to generic tasks, and there is no one-size-fits-all process to evaluate the performance of a model for a particular use case.

**[00:49](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=49s)** So first, let's get the basics out of the way. What is model evaluation? Model evaluation is the statistical measurement of the performance of a machine learning model. How well does a model perform on a particular use case, measured on a large dataset independent from the training dataset?

**[01:08](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=68s)** Model evaluation usually comes right after training or fine-tuning and is a crucial part of model development. All ML teams dedicate large resources to establish rigorous evaluation procedures. You need to set up a solid evaluation process as part of your development workflow to guarantee performance and safety.

**[01:28](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=88s)** You can compare evaluation to running a test suite in your continuous integration pipeline.

**[01:33](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=93s)** In traditional supervised machine learning, there is a whole host of well-defined metrics to clearly grade a model's performance. For example, for regressions, we have the root mean squared error or the mean absolute error.

**[01:48](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=108s)** For classifiers, people usually use precision, recall, or F1 score, and so on.

**[01:56](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=116s)** In computer vision, a popular metric is the intersection over union. So what metrics are available to score language models?

**[02:05](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=125s)** Well, unlike other types of models returning structured outputs such as a number, a class, or a bounding box, language models generate text, which is very unstructured. An inference that is different from the ground truth reference is not necessarily incorrect.

**[02:22](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=142s)** Depending on whether you have access to labeled references, there are a number of metrics you can use. For example, BLEU is a precision-based metric. It measures the overlap between n-grams, that is sequences of tokens, between the generated text and the reference.

**[02:39](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=159s)** It's a common metric to evaluate translation between two languages and can also be used to score summarization. It can definitely serve as a good benchmark, but it is not a safe indicator of how a model will perform on your particular task.

**[02:53](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=173s)** For example, it does not take into account intelligibility or grammatical correctness. ROUGE is a set of evaluation metrics that focuses on measuring the recall of sequences of tokens between references and the inference.

**[03:08](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=188s)** It is mostly useful to evaluate for summarization. If you don't have access to labeled references, you can use other standalone metrics. For example, density quantifies how well the summary represents pull fragments from the text, and coverage quantifies the extent to which a summary is derivative of a text.

**[03:30](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=210s)** As you can see, these metrics are only useful to score certain high-level tasks such as translation and summarization. There are also a number of benchmarks and leaderboards that rank various models.

**[03:44](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=224s)** Benchmarks are standardized tests that score model performance for certain tasks. For example, GLUE, or General Language Understanding Evaluation, is a common benchmark to evaluate how well a model understands language through a series of nine tasks.

**[04:01](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=241s)** For example, paraphrase detection and sentiment analysis. HellaSwag measures natural language inference, which is the ability for a model to have common sense and find the most plausible end to a sentence.

**[04:16](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=256s)** In this case, answer C is the most reasonable choice. There are other benchmarks such as TriviaQA, which asks almost a million trivia questions from Wikipedia and other sources and tests the knowledge of the model.

**[04:31](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=271s)** Also, ARC tests models' ability to reason about high school-level science questions. And there are dozens more benchmarks out there.

**[04:39](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=279s)** All these metrics and benchmarks are very useful to draw a landscape of how LLMs compare to one another.

**[04:46](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=286s)** But they do not tell you how they perform for your particular task on the type of input data that will be fed by your application. For example, if you're trying to extract symptoms from a doctor's notes, or extract ingredients from a recipe, or form a JSON payload to query an API, these metrics will not tell you how

**[05:07](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=307s)** each model performs. So each application needs to come up with its own evaluation procedure, which is a lot of work. There is one magic trick, though.

**[05:17](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=317s)** You can use another model to grade the output of your model.

**[05:22](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=322s)** You can describe to an LLM what you're trying to accomplish and what are the grading criteria, and ask it to grade the output of another LLM on a numerical scale.

**[05:33](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=333s)** Essentially, you are crafting your own specialized metrics for your own application. Here's an example of how it works. You can feed your evaluation dataset to the model that you want to evaluate, which is going to generate the inferences that you want to score.

**[05:48](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=348s)** Then you can include those inferences inside a broader scoring prompt in which you've described the task you're trying to accomplish and the properties you're trying to grade, and also you describe the scale across which it, it should be graded, for example, from one to 10.

**[06:03](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=363s)** Then you pass this scoring prompt to a scoring model, which is going to generate a number, a score, to score the actual inference. If you do this on all the inferences generated from your evaluation dataset, you can draw a distribution of that particular metric.

**[06:19](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=379s)** For example, here is a small set of closing words generated for professional emails. We want to evaluate their politeness. We can prompt a model to score the politeness of each statement from one to 10.

**[06:32](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=392s)** For example, "Please let us know at your earliest convenience," scores highly, while, "Tell me ASAP," will score poorly.

**[06:40](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=400s)** We found that the best grading model at this time is still GPT-4, but can be quite costly to use to score large datasets. We have found that Flan-T5 offers a good trade-off of speed and correctness.

**[06:53](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=413s)** Airtrain was designed specifically for this purpose. With Airtrain, you can upload your dataset, select the models you want to compare, describe the properties you want to measure, and visualize metric distribution across your entire dataset.

**[07:07](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=427s)** You can compare Llama 2 with Falcon, Flan-T5, or even your own model. Then you can make an educated decision based on statistical evidence. Sign up today for early access at Airtrain.ai and start making data-driven decision about your choice of LLM.

**[07:24](https://www.youtube.com/watch?v=pj_hKFhnJCw&t=444s)** Thanks. Goodbye. [upbeat music]
