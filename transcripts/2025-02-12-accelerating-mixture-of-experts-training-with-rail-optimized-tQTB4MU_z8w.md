---
title: "Accelerating Mixture of Experts Training With Rail Optimized InfiniBand Networking in Crusoe Cloud"
video_id: "tQTB4MU_z8w"
url: "https://www.youtube.com/watch?v=tQTB4MU_z8w"
upload_date: "2025-02-12"
date_precision: "exact"
duration: "17:45"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2724
---

# Accelerating Mixture of Experts Training With Rail Optimized InfiniBand Networking in Crusoe Cloud

[Watch on YouTube](https://www.youtube.com/watch?v=tQTB4MU_z8w) · uploaded 2025-02-12 · 17:45 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/tQTB4MU_z8w-accelerating-mixture-experts-training-rail))

## Transcript

**[00:00](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=0s)** [upbeat music] Thank you for coming over to our session today.

**[00:16](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=16s)** Lots of really interesting stuff is happening on the AI world these days, right? Uh, with all the recent model developments and the GPU developments, it is really cool to see all the use cases.

**[00:29](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=29s)** Um, however, here I wanna talk now a little bit about the infrastructure and the way how we can support the, the newest models of the GPUs and the newest, um, the newest models, the machine learning models, and how we can help that everything is working smoothly and fast and, and productive.

**[00:51](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=51s)** So my name's Ievgen Vakulenko. I'm a product manager at Crusoe. Uh, my main responsibility is, is the infrastructure, and specifically GPU networking infrastructure, and we are always looking for a way how we can increase the performance of that network because, as we will see later in the presentation, it is really important to do that.

**[01:15](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=75s)** Now, a little bit about the Crusoe. Crusoe is an AI cloud platform which has one, I think, very important mission for all of us. It's to align the future of computing with the future of climate.

**[01:27](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=87s)** There is a really strong demand right now for the computing power. The GPUs are really energy-hungry. There is a lot of investments being done in the data center area, and of course, that puts an additional pressure on the grid and on the energy sources.

**[01:42](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=102s)** What we are trying to do here at Crusoe, we are trying to utilize the stranded energy sources, wasted energy sources, and renewables to power our data centers. We want really to be able to make sure that every time when you train your model, every time when you're using GPU for inference, you're not causing any negative impact on

**[02:04](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=124s)** the climate. Now, uh, whenever we are building the cloud, right, the AI cloud, we are building it based on three important pillars. First of all, there is a high-performance pillar.

**[02:18](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=138s)** Uh, as the customers are buying our services and procuring, you know, the GPU times and training their models, we have to ensure that all the infrastructure is optimized for this training.

**[02:30](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=150s)** Every time when it's not optimized, every time when there is a delay or a glitch or any sort of outage or simply not that great performance, it causes the direct impact on the customer's bottom line, it causes a direct impact on the time to train, and kinda raises the cost to train the model.

**[02:49](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=169s)** Now, the second one, which I think is very important for everybody around here, is the easy to use. Uh, we want really to separate ourselves from the general purpose clouds.

**[03:00](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=180s)** Uh, we do know all of them. The hyperscalers are building the great infrastructure and are trying to support each and every use case the customers might have for the cloud computing.

**[03:11](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=191s)** However, in our case, we really want to focus on the experience of the AI engineer, so we want to make sure that we are providing a simpler user interface that allows developers to spin up the compute resources, to deploy the models, to train them, to use them to inf-- for inference, and, and so on.

**[03:31](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=211s)** Uh, all the underlying complexity of the infrastructure is being hidden by us, and I believe that's our job to make sure that that is-- that stays the case. And now, as I mentioned, we are-- as I mentioned before, we are climate-aligned, which means, uh, we as a company really aiming to power one hundred percent of our data

**[03:53](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=233s)** centers with the renewable wasted energy sources, with some, some, some form of stranded energy sources to ensure that we are, uh, we are being net zero emission, net new zero emissions from the carbon perspective.

**[04:10](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=250s)** We have a big story around that. Feel free to check it on our website or come over to our booth on the, on the show floor, and the team will happy to talk about that.

**[04:20](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=260s)** Now, where are we present right now? We have a number of the data centers located across the US. Uh, as you see, three of them in the continental United States, and they are generally located close to the energy sources I was mentioning before.

**[04:39](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=279s)** So we have the one in Texas, we have, uh, the one in the northern central part of the country, and on the east. We are also building right now one big data center in Iceland that will be powered by the geothermal energy.

**[04:54](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=294s)** I mean, again, a way-- amazing way to use the stranded energy sources or the renewables to power the data center. We are trying to follow that model, hence we are placing our data centers strategically.

**[05:08](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=308s)** The placement of the data center in Iceland, though, will be also very important for our EMEA customers, given the latency and the, and the con- general connectivity to the Europe.

**[05:18](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=318s)** That is something I think, uh, might be helpful for them as well.

**[05:25](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=325s)** Now, what is our platform, right? I say Crusoe Cloud, but generally, whenever we are talking about any cloud, we are talking about three general types of the products. First and foremost, we have the compute.

**[05:39](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=339s)** We are offering the VMs with, uh, with GPUs attached to them. So every time when customer wants to spin up-- w-when customer wants to get access to the GPUs, they're able to get it through the VM.

**[05:51](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=351s)** They can get a bunch of VM connected together and use them as a one single training cluster. We also offer CPU instances for any potential data preprocessing or any general purpose compute tasks you might have for the data preparation, for the offload.

**[06:10](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=370s)** W-whatever you have. Uh, from the storage perspective, we are offering ephemeral and persistent disks on the node, so those are delivered from the NVMe on the local server where your VMs are being placed.

**[06:24](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=384s)** We also have the persistent block storage solution available for our customers, and we are working on providing and delivering the managed file system, the network file systems for the customers.

**[06:37](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=397s)** On the networking side, of course, more traditional, more typical VPC networking. That's the network, sometimes we call it front-end network, that is used to deliver the customer traffic from the internet or from the customer environment, wherever the customer might have the data sources, to deliver that towards the VM.

**[06:58](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=418s)** So that's your kinda main connectivity, uh, path to the outside world. Now, uh, we do offer a number of the additional services on that. That's not simply connectivity. We also have the firewalls.

**[07:11](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=431s)** We will be offering the load balancers soon. But generally, we are trying to follow more traditional paths for the VPC networking and, and the requirements the customers usually have there.

**[07:22](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=442s)** Now, what is more interesting and what we will be talking a little bit later today in greater details is our rail-optimized InfiniBand cluster networking. So for those of you who don't know, typically cust-- Typically providers, the GPU providers are separating their network.

**[07:40](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=460s)** They have the front-end network, which is used for general purpose traffic, but then all the communication between the GPUs is happening on the standalone separate network that is, uh, really high performance, low latency, and high bandwidth, and the whole topology is optimized for the GPU-to-GPU communication.

**[08:00](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=480s)** Uh, now last but not least, the user experience, as I mentioned before, we are-- Our main customers, our main persona, the people who are using Cru-Cru-Crusoe Cloud are the AI developers and machine learning engineers, so we wanna make sure they have what they need in order, you know, to be successful and not to think too much about

**[08:22](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=502s)** infrastructure. We also offer CLI, we have APIs, we have GUI, so everything can be automated. Everything can be, can be consumed and configured in the way you like it more.

**[08:35](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=515s)** Uh, we do have a, a lot of customers already, and it was very fun for me to see on the floor that some of them are there and some of them are talking about their solutions.

**[08:46](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=526s)** Probably this is the first time in my life whenever I'm attending a conference and standing at the booth, I don't have to compete with all the people around us.

**[08:57](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=537s)** So we do see all the companies that are presenting their solutions right now as our partner, partners. We do partner with a bunch of them already. We have the Together AI here.

**[09:08](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=548s)** We have the, uh, Boson AI, and all of them are using our infrastructure for different purposes. So Together AI, for example, they're really into using Crusoe infrastructure for the ML training, for the fine-tuning their models, and some-sometimes for inference.

**[09:25](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=565s)** The C.ai is, uh, they're trai-- They're using our compute infrastructure to train the new foundational models. This is really great. I mean, if you're the customer of Together AI, for example, or Codeium or whatnot, it is likely that you have been somehow exposed to the Crusoe infrastructure.

**[09:46](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=586s)** Now, the distributed training has a very specific set of problems or issues, right? There is a compute part of it when the computation is being done on the GPUs.

**[10:00](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=600s)** But since we're talking about a distributed training, which means there are a lot of GPUs, at certain stages, whenever there is a, uh, whenever there is a, a training step being completed, all the GPUs have to exchange the information, have to exchange the data that they calculated on their own.

**[10:19](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=619s)** This is typically done through the all-reduce or, or all, all, all get, uh, um, through the all-reduce process and, and the protocols, and it contains the forward path, the backward path, but then the networking part takes, without any optimization, about twenty-five, thirty percent of the netwo- of the time, of the training time.

**[10:42](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=642s)** Now, this is the time where- when your GPUs are staying idle. They're not being able to compute anything because they have to wait for all the information to be gathered, uh, together.

**[10:56](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=656s)** This is kinda a bad thing for everybody, right? This is bad thing for the customers because they still pay for that infrastructure. They still have to wait. It delays the, the mode-model training, but it also bad for us because we have the infrastructure that is not being performant enough.

**[11:13](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=673s)** There are a couple of tricks we can do. First of all, the computation and communication overlap allows you to start the network exchange or the data, data exchange when the computation is still ongoing.

**[11:26](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=686s)** But even with that, when we were working with the customers, we saw just the reduction, uh, of about ten percent, so about twenty-five percent of the training time was still spent on the network.

**[11:40](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=700s)** Me as a product manager on the infrastructure side are constantly being asked like, "How can we reduce that? How can we use the network as much as possible and re-reduce that gap?"

**[11:52](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=712s)** So we, we have been looking into that, and we were trying to figure out what would be the right cluster networking topology. How can we make sure that our data fabric that is used for connecting the GPUs is being fully optimized and is being, uh, is able to provide the bandwidth needed and the latency needed?

**[12:12](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=732s)** The standard fat tree, those of you who have been working in the data center infrastructure before, that is something that we were traditionally doing for years. That's a great way to build

**[12:24](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=744s)** A scalable, maybe non-blocking fabric, right? But there are a bunch of issues with that. First of all, if we will be connecting our servers that are shown below to a single leaf, that introduces the single choke point as well as the single fault domain, right?

**[12:41](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=761s)** If we are losing the leaf, we are losing all the GPUs that are connected to that leaf. Now, what else we were thinking about is like, look, we have that switch.

**[12:54](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=774s)** We, we have that switch. Sorry, what is it? The time? Yes. Okay. So we have that switch that can be used for the backend traffic propagation, and why don't we use that switch for, from the bandwidth perspective and kinda, you know, have an additional path?

**[13:12](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=792s)** Let me just use the simple two-node, uh, example to explain the topology and to explain how we are using it. So first of all, whenever we have the GPUs that want to communicate within one server, they can use their embedded NVLink, NVSwitch, and that provides a good communication.

**[13:30](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=810s)** They don't have to go to the outside fabric anywhere and, and whatnot. Now, whenever we have the data communication between the GPUs on the different nodes, if they collect, if they are connected to the single leaf, that's something we call one single rail.

**[13:47](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=827s)** That means that the traffic communication will be passing through the, uh, through the one single leaf. Just one hop away, and you will get the, to the destination. Now, what is interesting here is when we want to talk to the different rails, right?

**[14:01](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=841s)** We have to go all the way to the spine, and that introduces the additional hop. Besides the bandwidth saturation problems, that may lead to the additional latency, which will be really important for all, for your, uh, all-reduce,

**[14:18](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=858s)** all-reduce operations. But luckily for us, Nvidia with the recent version of NCCL introduced the feature called PXN, which allows you to use the internal NVSwitch inside the host to communicate across the rail.

**[14:34](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=874s)** So whenever we want to have the GPU zero to communicate with the GPU eight on the another host, we can use an, an internal switch to do the traffic hop between the GPUs and then send it to the leaf where it is connected to.

**[14:48](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=888s)** So it still allow us to use one single hop and have access across the different rails of the GPUs. Now, we did some NCCL test results, uh, and we saw quite a significant improvement, 50% for the small messages and 50% of the large messages.

**[15:08](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=908s)** Now, those numbers here are, of course, for the smaller, uh, for the smaller messages are about latency. For larger ones, we care more about bandwidth because latency tends to stand, to stay roughly the same.

**[15:21](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=921s)** Uh, those numbers are great, right? Everyone, everybody would love them, but not the customers, and it does make sense because those numbers are synthetic and more are showing you the workload that is applied to your network.

**[15:35](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=935s)** What customers care about is the time to train the particular model. So we use the Sparse Mixture of Experts as an example and, uh, I mean, I'm not going to dive into the details how, how it works, but essentially, the sparse network, uh, the, the Sparse Mixture of Experts shows you, gives you a different layers of the

**[15:57](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=957s)** experts and routes the traffic between them. Whenever you are deploying that on the re- really large GPU cluster, that makes, uh, that creates a ton of traffic. Like, all the GPUs have to send the traffic to each other.

**[16:12](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=972s)** They have to exchange the information. The workload on the network is pretty significant. So we use the Mixtral model, the open source, uh, Sparse Mixture of Experts, uh, which is contained of eight feed forward blocks, eight, seven billions of parameters, and we use the fine-tuning to use this model to fine-tune it on 240 H100

**[16:37](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=997s)** GPUs. And we did a quite significant, we saw a quite significant improvement when we had the PXN enabled and without it. The 14% of improvement is something that can be directly connected to the time to train the model, that can be con- directly connected to cost of train the model, and that is something that everybody really, uh,

**[16:59](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=1019s)** really got excited. I definitely got excited and, and our customers as well because that shows them some real value numbers they can get with the model. Now, that was it from my side.

**[17:10](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=1030s)** Sorry for, uh, going through that. It's so fast. It's a very, you know, large topic. It's, it's hard to talk about that, but I'm happy to answer all the additional questions, anything you guys might have. [upbeat music]

**[17:41](https://www.youtube.com/watch?v=tQTB4MU_z8w&t=1061s)** Thank you.
