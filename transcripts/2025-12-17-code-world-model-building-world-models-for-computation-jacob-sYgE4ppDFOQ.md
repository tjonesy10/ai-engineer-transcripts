---
title: "Code World Model: Building World Models for Computation – Jacob Kahn, FAIR Meta"
video_id: "sYgE4ppDFOQ"
url: "https://www.youtube.com/watch?v=sYgE4ppDFOQ"
upload_date: "2025-12-17"
date_precision: "exact"
duration: "16:41"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2810
---

# Code World Model: Building World Models for Computation – Jacob Kahn, FAIR Meta

[Watch on YouTube](https://www.youtube.com/watch?v=sYgE4ppDFOQ) · uploaded 2025-12-17 · 16:41 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/sYgE4ppDFOQ-code-world-model-building-world-models-computation))

## Transcript

**[00:00](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=0s)** [upbeat electronic music] Great to be here, everyone.

**[00:22](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=22s)** I'm Jacob Kahn. I'm a researcher at, at FAIR at Meta AI. I'm gonna talk today about the Code World Model, which I'll abbreviate as CWM, and what it means to build world models for computation.

**[00:33](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=33s)** This is work done by an incredible team at FAIR, uh, extends all over the world. I'm very grateful to be collaborating with them.

**[00:42](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=42s)** So what's our goal with CWM? Our primary goal is to build models that reason, plan, and make decisions, and we start with code because it's an interesting sandbox in which to think about reasoning, right?

**[00:53](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=53s)** It's constrained. Uh, there are certain rules with code. And so our, our goal is to predict future observations given past observations and actions. That's maybe what it means to build a world model in some sense, and we wanna do this because we can learn good representations of things if we learn some sort of mapping between observations and

**[01:10](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=70s)** the future. And eventually, that leads us to planning and reasoning, and we can consider different actions and see if we like the results for decisions we make. I think there's a bit of a false dichotomy right now between world models and large language models.

**[01:24](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=84s)** World models are just a parameterization of a problem, as I'll discuss. LLMs are a, a way to, to view and use that parameterization, and I'll, I'll dive into more of what that means in a bit.

**[01:36](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=96s)** So one of the fundamental questions we're asking with CWM is what does it mean to model code? Is code literally the syntax in your editor, or is it something else?

**[01:48](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=108s)** And if you think about it, all a model sees that is operating on code is just syntax, right? We tokenize the input, it goes into the model, and we predict more code as the output.

**[01:58](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=118s)** This is the starting and ending point for an analysis of a program with a token-based autoregressive model. Uh, it's just the syntax. But what if we instead modeled execution more explicitly?

**[02:09](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=129s)** And what if we created a, maybe a natural language systematic description of programs, and neural models could ingest a more structured representation of what it means to execute code.

**[02:20](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=140s)** And then maybe we could emit autoregressively this representation too.

**[02:25](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=145s)** So that's one of our goals for CWM. We wanna predict program execution because we believe it might lead to us better modeling things about code, writing code, analyzing code, and beyond.

**[02:36](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=156s)** And so what we're gonna implicitly do is predict a transition function of program states as we go about executing.

**[02:44](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=164s)** So this is what execution tracing might look like in action. We have a program. We're gonna count the number of Rs in strawberry. And at each step, maybe we'll have some frame separator which will denote distinct lines of execution, and we'll actually explicitly have local variables.

**[03:02](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=182s)** We could in- introduce things about memory in that trace, and that will delineate line by line what's happening as our program executes. And this is something we could ostensibly feed to a model because each line of our execution trace maps to a corresponding line in a program.

**[03:18](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=198s)** We don't have to stop at functions. We could think about entire repository-level execution traces. We could think about distributed system-level execution traces. We could think about modeling execution for code contest solutions or something more complex, programs with high complexity.

**[03:33](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=213s)** We could also then transition that into, as I said, natural language tracing, and we'll see what that means in a moment.

**[03:39](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=219s)** But what does it actually look like to model that transition function at a high level as we start to parameterize the problem? Well, we have programs or we have data.

**[03:47](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=227s)** That's some state. We have an action executing the next line, and that results in the next state. And so both, both the program execution and the model's decision-making in an agentic sense, uh, can be modeled as a transition function.

**[04:03](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=243s)** So where are we? This broader approach, world modeling, we could say in an agentic reasoning setting, we have a problem, we have a model that thinks about the problem, it takes an action in the world, we get some feedback, maybe we fail, we think again, and we iteratively continue this process with feedback from the environment.

**[04:21](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=261s)** Maybe in the sense of code, that environment is just an execution, uh, in a, in a code setting, right? But with a world model, maybe we can actually simulate, we can imagine that action.

**[04:32](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=272s)** We can get feedback in our imagined environment, so we could actually generate execution traces about a program without executing it. And this gives us the ability to be far more efficient with how we actually structure our agentic execution.

**[04:45](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=285s)** We don't have to interact with the real world unless we're ready to.

**[04:51](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=291s)** So let's couple this with autoregressive large language models. Right now, we have a state of a program, we have an action, maybe the next line, and then we get to a new state, we take another action, et cetera.

**[05:03](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=303s)** And so we can sort of turn this with the execution tracing format I mentioned into almost a chain of thought that a model can just interpret. A model can learn to predict the next state of an execution trace.

**[05:15](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=315s)** And so an LLM can autoregressively generate token by token the state and action to state function with program executions as the starting point. Okay.

**[05:27](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=327s)** Let's talk about data for a second. Let's talk about for CWM, we gathered a huge amount of GitHub data. We take GitHub events, and as I said, um, we're interested in modeling things at the repo level if we can, at the systems level if we can.

**[05:42](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=342s)** We wanna have execution traces go outside of the scope of simple programs. And so we'll take a bunch of PRs, we'll mutate those PRs, predict changes, and we'll eventually have a raw PR dataset, and we can actually run tests or CI on those GitHub repos when we know they're passing, and then generate execution traces from that repo-level

**[06:02](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=362s)** data if we want.

**[06:04](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=364s)** So here we are at the artifact, the Code World Model itself. I'll talk a bit about what we did with it, how we trained it, and then what we can do with some of these interesting execution trace capabilities.

**[06:15](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=375s)** But first, it's a thirty-two billion parameter dense transformer. This is a model for research. This is not a huge MoE you can't play with. Uh, you can play with it right now.

**[06:25](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=385s)** It has a, a nice long context length for some reasoning tasks, and we train it end-to-end. We do all the pre-training and post-training ourselves.

**[06:34](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=394s)** Process is, we pre-train on a few trillion tokens. We mid-train on some more domain-specific data. We do some long context mid-training. We fine-tune further, uh, on some instruction following and reasoning tokens, and then we do this joint RL and agentic reasoning setup.

**[06:52](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=412s)** So let's parameterize the problem even more broadly with CWM. We have a prompt, we have an agent, we do some reasoning, we take an action. We can use a tool, we can emit text, which is code that goes into the environment.

**[07:06](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=426s)** We take a step, and from that environment, we get a few things back. We get tokens, we get rewards, we get log probabilities. We might get compiler output. So with CWM, we're also taking a, a big step back with how we interact with the environment.

**[07:19](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=439s)** C- CWM is a very Bash-oriented model. It has fewer tools than do other models, and it has to learn how to use the terminal pretty well to solve a lot of the tasks we give it.

**[07:32](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=452s)** And this starts with SWE-RL, and with SWE-RL, we take a GitHub issue, we feed it to the agent, starting with that repository level data set f- from before, and we just use Bash, right?

**[07:43](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=463s)** We learn commands, uh, in Bash, and that lets us mutate our environment, that lets us mutate the state of files. We can maybe use an edit tool eventually or create content and then submit things.

**[07:55](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=475s)** But ultimately, we're trying to put the model in an environment that's very, very similar to what an engineer would be in and, and learn end-to-end in a Bash-based setting.

**[08:05](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=485s)** Okay. So we can bootstrap this setup further. We can do some SFT before RL, and we can find some failure modes for the model. We can rejection sample, so we can take a bunch of agentic reasoning traces on code tasks that failed, and we can basically feed those back into the model.

**[08:24](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=504s)** So in this example here, we have a thinking trace where we're thinking about instantiation logic for some code, and I can look for that code. I can call an explicit grep function, and this is something we did with CWM, again, with fewer tools and a larger emphasis on Bash as a starting point.

**[08:43](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=523s)** Let's talk about post-training for a moment. We wanna scale post-training quite a bit. This is the trend we see, and we're getting a lot of excellent returns out, out of, uh, from a reasoning perspective when we post-train.

**[08:54](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=534s)** So part of solving this for CWM, because we have a small model, this is an opportunity to really scale up how we do post-training and in particular to improve the throughput of the system.

**[09:06](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=546s)** And we're doing an asynchronous RL-based setup. We have samplers. We have an environment where we can execute in the terminal and get output. We have a bunch of trajectories, reasoning trajectories we output.

**[09:16](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=556s)** We have a trainer where we compute gradients and score trajectories. We have a source of truth for the model, and then that loop repeats.

**[09:26](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=566s)** So what's the challenge here? We have this loop, right? We have samplers predicting trajectories. We have scoring trajectories we're executing in the environment. As we're doing this, we're gonna update a model eventually.

**[09:35](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=575s)** We have a produce-consume pipeline problem, and so samplers are producing lots of trajectories that are consumed by those trainers. We need to synchronize weights. And so we solve this in CWM with a very, very asynchronous model.

**[09:50](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=590s)** So of course, we have a trainer that's sending a model checkpoint to a sampler very, very eagerly. We have trajectories which are being sampled and then sent back to trainers very eagerly.

**[10:03](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=603s)** But in particular, we have queues. So we actually will have many models queued up to be input into a sampling system. We'll have many trajectories queued up to be scored and then added vis-a-vis gradients to the trained model.

**[10:19](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=619s)** And so this setup stays relatively on policy, even though it's highly asynchronous, and we're not really waiting for much with this setup. We're able to achieve very, very strong throughput, uh, because of the asynchronicity.

**[10:34](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=634s)** So one interesting feature of this, which is increasingly common, is that we're actually updating models mid-trajectory. So I have a model which we're sampling from. It's interacting with the environment.

**[10:46](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=646s)** It's generating data. It's executing Bash commands. It's executing code. It's getting output. And I might actually update that model while it's interacting with the environment. So mid-trajectory, I could totally swap out the model with a new checkpoint, and the trajectory will change a little bit.

**[11:05](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=665s)** Uh, theoretically, that trajectory is a bit off policy, but the guarantees we have with this system are quite strong still, and that's because of the throughputs and because of the amount of data we see.

**[11:17](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=677s)** We're able to make a lot of guarantees around and take a lot of risk with updating the model on the fly. And this gives us really a system with very, very few bottlenecks overall.

**[11:28](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=688s)** Because we're queuing models, we're queuing trajectories, we don't have to wait until anything is done.

**[11:34](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=694s)** Okay. So overall, we post-train on still a relatively small number of steps at pretty large scale, and we process about two hundred and some billion tokens, and this scale works really well.

**[11:49](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=709s)** It produces a strong model, a strong open model. It's a pretty small model. It punches above its weight. It's very nice. It's pretty versatile. It uses tools in Bash very well.

**[12:01](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=721s)** But what can you, what can you actually do with, uh, with this model, right? What can we do with a model that understands program execution traces, that maybe has a good understanding of how-

**[12:10](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=730s)** How a program will run and predicting future state of a program.

**[12:16](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=736s)** CWM traces code really well, right? We know that. We've showed it execution traces. And I can actually give it a function, and then it can go and trace line by line that function with very, very high accuracy.

**[12:28](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=748s)** It can show me the values of local variables at certain points, again, with a lot of precision.

**[12:35](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=755s)** And this gives us some pretty interesting capabilities. I can think about a neural debugger on top of a model.

**[12:44](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=764s)** Traditionally, right, I have a piece of code. I don't know what I wanna write. I put some question marks. Historically, I might prompt a model with natural language. I wanna set the valuable, uh, the variable left and right to be something in particular.

**[12:58](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=778s)** I don't know what it is. Uh, now I need to specify very fully the ambiguity that I'm experiencing with how to complete my program. With CWM, I can express those things very naturally in line with code, and I can actually express the shape of the program I want with code, and the model will fill in the rest.

**[13:17](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=797s)** And the model fills in the rest by understanding that the user wrote a for loop here. The user wrote a condition here. The user left a variable unassigned. Well, if I were to go execute that, I could simulate the execution of that loop and understand better what it is the user is really after.

**[13:35](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=815s)** And so a neural debugger is something that helps you compose with code side by side. It's not just generating code. And it allows you to, again, express the semantics of code very, very loosely but also very, very precisely.

**[13:49](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=829s)** So if I have a piece of code where I, I want a certain structure, I can ensure that the model understands that structure and, and can implicitly trace the execution.

**[14:01](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=841s)** This will make theoreticians bristle, but I can also think about some really ambitious things in computer science. The halting problem we know is this very fundamental problem where we don't know if a c- if a program is going to, to halt, to stop executing, to terminate.

**[14:18](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=858s)** And in particular, this is tough because in order to know if a program halts, we would have to simulate the entire execution of the program, which, if it didn't halt, would take forever.

**[14:28](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=868s)** So the halting problem is in some sense a difficult problem to simulate or decide. And so the question we can ask with CWM is, "Can I approximate some of these things?

**[14:39](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=879s)** Can I concretely reason about program execution dynamics in this sense?" So can I say, "Here's a program. Does it halt?" Maybe the model, by simulating execution, can understand really, really high-level patterns.

**[14:56](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=896s)** In the same way, the model can understand high-level patterns in broader systems, right? I could use this to debug a huge distributed system where executing code is very, very expensive or even an expensive function on a single machine, right?

**[15:11](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=911s)** But the ability to have an implicit world model internally where I'm simulating what's happening with a piece of code or a broader system gives me the ability to reason about it without executing otherwise expensive things.

**[15:25](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=925s)** So we can make some progress with the halting problem by building a model that simulates it, that simulates execution, and from there we can

**[15:35](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=935s)** simulate and approximate what it means to solve otherwise impossible problems in computer science. So this is pretty interesting.

**[15:43](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=943s)** With that, I wanna encourage everyone to go build on CWM.

**[15:50](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=950s)** Uh, this talk does halt. This talk does terminate. [audience laughs]

**[15:54](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=954s)** Um, and the model's available on Hugging Face. We have some code on GitHub which will help you get started with inference in a fashion where you can twiddle bits a bit more.

**[16:03](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=963s)** We also have a technical report, again, where we really try to be as open as possible with all of these details around training. This post-training setup I mentioned is explained in even more excruciating detail as well as some of the data that we use for execution training and some of what we imagine a model with these capabilities

**[16:19](https://www.youtube.com/watch?v=sYgE4ppDFOQ&t=979s)** could be used for. Thanks for your time. Have fun. [audience applauds] [upbeat music]
