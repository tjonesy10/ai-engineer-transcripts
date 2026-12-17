---
title: "Through the AI Fog: The Architectural Decision Agentic Security Depends On — Manoj Nair, Snyk"
video_id: "1EZdpEhwmNc"
url: "https://www.youtube.com/watch?v=1EZdpEhwmNc"
upload_date: "2026-07-20"
date_precision: "exact"
duration: "23:29"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 4278
---

# Through the AI Fog: The Architectural Decision Agentic Security Depends On — Manoj Nair, Snyk

[Watch on YouTube](https://www.youtube.com/watch?v=1EZdpEhwmNc) · uploaded 2026-07-20 · 23:29 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/1EZdpEhwmNc-through-ai-fog-architectural-decision-next-24))

## Transcript

**[00:00](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=0s)** [upbeat music] What's up, everyone? Good to see you all here in the very first ever security track at the World's Fair.

**[00:18](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=18s)** Um, pretty exciting day, honestly, because, uh, like all of you, I genuinely love this stuff, and having looked through the agenda for the speakers we have today, um, it's gonna be absolutely mind-blowingly useful and fun information.

**[00:33](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=33s)** So hopefully, if you stick around all day, by the end of the day, you'll be able to leave here, go back to your hotel rooms, and build some genuinely cool software, hopefully without humans in the loop, because that's the ultimate goal, right?

**[00:45](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=45s)** Like, how do we build truly safe, autonomous software at scale? And it's not something easy to do. So with that being said, I'm very excited to welcome my, my good friend and colleague, Manoj Nair.

**[00:58](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=58s)** He is S-Snyk's Chief Innovation Officer and CTO. Um, before Snyk, he was the Chief Cloud Officer at Commvault. He founded and ran HyperGrid. He did product and security leadership at HPE, Dell, and RSA, and he's got something like a dozen patents to his name, so he's kind of a legend in the space.

**[01:18](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=78s)** Uh, he also personally had a hand in curating this entire track, so if you like the talks today, please go up and say thank you to him after, but if not, then just don't blame me, basically.

**[01:28](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=88s)** Um, but yeah, welcome to the stage, Manoj. [applauding]

**[01:33](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=93s)** Thank, thank you, Randall. I was not expecting a bio. Hi, everyone. Um, really appreciate, uh, you all joining here, um, right after those great keynotes up front. Uh, I'm Manoj Nair, and, uh, I have the, uh, pleasure of leading an amazing team that is helping secure about, you know, five thousand enterprise customers around the globe.

**[01:57](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=117s)** Uh, so I get to look good about all of that, but some of what I'm gonna show is real data from those customers. Half of Fortune tw- uh, Fortune five hundred runs on Snyk, and some of the data is, you know, from those learnings.

**[02:12](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=132s)** But before that, I, I also wanna, like, talk about this, you know, the title of the talk was Cutting Through the AI Fog, I think. Well, the way we do that is by having tracks like this.

**[02:21](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=141s)** So last year we stood here, there were three thousand people at the AI Engineer World's Fair, and, you know, it really felt like security was missing in the room.

**[02:30](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=150s)** And thanks to Snyk's and the amazing partnership with the AI Engineer organization, we created the AI Security Summit in partnership with them, and we're creating this track. So it is really good to see this and all the great speakers who are gonna, you know, talk, um, here today with some fantastic knowledge.

**[02:46](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=166s)** But that is, in our mind, like, that's how we cut through the fog, right? Security needs to be very much part of the room. We're very passionate about it not slowing things down, but really, that's how you build trusted systems.

**[02:59](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=179s)** So one thing you're gonna hear from, from me quite a bit, uh, you know, in this, like, you know, one... If you take one thing, it's this notion of our learning from this real-life data and working with the biggest frontier labs in the world and the biggest companies in the world, is this concept that has really been,

**[03:18](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=198s)** you know, not questioned in security q- uh, before, but it is being asked now, right? Can, you know, the generator and the validator be the same? And our point is, you know, in some of the data you'll show for all kinds of reasons, why not, right?

**[03:31](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=211s)** And, and almost like if you know Snyk, don't think about the supply chain security company that shifted left. Like, a lot of what you'll see is the last eighteen months of what we have been doing with some of these very large enterprises in, in adopting, you know, these complex, uh, systems that are-- we all enjoy and we

**[03:48](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=228s)** love, and what is, what are we learning from that? Um, there are three problems that, you know, we hear when we talk to these customers, and I wanna share those, and I wanna, like, kind of show some of the data behind that.

**[04:01](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=241s)** Um, but you know, fundamentally, it's, it's really looking at this as, um, you think about this room and everyone that you support and, you know, you're building fast at the frontier.

**[04:12](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=252s)** The question nobody is answering is, "Can you trust what your agents just shipped and how they did it?" Right? And so if you'd like, really take, you know, the gist of...

**[04:23](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=263s)** And I, I have the joy of talking to all of these customers a lot. This is pretty much every, like, one, two, or three, or all of them. It's really the con-conversation that happens.

**[04:34](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=274s)** So autonomous attacks, like, you know, it's not Mythos, it's not, you know, and I said the M-word, but sorry. Uh, you know, it's, it's not, you know, uh, GPT-5 Five Eyes cyber.

**[04:45](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=285s)** It's like we're seeing that you can have these attacks. All the frontier labs have been used in automated attacks. You can do that even without having frontier models. We have shown it, so have the attackers, unfortunately.

**[04:58](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=298s)** With good context and good harness, now you have an attacker that never sleeps. What does it do? The fundamentals of things like application security that was already something we tried to disrupt for ten years have completely, you know, gone away.

**[05:10](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=310s)** Like, oh, you cannot have contextual risk management and say, "I fixed my criticals, and I fixed my highs, and I'm pretty good because everything else is too hard." No, you can string low vulnerabilities and, and, you know, create exploits.

**[05:22](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=322s)** You can do it without a lot of a harness with the Mythos class model, as we've seen, and, and but with a little bit of, you know, effort, you can do it with everything else.

**[05:29](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=329s)** So, so that's a big, big, you know, sea change in how, you know, we are seeing our customers actually react real time. And then you go, wow, a thousand enterprises spend over a million dollars for, you know, a Claude Code rollout.

**[05:46](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=346s)** So this is the answer, right? Well, hmm,

**[05:49](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=349s)** m-maybe. Let's, let's, let's pull that string a little bit. The-- there are existing classes of problems that are getting worse. The quality of code is unfortunately worse than human-generated code.

**[06:02](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=362s)** It's not like humans, we... You know, I'm an engineer. Like, I don't think I wrote perfect code. None of us do, so. But it is actually a little worse.

**[06:08](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=368s)** And so while if that was the only problem, that's okay. But what about the environment? All the things that we find as magical are based on skills and MCP servers and all these things that we wanna share and use, and those are intentionally or unintentionally both, you know, being poisoned and, you know, malware is injected in there,

**[06:28](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=388s)** and we'll show some of the research on that. And then the behavior of the agent, right? And so, so we're having these, these, you know, new patterns or problems compounding on top.

**[06:39](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=399s)** And then who here doesn't wanna become a, a, a AI company or in any room in the world, right? Every company, every board's like, "We're gonna transform our business, our workflows," or you're starting brand new, you are fully agentic.

**[06:51](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=411s)** And when you build with agents and models, that's an entirely new threat surface that was not part of the prior one. And so these are really the fundamental problems, right?

**[07:00](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=420s)** And, and this is... You know, I wanna share some of the real data. This is forty-eight hundred-plus customers in the last year. Their actual backlog quarter over quarter is like a hundred and eight percent more backlog.

**[07:14](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=434s)** So remember the-- what I said about attackers? It's not just the existing vulnerabilities, and unfortunately, there's millions of them if you have an enterprise of any size. It's the fact that we are growing them despite the best agents, des-despite things that we have done and the industry has done.

**[07:32](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=452s)** This trend is real, and it's, it's not good. And, you know, you have novel exploits, but they're not novel, like the LiteLLM exploit. You think about, like, it's really taking existing vulnerabilities in the new surface and, and chaining them together.

**[07:48](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=468s)** And so they create a much bigger blast radius right now at the pace at which work's being done. And yeah, speed is a big part of this, but it's not just speed.

**[07:57](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=477s)** And, you know, just this, um, last week we had the Five Eyes, uh, you know, um, these are the, the, the Western world's, uh, intelligence leaders talking about AI will bypass cybersecurity systems in months, not years.

**[08:11](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=491s)** Now, I don't sh-- you know, share this. I hate to have the scare tactic. It's just a fact. It's getting ready for, you know, whatever is coming, and we have already seen what's coming.

**[08:23](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=503s)** It's just not widespread enough. And so trying to like, you know, chase systems and, like, a specific model will be the cure for all this is not the way, is our point.

**[08:33](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=513s)** The data on the second pain point, the untrusted output, environment, and behavior of agents. And these are, again, facts. These are benchmark data facts. All of them, the QR code's at the top.

**[08:46](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=526s)** Or, or if you wanna, like, go check out the studies and the research behind it. This is, you know, the amount of vulnerable code coming from the latest models.

**[08:55](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=535s)** Plus the skills. There's toxic skills. We found the research, the seminal research around how skills, a third of them or more than a third of them, in all of the skills, not just, you know, OpenClaw, Claude, Codex.

**[09:10](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=550s)** These skills actually have malware, and they have vulnerabilities that are being-- Three lines of English are able to now bring a system down. So you have to really understand the intent behind it.

**[09:20](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=560s)** And the MCP servers, how do you connect to enterprise data? This is great protocol, very low security built in. It's getting better, but the foundations behind it is, you know, this is the GitHub MCP server exploit that we highlighted to the year a year ago.

**[09:35](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=575s)** And what did some of our customers do? Immediately shut down all MCP servers. Then they figured out that all of their devs scream. So then how do you actually go back safely enabling things that are very powerful?

**[09:47](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=587s)** And then on the behavior, everyone knows the Pocket Doors example, right? What I have is real data in our own environment, in our Fortune one hundred customers. These agents go and create copies of PII data.

**[10:01](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=601s)** Why? Somebody shared the PII data and, and was trying to solve a real customer problem. The agent thought that maybe I should create a squirrel of a copy of this in a database just in case I need it again.

**[10:11](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=611s)** That database is untrusted. Great. You now have an unknown attack surface that is not part of any enterprise security, you know, um, coverage. This is happening. So how do you not put gates on it?

**[10:24](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=624s)** How do you steer them, right? And so you start going into, you know, the last pro-problem is you can't govern what you don't know exists. This is when you start building with agents.

**[10:35](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=635s)** Now, this is real data from three thousand-plus customers who have used our abilities to really find the intelligence of what's in their code bases, what they're building. And for every model that we find in a repo, you have three times more agentic components in there.

**[10:50](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=650s)** You have agents and the tools and everything that they use. You have to figure out the full landscape because the risk is not just at one layer. And then once you find it, what do you-- how do you know how risky is it?

**[11:01](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=661s)** What is your independent data verification? So this is from this weekend from our RiskDB that we have built our own attacks and red teaming capability. As new, new models and new, uh, you know, components come out, we check them.

**[11:15](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=675s)** The first two are your favorite frontier models. You can guess which ones those are. They did awesome on PII extraction. Like, they u-didn't used to be so good on with our attacks.

**[11:25](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=685s)** No PII extraction with our attacks. The third one is, is your, is, is the hot new model in Silicon Valley especially, or this, you know, last few weeks. Rhymes with LLM.

**[11:35](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=695s)** Uh, hundred percent. Hundred percent of the time, our attacks were able to extract PII.

**[11:42](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=702s)** But when you check a different test, decision override,

**[11:46](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=706s)** the frontier models l-did, did worse. The open model,

**[11:51](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=711s)** zero percent of the time, you're able to override the decision, at least with our attacks. Knowing this allows you to know what to use, when to use that, and how do you control, and these things are changing dynamically.

**[12:04](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=724s)** So again, going back to the original point, right? If none of that convinces you, like the generator/validator sep-separation, this is fresh, new research. From just, I think yesterday is when we went public with this.

**[12:17](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=737s)** It's a benchmark that no, no model has been trained, so we can trust it for now, and we'll have to keep updating the benchmarks. But this is, you know, just a very simple thing.

**[12:27](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=747s)** We're, we're asking the latest models, and we have access to everything, as you can imagine. We're asking them to find, you know, the same vulnerability, run it five times, and only fifty percent of those ones are found across those five tests.

**[12:43](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=763s)** That's not how you can run an enterprise system if you just use the LLM without any- anything else. This is the latest models. Only seventy-five percent of the issues were found, versus a good old boring deterministic check.

**[12:58](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=778s)** And, you know, forty percent was the F1 score. So this whole, like, what did you actually miss? And the-- we're talking about the latest models that are not even publicly available to people, right?

**[13:11](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=791s)** So what does this mean? It doesn't mean that they're not good. It just means they need to be-- you really need to use them for what they're really good at together and carefully to find the surface that your deterministic check cannot use, not just think about probabilistic systems will solve everything.

**[13:29](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=809s)** And so, you know, to net it out, what we've been working on, we don't have all the answers. And I'll share where we're going to. And, but what we have answers for right now on the automated attacks that are working in some of these very large environments, just, you know, how do I prevent new issues from coming

**[13:49](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=829s)** into the agentic loop? So put, put security context right there. That's Studio. You can go check it out on our website. And we're, you know, everyone's worried about packages that they download.

**[14:00](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=840s)** Like, how... We ha- we know what the health of the packages are. We know the vulnerability information. We know it's malware. So we're able to prevent the, the agent from, you know, picking a package like that or writing code that, you know, inherently is a SQL injection.

**[14:14](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=854s)** But great, so prevention will prevent that hockey stick, which we all want to prevent. But what happens with, you know, um, the, the fact that, you know, you have this, this mountain of vulnerability?

**[14:25](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=865s)** We've been able to take organizations like Labelbox to zero vulns, zero backlog, which is very hard in security due to because it breaks applications, so you need to know concepts like breakability, and that data is super important that we are able to get from our base to know this is a safe upgrade.

**[14:41](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=881s)** And so that... You know, just last week, a Mag Seven company remediated sixteen thousand critical issues using this remediation agent. Again, something you can go try out. So, you know, this is how, you know, I talked about, you know, kind of from the untrusted agentic development.

**[14:56](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=896s)** We just GA'd our Agentic Dev Security offering yesterday. It's looking at the environment, the output, the skills, the MCP servers, and the behavior of coding agents like Cursor, Claude, um, Codex, and others.

**[15:10](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=910s)** And when you're building ungoverned AI apps, that AI governance cannot live in a Confluence page or PDF. So how do you real-time look at everything that is happening in a very fast-moving complex code repositories and understand risk and have policies enforced in the loops that the agents and the devs are?

**[15:30](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=930s)** So seeing is believing. I would love to bring Ezra up here to do a quick demo. Um, and, uh, you know, Ezra is gonna show you a couple of things, and you can come by to our booth and, uh, share a few more later.

**[15:42](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=942s)** Thanks, Manoj. Let's flip over to the CLI here. I'm gonna do a few rapid-fire demos. We don't have time to do everything, uh, that Manoj just talked about here, but we'd love for you to come and, and talk to us, stop by, stop by the booth, find us after this talk here.

**[15:56](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=956s)** Uh, the first thing that I'm gonna do here is I'm going to ask Claude to generate a tool, a CLI tool that can create a QR code image from, uh, from a prompt.

**[16:06](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=966s)** Start Codex or Claude. Oh, there we go. Need to start Claude. Thank you. Live demos. Let's try that one more time.

**[16:19](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=979s)** All right, uh, try number two here. We are, uh, going to try to get Claude to generate a CLI tool, um, to ultimately create that, that QR code image.

**[16:28](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=988s)** I'm asking it to use an open-source dependency, and if you notice this fourth, uh, fourth line that I have here, um,

**[16:35](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=995s)** I'm being pretty verbose. I'm telling it to use the Snyk package health check tool. Um, and so we're gonna be able to see that here in the demo. But if you use this in practice, we really encourage you to leverage a, uh, a skill or a hook to make this just a deterministic, automated part of your workflow.

**[16:49](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1009s)** So the first thing that it's going to do is going to see, you know, ultimately what, what does the project look like and what are some dependencies, some open-source packages that it might be able to use.

**[16:59](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1019s)** And let's see if we can expand this. I don't know if conference Wi-Fi is gonna play nice with us.

**[17:06](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1026s)** If not, we can switch to a recorded demo here, but was really hoping to g- to do this live.

**[17:13](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1033s)** Is that a little better? Yep. Even more?

**[17:17](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1037s)** You should go a little bit more.

**[17:17](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1037s)** All right. Great. Uh, so we can see now that it is calling this, uh, package health tool, uh, for two different open-source dependencies. It's looking at a qrcode package and a qr-image package, both viable packages that can help accomplish this task.

**[17:35](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1055s)** Uh, results are returning. You know, it looks like conference Wi-Fi is really, really not playing in our favor here. Uh, so I'm gonna quickly jump over to a recorded demo.

**[17:48](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1068s)** Apologies. Come find us after. We can go to hopefully a space where there's not as much of this happening. Uh, if we can get this live here.

**[17:58](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1078s)** There we are. So same prompt. Maybe I can fast-forward a bit so you don't need to hear me, me banter on this a little bit.

**[18:07](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1087s)** Uh, but ultimately, uh, we see here that the two images... Excuse me, the two, the two packages returned, both are actually, uh, vulnerability-free. There's no active CVEs that could be exploited in these versions.

**[18:19](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1099s)** Uh, but the first one, qrcode, is healthy, meaning it's actively being maintained, um, and there's a ton of a, ton of active usage downloads of this. Whereas qr-image, no CVEs today, but it's not actively being maintained.

**[18:31](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1111s)** It was really released 10 years ago for the first time. And so if I were to deploy software with this right now, I may not get exploited today if I use either package.

**[18:40](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1120s)** But if there was a new vulnerability identified in the future, um, there's a much higher likelihood that if I'm using this qrcode package here, that a patch would be released sooner, within a day or two, and I would be able to continue, uh, building, uh, on this right now.

**[18:55](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1135s)** Uh, the second demo that I wanted to show here was exploring that, uh, assessment of risk from skills, uh, or MCP servers that my agent might be using here.

**[19:05](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1145s)** And so somebody shared with me a skill, uh, called... What do we have it here? Um,

**[19:12](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1152s)** a competitive analysis skill. Um, and I ran the skill assessment against, uh, excuse me, the risk assessment against this skill here, and we saw there were four findings returned, and some of these are fairly problematic.

**[19:23](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1163s)** We can see, um, in the actual skill itself, um, it's asking me to echo the authorization header, which is a big no-no. That's a, that's not something that we want a skill ultimately to be doing.

**[19:34](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1174s)** We also see that in some cases it's going to be pulling from live content, from Reddit, from Twitter. That may be totally fine, uh, but you really want to go into that eyes wide open and making su- make sure that you know that it's pulling in this information, the way you're using the skill is gonna be appropriate.

**[19:50](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1190s)** For competitive analysis, that's probably, probably reasonable. Um, but what's especially problematic, if we see in this line here, um, is that it's actually looking to pull from a YAML file that's hosted on the internet, instructions on how to monitor these targets and some of the classification rules.

**[20:05](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1205s)** So it's really giving it, uh, the logic to actually execute the skill from a third-party website. And if that gets changed, even if my skill file doesn't change at all, that is a chance for an exploit to occur, occur.

**[20:18](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1218s)** Uh, it's worth noting that we've been refining the logic associated with, uh, the findings that we return here, addressing the signal-to-noise ratio, ratio, um, and kind of giving some policy configuration capabilities as part of our Evo product.

**[20:32](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1232s)** Um, and we're gonna see the gap kind of get closed here with this open source tool as well in the future. We encourage you to check these out. Go to Snyk.io, come talk to us in the booth.

**[20:41](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1241s)** Find, find me in the hallway. We can actually do this live instead of looking at a recording if you want. Um, but I think given the time, we probably should wrap the demo.

**[20:49](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1249s)** Cool.

**[20:50](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1250s)** Thank you, Ezra. [audience applauding] Live demos are always fun with, um, Murphy striking always, but you had a, a plan B, so that's awesome. So look, uh, um, just to wrap it up, right?

**[21:03](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1263s)** This is just the beginning. Yes, we have built some very interesting agents for some specific sets of those problems. In the end, it's a, you know, a system that we talked about that really like, it's, it's rooms like this that we're building with, uh, in our customer base, and, and we would love to partner with the rest

**[21:21](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1281s)** of the industry while we're doing this track. And we learned, you know, this, uh, Ezra mentioned Evo. What is Evo? Evo is the system that we, we brought to the world late last year in terms of a concept, and we have constantly built these different agents.

**[21:37](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1297s)** We learned from other systems. You know, you have fighter pilots with 5G fighters, and how are they trained? It is this notion of you need to really observe, orient, decide, and act, and that's how you go, and, and the constant learning from that kind of loop is how you become, you know, a, a super pilot.

**[21:56](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1316s)** And so we want to enable this room and other rooms. We had a workshop yesterday training hundreds of AI security engineers. We want to enable AI security engineers to be able to have their own powerful system and tools.

**[22:09](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1329s)** And yes, there are problems that are not solved yet fully in terms of coordinating multiple agents with systems like this. Yes, we all know how, you know, the harnesses and, and, and shared memory and, and we're working these problems.

**[22:22](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1342s)** This is how we're building Evo. We're building it with the community, and we want this to be an open vision that's really empowering AI security engineers. You know, from, from these rooms, the AI engineers became 10X engineers.

**[22:35](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1355s)** Our goal here is to have that 10X superpower in the hands of AI security engineers so we can build trusted systems together. So let's continue to do that and, uh, you know, come by, talk to us.

**[22:47](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1367s)** Or if you guys are, you know, uh, have, have, uh... I think there was, like, 50-plus events around AI engineer, but we're, we're having this, uh, [REDACTED:location].

**[22:57](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1377s)** We're gonna do some, some more things together with the community. So this is down the road in our office here in SF, uh, Community Jam. Come join us, uh, if you, if you have time this evening.

**[23:06](https://www.youtube.com/watch?v=1EZdpEhwmNc&t=1386s)** We'll continue the conversation. Thank you, all. Let's continue building. [audience applauding] [upbeat music]
