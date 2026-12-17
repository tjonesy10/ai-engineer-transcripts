---
title: "Don’t get one-shotted: Use AI to test, review, merge, and deploy code — Tomas Reimers, Graphite"
video_id: "H6MrR5NbTZA"
url: "https://www.youtube.com/watch?v=H6MrR5NbTZA"
upload_date: "2025-06-27"
date_precision: "exact"
duration: "5:45"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1117
---

# Don’t get one-shotted: Use AI to test, review, merge, and deploy code — Tomas Reimers, Graphite

[Watch on YouTube](https://www.youtube.com/watch?v=H6MrR5NbTZA) · uploaded 2025-06-27 · 5:45 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/H6MrR5NbTZA-dont-get-one-shotted-use-ai-test))

## Transcript

**[00:00](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=0s)** [upbeat music] Awesome.

**[00:15](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=15s)** Uh, hi, everyone. My name is Tomas. I'm one of the co-founders of Graphite. Graphite is an AI code review, uh, company. So to give some context on sort of where we see the industry right now and where we see it going.

**[00:28](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=28s)** Software development currently, and has always had, two loops. The inner loop, which is focused on development, and the outer loop that's focused on review. Developers spend time in the inner loop.

**[00:39](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=39s)** They get their code working. They get the feature the way they want it, and then they go ahead and they move it to the outer loop, where it's tested, reviewed, merged, deployed.

**[00:48](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=48s)** We're seeing the inner loop change right now more than we've ever seen it. More developers are using AI than ever. I think right here we have some statistics from the GitHub Developer Survey.

**[00:56](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=56s)** Nearly every developer surveyed used AI tools both inside and outside of work, and forty-six percent of GitHub is being written by Copi-- uh, code on GitHub is being written by Copilot.

**[01:06](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=66s)** We're seeing more and more code being written by AI. Here we have some statistics around how code has changed over time and how some people predict it will change.

**[01:16](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=76s)** And even if we take a more pessimistic view of that, we still see the way the world's going as just more and more and more code being written by AI.

**[01:26](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=86s)** The inner loop is changing, you know? AI is making more, uh, developers more productive. Developers are now producing higher volumes of code, but that code still needs to be reviewed.

**[01:38](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=98s)** When we first started looking at this, when we first started building, uh, Diamond, our AI code reviewer, about a year ago now, what we found was we read a lot of articles that scared us a lot.

**[01:48](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=108s)** We were seeing within our or-own organization a lot of developers adopting AI tools, but we were also seeing a problem. AI can hallucinate, it can make mistakes, and almost more scarily, it can make security vulnerabilities.

**[02:00](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=120s)** For us, what we saw was that while the inner loop was getting sped up by AI, the outer loop was rapidly becoming the bottleneck. Um, we were seeing tools like Cursor, Windsurf, Copilot, v0, Bolt, all of those producing larger volumes of code than we were used to, than we'd ever seen before.

**[02:17](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=137s)** But we were also seeing our developers suddenly have to review higher volumes of code, test higher volumes of code, merge higher volumes of code, and deploy higher volumes of code.

**[02:26](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=146s)** That's what brought us to say, "There has to be a new outer loop here." This-- The way that things are going, this isn't going to work. We're going to break down.

**[02:35](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=155s)** We're watching the problems that used to only ail large companies start to ail all companies, where we were seeing companies deal with higher and higher and higher volumes of code.

**[02:44](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=164s)** The requirements for the new outer loop then look a lot like the problems that larger companies have always had to deal with. You need tools to better prioritize, track, and get notified about pull requests.

**[02:54](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=174s)** You need driver assist features to help reviewers focus and streamline the code review process. You need optimized CI pipelines and merge queues to be able to handle the sheer volume of code changes that are now happening, and you need better deployment tools.

**[03:06](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=186s)** So, um, when we first started looking at this through sort of an AI-first lens, we started to see that, well, the problems are being created by AI, they can also probably be solved by AI.

**[03:19](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=199s)** We can probably start to streamline a lot of these processes which have previously had to been manual, previously were parts of the process that developers did not enjoy, did not want to do.

**[03:27](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=207s)** Um, we wanted to see self-driving code review solutions where we no longer had to do those very manual and painful parts of review, but we could actually start to really focus on what matters most to the developers, making sure that your product can get out to users and that the features work as expected.

**[03:41](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=221s)** Um, we were seeing that AI-generated feedback wasn't perfect, and because of that, we were starting to think that bots weren't enough. I think an early, an early vision of ours was, well, can we solve this by just adding AI teammates, right?

**[03:53](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=233s)** Maybe it's background agents, maybe it's reviewers, maybe it's a whole lot of teammates to the workflow. And while we think that's part of the story, we don't think that's enough.

**[04:00](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=240s)** We think that, as we've built with Diamond, that your entire tool chain has to be AI native, not just your IDE. If you really are going to embrace AI in the age of development, if you're gonna accept the fact that developers are gonna be orders of magnitude more productive than they ever have before, you need tooling that

**[04:15](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=255s)** reflects that. We started by building Diamond, so the winning AI code review platform, with high signal, low noise, has a deep understanding of the code base and change history.

**[04:26](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=266s)** We summarize, prioritize, and review each change, and we integrate with your CI and your testing infrastructure to correct, uh, to summarize errors and correct failures. Um, our hope with it and what we've started to see as we've rolled it out to larger and larger customers and enterprises too, is we reve-- we reduce code review cycles, we enforce

**[04:45](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=285s)** quality and consistency, and we keep your code private and secure. Um, it's high signal, it's zero setup, it's actionable with one-click suggestions, and it's customizable. It's already being used by some of the fastest moving companies in the world.

**[04:57](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=297s)** It's expanding a lot more than we can even say publicly, um, a-and I hope that you all will embrace the idea that AI can change your entire developer workflow, not just your IDE.

**[05:08](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=308s)** Um, by the numbers, we see comments that our AI bot leaves to be downvoted at less than a four percent rate and to be accepted, meaning integrated into the pull request, um, that they were left on at a higher rate than human comments are.

**[05:20](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=320s)** Human comments are integrated about somewhere between forty-five and fifty percent. We're watching our Diamond comments be accepted about fifty-two percent. We've spent a lot of time tuning that. That's, that number is actually new as of March for us.

**[05:30](https://www.youtube.com/watch?v=H6MrR5NbTZA&t=330s)** Um, that's, that's what I have to tell you around Graphite, um, what I have to tell you around Diamond. I hope you give it a shot, and, and thanks for having me. [upbeat music]
