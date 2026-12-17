---
title: "Amp Code: Next Generation AI Coding – Beyang Liu, Amp Code"
video_id: "gvIAkmZUEZY"
url: "https://www.youtube.com/watch?v=gvIAkmZUEZY"
upload_date: "2025-12-22"
date_precision: "exact"
duration: "18:31"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3875
---

# Amp Code: Next Generation AI Coding – Beyang Liu, Amp Code

[Watch on YouTube](https://www.youtube.com/watch?v=gvIAkmZUEZY) · uploaded 2025-12-22 · 18:31 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/gvIAkmZUEZY-amp-code-next-generation-ai-coding))

## Transcript

**[00:12](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=12s)** [upbeat electronic music] How's everyone doing today? Great. Yeah, cool. Pretty cool conference, huh? Um, so yeah, my name is Beyang. I'm here to talk about Amp.

**[00:28](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=28s)** Amp is an opinionated frontier agent. Uh, so before I get into what that means, uh, who are we? Uh, we're the bunch of weirdos downstairs at the booth with the weird pied piper dude on the floating golden fish. [laughs]

**[00:41](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=41s)** Uh, and I think that kinda captures the ethos of what we're trying to do, uh, with Amp. We're trying to lean into that sense of awe and absurdity that I think we all experience right now living in this weird world we're living in, where agents are writing an increasingly, uh, large amount of, of our code.

**[00:58](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=58s)** Uh, and it's just kinda, like, weird and magical. Like, if you imagine how you were working, like, a year ago compared to how you're working now, it, it feels completely different.

**[01:06](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=66s)** And so we're embracing that sense of change, and we really wanna be the agent research lab that's sorta like living one year in the future and figuring out how this all kinda pans out.

**[01:16](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=76s)** Okay, so what is Amp actually? Well, it's a, it's a coding agent that you can invoke from the terminal, so here's our terminal UI. Uh, we actually ended up building a complete terminal UI framework up from scratch because we wanted to take advantage of all the capabilities of modern terminals.

**[01:31](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=91s)** And one of the balances we try to strike in, in this UI is we try to show the right amount of information to the user that conveys what the agent is doing without overwhelming you with, you know, every single token of explanation, uh, that the model is generating.

**[01:44](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=104s)** We stream the diffs that it's making, uh, we show you what CLI commands it's using, and if you look in the bottom right-hand corner there, you'll see a little Emacs 30.1 thing.

**[01:53](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=113s)** This also connects to the editor that you're using, where it collects diagnostics. So Emacs, Neovim, JetBrains. Uh, you can connect the, the CLI to your editor, uh, to collect additional information that's relevant to the task at hand.

**[02:06](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=126s)** And so this particular video is just Amp implementing a small feature to itself. Uh, we asked it actually to ha- add a little Help button in the bottom left-hand corner.

**[02:15](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=135s)** Uh, and so that's just a quick demo to show you that, uh, the agent is pretty good at finding the relevant context and iterating towards that. Uh, we also have an editor experience.

**[02:24](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=144s)** Uh, so we've not found the motivation yet to fork VS Code. Maybe we will in the future, but right now, this installs into VS Code or any of its derivatives, Cursor, Windsurf, uh, Antigravity.

**[02:37](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=157s)** Um, and the idea here is you really write all your code through this agent panel, at least I do. Um, uh, I, I actually spend very little time, you know, actually manually editing code now.

**[02:48](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=168s)** And one of the bottlenecks we identified in the editor is, I don't know about you, but I spend most of my time effectively doing code review now, um, just in the editor, trying to read through all the agent output.

**[02:56](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=176s)** That's the thing that constrains me from, uh, fully parallelizing, you know, two, three X, uh, the number of agents that I can run at, at, uh, a given time.

**[03:04](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=184s)** So we built a, a re- review interface that I'll talk about, uh, more in depth, uh, in a bit, that, uh, kind of helps you streamline that process, guides you through the process of understanding what the agent wrote, so that you can ensure that you're not shipping something that's super sloppy or spaghetti.

**[03:19](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=199s)** Okay, so I hear all of you thinking like, "Okay, yeah, yeah, it looks pretty, but what actually is different?" You know, "Why is this better than the, like, other coding agents, uh, here?"

**[03:31](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=211s)** And I think the best way to convey this is, I'm not gonna try to convince you that it's better. I think that is ultimately up to you trying different things out and seeing what actually works.

**[03:39](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=219s)** But I am gonna try to convince you that we're thinking about things in a very different, opinionated, and weird manner. So I wanna take you on the journey of us building Amp and all the different sorta contrarian or spicy takes that we've made, uh, decision-wise in the architecture of, of the agent along the way.

**[03:57](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=237s)** Okay, so let's start at the beginning. Um, hello agent. What is an agent at its core? Well, all an agent is, as I'm sure most of you know, uh, is it's a for loop, uh, with tool calls and a model, uh, in the middle.

**[04:10](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=250s)** And the reason I wanna present this slide is because thinking of it this way really tells you what sorta levers you have to pull as a builder of agent.

**[04:19](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=259s)** Uh, there, there's certain things that you can change. You can change the choice of model, you can change the tool descriptions, and you can change, uh, how the model iterates with those tools, and those are effectively your levers.

**[04:29](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=269s)** Seems like a few amount of levers but, you know, just like programming languages, all those are syntactic sugar around if statements and for loops. You know, you can get a surprisingly wide variance of behaviors and complexity out of that.

**[04:40](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=280s)** And so one of the key levers in building any agent is the set of tools, and these days you cannot talk about tools without talking about MCP. So one of the early decisions we had to make in building Amp is, how much do we invest in the MCP integrations?

**[04:53](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=293s)** And MCP is this amazing new protocol that's gotten everyone and their mom thinking about how to provide context to agents. Um, should we lean into that, or should we start building our own custom tool set?

**[05:03](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=303s)** And our very opinionated take, I think this is maybe, you know, less controversial now than it was, you know, back in, in April, was that we should really actually focus most of our attention on the core, uh, set of tools within Amp, and that's really for two reasons.

**[05:18](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=318s)** One is because the more you work with agents, the more you find, uh, out that what you're trying to do is identify these feedback loops and help the agent close them.

**[05:27](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=327s)** And in order to do that, you need a refined tool set that is really geared toward helping the agent find those loops, and you cannot do that with MCP servers.

**[05:35](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=335s)** The creator of the MCP server doesn't know what your agent is trying to do, and so they're not gonna tune the tool descriptions to what you're trying to accomplish.

**[05:42](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=342s)** And then the second piece of this is context confusion. So the more tools that you add into the context window, uh, the more things that the agent has to choose from.

**[05:49](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=349s)** And if the tools aren't relevant to the task at hand, it ends up getting confused. So we leaned hard into this, uh, custom tool set, and you'll see a little bit more about that in just a little bit.

**[05:58](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=358s)** But before that, I wanted to call out another issue with, uh, tool uses, which is it's not just tool descriptions that eat up context, it's the tool calls themselves that also eat up context.

**[06:08](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=368s)** And so everyone who's built an agent has run into a context exhaustion problem, where, you know, if you use any sort of coding agent, if it's good, it's gonna go out and try to find a bunch of relevant context by grepping and reading files first, and by the time it gets to editing, there's only a small amount

**[06:21](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=381s)** of context window left, and so maybe it has to stop prematurely. And so the naive way to fix this is just to prompt it to, you know, do less reads, so you can do more iterations on the edit side.

**[06:31](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=391s)** But then this leads to another failure mode, which I call the doom loop mode, which is it doesn't gather enough context in the beginning, and so it ends up not figuring out what it needs to do and just tr- retries the same thing over and over again.

**[06:42](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=402s)** And so the way to solve this is really with, uh, subagents. So subagents are the analog to subroutine calls in regular programming languages. It's how you can factor out the context window used for a subtask into a separate context window, which is the subagent's context window.

**[06:55](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=415s)** Uh, it can do all the things it needs, and then at the end of the day, it only returns the relevant results to the main, uh, agent window. So it, subagents are effectively a way to conserve and extend the context window of your main agent.

**[07:05](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=425s)** Uh, so subagents. Subagents are great. I think everyone, uh, building agents has probably heard of or, or used subagents, uh, so far. But I think we have a unique take on subagents, which is we're not really doing generic sub, uh, subagents, where you kind of like tweak the system prompt and tweak the tool set a little bit.

**[07:21](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=441s)** We've really leaned into our subagents. Uh, and so we have, uh, three to four really core subagents that really extend the functionality and capability, uh, of Amp itself. The first one is something that we call the Finder.

**[07:34](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=454s)** This is effectively our code base, uh, search subagent. It's gone through, uh, an evolution of models, and we've ended up at the point now where we're using a relatively small and quick model to drive a limited tool set that we found really is optimal for quickly discovering, uh, relevant context from the code base.

**[07:51](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=471s)** Another subagent that we've implemented is this thing that we call the Oracle. So this is how Amp does reasoning. So in contrast to most agents, which, uh, you know, implement reasoning in the model selection part of the experience, we found the best way to implement reasoning models, uh, is really through a subagent.

**[08:08](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=488s)** What that allows you to do is preserve the relative, like, snappiness, uh, in the main agent, as well as its ability to, to use a variety of different tools, and then only when you need to debug a tricky problem or plan something very nuanced, it drops into this Oracle subagent and figures things out.

**[08:24](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=504s)** And this is something that's, like, kind of magical. It's like any time the main agent has trouble, uh, figuring out something, and I'm like, "I don't want to spend like one to two hours going down this rabbit hole," I just, like, tag the Oracle.

**[08:34](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=514s)** So, like, invoke the Oracle, think really hard. I go, like, Alt + Tab, check my email for a bit, and sometimes it takes a few minutes because it's thinking really deeply, but I think like four, uh, out of five times, it just magically finds, uh, uh, the, the underlying issue.

**[08:47](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=527s)** We also have a Librarian subagent, which is meant to fetch context beyond the code base, so from libraries and frameworks that you depend on. And then there's a new experimental subagent that we call the Kraken.

**[08:57](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=537s)** Uh, its job is it doesn't edit code files, uh, one by one. Uh, it really is all about writing codemods to do these kind of like large scale re- refactors.

**[09:05](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=545s)** So we're leaning hard into the subagents, and, uh, that's really in contrast to a lot of the existing, uh, coding agents. I think almost every other coding agent implements a model selector as one of the core, uh, UX components.

**[09:17](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=557s)** And we just don't think that this is the architecture of the future. I get that, you know, developers like choice, or at least the, the possibility of choice, but the problem with choice is that there's also a paradox of choice.

**[09:28](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=568s)** The more choices that you have, the more, uh, kind of like cognitive burden it is to choose from these different models. And that means at the architectural level, if you have N different models and one agent harness that you can only lightly customize each model, it means you're never really optimizing for what any o- one given model,

**[09:45](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=585s)** uh, can do. And so Amp's architecture is much more agent-oriented. We have two top-level agents, a smart agent and a rush agent, and the smart agent is the one that has access to all those fancy subagents and can do a lot of things.

**[09:57](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=597s)** It's, it's a little bit slower, but you can hand it more complex instructions. And then the rush agent is for, uh, those kind of like in-the-loop tasks, where you want to be tight in the loop and you're making quick targeted, uh, edits to, to the code.

**[10:11](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=611s)** And why do we have two top-level agents? It's really we're trying to kind of, like, pick points along the frontier of intelligence and speed that are meaningful to the user experience.

**[10:21](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=621s)** So in, in talking to our users, we found that there's kind of two modalities for invoking agents now. One is you kind of like spin off a task and have it run, and then review the code when it's finished asynchronously.

**[10:33](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=633s)** Uh, or you want to be in the loop, you know, quickly m- having the agent make edits while you quickly review them one by one, kind of like babysitting the agent, uh, i- in the inner loop.

**[10:43](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=643s)** And we're very intentional about the model choice here. We've only switched the smart model once, and that was actually two days ago, uh, when Gemini 3, uh, was released.

**[10:50](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=650s)** And I think, you know, the, the reaction to Gemini 3 has been really interesting to watch. I think you'll see widely different behavior from Gemini 3 in different, uh, agent settings.

**[10:58](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=658s)** So for those of you who've tried it out in other settings, I highly encourage you to, uh, try it in Amp. We did a lot of testing in the week before the release to optimize, uh, the smart agent to take full advantage of, of its capabilities, and, uh, we're absolutely loving it.

**[11:11](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=671s)** We're still working through some kinks, obviously, because it's a, a new model, but we feel confident that it, it's, a- again, moved the frontier of what's possible.

**[11:21](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=681s)** Okay, so we've talked a lot about, like, agent construction and the behavior. I want to talk a little bit about the UI layer of agents as well. So, you know, editor versus terminal, we're doing both.

**[11:29](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=689s)** Um, and I think that's because both of them tackle kind of like different modalities of working. Uh, but we do have opinionated takes, uh, in each interface. So in the editor, I think of my editor now more as a, a readitor, uh, uh, more than anything else, because, uh, I don't know, like, if you're using agents heavily,

**[11:46](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=706s)** I don't think you're really editing all that much, uh, in your editor anymore. You're mainly driving edits through the agent panel, which is what you see on the right-hand side, or the right-hand side here.

**[11:57](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=717s)** And then what I do in, in my editor is I pop over to the side panel, which is optimized for reviewing different diffs. So we actually built a custom diff viewer for the way that people are consuming agentic output.

**[12:09](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=729s)** You can select any c- arbitrary commit range, quickly view through the file level diffs. All the diffs are editable, and you have full code navigation, so go to definition, find references.

**[12:19](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=739s)** And there's a feature at the bottom that gives you a tour of the change, so it actually guides you through which files you should read first, because I find half the battle when reviewing a large change is figuring out where to start.

**[12:30](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=750s)** So the GUI aspect of the editor allows us to build a very rich, uh, experience, uh, for, for this type of thing. And then meanwhile, in the terminal, um, we really wanna take advantage, full advantage of the, the features and rendering capabilities of modern terminals.

**[12:44](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=764s)** So, uh, we actually have one of the core contributors to Ghostty, uh, the open source, uh, terminal, uh, that built a, uh, a TUI framework from scratch to power the Amp TUI.

**[12:53](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=773s)** So one of the th- nice things that we can do is, just to point out a, a little detail, uh, the, the green color of the diff rendering on the left-hand side terminal, it's actually ...

**[13:02](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=782s)** We can have the terminal mix in the color green with it- wh- whatever background color it's using. So that j- allows for a much nicer display. At the same time, we know that people use all sorts of terminals, uh, including, like, terminals in JetBrains or VS Code and other editors, and so we've added the ability to gracefully

**[13:19](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=799s)** degrade. So even if you're using Amp in, like, the default Mac O- macOS terminal, it falls back to the capabilities that, uh, are, uh, available in, in that setting.

**[13:30](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=810s)** Another aspect about how we're thinking about coding agents is really from the how do we get people to learn this new craft? Like, we think that, uh, human developers are gonna be around for a long, long time, but we essentially have to relearn the craft of how to code, uh, together.

**[13:43](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=823s)** And so one of the first features that we built into Amp was the ability to share threads with your teammates. So if you're using Amp on your team, you can go and see, like, how much code people are changing with Amp over a given period of time, and you can poke into specific threads to see how they're

**[13:57](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=837s)** doing things. And people love this feature because essentially, like, link threads to Amp and just say, like,, "Hey, here's a cool prompting technique that I discovered. Try it like this."

**[14:05](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=845s)** Or, "Hey, here, I got stuck here. Can you help me, you know, uh, think through how better to, to connect the agent with the feedback loop to get further?"

**[14:14](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=854s)** Uh, another aspect of, of, uh, enabling more people to experience, uh, coding agents and, and learn how they work is by making it more accessible from [laughs] an economic perspective.

**[14:24](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=864s)** So, um, you know, remember the smart and, uh, rush, uh, agents at the top level. You know, smart models remain relatively expensive today, but rush models are getting cheaper and cheaper, but not yet free.

**[14:35](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=875s)** And so we're thinking about, you know, more and more, like, one of the, the biggest barriers to using agents fully is actually cost right now. Like, if you go to, like, college campuses, uh, and talk to students, the actual number of people who have used a coding agent is actually much smaller than I would have thought, given,

**[14:51](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=891s)** you know, young people's, uh, propensity to adopt new technology. A lot of it is cost. So someone had the crazy idea on our team, like, "Hey, you know what we could do?

**[14:59](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=899s)** We could ship ads in your terminal." And at first it was like, "Nah, that'll never work." But the more and more we thought about it, and the more and more, like, inference costs started declining, we were like, "Yeah, maybe."

**[15:10](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=910s)** So we actually shipped a, a mini ad network that delivers ads for [laughs] other developer tools, uh, in, in Amp, in the terminal, and in the editor. Uh, they're very subtle, so I don't know if you can spot the ad in this screenshot, but we try to make them non-intrusive.

**[15:23](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=923s)** But this effectively allows us to sponsor inference, uh, in, in the rush, uh, agent so that, uh, more people are able to experience this on, you know, their side projects and such.

**[15:35](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=935s)** Okay, so Amp is Amp. Uh, we are, like I said, a ... We think of ourselves as, like, an agentic research lab, so we're not about, uh, hype. We don't do any sort of, like, paid developer influencer marketing.

**[15:49](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=949s)** But I like to call out some cool people that I think are using Amp, um, because it, it shows for the type of people that we're really selecting for.

**[15:56](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=956s)** I, I don't think Amp is for everyone, uh, at this point. We're really trying to target the, the, like, small percentage of people who wanna live a little bit in the future.

**[16:03](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=963s)** Um, and so we have folks like Mitchell Hashimoto, the, uh, the founder and, and ex-CEO of HashiCorp. He's building Ghostty now. Uh, that's his, uh, kind of passion project, and he's using Amp to drive a lot of the changes that he makes, uh, to that terminal.

**[16:16](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=976s)** And then we also have, uh, folks like Hamel Husain, who is, I think, probably, like, the leading authority on AI evals. Um, and at least as of a couple weeks ago, uh, he was saying that Amp was his f- favorite coding agent.

**[16:28](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=988s)** And so, uh, neither of them are on the team or, you know, have invested in us in any way, but we're just thrilled that, you know, they seem to like, like what we're building.

**[16:39](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=999s)** And then if other folks are interested in, in kind of, like, coming along with us in, in, in this journey and trying to push the frontier of what agents can do, uh, we've also started a community of builders.

**[16:51](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=1011s)** Um, and using Amp is not a requirement to join this community. It's run by, uh, Ryan Carson, whose, uh, former startup, uh, Treehouse, taught over a million people to code, and now this is his passion project.

**[17:02](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=1022s)** It's essentially, like, if you're building with agents, and you're, you're experimenting with how to push them further and further ... There's Ryan right there. Um, it, it, it's all about kinda, like, tapping into that sense of awe and wonder with a peer group, uh, that is also, uh, leaning into that, uh, sense of, of strangeness and, and

**[17:22](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=1042s)** experimentation. So, um, w- what does this involve? It involves, uh, like, regular interviews with people. We like to feature people who are building interesting things or using agents in interesting ways.

**[17:34](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=1054s)** Uh, and we also do in-person events. We had a very nice dinner last night where we got a bunch of people together and had very interesting conversations spanning from, you know, actually building with coding agents to, you know, more philosophical discussions about, uh, the nature of AI and things like that.

**[17:49](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=1069s)** So, um, that's it for me. Uh, hopefully this has intri- intrigued you. Again, I, I don't expect all of you to be convinced that we are building the best frontier coding agent, but at the very least, I hope I've kind of demonstrated how we're leaning into the weird and thinking about things, uh, differently.

**[18:05](https://www.youtube.com/watch?v=gvIAkmZUEZY&t=1085s)** So if that's interesting to you, come say hi at our booth. Just look for the weird Pied Piper man riding the golden fish. Thank you. [upbeat music]
