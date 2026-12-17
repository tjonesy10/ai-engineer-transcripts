---
title: "AI That Pays: Lessons from Revenue Cycle — Nathan Wan, Ensemble Health"
video_id: "TquUsN1QsWs"
url: "https://www.youtube.com/watch?v=TquUsN1QsWs"
upload_date: "2025-07-24"
date_precision: "exact"
duration: "18:19"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3154
---

# AI That Pays: Lessons from Revenue Cycle — Nathan Wan, Ensemble Health

[Watch on YouTube](https://www.youtube.com/watch?v=TquUsN1QsWs) · uploaded 2025-07-24 · 18:19 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/TquUsN1QsWs-ai-that-pays-lessons-from-revenue-cycle))

## Transcript

**[00:00](https://www.youtube.com/watch?v=TquUsN1QsWs&t=0s)** [on hold music] So great to be here today.

**[00:16](https://www.youtube.com/watch?v=TquUsN1QsWs&t=16s)** Uh, excited to talk to you about a little bit of, uh, the healthcare system that often gets overlooked. It's about a healthcare system that actually continues to grow in multiple dimensions.

**[00:25](https://www.youtube.com/watch?v=TquUsN1QsWs&t=25s)** Over the past couple of decades, its size, cost, and complexity outpace many other benchmarks. That's because right now, forty percent of hospitals operate at a negative margin.

**[00:36](https://www.youtube.com/watch?v=TquUsN1QsWs&t=36s)** Let me put it another way. Almost half the hospitals in the country are losing money. It's b-- Uh, and it's not because of the clinical costs. It's because of the broken and manual processes around the revenue cycle.

**[00:48](https://www.youtube.com/watch?v=TquUsN1QsWs&t=48s)** There's delays, denials, a lot of rework, a lot of the lost revenue.

**[00:52](https://www.youtube.com/watch?v=TquUsN1QsWs&t=52s)** My name is Nathan. I'm the head of AI at Ensemble Health Partners, and we work with hundreds of hospitals and health systems in the US to manage the revenue cycle.

**[01:01](https://www.youtube.com/watch?v=TquUsN1QsWs&t=61s)** We're about fourteen thousand people, a-and we've been a leader on the quality side within the industry.

**[01:08](https://www.youtube.com/watch?v=TquUsN1QsWs&t=68s)** Uh, as an end-to-end solution, that means we support the entire s-- uh, process, every stage, uh, and it gives us a really unique lens into, uh, all the problems and inefficiencies that occur throughout the entire process, and also an opportunity to stop them, uh, before they happen.

**[01:26](https://www.youtube.com/watch?v=TquUsN1QsWs&t=86s)** Revenue cycle management (RCM) refers to the financial process, uh, of the patient's journey, uh, within the healthcare system.

**[01:35](https://www.youtube.com/watch?v=TquUsN1QsWs&t=95s)** And it's traditionally thought of as a series of steps, uh, that go, that goes from one to the next.

**[01:43](https://www.youtube.com/watch?v=TquUsN1QsWs&t=103s)** And just a little bit about how I, I got here. Uh, I started my career in tech, working at Google, building operational-- software for operational teams, and then working, uh, in speech recognition and language modeling.

**[01:55](https://www.youtube.com/watch?v=TquUsN1QsWs&t=115s)** Uh, back in my day, which is now, like, over ten years ago, we were comparing language models that took, you know, traditional models with Google-scale data and compared them to deep learning models, trying to make them compete with each other and see which one worked better.

**[02:08](https://www.youtube.com/watch?v=TquUsN1QsWs&t=128s)** But one of the really interesting projects that we worked on was called, what is now called ambient. Um, this is one of the things that, um, where people are trying to use this technology to improve the a-administrative burden for, um, for, for, for doctors.

**[02:25](https://www.youtube.com/watch?v=TquUsN1QsWs&t=145s)** Um, that's because oftentimes doctors will spend, you know, hours after they see a patient writing, documenting, and creating notes for themselves. Um, while we weren't successful back, back then, uh, today, there's multiple projects and multiple, uh, uh, multiple groups launching this, uh, and making it commercially viable.

**[02:45](https://www.youtube.com/watch?v=TquUsN1QsWs&t=165s)** And so it's been really successful and really exciting to see that change.

**[02:54](https://www.youtube.com/watch?v=TquUsN1QsWs&t=174s)** Then I spent a little time, uh, in the world of startups, in the world of biotech. Uh, I changed both the scale and the domain that I worked in, and it was very exciting.

**[03:03](https://www.youtube.com/watch?v=TquUsN1QsWs&t=183s)** I was really excited to work on a very, uh, strong mission, a really exciting mission where we had a, a big opportunity to make a big impact. I started first in diagnostics.

**[03:12](https://www.youtube.com/watch?v=TquUsN1QsWs&t=192s)** Uh, this is where I built models, uh, that... and, and built teams to detect cancer from blood. Um, the goal was to give early insight into whether or not a patient had cancer or not.

**[03:24](https://www.youtube.com/watch?v=TquUsN1QsWs&t=204s)** And we used machine learning to look at the blood and look for biomarkers and look across multiple datasets and patients to identify, you know, where might be the signal for cancer.

**[03:35](https://www.youtube.com/watch?v=TquUsN1QsWs&t=215s)** After spending some time there, I, uh, and seeing the company grow from thirty people to over three hundred people, I ended up at an even smaller therapeutic startup. Uh, we worked on novel datasets, looking for unique interactions in complex microbiome communities to try to identify compounds that could be unique and, uh, uh, really valuable in, uh, drug

**[03:55](https://www.youtube.com/watch?v=TquUsN1QsWs&t=235s)** discovery. And that's the thing. When most people think about AI, uh, in healthcare, these are, these are the things that most people think of, right? There's diagnostics, there's imaging, there's other ways to improve, uh, documentation and, uh, decision-making for clinicians and drug discovery.

**[04:13](https://www.youtube.com/watch?v=TquUsN1QsWs&t=253s)** And these are really impactful and really important problems. Uh, you know, I, I, I really enjoyed working on them and-- but they are some of the toughest and hardest to solve.

**[04:21](https://www.youtube.com/watch?v=TquUsN1QsWs&t=261s)** Um, but that's also because some of the benefits are going to be massive as we continue to see groups and organization crack parts of it and make, make headway.

**[04:29](https://www.youtube.com/watch?v=TquUsN1QsWs&t=269s)** Um, we're, we're seeing a lot of change already. But there is another part of the system, the healthcare system, that's not nearly as flashy, not ne-- doesn't nearly have the same attention, you know, on research or in media, um, that, uh, that also has a huge measurable real impact, uh, and is also ripe for, uh, AI disruption.

**[04:50](https://www.youtube.com/watch?v=TquUsN1QsWs&t=290s)** And that's the healthcare-- uh, the financial side of healthcare. Uh, right now, we estimate that twenty percent of the GDP, uh, is, uh, is, is attributed to the healthcare system.

**[05:01](https://www.youtube.com/watch?v=TquUsN1QsWs&t=301s)** A large proportion of that is the administration of healthcare.

**[05:06](https://www.youtube.com/watch?v=TquUsN1QsWs&t=306s)** Uh, this is billing, insurance-related things, um, but it starts from, like, the very beginning through to the very end of the patient's journey, uh, with any healthcare provider, starting with eligibility checks, registration, there's documentation, medical coding, denial management, so on and so forth.

**[05:25](https://www.youtube.com/watch?v=TquUsN1QsWs&t=325s)** Um, oftentimes, these aren't things that you'll see when you visit a pa-- uh, doctor's office, uh, not unless you're, you encounter, like, a really challenging situation or you lack coverage or, um, you face some complication with, with your care.

**[05:39](https://www.youtube.com/watch?v=TquUsN1QsWs&t=339s)** Um, but, uh, this process is very complex because it is very manual, it is very rules-driven, and very inconsistent. Um, and in-- over the past three decades, uh, this healthcare administration in general has-- the p-- number of people working in healthcare administration has increased thirtyfold.

**[05:56](https://www.youtube.com/watch?v=TquUsN1QsWs&t=356s)** Um, and but in the same time period, the number of clinicians, clinicians, excuse me, has barely doubled.

**[06:02](https://www.youtube.com/watch?v=TquUsN1QsWs&t=362s)** And so it just goes to show how much faster, how much more complex, how much, how, how much, how much more quickly this area grows compared to the clinical side of healthcare.

**[06:12](https://www.youtube.com/watch?v=TquUsN1QsWs&t=372s)** And just another note about terminology. I'll, I'll keep using these words: patients, providers, and payers. Patients, I think we all can understand those are the people who receive care.

**[06:21](https://www.youtube.com/watch?v=TquUsN1QsWs&t=381s)** And providers are the ones who deliver it. People like the hospitals, the specialty offices, the specialists, nurses, and doctors that actually conduct and provide care, medical care to the patients.

**[06:32](https://www.youtube.com/watch?v=TquUsN1QsWs&t=392s)** And the payers are, are those who provide the funding. So largely insurance companies, which would be p-private payers, but also other government institutions like Medicare and Medicaid.

**[06:45](https://www.youtube.com/watch?v=TquUsN1QsWs&t=405s)** And just to ma-- Um, and just to help make that more concrete, right? The, the, the cost and complexity of healthcare is really related-- Uh, is really correlated.

**[06:56](https://www.youtube.com/watch?v=TquUsN1QsWs&t=416s)** We, there-- We estimate a large amount of the, the cost associated with healthcare is actually related to friction. And in this case, friction means the inefficiencies around communicating back and forth between payers and providers and patients.

**[07:09](https://www.youtube.com/watch?v=TquUsN1QsWs&t=429s)** And often a lot of that actually results in, um, uh, in, in the same situ-- Same outcome, right? Either the claim gets paid or it doesn't get paid.

**[07:18](https://www.youtube.com/watch?v=TquUsN1QsWs&t=438s)** Uh, one of the things we'll talk about is denials, because that's one of the biggest components of friction. And that's because it's both time and money for the provider to manage, appeal, and work through that process.

**[07:30](https://www.youtube.com/watch?v=TquUsN1QsWs&t=450s)** And then with, again, very slim margins, uh, for these hospital systems, um, any, any, any impact or any change in the appe-- Uh, denial rate can have a huge impact.

**[07:42](https://www.youtube.com/watch?v=TquUsN1QsWs&t=462s)** And ultimately, AI has a big opportunity to shift resources from this bureaucracy, this, this friction, towards hopefully something else, right? Something more productive, we might agree, would be s-- Like, the clinical care or anything else that we've, uh, we've described.

**[07:59](https://www.youtube.com/watch?v=TquUsN1QsWs&t=479s)** So just to make it, uh, concrete for you guys, this is an example of what a claim might look like and f- and, uh, also how much conversation occurs between the patients, uh, well, largely the providers and the payers, you know, before, during, and after a, a patient visit or a patient encounter.

**[08:17](https://www.youtube.com/watch?v=TquUsN1QsWs&t=497s)** In this case, this claim was denied four separate times and appealed and s-- Uh, appealed four separate times as well. Uh, the, the pa-- Uh, the provider had to send, uh, documentation multiple times, uh, through multiple interfaces and probably through multiple different, uh, manual processes.

**[08:36](https://www.youtube.com/watch?v=TquUsN1QsWs&t=516s)** And for the provider, they didn't receive payment for, you know, two hundred days until after the, uh, procedure occurred.

**[08:44](https://www.youtube.com/watch?v=TquUsN1QsWs&t=524s)** Uh, and, and with AI happening, you know, across the field, you know, providers aren't the only one looking to AI to make and improve their process. Payers are also thinking about it as well.

**[08:57](https://www.youtube.com/watch?v=TquUsN1QsWs&t=537s)** They've also increased their denial rates. They're, they're leveraging AI as well for increasing the volume that, um, they're able to adjudicate and to identify, uh, issues for denials, um, making this entire process more, um, more, more strenuous and, uh, and creating a much larger backlog for all these providers.

**[09:19](https://www.youtube.com/watch?v=TquUsN1QsWs&t=559s)** And the thing is that most of these denials aren't necessarily-- Don't necessarily require a better appeal system. It's not like they need a, a smarter appeal system. They just need a way to avoid errors that, uh, cause these in the first place.

**[09:32](https://www.youtube.com/watch?v=TquUsN1QsWs&t=572s)** That is, most of the time, they're not necessarily medical disagreements, they're just technical errors in registration or missing data that if we were to put them together in the right way the first time around, we could avoid a lot of this, uh, friction.

**[09:46](https://www.youtube.com/watch?v=TquUsN1QsWs&t=586s)** So how at Ensemble are we hoping to be able to solve this problem? Uh, we think because we are a end-to-end, uh, uh, RCM organization, full service provider, we have an opportunity to see the longitudinal data, connect the dots between-- From the very beginning of the process to the very end of the process, and, and, and really

**[10:04](https://www.youtube.com/watch?v=TquUsN1QsWs&t=604s)** make, uh, make a change before the, uh, error occurs. One of the first situations I'll talk about is, is prior auth. Um, this is, uh, this is an issue that affects the entire industry.

**[10:18](https://www.youtube.com/watch?v=TquUsN1QsWs&t=618s)** And prior auths occur because the provi-- Um, payers have r-required providers to,

**[10:25](https://www.youtube.com/watch?v=TquUsN1QsWs&t=625s)** um, to ask for permission for certain procedures. Um, but it's really challenging because it's often not clear when a prior auth is required. You sometimes have to go to the pay-- The payer portal and say, you know, "Is this procedure-- Um, is this-- Does this procedure require prior authorization?"

**[10:39](https://www.youtube.com/watch?v=TquUsN1QsWs&t=639s)** And even when you do, sometimes they still might deny it because it was incorrect or, uh, uh, it, it just-- The policy had changed.

**[10:48](https://www.youtube.com/watch?v=TquUsN1QsWs&t=648s)** And I think this is where we really think we have an opportunity to change, uh, uh, to, to basically correct the error before it happens, because we can see that data from, you know, see all the historical data from the beginning part where prior auths are requested, um, and, and acquired, um, to the end of the process

**[11:07](https://www.youtube.com/watch?v=TquUsN1QsWs&t=667s)** where we see the final denials. Uh, where AI can help, uh, not only can we try to predict denial, we can also try to identify and correct the, the, the denial.

**[11:18](https://www.youtube.com/watch?v=TquUsN1QsWs&t=678s)** So, um, an example is, like, if we, if we see certain procedures and we know that, uh, often another denial reason is that, uh, the procedure was missing from the original document.

**[11:28](https://www.youtube.com/watch?v=TquUsN1QsWs&t=688s)** And so we can try to flag that early and say, "If you're looking at these procedures, you actually might actually want this other one." And finally, even the actual process of acquiring a, a prior authorization is a big opportunity.

**[11:39](https://www.youtube.com/watch?v=TquUsN1QsWs&t=699s)** There's a b-- It's a manual process. It requires documentation from different parts of the system, um, to be put together by someone and, and sent off to the payers, um, to, to, to make that, uh, request, um, for, for prior authorization.

**[11:57](https://www.youtube.com/watch?v=TquUsN1QsWs&t=717s)** But sometimes we, we are-- [chuckles] We're not as successful. Uh, sometimes it still, it still may be the case that, um, uh, uh, denials may still occur. Um, we can't always avoid denials, um, but o-- We're, we're really But we're excited because GenAI really has an opportunity to help us accelerate, uh, and improve that process as well.

**[12:18](https://www.youtube.com/watch?v=TquUsN1QsWs&t=738s)** Uh, the, this case study I'll talk about right now is, uh, called clinical denials, and this occurs when the payer and the provider disagree about what was medically necessary, um, to, to care for the patient.

**[12:33](https://www.youtube.com/watch?v=TquUsN1QsWs&t=753s)** And w- when, when this happens, uh, the provider has, uh, in order for them to appeal, they have to go through a process where they have to build the, um, build the an- entire appeal packet.

**[12:43](https://www.youtube.com/watch?v=TquUsN1QsWs&t=763s)** Um, they'll need to look through the patient record. They'll look through guidelines or standard guidelines of care to identify what, um, uh, what, what care should have been provided to the patient.

**[12:56](https://www.youtube.com/watch?v=TquUsN1QsWs&t=776s)** They look through payer policies to see what, which would or would not be covered, and this is all a very time-consuming process. Some of these EMRs or electronic medical records are hundreds of pages long.

**[13:06](https://www.youtube.com/watch?v=TquUsN1QsWs&t=786s)** Uh, they have, um, they have all types of data in them, text, images, labs, notes, tables. Uh,

**[13:15](https://www.youtube.com/watch?v=TquUsN1QsWs&t=795s)** uh, the clinical guidelines themselves have, you know, hundreds of clinical guidelines, and for different situations we'll-- you'll need different, different, um, different guidelines. And all this is done under tight deadlines to make sure that you respond in time to the payer after the denial.

**[13:31](https://www.youtube.com/watch?v=TquUsN1QsWs&t=811s)** And all this means that there's a, there's a very real and limiting factor of, you know, how many expert clinicians can we get, um, into the process to help us, um, build and generate these denials-- uh, appeals, excuse me.

**[13:45](https://www.youtube.com/watch?v=TquUsN1QsWs&t=825s)** Uh, you'll [laughs]-- you-- as you might expect, you know, GenAI can actually d-, uh, uh, generate an appeal letter for you. An off-the-shelf one can, if you prompt it, will give you some appeal letter.

**[13:57](https://www.youtube.com/watch?v=TquUsN1QsWs&t=837s)** Um, but unfortunately, that alone wasn't sufficient. We found that when we worked directly with our c- uh, clinical experts that, uh, off-the-shelf models alone wasn't sufficient. And so we really worked hand in hand to develop, uh, um, a model and a pipeline that allows, uh, the-- not only the, the letter to be-- to meet the standard, the

**[14:16](https://www.youtube.com/watch?v=TquUsN1QsWs&t=856s)** quality standard, um, that we have as an organization,

**[14:20](https://www.youtube.com/watch?v=TquUsN1QsWs&t=860s)** uh, but also to allow the clinical expert to make the final decision on whether or not, uh, the letter meets the, meets the standard of quality, uh, before it gets submitted to the, to the payer.

**[14:34](https://www.youtube.com/watch?v=TquUsN1QsWs&t=874s)** And this is important because there, there's also complexity around the clinical appeal process. There's different service lines, different, uh, different clients, and all that, all that gets put together in our GenAI system to make sure that we can deliver these appeals, uh, more quickly and more consistently.

**[14:52](https://www.youtube.com/watch?v=TquUsN1QsWs&t=892s)** We've seen already that we're, uh, increasing the speed of the process, a forty percent reduction in time, uh, sometimes even more. Um, we've also seen higher quality. We've been able to measure quality in terms of the overturn rate.

**[15:04](https://www.youtube.com/watch?v=TquUsN1QsWs&t=904s)** How often are we seeing, uh, uh, appeals being over-- denials being overturned? Uh, and, uh, we've also seen the, the, as a result, the volume grow. But one thing I really want to point out here is that as, as part of this operational and service team, we're able to really measure the, the ROI directly.

**[15:22](https://www.youtube.com/watch?v=TquUsN1QsWs&t=922s)** It's not just, like, a hand-wavy, "This is value." We're tracking it very specifically and measuring it, um, uh, very concretely. And that's one of the really exciting things about, uh, uh, bringing, bringing, uh, bringing AI to this RCM process.

**[15:39](https://www.youtube.com/watch?v=TquUsN1QsWs&t=939s)** So I know AI won't [laughs]-- I won't purpo- I won't purport to say that AI will be able to solve all of the problems overnight. This is an industry that's been reliant on a lot of processes, um, for a long time.

**[15:51](https://www.youtube.com/watch?v=TquUsN1QsWs&t=951s)** You know, as I said, there's lots of rules. They're inconsistent. It's unstructured. Um, you'll see data scattered across a wide range of systems, and this is one of the things that makes it really challenging to, to bring together as a cohesive or, um, uh, and, and unified process.

**[16:07](https://www.youtube.com/watch?v=TquUsN1QsWs&t=967s)** Um, Ensemble has spent, invested a lot, lot of, uh, uh, a lot already in building up a single consistent, uh, infrastructure to be able to do this, and one of the reasons we have been successful has been because of the, the platform that we call EiQ, where we bring together multiple formats, multiple data formats, um, within, within

**[16:26](https://www.youtube.com/watch?v=TquUsN1QsWs&t=986s)** a single platform. Um, but obviously, there's, uh, still great opportunity to, to be able to do that. You'll see that EMRs have many different format types, and it will challenge any, uh, multimodal LLM to, to parse correctly.

**[16:43](https://www.youtube.com/watch?v=TquUsN1QsWs&t=1003s)** We're excited because we already see AI deliver value, as you saw with the clinical appeal letter case, um, but also, uh, in the prior authorization case. We're build-- continuing to build agents for all aspects of the revenue cycle process.

**[16:55](https://www.youtube.com/watch?v=TquUsN1QsWs&t=1015s)** But we know automation alone isn't gonna be enough. There's complexity in revenue cycle, uh, that, you know, clicking buttons and pushing things, uh, faster, pushing pieces through faster might not be the only way to do it, right?

**[17:08](https://www.youtube.com/watch?v=TquUsN1QsWs&t=1028s)** Like, there's really an aspect of reasoning and connectivity that, uh, that we think about when we think about, you know, how to take errors that occur at the end of the process, like the appeal process or the denial process, and try to fix them upstream and early on, early on.

**[17:22](https://www.youtube.com/watch?v=TquUsN1QsWs&t=1042s)** And what we're really hoping for and we're, we're really excited about is being able to not just build better tooling, but also a smarter, more coordinated system that allows us to reduce and r-, uh, reduce waste in the overall revenue cycle process.

**[17:39](https://www.youtube.com/watch?v=TquUsN1QsWs&t=1059s)** So that's why I'm really excited to be Ensem- at Ensemble. I think we have a unique position to lead this transformation. We have the right data set. We've been building, uh, the, the right team as well to bring all the experts from multiple disciplines to achieve this goal, and we have the full scope of the RCM process

**[17:56](https://www.youtube.com/watch?v=TquUsN1QsWs&t=1076s)** to not only collect the data, but also intervene and act on behalf of our clients.

**[18:01](https://www.youtube.com/watch?v=TquUsN1QsWs&t=1081s)** I thank you re-- I thank you all so much for your attention. Uh, I hope this gives you a new way to think about AI and healthcare, and if, if you have a chance, please find me and, uh, connect with me afterwards.

**[18:11](https://www.youtube.com/watch?v=TquUsN1QsWs&t=1091s)** Thanks so much. [upbeat music]
