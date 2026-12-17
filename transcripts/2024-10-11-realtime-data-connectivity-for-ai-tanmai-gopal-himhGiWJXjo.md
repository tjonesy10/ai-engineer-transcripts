---
title: "Realtime Data Connectivity for AI: Tanmai Gopal"
video_id: "himhGiWJXjo"
url: "https://www.youtube.com/watch?v=himhGiWJXjo"
upload_date: "2024-10-11"
date_precision: "exact"
duration: "7:14"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1241
---

# Realtime Data Connectivity for AI: Tanmai Gopal

[Watch on YouTube](https://www.youtube.com/watch?v=himhGiWJXjo) · uploaded 2024-10-11 · 7:14 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/himhGiWJXjo-hasura-launch-realtime-data-connectivity-ai))

## Transcript

**[00:00](https://www.youtube.com/watch?v=himhGiWJXjo&t=0s)** [on hold music] Cool. I'd originally titled this talk, um, Connect Real-Time Data to Your AI, et cetera, et cetera.

**[00:20](https://www.youtube.com/watch?v=himhGiWJXjo&t=20s)** But really, it's more existential, right? The AI overlords are coming for us, and to help them be good rulers, to help us, let's just give them the data they need so that, you know, they can, they can do a good job, right?

**[00:32](https://www.youtube.com/watch?v=himhGiWJXjo&t=32s)** Um, hopefully, this talk is gonna be the simplest talk that you hear at this conference. Um, if it's not, I'll go back to using GPT-4 for coding instead of Sonnet.

**[00:41](https://www.youtube.com/watch?v=himhGiWJXjo&t=41s)** Um, but the real pain that I have as I work with LLMs is that they can write a Flappy Bird for me with my face going up and down in 30 seconds, but they can't talk to my data intelligently.

**[00:59](https://www.youtube.com/watch?v=himhGiWJXjo&t=59s)** It's, uh... It's really stupid. Um, if I wanna connect it to my calendar, and I just wanna say, "How many one-on-ones did I have last week?

**[01:11](https://www.youtube.com/watch?v=himhGiWJXjo&t=71s)** What's a good number to have with my team given their roles? Help me stagger them better and plan it out." I wanna connect it to my Salesforce and say, "Why is this deal with Acme stuck in stage three?"

**[01:25](https://www.youtube.com/watch?v=himhGiWJXjo&t=85s)** And I need it to do the right thing. I need it to figure out the things between stage two and stage three in my sales pipeline, and tell me why that particular deal is blocked.

**[01:34](https://www.youtube.com/watch?v=himhGiWJXjo&t=94s)** I want it to connect to my tickets and my product data and say, "Is this ticket from an enterprise customer? What's the name of their project? Can you tell me, like, what the status of that project is, and what part of the product funnel this project is in?"

**[01:47](https://www.youtube.com/watch?v=himhGiWJXjo&t=107s)** Um, I went to Amazon today in the morning, and they have this Rufus thing, and I was like, "Okay, cool. Um, is this product..." I'm gonna tell you what that product is in a second.

**[01:58](https://www.youtube.com/watch?v=himhGiWJXjo&t=118s)** Uh, "But is this product available for one-day delivery at my [REDACTED:location] Street address?" Right? And just, just doesn't... Like, what is this, right? Like, it's right here. Just do it.

**[02:11](https://www.youtube.com/watch?v=himhGiWJXjo&t=131s)** And it doesn't work. And you, you, you all know why it doesn't work, right? There's, like, a death by a thousand cuts, and it's not secure, and I don't wanna connect my calendar and make it into a GPT.

**[02:20](https://www.youtube.com/watch?v=himhGiWJXjo&t=140s)** Who even knows what the GPT is doing with this, right? Like, it's- it's- it's- it's- it's scary. Um, and it doesn't work. Um,

**[02:28](https://www.youtube.com/watch?v=himhGiWJXjo&t=148s)** so we solved this with a pretty simple idea, which is that you take your live data and business logic, and you make that available as a tool to your LLM.

**[02:38](https://www.youtube.com/watch?v=himhGiWJXjo&t=158s)** Um, no shit. It's not, it's not surprising, right? It's easy. Um, because ... And we did a bunch of things that makes it work really, really well, right? Um, see if we have time for a quick live demo here.

**[02:54](https://www.youtube.com/watch?v=himhGiWJXjo&t=174s)** Let me see if I'm connected to the internet, which I am.

**[02:58](https://www.youtube.com/watch?v=himhGiWJXjo&t=178s)** All right. I wanna zoom this up. All right. So,

**[03:09](https://www.youtube.com/watch?v=himhGiWJXjo&t=189s)** um, I am a Blockbuster because obviously services business are the most important businesses now, and, like, um, movie streaming businesses are gonna go nowhere in the AI world that is to come.

**[03:20](https://www.youtube.com/watch?v=himhGiWJXjo&t=200s)** And so in my Blockbuster database and transactions and all of this stuff that I have going on, I wanna ask my data a question and say, "What... Help me

**[03:32](https://www.youtube.com/watch?v=himhGiWJXjo&t=212s)** write an email to my top customer thanking them for their patronage.

**[03:40](https://www.youtube.com/watch?v=himhGiWJXjo&t=220s)** Um, quote, mention some recent movies they watched."

**[03:50](https://www.youtube.com/watch?v=himhGiWJXjo&t=230s)** Right? A straightforward request. Um, I have all this data. I just need it to do the right things, and I need it to write an email for me, right?

**[03:59](https://www.youtube.com/watch?v=himhGiWJXjo&t=239s)** And it works, and it works despite the fact that it's going to two or three different places and getting data from them. And it works pretty well. Mm, it handles all kinds of situations, and I'm gonna talk to you about three key ideas about how it works, and hopefully, that's gonna be useful to you as well.

**[04:15](https://www.youtube.com/watch?v=himhGiWJXjo&t=255s)** So, the first is this idea of a unified query language. Whether you're talking to structured data or unstructured data or APIs, what if your LLM could talk to everything the same way, right?

**[04:34](https://www.youtube.com/watch?v=himhGiWJXjo&t=274s)** LLMs don't know what your API is. If you're a little honest with yourselves, you probably don't know what your API does, right? Um, but, but LLMs know what SQL is, right?

**[04:42](https://www.youtube.com/watch?v=himhGiWJXjo&t=282s)** Because when you say select star from X where ID greater than one, greater than has a semantic meaning that is embedded in the language that in your API, that URL param, who knows what it means.

**[04:54](https://www.youtube.com/watch?v=himhGiWJXjo&t=294s)** Is this greater? Is it greater than equal to? Is it greater than, but actually only works with Boolean? I don't know, right? But it works with, um, SQL because LLMs know what that SQL is, right?

**[05:03](https://www.youtube.com/watch?v=himhGiWJXjo&t=303s)** So the first part of this is let's just make everything one query language and deal with that. The second is an object model for authorization, right? Which is again, kind of blows my mind of why it's so complicated.

**[05:14](https://www.youtube.com/watch?v=himhGiWJXjo&t=314s)** Look, I don't care where the data is coming from. The data has a schema, right? It's a property of the data, and it's a property of the session, and then just run the rule.

**[05:22](https://www.youtube.com/watch?v=himhGiWJXjo&t=322s)** And maybe there's 100 rules, but it should just work. And then however it gets accessed, it's fine, right? I should be able to use this wherever it's used, however it's accessed, the same authorization should be applied.

**[05:33](https://www.youtube.com/watch?v=himhGiWJXjo&t=333s)** So that's idea number two, and that's kind of embedded there as well. The third, and this is kind of interesting, is to get the LLM to figure out the plan to access data by itself.

**[05:43](https://www.youtube.com/watch?v=himhGiWJXjo&t=343s)** We don't have to hard code it, and we don't have to do the work. And then you're like, "Tanmai, listen. What are you smoking, man? LLMs can't even reason.

**[05:50](https://www.youtube.com/watch?v=himhGiWJXjo&t=350s)** I can't even get it to count the number of Rs in strawberry. What are you gonna do with... How are you gonna make me fetch all of this data from three or four different places and assemble it and whatnot?"

**[05:58](https://www.youtube.com/watch?v=himhGiWJXjo&t=358s)** And we're like, you know what? There's a really simple fix to this problem, but let me ask you a live question. How many of you can count the number of Is in supercalifragilisticexpialidocious?

**[06:06](https://www.youtube.com/watch?v=himhGiWJXjo&t=366s)** Can you? You can't, right? You're being mean to the LLM by asking it such questions. Don't be mean to the LLM. Set it up for success.

**[06:16](https://www.youtube.com/watch?v=himhGiWJXjo&t=376s)** Ask it to write Python code to solve the problem, and it works. And that's it. So when you're asking, and when we're asking our LLMs to figure out how to retrieve data, we just ask it to run Python code to fetch the data that we want.

**[06:31](https://www.youtube.com/watch?v=himhGiWJXjo&t=391s)** So if [on hold music] if the AI singularity is coming, get ready for the data singularity. Put everything together. If you're doing AI, you need access to data. If you're doing data and you wish that it could talk to your AI, if you have AI and data and you need to get it to talk to each other, come visit us

**[06:48](https://www.youtube.com/watch?v=himhGiWJXjo&t=408s)** at our booth. Everything's in the open at Hasura/Pacha DDN. Talk to you folks soon. Thank you for your time. [on hold music]
