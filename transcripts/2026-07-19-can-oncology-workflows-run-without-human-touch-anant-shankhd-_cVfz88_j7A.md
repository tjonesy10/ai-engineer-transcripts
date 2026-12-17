---
title: "Can Oncology Workflows Run Without Human Touch? - Anant Shankhdhar, Risa Labs"
video_id: "_cVfz88_j7A"
url: "https://www.youtube.com/watch?v=_cVfz88_j7A"
upload_date: "2026-07-19"
date_precision: "exact"
duration: "16:41"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2438
---

# Can Oncology Workflows Run Without Human Touch? - Anant Shankhdhar, Risa Labs

[Watch on YouTube](https://www.youtube.com/watch?v=_cVfz88_j7A) · uploaded 2026-07-19 · 16:41 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/_cVfz88_j7A-oncology-workflows-run-without-human-touch))

## Transcript

**[00:00](https://www.youtube.com/watch?v=_cVfz88_j7A&t=0s)** Hi, everyone. Uh, my name is Anant Shankhdhar. I am an AI engineer at RISA, and I'll be talking about oncol-- automating oncology workflows from end to end.

**[00:12](https://www.youtube.com/watch?v=_cVfz88_j7A&t=12s)** So at RISA, we are automating various workflows in oncology. One of such workflows is prior authorizations, where we, uh, file for authorizations for drugs for cancer patients. So, uh, I'll give a brief overview about the workflow before we m-move further in the call.

**[00:31](https://www.youtube.com/watch?v=_cVfz88_j7A&t=31s)** So, the first step is that we intake the orders that we get on a daily basis. The second step is we verify whether the patient is actually very, uh, eligible for getting the drugs based on the amount that they have in insurance available with them.

**[00:46](https://www.youtube.com/watch?v=_cVfz88_j7A&t=46s)** This is called eligibility and benefits ve-verification. Uh, next, uh, we determine what all drugs in the-- for the patient require authorization. So, a drug can basically fall into one of the following pathways.

**[01:02](https://www.youtube.com/watch?v=_cVfz88_j7A&t=62s)** So one is NAR, which is no auth required. Basically, the drug does not re-require authorization. Another can be that the authorization has already happened for the drug for a time period, which is called auth on file.

**[01:14](https://www.youtube.com/watch?v=_cVfz88_j7A&t=74s)** And the third is auth required, which means that the authorization needs to be performed for this drug. So yeah, this is the workflow. Uh, I was, uh... So although our bots run, uh, and perform these steps, finally a human review is required, you know, before submitting all these orders.

**[01:34](https://www.youtube.com/watch?v=_cVfz88_j7A&t=94s)** I was ta, uh, tasked with the cha-- uh, with the problem to run, uh, some of these orders without any sort of human touch, uh,

**[01:45](https://www.youtube.com/watch?v=_cVfz88_j7A&t=105s)** directly towards submission, which means I need to, uh, confidently identify which all orders can be proceeded without any human verification and then build the entire flow for them as well.

**[01:58](https://www.youtube.com/watch?v=_cVfz88_j7A&t=118s)** So confidence is a key metric that we were working towards.

**[02:04](https://www.youtube.com/watch?v=_cVfz88_j7A&t=124s)** So yeah. Uh, how we did this was using four agents, uh, namely EV agent, auth agent, necessity agent, and submission agent. EV agent is for el-eligibility and benefits verification, so basically fetching the patient data and determining whether it is, uh, fine for moving forward.

**[02:24](https://www.youtube.com/watch?v=_cVfz88_j7A&t=144s)** Auth agent determines the, uh, ca-- type of the status of the drug, whether authorization is required or not. Uh, and the necessity agent is the clinical brain of syst-- of the system.

**[02:36](https://www.youtube.com/watch?v=_cVfz88_j7A&t=156s)** So for the cases where authorization is required, we determine whether it has to be done on-- whe-whether it is right for the patient based on his vitals or not.

**[02:46](https://www.youtube.com/watch?v=_cVfz88_j7A&t=166s)** And finally, we move towards submission. So, uh, starting with the first step, how do we do this without any human in the loop? So, one of the problems that we have here is that insurance details, insurance documents, everything is, uh, scattered across dozens of portals, APIs, and documents,

**[03:09](https://www.youtube.com/watch?v=_cVfz88_j7A&t=189s)** and it is difficult to find that information at one place. So in order, uh, to, in order to start with our pipeline, uh, we

**[03:20](https://www.youtube.com/watch?v=_cVfz88_j7A&t=200s)** need to get information from various portals as well as APIs. In order to do so, we built a unified service that connects to different payer sources and, uh, gives the output in a normalized uniform format, which we can use for da-- uh, processing further.

**[03:38](https://www.youtube.com/watch?v=_cVfz88_j7A&t=218s)** And we also added a de-deterministic decision engine to flag the cases which would not move forward, thus, uh, deterministically, uh, fixing some of the orders without any human in the loop.

**[03:52](https://www.youtube.com/watch?v=_cVfz88_j7A&t=232s)** So here's how it works. So we have a coverage orchestrator, which determines whether, uh, the patient will go for the API or the RPA path. RPA is basically the automation.

**[04:02](https://www.youtube.com/watch?v=_cVfz88_j7A&t=242s)** Uh, we, uh, perform the actions for the RPA or call the API and get the output in a fixed coverage result format, which we then pass to our deterministic engine to determine whether the coverage is active or not.

**[04:19](https://www.youtube.com/watch?v=_cVfz88_j7A&t=259s)** If it is, we move it fur-further in the chain, else we stop that right there. Now, one of the problems we saw here was that, uh, if we have to build this, then we will need to make custom integrations for different sorts of portals, which is not, not a very scalable, uh, process.

**[04:40](https://www.youtube.com/watch?v=_cVfz88_j7A&t=280s)** But how we tackled it was that we used LLMs in the roo-loop. So first of all, we made a huge repository of custom actions as well as popular actions that are required in, uh, to build RPAs.

**[04:55](https://www.youtube.com/watch?v=_cVfz88_j7A&t=295s)** Then we built a LLM-based config generation, which performs these actions and builds the config for a ca-- uh, for a portal to run on, uh, which, uh, fix-- which reduces our development time significantly.

**[05:12](https://www.youtube.com/watch?v=_cVfz88_j7A&t=312s)** And finally, uh, these, uh, automations are fragile, so it may happen that they break during the runtime. For this, we have a self-healing loop, which identifies these cases during production hours and then mitigates them, so tha-thus preventing any sort of failures.

**[05:32](https://www.youtube.com/watch?v=_cVfz88_j7A&t=332s)** So yeah, that is the first step. Uh, once we have done this, we move further in our chain. So as we can see our diagram, the graph, uh, the patient data is fetched.

**[05:44](https://www.youtube.com/watch?v=_cVfz88_j7A&t=344s)** We perform the eligibility verification. We see if it is fine or not. If it failed, we stop there, else we move forward.

**[05:53](https://www.youtube.com/watch?v=_cVfz88_j7A&t=353s)** So yeah. Moving forward, uh, the next step was that deta-- uh, was to see, uh, what all drugs require authorization. So if I have to

**[06:08](https://www.youtube.com/watch?v=_cVfz88_j7A&t=368s)** ... uh, remove humans from the loop, one simple case that I saw was that, uh, if a drug has already been authorized, uh, that is the authorization is on file, or if the authorization is not required, then we can partly solve the order.

**[06:25](https://www.youtube.com/watch?v=_cVfz88_j7A&t=385s)** That is, that we do not need human oversight on that part of the order.

**[06:30](https://www.youtube.com/watch?v=_cVfz88_j7A&t=390s)** Uh, so yeah. Uh, so as the first step, we built a simple LLM extraction pipeline, which takes in patients' notes, performs LLMs extraction, and categorizes the drugs into these types, the default being that authorization is required.

**[06:47](https://www.youtube.com/watch?v=_cVfz88_j7A&t=407s)** However, uh, yeah, so we thought that this should-- would work, but we faced some issues here as well. So one popular issue was that, uh, the n-notes that we were using did not have enough data, which means that it was performing some, some errors.

**[07:07](https://www.youtube.com/watch?v=_cVfz88_j7A&t=427s)** Uh, also, LLM, uh, extraction is sort of an indes-- uh, indeterministic process. That means that whatever outputs we get from here cannot be blindly trusted. So we still need a human to review all these things.

**[07:24](https://www.youtube.com/watch?v=_cVfz88_j7A&t=444s)** It might improve the efficiency, but it will not eliminate the human. So in order to do so, uh, we thought that what if I add more evidence to it?

**[07:36](https://www.youtube.com/watch?v=_cVfz88_j7A&t=456s)** So if the LLM is saying that a drug is no auth required, then I have some information backing that. I can say that confidently or for the auth on file cases.

**[07:47](https://www.youtube.com/watch?v=_cVfz88_j7A&t=467s)** In order-- Uh, yeah. So in order to do so, we aut-- we leveraged two other data sources. So one was the authorization letters. So this was basically the previous information.

**[08:00](https://www.youtube.com/watch?v=_cVfz88_j7A&t=480s)** So across the previous runs that a given patient has, they have authorization letters available, which shows that these drugs were actually authorized. So now, instead of just having one source, I have two sources that give me the same information, and wherever they concur, I can say with confidence that this drug has already been authorized.

**[08:21](https://www.youtube.com/watch?v=_cVfz88_j7A&t=501s)** Second is the NAR case, the no auth required case. So here, uh, we found some other resources wherein from the portals or from some documents, we could find out that on a monthly basis, which are the drugs that the payer does not work for, the insurance does not work for, basically.

**[08:41](https://www.youtube.com/watch?v=_cVfz88_j7A&t=521s)** So, uh, we use that information to build a payer rule knowledge base, which is basically a SQL database, uh, which was made from portal checks as well as LLM extractions.

**[08:54](https://www.youtube.com/watch?v=_cVfz88_j7A&t=534s)** So we us-use all this information, we reconcile the evidence, and we on-- extract the auth ca-- auth statuses with a higher confidence. So if from this pipeline, we get whether a drug is not authori-- not-- does not require authorization or is already authorized, we have a solid proof behind it, uh, and a higher confidence, uh, to say

**[09:17](https://www.youtube.com/watch?v=_cVfz88_j7A&t=557s)** that this is the case. And of course, all of this is configurable, so, uh, in order-- if some mishap happens, we always have a plug over the cases. So yeah.

**[09:31](https://www.youtube.com/watch?v=_cVfz88_j7A&t=571s)** Uh, another-- a good thing that happened from here is that we noticed that certain orders were completely eliminate-- we could eliminate certain orders completely from these two type of drugs, because it may happen that an order does not actually requi-require authorization at all.

**[09:47](https://www.youtube.com/watch?v=_cVfz88_j7A&t=587s)** The drugs are either n-uh, not requiring authorization or are actually authorized from before. So this enabled us no touch on a certain set of orders that we had.

**[09:59](https://www.youtube.com/watch?v=_cVfz88_j7A&t=599s)** Yeah. Uh, this slide gives a big, uh, small overview on how we build the payer rule knowledge base for the NAR cases. So, uh, we had the documents which had this information on a time-wise scale.

**[10:14](https://www.youtube.com/watch?v=_cVfz88_j7A&t=614s)** We built an L-LLM extraction, which uses LLMs, uh, which, uh, is configurable, so we can configure it on different types of documents, and we can perform the extraction, and we can get the drug wise constraint that for this payer, this is the ca-- this is how it will be treated for a period of time.

**[10:36](https://www.youtube.com/watch?v=_cVfz88_j7A&t=636s)** Another thing is that we leverage some historical information. That is, that we know that a certain organization, uh, treats this drug in a certain sort of way, so we store that information and us-use that as well.

**[10:50](https://www.youtube.com/watch?v=_cVfz88_j7A&t=650s)** Apart from this, we also use some regular portal checks to get this information.

**[10:56](https://www.youtube.com/watch?v=_cVfz88_j7A&t=656s)** So yeah. Uh, performing this movement moved our needle forward a bit. So now we had these deterministic checks along with our initial eligibility verification. So whatever were not verifiable were flagged out before, and whatever moved forward, we could determine these statuses for the drugs, and we were able to eliminate some of the orders from here.

**[11:25](https://www.youtube.com/watch?v=_cVfz88_j7A&t=685s)** So now that we've solved for two to- types of drugs, let's move forward.

**[11:34](https://www.youtube.com/watch?v=_cVfz88_j7A&t=694s)** So the next problem that we faced here was that some decisions do actually need clinical reasoning. So, so far, the drugs that we were, uh, we shifted to no touch were the ones where the information was di-directly available or indirectly available via another source.

**[11:52](https://www.youtube.com/watch?v=_cVfz88_j7A&t=712s)** But we did not need to perform any sort of reasoning over here or any sort of question answering. However, for the drugs that are actually auth required, we need to, uh, check whether the patient is actually eligible for them and also sup-- uh, give sort of supportive evidence from where we are answering this inform-- uh, we are

**[12:15](https://www.youtube.com/watch?v=_cVfz88_j7A&t=735s)** giving this information. So in order to do this, we built our third agent, which is the medical necessity agent. So the medical necessity agent answers simple and complex clinical questions per patient, uh, and attaches confidence score to any answer.

**[12:32](https://www.youtube.com/watch?v=_cVfz88_j7A&t=752s)** So we escalate only the ones that actually need a clinician. Uh, so we did a lot of work on this space. We actually have another-- uh, have a publication here as well, which I have mentioned.

**[12:45](https://www.youtube.com/watch?v=_cVfz88_j7A&t=765s)** So how this agent works is that, uh, we have a new order, and for every order, we read three things. So we read the patient notes, we read the policy criteria.

**[12:56](https://www.youtube.com/watch?v=_cVfz88_j7A&t=776s)** So the pol-- uh, policy criteria is basically the criteria that needs to be met in order for this drug to be processed further. Uh, we, uh... From this criteria, we query the patient medical graph, which is a graph of, uh, biomarkers that are extracted for a patient.

**[13:14](https://www.youtube.com/watch?v=_cVfz88_j7A&t=794s)** And we determine wha-what all biomarkers exist and what is the condition of this patient from here. And then we use this thing, these in-- this information and pass it to an LLM to get an answered que-questionnaire with all the supportive and contradictory facts.

**[13:32](https://www.youtube.com/watch?v=_cVfz88_j7A&t=812s)** So, uh, yeah. And, uh, if we have the relevant information or we are able to determine this with a higher confidence, we move this forward. And for the cases we do not have this enough information, uh, we move-- keep that for human escalation.

**[13:51](https://www.youtube.com/watch?v=_cVfz88_j7A&t=831s)** So yeah, uh, this is the next step. Uh, so after, uh, this medical, uh, ne-necessity validation, uh, we moved from, uh, f-the first step where we fetched the data.

**[14:05](https://www.youtube.com/watch?v=_cVfz88_j7A&t=845s)** We did the eligibility verification. We flagged the orders that were not eligible, moved the rest forward, extracted the no auth needed and already authorized letters, uh, got the, got, uh, the cases where we can move that without any human intervention, and then we did the medical necessity evaluation.

**[14:26](https://www.youtube.com/watch?v=_cVfz88_j7A&t=866s)** Uh, whatever was not met was also m-moved to review. So yeah. Finally, we assemble all this information, and then we submit it back to the payers.

**[14:38](https://www.youtube.com/watch?v=_cVfz88_j7A&t=878s)** So this is where our submission agent comes into place. The submission agent is pretty much similar as the EV agent. We have customized integrations for every sort of payer that we have, uh, which is built using an LLM-driven config as well as our repository of tools.

**[14:57](https://www.youtube.com/watch?v=_cVfz88_j7A&t=897s)** So yeah, this is the entire graph, uh, uh, that we got through the entire journey. Uh, so the green part shows the cases that we are going without human touch.

**[15:08](https://www.youtube.com/watch?v=_cVfz88_j7A&t=908s)** So whenever eligibility verification passes, uh, then, uh, en-enough information is found to not-- to prevent the drug from going for further medical ev-- necessity evaluation, then this, uh, medical necessity evaluation and the submission.

**[15:27](https://www.youtube.com/watch?v=_cVfz88_j7A&t=927s)** So yeah. Finally, I'd like to mention that, uh, these agents are also al-although built initially for this case, are being used across multiple workflows. Uh, we have extended the func-functionality to a more general one, uh, where the medical necessity agent can answer que-questions specific to any sort of workflow for the patient.

**[15:52](https://www.youtube.com/watch?v=_cVfz88_j7A&t=952s)** Uh, similarly for the other agents as well.

**[15:56](https://www.youtube.com/watch?v=_cVfz88_j7A&t=956s)** So yeah. Uh, as the conclusion, I would say the no touch is growing on the share of every order. Uh, so we started with deterministic checks, uh, agents only for the rules that-- where what rules can't decide.

**[16:11](https://www.youtube.com/watch?v=_cVfz88_j7A&t=971s)** Uh, we used multi-source of evidence, uh, to beat the single source of evidence to add confidence to our cases. Uh, we added self-healing in order to scale our RPAs.

**[16:24](https://www.youtube.com/watch?v=_cVfz88_j7A&t=984s)** And finally, we added the reasoning layer in order to deal with the cases where actually authri-- uh, auth-authorization is required. So yeah. Thanks for the, uh, yeah, thanks for your time.

**[16:36](https://www.youtube.com/watch?v=_cVfz88_j7A&t=996s)** Uh, yeah. Bye-bye.
