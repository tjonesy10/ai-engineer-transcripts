---
title: "A Genius With Amnesia - Victor Savkin, Nx"
video_id: "jVjt-2g8NMY"
url: "https://www.youtube.com/watch?v=jVjt-2g8NMY"
upload_date: "2026-06-25"
date_precision: "exact"
duration: "20:00"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3335
---

# A Genius With Amnesia - Victor Savkin, Nx

[Watch on YouTube](https://www.youtube.com/watch?v=jVjt-2g8NMY) · uploaded 2026-06-25 · 20:00 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/jVjt-2g8NMY-genius-amnesia))

## Transcript

**[00:04](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=4s)** Imagine you find a magic lamp in an antique store. You rub it, a genie appears, and asks how it can help. You're buried in deadlines, so you say, "I need the best engineer to help with an impossible project at work."

**[00:18](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=18s)** And the genie grants your wish. For me, the best engineer is probably John Carmack from his id days, so you get Carmack. But the genie had a sense of humor and imposes restrictions, maybe for safety.

**[00:31](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=31s)** Carmack can only see one small part of your code base, maybe one-thousandth of it, and he remembers nothing he did before. Every conversation starts fresh. That would be maddening, right?

**[00:42](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=42s)** You would know there is a standard way to do stuff, and Carmack wouldn't. You would have to explain the same thing over and over and over again. You would have a genius on one side and something deeply deficient on the other, and that's what agents are.

**[00:57](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=57s)** Let me walk you through an example of how many times we re-explain things in a simple interaction. We have four repos: UI, module one, module two, and platform. I want to change the UI and propagate the change through the system.

**[01:12](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=72s)** Okay? First, we change the UI library, say we, I don't know, change a button or whatever. That's the first explanation. Unavoidable. We have to express intent. Okay? Then we publish it.

**[01:23](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=83s)** We go to module one, and we have to re-explain what just has happened in the UI library, so it can consume the package here. Know that that's often a different person, right?

**[01:32](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=92s)** Every box in this diagram can be, uh, done by a different person. And then we discover that the published UI library doesn't work with module one. So we go back, uh, to UI,

**[01:46](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=106s)** and we have to re-explain the original change and the issue, right? Because that's a new agent, it doesn't know the original change and obviously doesn't know about the issue.

**[01:57](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=117s)** Let's say we fix it, right, and, uh, publish it again. We go and again, we explain the new change in the context of module one, same ordeal, um, and do the same for module two again.

**[02:10](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=130s)** And then we go to the platform repo, and we explain how everything fits together, and we implement the change there. Let's imagine a week after release, uh, a bug appears in the UI component, and, uh, we have to fix it.

**[02:23](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=143s)** So we start an agent to the UI repo, and we have to explain again the original change from a week ago and this production issue we're seeing. So we have seven explanations for what essentially is one change.

**[02:37](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=157s)** And also it may not be one person making all these seven explanations, uh, but they still occurred, right? So that's very, very typical, uh, with agents. So how do we solve it?

**[02:50](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=170s)** Well, uh, there are many problems in here that contribute to this experience, but they roughly fall into two categories. The first one is, uh, that an agent essentially is repo-bound.

**[03:03](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=183s)** The agent sees and changes generally one repo at a time. It never sees the whole system, which can be hundreds or thousands of repos. So that's kinda the space component of the problem.

**[03:18](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=198s)** Second is amnesia. The agents forget the work. Every session starts with a blank slate. The human becomes the memory in this case. That's the time component of the problem.

**[03:28](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=208s)** Look at the two closer. Take the repo boundary first. Without a model how repos fit together, the agent leans on the human to do the research. It can't align the code with the rest of the system.

**[03:40](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=220s)** It couldn't align the UI change with module one. The human didn't explain it, so a bad version shipped.

**[03:48](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=228s)** It can't reliably reference best practices and standards either because those often live in other repos. Writing is even worse. The agent writes to one repo at a time. It means it can't validate changes downstream.

**[04:01](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=241s)** Modules one CI should have failed on the UI change, but it didn't. The agent can't update consumers at the same time, even though, you know, while making the UI change, it has perfect information to do so.

**[04:13](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=253s)** It knows exactly what it's doing. So the user has to re-explain stuff imperfectly to each consumer.

**[04:20](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=260s)** Changing something across twenty repos means re-explaining things twenty times. A lot of developer time spent, but also a lot of tokens burned.

**[04:28](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=268s)** The second category is that the agent forgets. The agent has no episodic memory. Every session is a blank slate, and the human, in this case, becomes the memory.

**[04:42](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=282s)** Here what the graph of your work actually looks like. At the bottom, there is a repository graph, the artifacts your organization produces, plus every open source repo you depend on.

**[04:55](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=295s)** Maybe a thousand repos you own and tens of thousands of open source repos. At the top, there are all agentic sessions that create and modify that code. Session relates to each other, repos relate to each other, so this graph is a faithful picture of the work in your organization.

**[05:14](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=314s)** It describes what's there at the bottom and how it came to be at the top. That's what you want your agent to see.

**[05:24](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=324s)** Here what it actually sees. It is one session, one small fraction of your code base, no memory. Okay? Because it sees so little, it leans on the one who understands the system, the developer.

**[05:41](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=341s)** Every developer has a part of that graph, right, in their head, at least in the domain they know. The agent, generally speaking, doesn't. If this doesn't sound crazy, right, imagine an agent that could see one file at a time maximum and can only look five messages back, sort of constrained again, both in space, what it can see,

**[06:02](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=362s)** and time, how far in the past it could see.

**[06:05](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=365s)** You would say that's impossible to work in. What we have now is similar to that crazy picture, and the more complex the organization is, the more apparent it becomes.

**[06:18](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=378s)** I will show you how we solved it. Other organizations I talk to have similar solutions, so, uh, look at the problem and the solution conceptually, not the specific tool, although the tool is pretty cool.

**[06:32](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=392s)** We built an agent-agnostic meta-harness called Polygraph. Okay, let me show you what it does and how it fixes the issues we just discussed.

**[06:44](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=404s)** The first idea that we, uh, arrived at is that if a GitHub user, any user, has access to thousands of repos, some of them they own, many of them are open source, we can analyze them and extract a lot of metadata out of them to build unified dependency graph.

**[07:07](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=427s)** Uh, no line of code changes in those repos. That all happens kinda on the side, right? And then we can get this metadata and feed it to the meta harness and create an illusion of one big code base the agent can read and write anywhere.

**[07:24](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=444s)** This is my personal graph. I only have about three hundred repos I own, right, and thousands of open source repos my projects depend on. Polygraph computes what each one produces, each repo, each project in each repo, what each project in each repo consumes package-wise, what API they produce and consume, and lots of other stuff, right?

**[07:44](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=464s)** And it stitches this together, uh, into this, like, one big body of code that your agent can work with.

**[07:53](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=473s)** So let's see what it does, right? The first thing it, it does is, uh, it lets you start a session to bring the relevant repositories in, right? So what it needs to do, it needs to, uh, set up the source code,

**[08:09](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=489s)** install dependencies, set up an agent for each repo,

**[08:15](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=495s)** wire them up so they can work together,

**[08:18](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=498s)** and provide a clean, beautiful TUI, uh, to make non-trivial changes without getting lost. I will show you how it all works in a second, right? So that's kinda pull information in.

**[08:31](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=511s)** Pull information in is only one part of the story, right? Honestly, it's an easy part. Making changes is harder. If you have ten repos in one session, it means you can have ten pull requests, right?

**[08:45](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=525s)** You need to run CI, you need to coordinate all of it, right?

**[08:51](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=531s)** You need to do all this stuff, right? What if one of them fails, right? Polygraph treats all the CI as one vector.

**[09:00](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=540s)** Like, if you look at earlier example, uh, when we run CI for UI module one and module two, if module one fails within a Polygraph session, it will figure out who fixes it, whether module one need the patch or the UI component itself is wrong and incompatible with module one, at which point everyone will need a patch,

**[09:19](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=559s)** right? Polygraph lets you treat complex multi-repo change as if it was a single repo change.

**[09:28](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=568s)** The same machinery, by the way, fixes episodic memory.

**[09:32](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=572s)** Because we capture your work, no matter how many repos are involved, we know your intent, the repositories involved, PRs. We also capture all agent traces. Because we capture all of this stuff, we can relate it.

**[09:43](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=583s)** So now we can say your work in one repo connects to another work in another repo, right? And all of that lets us restore any session, any piece of work on any machine or reference it from anywhere, and I will show you again how it works in a second.

**[10:01](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=601s)** What you get is an agent with eidetic or photographic memory of your entire organization. It understands how repos are written, how they relate, how they're put together, and remembers every session from every repo by basically every developer, right?

**[10:20](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=620s)** And that creates a completely different development experience.

**[10:25](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=625s)** Let me show you. First, let's look at how we create a session, something simple. You run a command,

**[10:33](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=633s)** and you pick some repositories from a list.

**[10:36](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=636s)** Here's a tiny GitHub org with only three repos because a demo. I pick backend and a front end. Let's say I need to make a change that, you know, changes the API and has to update both the API and how stuff is being displayed.

**[10:51](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=651s)** I need to give my session a name.

**[10:54](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=654s)** I need to pick an agent from the ones I have installed. I picked Claude, but any installed agent works the same way. Remember, Polygraph isn't an agent. It's a meta harness around an agent that makes them, uh, more capable.

**[11:10](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=670s)** And in a second, uh, the agent boots, and here I could interact with it as if I was in a single repo, even though multiple repos are involved, right?

**[11:24](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=684s)** I could give it instructions. It's going to, uh, plan out the change.

**[11:34](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=694s)** There is some cool animations in the TUI as well.

**[11:39](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=699s)** Eventually, it figures out how the two repos relate and what the change is. I can ask it to implement the change. My interaction with this are exactly the same as if it-- I was working in a single repo.

**[11:53](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=713s)** The fact that there are multiple repos involved is not really important, right? Uh, the only, uh, part where it becomes important that I have multiple pull requests, right? Uh, but I also get a Polygraph session what those pull requests are, right?

**[12:07](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=727s)** If I look at the session, I will see I have a description

**[12:10](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=730s)** Uh, that, uh, description of the session, it describes the work conceptually, uh, kinda bypassing the repo boundary, saying we have to change stuff on this repo and change stuff on that repo.

**[12:19](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=739s)** It gives me a good view of which repos are involved, pull requests involved, CI in those repos, everything I need to know. A, a lot of this stuff is basically what I would have in a single repo, but many, right?

**[12:30](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=750s)** And I also have all the agent logs captured as well, which is important for resuming, which I'm going to show you in a second. Now it gets interesting. I already saved one re-explanation.

**[12:41](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=761s)** I didn't re-explain the backend change, uh, in the, in the front-end repo, right? I explained the change once, and I got it implemented in both repos, and it's all in agreement.

**[12:50](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=770s)** Now let's resume a session. Say I want a coworker to finish the backend change. Perhaps they own the backend repo. I send them the session. They resume it on their machine, right?

**[13:00](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=780s)** So this, I'm sending them a session. They could run the command. Different machine, different everything. They use different terminal, right? Uh, they would reconstruct it on their machine. They don't have this session, right?

**[13:13](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=793s)** They've never worked on it. They, they can pick an agent. Uh, the agent they pick could be a different agent, right? I used Claude in the original session. Let's say they're using a different one, Codex.

**[13:23](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=803s)** The same setup happens on their machine, same repos, same SHAs, everything set up correctly. Agent starts in each repo like in mine, right? They all connect it again, so they work together.

**[13:34](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=814s)** They're all primed with the trace captured from my machine, so the backend, the repo agent on their machine has the same SHA and the same history. The front-end repo situation is the same.

**[13:44](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=824s)** It's, it's checked out at the same, at the correct SHA, has the agent running with the correct history. So my agent was Claude, they're Codex, but they share memory, and they could actu-actually make changes in here as shown in, uh, the small video.

**[13:59](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=839s)** Um, but input, the memory sharing part is key, right? Uh, I can work, they can work, and we can share our memories as though we use two different agents or different machine.

**[14:08](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=848s)** The full state of my session kinda get materialized on their machine. It kinda less memory more about the state, right? The state of the world as attached to the session, uh, you know, i-is what enables them to continue my session, even though they had d-didn't do anything with it originally.

**[14:25](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=865s)** It's close to the transporter in Star Trek. Like a whole copy of my session with all of its state materializes on their machine so they can continue. And that's how I often work.

**[14:34](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=874s)** When there is a pull request for me to review and I have questions, I usually don't ask the person. I resume their session on my machine. I get their exact state, fully functional, zero setup, and then I just talk to my agent about the decisions we made, right?

**[14:49](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=889s)** Because all the decisions are in the traces captured. So my agent knows exactly what the other person talked to their agent, right? S-side note, this is also useful when I wanna switch from, say, Claude to Codex mid-session when something goes down, okay?

**[15:05](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=905s)** Okay. Take the earlier case I talked about where a bug landed in production. Here, I'm going to reference this session and say, "It's basically broken. Uh, and, you know, can you figure out what's wrong and fix it?"

**[15:21](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=921s)** The agent will look it up, will download what it needs. If description, it's like high-level information is enough, that's great. If not, it's going to pull relevant repos, relevant SHAs, agent logs, right?

**[15:37](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=937s)** It's going to get all this information from the original session to reconstruct that state such that it can do the necessary fixes, as shown here. Here actually it provided the fix, right?

**[15:47](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=947s)** I only had to say, "This happened. There is a bug." That's it. No extra information was required for me to provide.

**[15:58](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=958s)** Okay. So far, we have manually selected repos and sessions, but we don't have to, right? Instead of selecting repos by hand, I can also tell the agent what I want.

**[16:08](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=968s)** Remember that graph has all this intelligence, right, about how repos relate.

**[16:13](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=973s)** I could tell my agent, "Find every repo that depends on a particular version of a library and update it," right?

**[16:23](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=983s)** And it knows, right? I, I didn't have to select them. It knows a lot of metadata about what's going on. I can also ask loose questions. Things like, you know, uh,

**[16:34](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=994s)** what if I, I want to write a blog post, right, or an article? I could describe it, and it'll figure out which repo is the most relevant based on relationships between repos and what's in them.

**[16:45](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1005s)** Another example. Let's say I want to add vector indexing to the PR collection,

**[16:51](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1011s)** and I want to know if anyone at any point did something relevant in any repo that I can draw from. So in this case, if I do it, I will see that it will find several sessions that appear to be relevant,

**[17:03](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1023s)** and I can load one of them or both of them, right? Um, it's useful for m-many reasons. Uh, just one small example. It helps with best practices and consistency.

**[17:13](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1033s)** Instead of doing stuff from scratch where, you know, every single implementation is bespoke, I can make it replicate the approach used in a session by an engineer I respect.

**[17:23](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1043s)** Now our code across repos is consistent. That's a big deal.

**[17:28](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1048s)** There is a lot more to it, of course. If you are in a repo, I can ask, you know, for sessions. It will prioritize sessions that's relevant to that repo and vice versa.

**[17:36](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1056s)** If I'm asking for repos, it will look at my session and see what similar sessions tend to bring in, right? There is a lot of interesting intelligence that, that make it a lot more useful than it appears at, at first glance, okay?

**[17:49](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1069s)** Lastly, uh, everything so far I, I used, uh, uh, everything I've shown, uh, I used the Polygraph CLI, the kinda meta-harness CLI, to start it, and then you can start Claude or Codex or whatever from within it.

**[18:02](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1082s)** But you don't have to use it this way. So in this case, I'm already in a Claude session, but works with anything, and I could just say, "Hey, you know, I actually think a separate repo would be useful."

**[18:11](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1091s)** Like maybe I'm working on a Vitest plugin in this Nx repo, and I could say, "Can you add the Vitest, uh, repository to this session so I know what's going on?"

**[18:21](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1101s)** In this case, it will engage Polygraph, and it will set it up, you know, configure everything, and will bring the Vitest library, which is, uh, the Vitest repo, the open source repo, to my session.

**[18:31](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1111s)** So now, uh, my agent can, you know,

**[18:35](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1115s)** explore it. It could, you know, uh, figure out how it works and maybe resolve an issue I have in my repo. I much prefer this to, say, Context7 because if I have the real code, the agent can go really deep.

**[18:47](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1127s)** So the two problems I described are solved this way.

**[18:52](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1132s)** All right. So agents are constrained in space and time. They only see a small fraction of the code base, and they don't know the past, okay? Uh, and both limits could be lifted.

**[19:05](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1145s)** Polygraph, uh, gives agents access to the entire code your organization can reach,

**[19:11](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1151s)** the one you own and open source, so it's no longer constrained in space. Any agent can bring all of it, right? And it gives your agent a perfect memory of what happened.

**[19:23](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1163s)** Every session, every decision made is within reach.

**[19:28](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1168s)** Because it crosses developer boundaries, not per developer, the agent can have more context than any single developer. Like a thousand engineers at an organization, create all these sessions. They're all accessible to, to each of them.

**[19:41](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1181s)** Almost like sort of the Borg. Every agent can run, but every de-developer contributes to kinda one big, this hive mind, right? So, uh, if it's interesting, my name is Victor.

**[19:51](https://www.youtube.com/watch?v=jVjt-2g8NMY&t=1191s)** You can follow me on Twitter. If you want to check it out, go to trypolygraph.com and see if it works for you. Thank you.
