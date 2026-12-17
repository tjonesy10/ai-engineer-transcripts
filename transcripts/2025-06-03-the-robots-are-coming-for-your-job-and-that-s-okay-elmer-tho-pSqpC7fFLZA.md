---
title: "The Robots are coming for your job, and that's okay - Elmer Thomas and Maria Bermudez"
video_id: "pSqpC7fFLZA"
url: "https://www.youtube.com/watch?v=pSqpC7fFLZA"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "8:57"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1254
---

# The Robots are coming for your job, and that's okay - Elmer Thomas and Maria Bermudez

[Watch on YouTube](https://www.youtube.com/watch?v=pSqpC7fFLZA) · uploaded 2025-06-03 · 8:57 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/pSqpC7fFLZA-robots-are-coming-your-job-thats-okay))

## Transcript

**[00:00](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=0s)** Hello, everyone. I'm Elmer Thomas, Principal Developer Educator at Twilio. Welcome to the AI Engineer World's Fair. Our talk today is called The Robots Are Coming For Your Job, And That's Okay.

**[00:11](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=11s)** Don't worry, the title is tongue-in-cheek. I'm here to show you why AI isn't something to fear, it's something we can embrace to work smarter. In the next few minutes, you'll see how our relatively tiny docs team uses AI agents to turbocharge workflows instead of trying to replace ourselves.

**[00:27](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=27s)** We'll look at the pain points, the agents we built, and the guardrails that keep us accurate. I've been a developer and builder for decades. Trends come and go. AI is the latest big one.

**[00:37](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=37s)** Like many of you, I wondered how it would change our day-to-day work. Today, you'll see what we've learned, warts and all. My colleague, Maria Bermudez, a lead developer of our AI docs buddy and resident backlog-busting coffee fanatic, will drive a live agent walkthrough, so you can judge the results yourself.

**[00:55](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=55s)** Here's a game plan. We'll cover the pain, our agent architecture, Maria's demo, and a roadmap that you can steal for your own team. Let's dive in. Picture this, a tiny docs team, a flood of Jira tickets.

**[01:11](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=71s)** Three headaches jump out. Number one, error-prone first drafts from hundred-plus product teams. Two, time sink grooming, like style checks, alt text, SEO. Three, hallucination risk if we let GenAI run wild.

**[01:25](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=85s)** We needed leverage, not burnout. Instead of one megabot, we built six single-purpose agents behind a simple Next.js front end. The automated edum- editor fixes grammar, formatting, and accuracy.

**[01:42](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=102s)** Image alt text gen- text generator gives you instant accessibility wins. The jargon simplifier turns dev speak into plain English. SEO metadata provides title and description and character, keeping it character count safe.

**[01:58](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=118s)** The docs outline builder recommends nav and structure. That's coming soon. Super excited about that. Our Slack back bot helps triage help channel requests. Each agent tackles a repetitive, well-scoped job, so humans can focus on judgment and clarity.

**[02:16](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=136s)** Rule of thumb, pick tasks that are repeatable, high volume, and low creativity. That's the sweet spot for an AI helper. Here's the flow behind every request. We have a Next.js UI that feeds into a custom GPT-4-01 agent.

**[02:39](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=159s)** We use the appropriate model for the particular job. The custom GPT is, it has our style guide, and it has our rubric that is baked in. It's actually retrieved from an Airtable so that folks can easily collaborate on it.

**[02:56](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=176s)** We have a validation layer that includes Vale linting and CI/CD tests. The GitHub PR adds code owner review and makes it much easier for us to scrutinize the changes that the agents are suggesting.

**[03:12](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=192s)** A human hits the merge only when it's right, and usually, we have built into their product and engineering reviews as well. So we have several human eyes before we actually consider hitting that merge button.

**[03:29](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=209s)** This layered approach, it crushes hallucinations without slowing us down. Maybe not crushes them, but it reduces them significantly. All right. It's time to prove this isn't vaporware. I'm handing the screen to Maria Bermudez, the brains behind much of the AI docs buddy code.

**[03:49](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=229s)** Maria, take it away.

**[03:51](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=231s)** Thank you, Elmer. So real quick, I wanna show you how we use Copilot to auto-generate our overview and release notes page. And from here, you can get into any of the agents that you want to work with.

**[04:02](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=242s)** So I'm gonna start with the automated editor. One cool thing about this is you not only can load an MDX file, uh, a Markdown file, but you can also plug in a live URL, and I'm gonna do that option right now.

**[04:16](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=256s)** This does take a little while, so we added this graphic here because we're using the o1 model. We've done a lot of experimentation and figured out this is the best model to consistently apply our style guide and rubric.

**[04:31](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=271s)** And here you go. And then on the...

**[04:35](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=275s)** It shows you the diff of what it changed, and, uh, in the changes made tab, you actually have a list of, um, explanation of the original text, the revised text, and what it changed and what style guidance and rubric item the changes pertain to.

**[04:53](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=293s)** Um, it's not perfect, as, as you can see. Like, um, sometimes it catches that there's a missing SEO description, but other times it doesn't. So luckily, we have an SEO metadata generator, and I'm going to plug in this page into that one.

**[05:12](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=312s)** So what I'm actually gonna do is I'm going to upload the file

**[05:18](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=318s)** and then go back to Conversational Intelligence. So now I'm going to generate SEO metadata for that same page that we just edited.

**[05:41](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=341s)** And there you go. So it generates the meta titles. You have to specify if you don't want that, and then it gives you the meta description, um, accounting for character limitations.

**[05:52](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=352s)** And now I'm gonna show you the alt text generator.

**[05:56](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=356s)** It has the same option that we have, where you can plug in a live URL, but I'm gonna show you, um, picking multiple pages and

**[06:06](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=366s)** Having our agent generate alt text for all of those images. So I'm gonna click on Generate alt text now.

**[06:16](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=376s)** And you see how quickly that got done, and it also conforms to the format that we require from our docs platform.

**[06:25](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=385s)** And lastly, I'm gonna show you the jargon simplifier. So you can take whatever, like, pages that you're reviewing. This is really helpful, not only for writing, but when we're re-reviewing a pull request, and it gives us, like, a good way to provide quick edits to those pages.

**[06:43](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=403s)** So I'm gonna plug in a text that I've prepared, and I'm going to click on Simplify.

**[06:56](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=416s)** And there you go. It also gives you a diff like our n- our editor. And on the next tab, you have the revised text that you can quickly copy and apply as a pull request, uh, comment or just edit the file directly.

**[07:12](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=432s)** And that's it. We're working on making our agents talk to each other eventually, but we, we have a lot of work to do on that front.

**[07:20](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=440s)** Thank you, Maria. That was wonderful. Now, tools alone don't guarantee quality. Our guardrails tackle three big risks. Hallucinations, we use tools like Vale Lint and CI Test to help mitigate that in combination with the various eyes of, of human stakeholders.

**[07:41](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=461s)** Bias, dataset tests and prompt audits are the way to tackle those issues. Stakeholder misalignment, so weekly PR reviews. Sometimes these are compressed into days and sometimes hours.

**[07:57](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=477s)** And we also have Slack feedback loops, generally with the product managers and engineering team. These feedback cycles, they let us tune the prompts continuously instead of hoping the model magically stays perfect.

**[08:12](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=492s)** S- Now, please steal this three-step playbook. Identify one pain that's killing throughput. Two, pick a single task that's repeatable and rule-based. And then three, loop with your users weekly at least.

**[08:27](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=507s)** Ship, measure, and refine. Stack a few of these wins and watch your team's velocity jump. Thanks again to the AI Engineer World's Fair team for hosting us, and thanks to you for spending time with us today.

**[08:42](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=522s)** Big shout out to Carly Vanderwert, our manager at Twilio, who keeps encouraging us to push the boundaries with AI, along with the rest of our leadership. We appreciate your attention.

**[08:53](https://www.youtube.com/watch?v=pSqpC7fFLZA&t=533s)** Now go build something amazing with AI.
