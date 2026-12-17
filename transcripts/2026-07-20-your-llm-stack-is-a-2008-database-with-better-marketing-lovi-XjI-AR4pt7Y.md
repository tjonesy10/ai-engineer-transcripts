---
title: "Your LLM Stack Is a 2008 Database With Better Marketing — Lovina Dmello, NVIDIA"
video_id: "XjI-AR4pt7Y"
url: "https://www.youtube.com/watch?v=XjI-AR4pt7Y"
upload_date: "2026-07-20"
date_precision: "exact"
duration: "20:36"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2811
---

# Your LLM Stack Is a 2008 Database With Better Marketing — Lovina Dmello, NVIDIA

[Watch on YouTube](https://www.youtube.com/watch?v=XjI-AR4pt7Y) · uploaded 2026-07-20 · 20:36 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/XjI-AR4pt7Y-your-llm-stack-is-2008-database-better))

## Transcript

**[00:00](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=0s)** [on-hold music] Hi, everyone. So my name is Lovina Dmello, and I'm a senior software developer at NVIDIA, and I work on the deep learning infrastructure team.

**[00:23](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=23s)** So the title here is a bit of provocation. What I really mean, and what I want you to leave with is, uh, for the next fifteen minutes, I am going to make one uncomfortable argument, which is almost everything that is breaking in the production ML security isn't some exotic AI attack.

**[00:45](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=45s)** It's the same boring infrastructure mistakes that we supposedly fixed years ago. So now, once, uh, you look across the research from the whole field, the pattern is very easy, like, it's very difficult to unsee.

**[01:02](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=62s)** Let me start with a story. So in two-- in twenty-twenty-three, security researchers went looking at Ray clusters, and Ray is one of the most popular framework for distributed ML.

**[01:17](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=77s)** So what they found out over there was there were thousands of clusters that were sitting open on the Internet. What that means is the dashboards were open, and there were job APIs that were open.

**[01:34](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=94s)** And why that happened? Because authentication was off by default, and somebody just forgot to turn it on while putting the ML in the, uh, in production.

**[01:53](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=113s)** So I'm a little bit short, you know. [laughing] [laughing]

**[01:57](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=117s)** So I need this. [laughing] Thank you. Okay. So, uh, the exposure at that time was a lot, like, it was over a billion dollars. So now let's sit with this part.

**[02:10](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=130s)** This was not a zero-day attack, and it was not a clever new attack, uh, on a neural network. So what happened was somebody just forgot to turn the default setting on while putting them into the production environment.

**[02:26](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=146s)** So it just depends upon what the configurations are on different deployment environments in the infrastructure. And when we look at the breaches that actually make the news, what we see, this is the rule, it's not an exception, but it's almost never the fancy adversarial attack.

**[02:45](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=165s)** What is happening is it's maybe like s-somebody exposed an API key. What happened is maybe some account was just overprivileged. Maybe some mo-model weight was, uh, in a public bucket, and the whole breach, it's-- it was just like somebody forgot to flip.

**[03:07](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=187s)** So how did we get here? Let's rewind a little bit. So what used to happen is a classic two thousand and eight application was deterministic. So we could reason what the code w-would exactly do.

**[03:20](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=200s)** You know, it had a fixed perimeter, and it served one tenant. Security researchers or security team had a clear mental model. They knew, like, what they need to secure, and, like, great tools were built around that time.

**[03:38](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=218s)** So later, what happened is we put these machine learning models into production, and we quietly broke all of the three assumptions because behaviors became probabilistic. Correct is a distribution now.

**[03:52](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=232s)** It is not one branch, like we say yes or no. And then we are protecting the weights, which the weights are itself are copyable, and the leaks are straight through the API that we are trying to serve.

**[04:08](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=248s)** And to make it more affordable, we pack everything onto a shared multi-tenant GPU where other security risks come into picture. And now the LLM stack itself blows up wide open, and prompts become control flow, and answers come from retrieval corpora, and agents are going to take the actions for us.

**[04:32](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=272s)** So here is the thing: we changed everything about the stack when we moved to machine learning, but we forgot to change the security assumptions. So we are running a two thousand and eight playbook on a twenty-twenty-six system.

**[04:47](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=287s)** That's all-- what the whole talk is about. So a few things, uh, five things stand out across all of this, and I have tried to boil them down into three core ideas.

**[04:57](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=297s)** Uh, and here they are. So first one is misconfigurations. So a lot of the times misconfigurations happen. It is not the missing features that are number one failure reason.

**[05:10](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=310s)** Second is the defenses that we are actually reading, they might not actually survive into production. And third one is we have to secure ML like infrastructure, and it's not like securing just a model, you know?

**[05:25](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=325s)** And if we for-- if you forget everything about this talk, I want you to remember these three points over here. Uh, and I'll share a few couple of things at the end.

**[05:35](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=335s)** Uh, okay. So over here is a map I want you to carry with you. It's four pillars about the defenses in depth. So at the bottom, we can see the-- at the bottom in the black, we can see the infrastructure security.

**[05:52](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=352s)** Over here comes into picture the containers, the networks, the GPU virtualization, and encryption. On top-- So this infrastructure security is the foundation. And on top of it sits the access control, like who is allowed to do what, and then is the runtime security, which is checking, uh, and watching the

**[06:17](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=377s)** traffic while the system is live. So they feed each other and wrapping all of it, uh, to day-to-day practice, like, um, how the team works plus compliance, incident response, and honestly, the culture.

**[06:33](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=393s)** So one thing to remember over here is if, uh, infrastructure is the foundation and failures down there can cascade up. So if we have a perfect access control policy, it's just a decoration if the cluster underneath is wide open.

**[06:51](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=411s)** So yeah. So those are the four levels. And this is a quick map of what we are defending against. So there are six categories. The two are about the model itself, so where we have the adversarial inputs and we have the model extraction.

**[07:10](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=430s)** Over here, the primary defenses should be, uh, about how do we do the input validation, how we do the adversarial detection, how we do the rate limiting, API auth, and query analysis.

**[07:23](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=443s)** The next two are about the data and integrity. Over there comes the poisoning and supply chain and privacy breaches. So we should make sure that, um, over there we make sure to secure the CI/CD model signing and provenance, access control encryption, all of those comes into that picture.

**[07:43](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=463s)** And the last two are classic infrastructure, where, uh, we take care of, um, basically container isolation, network segmentation, uh, RBAC, and behavior analysis. So if we notice one thing over here, uh, the green ones, infrastructure compromise and insiders, those are exactly where the real breaches keep

**[08:08](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=488s)** landing, and they are the cheapest to get wrong by accident, which brings me to the core idea number one, which is mis- misconfiguration, not missing feature. So those-- That is one of the number one failure mode.

**[08:22](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=502s)** Um, okay. So let me walk you through one of the research. What happens is, researchers audited fifty real production setups running machine learning. In seventy-eight percent of them, what the researchers found out was at least one critical security mistake and w- And here's why that

**[08:47](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=527s)** mattered beyond engineering. So that was a misconfiguration and the difference between a normal Tuesday and something having a headline about our company in the news is this kind of incident where there could be like a critical misconfiguration mistake and,

**[09:07](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=547s)** and the same three problems kept showing up in this research study. First was access controls were left wide open. So what happens when an access controls are left wide open?

**[09:19](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=559s)** Almost any account can do almost anything. So that is one of the problem. Second is nothing sep-- nothing was separated. For example, different parts of the system. So once an attacker would get access to one part of the system, he could do anything in the whole system.

**[09:39](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=579s)** So there is the thing like separating different parts of the system. And the third one were the passwords and trained models. So themselves, they were sitting into a storage that anybody could reach.

**[09:54](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=594s)** So why does this keep happening? So because these productio-- uh, protections are built by security experts for security experts, and then they get handed to the ML teams, and, uh, the responsibility of ML team is, um, basically making the model accurate, not configuring the infrastructure.

**[10:14](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=614s)** So the protection is right there in the platform. It just sometimes get switched off by some configurations.

**[10:26](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=626s)** Okay, so now moving to the core idea two, which is defenses you read about don't survive into the production. So here is, here is the thing. Every control costs us something, and in ML, that something is latency and throughput.

**[10:45](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=645s)** The two things that LS-- SLA is made up of, let's watch the colors. So the green tier over here, the basics like logins, input checking, costs, tho- those cost under about eight percent, and that should always be there.

**[11:03](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=663s)** No debate over there. The second one is the orange tier. So this is like the heavier isolation that walls around that, uh, that walls workloads off from each other. So here it runs ten to twenty percent.

**[11:19](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=679s)** So we can use it selectively. Like for sensitive and untrusted workloads, what we can do is we can decide if we want it or not. And the purple ones is catching malicious input in real-time.

**[11:32](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=692s)** So this is the most expensive one. Over here it can cost like, I don't know, fifteen to thirty percent, and it's one of the thing that researchers love the most.

**[11:42](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=702s)** But because we cannot slow every request down, so it's a non-starter. But what really matters is how much it costs depends almost entirely on how well we build it.

**[11:56](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=716s)** So the same security check, check, it can be done sloppily, and it can double our response time. But if it is done w- well, like considering all of these things, then it's fair, like the balance is fair.

**[12:11](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=731s)** So the guidance team actually need isn't should I do this? It's like, how do I do it without slowing everything down? And then we can run the cheap controls everywhere, and we can save the expensive ones for the heavier risk systems.

**[12:32](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=752s)** So here is the next slide. The ecosystem isn't production-ready yet. So what I meant is, um...

**[12:40](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=760s)** So there is the first gap that we will see. The security tooling for ML is years behind the rest of the software. So regular software teams, they solved a lot of this decades ago with automated security, scanning, proper passport-- uh, password management, and then we haven't cry, uh, carried it all over to ML yet.

**[13:04](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=784s)** Even today, there's a good share of early warning systems for ML-specific threats. So the second gap is in the expertise silos. So security team don't speak ML, ML teams don't speak security, and the operation teams don't know how the model behaves.

**[13:22](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=802s)** So there is a gap over here, and the problem lives in the gaps. So between those gaps where nobody has the full picture, so there's a little bit of, uh, mismatch over here.

**[13:33](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=813s)** And underneath both is a gap between the research and reality. So recha-- research is busy defending against tiny, invisible tweaks, but, uh, to an image that f- while the real world, we are fighting against the stolen password, and then people are misusing access that they already have, and it studies one model on

**[13:58](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=838s)** its own while we are running dozens of them, uh, on shared system. So what it lacks are one team can actually deploy everything. So there is this core idea number three, it's the constructive one.

**[14:13](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=853s)** So if the problem is infrastructure, we have to secure it like infrastructure, not like a model. And two practical tools for that are a maturity model to know where we stand and a short list of how to fix it first.

**[14:31](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=871s)** So here is, uh, the next slide. What we have to do is how to figure out where we actually stand. It's a maturity model that will help us map onto the NIST AI Risk Management Framework.

**[14:45](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=885s)** So there will be four levels, each tied to an overhead budget and the context. So on the level one, we can see that under five percent overhead is the bare basics.

**[14:58](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=898s)** Fine for test environment, not for production. So the level two, five to ten percent is a real baseline, like proper logins, encryptions, separating our networks, basic monitoring. This is the minimum bar for production.

**[15:12](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=912s)** And the level three adds more advanced controls that regulated industries like healthcare and finance needs. So on this part, most of the teams, uh, teams believe that they are at level three, but, uh, they are actually either at level one or two, like, it really depends how we have set up everything.

**[15:38](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=938s)** So on in this slide, I want to discuss about the three misconfiguration behind most of the risk. So the default setup often gives every account a full admin rights, so that is what have been observed in most of the research studies, with credentials that never expire.

**[15:56](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=956s)** So there are-- there have been credentials that do not have any expiry, and that can leak the key on its own. And, like, each account, like, should do only what it needs to do, and then the credentials to ex-- should expire very quickly.

**[16:17](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=977s)** Now, nothing stops one part of the system from reaching another part of the system. So if that can be tackled in a way, uh, then that can be solved.

**[16:27](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=987s)** Like attacker gets in one part of the system, and then they get it, can do everything. So that's, uh, like a flat network kind of issue. Then the fix.

**[16:38](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=998s)** So what we can do to fix this is we can wall the parts f-from each other, and we can require a verified identity between services, not just network access.

**[16:50](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1010s)** So there is an-another issue called the exposed secrets and models. So over there, passwords could be hardcoded in the code, model files sitting in the open storage. So the fix could be, like, a proper secret manager encryption and automatic scanning before sh- before all of this ships.

**[17:10](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1030s)** So this is nothing but like a basic hygiene, and this kind of hygiene can prevent breaches that actually make the news.

**[17:21](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1041s)** So, uh, here's the practical stuff. So now a couple of personal takes on where this is heading because the ground is moving very faster under us. So this is the part, uh, that least settled, and four things are on my mind right now.

**[17:37](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1057s)** So one is prompt injection. So the model can't reliably tell the difference between our instructions and someone else's input. So a cleverly worded message can quickly hijack the whole system.

**[17:54](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1074s)** So RAG poisoning, if our model pulls answers from a document store, and if the document store is poisoned by somebody or somehow, then what happens is it can poison, like, everything, and nobody has to retrain anything, right?

**[18:11](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1091s)** So GPUs, so next is the GPU side channel. So where we can pack multiple customers on one GPU in order to save money. That time, information can leak from one customer to the other.

**[18:25](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1105s)** And another area is the supply chain. So what happens over there is we download models and add-ons from public sources without really checking where they come from. So that's another issue.

**[18:39](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1119s)** And the honest caveat over here is, uh, all of this moves very fast. Every week, something or the else comes up. So we treat it as a direction, not a gospel.

**[18:51](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1131s)** And the defenses are immature right now because, uh, the threats keep evolving.

**[18:59](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1139s)** Okay, so three t-- uh, so let's bring it together. If you forget everything I said today, here are the three takeaways. So one is securing ML is an infrastructural problem, not a model problem.

**[19:13](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1153s)** So we have to spend our budget where the breaches actually are happening. Second, the field has enough defenses. It just need deployable ones. The frontier isn't a new attack defense pair.

**[19:29](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1169s)** It's making the existing controls run with proper production overhead. And that's the engineering problem, which is a good news for a room full of engineers. And the third one is we have to fix the misconfigurations, like overprivileged accesses, flat networks, and exposed secrets.

**[19:48](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1188s)** So then climb the maturity model on purpose. Uh, and to close the loop, uh, on the title, your LLM stack really is a two thousand eight database with better marketing.

**[20:00](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1200s)** So secure it like a database, lock down accesses, segment the network, and protect the data at rest. So we already know how to do that. We just have to do it actually in a better way.

**[20:14](https://www.youtube.com/watch?v=XjI-AR4pt7Y&t=1214s)** That's all. So thank you. [audience applauding] [outro jingle]
