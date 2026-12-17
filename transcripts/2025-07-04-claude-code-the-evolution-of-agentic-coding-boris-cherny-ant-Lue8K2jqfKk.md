---
title: "Claude Code & the evolution of agentic coding — Boris Cherny, Anthropic"
video_id: "Lue8K2jqfKk"
url: "https://www.youtube.com/watch?v=Lue8K2jqfKk"
upload_date: "2025-07-04"
date_precision: "exact"
duration: "18:12"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3502
---

# Claude Code & the evolution of agentic coding — Boris Cherny, Anthropic

[Watch on YouTube](https://www.youtube.com/watch?v=Lue8K2jqfKk) · uploaded 2025-07-04 · 18:12 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/Lue8K2jqfKk-claude-code-evolution-agentic-coding))

## Transcript

**[00:00](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=0s)** [upbeat music] Hello.

**[00:21](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=21s)** This is awesome. This is a big crowd. Who here has used Claude Code before? [audience cheering]

**[00:26](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=26s)** Jesus. [audience laughing] Awesome. That's what we like to see.

**[00:30](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=30s)** Cool. So my name is Boris. I'm a member of technical staff at Anthropic and creator of Claude Code.

**[00:38](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=38s)** And, um [audience applauding] I was struggling with what to talk about for a audience that already knows Claude Code, already knows AI, and all the coding tools, and agentic coding, and stuff like that.

**[00:51](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=51s)** So I'm gonna zoom out a little bit, and then we'll zoom back in.

**[00:56](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=56s)** So here's my TLDR. The model is moving really fast. It's on exponential. It's getting better at coding very, very quickly, as everyone that uses the model knows. And the product is kinda struggling to keep up.

**[01:10](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=70s)** We're trying to figure out what product to build that's good enough for a model like this, and we feel like there are so many more products that could be built for models that are this good at coding, and we're kinda building the bare minimum, and I'll kind of talk about why.

**[01:22](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=82s)** And with Claude Code, we're trying to stay unopinionated about what the product should look like because we don't know.

**[01:33](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=93s)** So for everyone that didn't raise your hand, I think that's, like, 10 of you, uh, this is how you get Claude Code.

**[01:38](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=98s)** Um, you can head to claude.ai/code to install it. Uh, you can run this incantation to install from npm. Um, as of yesterday, we support Claude Pro plans, so you can try it on that.

**[01:49](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=109s)** Uh, we support Claude Max. So yeah, just try it out. Tell us what you think.

**[01:56](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=116s)** So programming is changing, and it's changing faster and faster. And if you look at where programming started back in, you know, the 1930s, '40s, there were, there was, like, switchboards, and it was this physical thing.

**[02:08](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=128s)** There was no such thing as software. And then sometime in the 1950s, punch cards became a thing. And my, uh, my, my grandpa actually in the Soviet Union, he was one of the first programmers in the, in the Soviet Union, and my mom would tell me stories about, like, you know, when she grew up in the 1970s

**[02:24](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=144s)** or whatever, he would bring these big stacks of punch cards home, and she would... Like, from work, and, and she would, like, draw all over them with crayons.

**[02:33](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=153s)** And that was growing up for her, and that, that's what programming was back, back in the 1950s, '60s, '70s even. But sometime in the late '50s, we started to see these higher level languages emerge.

**[02:43](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=163s)** So first there was Assembly. So programming moves from hardware to punch cards, which is still physical, to, to software. And then the level of abstraction just went up. So we got to COBOL, then we got to typed languages, we got to C++.

**[02:57](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=177s)** In the early '90s, there was this explosion of these new language families. There was, you know, the Haskell family and, um, you know, JavaScript and Java, the evolution of the C family, and then Python.

**[03:09](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=189s)** And I, I think nowadays if you kinda squint, all the languages sort of look the same. Like, when I write TypeScript, it kinda feels like writing Rust, and that kinda feels like writing Swift, and that kinda feels like writing Go.

**[03:18](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=198s)** The abstractions have started to converge a bit.

**[03:23](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=203s)** If we think about the UX of programming languages, this has also evolved. Back in the 1950s, you used something like a typewriter to punch holes in punch cards, and that was programming back in the day.

**[03:37](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=217s)** And at some point, text editors appeared, um, and then, uh, Pascal and all these different IDEs, uh, appeared that let you interact with your programs and your software in new ways, and each one kinda brought something.

**[03:51](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=231s)** And I, I feel like programming languages have sort of leveled out, but the model is on a exponential, and the UX of programming is also on a exponential. And I'll talk a little bit more about that.

**[04:02](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=242s)** Does anyone know what was the first text editor?

**[04:09](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=249s)** Okay. I heard, I heard ed from someone. I think you read the screen.

**[04:14](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=254s)** Before... Well, before text editors, this is what programming looked like. So this was the IBM 029. This was kind of a, a top-of-the-line. This was, like, the MacBook of the time for programming punch cards.

**[04:22](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=262s)** Everyone had this. You can still find it in museums somewhere.

**[04:28](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=268s)** And yeah, this is ed. This is the, the first text editor. This was, uh, Ken Thompson at, at Bell Labs invented this. And, you know, it kinda looks familiar.

**[04:37](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=277s)** If you open your MacBook, you can actually still type ed. This is still, uh, still distributed on Unix, uh, as, as part of Unix systems, and this is crazy 'cause this thing was invented, like, 50 years ago.

**[04:47](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=287s)** And this is nuts. Like, there, there's no cursor. There's no scroll back. Uh, there's no fancy commands. There's no typeahead. There's pretty much nothing. This is the simple text editor of the time, and it was built for Teletype machines, which were literally physical machines that printed paper- on paper.

**[05:01](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=301s)** That's how your program was printed. And this is the first software manifestation of a UX for programming software. So it was really built for these machines that didn't support scroll back and cursors or anything like that.

**[05:15](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=315s)** Um, for all the Vim fans, I'm gonna jump a- jump ahead of Vim. Vim was a big innovation. Emacs was a big innovation around the same time. I think in 1980, Smalltalk-80 was a big, uh...

**[05:24](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=324s)** It was a big jump forward. This is one of the first, I think the first graphical interface for programming for software. And, um, for anyone that's tried to set up, like, live reload with React or Redux or any of the stuff, this thing had live reload in 1980, and it worked.

**[05:43](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=343s)** And we're still kinda struggling to get that to work with, like, React.js nowadays.

**[05:49](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=349s)** So this, this was a big jump forward. And obviously, like, the language, it had object-oriented programming and a bunch of new concepts, but on the UI side, there was a lot of new things too.

**[05:58](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=358s)** In '91, I think Visual Basic was the first code editor that introduced a graphical paradigm. To the mainstream. So before, people were using text-based editors. Vim and things like that were still very popular despite things like Smalltalk.

**[06:11](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=371s)** Um, but this kind of brought it mainstream. This is what I grew up with.

**[06:15](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=375s)** Eclipse brought type-ahead to the mainstream. This isn't using AI type-ahead. This is not Cursor or Windsurf. This is just using static analysis. So it's indexing your symbols, and then it can rank the symbols and re-rank them, and it knows what symbols to show.

**[06:27](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=387s)** I think this was also the first big third-party ecosystem for IDEs.

**[06:35](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=395s)** Copilot was a big jump forward with single line type-ahead and then multi-line type-ahead.

**[06:41](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=401s)** And I think Devin was probably the first IDE that introduced this next concept and this next abstraction to the world, which is to program, you don't have to write code.

**[06:52](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=412s)** You can write natural language, and that becomes code. And this is something people have been trying to figure out for decades. I think Devin is the first product that broke through and, and took this mainstream.

**[07:06](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=426s)** And the UX has evolved quickly, but I think it's about to get even faster.

**[07:14](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=434s)** We talked about, uh, UX, and we talked about programming languages, and verification is a part of this too. Um, so verification has started with manual debugging and, like, physically inspecting outputs.

**[07:23](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=443s)** Um, and now there's a lot of probabilistic verification, uh, like fuzzing and vulnerability testing and, uh, like Netflix's chaos, uh, testing and things like that.

**[07:35](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=455s)** And so with all this in mind, Claude Code's approach is a little different.

**[07:39](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=459s)** It's to start with a terminal and to give you as low-level access to the model as possible in a way that you can still be productive. So we want the model to be useful for you.

**[07:48](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=468s)** We also wanna get... We wanna be unopinionated, and we wanna get out of the way. So we don't give you a bunch of flashy UI. We don't try to put a bunch of scaffolding in the way.

**[07:58](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=478s)** Some of this is we're a model company at Anthropic and s- you know, we make models, and we want people to experience those models. But I think another part is we actually just don't know.

**[08:07](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=487s)** Like, we don't know what the right UX is, so we're starting simple.

**[08:11](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=491s)** And so Claude Code, it's intentionally simple. It's intentionally general. Um, it shows off the model in the ways that matter to us, which is they can use all your tools, and they can fit into all your workflows.

**[08:21](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=501s)** So you can figure out how to use the model in this world where the UX of using code and using models is changing so fast.

**[08:31](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=511s)** And so this is my second point. The model just keeps getting better. And this is the bitter lesson. I have it, uh, I have, I have this, like, framed and taped to the side of my wall

**[08:41](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=521s)** because the more general model always wins, and the model increases in capability exponentially, and there are many corollaries to this. Everything around the model is also increasing exponentially, and the more general thing, even around the model, usually wins.

**[08:59](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=539s)** So with Claude Code, there's one product, and there's a lot of ways to use it. Um, so there's a terminal product, and, you know, this is the thing everyone knows.

**[09:06](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=546s)** So you can install Claude Code, and then y- you just run claude in any terminal. We're unopinionated, so it works in iTerm2. It works in WSL. Um, it works over SSH and tmux sessions.

**[09:19](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=559s)** Uh, it works in your VS Code terminal, in your Cursor terminal. This works anywhere, in any terminal.

**[09:28](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=568s)** When you run, when you run Claude Code in a IDE, we do a little bit more. So we kinda take over the IDE a little bit and, you know, diffs instead of being inline in the terminal, they're gonna be big and beautiful and show up in the IDE itself.

**[09:40](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=580s)** Um, and we also ingest diagnostics. Um, so we kinda try to take advantage of that. And you'll notice this isn't as polished as something like, uh, again, like Cursor or Windsurf.

**[09:50](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=590s)** These are awesome products, and I use these every day. Um, this is to let you experience the model in a low-level, raw way, and this is sort of the minimal that we had to do to let you experience them.

**[10:06](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=606s)** We announced a couple weeks ago that you can now use Claude on GitHub.

**[10:10](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=610s)** Can I get a show of hands who's, who's tried this already?

**[10:14](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=614s)** Yeah. Cool. So for everyone that hasn't tried this, all you have to do is, uh, you open up Claude. You run this one slash command, /install-github-app. You pick the repo, and then you can run Claude in any repo.

**[10:25](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=625s)** Um, this is running on your compute. Um, your data stays on your compute. It does not go to us. Um, so it's, it's kind of a nice experience, and it lets you use your existing stack.

**[10:34](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=634s)** You don't have to change stuff around. Takes a few minutes to set up. And again, here we intentionally built something really simple because we don't know what the UX is yet, and this is the minimal possible thing that helps us learn but also is useful for engineers to do day-to-day work.

**[10:48](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=648s)** Like, I use this every day. The extreme version of this is our SDK, and this is something that you can use to build on Claude Code, uh, without, um...

**[11:02](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=662s)** If you don't wanna use, like, you know, the terminal app or the IDE integration or GitHub, you can just roll your own integration. You can build it however you want.

**[11:08](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=668s)** People have built all sorts of UIs, all sorts of awesome integrations. And all this is, is you run claude -p, and, uh, you can use it programmatically.

**[11:18](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=678s)** And so, like, something I use it for, for example, is, uh, for incident triage. I'll take my GitHub logs, uh, or my... Sorry, my GCP logs. I'll pipe it into claude -p 'cause it's like, it's a Unix utility, so you can pipe in, you can pipe out.

**[11:30](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=690s)** Um, and then I'll, like, jq the result. So it's kinda cool. Like, this is a new way to use models. This is maybe 10% explored. No one has really figured out how to use models as a Unix utility.

**[11:41](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=701s)** This is another aspect of code as UX

**[11:45](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=705s)** that we just don't know yet. And so again, we just built the simplest possible thing so we can learn and so people can try it out and see what works for you.

**[11:55](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=715s)** Okay. I wanted to give a few tips for how to use Claude Code. This is a talk about Claude Code, so this is kinda zooming back in. Um, and, uh, this is actually true for, I think, a lot of coding agents, but this is kinda custom to the way that I personally use Claude Code.

**[12:09](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=729s)** So the simplest way to use this, um, it seems like most of this room is very familiar with Claude Code and similar coding agents. Um, but the simplest way to introduce new people that have not used this kind of tool before is do codebase Q&A.

**[12:22](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=742s)** And so on f- at Anthropic, we teach Claude Code to every engineer on day one, and it's shortened onboarding times from like two or three weeks to like two days maybe.

**[12:31](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=751s)** And also, I don't get bugged about questions anymore

**[12:34](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=754s)** 'cause people can just ask Claude. And honestly, like, I'll just ask Claude too.

**[12:39](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=759s)** And then this is something that I do, uh, pretty much every day. On Monday we have a stand-up every week. I'll just ask Claude what did I ship that week.

**[12:45](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=765s)** It'll look through my Git commits, and it'll, it'll tell me so I don't have to keep track.

**[12:51](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=771s)** The second thing is teach Claude how to use your tools, and this is something that has not really existed before when you think about the UX of programming. Um, with every IDE, it, there's sort of like a plugin ecosystem.

**[13:02](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=782s)** You know, for Emacs there's this kind of Lispy dialect that you use to make plugins. If you use Eclipse or VS Code, you have to make plugins. For this new kind of coding tool, it, it can just use all your tools.

**[13:11](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=791s)** So you give it bash tools, you give it MCP tools. Something I'll often say is, "Here's the CLI tool, Claude. Run --help. Take what you learn, and then put it in the CLAUDE.md."

**[13:22](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=802s)** And now Claude knows how to use the tool. That's all it takes.

**[13:26](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=806s)** You don't have to build a bridge. You don't have to build an extension. There's nothing fancy like that. Um, of course, if you have like groups of tools or if you have fancier functionality like streaming and things like this, you can just use MCP as well.

**[13:40](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=820s)** Traditional coding tools focused a lot on actually writing the code, and I think the new kinds of coding tools, they do a lot more than that. And I think this is a lot of where people that are new to these tools struggle to figure out how to use them.

**[13:53](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=833s)** So there's a few workflows that I've discovered for using Claude Code most effectively for myself. The first one is have Claude Code explore and make a plan and run it by me before it writes code.

**[14:06](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=846s)** Um, you can also ask it to use thinking. So typically we see extended thinking work really well if Claude already has something in context. So have it use tools, have it pull things into context, and then think.

**[14:15](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=855s)** If it's thinking upfront, you're probably just kinda wasting tokens and it's, it's not gonna be that useful. But if there's a lot of context, it does help a bunch.

**[14:25](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=865s)** The second one is TDD. Um, I know I try to use TDD. It's like [laughs] it's pretty hard to use in practice. But I think now with coding tools, it actually works really well.

**[14:34](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=874s)** Um, and maybe the reason is it's not me doing it, it's the model doing it.

**[14:39](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=879s)** And so the workflow here is tell Claude to write some tests and kind of describe it in. Just make it really clear. Like, the tests aren't gonna pass yet.

**[14:45](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=885s)** Don't try to run the test, 'cause it's gonna try to run the test. Tell it like, you know, it's not gonna pass. Write the test first, commit, and then write the code and then commit.

**[14:54](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=894s)** And this is kind of a general case of if Claude has a target to iterate against, it can do much better. So if there's some way to verify the output, like a unit test, integration test, uh, a way to screenshot in your iOS simulator, uh, a way to screenshot in Puppeteer, just some way to see its output.

**[15:09](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=909s)** Um, we actually did this for robots. Like, we taught Claude how to use a 3D printer, and then it has this little camera to see the output. If it can see the output and you let it iterate, the result will be much better than if it couldn't iterate.

**[15:20](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=920s)** The first shot will be all right, but the second or third shot will be pretty good. So gi- give it some kinda target to iterate against.

**[15:30](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=930s)** Today we launched Plan mode in Claude Code,

**[15:35](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=935s)** and this is a way to do the first kinda workflow more easily. So any time, hit Shift+Tab

**[15:42](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=942s)** and Claude will switch to Plan mode. So you can ask it to do something, but it won't actually do that yet. It'll just make a plan, and it'll wait for approval.

**[15:49](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=949s)** So restart Claude to get the update. Run Shift+Tab.

**[15:55](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=955s)** Okay, and then the final tip is, uh, give Claude more context. There's a bunch of ways to do this. CLAUDE.md is the easiest way. So take a, this file called CLAUDE.md, put it in the root of your repo.

**[16:04](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=964s)** You can also put it in subfolders. Those will get pulled in on demand. You can put it in your home folder. This will get pulled in as well. Um, and then you can also use slash commands.

**[16:12](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=972s)** Um, so if you put files, like just regular markdown files in these special folders, .claude/commands,

**[16:20](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=980s)** it'll be available under the slash menu. So pretty cool. This is useful for resu- uh, reusable workflows.

**[16:29](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=989s)** And then to add stuff to CLAUDE.md, um, you can always type the pound sign to ask Claude to memorize something, and it'll prompt you which memory this should be added to.

**[16:36](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=996s)** And you can see this is us trying to figure out how to use memory, how to use this new concept that is new to coding models, did not exist in previous IDEs, how to make the UX of this work.

**[16:46](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1006s)** And you can tell this is still pretty rough. This is our first version, but it's the first version that works. And so we're gonna be iterating on this, and we really want to hear feedback about what works about this UX and what doesn't.

**[16:59](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1019s)** Thanks. [audience applauding]

**[17:08](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1028s)** Thank you, Boris. Unfortunately, we only have one minute left, so someone sent a question on Slack. The question is, "As I delegate more and more to Claude Code, as it runs for 10 minutes and I have 10 of these active, how do I use the tool?"

**[17:22](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1042s)** You got 50 seconds. [laughs] [laughs]

**[17:26](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1046s)** Yeah. This is, it's, it's pretty cool. I think this is something that we se- actually see in a lot of our power users, that they tend to like multi-Claude.

**[17:32](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1052s)** You don't just have a single Claude open, but you have a couple terminal tabs, either with a few checkouts of Claude or, uh, or of your codebase, or it's the same codebase but with different worktrees, and you have Claude doing stuff in parallel.

**[17:44](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1064s)** This is also a lot easier with GitHub Actions 'cause you can just spawn a bunch of actions and get Claude to do a bunch of stuff. Typically, we don't like need to coordinate between these Claudes, I think for most use cases.

**[17:53](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1073s)** If you do want to coordinate, the best way is just ask them to write to a markdown file. Um, and that's it.

**[18:00](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1080s)** Awesome.

**[18:00](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1080s)** Yeah.

**[18:00](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1080s)** Well-

**[18:00](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1080s)** The whole thing works

**[18:01](https://www.youtube.com/watch?v=Lue8K2jqfKk&t=1081s)** ... thank you so much. And once again, give it up for Boris from Anthropic. [upbeat music]
