---
title: "Cognitive Exhaust Fumes, or: Read-Only AI Is Underrated — Šimon Podhajský, Head of AI, Waypoint"
video_id: "u0TOSBbAw7c"
url: "https://www.youtube.com/watch?v=u0TOSBbAw7c"
upload_date: "2026-04-08"
date_precision: "exact"
duration: "11:31"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 1655
---

# Cognitive Exhaust Fumes, or: Read-Only AI Is Underrated — Šimon Podhajský, Head of AI, Waypoint

[Watch on YouTube](https://www.youtube.com/watch?v=u0TOSBbAw7c) · uploaded 2026-04-08 · 11:31 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/u0TOSBbAw7c-cognitive-exhaust-fumes-read-only-ai-is))

## Transcript

**[00:01](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=1s)** Hi, my name is Šimon. Today I'll talk about a personal AI system that knows you but won't do anything instead of you or on your behalf, and won't blow up your life.

**[00:13](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=13s)** So that's good. In the process, I'll talk about the risks of personal AI and how read-only AI systems like this one mitigate them.

**[00:21](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=21s)** Let's get started. The whole personal AI space is obsessed with agents that act on your behalf. I built something different.

**[00:30](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=30s)** The starting point, six sources, read access only, no write permissions. The limitation is fully intentional.

**[00:39](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=39s)** But first of all, what are cognitive exhaust fumes? What are they? It's my term for the digital activity that is a byproduct of your cognition, like exhaust fumes for a car engine.

**[00:50](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=50s)** Individually, it's just waste, but if you analyze the exhaust, you can diagnose the engine.

**[00:56](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=56s)** So let's see some examples of what the exhaust reveals.

**[01:00](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=60s)** What does this enable you to do? Three top uses I found: intention-action gaps, attention drift,

**[01:08](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=68s)** and relationship decay. No single source tells you any of this, and the cross-source ability is what these have in common. Your email client doesn't know what you journaled. Your task manager doesn't know what you're browsing.

**[01:23](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=83s)** The cross-source signal is the product. Let's take a closer look at the system.

**[01:29](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=89s)** Here it is, full in. Three zones. The sources are read-only. The AI never writes back to them. The workspace is where the analysis happens. The outputs land in a separate Obsidian vault for me to review, but it doesn't have to be a separate Obsidian vault.

**[01:45](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=105s)** It could be a separate Notion, separate text file, separate anything. Could be any other system. And that's the whole thing.

**[01:54](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=114s)** So what about applications? Let's start with a David Allen style Getting Things Done like spin on the weekly reflection. Based on the six sources, the AI synthesizes an occasionally brutal reflection on how you spent your week.

**[02:07](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=127s)** Let's look at a real example. Everything runs in Claude. I've stored this logic in the weekly reflection slash command slash skill. And what it does is it launches a Python script that gets all the data that come from the read-only sources and looks through them and creates structured outputs with

**[02:32](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=152s)** specified prompts that I've prepared. This takes a little bit of a while. It pings the Anthropic API to get those structured outputs back. And once it does, it will create a Markdown document that I will be able to review.

**[02:51](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=171s)** This is now all finished running, so it gives me an overview, and I can open it back up in Cursor and I'll convert it to a preview that's more readable and see that in fact, it does hit the themes of the week.

**[03:09](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=189s)** It does hit some of the tensions and conflicts that I need to think about.

**[03:14](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=194s)** Talks about my commitments and relationships, which is mostly notable by its omissions, and highlights the notable moments as well as reflection questions that I like to think about.

**[03:31](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=211s)** In short, this is not a productivity report. It's a reflection on how you're thinking, assembled entirely from exhaust.

**[03:38](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=218s)** Let's take another example. I like to discuss what I'm reading with others, but sometimes I think I shouldn't keep messaging the same three people about it. So I ask the AI, given my recent reading, who in my network should I be discussing this with?

**[03:53](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=233s)** This is the cross-source magic. Four data sources, none of which were designed to talk to each other, combined into an insight you'd never get from any single tool, and all read-only.

**[04:03](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=243s)** Nothing was sent, nothing was scheduled. Just a suggestion for me to act on if I choose.

**[04:10](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=250s)** Let me once again show you the demo.

**[04:14](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=254s)** Once again, this is a Claude skill, but in this case, I've hidden most of the pa- guts of the Claude skill into the cross-source query and ask for the specific question, uh, in plain language.

**[04:30](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=270s)** The plain language knows that it will auto, uh, that it will activate the specific skill for the cross-source queries, and it now goes through the databases that I've curated, that I have regular ingest for, looks through the Vivaldi SQLite database for the articles that I've been reading the most.

**[04:52](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=292s)** And after a while, it will figure out which of these articles, um, are most read, still open on tabs, and which people might be curious about it based on the profile.

**[05:08](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=308s)** Now, this is probably the weakest part. The Clay MCP takes forever to run, but it searches my CRM or my friend relationship system, I suppose so, FRM, for people who might be interested in articles on, on these topics.

**[05:27](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=327s)** Um, in this case, it's people interested in AI or people in European tech or people in education, which coincidentally are three things that I also am.

**[05:42](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=342s)** Now, as you might notice, this takes up a lot of tokens in the context window, so you probably don't want to do this in a session that is not clean, but it's not a problem if it, uh, messes up a little bit of the one million context window for 4.6, and then you clear it again.

**[06:02](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=362s)** So at this point, it's getting the responses from all of the Clay searches. It synthesizes the people that I should talk to, and it maps them to one article each.

**[06:16](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=376s)** That's what the... Or it's about to map them to one article each. Uh, this requires a little bit of, uh,

**[06:25](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=385s)** bash sorcery on behalf of Claude Code, but if you run it with auto to auto mode or --dangerously-skip-permissions, you can get rid of that as well.

**[06:34](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=394s)** And indeed, when I take a look at the first res- results, those look like the people that I might want to talk to that I haven't talked to yet about the kinds of articles that I've been reading.

**[06:46](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=406s)** So thank you, Claude. Right. In this case, it even found the author of the article that I was reading that's in my network, so I should give them a whirl.

**[07:13](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=433s)** In short, no source knows all of this. Your browser doesn't know your contacts. Your CRM doesn't know what you're reading. The exhaust does.

**[07:28](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=448s)** So why keep it read-only if it's so useful after all? Here's the thing about the risk involved. It's asymmetric. The downside of a read-only error is zero. I just ignore it.

**[07:39](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=459s)** The downside of a write error is unbounded, and personal AI operates in the highest stakes environment: your relationships, your career, your reputation.

**[07:51](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=471s)** I'd rather miss out on automated emails than have a misfire nuke my life.

**[07:57](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=477s)** But there's also a subtler philosophical argument, almost a matter of taste. Read-only isn't just safer, it produces better analysis. The moment your AI writes to your data sources, the exhaust fumes are contaminated.

**[08:10](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=490s)** You're no longer observing your cognition. You're observing a human AI hybrid, and you can't tell which patterns are yours. Sure, the observer changes your behavior too, but the feedback loop is mediated by you, not automated.

**[08:25](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=505s)** You read the reflection. You decide what to do. That's a different thing from the AI rewriting your draft. And there's an argument to be made that you don't want the AI to write your draft in the first place, that you should reclaim your agency.

**[08:39](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=519s)** That might be a hard sell for this crowd, I think, but worth considering.

**[08:44](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=524s)** At this point, you might be asking, why not throw all this into OpenClaw on a read-only mount? Which I have.

**[08:51](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=531s)** Here's the thing. The produce-- the observer produces more value per interaction by a wide margin. The agent saves me thirty seconds on a weather check. The observer shows me I've been avoiding my most important project for two weeks.

**[09:06](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=546s)** Not to mention that there's less risk of exfiltration and cognitive pollution.

**[09:13](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=553s)** The argument I'm making here is that read-only isn't a stepping stone to, quote unquote, real agents. It helps you do things well, yes, but it fits a different gap, serves a different need.

**[09:24](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=564s)** It's a different product category. The industry frames read-only as a limitation you graduate from. I think that's wrong. Observers and agents are different tools. A mirror isn't a broken butler.

**[09:40](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=580s)** So that's the value proposition. But I'd be doing you a disservice if I stopped here. Let's put on the paranoid hat.

**[09:50](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=590s)** What keeps me up at night? Let's start with the mosaic effect.

**[09:55](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=595s)** There's something called the mosaic effect, where you put together a lot of small pieces of information and you get a picture.

**[10:03](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=603s)** My own slide copy describes the security risk perfectly. The same cross-referencing that makes the system useful makes it a devastating target.

**[10:11](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=611s)** So careful there. The other side of the coin, Simon Willison's lethal trifecta. In case you don't know the lethal trifecta, it's a security risk model that combines three factors: private data, untrusted content, and external communications.

**[10:29](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=629s)** I initially thought read-only broke the lethal trifecta, and it doesn't, not fully. It removes the natural exfiltration cir-- uh, channels, but the third leg is any ability to communicate externally, and shell access still has that.

**[10:45](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=645s)** In short, the system isn't fireproof, and I'm not claiming that. Even in the best case scenario, I'm still sending data to Anthropic on a network that's mostly open with a lot more information lying around than is strictly speaking required.

**[11:00](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=660s)** I'm not claiming the system is secure. I'm claiming that I've thought about where it isn't, and I've decided which risks I'm willing to carry. It's different from not knowing.

**[11:09](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=669s)** The worst security posture is the one you haven't examined.

**[11:14](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=674s)** With that said, I still think there's something worthwhile to be learned from all this. Your digital exhaust is the most underused data set you own. Reflect on it and use it to make yourself better.

**[11:26](https://www.youtube.com/watch?v=u0TOSBbAw7c&t=686s)** Thanks for listening.
