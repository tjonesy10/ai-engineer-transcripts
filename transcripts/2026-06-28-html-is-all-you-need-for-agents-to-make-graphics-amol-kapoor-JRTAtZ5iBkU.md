---
title: "HTML is All You Need (for Agents to Make Graphics) - Amol Kapoor, Nori"
video_id: "JRTAtZ5iBkU"
url: "https://www.youtube.com/watch?v=JRTAtZ5iBkU"
upload_date: "2026-06-28"
date_precision: "exact"
duration: "7:00"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1119
---

# HTML is All You Need (for Agents to Make Graphics) - Amol Kapoor, Nori

[Watch on YouTube](https://www.youtube.com/watch?v=JRTAtZ5iBkU) · uploaded 2026-06-28 · 7:00 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/JRTAtZ5iBkU-html-is-all-you-need-agents-make))

## Transcript

**[00:06](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=6s)** [upbeat music] Hi, I'm Amol, CEO of Nori Agentic. We deploy an AI employee that understands your company, your code, docs, Slack, and other kinds of data.

**[00:23](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=23s)** We spend a lot of time thinking about how coding agents really work. Most people think coding agents only write code, but if you ask me, that's just bad marketing.

**[00:33](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=33s)** Forget the name for a second. Coding agents can do almost anything. There's just one trick: You have to be able to think like an agent to get it to do what you want it to do.

**[00:44](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=44s)** Today, we're gonna talk about how we use coding agents to do something most people think agents are terrible at: make visual artifacts, like slides, docs, and yeah, even video.

**[00:59](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=59s)** Every day, the world pours something like thirty-four thousand human years into making slide decks. Most of that time isn't the thinking, it's the fiddling. A deck that takes ten hours should really take about twenty-five minutes once you remove all the formatting and the branding and the moving things around.

**[01:18](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=78s)** Say you need to make a slide. What do you do? You open a tool, PowerPoint, Slides, Figma, Canva, and then you start manipulating a canvas. Every one of these tools is built for human hands and human eyes.

**[01:33](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=93s)** Click, drag, drop, resize, snap to grid, all motions and patterns that make sense for our geospatial view of the world. There is a data structure underneath, but it's in a format that only the application can read.

**[01:47](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=107s)** What happens when you hand these tools to an agent? Well, the output comes out all wrong. Things overlap in weird ways. You can't see the text. There's no alignment.

**[01:56](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=116s)** It's just garbage. AI skeptics say that it's not just the tools. Agents fundamentally can't reason about space, and there are whole benchmarks, like ARC-AGI, that are built exactly around that premise.

**[02:10](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=130s)** There's a famous little test for this from developer Simon Willison. He asks every new model the same thing: "Can you draw a pelican riding a bicycle?" But there's a trick.

**[02:21](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=141s)** The agent is only allowed to use SVG. It's a quick gut check for whether a model can reason about space at all. Here are some examples of what the models actually give you on this test, and yeah, these are pretty bad.

**[02:35](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=155s)** Like, genuinely, deeply, really bad. So does that mean it's hopeless? Agents are just doomed to be bad at graphics? No, I don't think so. If you ask me, it's not the model, it's the medium.

**[02:49](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=169s)** If I asked you, someone who is presumably human, to handwrite an SVG of a pelican, you wouldn't be able to do that either. SVGs are just a wall of numbers.

**[03:00](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=180s)** You can't go from a wall of numbers to a pelican. You just can't see that way. That's just not how people think. We think graphically, so we build tools that let us draw on a canvas.

**[03:12](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=192s)** Figma MCPs, PowerPoint CLIs, screenshot and replace loops. What do all of these agent tools have in common? They all approach the problem like a human, but an AI is not a human.

**[03:25](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=205s)** Asking an AI to use a canvas is like asking a human to write SVG by hand. It doesn't really make sense. You need to give the AI tools based on how it thinks, not in pixels, in language.

**[03:37](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=217s)** Words, tokens, structure, that is its native medium. Imagine a language that's incredible at describing layout, that models have seen and trained on billions of examples of, that they understand intuitively, that renders to pixels and can run everywhere.

**[03:57](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=237s)** Oh, right. HTML lets a model think in structure. HTML tags have meanings built into the language, a heading, a chart, a grid, and the browser turns it all into pixels, so the model never actually places a coordinate, and you can get all sorts of visual effects, charts and layouts, fonts and motion, all of it for free.

**[04:19](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=259s)** Remember that pelican from earlier? Now ask it to do the same exact task, but in HTML. Same bird, but now it's in a structure that the model can reason about, and you can read and theme and edit every single line of it.

**[04:34](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=274s)** I spent my whole life building slide decks with PowerPoint, so I always thought that those two things, slide decks and PowerPoint, were synonyms. But that's just not really true, is it?

**[04:44](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=284s)** PowerPoint is a tool that you use to make slide decks. The deck itself, that's just the presentation mode, and as it turns out, no one in your audience is gonna care how you got to the presentation mode.

**[04:58](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=298s)** The editing format is totally arbitrary, so you can just pick the editing format that the agents are already good at, HTML, and if you need to, render to a different format, like PDF, later on.

**[05:11](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=311s)** We use this HTML trick to build all of our slide decks, our board decks, and our sales decks. These are real things that we actually present and send out constantly.

**[05:20](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=320s)** We use it for our docs too. It gives our docs color and vibrancy, all while following our brand. And of course, we also use it to make videos, like this one.

**[05:31](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=331s)** What you're watching is just HTML and CSS. It's literally just divs all the way down.

**[05:40](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=340s)** Almost everything is better with a little structure and a little bit of color. Plain text is a choice, generally a choice of convenience, but it's usually the wrong one if you're actually trying to create something of use.

**[05:53](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=353s)** Now, I do want to take a quick beat here and point out that a beautiful deck on its own is generally not worth anything. You still have to go and get all of that content, all of the things that actually populate that deck, right?

**[06:05](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=365s)** Well, again, we can think like the model. If you just give the model access to your data, say, your call transcripts or your emails, you can have the model build the deck end to end.

**[06:17](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=377s)** Let your agents do all the grunt work while you focus on vision and story. That's what Nori Sessions lets you do. I've built entire board decks from my phone on the subway during my commute.

**[06:29](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=389s)** Why? Because our Nori bot lives in the fabric of our company. Of course, Nori ships with everything you need to make this all work, so don't bother reinventing the wheel.

**[06:39](https://www.youtube.com/watch?v=JRTAtZ5iBkU&t=399s)** That's my little spiel. Thanks for listening. If you have just one takeaway, it's this: Stop thinking like a user. Think like the model. Give it the right language, and for graphics, all you need is HTML. [upbeat music]
