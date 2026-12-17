---
title: "From fork() to Fleet: Designing an Agent Sandbox Cloud — Abhishek Bhardwaj, OpenAI"
video_id: "OqM67QG_Ikk"
url: "https://www.youtube.com/watch?v=OqM67QG_Ikk"
upload_date: "2026-07-13"
date_precision: "exact"
duration: "44:34"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 7839
---

# From fork() to Fleet: Designing an Agent Sandbox Cloud — Abhishek Bhardwaj, OpenAI

[Watch on YouTube](https://www.youtube.com/watch?v=OqM67QG_Ikk) · uploaded 2026-07-13 · 44:34 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/OqM67QG_Ikk-from-fork-fleet-designing-agent-sandbox-cloud))

## Transcript

**[00:00](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=0s)** [on-hold music]

**[00:12](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=12s)** Welcome everyone. Can you guys hear me okay?

**[00:14](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=14s)** Yeah.

**[00:15](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=15s)** I've been standing here for fifteen minutes without saying anything, so [laughs] we can start now. My name's Abhishek. I'm on the RL and agent infrastructure team at OpenAI. Um, what that means is we work on the infra for reinforcement learning specifically, and on the product side, we also develop infra that helps run untrusted code, uh, as part of

**[00:36](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=36s)** ChatGPT, Codex Web securely and reliably at scale. This talk is called From fork() to Fleet: Designing an Agent Sandbox Cloud. Um, I'll be very clear that there are a lot of words in the title that have OS and infra concepts, but this is a first principles talk.

**[00:53](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=53s)** Uh, so we'll cover what sandboxes are and why they are needed from first principles. We will also try to cover design intuitions around designing an agent sandbox, uh, cloud to run sandboxes securely and reliably at scale.

**[01:07](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=67s)** So if, if some of these words don't mean anything, don't be worried. We'll explain from first principles and, and go from there.

**[01:15](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=75s)** Um, last year I gave a ta- talk called, uh, How to Build an AI Sandbox from Scratch. Uh, if, if you're interested, you can, uh, look at that talk as well.

**[01:24](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=84s)** Think of this as a spiritual sequel, uh, to that talk.

**[01:31](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=91s)** Okay, so now let's forget about sandboxes or clouds for a second. Let's just go back in time. ChatGPT came out. It's a very large pre-trained model. Uh, people ask all sorts of questions, and it responds really, really well, really, really human-like answers.

**[01:45](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=105s)** But when people ask questions like, "What is three plus three?" Or, "What, how many Rs in strawberry?" Sometimes it works and sometimes it doesn't.

**[01:54](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=114s)** It answers questions like, "What is three plus three?" quite well because it's trained on the entire Internet, and apparently people have written three plus three equal to six many, many times on the Internet, so it gets it right.

**[02:07](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=127s)** Uh, but people haven't asked how many Rs in strawberry enough on the Internet, and so it gets it wrong. And so it's obvious that for anything code or math related, uh, or any problem which has a verifiable reward, which means that it can be tested whether it's true or false, uh, the model needs something more.

**[02:26](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=146s)** And the key unlock was that given the model, uh, tool calling capability or a way to execute code, the model gets these verifiable reward questions around code and math correctly.

**[02:39](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=159s)** And that's from first principles came that if we give the models the ability to execute code, it can hill climb and be very, very good at, uh, math, code, and other domains that have verifiable rewards.

**[02:51](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=171s)** Like cut to twenty twenty-six, and we are seeing the, the consequences of doing that at scale. Uh, so now how can it answer what is three plus three, and how can it answer how many Rs in strawberry?

**[03:04](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=184s)** Well, it can write code to do this [laughs]. So if you see the diagram, like, uh, we have a training loop, and the training loop gives it tasks or questions, and then the training and the harness then parses the response of the model, and the response might say, "Hey, execute code on my behalf."

**[03:21](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=201s)** Uh, the, the harness is responsible for executing the code, and then a grader judges whether the answer is correct or not, and then the training loop backprops and changes the weights and that's how we train it to do two things.

**[03:34](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=214s)** We train it to call code execution or tools on certain classes of problems, and secondly, we ensure that the code it executes actually solves the problem. So this is why, like, tool calling is important, uh, on the training side.

**[03:51](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=231s)** Now let's talk about the product side. In the previous slide, we showed how the models are trained to emit, uh, code in order to solve certain tasks. The agent executes the code, and we verify the reward.

**[04:04](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=244s)** Well, all of this is useless if we don't support this model on the product side. So it's basically the same slide as before, but we don't have a training loop, and now the harness is parsing the response and calling, uh, the tools and executing the code somewhere, right?

**[04:21](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=261s)** So where is this code or tool being executed, right? This could be your laptop, like with Codex or any agent you want, or it could be a node on the cloud with Codex Web or ChatGPT.

**[04:33](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=273s)** While we can expect the model to generate non-malicious code, but good security practices and hygiene mean that we want to protect our environment, whether it's a laptop or the cloud node.

**[04:44](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=284s)** Attacks can be, like, intentional or unintentional, and we want to protect against those. And it could be like trying to get root on your system or trying to exploit a kernel vulnerability.

**[04:55](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=295s)** The models are getting really, really big, and they might try to help you in an overzealous fashion and try to get root to do so. So we want to try and avoid and make sure, like, it doesn't attack the node or where it's running.

**[05:07](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=307s)** Thus, this is where the sandbox come, comes in. We need the sandbox to run this untrusted code and ensure that it can do its work, but it shouldn't be able to exploit any vulnerabilities and get root on your system.

**[05:19](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=319s)** In the cloud, other sandboxes with other users' data must, might be running as well, and we don't want it attacking and getting data of other users out. So a sandbox is a place, uh, an environment in which you can run these tool calls and execute code on behalf of the model securely, and it could be on your

**[05:36](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=336s)** laptop, or it could be on the cloud.

**[05:40](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=340s)** Uh, I, I think that, like, everyone's probably used OpenClaw or any agent like that. Um, I think it's a very, very, very big peek into what's to come. A lot of these agents are running locally on your laptops, and I think it's [laughs] it's kind of a slap on the face for twenty years of cloud computing that everyone's

**[06:01](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=361s)** running this locally on, on their laptops. And if you see the, the image, I don't know if this is an actual product, but it's very funny because the lid of the laptop is open.

**[06:10](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=370s)** It's because you don't want your agents to sleep. Well, we have a whole cloud. There are, like, industries built on this thing, so I think, like, the future is, like- Us running your agents in the cloud, like they're persistent, long-running, and I really, really hope that moving forward, this is not something you see, uh, anywhere.

**[06:28](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=388s)** But people rented like VPSs, they ran OpenClaws on Hetzner or Mac Minis in the cloud. So I think like OpenClaw was a very, very good like peek into like what might be for like sandbox clouds in the future.

**[06:45](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=405s)** We've discussed why sandboxes, uh, are important in both research and product, uh, but they have slightly different needs. Um, on research, we want to optimize for throughput. We want to run many, many training loops at scale, uh, and have many, many rollouts.

**[07:02](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=422s)** Um, a rollout is one version of a task. So what is three plus three? And you might have five or five answers to it, and one answer is a rollout.

**[07:10](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=430s)** Um, we want to take many, many shots on goal in parallel. Uh, and so throughput is very, very important, uh, in research. In product, latency is very important. I think any, any successful product in the last twenty years has been super fast.

**[07:25](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=445s)** So if, if you don't start a sandbox in time, and you don't execute code fast enough, people will churn, uh, from your product. Um, reliability is important on both, both sides.

**[07:36](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=456s)** Like if you fail constantly, you've wasted like GPU tokens, uh, on both sides, and GPU is like gold right now. So you want to just make sure all the tokens you're getting, uh, are useful.

**[07:48](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=468s)** Um, and similarly on like if, if you're not-- if your agents aren't reliable on the product side, like it's game over, right? Like people will churn from your product.

**[07:56](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=476s)** Uh, security is also important. Um, on the research side, like, uh, we are training on OpenAI infrastructure, so if a model gets root and it's not aligned, it can try to attack OpenAI infrastructure, it can exfiltrate and release our model weights or whatever.

**[08:12](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=492s)** And then on the product side, it can exfiltrate other users' data, attack the infrastructure as well. So security is important for like both, both, uh, research and product.

**[08:25](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=505s)** So today we'll focus on these three pillars. There are many, many parts of a sandbox cloud, but we'll specifically focus on runtime. So how can we run a sandbox on one node securely?

**[08:35](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=515s)** Secondly, we'll focus on persistence. Uh, I think compute was the first unlock. People realized you give sandboxes a, a Linux computer, and they do crazy things because they're pre-trained on so much Linux data.

**[08:48](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=528s)** But I think now if you help them-- if you give them a computer with an actual disk that can be saved, then they become a true knowledge worker. And the last part is orchestration and how to run these at scale for many, many users at ChatGPT, uh, and Codex scale.

**[09:03](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=543s)** Yeah. So before we start, this is a first principles talk. So let's discuss like how Linux executes code on your machine, right? So on Linux, a thread is the smallest unit of execution.

**[09:18](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=558s)** Um, the kernel is the thing that provides privileged access to a thread via something called system calls or IOCTLS. So whenever, whenever the user space program wants to access some hardware or some privileged resource, it needs to talk to the kernel and call this like operation that switches the hardware context, uh, to a more privileged context.

**[09:42](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=582s)** And so let's look at what that looks like.

**[09:45](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=585s)** So if you see here, your processor has like different rings of execution. So based on which ring you're executing in, you get different privileges. So the kernel mode is executing in ring zero.

**[09:56](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=596s)** It has the highest privilege, and anything in user mode is, uh, running in ring three. Whenever we want to access privileged resources, we call system call instructions that change the context of the CPU.

**[10:10](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=610s)** And so there are two attack vectors in a Linux system, right? First is getting root. In getting root, you're still in ring three, but you're the highest privileged user on the system.

**[10:21](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=621s)** So you can actually pretty much do anything on the system. You can read your SSH keys, encryption data, et cetera. And then the second version is actually running a, a kernel mode exploit, so running code in ring zero.

**[10:34](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=634s)** Uh, this is terrible. You can actually dump processes, memories, and like, like I don't even want to say what all can happen. So you can get root, and you can have kernel exploits, and if you get kernel exploit, it's like it's a, it's a New York Times article waiting to happen.

**[10:47](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=647s)** So, so these are the two attack vectors on a Linux, uh, system.

**[10:52](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=652s)** Uh, so with that background, let's design the simplest way to execute tools on a Linux system. Uh, for example, we can literally have an API server that your har-harness is calling, and it-- for every tool call, it can fork a process, exec the tool that the model needs, and just have a fork and exec model, right?

**[11:15](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=675s)** So now there are a couple of problems, uh, with this, uh, model, right? A, as we discussed the execution model, the forked process can now directly talk to the kernel, and so the model can try to attack the kernel, get root, or try to get a kernel exploit, right?

**[11:32](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=692s)** The second thing is imagine [chuckles] you have a while loop and just forking processes in one tool call, right? So now you've kind of become a bad neighbor or a noisy neighbor, and you've kind of brought down the node and no other tool calls can run, right?

**[11:46](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=706s)** So fork exec is the simplest thing you can do. It has one thing going for it. It's the most performant solution, uh, because there's-- it's, it's as fast as just forking something.

**[11:56](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=716s)** It's native performance. But everything else is very bad about this solution. Yeah.

**[12:02](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=722s)** Uh, [clears throat] so like we saw that fork and exec-ing was bad. There was a noisy neighbor issue, and there's a security issue. We now turn to something called containers on Linux.

**[12:13](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=733s)** Uh, you must have heard of Docker and other things associated with the containers. But remember, this is the first principles talk. So let's go what-- in deep into what containers are in their very raw form.

**[12:24](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=744s)** Containers rely on two concepts on Linux, uh, namely namespaces and cgroups. Uh, namespaces are for resource isolation, and cgroups are for controlling the amount of resources a, a set of processes, uh, can consume, right?

**[12:39](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=759s)** So, let's see in depth how they can help our problems.

**[12:44](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=764s)** So, in this diagram, you can see that there are different type of namespaces, uh, a set of processes can have. So, on the left, you can see, uh, this container has a PID namespace.

**[12:56](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=776s)** So inside, inside that process namespace, it looks like we have a process hierarchy of PIDs one, two, and three. But if you look at the PIDs from outside the container, they're just regular processes with other PIDs, right?

**[13:10](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=790s)** So, you've abs-abstracted one resource, which is the process inside this container. Another example is a mount namespace. So, if you see the bottom half of the diagram, you can mount any file system on top of, uh, any mount inside the container.

**[13:25](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=805s)** But from outside, the original mount is still visible, right? So, this is a nice way of like isolating different resources in a container, and there are many namespaces like PID, network, mount, et cetera.

**[13:36](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=816s)** Uh, so moving on to the second principle of containers, right? Like cgroups. So now we have a way to isolate resources within containers via namespaces. But remember, I gave the example of, uh, someone doing a while with fork(), right?

**[13:53](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=833s)** Like, how can we control that? Well, we can have cgroups and control how much CPU and memory a container can, uh, uh, consume, and that way, like, we can, like, uh, make sure that one container doesn't bring down the entire node.

**[14:07](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=847s)** So, namespaces and cgroups provide some amount of isolation, uh, and control on the, uh, system resources to not bring it down in case it's malicious or bad. Yeah.

**[14:19](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=859s)** Um, if you've seen the previous diagrams, uh, there's-- the, the fundamental problem with containers is that there are still native processes, uh, running on the host. So, even if we abstract resources and two containers can't attack each other because their resources are isolated, but a process in a container can still exploit the kernel boundary and try to

**[14:40](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=880s)** get root or a kernel exploit, right? And once they can get root, they can attack other people's data from other sandboxes, exfiltrate data, and try to get control of the node like we discussed before.

**[14:50](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=890s)** Yeah. So, security is a spectrum. Like, you can still get a decent amount of protection from containers. Uh, one example to do this is something called seccomp. So, you can actually have a filter on the amount of system calls, uh, your container can call, and you can also control the arguments each system call can take.

**[15:13](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=913s)** So, you can say that you're reducing the attack surface of the kernel, uh, for, for this, like, container and, like, kinda have some amount of sanity on how it can attack the kernel.

**[15:23](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=923s)** The problem with this is that many times you don't know beforehand what system calls some container might call, right? So, now you are blocking requests for users, and later on, like, you have to, like, change the seccomp filter to allow something or not allow something.

**[15:38](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=938s)** So, the feedback loop is, like, pretty bad for a product like OpenClaw or any agent that wants to do, like, crazy things, right? Like, you want to make magical experiences happen in the sandbox, and you don't want to restrict them, right?

**[15:51](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=951s)** So yeah, th-this is the fight. Like, to sum it up, like, containers interact with the same host kernel, so they do, they do have some protections, but at the end, it's the same host kernel they're trying to attack, right?

**[16:01](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=961s)** And they can get root and kernel exploits, et cetera.

**[16:06](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=966s)** Yeah. So, we went from, like, forking to containers. Like, raw fork was obviously very, very bad for all the reasons. Uh, containers are better than fork because they still have some protection, and you can still have seccomp for reducing the attack surface.

**[16:20](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=980s)** Can we do better? Can we reduce the host kernel exposure, uh, a little bit more?

**[16:27](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=987s)** Yeah. So, the second thing we can discuss is, uh, to solve the attack surface problem is something called gVisor. The crux of the security boundary is the kernel API from before.

**[16:37](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=997s)** So, gVisor uses this point as its key security story. Um, so gVisor implements a lot of syscalls in user space. You can think of it as an application kernel.

**[16:49](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1009s)** Its sentry is a user space kernel written in Go, and the file system is accessed by another daemon called the gofer. So, the sentry, uh, implements the Linux API itself, including process management, workload management.

**[17:03](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1023s)** And whenever you call a system call, it's intercepted, and it's, like, serviced by this user space, uh, program. So, then you can argue that you're not implementing an attacking code that's running in ring zero or kernel mode.

**[17:16](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1036s)** You're actually running in user space and ring three, and any exploit you have is still in user space, so it's better than you exploiting the kernel directly.

**[17:26](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1046s)** But the fundamental problem is that the sentry and the gofer, like, just going back, the sentry and the gopher are still on top of the host kernel. So, if there is an exploit on them, you can still have a chained two-step exploit.

**[17:41](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1061s)** So, you first exploit a problem in the sentry or the gofer, and then you exploit from the gopher to the kernel, right? You can still get to the host kernel eventually.

**[17:50](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1070s)** And with, with these models, uh, of, like, five point six and other types, like, you can have, like, like, them, like, figuring out bug reports and these things and, like, trying to chain exploits, right?

**[18:01](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1081s)** So, you can still get to the host kernel, right?

**[18:05](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1085s)** So yeah, the chain is harder here because it's a two-step chain compared to the others, but it's still reachable. Like, can we do better than this? Yeah.

**[18:18](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1098s)** Yeah. That's the same slide. It's saying that in all of these, uh, solutions, you can eventually get to the host kernel, whether it's fork, gVisor, or containers. Yeah.

**[18:29](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1109s)** So the key question is, can we have a way in which untrusted or malicious code can have exploits, but they can never or find it very, very hard to exploit the host, right?

**[18:40](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1120s)** So even if I can get root, even I, if I can exploit the kernel, I still want my host to be protected, right? Like, that's the final goal we have.

**[18:49](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1129s)** So do we have something that we can use for this? So if you've used-- if you've, like, known some of my background, you'll know where I'm going with this.

**[18:57](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1137s)** Uh, so turns out Linux provides a very, very nice thing called virtualization, uh, which is hardware-powered at the CPU level.

**[19:07](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1147s)** And it provides an abstraction at the hardware level, so-- which means that even if you can get, uh, root or ex-execute in, like, ring zero in the guest, your host is still protected.

**[19:20](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1160s)** And this happens because the guest kernel runs in ring zero, but in a separate processor context called VMX non-root, while the host kernel and the hypi-hypervisor run in ring zero in something called VMX root mode.

**[19:33](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1173s)** So ring zero gives the guest kernel full control inside the guest, but no control on the host. So you can exploit the guest all you want, but the host is still protected.

**[19:44](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1184s)** Uh, the processor has to switch between the guest and the host whenever the guest wants to access some privileged, uh, resource. We'll see how that works. But that is a key trade-off here.

**[19:54](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1194s)** There's a performance penalty you pay every time the CPU is switching back and forth between these two modes. Let's see with a diagram what I mean, um.

**[20:03](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1203s)** So you can see in, in the, in the old diagram, we showed ring zero and ring three for executing users, user space and kernel code. But here, the guest kernel and the guest user space, uh, are running in separate, like, CPU context.

**[20:17](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1217s)** So this is guaranteed at a hardware level. And so if you can-- even if you can get to ring zero in the guest, like, your host is, uh, like, protected, uh, from it.

**[20:31](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1231s)** Yeah. Now let's talk about, uh, what, what does paravirtualized and hardware-based virtualization mean. This is the key of all the VM sandboxes you might have seen on Hacker News or Reddit.

**[20:42](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1242s)** So we'll, we'll go from step by step, right? So on the right-hand side, you see something called the VMM. Um, is-- can any- can everyone see that on the right-hand side?

**[20:51](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1251s)** Yeah. It-- The VMM stands for virtual machine monitor.

**[20:56](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1256s)** Um, this software is called a virtual machine monitor, and you might have heard of QEMU when you search, search for Linux virtualization. QEMU and other VMMs, their sole job is to talk to /dev/kvm.

**[21:09](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1269s)** So you see that arrow going down, like the /dev/kvm is the hypervisor API of the Linux kernel. All QEMU and other VMMs do is set up the kernel root FS, set up some-- allocate some memory for this guest virtual machine, and call, like, into the devkvm API.

**[21:29](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1289s)** As discussed inside, when the, when the guest runs on the left-hand side, it's running as a completely different Linux system. It doesn't know what's happening on the host side, but it has these devices like a block device or a net device coming up as regular Linux devices.

**[21:46](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1306s)** But when it actually tries to access the devices, they exit out to the host context, and if you see the block back-end and the network back-end, there act-- there's actually code running emulating the devices in the host, uh.

**[21:59](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1319s)** So whenever the guest exits out, it's being serviced by the VMM process and these device processes.

**[22:06](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1326s)** So what do we mean by paravirtualization? Uh, so paravirtualization means that we want good performance while we want to access hardware in the guest. So the guest drivers, when you t- when the user space talks to them, the guest drivers are aware that they're running in a virtual machine.

**[22:23](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1343s)** And so they talk via something called virtio, uh, which is a more efficient way of the guest and the host talking to each other. Uh, and so inside, there are just PCI devices like any other hardware, and when you talk to the PCI devices, you magically exit out onto the host.

**[22:39](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1359s)** Uh, so fifteen, twenty years ago, a bunch of Linux wizards [chuckles] made this thing happen and made this performant, and it, it lit-- it truly is magical, like how it works reliably and performantly across different, uh, hardware processors.

**[22:51](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1371s)** And so from the host's point of view, when this is running, you just see a blocked thread. Like if you do a ps, you'll see a blocked thread, but that's running on the guest context.

**[23:02](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1382s)** And when the thread exits out, the thread finally wakes up. It wakes up in this VMM process, and the process runs, and it's running inside. Yeah.

**[23:13](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1393s)** Yeah. So we had this seismic shift in twenty twenty-three where a bunch of new VMMs came. For a long time, it was just QEMU that was used for running virtual machines.

**[23:25](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1405s)** But QEMU has a lot of cruft. It supports many, many architectures. It has many devices, and it's written in C. And historically, many, many escape attacks were attacking the devices written in C.

**[23:37](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1417s)** So the first w- the first Rust-based VMM was something called crosvm, which our team at Google wrote, uh, when I was there, to support Linux virtual machines on top of Chromebooks.

**[23:48](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1428s)** And the key point here was that we don't need all the cruft of QEMU, QEMU, and we can use Rust to be a memory-safe implementation of this tricky system software.

**[23:58](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1438s)** And secondly, like, we have these emulated devices that we can jail. So if you attack the block device, we've only given it permission to at-access block resources. So you can't access network resources.

**[24:10](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1450s)** Similarly, if you attack the net device, we've, we've jailed it, and we don't give it access to block resources. So then you can still have a second gate of security.

**[24:19](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1459s)** So both Rust-based safety, like being memory-safe, and this jailing at a more granular level at the device, like, provides better safety than just QEMU. Yeah.

**[24:31](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1471s)** So you must have heard this word microVMs, like, everywhere and, like, no one really answers, like, uh, why the word micro comes. Uh, so turns out it has nothing to do with what's running inside the guest.

**[24:43](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1483s)** It's, it's everything to do with the VMM itself. So all these new age Rust-based VMMs, uh, they have a much smaller memory footprint because they don't support as many devices, and they also boot much faster because they don't have as much cruft.

**[24:58](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1498s)** So a mixture of, like, just less bloo- less bloat and just booting up faster is why the industry has called them, uh, microVMs. Yeah.

**[25:08](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1508s)** Uh, one second. Uh, yeah, sorry. Uh, and then you must have seen Firecracker and cloud-hypervisor. I-- There's a lot of confusion around what-- who came before. [chuckles] crosvm was the first, like, Rust-based VMM that came before, and then Firecracker forked CrossVM, and it's used on Amazon for their Lambda and serverless load.

**[25:28](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1528s)** And cloud-hypervisor is a more general, like, VMM that many, many companies, like, contribute to. And when you s- historically see microVMs on the internet, like, it's powered by one of these VMMs, basically.

**[25:40](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1540s)** Yeah. So it may seem complicated, but at the end, everything is APIs. Uh, microVMs are no different. Um, so here's a small view of how you can actually start a microVM.

**[25:53](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1553s)** So your harness actually forks a cloud-hypervisor binary process. When the process starts, it exposes an API over a Unix domain socket. And if you can see in step two, we call the create API and give it, like, the root FS, kernel, CPU, and memory.

**[26:09](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1569s)** And then we finally call start. And when we call start, you can see from previous diagrams that the VMM literally calls into /dev/kvm just like before, and it starts these, uh, like, guest, uh, microVM.

**[26:24](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1584s)** And then once the guest is running, the, like, in this case, the agent sandbox is running, it might be that I want to talk to something inside the sandbox to say that, "Hey, save your state," or I'm attaching some devices, or I'm doing some XYZ operation.

**[26:38](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1598s)** So generally in, in agent sandboxes, you have a PID1 that exposes an API server, and your harness or something on out- outside is talking to this, uh, uh, API, uh, server.

**[26:50](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1610s)** Uh, and then this is the way how you can use, like, microVMs to be, uh, agent sandboxes, uh, that, that can run, like, pr- more securely than the other primitives, uh, that we showed.

**[27:01](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1621s)** Yeah. Uh, in this case, we are using vsock, which is a socket that can help you communicate between the guest and the host, or you can use the IP stack on the node itself.

**[27:12](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1632s)** Yeah. And so there are no free lunches in systems. Uh, and so there are some trade-offs. So obviously you get really, really good isolation using microVMs at a hardware level.

**[27:24](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1644s)** Uh, you can still attack the host, but it's much harder. You have to attack the KVM stack, and then you have to attack the device. The chain is much, much harder to do, but it has been seen, and I'm sure it will be seen more with these models.

**[27:38](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1658s)** Um, you can jail the devices gran- granularly, so you can use seccomp and other security hardening things for the devices. So even if you get compromised on one device, your whole system cannot be brought down.

**[27:50](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1670s)** Um, and like I said, there is a performance overhead. Like, we-- like, when you are ex- exiting and, and entering the host and the guest context, it's a very, very heavy, uh, operation and you pay in, like, performance.

**[28:03](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1683s)** Um, memory sharing is not as easy. There's something called a balloon driver, and so you have to actually ask the guest to give back memory and reclaim it. So it's always a, like, reactive thing.

**[28:14](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1694s)** You can't immediately, like, reclaim and claim memory. Um, and then a lot of sandboxes these days have GPU access, uh, presumably for autoresearch or some sort of, like, ML research type of agents.

**[28:27](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1707s)** This is not as easy with microVMs. Uh, there's something called virtio-gpu, but that provides high-level graphic library type, uh, access. Um, for metal acc- direct metal access, there's something called VFIO, but it can only be shared by one sandbox at a time.

**[28:42](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1722s)** It cannot have multi-tenant things. But given all of this, my view is [chuckles] that security, like system tricks can cover performance issues, but they cannot hide security breaches. And as a company, you can lose trust once and it's, like, very hard to regain.

**[28:58](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1738s)** So I always prefer the more secure solution and try to make, make, make, make up with system tricks for performance issues. And in my history of, like, working on sandboxes, I've seen there are like-- I would call it like the seven stages of grief, the seven stages of sandboxing.

**[29:14](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1754s)** Like, in the end, everyone always wants a VM because they tried everything. They tried containers, gVisor, v8s, and then they realize, "Oh, I want a whole Linux box because I don't want to, like, end up without XYZ functionality.

**[29:28](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1768s)** And if I want a whole Linux box, I want to obviously be secure." So if you're a startup or a founder, like, in this space, like, let me save you the story and two years of grief.

**[29:38](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1778s)** Just please use microVMs from the start. And then if it doesn't work, tell me, and then we can talk about other things. [chuckles] So now we've discussed how to run untrusted code on one node, and I think [clears throat] now, like, people have woken up to the fact that these models are very, very good drivers of Linux boxes.

**[29:56](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1796s)** Like, so if you give them a computer, they can just pretty much do magical things, as we've seen with OpenClaw. They just pre-train on a lot of Linux, right?

**[30:04](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1804s)** However, like, imagine if I gave you a computer without a disk. Every time you close the laptop, like, your data and your work goes away, right? Like, that's not a fun world to live in.

**[30:15](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1815s)** And, and somehow the agents are some, in the cloud at least, are in this sort of world right now, right? So we want to give them durable storage. And so this, this part of the presentation is specifically working on disk storage, not memory persistence, but disk persistence.

**[30:30](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1830s)** So let's see why it's important and how we can do it. Like-

**[30:36](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1836s)** So as shown in previous diagrams, your microVMs have disks attached to them. Uh, they might be just files or other disk devices on the node that you pass through to the VM.

**[30:46](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1846s)** Um, and so from a product perspective, the task, the tasks that the users are doing in these sandboxes are becoming much more complicated and much more longer horizon. So people are making like presentations and entire GitHub repos are being created inside the sandbox now.

**[31:03](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1863s)** Now, imagine if, like, the node dies on the cloud or the model has a flake, and you created this, like, presentation and, like, you just lost it, right? It's, it's A, bad for us because we wasted a bunch of GPU tokens.

**[31:15](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1875s)** It's obviously bad for the user because you did a lot of this work and, and you lost it. So not just from a product perspective, uh, but just from like a good experience and like utilization perspective, we need to have some way to save the disk state of the sandbox.

**[31:33](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1893s)** And let's go into like three big use cases, uh, on what persistence can unlock, right?

**[31:40](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1900s)** So counterintuitively, persistence actually helps reliability and scale. Uh, they might seem like orthogonal concepts, but, but they're very much related. So, for instance, you have a long-running task in a sandbox that has many packages installed and, and you've created like GitHub repos and presentations and things, right?

**[31:58](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1918s)** If you keep checkpointing it periodically, and if the node fails or the cluster fails, you can now restore the sandbox in the exact checkpoint state on another node. You can also do it intentionally if you want to upgrade a cluster or do some AB testing on nodes.

**[32:13](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1933s)** The persistence has now let you reliably run sandboxes across your fleet, right? So it's a very good way to scale and be reliable. [clears throat]

**[32:23](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1943s)** Like I said, like, how many of you have used goal mode in Codex or know what it is? Yeah. Amazing, right? So if you, if you run goal mode, now it's like, like my-- I think three days is my record for running, uh, uh, something.

**[32:37](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1957s)** But, like, now people are doing longer and longer tasks, and I think this trend will continue in the cloud as well. So to support this, we obviously, like, need to have checkpointing so that the model can save state, restore it on another node, and, like, you can keep going forward and forward, right?

**[32:53](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1973s)** Like, uh, and so you're resilient to any failures, uh, across in the, in the infrastructure.

**[33:00](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1980s)** This is the most interesting part, actually, right? Like, so if your harness wants to explore multiple, like, solutions or sample spaces, it can actually checkpoint the sandbox state, and it can, like, do a Monte Carlo, like, tree search and, like, go ahead and, like, backtrack, checkpoint again.

**[33:17](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=1997s)** So this way, it can actually do rollouts over many, many days and come back with the actual, like, uh, solution, right? And I think my sincere hope is that if, if we make this infrastructure correct, we can help, like, solve diseases, like find new drugs, because the model can just keep going on for longer and longer, right?

**[33:35](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2015s)** But it doesn't happen till we have really, really rock-solid primitives to do this. Yeah.

**[33:41](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2021s)** And so given the needs and the, the, the

**[33:45](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2025s)** pillars we want to support, here are some of the things that this snapshotting solution should support, right? Uh, first, at ChatGPT or Codex scale, we want to do incremental snapshotting.

**[33:56](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2036s)** And what that means is like, if you call snapshot twice, I'm just snapshotting the diff between the two snapshots. Otherwise, if I have to save gigabytes of data at every turn, like, like, I'm gonna bankrupt the company and, uh, like, it's just a slow experience regardless, right?

**[34:12](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2052s)** Um, the snapshotting ex-- uh, API itself should be very, very cheap and fast, so the model and the harness can keep snapshotting and exploring, like, very fast. Um, and similarly, like, just like creation should be fast for products, like restoring is just nothing but just re-creation from a snapshot.

**[34:31](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2071s)** And so restoring should also be very, very fast for a good product experience. And then we have two paradigms we'll discuss. One is always saving, uh, in which the harness doesn't have to explicitly call a save API versus explic-explicit saving, where the harness is calling save, save, save.

**[34:50](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2090s)** We'll see how we can implement both. So I'll give a reference solution, um, yeah.

**[34:57](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2097s)** Uh, and then there are some more design choices with disk snapshotting, right? So first, like I said, on the left-hand side, do you want incremental or full snapshots? I argue, I think at our scale, we want incremental snapshotting.

**[35:09](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2109s)** Secondly, like, do you want to, uh, snapshot the entire root FS, or do you want to have certain folders like workspace or mount something, something that you want to, uh, you want to keep that, like, configurable?

**[35:22](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2122s)** And lastly, like, you-- we can see how you can snapshot at a file system level or at a block. So at-- In Linux, disks are nothing but block devices, and each file maps to different blocks.

**[35:32](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2132s)** We'll see after this. And so you can do very, very efficient, like, snapshotting by just zipping up the blocks that have changed for a file. Or you can do entire files that have changed, right, for more write amplification.

**[35:45](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2145s)** Uh, and the high level flow of snapshotting is basically you figure out what's changed, you zip it up, put it to the cloud, and then when you restore, you pull it down and, and you restore the microVM, right?

**[35:59](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2159s)** And so this is a first principles talk, and so I just wanted to go over how Linux storage works from first principles. So Linux represents disks as block devices.

**[36:09](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2169s)** So you see on the right, like, it thinks of a block device as having logical blocks from zero to N. Um, a file system maps directories and files into something called an inode data structure, and the inode says, okay, offset zero in file F maps to this block, logical block in disk D.

**[36:29](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2189s)** And then on the disk itself, there's firmware running which says, oh, logical block one is like sector hundred or sector five hundred or page XYZ. So the hierarchy is on these logical blocks up to the file system, uh, and we leverage that for block-based snapshotting.

**[36:45](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2205s)** And then within a microVM, there are two ways of accessing storage. On the left-hand side, you can think of this as sharing a folder like Google Drive, but it's very, very inefficient because you're-- the VM is doing file system operations, exiting at every file system operation, which is very inefficient.

**[37:03](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2223s)** Uh, on the right-hand side, you actually give a disk-like abstraction at a block. So you give a block device to the, uh, microVM, and it is way more efficient because you can use the caches inside, uh, the guest, and you don't have to exit out as much.

**[37:17](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2237s)** You only exit out when you truly need to access the block device and the host has to service you.

**[37:25](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2245s)** This is the high level, uh, diagram of how you will have always-on persistence, uh, in disk snapshotting. So if you have two microVMs, uh, they have a block device which it-- They will see this dot image as a block device inside.

**[37:42](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2262s)** And as they are writing to the block device, we are writing through to the cloud. So there's some sort of like distributed file system that we mount inside that's giving this, uh, always-on persistence.

**[37:53](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2273s)** And like I mentioned, for explicit persistence, uh, we have an actual API called the Save API.

**[38:01](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2281s)** Calling the Save API from the harness figures out what, figures out what's changed between the last snapshot. Uh, it bundles up this diff into an artifact and returns a snapshot ID.

**[38:14](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2294s)** Later on, you can give us this snapshot ID. We figure out the lineage of snapshots that make this snapshot ID, and then we download them one by one and apply it on the node, and you get a microVM restored with this thing.

**[38:27](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2307s)** Uh, so let's see like how, how we can implement this, right?

**[38:32](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2312s)** Give me one second. I wanna see how we are doing on time.

**[38:41](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2321s)** I think we have five minutes left, so we'll go faster. Yeah. So, uh, we can do explicit persistence, uh, using something called Copy-on-Write. So Linux has these XFS file systems, uh, XFS-like file systems.

**[38:54](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2334s)** So you can do pretty, pretty much have zero latency copies because you don't change any blocks when you copy. But when you actually change the blocks on a file, that's when you pay the penalty.

**[39:05](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2345s)** And so in this, in this design, we have a base dot image, which might be the Codex base image or whatever, like the ChatGPT base image. We create a zero copy on top of it, which is a writable layer.

**[39:17](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2357s)** And then when you write to it, now you're changing the blocks in this layer. And then when you want to snapshot, I use something called FIEMAP, which tells me what blocks have changed and what ranges.

**[39:28](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2368s)** I zip that up and store it to the cloud.

**[39:32](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2372s)** And I can do something very nifty here. I can actually lie to you while I'm uploading to the cloud, so the snapshot can happen, return very fast as I'm uploading in the background.

**[39:42](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2382s)** I don't have to wait till I'm back, uh, till I'm done uploading. And then on the other side, like I have this diff, I download this like artifact, I figure out what extents have changed, and then I apply it back on top of the base image, and I start the microVM again.

**[39:57](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2397s)** So now we have a restored sandbox with the exact same state at a block level, right?

**[40:03](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2403s)** Now, how can we do always-on persistence, right? Like, uh, so this is one way of doing this. I know there's NFS also and other like distributed file systems, but NFS, for instance, isn't as performant, and it's not POSIX-compliant.

**[40:16](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2416s)** And I think our models are just very good at anything POSIX-compliant and standard. So you can write a s-- you can write a file system actually on top of a, a GCS or S3 on durable block storage, and you can use something called NBD.

**[40:30](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2430s)** So i- within the sandbox, you'll actually see a block device, but inside it will have literally a tiered cache of blocks that are persisted first to an in-cluster cache, and then the in-cluster cache is like writing back to the, uh, uh, block storage, the object storage.

**[40:46](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2446s)** So you have this like nice global tiered architecture where you're actually like caching things at the block level and finally inside the microVM and get a very performant, uh, like file system inside.

**[40:59](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2459s)** Yeah. So that's the persistence part of the presentation. Uh, uh, and so the one takeaway I want you guys to think about is I think storage is the next unlock here.

**[41:08](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2468s)** As you're working on sandboxes, think of what, what all you can snapshot and restore fast to give like this new paradigm to harnesses so they can re-recover from failures and explore, do Monte Carlo like searches.

**[41:21](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2481s)** Uh, so we've discussed running things on one node, and of course, uh, if our one node dies, we are done. So we want to be able to run across many, many nodes across the world.

**[41:30](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2490s)** So I'm not gonna mention about Kubernetes or other like orchestration things. This is a first principles talk, so we'll lightly hint about the challenges here.

**[41:39](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2499s)** So [clears throat] ideally, we want multiple machines to support the runtime we discussed. So we can group nodes into clusters and spread the clusters across the regions. A top-level control plane chooses a cluster using region load and other factors, and it's not very different from the orchestrators you are familiar with.

**[41:58](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2518s)** Um, these, like it ideally chooses a cluster close to your ChatGPT cluster, so you can like have fast like, uh, access to the harness. Inside the cluster, there's a scheduler also, and the scheduler tells you which node to pick based on the load and other factors, right?

**[42:12](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2532s)** So if nodes are dying or failing, it won't choose that. It will intelligently like route the sandbox to the thing. And again, low latency and reliability remain very, very key north stars for this architecture. [clears throat]

**[42:26](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2546s)** And so here, like we can use some microVM features to support low latency creation ideas. So a lot of systems cheat for low latency. They pre-- they pre-warm like sandboxes, and they pick one, which is great.

**[42:38](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2558s)** Another way to do this is you can actually take a memory snapshot of a microVM and just in time start it, start it in milliseconds as the request comes.

**[42:47](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2567s)** And so you can leverage this like nice microVM property that you can save the guest memory and start from that. And the third one is a hybrid solution. So you can have a warm pool, but as it's growing, you can like grow it from the memory snapshot, so you can get best of both worlds.

**[43:02](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2582s)** Like the trade-off for a warm pool is that you're, you're consuming CPU and memory, uh, in idle state. Ideally, you don't want to do that, right? So there's a trade-off between, uh, one and three and two, basically.

**[43:14](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2594s)** Yeah. And so here is a way where we can use snapshot r-restore for better orchestration. So remember we discussed that a snapshot can have a lineage of many, many layers.

**[43:26](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2606s)** So once you want to restore from a snapshot and you find out you have like, let's say four layers that you want to pull down and that makes the lineage, you can actually like smartly route you to a node which has to download the least amount of stuff.

**[43:39](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2619s)** So in this diagram you can see node A has some layers, node C has some layers, but node B has all the layers that you need. So the scheduler then routes you and it, it gives it the highest score and routes it because it has all the snapshot layers.

**[43:52](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2632s)** So you can use like snapshot with orchestration to just have faster like, uh, uh, creates and even just more reliable, uh, uh, uh, like orchestration. Yeah. This is the talk, and, uh, hopefully it gives you some design intuition around like sandboxes, why they're important, what's the next unlock, and I, I want to see more of you guys

**[44:13](https://www.youtube.com/watch?v=OqM67QG_Ikk&t=2653s)** using it in a secure way. Thank you. [audience applauding] [outro music]
