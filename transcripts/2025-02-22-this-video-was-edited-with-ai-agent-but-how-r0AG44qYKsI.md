---
title: "This video was edited with AI agent. But how?"
video_id: "r0AG44qYKsI"
url: "https://www.youtube.com/watch?v=r0AG44qYKsI"
upload_date: "2025-02-22"
date_precision: "exact"
duration: "5:00"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 535
---

# This video was edited with AI agent. But how?

[Watch on YouTube](https://www.youtube.com/watch?v=r0AG44qYKsI) · uploaded 2025-02-22 · 5:00 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/r0AG44qYKsI-this-video-was-edited-ai-agent-but))

## Transcript

**[00:00](https://www.youtube.com/watch?v=r0AG44qYKsI&t=0s)** [on-hold music]

**[00:30](https://www.youtube.com/watch?v=r0AG44qYKsI&t=30s)** Today, we're tackling a paper that's basically legendary, at least in the world of natural language processing. NLP, for those in the know.

**[00:38](https://www.youtube.com/watch?v=r0AG44qYKsI&t=38s)** Right. Attention is all you need. It's not just a catchy title.

**[00:41](https://www.youtube.com/watch?v=r0AG44qYKsI&t=41s)** Definitely not.

**[00:51](https://www.youtube.com/watch?v=r0AG44qYKsI&t=51s)** OCaml, a general-purpose functional programming language that is also an imperative language and also an object-oriented language. It is what Haskell wishes it could be.

**[01:04](https://www.youtube.com/watch?v=r0AG44qYKsI&t=64s)** Hey everyone. My name is Muhtesem, and I'm excited to talk about the world's first open source video editing agent.

**[01:13](https://www.youtube.com/watch?v=r0AG44qYKsI&t=73s)** Backstory is that we needed some automatic tool to edit videos for Reskill.io, a platform for personalized learning. While doing so, we quickly realized limitations of FFmpeg and started looking for more intuitive and flexible alternatives.

**[01:28](https://www.youtube.com/watch?v=r0AG44qYKsI&t=88s)** Remotion was nice, but it did rely on server-side rendering. After trying out Core, we really liked the API as it did not require the separate rendering backend. We met with the author of the library and decided to collaborate and build this agent together.

**[01:47](https://www.youtube.com/watch?v=r0AG44qYKsI&t=107s)** The Core library from Diffusion Studio can do complex compositions via JavaScript, TypeScript-based programmatic interface, meaning we can use LLM to generate code to run this. And if we take a step further and let our LLM write its own action in code, it's a perfect match, simply because code is the best possible way to express actions performed by

**[02:12](https://www.youtube.com/watch?v=r0AG44qYKsI&t=132s)** a computer. Lastly, multiple research papers have shown that having LLM tool calling in code is much better than in JSON.

**[02:25](https://www.youtube.com/watch?v=r0AG44qYKsI&t=145s)** Now, let's take a look at current architecture. Agent starts a browser session using Playwright

**[02:33](https://www.youtube.com/watch?v=r0AG44qYKsI&t=153s)** and connects to operator UI. This web app is video editing UI designed specifically for AI agents. It renders video directly in browser using WebCodecs API.

**[02:47](https://www.youtube.com/watch?v=r0AG44qYKsI&t=167s)** It also has helper functions for transferring files from Python to browser and back via Chromium DevTools Protocol.

**[03:00](https://www.youtube.com/watch?v=r0AG44qYKsI&t=180s)** This is a typical flow of agent. We have three main tools, VideoEditingTool, DocsSearchTool, and VisualFeedbackTool. First, a VideoEditingTool generates code based on user prompt and runs it in browser.

**[03:15](https://www.youtube.com/watch?v=r0AG44qYKsI&t=195s)** If additional context is needed, DocsSearchTool uses RAG to pull the relevant information. After each execution step, a composit- the compositions are sampled currently at one frame per second, and they are, they are fed to VisualFeedbackTool.

**[03:34](https://www.youtube.com/watch?v=r0AG44qYKsI&t=214s)** VisualFeedbackTool can be thought as a generator and discriminator, like in famous GAN architecture.

**[03:43](https://www.youtube.com/watch?v=r0AG44qYKsI&t=223s)** After the VisualFeedbackTool gives green light, the agent proceeds to render the composition.

**[03:53](https://www.youtube.com/watch?v=r0AG44qYKsI&t=233s)** We also shipped llms.txt, which is essentially robots.txt, but for agents. You can see sample in the screen. llms.txt, in addition with specific template prompts, will take you far in your video editing journey.

**[04:12](https://www.youtube.com/watch?v=r0AG44qYKsI&t=252s)** While, while you can bring your own browser and run the agent, the current setup is also flexible enough to let the agent connect to a remote browser session via WebSocket, and each agent can get a separate browser session, which is GPU accelerated.

**[04:31](https://www.youtube.com/watch?v=r0AG44qYKsI&t=271s)** And of course, there's a load balance, load balancer behind this.

**[04:38](https://www.youtube.com/watch?v=r0AG44qYKsI&t=278s)** Of course, the first version of the agent is in Python, but TypeScript implementation is underway. As the fame, famous saying goes, "Any applications that can be written in TypeScript will be written in TypeScript."

**[04:54](https://www.youtube.com/watch?v=r0AG44qYKsI&t=294s)** Thank you very much. This was collaboration between Diffusion Studio and Reskill.
