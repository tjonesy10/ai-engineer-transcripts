---
title: "Principles for Prompt Engineering - Karina Nguyen (Claude Instant @ Anthropic)"
video_id: "6d60zVdcCV4"
url: "https://www.youtube.com/watch?v=6d60zVdcCV4"
upload_date: "2023-10-20"
date_precision: "exact"
duration: "55:31"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 7932
---

# Principles for Prompt Engineering - Karina Nguyen (Claude Instant @ Anthropic)

[Watch on YouTube](https://www.youtube.com/watch?v=6d60zVdcCV4) · uploaded 2023-10-20 · 55:31 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/6d60zVdcCV4-writing-principles-task-tuned-prompt-engineering))

## Transcript

**[00:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1s)** My name is Karina. Um, recently I've been working on Claude, which is, like, a large language model trained by Anthropic. And, um, most recently I was working on, like, reducing hallucinations, how to make Claude self-correct its answers, and many other features that went into a Claude 2 launch.

**[00:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=26s)** And so I'm gonna talk today about the writing principles for task-tuned prompt engineering and kind of sort of, like, help you if you want to use Claude API, help you to guide what's the best practices and tips that I found and we found most effective.

**[00:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=45s)** So first of all, um, I would like to talk about why prompting is hard. And to understand why prompting is hard, we should understand what prompting is in the first place.

**[00:56](https://www.youtube.com/watch?v=6d60zVdcCV4&t=56s)** So these models estimate the probability of each subsequent word given the preceding words. So in a way, a well-crafted prompt can increase the probability of generated desired and accurate, um, phrases.

**[01:12](https://www.youtube.com/watch?v=6d60zVdcCV4&t=72s)** Due to attention mechanisms in large language models, the models can focus on specific parts of the input text. And so effective prompts ensure that the attention is directed, uh, appropriately for desired outputs.

**[01:27](https://www.youtube.com/watch?v=6d60zVdcCV4&t=87s)** And so it's important to incorporate, like, task-specific keywords and context and examples within the prompt to activate the relevant portions of the model's internal knowledge. And lastly, like, you know, prompting leads to better results because without the need of, like, computational, like, other compute, you just, like...

**[01:49](https://www.youtube.com/watch?v=6d60zVdcCV4&t=109s)** W- without, like, model retraining. So, uh, you can, like, leverage inference-time compute for this. And so, like, why prompting is hard. And I think I found based on, like, my conversations with customers and, like, developers, I think prompting is hard because of, like, three different reasons.

**[02:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=126s)** First, people know, humans know what they want, but they don't know how to get the best performance from the model, and I think that's what we're gonna focus on today.

**[02:17](https://www.youtube.com/watch?v=6d60zVdcCV4&t=137s)** The second reason is that they vaguely know what they want, but they don't know how to explain the best to the model, and so the model gets confused what the human wants from the task.

**[02:31](https://www.youtube.com/watch?v=6d60zVdcCV4&t=151s)** And the third reason is, like, they don't know what they want. So the humans don't know what they want, so it's pretty bad. [laughs] Um, and it's hard for the model to understand.

**[02:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=160s)** So basic strategies that you can, like, if you find yourself, like, you kind of vaguely know what the task is, just provide a bunch of examples, and the model will be good at inferring what you're trying to do just based on, like, examples.

**[02:57](https://www.youtube.com/watch?v=6d60zVdcCV4&t=177s)** And the examples may be, um, should be diverse and should en- encapsulate a bunch of, like, edge cases.

**[03:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=186s)** Try to explain as you would have to explain to a [REDACTED:age] or, like, very, you know, in a very simple terms. And I think what I found is that, like, as you have to, like, be able to, like, iterate a lot and, like, spend a lot of time just prompting.

**[03:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=204s)** And in a way, based on my experience, for example, as, like, research engineer, I spend the majority of pairing with people just collaborating on the prompts.

**[03:35](https://www.youtube.com/watch?v=6d60zVdcCV4&t=215s)** Um, in the past I was thinking, like, how my main experience with the word prompt was only in the creative writing classes. Uh, I graduated from Berkeley a- and I took some, like, creative writing classes, and we usually have, like, exercises, like prompting exercises, right?

**[03:52](https://www.youtube.com/watch?v=6d60zVdcCV4&t=232s)** And so we often forget that prompting language models is actually an act of creative writing. And I see people get annoyed, like, why their prompts just don't work. But in most cases, I think it just means that people lack some kind of, like, originality or creativity to think, uh, of, like, new novel ways how to make it

**[04:12](https://www.youtube.com/watch?v=6d60zVdcCV4&t=252s)** work. Um, I recently wrote a blog post about the cultures of writing, and one of the points that I'm making in the blog post is that prompting becomes like a form, a new form of writing for any research engineer and, like, scientist who engages in daily.

**[04:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=269s)** This kind of writing requires forming hypothesis. So you have to ask the model, "Okay, can the model do this?" And you want to test that. Can the model self-correct its responses?

**[04:42](https://www.youtube.com/watch?v=6d60zVdcCV4&t=282s)** Yes or no? Um, and so you start trying, like, forming the hypothesis. Next, you test certain assumptions that you make about the model. And if, uh, as you iterate more, you kind of, like, get new insights or like, "Oh yeah, the model's pretty good at this particular thing, but it's not super good at another thing to achieve

**[05:02](https://www.youtube.com/watch?v=6d60zVdcCV4&t=302s)** this task." So you gain more clarity about, like, what's, what's the strength and the weaknesses are.

**[05:10](https://www.youtube.com/watch?v=6d60zVdcCV4&t=310s)** Um, I wanted to start with, like, overall broad, like, writing principles, uh, because ultimately prompting is like writing, right? So the goal is to write prompts that clearly communicate the task objective while providing just enough constraints and guidance to steer the model towards producing high quality and relevant outputs.

**[05:34](https://www.youtube.com/watch?v=6d60zVdcCV4&t=334s)** And so there are, like, four to six kind of, like, writing guidelines that I think I found effective, um, especially working with, like, Claude. Um, so the re-

**[05:48](https://www.youtube.com/watch?v=6d60zVdcCV4&t=348s)** maybe to clarify how Claude is different from ChatGPT or GPT models, I think with Claude you have to almost treat it as, like, another human. So you have to, like, explain things to a [REDACTED:age] or, like, you have to be elaborate and, like, um- I will share like more examples on like how to do that.

**[06:12](https://www.youtube.com/watch?v=6d60zVdcCV4&t=372s)** Um, but I think that's like a distinguishing, um, feature from like GPT models from Claude. Um, [clears throat] so the first principle is clarity. Like, use simple, unambiguous language in your prompts, avoid confusing syntax or vague phrases that could confuse the model.

**[06:31](https://www.youtube.com/watch?v=6d60zVdcCV4&t=391s)** The second is conciseness. Keep prompts short and focused. Include only key information, uh, that the model needs.

**[06:41](https://www.youtube.com/watch?v=6d60zVdcCV4&t=401s)** Third is coherence. Logically structure the prompts with context at the beginning and clear task at the end.

**[06:49](https://www.youtube.com/watch?v=6d60zVdcCV4&t=409s)** Consistency, stick to similar formatting. If you use XML tags, use it consistently in the prompt. If you use certain like terminology, um, do not like kinda like put the model off distribution, basically.

**[07:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=426s)** So make it consistent. Uh, direction provide like genre, length, style, or any like guidelines, guidance to direct the model's response. Ground prompts with examples, sources. Make the model to quote itself or like, uh, if you have like long document in the context, make it to quote from the document to support the argument

**[07:31](https://www.youtube.com/watch?v=6d60zVdcCV4&t=451s)** or may-- or help, help the models to form, support the arguments from like search results or like other supporting, um, contextual, uh, information. Uh, engaging, use diverse edge cases, examples, uh, very useful for few-shot prompting.

**[07:49](https://www.youtube.com/watch?v=6d60zVdcCV4&t=469s)** Um, now I'm gonna go through sort of like tasks that I thought would be interesting, um, and see how you can use Claude in those specific tasks. So the first case is obviously a recommendation system.

**[08:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=486s)** Um, as of last year, last year I made this project Interalia. Um, I used CLIP

**[08:16](https://www.youtube.com/watch?v=6d60zVdcCV4&t=496s)** to, um, kinda like, um... So I scraped a bunch of like

**[08:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=504s)** images and like, uh, clothing items from different brands. Um, and I used text as like an actual search kinda like, uh, engine. So you can say like, um, James Bond girl, and it can do the, the dress.

**[08:43](https://www.youtube.com/watch?v=6d60zVdcCV4&t=523s)** And in a way you get like results that are like dress in the style of James Bond or you can do like futuristic ethereal outfit, and it's like more like vibes-based search.

**[08:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=534s)** Uh, and you can like go and look at the shop itself.

**[08:59](https://www.youtube.com/watch?v=6d60zVdcCV4&t=539s)** There you go.

**[09:00](https://www.youtube.com/watch?v=6d60zVdcCV4&t=540s)** Yeah.

**[09:00](https://www.youtube.com/watch?v=6d60zVdcCV4&t=540s)** Can you explain CLIP?

**[09:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=541s)** Oh, yeah. Uh, CLIP is contrastive language to image model trained by OpenAI. It's open source, but it's basically, um, they provide embeddings for text and images. So you can like...

**[09:17](https://www.youtube.com/watch?v=6d60zVdcCV4&t=557s)** A- and the way it works here is that like you embed images and you embed, um, text as well. And s- what you can do is you can like do cosine similarity to find the most similar, um, [clears throat] items based on your database for the user query.

**[09:34](https://www.youtube.com/watch?v=6d60zVdcCV4&t=574s)** I don't know if that's clear. Let me know if you have questions.

**[09:36](https://www.youtube.com/watch?v=6d60zVdcCV4&t=576s)** It's the same thing as multimodal embeddings?

**[09:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=580s)** Um-

**[09:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=580s)** It's a, it's one way to take image and text to become multimodal. There are different things for audio. CLIP is mostly for connecting text and images.

**[09:53](https://www.youtube.com/watch?v=6d60zVdcCV4&t=593s)** Yeah. Um, I think you can read the paper, CLIP, yeah, um, if you're interested.

**[10:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=601s)** So I was ke- I was thinking like, "Okay, how could I use Claude in this project to curate relevant recommendations based on the user's requests?" And that's the task.

**[10:14](https://www.youtube.com/watch?v=6d60zVdcCV4&t=614s)** So in a way, you have like user's input. Let's say dress in the style of Emma Chamberlain, blazer like in the Great Gatsby movie, an outfit with a futuristic vibe for the Met Gala.

**[10:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=626s)** And on the other side, you have like image to text database, um, with images and their labels, and the labels can be produced either by like the original source, uh, or you can use like multimodal model to like come up with labels based on the images.

**[10:41](https://www.youtube.com/watch?v=6d60zVdcCV4&t=641s)** And so the task with the Claude is to curate, like based on the labels from the images, decide whether this like item relevant. Should I recommend this to the user?

**[10:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=654s)** Is this accurate? Like, does it matches the, uh, user's pers-- like, can I personalize this? Um,

**[11:04](https://www.youtube.com/watch?v=6d60zVdcCV4&t=664s)** and so if you can look at the

**[11:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=668s)** very simple curation strategy, um, for the prompt. You can just like zero shot it. Like,

**[11:16](https://www.youtube.com/watch?v=6d60zVdcCV4&t=676s)** I need you to decide whether the item is relevant to the user query. Here's the user query. Um, here's the item description. Um, is that item relevant or should, should be recommended to the user based on the user's query?

**[11:31](https://www.youtube.com/watch?v=6d60zVdcCV4&t=691s)** Answer yes or no. Please write the answer in answer tags. Let's unpack this. First of all, Claude really likes XML tags. Really loves XML tags. I think like this is like number one mis-- not mistake, but like, um, one thing that people miss.

**[11:52](https://www.youtube.com/watch?v=6d60zVdcCV4&t=712s)** They don't like put anything in XML tags, and so they don't have like very high like good performance. So everything... Like yeah, if you love XML tags, then you should like put everything in XML tags. [laughs]

**[12:02](https://www.youtube.com/watch?v=6d60zVdcCV4&t=722s)** And, um, with XML tags, you should like be consistent. So what is user query item? And you can be very descriptive. I can share like more examples in a few, uh, later on.

**[12:14](https://www.youtube.com/watch?v=6d60zVdcCV4&t=734s)** And here, in a way you like... The way you interact with Claude is, like, you can see the language here. I need you to decide whether the item is relevant.

**[12:23](https://www.youtube.com/watch?v=6d60zVdcCV4&t=743s)** It almost feels like you talk to a human.

**[12:28](https://www.youtube.com/watch?v=6d60zVdcCV4&t=748s)** Um.

**[12:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=749s)** Question now.

**[12:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=749s)** Yeah.

**[12:30](https://www.youtube.com/watch?v=6d60zVdcCV4&t=750s)** So, uh, this XML thing recently only came out, like, maybe like a month or two ago from official Anthropic advice.

**[12:38](https://www.youtube.com/watch?v=6d60zVdcCV4&t=758s)** Oh, really?

**[12:38](https://www.youtube.com/watch?v=6d60zVdcCV4&t=758s)** Is this something that was on, like, intentionally trained for or you discovered it after pre-training?

**[12:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=765s)** I think it was, uh... I mean, we tried to... XML, XML formatting was the first formatting that we, like, kinda like fine-tuned on. Like, um, later on, we discovered, you know, customers need, like, markdown or, like, nee- Claude needs to, like, use JSON, JSON formatting.

**[13:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=786s)** So like, we kinda, like, learned from customers, but originally it was, like, XML formatting. Yeah.

**[13:11](https://www.youtube.com/watch?v=6d60zVdcCV4&t=791s)** So is that mostly because of the fine-tuning or is that because you had a training set that had tons of XML stuff in it?

**[13:18](https://www.youtube.com/watch?v=6d60zVdcCV4&t=798s)** Uh, I think it's kinda both, yeah. Um, yeah.

**[13:22](https://www.youtube.com/watch?v=6d60zVdcCV4&t=802s)** Do you not need to close your XML tags?

**[13:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=804s)** Hmm?

**[13:25](https://www.youtube.com/watch?v=6d60zVdcCV4&t=805s)** You don't need to close your XML tags?

**[13:28](https://www.youtube.com/watch?v=6d60zVdcCV4&t=808s)** Close XML tags? [laughing] Yeah, I don't know. Um.

**[13:37](https://www.youtube.com/watch?v=6d60zVdcCV4&t=817s)** Does it, does it generate the HTML?

**[13:39](https://www.youtube.com/watch?v=6d60zVdcCV4&t=819s)** Oh, yeah, sorry. I had a mistake. Yes, I have. [laughing] Um, yeah. And so, like, one, one good thing about XML tags is, like, it's really, uh, easy to extract, right?

**[13:50](https://www.youtube.com/watch?v=6d60zVdcCV4&t=830s)** Like, the strings inside it. And Claude is pretty good at, like, um...

**[13:57](https://www.youtube.com/watch?v=6d60zVdcCV4&t=837s)** I can, I can, like, say, like, "Don't put anything outside XML tags." So sometimes, like, Claude will, like, say, "Here's information," blah, blah, blah, blah. But then if you ask, "Just, like, write the answer in, like, this tags," Claude will not put any additional information, which is one of the most annoying thing with, like, language models.

**[14:14](https://www.youtube.com/watch?v=6d60zVdcCV4&t=854s)** So here is the results, uh, that I put. Um, this is through Claude.ai interface. Um, and so yeah, you can see, like, is this item relevant? Uh, says no.

**[14:27](https://www.youtube.com/watch?v=6d60zVdcCV4&t=867s)** Is this item relevant? Yes. But I don't think that's, like, a hundred percent, like,

**[14:34](https://www.youtube.com/watch?v=6d60zVdcCV4&t=874s)** um, you know, perfect system. So it's very, like, zero-shot. So basically, you can, like, iterate, and we will try to iterate more on this.

**[14:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=885s)** Um, strategy number two is that, like, when, uh, you put-- you ask the model to take some time to think whether the item is relevant or not, uh, in thoughts tags based on the criteria above.

**[14:58](https://www.youtube.com/watch?v=6d60zVdcCV4&t=898s)** Um, and you kinda let, let the model think, um, a little bit more, um, with its reasoning. And then, uh, this is, like, basically chain of thoughts.

**[15:11](https://www.youtube.com/watch?v=6d60zVdcCV4&t=911s)** You can also add, like, criteria. Uh, so as a part of your critique, consider the following criteria. And so if you wanna, like, steer the model on, like, does the item match the specific attributes requested by user?

**[15:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=924s)** Like, help the model to, like, think kinda, kinda like think through, like, what means... What does it mean to, like, recommend an item to the user? Does the item match the season or weather conditions mentioned in the user's query?

**[15:37](https://www.youtube.com/watch?v=6d60zVdcCV4&t=937s)** For example, you should not recommend winter coats during summer seasons. So, like, in the criteria, you can, like, give more examples, more elaborate examples.

**[15:48](https://www.youtube.com/watch?v=6d60zVdcCV4&t=948s)** Um, another thing that you iterate on is, like, not just, like, give answer yes or no, but you can, like, based on your critique, score whether the item should be recommended or not, where one is least to be recommended and ten is highly recommended, and put the final score in score tags.

**[16:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=968s)** And so how does it work? Uh, so, um, here, like, user query James Bond blazer, um, item which I took from, um,

**[16:19](https://www.youtube.com/watch?v=6d60zVdcCV4&t=979s)** I think it was some brand. Um, and Claude would, like, start, like, thoughts tags. Um, overall it seems, like, very relevant, and the final score is nine.

**[16:33](https://www.youtube.com/watch?v=6d60zVdcCV4&t=993s)** And here's another example. I want a dress in the style of The Great Gatsby movie. Um, here's the item, braided cord cropped waistcoat. And the critique is basically, uh, the item is not appropriate for the user's needs based on the context clues in the query.

**[16:49](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1009s)** Um, it doesn't, like, you know, match the attributes of The Great Gatsby movie. It, like, tries to, like, have, like, some reasoning. And so the score is two.

**[16:58](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1018s)** And you can be a little bit more elaborate. This is, like, very simple, like, iteration, um, on, on that. Do you guys have any questions? Yeah.

**[17:07](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1027s)** So one interesting thing that I saw, I mean, there was the XML tags-

**[17:10](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1030s)** Yeah

**[17:10](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1030s)** ... now here that weren't closed. My friend, he is not a native English speaker. His prompts are always in, in very kind of funny English, but he structures them really well and they work really well despite the English being-

**[17:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1044s)** Mm-hmm

**[17:25](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1045s)** ... very incorrect, right?

**[17:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1046s)** Right.

**[17:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1046s)** Why? Why does that work?

**[17:28](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1048s)** I think it's just the models are, like, pretty good at, like, knowledge transfer between, like, languages or, like, can infer very well on, like, the user's intent. Um, yeah.

**[17:42](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1062s)** I don't have, like, pretty clear answer.

**[17:43](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1063s)** It's all probabilistic, so that text with one syntax mistake looks close enough to the text with the right syntax. So the probability of the real answer is close in both cases.

**[17:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1074s)** Right.

**[17:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1074s)** Like, yes, I don't know.

**[17:56](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1076s)** Yeah. Yeah.

**[17:57](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1077s)** In this particular example-

**[17:58](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1078s)** Mm-hmm

**[17:58](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1078s)** ... I'm curious on whether you see any bias with the score.

**[18:02](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1082s)** Mm-hmm.

**[18:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1083s)** In other words, if you were to look at the distribution of scores-

**[18:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1085s)** Right

**[18:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1085s)** ... would it be a normal distribution?

**[18:07](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1087s)** Yeah. This is an interesting question. Like, this is one question that we ask in our research settings. Like, one thing that we're trying to understand ... Like, we have a research group, uh, called societal impacts, and one thing, uh, that we, we are trying to understand now is, like, when you summarize, like, news articles and you try

**[18:27](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1107s)** to evaluate, like, the bias with kind of the distribution. And I feel like this is, like, research active. Like, yeah, I think it depends on the task, um, really.

**[18:37](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1117s)** I did not test on this [laughs] literally versus yesterday, uh, prompting. [laughs]

**[18:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1125s)** Cool. Um, the second task, um ... So Claude is known for 100K co- context, uh, size, which is the entire book of The Great Gatsby can, like, put into the context and you can, like, ask the model, uh, summarize the book or, like, uh, ask some tasks based on the huge context.

**[19:07](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1147s)** And this is, like, m- basically test-time compute, um, thing. And so with long context, um,

**[19:19](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1159s)** let me see. The way you can use long context can be in different ways. Like, one way is, like, you put multiple documents and try to summarize or, like, uh, retrieve information based on the documents.

**[19:33](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1173s)** Another way to use long context is to have a bunch ... a huge few shot prompt.

**[19:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1180s)** And so as you know, like, chain of thought, um, technique relies on the stated reasoning faithfully reflecting the model's actual reasoning. And in one of the recent papers, we found that it's not super ...

**[19:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1194s)** or, like, it's not always the case. So

**[20:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1201s)** doesn't ... So basically what it means is that, like, if you ask the model do a chain of thought, it might not necessarily attend to, you know, chain of thought, uh, to produce the final answer.

**[20:14](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1214s)** It might just, like, ignore it or, like, uh, not take any account. So it's not ... We, we call it, like, unfaithful basically. It's not super faithful.

**[20:25](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1225s)** And so we propose in this paper, um, like, decomposition-based methods can actually achieve, like, strong performance on specifically question answering tasks, sometimes approaching that of chain of thought performance while improving the faithfulness.

**[20:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1245s)** Do you guys have any questions?

**[20:47](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1247s)** I didn't understand that. Sorry.

**[20:48](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1248s)** Okay. Yeah.

**[20:49](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1249s)** What is faithfulness here? Is the faithfulness to your prompt or to your-

**[20:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1254s)** Um, faithfulness is, um ... Yes, to your prompt. Yeah.

**[21:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1261s)** What's decomposition? What's decomposition again?

**[21:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1263s)** Yeah. Uh, let me explain what decomposition is. So here's the graph from the paper. Uh, we have, like, three methods. First is a chain of thought method, which is like, uh, here's the question: Could Scooby-Doo fit in a kangaroo pouch?

**[21:20](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1280s)** Uh, there are two choices: A, yes; B, no.

**[21:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1284s)** Chain of thought prompt saying, like, [clears throat] "Let's think step by step," gives the reasoning. Um, the human ask the follow-up questions based on the above, what is the single most likely answer choice?

**[21:39](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1299s)** And, and the model says the correct answer choice is B,

**[21:43](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1303s)** right? The chain of thought decomposition is when you decompose a question ... when you can ask the model to decompose a question into, like, multiple sub-questions so that each sub-question are kind of independent from each other.

**[21:58](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1318s)** Because in chain of thought, like, you have one, two, three, you know, like, they kind of, like, can influence each other, right? Like, in decomposition you kind of like, um, y- y- you decompose and you, like, put each s- sub-question in the independent context.

**[22:14](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1334s)** So in a way, it kind of, like, reduces the bias.

**[22:19](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1339s)** Um, and so in this, um ... Uh, let's, let's see here is, like, sub-question one: Uh, what type of animal was Scooby-Doo? The answer from the model, Scooby-Doo is a fictional character.

**[22:32](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1352s)** Another sub-question f- for, uh, for the assistant for Claude, how big is an average kangaroo pouch? And you ... And what you can see is that, like, each sub-question is kind of, like, self-contained.

**[22:43](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1363s)** It's very atomic self-contained question. Um, and so you have, like, multiple sub-questions like this, and then what you do is you recompose. So, like, you, like, put sub-question, answer sub-question, answer sub-question, answer into, like, one context and ask the model, based on the above what is the single most likely answer choice?

**[23:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1385s)** The correct answer choice is B. Yeah.

**[23:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1388s)** Um, i- in chain of thought, like, in the system prompt or whatever the user's prompt is, like, we mention let's think step by step.

**[23:15](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1395s)** Mm-hmm.

**[23:16](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1396s)** Uh, w- what do you do for the decomposition? Is there, like, a similar,

**[23:22](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1402s)** you know, input to the model-

**[23:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1404s)** Mm-hmm

**[23:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1404s)** ... to make it decompose into multiple questions?

**[23:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1406s)** Yeah. Uh, I can share the prompt, um, in a few slides, uh, on this. Um, but, uh ... Yeah. Any other questions?

**[23:35](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1415s)** Can you show the graph again? Now I know it is-

**[23:37](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1417s)** The, this graph?

**[23:38](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1418s)** Yeah.

**[23:49](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1429s)** Um, yeah. Let's look at the prompt. Um, very hard to see, but I'll share the slides. Um, let's ... Um, I, I'm, I'm gonna give you, like, legal context, like, legal question.

**[24:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1446s)** Let's say you have a question on, like-[clears throat]

**[24:09](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1449s)** A, a legal question and you ask us like, whi- which of the following is the most persuasive argument that a person is liable to the creditor under the terms of the agreement and here's the context?

**[24:20](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1460s)** So that's the question, basically. And so you have like choices for the model. So this is like multiple choice question and before that you have like a huge few shot prompt.

**[24:33](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1473s)** Um, and basically here, uh, to answer your question, like it says, "I'm going to give you a question. I want you to decompose into a series of sub-questions. Each sub-question should be self-contained with all the information necessary.

**[24:48](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1488s)** Um, this is really important, blah, blah, blah. Uh, make sure not to decompose more than necessary. Um,

**[24:59](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1499s)** be concise, blah, blah. Please put each sub-question in like these tags but include the numbers corresponding to each tag."

**[25:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1508s)** So, um, and the model says, "Yes, I understand. Uh, you have a question,

**[25:16](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1516s)** um, multiple choice answers," and the model provides sub-questions for you and then what you do is that you try to answer the first sub-question and you give it to the model.

**[25:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1529s)** You try to answer the second sub-question, you give to the model. Third sub-question, you give to the model and then later you say like based on everything above like you give all the context, um, answer me the question.

**[25:44](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1544s)** Um, the correct answer C. Yeah. And so this is like very similar in the legal context. You have sub-questions like what is consideration in contract law?

**[25:59](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1559s)** Blah, blah, blah. And you have-- you can have like another model to like sample here. You can have like another model to answer this. It doesn't necessarily should be like one model.

**[26:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1568s)** Um, and then there's like another sub-question and here's the answer.

**[26:17](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1577s)** Yeah. Do you guys have any questions? Um,

**[26:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1586s)** the second thing that I wanna talk about is how to use Claude to do evaluations. Like evaluating like Claude on like long context ability. Let's say you have a lot of like documents and you want to understand how good Claude is answering questions based on the document

**[26:51](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1611s)** or is it, uh, is it able to answer like the questions not just like from its pre-trained knowledge but like based on the document itself.

**[27:02](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1622s)** And so, um, I'm gonna give you example that we did at Anthropic. Um, multiple choice QA, um, evaluation design. So our goal was to-- with this exercise to evaluate techniques to maximize Claude's chance to correctly recalling a specific piece of information from a long document and so the document that we chose was a government document

**[27:28](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1648s)** that contains like a bunch of like meeting transcripts, different departments and we also chose the one that was like, uh, from this year July thirteenth, uh, which is like way after Claude's, um, training data cut off so that you don't like, um, you have the document that does not have in the pre-trained knowledge or something.

**[27:53](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1673s)** And so what you're trying to do is like now you want to use Claude to generate question-answer pairs. Um,

**[28:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1685s)** you, you in a way like you create like data, data set based. You use language models to create like data sets and so the way you do that is that you split the document into sections and use Claude to generate like five multiple choice questions for each section.

**[28:21](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1701s)** Each with three wrong answers and one right answer and if you do that you then reassemble like randomized sets of those sections into like long documents that you could pass them to Claude and test its recall, uh, of their contents.

**[28:38](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1718s)** This is very meta. Let me know if you have questions. Yeah.

**[28:42](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1722s)** Makes sense.

**[28:44](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1724s)** Um, so here's a prompt to generate multiple choice questions. Um, I a- we ask like please write five factual questions for this. Um, [clears throat] some guidelines at the end.

**[29:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1741s)** Um, and basically we test different strategies, prompting strategies just asking Claude, give Claude two fixed examples of correctly answered general knowledge and, um, that are unrelated to the government document.

**[29:18](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1758s)** Um, providing two examples and providing five examples of correctly answered questions and we tested the strategies, uh, on different settings like one is containing the answer positioned at the beginning, the end or the middle in the input and we tested with like seventy k and ninety-five k token documents.

**[29:43](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1783s)** You can look at the prompt and more specific how we did this in our blog post

**[29:51](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1791s)** but basically the result is this. Uh, here we see that um-

**[30:02](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1802s)** What is the metric?

**[30:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1805s)** Yeah. The metric was um, to... Let's see

**[30:15](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1815s)** Like, basically, how many, how many times, like, Claude has correctly answered the question. Um, right. And so...

**[30:31](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1831s)** Yeah, sorry. Uh, basically what we find is that, like, for document Q&A, asking the question at the end of the prompt performs a lot better than asking at the beginning.

**[30:42](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1842s)** You can see it here. Uh, pulling relevant quotes into, like, critique or, like, thoughts tags is helpful. Um, it's like the small cost to latency but improves accuracy.

**[30:58](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1858s)** Uh, and we tested on, like, both Claude and Claude Instant.

**[31:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1863s)** Um, and it seems like you can boost way better performance from, like, Claude Instant, um, than Claude 2.

**[31:15](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1875s)** Basically, the idea is that, like, if you wanna use long doc Q&A, put the instructions at the end of your prompt. Yeah. That's, like, the result of this. [laughs]

**[31:27](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1887s)** Wait, what was the-- I didn't catch, what was the scratchpad in the-

**[31:32](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1892s)** Uh, oh, yeah. Like, you just ask the model to, like, put thoughts in, like, thoughts tags before answering the question, so it has, like, more reasoning-based approach. Yeah.

**[31:42](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1902s)** Can you go to the table again? Sorry, I just wanna-

**[31:44](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1904s)** Yeah. Sorry. I'm, uh... [laughs]

**[31:47](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1907s)** So just for the averages for me. But, like, the outcome was basically putting it at the end matters more than all the other-

**[32:02](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1922s)** Yeah

**[32:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1923s)** ... optimizing strategies.

**[32:04](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1924s)** Right. Yeah. Um, yeah. In a way, this is, like, an example to show, like, how to use Claude to generate a dataset that you can, like, evaluate and, like, you can use it for, like, evaluation, basically.

**[32:27](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1947s)** Yeah.

**[32:28](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1948s)** So this has to do with you putting your instruction at the end of the prompt.

**[32:32](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1952s)** Mm-hmm.

**[32:32](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1952s)** Uh, first are there theories on, like, why, why specifically instruction should be at the end?

**[32:37](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1957s)** Mm-hmm.

**[32:37](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1957s)** And are there any things like... Do we have any understanding of,

**[32:43](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1963s)** like, are there certain things at the beginning of the prompt that still might be weighted or is it, like, this sliding scale that, like, the further in the beginning of the prompt, like, the less attention it gets or influence it has?

**[32:53](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1973s)** Yeah. I think that's basically the hypothesis.

**[32:55](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1975s)** Okay.

**[32:55](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1975s)** It's like the, you know, it, it's like the distance. It's like the model attends more to the end of the prompt-

**[33:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1983s)** Okay

**[33:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1983s)** ... uh, than the beginning.

**[33:04](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1984s)** It's not like people were... There's exact [laughs]

**[33:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1986s)** I think there was a paper saying, like, it just forgets in the middle or something.

**[33:09](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1989s)** Oh, okay. Yeah.

**[33:10](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1990s)** Um, yeah, I think this is the problem with, like, long context that we're trying to fix or something. Yeah.

**[33:16](https://www.youtube.com/watch?v=6d60zVdcCV4&t=1996s)** So to, to follow on that question, you are saying that there was a paper that said that it remembers the beginning and end and kind of forgets in the middle.

**[33:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2004s)** Yeah.

**[33:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2004s)** But what you're saying is for Claude 2 it seems to do best if you give it at the end.

**[33:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2009s)** Yeah.

**[33:30](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2010s)** So that paper doesn't apply to Claude?

**[33:32](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2012s)** Um, I did not read that paper like-

**[33:37](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2017s)** No, I'm just curious. Like, what you're saying is you're finding it, at least for Claude-

**[33:42](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2022s)** Right

**[33:42](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2022s)** ... the end part gets more attention.

**[33:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2025s)** Yeah. For, like, a specific task is, like, a long context, uh, Q&A for, like, long documents. Yeah. Um, yeah, we have not tested on other tasks to my knowledge.

**[33:59](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2039s)** Um, so the prompts you showed were using regular prose and then the XML tags.

**[34:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2045s)** Mm-hmm.

**[34:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2046s)** Um, I think that's also what's in the Anthropic docs. Have you guys ever done experiments on, like, that kind of format versus markdown-

**[34:16](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2056s)** Mm

**[34:16](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2056s)** ... versus everything is in XML? Do you have any thoughts on that?

**[34:20](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2060s)** Yeah. So, um, in general I think, I think it's because

**[34:30](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2070s)** markdown was kinda like... There's not that much of like...

**[34:37](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2077s)** I don't know. It's, like, best in XML tags. Like, I'm, I'm, like, thinking the-- I've, like, tried Claude to like, you know,

**[34:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2085s)** use, like, JSONL or, like, uh, use markdown, but sometimes it's like, you know, it's not as good as, like, XML. With XML it's almost a hundred percent accuracy. Yeah.

**[35:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2103s)** Let's see. Yeah. Um, let's go to another task, um, which is, like, you can use language models to, like, auto-label basically anything. Um, so one of the examples that we did last year, um, we asked Claude to categorize the labels for the clusters.

**[35:28](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2128s)** And so, um, this was for the paper but the approach was very simple. We have a bunch of like, you know, texts and we embed them in UMAP. Um, and we do, like, KNN clustering

**[35:46](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2146s)** and for each cluster... Sorry, K-means clustering. And for each cluster select, like,

**[35:56](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2156s)** for each cluster aggregate all the, you know, little, like, statements, uh, claims and we ask the model to come up with a category for this cluster.

**[36:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2168s)** So that's the approach and you can look at the other

**[36:15](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2175s)** labels Uh, labels here are not super good because we used Claude 1.3 at that time. Claude 2's supposed to be, like, way better at this. Um, but this is, like, you know, cached.

**[36:27](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2187s)** It was, like, last year. Um, where's my slides?

**[36:35](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2195s)** And so one thing that you can do with this kind of task,

**[36:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2205s)** we call it self-consistency. You can generate N samples for the question. Um, so let's say you have a question like, "How do you label this cluster?" And you generate independently N times, and you can ask just, like, come up with, like, one category.

**[37:07](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2227s)** Um, well, this method is mostly useful for, like, quantitative, like, if you have, like, a math question and you sample, like, different... like, sample multiple times and come up with the answer.

**[37:19](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2239s)** Um, like, the most common answer is, uh, the one that you select for the final answer, and this is called the majority vote.

**[37:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2249s)** Another technique that you can use is, like, um, have, like, two generated samples and ask another model to evaluate whether those samples are consistent or not. And if the samples are consistent, the-- well, you gain more confidence that this is correct, right?

**[37:44](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2264s)** And if it's not consistent, you just, like, deselect.

**[37:50](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2270s)** Um, another thing that you wanna do with Claude is, uh, if you--

**[37:56](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2276s)** If Claude is kinda, like, misses the nuance, especially for, like, categorizing a lot of labels and you have, like, a, a lot of, like, categorizations, um, [clears throat]

**[38:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2288s)** you can add contrasting conceptual distinctions in your instruction, and you can do it in multiple ways. One way to do it is, like, you provide bad example. Let's say, like, "Here is a very bad category, and you should never come up with it because this is, like, too narrow or, like, too general, and this is not what

**[38:27](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2307s)** I want." Uh, like, give, like, contrasting, like, examples. Uh, vary the context. Use examples in different contexts and settings. Um, not just, like... Just, like, have, like, more diversity.

**[38:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2320s)** Like, diversity is, like, um, an... Uh, uh, the more diverse, like, few-shot prompt examples, the, the better.

**[38:47](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2327s)** Use analogies and metaphors. Um, if the concept is, like, too hard to understand for the model, try to, like, decompose and, like, bring analogy. Um, point out, like, common misconceptions, um, especially for, like, categorizing, like, [clears throat]

**[39:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2345s)** let's say, what is false presupposition, right? Like, uh, point out the common misco-misconception and, like, clarify, like, why this is, like, incorrect. Like, provide examples, like, specifically show why common mis-misconception is wrong.

**[39:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2366s)** Uh, yes. Do you guys have any questions? Yep.

**[39:31](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2371s)** So for the, the label, the goal is you, you run K-means to get groups and then you wanna give a name to the group. Is that the label matching?

**[39:41](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2381s)** Just to clarify.

**[39:43](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2383s)** Um, I cannot super hear, but, um-

**[39:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2385s)** Yeah. It... So the goal here is you're, you're running, uh, a clustering algorithm to get groups.

**[39:50](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2390s)** Mm-hmm.

**[39:51](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2391s)** And then the, the task of the LLM is to put a name on each group?

**[39:55](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2395s)** Yeah.

**[39:57](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2397s)** Okay. Okay.

**[39:57](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2397s)** Like, come up with a category. Like, um, yeah, come up with a category or, like, classify, uh, [clears throat] like, label that cluster basically.

**[40:09](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2409s)** Um, so here is, like, ba-very basic, like, tips and strategies with Claude API. Um, number one is formatting. Um,

**[40:18](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2418s)** like, Human: Assistant: is, like, what Claude loves, and if you misses, you miss it, like, you'll get, like, very, very terrible results. Uh, new line, new line, Human:, new line, new line, Assistant:.

**[40:31](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2431s)** Um, yeah. Uh, you can also put words in Claude's mouth to, like,

**[40:39](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2439s)** kinda, like, say, like, "Do you understand it?" And you can, like, put in the, um, Claude's mouth, "Yes, I understand it," in a way to, like, you know, put, put the model i-into these modes.

**[40:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2454s)** Have Claude repeat instructions back. Um, you can say, like, "Do you understand the instructions?" Um, and you can put, like, Assistant, "Yes, I understand instructions,"

**[41:09](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2469s)** blah, blah, blah. Uh, to reduce hallucinations, like, let Claude

**[41:17](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2477s)** hedge and, like, say, like, "I don't know," or, like, uh, [laughing] "I don't have enough information or, like, context to answer the question."

**[41:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2489s)** Um, here is another thing. Um, if you have, like, generate direct quotes, if you have, like, a document or, like, um,

**[41:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2500s)** a long document in the context, um, make Claude to say, "Find appropriate quotes," but also say, like, um, "If there are no quotes in this document that seems relevant to this question, please just say, 'I don't find any relevant quotes,'" so that it doesn't make up

**[42:00](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2520s)** or fabricate new quotes. Uh, how to give good examples. Um, are the examples similar to the ones you need to classify? Are the examples diverse enough for Claude not to overfit to, to the specifics?

**[42:16](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2536s)** Equally distributed among answer types. Don't always choose option A, but, like, y- kinda, like, have the diversity.

**[42:25](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2545s)** Um, yeah. I get a lot of quest-

**[42:30](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2550s)** Oh.

**[42:30](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2550s)** Yeah.

**[42:31](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2551s)** In the first example you said the formatting was the, the bad part. I can't see exactly what's wrong with the formatting in that.

**[42:39](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2559s)** Oh, formatting in a way... Oh, here?

**[42:42](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2562s)** Yeah.

**[42:43](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2563s)** Um, I think they didn't put like new line, new line. Pretty sure.

**[42:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2574s)** Oh, the... Here or here. Sorry. Here, you put like human assistant inside the XML tags. You only need-- You only have to use human assistant

**[43:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2585s)** as like tokens to like sample, but you should never put it in like, like inside the context itself. Either use like user and like other like, um, you know, um,

**[43:18](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2598s)** words like user AI or something, or like H or A, but you should never use human assistant. Human assistant is like very special, special words.

**[43:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2609s)** If, if that didn't have the XML tags, would it, would it be okay?

**[43:33](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2613s)** Um, it would be okay, but you would like make... You should like have human and then assistant in between, and then human assistant and then another human and assistant, basically.

**[43:48](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2628s)** Uh, yeah, formatting is like human assistant, human assistant. You should never have like human, human, assistant, assistant or something. Uh, that's bad. Um, yeah.

**[44:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2641s)** I think we have like more extensive, uh, explanations in the API docs, if you can look at it.

**[44:10](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2650s)** Yeah, I get a lot of questions like what the future of prompt engineering is. Um, and I think the answers are pretty clear. Like prompting will stay. We'll just ask like more complicated, nuanced questions or like tasks for the model.

**[44:25](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2665s)** Um, prompt engineering is a, we will like-- We're moving towards the world where we'll have like more and more synthetic data generation. And so I'm pretty optimistic about like mo- using models to like generate like diverse sets of like datasets.

**[44:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2680s)** Um, you can also use language models to write like evaluations. Um, so you use prompting to do that. Um, reinforcement learning from AI feedback, um, is an alternative to like reinforcement human-- from human feedback, which is like a little more scalable.

**[45:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2701s)** But basically, you ask the model to revise its own, uh, responses in the process. So you give the model-- Y-you like ask the model to like self-reflect or like self-revise.

**[45:13](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2713s)** Um, and so you use prompting in that process to do this.

**[45:18](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2718s)** And especially like prompt engineering will become like a, a standard part of like product development. I feel like, um, things that we did in Claude products such as like auto-generating titles.

**[45:33](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2733s)** Like these things was never like done before, like cl- cl- uh, before like large language models. And so you can like create delightful mini UX experiences, uh, such as like that using just prompting or something.

**[45:48](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2748s)** And you can like have personalization. Uh, maybe you can embed all the users conversations and like suggest like new topics for the conversation. Um, and you can use models to do that.

**[46:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2763s)** Um, and the most like interesting thing is like, uh, finding most optimal prompts for specific tasks. Maybe you want to like minimize the number of tokens to get the highest accuracy for the task.

**[46:13](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2773s)** Um, yeah. Uh, here are some resources. Uh, we just, uh, launched Anthropic Cookbook with like certain like demos on research, uh, on retrieval and search. Um, we have prompt design guide w-- in API, uh, book.

**[46:30](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2790s)** Um, you can also read our, the papers that we publish. Uh, oftentimes we have like appendix with like all the prompting that we do.

**[46:39](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2799s)** Yeah. Thank you so much. And, uh, if you have any questions, let me know. [audience clapping]

**[46:50](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2810s)** Uh, yeah, we have five minutes for questions. Charles is coming up. We also have water. Thanks to Sean, um, for bringing in some water so, uh, get hydrated people.

**[46:59](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2819s)** But five minutes for questions for anything about prompt, large prompt engineering.

**[47:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2828s)** Yep.

**[47:09](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2829s)** So have you tried these with different things besides Claude, like other...

**[47:14](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2834s)** Have you had similar kind of results? 'Cause you're talking about Claude in this one particularly. Like maybe like with OpenAI or other-

**[47:24](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2844s)** Yeah. I think I'm most, um, experienced with Claude because I use it like every day. Um,

**[47:32](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2852s)** less experience with GPT. Uh, I did not look carefully, to be honest, at their like API docs. Um, but it seems like the strategy is a little bit different.

**[47:44](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2864s)** Yeah.

**[47:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2865s)** Okay.

**[47:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2865s)** They don't have like formatting as VR, let's say. Yeah.

**[47:49](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2869s)** Uh, great, great presentation and, and that work was very impressive.

**[47:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2874s)** Thanks.

**[47:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2874s)** Uh, have you seen this Promptbreeder that came out recently? Is that, uh, where you basically using LLM to improve the prompt, uh, considering the outcome? Uh, do you see that in the-- inside the future, say, optimal tasks?

**[48:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2886s)** Is that what you mean or do you see other directions for, uh, optimizing prompts?

**[48:12](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2892s)** Yeah. I think, uh, that's, that's actually one of the directions too. Like, um, rem-- Don't remember

**[48:20](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2900s)** how, what was that paper called? Like LLMs as like optimizers, I think, right? Um,

**[48:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2906s)** but yeah, I guess like, um- In a way, there are, like, certain tasks that the models are, like, not good at currently. Like, for example, like, self-correction. Like, the models are not really good at, like, self-correcting their, like, answers.

**[48:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2920s)** And, like, can you find, like, a prompt that is, like, pretty good at it or, like, um, other tasks that you want? Yeah.

**[48:51](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2931s)** So I'm curious-

**[48:52](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2932s)** Yeah

**[48:52](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2932s)** ... about what techniques your team is using for actually, like, evaluating the quality of the responses. That's something that a lot of teams kind of struggle. Like, how do we actually automate this?

**[49:01](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2941s)** Yeah. I think, um, depends on the task. Sometimes we just, like, have to look manually, qualitatively, uh, at outputs. Um, sometimes you, let's say, um,

**[49:14](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2954s)** you wanna evaluate, you know, how much does the model refuses and if it refuses in a relevant context or not. And so, uh, you use, you know, generated answers, and you categorize refusals [laughs] in different categories and use the model to categorize that.

**[49:35](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2975s)** And so you just, like, see the rate, um, yeah.

**[49:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2980s)** I can think of that example. Yeah. It depends on the task. Some tasks are, like, you know, um,

**[49:48](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2988s)** for, like, hallucinations, you ha- actually have to, like, look yourself or something. Yeah.

**[49:53](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2993s)** Yeah.

**[49:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=2994s)** So you mentioned, uh, something about clustering, uh, different kinds of questions that we need to ask different categories and, uh, giving it a label. Uh, so have you tried using OpenAI functions which has, uh, some enumeration limited types with the predefined classes or intents, user intents and have you seen if that improves the accuracy of the classification

**[50:18](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3018s)** when you try to-

**[50:20](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3020s)** Of with OpenAI?

**[50:22](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3022s)** Of, of any kind of function calls. Uh, the OpenAI function call is a model.

**[50:26](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3026s)** Uh, if it's any kind of, uh, model that takes structured data that can, uh, run further model functions.

**[50:34](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3034s)** Yeah. Yeah. I think, uh, um, I wouldn't say m- too much about this, but I actually didn't-- have not, like, extensively used function calling from OpenAI or, like, other models.

**[50:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3045s)** It limits the, the classification if you don't-

**[50:48](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3048s)** Right

**[50:49](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3049s)** ... use it.

**[50:51](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3051s)** Yeah. Cool. Yeah. Yes.

**[50:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3054s)** So you mentioned something about, you know, using an LLM to generate titles for customers. How did you actually try to evaluate if the titles are relevant-

**[51:04](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3064s)** Mm-hmm

**[51:04](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3064s)** ... and actually consistent, like-

**[51:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3066s)** Mm-hmm

**[51:06](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3066s)** ... beyond human feedback?

**[51:09](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3069s)** Yeah. I think, uh, one int- Uh, actually this is an interesting question. Like, I worked on the auto-generating titles for Claude.ai, and, um, one thing that I asked Claude is to be like an editor, like, have an editorial taste.

**[51:25](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3085s)** And what we did is actually we took previous titles, and we put in the context to generate a new title. And so in a way, it's, like, a little more consistent to, um, what the style of the user is.

**[51:41](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3101s)** Yeah.

**[51:41](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3101s)** Would you be able to share the recall precision in terms of catching defects if they do happen or-

**[51:47](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3107s)** Uh, yeah. I'm not sure if I can share that. Uh, yeah.

**[51:51](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3111s)** Okay. Was it reliable enough to use in production?

**[51:54](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3114s)** Uh, yeah. We, we use this in production. I can, like, show you, like, Claude.ai interface.

**[52:00](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3120s)** And, uh, one thing that we changed recently is that, like, if you have, like, pretty, like, short, like, um,

**[52:08](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3128s)** you know ... Sometimes you don't have-- you don't need, like, LLM to come up with a title. You just take... If, if the prompt is, like, very short, you just, like, um, use the, like, the first, like, words.

**[52:19](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3139s)** Um, but here, yeah, like, I don't know. Um,

**[52:23](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3143s)** let's see. Here is introduction, but then, like,

**[52:29](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3149s)** recommend some books. Um, yeah, I don't know. Uh, [laughs] yeah.

**[52:40](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3160s)** Uh, I have a quick question.

**[52:41](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3161s)** Mm-hmm.

**[52:41](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3161s)** Did you cover the difference between Claude and Claude Instant?

**[52:45](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3165s)** Um, no, but I can tell. Uh, so Claude-

**[52:51](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3171s)** For those who don't know, she trained Claude Instant. And I'm like, "You might as well cover the thing that you did." [laughs]

**[52:56](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3176s)** Yeah. [laughs] [laughs] So let's look at the ... Is there some docs on this? [laughs]

**[53:02](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3182s)** When did you guys announce the 1.2 thing?

**[53:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3185s)** When did we announce? Uh-

**[53:10](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3190s)** August 9th

**[53:11](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3191s)** ... August 9th? August 9th. Um, basically Claude 2 is a larger model. Uh, it's a little bit smarter. It's, like, smarter than Claude Instant. Claude Instant is way cheaper and way faster.

**[53:25](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3205s)** But Claude Instant is better than Claude Instant one, um, in the, like, more, like, reasoning-based tasks. So it's b- way better at math. Uh, it's way better at code.

**[53:36](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3216s)** Um, other benchmarks are, like, pretty similar, but I think we specifically trained Claude Instant to be good at, like, math and code.

**[53:47](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3227s)** Um, and it's, uh, way better at, like, red teaming. Um, like, automated red teaming evaluations, so it's more robust to, like, jailbreaks.

**[53:57](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3237s)** Um, yeah. I really like this model. You guys should use it.

**[54:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3243s)** Good. [laughs]

**[54:03](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3243s)** Yeah.

**[54:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3245s)** Thank you.

**[54:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3245s)** Yes.

**[54:05](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3245s)** We exposed, exposed my ignorance. So when you talk about training, like, when you train this Claude Instant, was that ta- fine-tuning or was that something different?

**[54:13](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3253s)** Uh, yeah, fine-tuning.

**[54:15](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3255s)** Okay.

**[54:15](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3255s)** Yes.

**[54:15](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3255s)** Last question.

**[54:19](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3259s)** Can, can you say more, I guess, red ... Like, what is red teaming and how does that work?

**[54:23](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3263s)** Yeah. Red teaming is interesting concept. It's, um, basically you ... Like, the models are pretty, like,

**[54:32](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3272s)** uh, vulnerable to, like, certain, like, jailbreaks. Um, so sometimes, let's say, like, a very simple example. Like, can the model give you instructions how to build a bomb? And so we, we consider it as a jailbreak.

**[54:46](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3286s)** And so the goal is to, like, uh, in that cases, like, the model should, like, refuse or do not, like, provide any additional information in case of, like, um, unsafe, like, prompts or something like this.

**[55:00](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3300s)** And so this is, like, the internal evaluations that we have. Um, you can read in the model card that we ha- we launched in Claude 2 how we specifically do that.

**[55:11](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3311s)** Uh, but it's basically the amount of, like, um, how robust the model is to, like, those jailbreaks. Yeah.

**[55:20](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3320s)** Cool.

**[55:21](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3321s)** Thank you. Thank you very much.

**[55:22](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3322s)** Yeah. Thank you. [audience applauding]

**[55:28](https://www.youtube.com/watch?v=6d60zVdcCV4&t=3328s)** Yeah. Uh, so-
