---
title: "GPU-less, Trust-less, Limit-less: Reimagining the Confidential AI Cloud - Mike Bursell"
video_id: "A0PxE39xaMc"
url: "https://www.youtube.com/watch?v=A0PxE39xaMc"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "43:41"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 5639
---

# GPU-less, Trust-less, Limit-less: Reimagining the Confidential AI Cloud - Mike Bursell

[Watch on YouTube](https://www.youtube.com/watch?v=A0PxE39xaMc) · uploaded 2025-06-03 · 43:41 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/A0PxE39xaMc-gpu-less-trust-less-limit-less-reimagining))

## Transcript

**[00:00](https://www.youtube.com/watch?v=A0PxE39xaMc&t=0s)** [upbeat music] AI is transforming everything: healthcare, finance, automation, digital marketing.

**[00:15](https://www.youtube.com/watch?v=A0PxE39xaMc&t=15s)** But one thing holds it back, and that's trust. How do you run models on sensitive data without handing it over? How do you deploy proprietary models without losing control?

**[00:27](https://www.youtube.com/watch?v=A0PxE39xaMc&t=27s)** And how do you collaborate, especially in non-deterministic environments, without relying simply on blind trust? Well, that's what confidential AI solves, and that's what Super Protocol makes real. GPU-less, trustless, limit-less.

**[00:47](https://www.youtube.com/watch?v=A0PxE39xaMc&t=47s)** And this session is about what those words actually mean and how developers can apply them to run, scale, and monetize AI workloads securely. So whether you're building with sensitive data, proprietary models, or untrusted partners, you'll see how confidential AI opens up new possibilities.

**[01:07](https://www.youtube.com/watch?v=A0PxE39xaMc&t=67s)** So we'll start by breaking down the core of technology behind confidential AI and then walk through a number of real demos to see how it works in practice. Let's start with the foundation, confidential computing.

**[01:21](https://www.youtube.com/watch?v=A0PxE39xaMc&t=81s)** This solves one of the most overlooked problems in AI today, which is that your data and your model are most vulnerable, not when they're stored or in transit, but while they're being processed, whether that's during training, fine-tuning, or inference.

**[01:36](https://www.youtube.com/watch?v=A0PxE39xaMc&t=96s)** And that's where trusted execution environments, or TEEs, come in. At the hardware level, a TEE is, it's a sec- secure and isolated part of the processor like Intel TDX or AMD SEV-SNP or NVIDIA GPU TEEs.

**[01:53](https://www.youtube.com/watch?v=A0PxE39xaMc&t=113s)** It creates what's called a confidential environment where code and data are protected even during execution. The chip itself provides the isolation using instructions built into it during manufacture.

**[02:08](https://www.youtube.com/watch?v=A0PxE39xaMc&t=128s)** So once a workload enters this environment, it's protected in memory, invisible to the host OS, hypervisor, or in fact, even anyone with system access, even the owner of the hardware.

**[02:21](https://www.youtube.com/watch?v=A0PxE39xaMc&t=141s)** And it's not just about isolation. A TEE also generates a cryptographic attestation. That's a signed proof that the workload ran inside verified hardware using unmodified code.

**[02:38](https://www.youtube.com/watch?v=A0PxE39xaMc&t=158s)** So this is important for two reasons. Not only do you need strong assurances that the workload is truly protected by the hardware, but attestation also allows us to make statements about the work- what the workload actually is.

**[02:53](https://www.youtube.com/watch?v=A0PxE39xaMc&t=173s)** So attestation lets you know not only what's in the TEE, but also that it's a real TEE in a properly manufactured TEE-capable chip. Because if you can't be sure of those two facts, then you can't be sure of anything about the workload or what it's processing.

**[03:12](https://www.youtube.com/watch?v=A0PxE39xaMc&t=192s)** So in short, a TEE lets you run sensitive computations securely and prove that they ran as intended, and that changes everything. It means we can now run AI models, even on sensitive data, without exposing the model or the data.

**[03:33](https://www.youtube.com/watch?v=A0PxE39xaMc&t=213s)** That's the foundation of what we call confidential AI.

**[03:39](https://www.youtube.com/watch?v=A0PxE39xaMc&t=219s)** So let's look at where and why you might care about this. In particular, what about some real-world problems that developers face, and why is this shift to confidential AI critical?

**[03:50](https://www.youtube.com/watch?v=A0PxE39xaMc&t=230s)** We'll start off with healthcare. If you've ever tried to build or fine-tune a medical AI pr- model, you know the hardest part isn't the model, it's the data, and not processing it, just getting it, or permission to use it in the first place.

**[04:06](https://www.youtube.com/watch?v=A0PxE39xaMc&t=246s)** Hospitals and labs just don't share raw data sets, even if your model could improve patient outcomes.

**[04:14](https://www.youtube.com/watch?v=A0PxE39xaMc&t=254s)** In research, access to clinical data is tightly controlled, expensive to generate, and often siloed. And you can't just bring your model to the data, not under current regulations or security policies.

**[04:27](https://www.youtube.com/watch?v=A0PxE39xaMc&t=267s)** And this all means that trying to train medical AI models on real data can take months of negotiation to get access to even small data sets, and working across data sets from multiple providers can be well-nigh impossible.

**[04:42](https://www.youtube.com/watch?v=A0PxE39xaMc&t=282s)** This is what confidential AI can help solve.

**[04:47](https://www.youtube.com/watch?v=A0PxE39xaMc&t=287s)** Another topic, personal AI agents. Those are the ones that manage your inbox, calendar, or documents, and they're already being built, but mass adoption is still out of reach. Why?

**[05:01](https://www.youtube.com/watch?v=A0PxE39xaMc&t=301s)** Well, one of the main reasons is because these agents need deep access to private, sensitive data to be truly useful, and that triggers concerns across the board. Users don't want to expose their personal data.

**[05:16](https://www.youtube.com/watch?v=A0PxE39xaMc&t=316s)** How can I be sure it's not being shared? Developers don't want to store it. How can they protect it from being stolen or misused? And enterprise and regulators won't green-light this use without strong guarantees.

**[05:31](https://www.youtube.com/watch?v=A0PxE39xaMc&t=331s)** How can we all be sure that we won't be sued? So confidentiality isn't a nice-to-have. It's a, the missing piece that's actually holding back real-world adoption of these technologies.

**[05:46](https://www.youtube.com/watch?v=A0PxE39xaMc&t=346s)** Our next example is digital marketing. In digital marketing and customer analytics, everyone wants to fine-tune models on real user behavior, tracking how users interact with various websites, content, and online services.

**[06:00](https://www.youtube.com/watch?v=A0PxE39xaMc&t=360s)** But between privacy laws, internal security rules, and, well, basic, basic ethics, working with that data often risks upsetting regulators, uh, and auditors, or is downright blocked. It's a massive gap between what's technically possible and what's actually allowed.

**[06:19](https://www.youtube.com/watch?v=A0PxE39xaMc&t=379s)** And what about AI model monetization? Let's say that despite the various complications and regulations that need to be navigated, you've built a domain-specific model for legal, medical, or financial use.

**[06:33](https://www.youtube.com/watch?v=A0PxE39xaMc&t=393s)** Of course, you want others to use it, and you wanna get paid for it. But you're not willing to give away your model or its weights for free, which you risk if you allow people to run it themselves without protection.

**[06:47](https://www.youtube.com/watch?v=A0PxE39xaMc&t=407s)** At the same time, customers aren't willing to expose their sensitive data, not for testing, not for production, so they won't trust you to run your model with their data.

**[06:57](https://www.youtube.com/watch?v=A0PxE39xaMc&t=417s)** In other words, both sides want the benefits without giving up control. And the good news is, with confidential AI, neither party has to relinquish that control.

**[07:10](https://www.youtube.com/watch?v=A0PxE39xaMc&t=430s)** Let's talk about model training and proof because there's another typically overlooked problem, and that is provenance. The key question's simple. Even if you have managed to train or fine-tune your model on sensitive data, how do you prove its provenance, allowing users to track back to the initial data sets?

**[07:32](https://www.youtube.com/watch?v=A0PxE39xaMc&t=452s)** In other words, how can you guarantee that a model was really trained where and how you say it was? With attested execution, this becomes possible. The provenance of the data can be assured with proof that the answers or outputs that you get at the inference stage relate back to the initial data sets and only the original

**[07:54](https://www.youtube.com/watch?v=A0PxE39xaMc&t=474s)** data sets. So in all of the cases we've just discussed, traditional cloud setups fall short. They're built on trust and legal contracts, not on provable guarantees. And these limitations are exactly why we built Super Protocol to make confidential AI not just possible, but usable.

**[08:16](https://www.youtube.com/watch?v=A0PxE39xaMc&t=496s)** What we're gonna do next is walk through how it works and what it unlocks.

**[08:22](https://www.youtube.com/watch?v=A0PxE39xaMc&t=502s)** It's time to talk about Super Protocol. What is Super Protocol? Well, Super Protocol is a confidential AI cloud and marketplace built for secure collaboration and monetization of AI models, data, and compute.

**[08:38](https://www.youtube.com/watch?v=A0PxE39xaMc&t=518s)** What are some of the pieces? Well, we have, first of all, we have a TEE-agnostic infrastructure. What does that mean? Super already runs on Intel, NVIDIA, and AMD TEEs, and as major chip makers continue to include TEEs as a core part of their strategy, we'll support those platforms too.

**[08:58](https://www.youtube.com/watch?v=A0PxE39xaMc&t=538s)** It means edge-ready architecture. We've validated Arm confidential computing via Armv9, uh, emulation, confirming full compatibility with our architecture. So as Armv9-based chips roll out broadly across Android devices, now 70% of the smartphone market, we aim to deliver end-to-end confidential AI from personal edge devices

**[09:23](https://www.youtube.com/watch?v=A0PxE39xaMc&t=563s)** straight to the cloud. And we're built on swarm computing principles, which means that we scale across distributed GPU nodes with no single point of failure and automatic workload redistribution in case of server downtime.

**[09:40](https://www.youtube.com/watch?v=A0PxE39xaMc&t=580s)** And we're fully decentralized with no human intervention, entirely orchestrated by smart contracts on BNB Chain.

**[09:49](https://www.youtube.com/watch?v=A0PxE39xaMc&t=589s)** And there's no barrier to entry, zero barrier entry because you don't need TEE expertise to run or attest the workloads.

**[10:01](https://www.youtube.com/watch?v=A0PxE39xaMc&t=601s)** And maybe best of all, all parts of Super Protocol will be open source because it's a protocol, not a service. Think about the HTTPS protocol. It keeps your data safe when you send that data online, and Super Protocol does the same, but for AI.

**[10:19](https://www.youtube.com/watch?v=A0PxE39xaMc&t=619s)** It protects your data while AI is working on it. It sets a new standard for keeping data safe during AI computing.

**[10:29](https://www.youtube.com/watch?v=A0PxE39xaMc&t=629s)** What do we mean by GPU-less? Well, this isn't about removing GPUs. It's about removing dependency because with Super Protocol, you can run accelerated AI workloads across independent GPU nodes without being locked into any cloud vendor or centralized provider.

**[10:47](https://www.youtube.com/watch?v=A0PxE39xaMc&t=647s)** You don't need to buy GPUs, nor do you need to rent them for longer than you're using them. Whether you're training on your own server or accessing GPUs through the marketplace, you keep control.

**[11:00](https://www.youtube.com/watch?v=A0PxE39xaMc&t=660s)** And thanks to the nature of TEEs and Super Protocol's open-source architecture, no unauthorized access is technically possible, not by the hardware provider, not by Super Protocol, not by any third party.

**[11:14](https://www.youtube.com/watch?v=A0PxE39xaMc&t=674s)** That's what makes confidential computing the foundation of trustless AI.

**[11:21](https://www.youtube.com/watch?v=A0PxE39xaMc&t=681s)** And then there's limitless. Limitless is about removing the blockers, the legal, the technical, and the organizational barriers. With confidential AI, you're not limited by policy, regulation, or infrastructure constraints

**[11:36](https://www.youtube.com/watch?v=A0PxE39xaMc&t=696s)** because traditional cloud platforms impose limits on data, on geography, and on control. You can't access GPU instances without approval. You can't access sensitive data sets, collaborate across borders, or monetize your mode- your model without handing it over.

**[11:56](https://www.youtube.com/watch?v=A0PxE39xaMc&t=716s)** And traditional clouds are especially unfit for agentic non-deterministic AI where autonomous agents interact, make decisions, and evolve in real time. Most cloud environments just weren't built for that kind of dynamic multi-party logic.

**[12:14](https://www.youtube.com/watch?v=A0PxE39xaMc&t=734s)** Super Protocol removes those limits. You can train, deploy, and monetize AI across organizations and jurisdictions with full confidentiality and ownership. Agents can compute, communicate, and adapt without predefined scripts or centralized control.

**[12:33](https://www.youtube.com/watch?v=A0PxE39xaMc&t=753s)** Confidential, permissionless, limitless. Now let's look at two great end customer case studies from digital marketing and the healthcare industries.

**[12:45](https://www.youtube.com/watch?v=A0PxE39xaMc&t=765s)** Digital marketing first. Imagine Mars, your favorite confectionery company, running hundreds of ad campaigns all over the world. The digital global ad market is massive, worth around $600 billion a year, but every weak ad wastes budget.

**[13:05](https://www.youtube.com/watch?v=A0PxE39xaMc&t=785s)** Realeyes is a company that uses AI to measure how people react to ads by analyzing tiny facial expressions. They help brands like Coca-Cola and Mars choose ads that really truly connect with people.

**[13:20](https://www.youtube.com/watch?v=A0PxE39xaMc&t=800s)** But to make their AI even more accurate, Realeyes needed much more biometric video from external partners, and that's where the problem started. Privacy laws like GDPR and CCPA, along with concerns about data ownership, made providers reluctant to share sensitive footage.

**[13:42](https://www.youtube.com/watch?v=A0PxE39xaMc&t=822s)** So for its Mars project, Realeyes used Super Protocol's confidential AI cloud. AI training ran inside secure environments, in other words, TEEs, using powerful chips like NVIDIA's H100s and H200s and Intel Xeons.

**[14:00](https://www.youtube.com/watch?v=A0PxE39xaMc&t=840s)** Every step was automated by smart contracts and verified by both the hardware and Super Protocol's open source certification, which meant that throughout the process, the data and the models stayed completely secure, proven to be inaccessible even to the cloud provider, to Super Protocol, or to Realeyes themselves.

**[14:22](https://www.youtube.com/watch?v=A0PxE39xaMc&t=862s)** Verifiable confidentiality changed everything because once providers knew their data was truly protected, they shared four times more sensitive footage, growing the training set by 319%.

**[14:38](https://www.youtube.com/watch?v=A0PxE39xaMc&t=878s)** With that boost, accuracy jumped to 75% on par with human-level performance, and to Mars, it paid off, a 3% to 5% sales increase across 30 brands in 19 markets.

**[14:54](https://www.youtube.com/watch?v=A0PxE39xaMc&t=894s)** The takeaway, when data privacy is provable, locked data gets unlocked, powering better models, smarter AI, and real business impact. That's the Super Protocol advantage, transforming privacy into performance and confidence into revenue, not just for digital marketing, but for every data-driven industry.

**[15:17](https://www.youtube.com/watch?v=A0PxE39xaMc&t=917s)** Now it's time to talk about healthcare. In fact, let's talk about BEL, the Brain Electrophysiology Laboratory. They were racing to submit a new epilepsy diagnostic device to the FDA.

**[15:29](https://www.youtube.com/watch?v=A0PxE39xaMc&t=929s)** BEL creates advanced medical devices and AI tools to help diagnose epilepsy and sleep disorders. But to get FDA approval, they needed to submit perfect documentation. That usually takes two to four weeks of manual audits, multiple NDAs, and carries the risks of exposing trade secrets.

**[15:50](https://www.youtube.com/watch?v=A0PxE39xaMc&t=950s)** Even one small mistake could cause a 120-day delay in review, slowing down patient access and return on investment. They wanted to speed things up using Titonic's AI-powered audit tool, but they had one concern, one big concern.

**[16:09](https://www.youtube.com/watch?v=A0PxE39xaMc&t=969s)** How to keep BEL's data and Titonic's model safe from exposure in traditional cloud environments. The answer, Titonic used Super Protocol's confidential AI cloud. The audit ran inside secure hardware environments in TEEs using NVIDIA H100 and H200 GPUs and Intel TDX CPUs.

**[16:32](https://www.youtube.com/watch?v=A0PxE39xaMc&t=992s)** Every step was automated, orchestrated by smart contracts, and backed by cryptographic proof. All files and models stayed encrypted, only readable inside the secure environment and completely hidden from Super Protocol, BEL, Titonic, or anyone else.

**[16:51](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1011s)** The results were huge. Audit time dropped from weeks to just one to two hours. There was zero risk of leaks. Both BEL's and Titonic's IP stayed fully protected, and there were no re-review delays, cutting out those 120-day setbacks.

**[17:10](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1030s)** The bottom line, Super Protocol helped BEL move faster, stay secure, and deliver life-saving tools to patients much sooner. It proves that when confidentiality is guaranteed, even the most sensitive and high-stakes processes like FDA clearance audits can be transformed.

**[17:29](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1049s)** That's the Super Protocol advantage. You want to see a demo, don't you? Let's focus on the practical part of today's session so that you can see and feel how this works in action.

**[17:40](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1060s)** Remember, Super is a confidential AI cloud and marketplace built for secure collaboration and monetization of AI models, data, and compute.

**[17:49](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1069s)** Our first demo is of the Super AI Marketplace. We'll start with an overview of its interface and core value prop, and then walk through a step-by-step demo of deploying an AI model in just a few clicks entirely within a fully confidential environment.

**[18:07](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1087s)** Let's begin the marketplace demo with a short overview of the highlights. The Super AI Marketplace is built on a confidential and decentralized architecture. There are no centralized components or data centers.

**[18:19](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1099s)** A blockchain-based ecosystem is used to manage the relationships and financial settlements between the participants. Providers of AI models and data sets, providers of confidential computing hardware, and the clients.

**[18:31](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1111s)** Confidential computing ensures that the models remain private and authors retain full control and ownership. Models may be leased, but not downloaded. Nobody has access to the trusted execution environment, TEE, during processing, which means that the models and the user data are off-limits even to the clients.

**[18:51](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1131s)** The models are deployed in the TEE and are accessible via a link or API. One of the goals of Marketplace is to enable monetization for authors of closed source models.

**[19:02](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1142s)** A variety of scenarios are offered: per hour, fixed, and revenue sharing.

**[19:09](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1149s)** Now, let's do a speed run through the Marketplace UI and deploy one of the models.

**[19:15](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1155s)** The Marketplace supports two login methods, Web3 and Web2. Let's log in through Google.

**[19:26](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1166s)** This is the main marketplace of the models available for deployment in a variety of categories or tasks. You can also deploy or publish your own model. The published models will remain confidential and not be available for download.

**[19:41](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1181s)** In this demo, we will deploy one of the published DeepSeek models.

**[19:47](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1187s)** As you can see, there are many variants.

**[19:53](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1193s)** Let's take this one. You can see the description here,

**[19:59](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1199s)** and also a variety of quantizations, requirements, and pricing scenarios.

**[20:07](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1207s)** Let's deploy on the H100 GPU. The order is assembled automatically, but you can also modify it manually to adjust the compute configuration.

**[20:17](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1217s)** Let's deploy now. The order is now being created on blockchain.

**[20:26](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1226s)** The order is now being prepared for deployment. The engine and the model will be downloaded into the confidential computing environment and get ready for execution.

**[20:36](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1236s)** About twenty minutes have passed. The order is now deployed at this link. You can also deploy as an API and integrate into your own app, and you can also set up your own domain.

**[20:51](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1251s)** This is the text generation web UI interface. Here you can interact with the DeepSeek model.

**[21:06](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1266s)** All right, and now one final step, verification. Let's copy this link.

**[21:16](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1276s)** Now we input the link into this tool. It verifies that this model is deployed in a confidential environment, that the connection is encrypted, and that the AI engine has not been tampered with.

**[21:29](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1289s)** In the next demos, we will show the many more features and capabilities of Super Protocol. Thank you.

**[21:38](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1298s)** Now let's move to something more dynamic. Agentic AI is gaining traction across industries. Let's see how agentic automation can be built and run inside Super Protocol.

**[21:50](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1310s)** Let's explore how to build secure automated AI workflows for processing sensitive medical data using n8n deployed on Super Protocol.

**[21:59](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1319s)** By running everything inside TEEs, inaccessible even to server admins or Super Protocol, and combining low-code automation with a decentralized infrastructure, we deliver fully confidential, compliant, and verifiable medical AI.

**[22:15](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1335s)** In this demo, we will review a simple use case. A doctor uploads an X-ray image and the patient's personal data using a protected web form. That image, along with metadata, is passed into an automated workflow built with n8n, which runs inside a TEE on Super Protocol.

**[22:34](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1354s)** The workflow cleans the input data, invokes an AI model to analyze the X-ray, and generates a structured medical report. That report is then emailed securely to the doctor.

**[22:50](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1370s)** Let's take a look at the system in action. We've already deployed n8n on Super Protocol. Once deployed, the platform gives us a secure access link. Opening this URL brings up the n8n user interface.

**[23:03](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1383s)** In production, this direct UI access is disabled. Every interaction goes through secure APIs, web forms, et cetera. We register or log in and enter the n8n dashboard.

**[23:17](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1397s)** Instead of building a workflow from scratch, that will take some time. We'll import one that's already been prepared.

**[23:25](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1405s)** For the workflow to run, we need to add some credentials in the Credentials tab, API keys to access the AI model deployed on Super Protocol or elsewhere, Gmail credentials for sending email reports.

**[23:37](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1417s)** These are securely stored and isolated inside the TEE. We will add those behind the scenes.

**[23:44](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1424s)** This example workflow is simple, but demonstrates all the core ideas, image processing, data sanitization, AI analysis, and automated reporting.

**[23:55](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1435s)** Here's how the workflow runs. The webhook trigger starts the workflow automatically when data is submitted via the web form. Data extraction pulls out the uploaded X-ray and metadata, the patient's ID, name, age, and clinical information, as well as the doctor's name and email address.

**[24:15](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1455s)** Then personal data is separated from diagnostic input. The AI model receives only the X-ray and symptom description necessary to generate a diagnostic result.

**[24:26](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1466s)** This result is combined with the patient's personal data to form a medical report in text, HTML, or JSON. The latter may be needed to easily integrate the workflow with hospital systems or ERPs.

**[24:39](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1479s)** The report is sent to the doctor's Gmail

**[24:43](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1483s)** and also posted back to the web form endpoint.

**[24:46](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1486s)** Let's quickly walk through the n8n's user interface. We've already seen the Workflows tab. It's where you build or import automation flows. Nodes in n8n are highly customizable and allow you to make API calls, respond to webhooks, and write any JavaScript in your workflow.

**[25:04](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1504s)** In the Credentials tab, you can securely manage API keys and login details.

**[25:10](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1510s)** In the Executions tab, you can view current and past runs, successes, errors, and debugging data.

**[25:18](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1518s)** To debug, switch the workflow to inactive. Let's submit a sample form with a test X-ray.

**[25:28](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1528s)** Watch each node execute step by step. We can inspect the inputs and outputs of each node: image, metadata, AI result, et cetera.

**[25:46](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1546s)** Confirm that the form receives the response and the email arrives in the inbox. Everything works within a secure, confidential environment.

**[25:56](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1556s)** To conclude, this solution easily adapts to other use cases: CT scans, MRIs, ECGs, and even lab tests in minutes with n8n's visual builder secured by Super Protocol's TEEs.

**[26:11](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1571s)** No more choosing between functionality and privacy. Confidential AI made simple.

**[26:17](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1577s)** Let's look at scaling. You'll see how Super Protocol enables distributed inference using vLLM across multiple GPU servers without relying on any single provider. This is where GPU-less becomes real.

**[26:35](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1595s)** For this demo, we're distributing inference of a large language model across multiple GPU servers using vLLM.

**[26:43](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1603s)** Under the hood, vLLM partitions the model by layers and assigns each layer's computation to a different node in an overlay network. Great for memory efficiency and throughput, but by default, those machines run in unprotected environments, exposing your data, model code, and intermediate state to host operators.

**[27:02](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1622s)** Here's how Super Protocol secures it. Every vLLM node runs inside a confidential VM powered by TEE hardware, all tied together over a private overlay network. Data, model weights, and intermediate activations are decrypted and processed only inside each confidential environment, with all inter-node communication encrypted, so no sensitive material ever leaves the secure boundary or is exposed

**[27:27](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1647s)** to any host. Now let's see this in action. Launch distributed vLLM inference in confidential mode and retrieve the execution report. In our demo, we have four host owners: Alice, Bob, Carol, and David.

**[27:43](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1663s)** They provide TEE hardware with GPU H100/H200 to Super Protocol. That allows running a single large LLM across four GPU nodes in fully confidential mode on Super Protocol.

**[27:56](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1676s)** Our custom Dockerfile is based on the official vLLM repository. We added a short helper script that can launch vLLM in different modes, head and workers. We also prepared configuration files for each mode since we need to run all four participants in different roles.

**[28:15](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1695s)** First, let's build the Docker image using the build command.

**[28:21](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1701s)** Next, let's export the built image to a tarball archive, which we'll need for the next step.

**[28:29](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1709s)** Then let's upload the archive into decentralized storage using a Super Protocol CLI tool called spctl.

**[28:37](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1717s)** Now it's ready to run on Super Protocol.

**[28:42](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1722s)** We've prepared four spctl configuration files, one per participant. First, we launch the master node head, which accepts all incoming connections. Since all orders are in the same overlay network and we know the internal IP addresses, this is easy to do.

**[29:01](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1741s)** Alice runs her vLLM to start the head node.

**[29:06](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1746s)** Super Protocol launches her confidential environment and returns an order ID.

**[29:15](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1755s)** Next, let's launch Bob and Carol in regular worker mode, and they automatically connect to Alice's head node and share GPU cycles.

**[29:25](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1765s)** David's node is special.

**[29:42](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1782s)** His node configuration file not only sets the mode, worker, but also specifies which model to run. In this case, it's Mistral with twenty-two billion parameters. Points to the domain with an SSL certificate and private key for secure connections.

**[29:58](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1798s)** Includes the head node's address, so it can join the overlay. Launches the model inference in addition to being a worker. This parameter shows that the setup uses four GPUs connected together.

**[30:09](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1809s)** We preloaded the Mistral model so that the hybrid node can immediately launch inference across all four GPU hosts in one confidential workflow. Here, Alice, Bob, Carol, and David are simply the owners of those hosts.

**[30:23](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1823s)** The job itself runs across their combined resources.

**[30:28](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1828s)** All four orders have deployed successfully. We can download the on-chain reports and verify that the image and model hashes match what we expect. We can do this verification for each of the four participants.

**[30:40](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1840s)** Each report passes integrity checks, confirming that the orders contain the correct model and application.

**[30:48](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1848s)** Finally, let's test the public endpoint. Anyone can access the provided domain, verify that everything works, and make requests.

**[31:08](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1868s)** Since processing is parallelized across four machines, responses return much faster than usual.

**[31:16](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1876s)** That's it. You've seen how Super Protocol enables GPU-less distributed inference, fully confidential, decentralized, and verifiable on-chain. The distributed setup provides both security through TEE hardware and improved performance through parallel processing.

**[31:33](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1893s)** So finally, let's talk about trust, one of my favorite topics, or rather, how you can move beyond it. In this demo, we'll show how Super Protocol replaces blind trust with built-in cryptographic proofs.

**[31:48](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1908s)** Every run is verifiable independently and transparently down all the way to the hardware level. So trustless doesn't mean insecure, it means verifiable by design, because every workload produces a cryptographic proof showing what ran, where, and how, without exposing the actual workload data.

**[32:12](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1932s)** Now, let's see what makes this truly trustless. Full verifiability and trust aren't required anymore. When a workload runs on Super Protocol, it generates a cryptographic attestation, a signed proof from the hardware itself, building on the attestation capabilities inherent in confidential computing.

**[32:35](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1955s)** This attestation verifies that your model executed in a real trusted execution environment, a TEE, using unmodified code on verified hardware inside a secure, open-source runtime.

**[32:50](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1970s)** You don't have to trust the provider. You don't have to trust the platform, 'cause you can verify. And even if you don't, the system won't expose your sensitive data if there are attempts to bypass it, simply 'cause the protocol won't allow your application and data to load and run if this happens.

**[33:10](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1990s)** Here's what that looks like in practice.

**[33:14](https://www.youtube.com/watch?v=A0PxE39xaMc&t=1994s)** Hi. Today, we'll demo how Super Protocol helps data owners and AI model developers collaborate securely. One of the toughest business and technical challenges is training models on medical data, where privacy is crucial.

**[33:27](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2007s)** We'll show how Super Protocol solves this. We have three participants: Alice's lab, Bob's clinic, and Carol's research center. Alice and Bob each hold sensitive data sets. Carol brings a training engine.

**[33:40](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2020s)** There's no model yet. The goal is to train a brand-new model for early cancer detection on Alice's and Bob's data without exposing either the data or Carol's intellectual property.

**[33:51](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2031s)** All three inputs, Alice's data, Bob's data, Carol's training engine, run inside a trusted execution environment, or TEE. No one, not the cloud host, not Super Protocol, not even the participants can access what's inside.

**[34:07](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2047s)** Outside the TEE, each party keeps full custody of its assets. Inside, no one can see raw data, source code, or weights. Training is fully automated by the verified engine, the Super Protocol Certification Center, and smart contracts on opBNB, BNB Chain's layer two.

**[34:27](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2067s)** In the past, multi-party training meant legal paperwork, manual setup, and blind trust, so many projects stalled or took months or years to get underway. Super Protocol removes those trust barriers.

**[34:39](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2079s)** It hides the complexity and automates the entire process behind the scenes, and you don't need to be an expert in confidential computing.

**[34:47](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2087s)** At Super Protocol, a confidential virtual machine, or CVM, is launched once and then handles multiple jobs. No need to spin up a new VM for every task. On boot, the CVM contacts the open-source certification authority, also running in confidential mode for remote attestation.

**[35:06](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2106s)** If the check passes, the center issues a certificate proving the CVM is genuine and running inside an attested, trusted execution environment. But attesting the CVM isn't enough. Before any data enters, an open-source security mechanism inside CVM, the trusted loader, comes in.

**[35:25](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2125s)** First, it's attested and gets its own certificate. Then it creates a signed key pair and checks every component. If any of these checks fails, the process automatically stops to safeguard all parties and ensure nobody's data or models are compromised.

**[35:42](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2142s)** Now, let's walk through that flow. Carol builds a container-based training engine.

**[35:51](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2151s)** Here is its hash. She uploads her engine image to her own encrypted storage, provides its hash and the source code so that the data owners can verify them.

**[36:06](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2166s)** Alice and Bob check them. To be clear, Carol's engine is proprietary, but she privately shares its source code with Alice and Bob so they can verify it doesn't leak data.

**[36:17](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2177s)** If she's not happy doing this, or if Alice and Bob aren't security experts, an alternative is to have an external party inspect it and provide assurances to Alice and Bob that the model is safe to process their data.

**[36:30](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2190s)** Meanwhile, Super Protocol's open-source certification center lets anyone confirm that the whole process runs inside a trusted confidential environment.

**[36:40](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2200s)** Alice and Bob archive and upload their datasets using the Super Protocol CLI tool called spctl. The utility encrypts the files during upload. Bob uploads his dataset to his own decentralized storage.

**[36:53](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2213s)** Alice uploads data on her side to her storage.

**[37:07](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2227s)** Let's see what's inside Alice's file. Here is the hash encryption key and storage access. The same will be with Bob's file. Alice and Bob grant the CVM access and specify the verified engine's hash and the ID of the confidential virtual machine that will process the order.

**[37:25](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2245s)** In our case, it's the compute offer number [REDACTED:generic_id]. Its public key is already published on the blockchain.

**[37:34](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2254s)** Even Alice herself doesn't have access to this encrypted data, as only the specified CVM with ID [REDACTED:generic_id] has the private key to decrypt it. Bob's data is protected in the same way.

**[37:46](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2266s)** Carol places the main order to process the workload using her uploaded engine and Alice's and Bob's prepared access files. She uses the compute offer [REDACTED:generic_id]. When the job is submitted, the trusted loader checks the CVM certificate, calculates hashes for the engine, datasets, and config, compares them with the approved list, blocks the job if anything diverges.

**[38:09](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2289s)** Only if every hash matches does training start inside the TEE. Data and the engine are only ever decrypted inside the TEE. Eve- even the participants cannot access them during execution, and everything is protected from other parties, including the owner of the system executing the training.

**[38:28](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2308s)** Only Carol receives the encrypted output, the newly trained model and artifacts. Encryption keys never leave the TEE, so Alice, Bob, Super Protocol, and the hardware vendor remain blind to the results.

**[38:43](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2323s)** Let's check the order status. As we can see, the job is already done, so we can download the result now.

**[38:53](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2333s)** Here it is, and we can also see that it was decrypted. spctl decrypts it using Carol's key specified in the config file. You can find more details about this process in the Super Protocol documentation.

**[39:07](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2347s)** Everything is explained there. Let's unpack the result and check what's inside.

**[39:15](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2355s)** The logs show that the application ran as expected. We can see files located in the input directories, meaning the input and reference data were pulled from those directories just as expected.

**[39:28](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2368s)** Then the training process ran and the results were saved. All output was successfully written into the SP output folder. Here's the trained model, the PKL file with its weights, evaluation matrix, and other output artifacts.

**[39:43](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2383s)** All of this was processed in a fully confidential environment. That means everything ran on a secure machine.

**[39:51](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2391s)** Security is great. Proof is better. Before training begins, the trusted loader creates an integrity report signed inside the TEE. That report is later published on opBNB as the part of order report, giving anyone public tamper-proof evidence that the job will run in a certified environment with the approved inputs.

**[40:12](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2412s)** Here's how we retrieve the report for this specific order using the spctl command. If the job has already started, this report has already been published to the blockchain. What we see here includes the certificates we discussed earlier, along with a list of processed inputs and the timing.

**[40:31](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2431s)** The image refers to the actual executable workload. Its hash matches exactly the one we saw earlier, the one trusted by both Alice and Bob. Right here, same hash.

**[40:43](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2443s)** We can also verify that these hashes correspond to Alice's and Bob's inputs. Let's take Alice's dataset. Its hash matches.

**[40:53](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2453s)** And now Bob's. Same thing. So yes, both Alice's and Bob's data were used in this job, and it ran with the correct training engine.

**[41:04](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2464s)** The job is complete. The result is encrypted and delivered only to Carol. After every job is finished, all raw inputs are wiped. An order report is published on chain, giving everyone public proof that the run was genuine.

**[41:19](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2479s)** The order report isn't just an audit log. During runtime, an app inside a CVM can sign data with its private key. Anyone on chain can verify that the signature came from a trusted, decentralized, confidential environment, crucial for Web3 AI workflows.

**[41:36](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2496s)** You've just seen how Super Protocol lets Alice, Bob, and Carol train a medical AI without ever exposing data or models to each other or any other parties. Super Protocol turns complex, multi-party, trust-heavy collaboration into a push-button workflow.

**[41:52](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2512s)** Try it yourself. Build, verify, run, no expertise in confidential computing required. Thanks for watching.

**[42:02](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2522s)** This report shows exactly what ran, where it ran, and that it followed the expected logic, all verifiable by any participant. No NDAs, no manual audits, just built-in verifiable trust powered by confidential computing.

**[42:20](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2540s)** It's time to recap. Throughout this session, we've looked at real-world problems, shared impactful case studies in the most data-driven industries, digital marketing and healthcare, and walked through demos showing exactly how confidential AI actually works.

**[42:36](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2556s)** Running models on private data without exposure, deploying proprietary models without losing control, fine-tuning without compliance risk, and verifying execution with cryptographic proof.

**[42:51](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2571s)** With Super Protocol, you get all of that in a way that's simple to use, transparent and verifiable, secure by design, GPU-less, trustless, limitless, and it's not just a concept, but a practical path forward for developers.

**[43:07](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2587s)** We invite you to launch your own model in a confidential environment today. Try it now. Here are some links to some starting points. The Super Protocol website, the Super AI Marketplace, documentation about Super Protocol, and NVIDIA's article about Super Protocol.

**[43:26](https://www.youtube.com/watch?v=A0PxE39xaMc&t=2606s)** Thank you for your time, and we hope to see you leveraging Confidential AI soon with Super Protocol. Have a great day.
