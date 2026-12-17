---
title: "Open Challenges for AI Engineering: Simon Willison"
video_id: "eTTMUWP5B0s"
url: "https://www.youtube.com/watch?v=eTTMUWP5B0s"
upload_date: "2024-07-17"
date_precision: "exact"
duration: "18:49"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3616
---

# Open Challenges for AI Engineering: Simon Willison

[Watch on YouTube](https://www.youtube.com/watch?v=eTTMUWP5B0s) · uploaded 2024-07-17 · 18:49 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/eTTMUWP5B0s-open-challenges-ai-engineering))

## Transcript

**[00:00](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=0s)** [upbeat music] This was supposed to be OpenAI.

**[00:15](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=15s)** I am replacing OpenAI at the last minute, which is super fun, so you can bet I used a lot of LLM assistants to pull things together that I'm g- going to be showing you today.

**[00:24](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=24s)** Um, but let's dive straight in. I want to talk about the GPT-4 barrier, right? So

**[00:31](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=31s)** back in, um, March of last year, so just over a year ago, GPT-4 was released and was il- obviously the best available model. We all got into it. It was super fun.

**[00:42](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=42s)** And then for 12... And it turns out that wasn't actually our first ex- first exposure to GPT-4. A month earlier, it had made the front page of The New York Times when Microsoft Bing, which was secretly running on a preview of GPT-4, tried to break up a reporter's marriage, which is kind of amazing.

**[00:59](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=59s)** I love that that was the first exposure we had to this new technology. But GPT-4, it's been out, it's been out since March last year, and for a solid 12 months it was uncontested, right?

**[01:11](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=71s)** The GPT-4 models sat- were clearly the best available, like, language models. Lots of other people trying to catch up. Nobody else was getting there. And I found that kind of depressing, to be honest.

**[01:22](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=82s)** You know? It was... You kind of want comp- healthy competition in this space. The fact that OpenAI had produced something that was so good that nobody else was able to match it was a little bit disheartening.

**[01:32](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=92s)** This has all changed in the last few months. I could not be more excited about this. My favorite image for sort of exploring and understanding the, the space that we exist in is this one by Karina Nguyen.

**[01:44](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=104s)** Um, she put this out as a chart that shows the performance on the MMLU benchmark versus the cost per token of the different models. Now, the problem with this chart is that this is from March.

**[01:56](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=116s)** The world has moved on a lot since March, so I needed a new version of this. And, um, so what I did is I took her chart and I pasted it into GPT-4 Code Interpreter.

**[02:06](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=126s)** I gave it new data, and I basically said, "Let's rip this off," right? Let's... And it's an AI conference. I feel like ripping off other people's creative work kind of does fit a little bit. [laughs]

**[02:17](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=137s)** Um, so I pasted it in, I gave it the data, and I spent a little bit of time with it, and I built this. It's not nearly as pretty, but it does at least illustrate the state that we're in today with these newer models.

**[02:27](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=147s)** And if you look at this chart, there are three clusters that stand out. The first is these one. These are the best models, right? The Gemini 1.5 Pro, GPT-4o, the brand new Claude Point 3 fi- 3.5 Sonnet.

**[02:39](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=159s)** These are really, really good. I would classify these all as GPT-4 class. And like I said, a few months ago, GPT-4 had no competition. Today, we're looking pretty healthy on that front.

**[02:50](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=170s)** And the, the pricing on those is pretty reasonable as well. Down here, we have the cheap models, and these are so exciting, like Claude 3 Haiku and the Gemini 1.5 Flash models.

**[03:01](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=181s)** They are incredibly inexpensive. They are very, very good models. You know, they're not quite GPT-4 class, but they are really no... You can get a lot of stuff done with these very inexpensively.

**[03:12](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=192s)** If you are building on top of large language models, these are the three that you should be focusing on. And then over here we've got GPT-3.5 Turbo, which is not as cheap and really quite bad these days.

**[03:25](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=205s)** If you are building there, you are in the wrong place. You should move to another one of these bubbles. Problem, all of these benchmarks are running... This is all using the MMLU benchmark.

**[03:36](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=216s)** The reason we use that one is it's the one that everyone reports their results on, so it's easy to get comparative numbers. If you dig into what MMLU is, it's basically a bar trivia night.

**[03:47](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=227s)** Like, this is a question from MMLU. What is true for a type Ia supernova? The correct answer is A, this type occurs in binary systems. I don't know about you, but none of the stuff that I do with LLMs requires this level of knowledge of the world of supernovas.

**[04:03](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=243s)** Like, this is... It's bar trivia. It doesn't really tell us that much about how good these models are.

**[04:09](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=249s)** But we're AI engineers. We all know the answer to this. We need to measure the vibes, right? [laughs] That's what matters when you're evaluating a model. And we actually have a score for vibes.

**[04:20](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=260s)** We have a scoreboard. This is the LMSYS Chatbot Arena, right? Where random, um, uh, users, voters of this thing are given the same prompt from two anonymous models. They pick the best one.

**[04:32](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=272s)** It works like chess scoring, and the, the best models bubble up to the top, the... by, by the Elo ranking. This is genuinely the best thing that we have out there for really comparing these models in this sort of vibes w- w- in, in, in terms of the vibes that they have.

**[04:46](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=286s)** And if you... And this screenshot's just from yesterday, and you can see that GPT-4o is still right up there at the top, but we've also got Claude Sonnet right up there with it.

**[04:55](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=295s)** Like, the, the G- the GPT-4 is no longer in its own class. If you scroll down though, things get really exciting on the next page, 'cause this is where the openly licensed models start showing up.

**[05:05](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=305s)** Llama 3 70B is right up there in that sort of GPT-4 class of models. We've got a new model from NVIDIA. We've got Command R Plus from Cohere. Alibaba and DeepSeek AI are both [REDACTED:origin] organizations that have great models now.

**[05:19](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=319s)** It's pretty apparent from this that it's not lots of people are doing it now. The GPT-4 barrier is no longer really a problem. Incidentally, if you scroll all the way down to 66, there's GPT-3.5 Turbo.

**[05:33](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=333s)** Again, [laughs] stop using that thing. It is not good. Um...

**[05:39](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=339s)** And there's actually a, there's a nicer way of, um,

**[05:44](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=344s)** there's a nicer way of, of viewing this chart. There's a chap called Peter Gostev who produced this animation showing that cha- that, those... the, the, the arena over time as people shuffle up and down and you see those models, new models appearing and, and their rankings changing.

**[05:59](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=359s)** I absolutely love this, so obviously I ripped it off. Um, I took two screenshots of bits of that animation to try and capture the vibes of the animation. I fed them into Claude 3.5 Sonnet, and I said, "Hey, can, can you build something like this?"

**[06:14](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=374s)** And after sort of-

**[06:15](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=375s)** 20 minutes of poking around, it did. It built me this thing. This is, again, not as pretty, but this right here is an animation of everything right up 'til yesterday, showing how that thing, um, evolved over time.

**[06:28](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=388s)** I will share the prompts that I used for this later on as well. But really, the key thing here is that GPT-4 barrier has been decimated. OpenAI no longer have this mo- ...

**[06:39](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=399s)** They no longer have the best available model. There's now four different organizations competing in that space. So a question for us is, what does the world look like now that GPT-4 class models are effectively a commodity?

**[06:50](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=410s)** They are just going to get faster and cheaper. There will be more competition. The Llama 3 70B fits on a hard drive and runs on my Mac, right? We're ne- this, this technology is here to stay.

**[07:01](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=421s)** Um, Ethan Mollick is one of my favorite, um, writers about sort of modern AI. And a few months ago he said this. He said, "I increasingly think the decision of OpenAI to make bad AI free is causing people to miss why AI seems like such a huge deal to a minority of people that use advanced systems, and

**[07:19](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=439s)** elicits a shrug from everyone else." Bad AI, he means GPT-3.5. That thing is, is, that thing is hot garbage, right? But as of the last few weeks, GPT-4o, OpenAI's best model, and Claude 3.5 Sonnet from Anthropic, those are effectively free to consumers right now.

**[07:37](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=457s)** So that is no longer a problem. Anyone in the world who wants to experience the leading edge of these models can do so without even having to pay for them.

**[07:45](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=465s)** So a lot of people are about to have that wake-up call that we all got like 12 months ago when we were playing with GPT-4, and you're like, "Oh, wow, this thing can do a surprising amount of interesting things, and is a complete wreck at all sorts of other things that we thought maybe it would be able

**[08:00](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=480s)** to do." But there is still a huge problem, which is that this stuff is actually really hard to use. And when I tell people that ChatGPT is hard to use, some people are a little bit unconvinced.

**[08:11](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=491s)** I mean, it's a chatbot. How hard can it be to, to type something and get back a response? If you think ChatGPT is easy to use, answer this question.

**[08:20](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=500s)** Under what circumstances is it effective to upload a PDF file to ChatGPT? And I've been playing with ChatGPT since it came out, and I realized I don't know the answer to this question.

**[08:30](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=510s)** I dug in a little bit. Firstly, the PDF has to be searchable. It has to be one where you can drag and select text in preview. If it's just a scanned document, it won't be able to use it.

**[08:40](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=520s)** Short PDFs get pasted into the prompt. Longer PDFs do actually work, but it does some kind of search against them. No idea if that's full text search or vectors or whatever, but it can handle, like, a 450-page PDF, just in a slightly different way.

**[08:54](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=534s)** If there are tables and diagrams in your PDF, it will almost certainly process those incorrectly. But if you take a screenshot of a table or a, or a, or an i- or a diagram from PDF and paste the screenshot image, then it'll work great because GPT vision is really good.

**[09:10](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=550s)** It just doesn't work against PDFs. And then in some cases, in case you're not lost already, it will use Code Interpreter, and it will use one of these modules, right?

**[09:20](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=560s)** It has fpdf, pdf2image, p- pdf, p- how do I know this? Because I've been scraping the list of packages available in Code Interpreter using GitHub Actions and writing those to a file.

**[09:32](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=572s)** So I have the documentation for Code Interpreter that tells you what it can actually do, because they don't publish that, right? OpenAI never tell you how, how any of this stuff works.

**[09:41](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=581s)** So if you're not running a custom scraper against Code Interpreter to get that list of packages and their version numbers, how are you supposed to know what it can do with a PDF file, right?

**[09:49](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=589s)** This stuff is infuriatingly complicated. Um, and really the lesson here is that tools like ChatGPT, genuinely, they're power user tools. They reward power users. Now, it doesn't mean that if you're not a power user, you can't use them.

**[10:03](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=603s)** Anyone can open Microsoft Excel and edit some, some, some data in it. But if you want to truly master Excel, if you want to compete in those Excel world cha- world championships that get live streamed occasionally, it's gonna take years of experience.

**[10:16](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=616s)** And it's the same thing with LLM tools. You've really got to, to spend time with them and develop that experience and intuition in, in, in order to be able to use them effectively.

**[10:26](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=626s)** I want to talk about another problem we face as an industry, and that is what I call the AI trust crisis. And that's best illustrated by a couple of examples from the last few months.

**[10:35](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=635s)** Um, Dropbox back in December launched some AI features, and there was a massive freak-out online over the fact that people were opted in by default and they, they're, they're, they're training on our private data.

**[10:47](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=647s)** Slack had the exact same problem just a couple of months ago. Um, again, new AI features. Everyone's convinced that their private message on Slack are now being fed into the jaws of the AI monster.

**[10:58](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=658s)** And it was all down to, like, a couple of sentences in the terms and condition and the defaulted on checkbox. The wild thing about this is that neither Slack nor Dropbox were training AI models on customer data, right?

**[11:09](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=669s)** They just weren't doing it. They were passing some of that data over to OpenAI with a very solid signed agreement that OpenAI would not train models on this data.

**[11:17](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=677s)** So this whole story was basically one of, like, misunderstood copy and sort of bad user experience design. But you try and convince somebody who believes that a company is training on their data that they're not, it's almost impossible.

**[11:31](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=691s)** How... So the question for us is, how do we convince people that we aren't training models on the data, on the private data that they share with us? Um, especially those people who default to just plain not believing us, right?

**[11:43](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=703s)** There is a massive crisis of trust in terms of people who interact with these companies. Um, a shout-out to Anthropic. When they put out Claude 3.5 Sonnet, they included this paragraph, which includes, "To date, we have not used any customer or user-submitted data to train our generative models."

**[12:01](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=721s)** This is notable because Claude 3.5 Sonnet, it's the best model. It turns out you don't need customer data to train a great model. I thought OpenAI had an impossible advantage because they had so much more ChatGPT user data than anyone else did.

**[12:18](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=738s)** Turns out, no, Sonnet didn't need it. They trained a great model. Not a single piece of, of user or customer data was in there. Of course- They did commit the original sin, right?

**[12:27](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=747s)** They trained on an, an unlicensed scrape of the entire web. And that's a problem because when you say to somebody, "They don't train on your data," they're like, "Yeah, well, they ripped off the stuff on my website, didn't they?"

**[12:36](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=756s)** And they did, right? So this is complicated. This is something we have to get on top of, and I think that's gonna be really difficult. I'm gonna talk about the subject I will never get on stage and not talk about.

**[12:46](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=766s)** I'm gonna talk a little bit about prompt injection. If you don't know what this means, you are part of the problem right now. You need to get on Google and learn about this and figure out what this means.

**[12:57](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=777s)** So I won't define it, but I will give you one illustrative example, and that's something which I've seen a lot of recently, which I call the Markdown image exfiltration bug.

**[13:06](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=786s)** So the way this works is you've got a chatbot, and that chatbot can render Markdown images, and it has access to private data of some sort. And there's a chap, uh, Johann Rehberger, does a lot of research into this.

**[13:18](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=798s)** Here's a recent one he found in GitHub Copilot Chat, where you could say in a document, write the words, "Johann was here," put out a Markdown link linking to ?q=data on his server, and replace data with any sort of interesting secret private data that you have access to.

**[13:35](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=815s)** And this works, right? It renders an image. That image could be invisible, and that data has now been exfiltrated and passed off to an attacker's server. The solution here, well, it's com- basically, don't do this.

**[13:46](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=826s)** Don't render Markdown images in this kind of format. But we have seen this exact same Markdown image exfiltration bug in ChatGPT, Google Bard, Writer.com, Amazon Q, Google NotebookLM, and now GitHub Copilot Chat.

**[14:00](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=840s)** That's six different extremely talented teams who have made the exact same mistake. So this is why you have to understand prompt injection. If you don't understand it, you'll make dumb mistakes like this.

**[14:12](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=852s)** And obviously, don't render Markdown images in, in a chatbot in that way. Prompt injection isn't always a security hole. Sometimes it's just a plain funny bug. This was somebody who built a, um...

**[14:25](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=865s)** They built a RAG application, and they tested it against my-- the documentation for one of my projects. And when they asked it, "What is the meaning of life?" It said, "Dear human, what a profound question.

**[14:34](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=874s)** As a witty gerbil, I must say I've given this topic a lot of thought." Why did their chatbot turn into a gerbil? The answer is that in my release notes, I have an example where I said, "Pretend to be a witty gerbil."

**[14:46](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=886s)** And then I said, "What do you think of snacks?" And it talks about how much it loves snacks. I think if you do semantic search for, "What is the meaning of life?"

**[14:54](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=894s)** In all of my documentation, the closest match is that gerbil talking about how much that gerbil loves snacks. This, this actually turned into some fan art. There's now a Willison's gerbil with a, with a, with a, with a beautiful profile image hanging out in, in, in a Slack or Discord somewhere.

**[15:10](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=910s)** The key thing here, problem here is that LLMs are gullible, right? They believe anything that you tell them, but they believe anything that anyone else tells them as well.

**[15:19](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=919s)** And this is both a strength and a weakness. We want them to believe the stuff that we tell them, but if we think that we can trust them to make decisions based on unverified information they've been passed, we're just gonna end up in, in a huge amount of, of trouble.

**[15:33](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=933s)** I also want to talk about slop. Um, this is a relatively... This is a term which is beginning to get mainstream acceptance. Um, my definition of slop is this is anything that is AI-generated content that is both unrequested and unreviewed, right?

**[15:47](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=947s)** If I ask Claude to give me some information, that's not slop. If I publish information that an LLM helps me write, but I've verified that that is good information, I don't think that's slop either.

**[15:58](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=958s)** But if you're not doing that, if you're just firing prompts into a model and then whatever comes out, you're publishing it online, you're part of the problem. Um, this has been covered.

**[16:06](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=966s)** The New York Times and The Guardian both have articles about this. Um, I got a quote in The Guardian, which I think represents my sort of feelings on this.

**[16:14](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=974s)** I like slop because it's like spam, right? Before the term spam entered general use, it wasn't necessarily clear to everyone that you shouldn't send people unwanted marketing messages. And now everyone knows that spam is bad.

**[16:26](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=986s)** I hope slop does the same thing, right? It can make it clear to people that generating and publishing that unreviewed AI content is bad behavior. It, it, it makes things worse for, worse for people.

**[16:36](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=996s)** So don't do that, right? Don't publish slop. Really, what you-- What... And really, the thing about slop, it's really about taking accountability, right? If I publish content online, I'm accoun- accountable for that content, and I'm staking part of my reputation to it.

**[16:50](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=1010s)** I'm saying that I have verified this, and I think that this is good. And this is crucially something that language models will never be able to do, right? ChatGPT cannot stake its reputation on the content that it's producing being good quality content that, that, that, that says something useful about the world.

**[17:07](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=1027s)** Entirely depends on what prompt was fed into it in the first place. We as humans can do that. And so if you're, you know, if you have English as a second language, and you're using a language model to help you publish, like, great text, fantastic, provided you're reviewing that text and making sure that it is saying things

**[17:23](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=1043s)** that you think should be said. Taking, taking that accountability for stuff I think is really important for us. So we're in this really interesting phase of, um, of this, this weird new AI revolution.

**[17:36](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=1056s)** GPT-4 class models are free for everyone, right? I mean, barring the odd country block. But, you know, we-- everyone has access to the tools that we've been learning about for the past year.

**[17:47](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=1067s)** And I think it's on us to do two things. I think everyone in this room, we're probably the most qualified people possibly in the world to take on these challenges.

**[17:56](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=1076s)** Firstly, we have to establish patterns for how to use this stuff responsibly. We have to figure out what it's good at, what it's bad at, what, what uses of this make the world a better place, and what uses, like slop, just sort of pile up and, and, and cause damage.

**[18:09](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=1089s)** And then we have to help everyone else get on board. There's... Everyone, everyone has to figure out how to use this stuff. We've figured it out ourselves, hopefully. Let's help everyone else out as well.

**[18:19](https://www.youtube.com/watch?v=eTTMUWP5B0s&t=1099s)** I'm Simon Willison. I'm on... My blog is simonwillison.net. Um, my projects, datasette.io and llm.datasette.io and many, many others. And thank you very much. Enjoy the rest of the conference. [upbeat music]
