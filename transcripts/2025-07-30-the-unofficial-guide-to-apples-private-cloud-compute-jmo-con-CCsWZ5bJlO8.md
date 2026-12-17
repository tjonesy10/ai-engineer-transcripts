---
title: "The Unofficial Guide to Apple’s Private Cloud Compute - Jmo, CONFSEC"
video_id: "CCsWZ5bJlO8"
url: "https://www.youtube.com/watch?v=CCsWZ5bJlO8"
upload_date: "2025-07-30"
date_precision: "exact"
duration: "20:36"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3958
---

# The Unofficial Guide to Apple’s Private Cloud Compute - Jmo, CONFSEC

[Watch on YouTube](https://www.youtube.com/watch?v=CCsWZ5bJlO8) · uploaded 2025-07-30 · 20:36 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/CCsWZ5bJlO8-unofficial-guide-apples-private-cloud-compute))

## Transcript

**[00:00](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=0s)** [upbeat music] So we're gonna talk about Apple's Private Cloud Compute.

**[00:16](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=16s)** This is an unofficial guide. Uh, I don't work at Apple. We'll talk about it, um, in a sec. But so, um, this is my background. My PhD in bio-- uh, in data science, biomedical informatics.

**[00:28](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=28s)** I've sold two companies, one in AI and, uh, data, one in cybersecurity and infrastructure. I'm at South Park Commons. I'm building a company called Confident Security, which we'll get to at the end.

**[00:37](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=37s)** Um, but again, disclaimer, put this-- I'm not an Apple employee. I'm not speaking on their behalf. Everything I've gleaned is from public sources. And hopefully, what we'll learn today is some tools that we can use ourselves.

**[00:47](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=47s)** There's really six key components are-- and some approaches to ensure privacy, and privacy and security are very related, not perfectly overlapping, but related. So, um, before I get there, I know that we're in the security track, but I wanna motivate why you might care about privacy.

**[01:02](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=62s)** Not everyone believes that you should have privacy. Uh, so let me just give some, give some examples. This year, DeepSeek leaked a hundred mil-- uh, a million sensitive records of chat logs, and you might say to yourself, like, "Well, that's DeepSeek.

**[01:17](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=77s)** Everyone knew that was gonna happen." Um, but, uh, before, before I show you the next piece, I wanna poll the audience. How many here care about privacy?

**[01:26](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=86s)** All right. How many of us use ChatGPT?

**[01:31](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=91s)** All right. How many consider ChatGPT to be private? Okay, good. Um- [laughs] How many use the ChatGPT private mode?

**[01:40](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=100s)** Uh, and then how many use the API but with zero data retention, kind of like the default setting? Okay, great. Well, as of yesterday, uh, OpenAI has to retain everything, uh, anyway, whether or not you flagged it as private or not.

**[01:54](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=114s)** Uh, and I don't wanna get into the comments of why they have to do that, but the point is, is that, uh, they have the capability of retaining your private chats that you can flag on the UI as private, other things.

**[02:06](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=126s)** And, uh, obviously, being forced to do that's not great, but this is why we should all care about privacy.

**[02:13](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=133s)** So Apple doesn't want to have these headlines, uh, 'cause their-- one of their major value props is privacy. So let's talk a little bit about the problems that Apple solved and then how we might use it.

**[02:25](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=145s)** So fundamentally, AI requires more compute than a phone, uh, but every-- obviously, they wanna bundle AI into their phones. Privacy is a major selling point. Any time you give up private data to something remote, you're inherently reducing your privacy, right?

**[02:38](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=158s)** Any time I give you my data, uh, it's not as private as it was the second before. So the question i-- that Apple is trying to answer in, in their PCC system, which is now available on all of our iPhones and used for inference, is:

**[02:49](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=169s)** How do you get remote compute while remaining private? And the simple way to do that would be to buy all of the iPhones, H100s, pair them in the cloud.

**[02:56](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=176s)** You get your own H100, boom. But obviously, AI is even more expensive, so, uh, that's not gonna work. So they actually need some approach, which is: How do you get rem-remote compute while remaining private and cheap?

**[03:09](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=189s)** Uh, otherwise it doesn't work. So I'm gonna kind of frame the problem this way. You've got an iPhone. You've got an untrusted remote server. You can't see inside of it.

**[03:17](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=197s)** It's a black box. Once you give them your data, you have no idea what happens inside. And what Apple does is tries to make it not a black box, so that the iPhone has some control of what happens to the data inside Apple's remote servers.

**[03:31](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=211s)** Uh, and then hopefully that this trusted remote service is also hard to hack. So for the remainder of the talk, and, uh, we're not gonna be able to get into all of it in sixteen minutes, uh, but we're gonna talk about Apple's PCC requirements that they set up, and I'll review a conceptual architecture about how they meet

**[03:47](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=227s)** those requirements. Then we'll go into two specific components of the six, because I don't have time to go through all six, and you'll be bored by that point. Uh, and then talk about some, some pros and cons of Apple's thing and how we might use some of those components ourselves.

**[04:02](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=242s)** So there are five key requirements to Apple's Private Cloud Compute that they're trying to meet when they design the system. The first one is stateless computation. This is essentially the guarantee that when Apple receives your data, it's only used to satisfy the request and cannot be used.

**[04:16](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=256s)** It's impossible to use it for anything else. You can't log it, anything like that. Um, the second thing is enforceable guarantees. That this-- notion that the code-- everything's enforced with code, not by some sort of policy.

**[04:28](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=268s)** Not, I shouldn't SSH to the instance, but I can SSH to the instances. No, there's no SSH on the instance. You can't SSH to it. Um, you don't wanna save things?

**[04:37](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=277s)** Well, don't have a disk, right? So these are what they call enforceable guarantees, not just policies. The third principle or requirement is non-targetability. That means that if you wanted to hack my data on PCC, you'd have to target everyone and sift through all of it, rather than having some easy way to find just me.

**[04:57](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=297s)** No privileged runtime access. I just briefly touched on it earlier, but essentially there's no way to bypass these restrictions in production.

**[05:06](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=306s)** Um, and then the final one and the most important one is verifiable transparency. Verifiable transparency essentially says we can prove that all of the above items are true. Great.

**[05:19](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=319s)** So let's talk about, again, this is a little more bigger representation of the black box. Um, in a classic, you know, kind of remote system, you have some sort of auth service, and then we have an AI engine.

**[05:30](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=330s)** And in this AI engine, you have some SRE who can access it and some disk that you can write to it. But again, the iPhone doesn't know, uh, what it's sending its data to.

**[05:38](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=338s)** But this is fundamentally. So let's see how we can change this to, uh, get to some of these at a conceptual level. So the first thing that Apple does is it adds an anonymizer.

**[05:51](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=351s)** And, uh, this anonymizer is the first part of two parts of non-targetability. But ideally, right, Apple can't tell who the data's coming from, so it would be harder for an attacker to come and, like, fish out my sp-- particular set of data.

**[06:07](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=367s)** Um- If, but if you're astute looking at this, there's still auth behind the anonymizer, and so the iPhone provides some sort of auth credentials, and those auth credentials are obviously tied to the user.

**[06:16](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=376s)** So the second thing that Apple does is separates auth. Um, and conceptually, you think of this as if you're going to the arcade, uh, and you wanna go spend your money on arcade machines.

**[06:25](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=385s)** You first put your money into the coin machine, you get some coins out. These coins are anonymous. Now you can go to the machine and no one knows, uh, what machines you spent your money on.

**[06:34](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=394s)** That's essentially what happens here. It's called blind signatures. We're not gonna have time to get into it today, but that's what happens. So now the iPhone is making an anonymous request, going through an anonymizer that's taking everyone's...

**[06:46](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=406s)** It's kind of like Tor. It's like laundering everyone's data, uh, so that if someone were to access the system internally, they wouldn't know who it's coming from. So that gets us non-targetability.

**[06:58](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=418s)** The second thing that Apple does is it changes the set of requests that are happening. The first thing it does is before it sends its data, it says, "What are you running?"

**[07:06](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=426s)** Uh, and if the AI engine replies with, "I'm running this and only this," the iPhone might say, "Okay, I trust that. Uh, and if that remains true, then you can run this, this AI on the data that I'm submitting."

**[07:19](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=439s)** Um, this is where-- how they achieve verifiable transparency. There's a little more subtlety to that, which we are going to get into. Um, but it's essentially the iPhone says, "I trust the code that you're running.

**[07:28](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=448s)** You can only decrypt my data if you're still running that code." So the iPhone can verify what they're doing. The next thing, no privileged runtime access. That was easy.

**[07:36](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=456s)** Just get rid of the sshd, make it no way of accessing those machines. Uh, enforceable guarantees, get rid of the disk. We talked about that. And then stateless computation, again, with no disk, no access.

**[07:48](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=468s)** There's nothing to do with the data other than respond to the iPhone. Um, and since the iPhone verified the code that was running on this machine, it knows it's not being logged anywhere before it gives them the data.

**[07:59](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=479s)** Okay. So they achieve those five guarantees that I talked about here using six technical components, and again, we're gonna go into two of them. Um, but I'll describe them all very briefly.

**[08:13](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=493s)** Oblivious HTTP is a spec developed by Cloudflare and Apple and others that allows you to essentially make anonymous requests using a third party to, uh, use-- launder your request through this third party.

**[08:26](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=506s)** So all of their requests that goes to Apple's Private Cloud Compute first goes through Cloudflare. So when Apple receives it, it only knows that it came from Cloudflare, not from an individual user's IP address.

**[08:36](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=516s)** The second thing that they use is blind signatures. Blind signatures is that arcade analogy that I gave you, but it essentially is a way to auth separately and then verify that you're bearing true authentication, but you can't link it to your identity.

**[08:50](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=530s)** And again, we don't have time to go into that, but if you want to look it up, it's a formal spec as well. There's lots of packages and open source libraries that let you to use that.

**[08:58](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=538s)** Third component is the Secure Enclave. Um, this is an equivalent we have in, in our world that if we're not programming on Apple is TPMs, if you've heard of that.

**[09:07](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=547s)** But they're essentially a place, a separate piece of hardware where the private keys are kept, and that makes a guarantee that those keys can never be removed from the hardware.

**[09:17](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=557s)** That's really important, um, because you don't want the keys to be given away that does all of these. All of the interactions that this is doing is with keys that they prove who they are.

**[09:28](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=568s)** If they could move it and have some third party hold it, then it wouldn't be trusted, right? You could essentially fake everyone out that you are an official AI engine, but actually you're somewhere else.

**[09:37](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=577s)** So the Secure Enclave helps with that. Again, won't be getting into those. We're gonna get into these two. Uh, the last one is secure boot and hardened operating system.

**[09:45](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=585s)** This is like a standard technique, um, but it's essentially they run a very limited version of iOS, um, that makes it very difficult to hack or modify. Um, everything has to be signed, just like every...

**[09:55](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=595s)** If you've done an iOS now, app now, you have to do signatures, but theirs is like even crazier. Um, okay. So the ones we're gonna talk about are remote attestation.

**[10:05](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=605s)** That was this flow I talked about here. Um, great. And then, uh, the other one is the transparency log. It's, the transparency log is a record of all of the software that Apple's deploying on their private nodes so that you can go and verify what's on the record is actually what's being sent to you during the attestation.

**[10:23](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=623s)** Okay, so let's talk about remote attestation very briefly.

**[10:28](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=628s)** Uh, and I'm gonna talk about it abstractly, not with iPhones. So you have some client, and the client says, "What are you running?" Uh, and the server replies with two things, a set of signed claims and then a public key.

**[10:40](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=640s)** And the signed claims essentially say, "I'm on genuine hardware. Uh, I'm running a genuine GPU. Uh, I am running this set of software. I use this bootloader. I use this version of Linux."

**[10:53](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=653s)** And then the client gets to look at those claims and decide whether it trusts that version. Uh, right? It might be like, "Oh, I only trust this version of the Linux kernel and above."

**[11:03](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=663s)** Um, or, "I only trust that it's been signed by Apple." Uh, and if so, it can use this public key that comes across to encrypt data that is later sent to the server.

**[11:16](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=676s)** Uh, and this is really important, which is this public key and these claims are tied together. So during later interactions with the server, the client will encrypt using the public key and the signed claims, and the server will only be able to decrypt if it is still matching those signed claims.

**[11:32](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=692s)** There's a whole bunch of cryptography that makes this possible, and a bunch of certificate chains, and a bunch of like trust in vendors, but that's the fundamental idea. And this is what is letting you change that black box to something that's a little more translucent, right?

**[11:45](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=705s)** Not just throwing it over the wall. You can kind of see what's going on inside.

**[11:50](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=710s)** Okay. The second thing is the transparency log. Transparency log is actually very simple conceptually. It's just a database with records for each software release, any-- or each component in a software release, signed by a particular person.

**[12:04](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=724s)** Um, so for example, in this record, Bob added- This binary or piece of, like, compiled source code, uh, and this is the hash of that binary on November 1st of '24.

**[12:16](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=736s)** And then, uh, that's it. It's just a declaration that this binary was signed by Bob. Uh, why does that matter? Why would you care about this? Well, first of all, um, reviewers can go through and offline look at these binaries that are made publicly available and verify their behavior.

**[12:36](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=756s)** And so then when you get a remote attestation and it- the remote attestation says this hash of this binary is there, you can be like, "Oh yeah, I've already checked this binary.

**[12:43](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=763s)** I believe that it's doing the right thing." Um, the second thing-- So that's what I said the second point, which is you can check the remote attestations match what's in the log.

**[12:52](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=772s)** And then finally, if you see an attestation that's not on the log, you know the whole system's been compromised because if, if it's not on the log, definitely someone is, like, doing some sort of shenanigans, right?

**[13:02](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=782s)** They might have, like, hijacked your connection, whatever. Um, and it's just because, like, a limited set of people can write to this log and there's no way to modify the log, right?

**[13:11](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=791s)** It's append only. It uses, like, a Merkle tree so that you can't change the contents. Um, great.

**[13:19](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=799s)** So that is the transparency log. Um, so let me tell you how this all comes together, right? So remote attestation is this flow. Again, uh, the iPhone first through the anonymizer requests a remote attestation package, uh, and then says, "Well, if I believe that remote attestation package, I trust the contents that is running on the server, I

**[13:40](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=820s)** can then send my data," and I phrase this as try to decrypt the data and run the AI. Again, if the attestation changed, the AI engine would not be able to decrypt the data, right?

**[13:50](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=830s)** So that's the most important part, right? It says, "I'm running this thing. Trust me." And it says, "I trust you." Okay, great. Encrypt it. And it can only decrypt it as long as it's still running the exact thing I said I trusted.

**[14:01](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=841s)** And the second item we talked about is the transparency log, which is check if the attested claims match the transparency log, and this transparency log we talked about. So on here, Apple is writing a lot, a lot of software onto the log and then essentially saying, uh, "Trust what's on the log.

**[14:17](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=857s)** You can verify it offline. And then when the attestation claims come in, just double-check that they do indeed match."

**[14:25](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=865s)** Um, okay. And then I, I don't have time to get into all of these, um, but, uh, here are some of the other items that we talked about. The blind signatures, the Oblivious HTTP is the anonymizer.

**[14:38](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=878s)** Blind signatures are the way they do the auth. Um, and then of course, uh, over here we have the Secure Enclave. I kind of put that outside of the AI engine.

**[14:47](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=887s)** They're, they're separate pieces of hardware. And then the hardening is just this little lock, but, you know, we don't have time to get into it. Um, and, uh, that's kind of at a very conceptual level.

**[14:59](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=899s)** Like, you could essentially do a PhD on each of these, um, how Apple's PCC works.

**[15:06](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=906s)** So what are the gaps? What are the downsides? Well, first you have to put all of your trust in Apple still, right? On the bright side, like, Apple runs their whole supply chain.

**[15:15](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=915s)** They verify the nodes when they get them at their data center. They actually reassign them, uh, what's called, what's called Data Center Identity Keys or something like that, DCIKs.

**[15:25](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=925s)** Um, but there's no guarantee that Apple doesn't share the certs with anyone, uh, or insecurely generate them or set the private key to one everywhere. Now, I, I think they are trying to do their best effort, but you, you still have to trust-- You've shifted the trust now into, like, Apple's behavior rather than the hardware.

**[15:43](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=943s)** Um, but anyhow. And then they're only available on Apple devices for consumer use, uh, on official apps. Maybe at some point they'll make PCC available to everyone else, uh, but not yet.

**[15:55](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=955s)** So what trade-offs does Apple PCC make? Um, they're limited by latencies to Apple data centers. So, um, they do have local models first that they try and use, um, but if those local models aren't adequate, they'll send them to data centers.

**[16:09](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=969s)** Um, as we start to do, like, real-time voice and other things, uh, this is a little more latencies, uh, like adds a lot more latency to the system. Um, the compute costs are higher.

**[16:20](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=980s)** They're doing a lot more encryption. There's like... I didn't-- I mean, you're not seeing it, but there's like six layers of encryption before it even gets to that node that actually, that actually makes it happen.

**[16:28](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=988s)** So you're spending a little more compute there. Like I, I told you, no custom models, no fine-tuning. The client libraries are very complicated. Um, the client having to orchestrate all of these requests, this transparency log, this auth, that's way more complicated than a simple HTTP request, which kind of sucks.

**[16:47](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1007s)** Um, and what if your iPhone goes down after it's authenticated and then it loses all the authentication keys? Like, you've essentially, like, lost all of your state, right? So it's a lot more stateful.

**[16:59](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1019s)** Um, operationally complex. You can't SSH into the machine and there's no logging. So that's difficult. Uh, not everyone would sign up for that. Um, you can't do any usage tracking.

**[17:10](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1030s)** If you could do usage tracking, then you'd be identified, right? And so Apple can't, like, parcel out, you know, you get two thousand tokens. They do do some fraud and abuse tracking at a very gross level, but, um, if you wanted to use this and maybe pass on your costs-- a similar architecture and pass on your costs

**[17:27](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1047s)** to the customer, you wouldn't be able to know which customer was doing what, right? Um, and then not open to third-party developers. Okay. What can I learn from this?

**[17:37](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1057s)** I gave you the list of six that Apple uses, and here's what's available in our world if you're not developing on Apple silicon and an Apple hardware. You still have Oblivious HTTP and blind signatures.

**[17:47](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1067s)** There are libraries to do that. So we don't have secure enclaves, but we have TPMs. Uh, almost all Intel and AMD hardware now has TPMs. And then in the cloud environment, they have virtual TPMs, uh, that provide the same behavior as a TPM.

**[18:00](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1080s)** And again, that, that's where you put a bunch of your private keys that are tied to that public key that I talked about. These are available for us, secure boot and hardened operating system.

**[18:10](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1090s)** Um- remote attestation is kind of available. It's kind of tied to the TPM. There aren't great standards yet, um, but there is a little bit of work there. Transparency log, there are two open ones.

**[18:23](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1103s)** One's called Sigsum, the other one is called Sigstore, if you've heard of them. If not, um... [lips smack]

**[18:30](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1110s)** And then confidential VMs are just becoming available on cloud providers with GPUs. So confidential computing has been around for a while, uh, but now you also have to have confidential H100s.

**[18:41](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1121s)** And only H100s support, and H200s support confidentiality. What that means is that their memory is encrypted, so if you were to physically go up to the H100 and, like, try to look at its RAM, you wouldn't be able to see what's going on there or figure out what's going on there.

**[18:55](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1135s)** And then finally, what we have that Apple doesn't have is we have open source and we have reproducible builds. We have the ability to link the source code to the binaries.

**[19:02](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1142s)** Uh, and so we can have s- security researchers look at the source code as well as, you know, black box test the binaries and develop confidence in what the server might be running. [lips smack]

**[19:13](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1153s)** All right, what's next? Okay. So Apple has set the standard for private AI and the market is definitely following. Um, it-- That was in June of 2024. It wasn't actually released until October of 2024.

**[19:25](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1165s)** Azure OpenAI-- or sorry, Azure AI, not Azure OpenAI, is doing private inferencing starting as of September. They're still in private preview. And then about a month ago, Meta of all companies, I guess I'm recorded, Meta of all these great companies, uh, also added, uh, Private Processing, which i- if you read their blog post, it's like they copy

**[19:44](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1184s)** and pasted this. Maybe they used Llama to rewrite it, um, into their language, but it's essentially identical, which is great for a- all of us thinking about privacy. Um, and sure, I'm sure, uh, WhatsApp also doesn't want those, like, press releases like I showed earlier.

**[19:58](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1198s)** Um, so I'll just close by saying we're building the same thing, uh, but for everyone else. If you're not on Apple or you're not in WhatsApp, we have it.

**[20:05](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1205s)** Uh, it's called, uh, Confident Security. Um, and if you'd like to talk more, let me know. By the way, this is an anti-AI shirt, uh, which means that if you take pictures of me, it will confuse all the facial recognition stuff.

**[20:18](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1218s)** We have others. If you have some cool questions and wanna talk afterward, if he deems it worthy, I will give you an anti-AI shirt. We also have some other privacy-based swag in the back, so come hit me up.

**[20:29](https://www.youtube.com/watch?v=CCsWZ5bJlO8&t=1229s)** Thanks, everyone. [upbeat music]
