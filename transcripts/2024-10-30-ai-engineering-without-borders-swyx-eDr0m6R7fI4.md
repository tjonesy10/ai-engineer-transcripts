---
title: "AI Engineering Without Borders — swyx"
video_id: "eDr0m6R7fI4"
url: "https://www.youtube.com/watch?v=eDr0m6R7fI4"
upload_date: "2024-10-30"
date_precision: "exact"
duration: "10:32"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2242
---

# AI Engineering Without Borders — swyx

[Watch on YouTube](https://www.youtube.com/watch?v=eDr0m6R7fI4) · uploaded 2024-10-30 · 10:32 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/eDr0m6R7fI4-ai-engineering-without-borders))

## Transcript

**[00:00](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=0s)** [on-hold music] I've been thinking a lot about borders recently for no particular reason.

**[00:17](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=17s)** Uh, and borders are a very innately human thing. If I don't have the right piece of paper, I cannot cross this line in the sand. Like, it's a very, very real problem that I face and many, many people face every single day.

**[00:28](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=28s)** And borders are just one kind of constraint that humans just make up. And I think that's very interesting that we respect borders so much, but AI does not. AI is a border disrespector.

**[00:37](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=37s)** It is very, very easily multilingual. [lip smack] So if you trained an LLM on mostly t- mostly English text corpus, it's gonna learn other languages just as a side effect. It's going to be very natively multimodal because you can, you can turn Llama into a vision-language model with just, like, a hundred bucks of just post-training. [lip smack]

**[00:56](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=56s)** There's-- It's very, um, disrespecting of ground truth borders because it can just-- it doesn't know the difference between hallucination and memorizing from a world model. And it also doesn't respect copyright, which is a whole other topic that we won't get into today, but it's also super fascinating.

**[01:11](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=71s)** And how does that relate to do with AI engineering, right? Like, I think a lot of you here are here because you are interested in that concept, at least.

**[01:17](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=77s)** Maybe you identify as an AI engineer, maybe you're trying to hire an AI engineer.

**[01:22](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=82s)** So there're a lot of definitions floating around, and I, I confess that, you know, I've, I've contributed to that. Um, is AI engineering a, a, an API line, right?

**[01:29](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=89s)** That's the, that's the line that a lot of people have, and that's come under some debate recently. And yeah, that, that's one form of AI engineering, and I think that is useful to some people for understanding, like, where the responsibilities in a team might stop and end and start with, uh, the other people on the team.

**[01:43](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=103s)** Or maybe it's there's different subtypes, right? Like la-last AI Engineer Summit, I talked about the three types of AI engineer that I was seeing emerge: the AI-enhanced engineer, the AI products engineer, and the non-human agentic AI engineer.

**[01:58](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=118s)** Or it could be a job description that maybe you try to sort of list out, and this is something that, um, on the Latent Space podcast we recently went through with Elicit, talking about the different roles that they see within their teams as well.

**[02:10](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=130s)** So, okay, if I broadly have any of these three things, do I-- have I nailed down a good definition of AI engineer that is workable? Yes, right. But is that something that we're happy with?

**[02:19](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=139s)** Is there something that we can-- Is there, is there nothing left to explore? I think the answer is no. I think there's more to explore. I think the very easy cop-out as well for people discussing this is that you have your opinion, I have my opinion.

**[02:31](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=151s)** You come from your point of view, I come from my point of view. We agree to disagree, or we agree that, you know, the, the different, different strokes, different folks, and then we move on.

**[02:39](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=159s)** Um, I don't really like that just because there's no shared agreement on the things that is ground truth to everybody.

**[02:47](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=167s)** So I want to raise that challenge a little bit more. I was in a podcast with Raza Habib, who's one of the speakers today, talking about what this conference is and why this conference is-- does what it does.

**[02:58](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=178s)** And I always say that AI engineer conferences are effectively my highest stakes expression of what I think the state of AI engineering is. So this time last year, twenty twenty-three, AI years are two times of human years, [chuckles] um, uh, we had a few tracks.

**[03:13](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=193s)** We had a few topics that were up for debate. We had RAG, Code Gen, and then agents and multimodality. Um, all those tracks are repeated here today. I have some speakers, uh, illustrated here just for illustrative purposes.

**[03:23](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=203s)** These obviously are not every, not everyone involved. [lip smack] Um, but I think just like the Inside Out metaphor that, uh, I've been thinking a lot about, um, as the AI engineer matures, so does the number of concerns that you have to juggle in your head.

**[03:36](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=216s)** So this year, you know, after you're a competent AI engineer, this year you're now faced with, like, "Okay, I have to migrate to open models. I have to build up my evals.

**[03:44](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=224s)** Maybe I should have done that first." That's a whole topic of discussion. "Maybe I should scale up my inference, or maybe I should deploy it to the Fortune 500.

**[03:52](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=232s)** And maybe on the management side of things, I should be hiring teams of AI engineers and managing AI strategy for my company." Um, I think the last track, you know, like I talked about the nine tracks in, in AI engineers, it's always about the network, the, the community, the network that we're building.

**[04:05](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=245s)** Um, that's probably the single most important part of this conference, and that's the part that we cannot sell. We cannot-- I cannot put on the website, "Hey, we have a good community," 'cause no one will believe us.

**[04:13](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=253s)** You have to come and see for yourself. But please, for those w- of you who've been uploading to the Google Photos album, who've been tweeting out your photos, uh, and sharing them on LinkedIn, please keep doing that.

**[04:22](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=262s)** That's a way for myself and everyone else who is not at the conference to try to sh- join in on the fun.

**[04:29](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=269s)** Um, the reason I'm not comfortable with any of these tracks, because I s-- is because I know how they were made, because I made them up. And I know that because [chuckles] I was, uh, looking at, um, the, the original document for the Rise of the AI Engineer.

**[04:41](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=281s)** It's, uh, we're celebrating the one-year anniversary today. And, uh, just down in the document somewhere, I just listed out the, you know, disciplines that I thought the AI engineer would have, and those eventually became mostly mapping to the tracks that I have been exploring in these conferences and the meetups that I do.

**[04:57](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=297s)** And it's arbitrary. Like, why is there a separate agents track from Code Gen? Why is there a separate RAG track from open models? Like, these are all related. Um, what-- You know, they're, they're all of a kind, and o- obviously, as a competent AI engineer, you should be familiar with all these things.

**[05:11](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=311s)** And that brings us back to this mindset of having boundaries and borders, right? These are all made up by someone. I made them up for this one, but, you know, you're gonna live in a world where your boss made it up at your company.

**[05:24](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=324s)** And these are not reflective of how reality actually has to operate, right? If, if you start with all the rules and a different group of people came in, would they agree on the same rules?

**[05:34](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=334s)** Probably not, just because they're made up. But the laws of nature are, are hard to make up because the reality actually works that way. If you had an alien civilization come down to Earth, they would discover that gravity works the same, the sun, uh, the energy from the sun works the same, the magnetic field works the same.

**[05:49](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=349s)** So what are the laws of AI engineering? We'll, we'll come, we'll come to that via definitions of software engineering and real engineering. So I went and looked up definitions of software engineering, and IEEE talks about the application of engineering to software

**[06:01](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=361s)** with the design, implementation, testing, and documentation of software. Google Developers talks about mostly the same thing. They also mention software lifecycle management. Okay, like really reasonable definitions, uh, of kind, until you look at real engineers.

**[06:15](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=375s)** Real engineers talk about applying natural science, sciences, uh, utilizing them for benefit of humanity. Both the IEEE and the National Association of Engineers agree on that, uh, and it's curiously missing from software engineering, like the, the benefiting humanity part, the understanding natural laws part, completely missing from software engineering.

**[06:32](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=392s)** So my proposal to you is that AI engineering is somewhere in between, right? The, the [laughs] the, the, the software engineering, but then encountering a lot of the, more of the real world constraints than you would in a typical software engineer career.

**[06:44](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=404s)** So if we know the laws of Earth, and they are independently derived, they cannot-- No matter what point of view you're looking at, they all are the same laws, then what are the equivalent laws of AI engineering?

**[06:53](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=413s)** I have a few. You can come up with more, but I'm just gonna propose some to start off debate.

**[06:58](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=418s)** There's constants. So for example, if you're designing for humans, you should respect the fact that humans only speak at 80 words per minute, but they read at 200 words per minute, right?

**[07:07](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=427s)** So there's an inherent disparity there. There's also cons- contingent facts. There are things that are true for now instead of true forever. And true for now facts are, for example, like the Apple Intelligence.

**[07:17](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=437s)** When they ship a local model on every phone, then that inference speed of 30 tokens per second that they're advertising becomes the baseline speed limit or speed barrier of what intelligence that is too cheap to meter should look like.

**[07:31](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=451s)** And these things, they're not set in stone. They're not actual physical laws. So they also trend over time due to forces and momentum. And I want to establish a little bit, like I think it's under-- it's very beneficial for AI engineers to understand what the Moore's laws of AI is so that you can plan for them, so

**[07:46](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=466s)** that you don't have to make the bad bets that are not gonna last, just obviously just because of overwhelming evidence. The first bet is the improving of context, right?

**[07:56](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=476s)** Um, a year ago, I was interviewing Mosaic and talking about MPT-7B with their whopping 60,000, 70,000 token context with a lot of loss. Today, sitting in the audience, we have people who have trained million token context windows, and we've also p- uh, have from Anthropic, uh, which just released Claude 3.5 yesterday, uh, last week, um, the, the

**[08:16](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=496s)** fact that, you know, that we have complete utilization. It's not just about the length of context, it's also about the utilization of context. And I think Greg, who's sitting in the audience as well, would be very happy with how Claude is improving on their utilization of their very, very long context windows.

**[08:29](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=509s)** There's also the cost of intelligence, the commodification of intelligence. So in the past two years, we've seen a 99.55% decline in the cost of GPT-3 level intelligence. The cost of GPT-4 level intelligence has probably come down maybe 90%, maybe, maybe 80%, um, from, from GPT-4 to Llama 3, and now all the, the, the newer models that are-

**[08:48](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=528s)** Finally, I think it's worth commenting a little bit on where AI engineering stands in contrast to other AI philosophies. There's EA versus e/acc, and maybe we're in the middle.

**[08:56](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=536s)** Like we, we care about safety, but we also want to accelerate, right? It's kind of like a weird combination of, of the two things. My proposal is that that one dimension isn't enough to express how AI engineer differs from the other philosophies, and actually you need to add a second dimension to talk about utility.

**[09:10](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=550s)** We are utility maxis above all else. We see what's out there, and we want to use it to benefit humanity.

**[09:16](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=556s)** So my message to everyone at the World's Fair is to try to disrespect borders a little bit. Try to avoid your own dogmatic beliefs, lazy consensus of other people, or passive reactions.

**[09:24](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=564s)** And in other words, try to disagree. Disagree more. Disagree with your own conclusions, disagree with each other productively, and disagree with the status quo. And I think there you'll find that this conference becomes more of a useful landmark in your careers rather than just a party, which it can very well be.

**[09:41](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=581s)** Uh, but my final analogy, which I really like, is that AI engineers are the kind of person that looks at Shoggoth and sees instead of a monster that cannot be tamed, they wanna turn them into mass rapid transit.

**[09:51](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=591s)** And the kind of person that looks at that, looks at, you know, a force of nature and wants to turn it into tools that are useful for people is the kind of AI engineer that I would love to speak to and welcome at conferences like this one.

**[10:02](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=602s)** So that's my view of what borders and AI engineering without borders should look like. I, I very much encourage you to jump between tracks, to jump between friend groups, to jump between disciplines and modalities, because here's the one place that you can do that outside of your work, um, and to mingle with everyone else that we've gathered.

**[10:17](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=617s)** So I hope you enjoy doing that. Um, I wish I was there in person, but just share them online, and I hope to see you in person at the next one.

**[10:24](https://www.youtube.com/watch?v=eDr0m6R7fI4&t=624s)** Bye. [outro music]
