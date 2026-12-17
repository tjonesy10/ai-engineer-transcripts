---
title: "Build, Evaluate and Deploy a RAG-Based Retail Copilot with Azure AI: Cedric Vidal and David Smith"
video_id: "T60Tj25J4Zw"
url: "https://www.youtube.com/watch?v=T60Tj25J4Zw"
upload_date: "2025-02-06"
date_precision: "exact"
duration: "1:57:58"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 18395
---

# Build, Evaluate and Deploy a RAG-Based Retail Copilot with Azure AI: Cedric Vidal and David Smith

[Watch on YouTube](https://www.youtube.com/watch?v=T60Tj25J4Zw) · uploaded 2025-02-06 · 1:57:58 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/T60Tj25J4Zw-build-evaluate-deploy-rag-based-retail-copilot))

## Transcript

**[00:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=0s)** [upbeat music] Uh, this is the workshop on developing a production-level RAG workflow.

**[00:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=20s)** So you're in the right place if you wanna learn how to build the backend for a chat application that works also off of OpenAI, and builds its answers based on information, uh, that we draw from databases and vector databases.

**[00:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=33s)** We'll see all about that in this presentation today. My name is David Smith. Uh, I'm a principal AI advocate at Microsoft. I've been with Microsoft for about eight years now, uh, after my startup was acquired, uh, back in the big data space, and I've been at Microsoft ever since.

**[00:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=51s)** Um, my background is in data science. I also do a lot of work as, as a statistician, uh, and these days I'm a specialist in AI engineering. And I have with me today, uh, two other members, uh, from Microsoft that are also specialists in AI engineering.

**[01:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=65s)** Uh, first of all I'll introduce Cedric Vidal, who's on my team in AI advocacy. If you wouldn't mind, introduce yourself, Cedric.

**[01:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=71s)** Hello, everyone. Uh, so, uh, like David said, I'm, uh, Cedric Vidal. I'm a principal AI advocate at Microsoft, um, and, uh, I have a background in, uh, AI, self-driving cars, um, um, software design architectures, um, um, everything in between.

**[01:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=89s)** Uh, I've been working in the space for twenty years, um, and, uh, today I'm gonna help, uh, David, uh, with the, the workshop. Um, welcome everyone.

**[01:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=98s)** Uh, thank you, Cedric. And we've also got, uh, Miguel Martinez, uh, come all the way from Houston. Uh, he's a technical specialist at Microsoft. Miguel, tell the, the crowd a little bit about yourself.

**[01:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=108s)** Absolutely. Hello, everyone. Welcome today. My name is Miguel Martinez. I am a senior technical specialist for data and AI at Microsoft. So a lot of our clients, you know, this can be startups, businesses, they hear about OpenAI and ChatGPT and all of those things, so they think about, "Well, how can I actually use it for my business?

**[02:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=129s)** How can I use those tools to drive business value?" And that's where me and my team come in, and we help all of our clients develop some new solutions to drive that value.

**[02:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=140s)** All right. Well, Cedric and Miguel will be here, uh, for the next two hours helping you as you go through this workshop, so they'll be wandering around if you guys wanna head out.

**[02:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=148s)** And if you need any help during the workshop, raise your hand, and one of the three of us will come up and help you. So thanks, guys. All right.

**[02:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=155s)** Let's jump right in. If you would like to get started, um, you can use that URL on your screen right there. Just pop up a browser on your laptop.

**[02:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=163s)** Uh, I'll give you more information about what's going on when you get there, but, um, you should be able to follow along and get started if you like. Now,

**[02:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=173s)** to participate in this workshop, it is going to be hands-on, so you will need to have your own laptop, and I can see, uh, looks like everybody does have their own laptop.

**[03:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=181s)** That's great. This is not something you'll be able to do, uh, on your phone or on a tablet, uh, because there's lots of, uh, lots of work that we'll be going through as we work through a GitHub repository.

**[03:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=190s)** And that is the second thing that you'll need to have to participate in this workshop, is a GitHub account. Um, if you don't yet have a GitHub account, uh, please go ahead now to [REDACTED:url] and create yourself a brand-new account.

**[03:26](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=206s)** Uh, we'll be using the GitHub Codespaces feature, uh, to provide our development environments, but the free GitHub Codespaces is more than sufficient for the work that we'll be doing, uh, here today.

**[03:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=218s)** We are going to be building an application in the Azure cloud, but you do not need to have an Azure account for this workshop. Uh, we're gonna provide you with a login to an Azure account, and we will have already set up all the resources that you need to work with this application.

**[03:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=235s)** And that specifically is things like, uh, Azure AI Search, the vector database. Cosmos DB, uh, the database which we're gonna be using for our customer information. Uh, connections to OpenAI, which we're gonna be using for our LLM, and various other resources and tools that we'll be using in Azure.

**[04:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=254s)** You can do all of this on your own, um, if you do have your own Azure account and are willing to spend a few dollars in credits, uh, to run the resources for a few hours, uh, for this resource.

**[04:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=264s)** By the end of this workshop, you will ha-have, excuse me, you will have, um, all of the information, code, data, and everything you need to recreate everything that I show you here today.

**[04:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=275s)** Uh, one of the first things that we will do, in fact, is to clone, uh, to fork, in fact, a repository into your own GitHub account, and everything you need, uh, will be right there in there.

**[04:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=285s)** All right. Um, but if you would like to run through this at home, you will need an Azure account, and you can create one at, uh, the link you see on the screen right there.

**[04:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=294s)** So before we jump in and I start giving you some demos about how this works, let me orient you a little bit. Um, that link that I gave you on the last slide will have launched you into a virtual machine.

**[05:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=307s)** It is a Windows virtual machine, but we're not gonna be using Windows at all. Uh, in fact, the only thing we're gonna be using this virtual machine for is the instructions for the workshop, which you can see on the right-hand side of the screen there in front of you.

**[05:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=320s)** You'll be going through that page after page. Um, this instruction workshop feature has some nice tools that you can use. For example, wherever you see the green text, you can click on the green text, and it will paste that directly into your browser.

**[05:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=336s)** Um, that'll save you some time when you're entering in the passwords and URLs and things like that, and so forth.

**[05:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=342s)** I will mention, um, that we are in a virtual machine environment. It looks like the Wi-Fi's pretty good here. Um, but if you find that the virtual machine is slow, um, or there's lots of lagginess because of the Wi-Fi, or if you just prefer to use your own browser on your own laptop, you can totally do that.

**[05:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=358s)** You can just open up a browser and follow all the same set of instructions. The only difference is you'll have to open up that virtual machine every now and again to look at those instructions, and you'll have to manually cut and paste the green parts, uh, from the guide into your own browser.

**[06:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=372s)** So it's your choice about which direction you wanna go there

**[06:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=380s)** When we actually come to running shell commands and things like that, uh, the dev environment that we're going to have you use is GitHub Codespaces. You could totally run all this on your local desktop.

**[06:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=393s)** Um, but we've gotta make sure you've got VS Code installed, you gotta have all the right Python libraries installed, et cetera, et cetera. So to make things easy here, we're just asking everybody to go straight into GitHub Codespaces where everything is set up, and you can do exactly the same process for yourself at home.

**[06:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=409s)** If you're not familiar with GitHub or not familiar with GitHub Codespaces, just pop your hand up when we get started. We'll come and chat to you and talk to you about how that works and what's going on there, on there.

**[06:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=419s)** But if you have used GitHub Codespaces before, it should be, uh, pretty straightforward right there.

**[07:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=427s)** All right. So this is what we're gonna do today. We are gonna build this app right here, or at least we're gonna build the back end to this app and have you interact with that back end through a little UI that you'll be working through.

**[07:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=442s)** If you do wanna build the front end to this as well, we do provide the code for the front end and all the data. Uh, that's also linked from the GitHub repository, so you'll have, have access to that.

**[07:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=451s)** But I'm gonna give you a little demo, uh, about this website just to set the scene. So let me go over to my browser here. I think I have the website open.

**[07:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=462s)** So the, the, um, the sort of the, the idea here is that we are engineers, uh, working for a retail company. You know, something like REI that sells camping equipment and backpacks and trail hiking shoes, things like that.

**[07:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=478s)** They already have a website which you can scroll through, and you can see the products that they have available. It's a pretty limited selection just to keep things simple, and we can click through to see product information for each of the products that this company sells.

**[08:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=492s)** So for these, these, uh, Trailblaze hik- hiking pants, we find lots of details about the features. There are some reviews, FAQs. There's a return policy, um, some cautions, technical specifications, user guide, care and maintenance.

**[08:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=505s)** Lots and lots of information available to the customer about all the products that are available at this store. In addition, this storefront has a customer login feature. In this particular example, the customer, Sarah Lee, is already logged, uh, into the system.

**[08:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=524s)** What we're going to be building here is a chatbot that operates on this website. You'll be able to access that, click on the chatbot button and ask the question, for example, [keyboard clicking] "What can you do?"

**[09:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=540s)** And this is gonna connect to the system that we're going to build to get an answer to that question. This is a pretty simple question. It's coming straight from the LLM and its context to tell it that as, as an AI agent, I can provide you with information about our products to help you with your purchases, so

**[09:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=555s)** on and so forth. Now, we can also ask questions about specific products. For example, I'm gonna pop up my paste here. And let's try one like... Here we go. [keyboard clicking]

**[09:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=569s)** "What is a good tent that goes with, um,

**[09:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=575s)** the Trail Walker shoes?" Okay. So in this case, it's actually consulting all the informati- product information that's available in that website to formula that out, formulate that answer with the LLM, and it comes up with, "For your upcoming trip to Andalusia, I recommend pairing your Trail Walker hiking shoes with the TrailMaster X4 tent."

**[09:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=599s)** We're also gonna provide the LLM with information about the customer themselves, their name, their status in the loyalty program, where they live, and their order history, so it's able to answer questions like this:

**[10:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=612s)** "What have I already purchased from you?" So in this case, the LLM is able to consult the customer's purchase history and give back the answer to say that Sarah Lee, a valued customer, who has purchased the Cozy Night sleeping bag, the Trailblazer hiking tent, and so on and so forth.

**[10:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=629s)** So this is the system that you'll be building on the back end so that that chatbot can use an LLM like OpenAI to answer those kinds of questions based on the customer's purchase history and the products available from this particular retail store.

**[10:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=648s)** Any questions on that so far? Very straightforward. Okay, great.

**[10:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=655s)** All right, we are gonna be building this on Azure and using various Azure resources, which we'll provide to you to do that. Uh, we're gonna be using the Azure AI Studio platform to manage the large language models and the various resources that we're working with.

**[11:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=671s)** Uh, we're going to be using Azure AI Services, which are going to provide, uh, various tools to us, but in particular the OpenAI models that the chatbot is going to use to generate its responses.

**[11:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=683s)** We'll be building an Azure AI project, which is gonna manage all the flows that we have to, to, uh, have the chatbot gather its information and generate its responses.

**[11:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=695s)** The product database is going to be stored in Azure AI Search. And Azure AI Search is a, is a vector database, or at least it has a vector database feature, which we're going to be using to match the customer's questions to the nearest or the most relevant products that are related to those customer questions, and using that

**[11:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=715s)** to provide context to the chatbot. And lastly, the customer information is going to be stored in a database, a regular, uh, rows and columns type of database, relational database, where we will extract the customer's information and order history.

**[12:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=733s)** Yeah.

**[12:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=735s)** Turn it on. [laughs]

**[12:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=738s)** Okay, so let's have a look at the architecture we're building for the back end in a little bit more detail.

**[12:26](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=746s)** Customer types a question into the chatbot on the website, and that gets extracted out and sent to an endpoint just as a simple string, along with the customer's chat history as well.

**[12:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=758s)** That question gets sent to Azure OpenAI, where it will get embedded into a vector format. If you're not familiar with embedding, it's basically the idea of converting a piece of text, piece of string, into a point in multidimensional space in such a way that the other points in multidimensional space we have already defined by embedding the product

**[12:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=779s)** information pages, the ones that are closest to the question are the products that are most relevant to that. And we'll use that to extract out the most relevant products and push them into the context of the large language model.

**[13:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=793s)** At the same time, we'll also extract out information about the customer and their purchase history from Cosmos DB.

**[13:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=800s)** So we do the embedding, do the search in Azure Search to get the product information. We extract out the customer information with Cosmos DB.

**[13:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=808s)** We feed all that information into a prompt. So we create a large prompt with information about the problem to solve. We have the customer information about our products, information about the relevant products from the Azure AI Vector search, information about the product's customer history, and then generating a response based on the, the customer's question.

**[13:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=829s)** Any questions so far? All right, we'll get right into it just shortly.

**[13:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=836s)** I'll come into all this a little bit later on, but we're gonna be using a tool within Azure AI Search called Prompt flow. I'll come back into the details a little bit later on.

**[14:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=845s)** But what we're going to be doing is taking that sta-- that same retrieval-augmented generation process that I just outlined to you. The steps are to take the question, retrieve related data, which in this case is our product data, augment the prompt with that information that's come from the knowledge base, generate a response with the large language model,

**[14:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=867s)** and then send the results back to the user. We'll be creating a version of that res-- uh, retrieval-augmented generation flow using Prompt flow, which is a development tool that's in Azure AI Studio to streamline this process of putting all that data together.

**[14:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=882s)** We take the inputs, we embed it, we retrieve information from AI Search, we look up customer information with a database, put all that together with the customer prompt to generate the response, and that's what the customer sees in the website.

**[14:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=895s)** So that's what you will be doing. So with that, let me go back to the start here. Has anybody not yet been able to log in to that website?

**[15:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=906s)** Have you-- Anybody having trouble? If so, um, Cedric and, uh, Miguel will help you guys out. Let-

**[15:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=913s)** The password?

**[15:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=914s)** The password will come up in just a second. All right. So let me actually show you that.

**[15:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=918s)** Yeah, it's gonna be [inaudible].

**[15:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=920s)** Okay. So I've gone to that website, and you should have rece-- come to a page just like this, where you can go ahead and launch the virtual machine.

**[15:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=932s)** Can I just get a admin password?

**[15:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=935s)** Yep. It'll-- I'll show you how to get to that in just a second.

**[15:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=938s)** Okay. So on the right-hand side of the virtual machine is the instructions. At the bottom right-hand corner is a Next button. That'll take you to the next page of the instructions.

**[15:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=949s)** And that is the page where you'll find the password for the Windows machine, which is, curiously, password.

**[15:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=959s)** And from then, you should be able to log into the Windows virtual machine right there.

**[16:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=968s)** Okay. The next step after that, and I can actually go to the next step here,

**[16:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=975s)** is to open up the browser. I'm doing this directly within the virtual machine.

**[16:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=982s)** We're gonna browse to a particular GitHub repository that we provided to you for this workshop. You can just click on the link there and have it typed into the browser in the virtual machine, or you can cut and paste it into your own browser as you prefer.

**[16:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=999s)** Okay. Um, you'll need to log in to, um, GitHub at this point. Um, just a, a slight warning is that if you use single sign-on, this happens to us at Microsoft, we use single sign-on to access GitHub.

**[16:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1014s)** That does not work through the virtual machine, um, so I'm gonna show you actually doing that directly from the browser

**[17:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1021s)** where I've already logged in to GitHub there.

**[17:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1027s)** And we're gonna go to Codespaces. Oh, it looks like I've actually already started a codespace here, so let me just go ahead. Um, the instructions will tell you to launch a codespace.

**[17:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1036s)** Oh, I forgot one very important step. Before you launch any codespaces, we're gonna switch to a different branch. Um, rather than doing the main branch, which is the one that you'll use if you wanna do this at home, we've got a special branch here for this lab.

**[17:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1050s)** It's called ms-build-lab-322. The only difference is this version of the lab skips all the deployment instructions, 'cause we've done that for you already.

**[17:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1061s)** And then from that f- from that branch of the, um, of the repository, we're going to launch a codespace on that specific, um, branch. I'll show you that in just a moment.

**[17:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1074s)** But to launch the one that I already have here,

**[17:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1078s)** this is what happens once Codespaces set up. Takes a couple of minutes for Codespaces to warm up, warm up. This one should already be warm.

**[18:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1091s)** And what we have here, in case you've never seen this before, is basically an ins-instance of Visual Studio Code, uh, running in the GitHub cloud directly in your browser.

**[18:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1103s)** So it's the same user interface as Visual Studio Code, but it's just running in your browser. Uh, if you're experienced using Codespaces, you probably know that you can also run this directly from within Visual Studio Code on your desktop and connect to that instance.

**[18:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1115s)** Uh, if you've got questions about that, happy to show you.

**[18:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1120s)** One of the things that we are going to be doing with Codespaces, and it looks like I've already

**[18:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1127s)** closed the terminal, is logging in to your Azure account, um, at the terminal. And the instructions to that, if you've been following along, you might be ahead of me already,

**[19:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1143s)** is to log in to, um, the portal, and actually do this directly within the, the local browser in this case.

**[19:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1158s)** Okay. This is the username we provided to you for this temporary Azure account. It'll only exist, um, for the duration of this workshop. E- everything will be deleted once we're finished.

**[19:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1176s)** One thing you'll probably find is because we're in a brand-new Windows virtual machine, it thinks you're a brand-new user to Windows. It thinks you're a brand-new user to Azure.

**[19:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1184s)** It keeps on popping up all these hints. Um, if you're familiar with Azure, you can just delete them. If you'd like to do an introduction to Azure, and you can do it here, or you could do it at home.

**[19:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1194s)** And the trick is to get back to the starting place is to go to the Home button there, and then I won't go through these steps, uh, on the screen for you, but you'll be following through the steps on here to have a look at the resource groups we have available.

**[20:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1207s)** Also, the resource group we've provided to you in Azure, and you'll be able to inspect all the resources that we've already deployed for you that you'll be working with.

**[20:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1216s)** Lastly, I'll just show you this last part.

**[20:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1222s)** Is when we, um, log into Visual Studio Code,

**[20:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1227s)** let me show an example of copying. Oops. Sorry, it don't normally do it this way.

**[20:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1236s)** There we go. Where is my copy button? I'm not using my usual laptop here.

**[20:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1250s)** All right, so what I will do, this might be a neat trick, is just paste it directly up here

**[20:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1257s)** and copy that back into my other Visual Studio window.

**[21:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1268s)** Allow. There we go. All right. It's usually easier than that, just to show you that process of how you're going to connect your Visual St- a Visual Studio Code instance in GitHub Codespaces with your Azure account is with this az login.

**[21:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1287s)** After a moment, it will give me an eight-digit code, which I'll copy, and I'll go to this device login page to actually log in to Azure.

**[21:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1300s)** And now all the commands that I run within the Visual Studio Code command line terminal will run against the Azure account that we've set up for you. So that's kind of the main things to watch out for as you get started.

**[21:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1312s)** Just continue to work with the, through the instructions as you go. Cedric, Miguel, and I will be wandering around to help you, and put your hand up if you get stuck.

**[22:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1320s)** And in about twenty minutes or so, I'll jump in and give you a bit more context about the prompt flow that we're building. Thanks. [background chattering]

**[22:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1353s)** Yeah. [background chattering]

**[22:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1376s)** Yeah. [background chattering] Yeah. [background chattering] Yeah. [background chattering] Oh, okay. [laughs] Okay.

**[23:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1391s)** You figured it out now? Yeah.

**[23:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1392s)** Yeah, I think so.

**[23:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1392s)** Okay.

**[23:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1393s)** I think, uh... So-

**[23:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1393s)** Yeah

**[23:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1393s)** ... I was just about to try and launch the Codespaces. I don't know if, uh-

**[23:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1397s)** Yep.

**[23:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1397s)** And so, um, yeah, this is building.

**[23:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1402s)** Yeah.

**[23:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1403s)** At the same time.

**[23:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1404s)** Yep, yep.

**[23:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1405s)** It's like having the Visual Studio-

**[23:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1408s)** So if you're already logged into GitHub, it'll just continue to use that login. Yeah.

**[23:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1412s)** Which is like it already has everything installed all the time. It's in the container.

**[23:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1418s)** Yeah, b- yeah, before you do that, though, um-

**[23:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1420s)** Read the instructions.

**[23:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1421s)** Yeah, yeah.

**[23:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1422s)** Okay, so I'm logged in.

**[23:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1423s)** Yep.

**[23:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1426s)** Yeah.

**[23:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1428s)** It looks like you're logged in, yeah. Yep, yep. As long as you're logged in, you're good.

**[23:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1432s)** Okay.

**[23:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1432s)** Yeah.

**[23:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1433s)** Okay, yeah.

**[23:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1435s)** Yeah. Yeah. And when you forked it, did you, um, did you uncheck this Copy the main branch only?

**[24:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1441s)** Uh, oh, I haven't forked it yet.

**[24:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1442s)** Okay. Oh, good. Yep.

**[24:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1442s)** So glad you mentioned that.

**[24:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1444s)** Yeah.

**[24:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1445s)** Oh, wait. This is the, this is what I got to fork, then? The Contoso Chat?

**[24:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1448s)** Yep, yep. So click the fork button first of all. Yeah. Which is up here, yeah.

**[24:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1452s)** And then-

**[24:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1455s)** And be sure to uncheck that box.

**[24:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1458s)** So you-- Which step are you doing? Okay.

**[24:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1460s)** Yeah, so you can-

**[24:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1461s)** And then I-

**[24:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1462s)** Yep

**[24:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1462s)** ... there are two ways to do like this. The easiest is to just hit-

**[24:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1468s)** And the nice thing is now whatever GitHub account you're using, you'll have this in that account-

**[24:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1472s)** Right

**[24:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1472s)** ... to work from when you get home.

**[24:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1473s)** Oh, yeah, yeah.

**[24:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1474s)** Yeah.

**[24:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1474s)** Yeah, I love that.

**[24:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1475s)** Yep.

**[24:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1476s)** I mean, the setup's awesome.

**[24:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1477s)** Mm-hmm.

**[24:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1477s)** I love that you have the, you have everything-

**[24:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1479s)** Yeah

**[24:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1482s)** So, for the repo, we just did that. I can check it.

**[24:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1485s)** Yep, yep.

**[24:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1487s)** And then you pull up again on this.

**[24:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1490s)** Just telling you that you just skipped ahead, yeah.

**[24:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1493s)** Oh, I did. Right.

**[24:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1494s)** Yeah, it doesn't matter. You can-

**[24:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1495s)** Um, should launch the Codespace.

**[24:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1498s)** Yep.

**[24:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1499s)** Oh, I gotta go to that branch. Okay.

**[25:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1500s)** Yep.

**[25:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1502s)** Uh.

**[25:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1504s)** It's the MS Lab four through whatever.

**[25:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1507s)** This one?

**[25:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1507s)** Yep, that one. Go to Code, and then Codespaces.

**[25:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1514s)** So, I didn't try Codespaces.

**[25:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1515s)** Yeah, but you turned it off, yeah. So click on the Codespaces tab up there, yeah.

**[25:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1519s)** You can see that I haven't seen [laughs]

**[25:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1520s)** Yeah. And then click Create Codespace.

**[25:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1523s)** Okay.

**[25:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1523s)** Yeah.

**[25:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1524s)** So that's available just to my, like, private account?

**[25:26](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1526s)** Yep. Yep. Yeah, it's, um, it's limited in how much you can use, like it's twenty hours worth of computer stuff. But-

**[25:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1532s)** Right

**[25:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1532s)** ... you know, those kinds of things. But-

**[25:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1533s)** Right

**[25:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1534s)** ... it, it's a nice consistent environment. And what we can do on our end, which we do for all of our samples, is we make sure that when you launch Codespaces, you get a command line that has everything installed that you need to go.

**[25:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1543s)** So there's no-

**[25:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1544s)** Right.

**[25:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1545s)** Yeah.

**[25:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1545s)** Right. Right.

**[25:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1546s)** Yeah.

**[25:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1546s)** Uh, and then, uh, the-

**[25:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1548s)** Yep

**[25:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1549s)** ... the... Oh, wait.

**[25:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1552s)** Yes.

**[25:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1552s)** Oh, it is-

**[25:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1552s)** It's, it's doing it. Yep. Yep. So that's gonna take probably sixty seconds or so to, to, to thing. So what we actually recommend is you go to the next step, and then come back to it later.

**[26:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1560s)** Like a new market or something.

**[26:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1561s)** Yeah. Yeah. All right. I'll let you go to it. [laughs]

**[26:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1568s)** Uh, so I mean, it-

**[26:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1570s)** Mm-hmm

**[26:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1570s)** ... it looks like you gave me an Azure account.

**[26:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1572s)** Yep. Yep, and there's the username-

**[26:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1574s)** Yeah

**[26:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1574s)** ... and password.

**[26:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1574s)** I was, I was able to log in. Oh, wait.

**[26:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1576s)** Yeah.

**[26:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1576s)** It's right here. Yeah.

**[26:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1577s)** Yep.

**[26:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1577s)** So I had all the resources.

**[26:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1579s)** Exactly, all deployed for you.

**[26:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1580s)** Nice that they're all provisioned though.

**[26:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1581s)** Yeah, 'cause some of them take a little while to provision. So it's, it's for these workshop environments, it's easy to-- for people to be able to jump straight in.

**[26:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1587s)** Um, and, uh, but th- none of this is AI Studio though, right?

**[26:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1592s)** Um, one of them will be. You should have-

**[26:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1593s)** Oh

**[26:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1593s)** ... eleven resources.

**[26:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1594s)** Okay.

**[26:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1594s)** So you got an Azure AI project.

**[26:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1596s)** Mm-hmm.

**[26:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1596s)** So that's an AI Studio project. And then-

**[26:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1599s)** Oh, okay.

**[26:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1599s)** Yep, and the next step, we're gonna actually log into AI Studio.

**[26:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1602s)** Okay.

**[26:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1602s)** Yep.

**[26:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1602s)** All right. [laughs] [background chattering] No, no. That one, I'm, I'm not familiar. I think, you know, you gotta-- you will have to register something.

**[27:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1620s)** It should be, it should be able to watch you, once you find out. But the, the good news is, like, all of this, it should be available on, in a GitHub.

**[27:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1626s)** So-

**[27:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1627s)** Yeah

**[27:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1627s)** ... today-

**[27:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1628s)** It's, it's good to go too.

**[27:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1629s)** Yeah. So today, you know, the VM is closed, but you still have the GitHub. So later on, you can [inaudible] everything closed. Yep.

**[27:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1635s)** Perfect. Thanks.

**[27:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1638s)** Great.

**[27:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1642s)** And regarding the, uh, Codespace, uh, how could I view it?

**[27:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1649s)** Um, nope, there you go. Yeah. [background chattering]

**[28:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1685s)** Sorry, what? I, I don't understand what I'm supposed to look for. Like, the image or?

**[28:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1691s)** Hmm, everything going all right so far?

**[28:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1693s)** The-

**[28:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1693s)** Yeah.

**[28:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1694s)** Documentation.

**[28:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1694s)** Cool.

**[28:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1694s)** Which part? Um.

**[28:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1696s)** Isn't clear?

**[28:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1696s)** This, look at type column for which...

**[28:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1701s)** Oh, because, uh, you see, it says-

**[28:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1703s)** Should be the second tab across, I think

**[28:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1704s)** ... resources listed. [clears throat]

**[28:26](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1706s)** Codespaces. Yep.

**[28:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1707s)** Contoso chat resources.

**[28:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1708s)** Yep, that, that. Yep. That one's Codespaces, the one before.

**[28:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1710s)** An area of the type.

**[28:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1712s)** What's this?

**[28:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1712s)** Oh.

**[28:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1712s)** So basically saying-

**[28:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1713s)** This tab right here where it says Preview README.

**[28:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1715s)** Got it. Okay.

**[28:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1715s)** That's Codespaces right now.

**[28:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1718s)** Okay.

**[28:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1718s)** So it's showing you-

**[28:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1719s)** Yes, so-

**[28:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1719s)** ... the contents of the repository with a command line connected to that file system. [clears throat]

**[28:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1724s)** Oh, I see. Okay. Thank you.

**[28:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1727s)** I'm, I'm so used to using-

**[28:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1728s)** Oh, you don't-

**[28:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1728s)** Sorry. Oh, I don't do that. Okay. I'm sorry. I'm so used to just using VS Code, [laughs] I don't even

**[28:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1734s)** get it, this other stuff. Sorry. So-

**[28:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1738s)** I'm not used. Um, it doesn't seem like you are inside the-

**[29:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1742s)** What?

**[29:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1743s)** ... the VM.

**[29:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1744s)** I'm not? Uh, I'm logged into the VM.

**[29:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1748s)** Yeah, I wanna support because I have the blockchain break.

**[29:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1753s)** No, but you should, um... It's weird because you should see icons here. You should be in Windows.

**[29:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1758s)** Oh, I had it earlier, actually. It showed up. Um, I had it. Yeah, it showed up earlier. I don't know what happened. It, it used to have all the icons, and it looked-- it had showed I Explore and everything else, right?

**[29:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1770s)** I guess it just stopped. But yeah, I did it earlier, so I guess it just wiped itself or something. [laughs] That's really odd 'cause, uh, I did that earlier.

**[29:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1779s)** Okay. It's okay.

**[29:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1780s)** Okay. No, I had it earlier, so-

**[29:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1781s)** It was incorrect.

**[29:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1783s)** Yeah, it did that the first time. [laughs] You have to, like, actually manually type it on Apple. But I already logged into this, like, ages ago. This is the first thing I did, so...

**[29:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1795s)** I mean, that's the reason why it's not loading, potentially.

**[29:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1799s)** Oh, no. Here we go.

**[30:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1800s)** Yeah, no.

**[30:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1800s)** Now you can open the browser.

**[30:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1802s)** Oh, I did that earlier. I don't know why it wiped everything. [laughs]

**[30:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1806s)** Yeah, and I went-

**[30:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1807s)** Yeah, because you know the tab that you opened outside? I don't know. That's what I think.

**[30:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1810s)** Oh, that's my other-

**[30:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1811s)** Okay, okay

**[30:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1812s)** ... GitHub, so that's why. That's it. Uh, I'm just saying, I did this earlier already.

**[30:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1815s)** Okay.

**[30:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1816s)** Yeah. So that's why I'm confused because I already have this, which is the, um-

**[30:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1822s)** But the thing is, you should do that inside the virtual machine, Windows virtual machine.

**[30:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1827s)** Oh, I thought I did.

**[30:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1828s)** Because it won't run it separately.

**[30:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1830s)** Yeah. Well, I did that already. [laughs] that's what I'm trying to tell you. Like, I did that, like, how many steps ago?

**[30:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1834s)** Okay.

**[30:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1835s)** Yeah. So I mean, I can just do it this way.

**[30:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1837s)** Yeah, I guess you need to do it again. Sorry. [laughs]

**[30:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1839s)** It's okay. It's just-

**[30:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1839s)** And so you should be able to just click on it, and it should-

**[30:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1841s)** Oh

**[30:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1841s)** ... type it for you. You don't have to copy paste yourself.

**[30:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1843s)** Oh, okay. Well, I already[laughs] I just did this, like, literally. Is it just because I'm in a different window? Like, I wanna just save this file to my computer and then refresh it.

**[30:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1856s)** Like, for whatever reason, it's just not loading. It's just pointless. Like, it's so weird. Like... Well, no, the reason I'm saying that is 'cause I had this load. I had everything else loaded, so now I just have to do all of it again.

**[31:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1868s)** The only thing I stopped at was after I loaded this 'cause I just made a new tab.

**[31:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1873s)** Oh, I see.

**[31:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1875s)** I understand that.

**[31:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1876s)** Right.

**[31:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1876s)** Yeah. Yeah, when I got to Azure from Visual Studio-

**[31:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1877s)** Basically, what you're doing right now, you're-

**[31:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1879s)** Mm-hmm

**[31:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1879s)** ... inside a VM. You're using the Azure subscription.

**[31:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1882s)** Mm-hmm. No, I understand that. I'm just saying your stuff is buggy because it shouldn't, like, not work across windows, 'cause I literally just did this. Like, I shouldn't have to go back five times to, like-

**[31:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1893s)** Say that again? Oh, no, no, I'm just catching up to you guys. Yeah.

**[31:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1896s)** Uh, on the left, what you're about to do, or-

**[31:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1898s)** Yeah, well, on your team, did you ever do the same thing? Did you ever do Zoom and GitHub?

**[31:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1900s)** Uh, I'm just logging into GitHub right now.

**[31:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1903s)** Yeah, that's where it was earlier.

**[31:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1905s)** There we go.

**[31:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1906s)** I'm sorry. [laughs] I'm just... I have to, like, redo everything 'cause it just-

**[31:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1910s)** Yeah.

**[31:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1910s)** Basically-

**[31:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1911s)** That's what it is

**[31:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1911s)** ... yeah, it didn't refresh for me. It just didn't.

**[31:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1914s)** It didn't load. It basically-

**[31:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1917s)** Like-

**[31:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1919s)** Yes. There we go.

**[32:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1920s)** Yeah, I did this, and then did this.

**[32:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1921s)** Just to avoid confusion, you might want to close the other tabs. Otherwise, it's confusing.

**[32:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1926s)** No, that's not what's confusing it. Like, these are other tabs from my doc. They have nothing to do with that. Like, that's not an issue. The issue I'm having is you're saying this thing should be loading from...

**[32:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1940s)** Like, literally, I'm just trying to understand what to do after this, because I already have this loaded. Yeah. The MSBuild, I already have that-

**[32:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1949s)** Okay

**[32:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1949s)** ... which I have in a different tab. So after that,

**[32:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1954s)** what I, what I was stuck was on-

**[32:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1954s)** Okay, but what I'm saying is that you open these inside your macOS browser instead of inside the VM.

**[32:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1963s)** Oh, okay. I guess.

**[32:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1964s)** That's what I was trying to do.

**[32:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1965s)** Got it. So copy the main branch only.

**[32:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1969s)** I did this already. [laughs]

**[32:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1971s)** So that's why I was saying that it would be better-

**[32:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1973s)** Oh, because I did-

**[32:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1973s)** ... to close those tabs to avoid confusion

**[32:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1974s)** Got it, got it, got it, got it, got it. Okay.

**[32:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1975s)** 'Cause otherwise, that's what's confusing.

**[32:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1978s)** Oh, I was just hitting reload in the Codespace, and I did it in a different browser.

**[33:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1983s)** Yes.

**[33:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1984s)** So do I recreate-

**[33:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1986s)** No, you could just open the one you al- had already created.

**[33:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1989s)** Oh, where?

**[33:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1990s)** Here. Yes.

**[33:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1995s)** I think it's over here.

**[33:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1999s)** Yes.

**[33:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=1999s)** Okay, so then... Yeah, that works. That's fine. The issue I had is when I bring out-

**[33:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2007s)** The az login takes a while? Or-

**[33:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2010s)** Takes about 60 seconds sometimes for the, um, for the code to pop up.

**[33:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2013s)** I keep wondering if I did it. [laughs]

**[33:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2015s)** Yeah, yeah. And you do need to hit Enter in the terminal afterwards as well to confirm.

**[33:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2021s)** In the new terminal?

**[33:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2022s)** Uh, okay.

**[33:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2023s)** Yep. Yep, take a look.

**[33:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2024s)** Yes, in this browser.

**[33:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2027s)** Okay. And then-

**[33:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2027s)** And then open the portal.

**[33:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2028s)** Were you able to-

**[33:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2030s)** Basically redo what you've done, but do it inside the VM instead of your macOS browser.

**[33:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2035s)** Yeah.

**[33:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2035s)** Is what I'm saying.

**[33:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2038s)** Yeah, I just, uh-

**[33:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2039s)** Yeah, I think-

**[33:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2039s)** ... took a AI architect role at, uh, 84.51°, which is like a data science arm of Kroger. So-

**[34:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2045s)** Okay

**[34:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2045s)** ... yeah, we've had... Well, and Azure is our main, uh, place for doing things. No, we haven't used, uh, Azure AI Studio, uh-

**[34:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2053s)** I think that's the reason why

**[34:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2054s)** ... 'cause we've been, like, a big Databricks shop with, uh-

**[34:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2056s)** Okay.

**[34:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2057s)** Can you, uh... Yeah, open this.

**[34:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2059s)** Oh, you can close that, by the way.

**[34:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2059s)** Yeah.

**[34:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2060s)** Thank you.

**[34:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2061s)** Yeah, it was funny. [laughs]

**[34:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2064s)** So, uh, let's see if it's done the raw-

**[34:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2067s)** Yeah.

**[34:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2068s)** So here...

**[34:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2068s)** So I'll just start over?

**[34:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2070s)** Yes. It's, uh-

**[34:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2072s)** Oh, I literally just copied and pasted into my-

**[34:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2076s)** The last command worked, right? So we're here in provision one. That stage provision.

**[34:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2083s)** That's it. You're connected, and you can close that tab now. You won't need that one again. [clears throat]

**[34:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2087s)** Might work this time since refreshing the credential waited.

**[34:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2091s)** Maybe. [laughs] You know, just luck. Error.

**[34:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2095s)** It'll show again. And just press Enter on that to confirm. Yep.

**[35:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2102s)** Yes.

**[35:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2104s)** So right now it's gonna create the Azure DB table and the data.

**[35:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2115s)** Yeah, now you should be good.

**[35:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2124s)** Where am I entering in any of this information from the-

**[35:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2131s)** So now you should... Oh.

**[35:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2133s)** Oh, that one worked. Thank you. Perfect.

**[35:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2135s)** Can you-

**[35:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2135s)** All right. [laughs]

**[35:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2137s)** It said something about-

**[35:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2138s)** Yeah, but I-- except you are-

**[35:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2141s)** Right

**[35:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2141s)** ... in your macOS.

**[35:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2142s)** So now you should be able to go to Azure and see the-

**[35:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2144s)** No. I mean, yes, but inside the VM browser.

**[35:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2146s)** Oh, okay. That's what was... It was trying to do that.

**[35:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2150s)** Yes.

**[35:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2151s)** So recreating, and that's just for... That is for VS Code. To, so basically you clone VS Code within browser.

**[36:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2165s)** It's good.

**[36:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2166s)** Um, yeah, but you have already-

**[36:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2168s)** All right

**[36:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2169s)** ... the Codespace opened here.

**[36:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2170s)** Let me show you where you'll get to once you get to about step seven.

**[36:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2174s)** Then you have open your Visual Studio.

**[36:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2176s)** Okay, perfect.

**[36:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2176s)** Perfect. There it is.

**[36:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2176s)** Yes.

**[36:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2176s)** I've gone through the steps of logging into GitHub, cloning the repository, launching Codespaces, logging into the Azure portal and AI Studio from the browser, and also logging into Azure from the Visual Studio command line.

**[36:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2194s)** Good.

**[36:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2195s)** So that can run some commands, and I've run this post-provision command here.

**[36:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2199s)** No, you might want to-

**[36:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2199s)** You're welcome to have a look at what that script does-

**[36:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2201s)** ... minimize it

**[36:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2201s)** ... uh, but let me actually show you

**[36:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2203s)** ... to, because-

**[36:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2205s)** What we have done-

**[36:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2206s)** So otherwise you don't have much real estate

**[36:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2207s)** ... is if you go to the homepage of the Azure portal, you can also do this from the Azure CLI if you prefer. You can have a look at the lists-

**[36:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2216s)** Easier

**[36:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2216s)** ... of resources we deployed into this single resour- resource group for you called Contoso Chat RG.

**[37:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2225s)** And you can see that there's 11 resources that we have launched for you. What that script done was-- did was to populate some data into Cosmos DB and to Azure AI Search.

**[37:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2237s)** Let's have a look first at, uh, Cosmos DB, which is the Asma- Azure Cosmos DB account.

**[37:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2245s)** And here in the portal, I can go into and have a look at the data explorer.

**[37:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2258s)** Okay, there's a video to watch if you're interested. I'm not.

**[37:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2262s)** Okay. And what you can see here is now within our Contoso Outdoor Cosmos database, we have a customer's database, and you can actually drill in there if you're familiar with using databases and have a look at the tables.

**[37:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2274s)** There's about 12 customers, uh, in the, in the table and all of their, um, purchase history. Likewise, if I go back to the resource group and have a look at the Azure AI Search resource, which is called Search Service, [clears throat]

**[38:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2292s)** I can go to the indexes in the sidebar

**[38:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2298s)** under Search management. By the way, if you can't see this sidebar, it happens if you're using a very small laptop screen or if you've got a large font. It might be hidden behind this hamburger menu here in the corner.

**[38:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2314s)** Go to Indexes. Oh, that's a problem. I've got no indexes found, so I must have missed a step. Hopefully, you've got indexes there, and, uh, if not, we'll come back and check.

**[38:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2327s)** I don't think I went through all the steps to actually pre-provision things there, so we'll go back and have a look at that again. Okay. I just want to give you a preview of where you're coming to.

**[38:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2335s)** Again, always any questions, just, uh, pop your hands up.

**[39:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2344s)** No, that one is not necessary because [inaudible] that one.

**[39:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2350s)** Hmm.

**[39:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2355s)** We got a bunch of errors.

**[39:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2356s)** Did I? Yeah, probably. I skipped ahead a bunch of stuff. Oh, there we go, a bunch of it. Did you get errors too?

**[39:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2362s)** Yeah, I got errors as well.

**[39:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2363s)** Oh, okay.

**[39:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2363s)** Permission errors.

**[39:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2365s)** Hmm.

**[39:26](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2366s)** On the [inaudible].

**[39:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2369s)** Hmm. Let's, let me see if I can figure what's up, what's going on here.

**[39:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2372s)** Yeah, yeah. [crosstalking]

**[39:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2374s)** Okay.

**[39:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2375s)** Right?

**[39:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2375s)** Yes.

**[39:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2377s)** Um, [inaudible]

**[39:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2386s)** Hmm. I wonder why that happened. Oh, you know what? I know. I skipped a step.

**[39:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2398s)** I know which step I skipped.

**[39:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2399s)** We have one good question from the audience.

**[40:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2402s)** Yes. What's the question?

**[40:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2403s)** Um, so I was just looking at the, the prompt flow example on step-- sort of end of step seven-

**[40:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2409s)** Yep

**[40:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2409s)** ... where we're looking at the, uh, the graph of the preexisting prompt flow-

**[40:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2413s)** Yeah

**[40:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2413s)** ... that's been created. One of the questions that I had is, can the graph also be, be cyclical?

**[40:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2418s)** Can the graph be cyclical? Um, no. It's a directed acyclic graph, and that is-- 'cause I don't think there's any support for any kind of looping like that, so yeah.

**[40:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2432s)** Is there a reason why-- Is there a reason why you'd want it to be cyclical?

**[40:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2435s)** Uh, like-

**[40:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2436s)** Yeah

**[40:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2437s)** ... for example, ReAct agents.

**[40:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2438s)** Yeah. Um, well, like within a single component of that prompt flow is anything you want. It could be any Python code. So if you need to do that kind of interactivity within one of those nodes, you can do that.

**[40:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2451s)** But the flow itself is, um, is, is acyclic. [clears throat]

**[40:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2456s)** Thank you very much.

**[40:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2456s)** Yep.

**[40:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2459s)** Um, it worked on the second time.

**[41:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2462s)** Yeah, I realized the step that I skipped because I was hitting ahead was I didn't do the bit where we create the .env file. So let me check. Yeah.

**[41:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2472s)** Dude, I'm trying to remember which step that was. Done that one.

**[41:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2483s)** Mm-hmm. Ah, this is the one I didn't do. Yeah.

**[41:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2492s)** Yeah, I just skipped this step. Oops. Clicked too late. [keyboard clicking]

**[41:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2515s)** Mm-hmm.

**[41:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2517s)** We had to run the post-process, uh, script twice.

**[42:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2520s)** Okay. [inaudible] Yeah, wait, did I log into this one?

**[42:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2544s)** Just make sure I did. [inaudible][clears throat]

**[43:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2598s)** We have another good question here.

**[43:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2601s)** Sure, go ahead.

**[43:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2602s)** So ag- again, about the, um, the, the prompt flow DAG. So this time, uh, you know, there's a lot of power in the DAG description that we can-

**[43:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2610s)** Uh-huh

**[43:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2610s)** ... that we can build. Um, so one thing that we'd like to explore, that we're currently exploring with a couple of our clients, is how to sort of hit these kinds of DAGs from Enterprise ChatGPT-

**[43:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2622s)** Mm-hmm

**[43:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2622s)** ... to use the, uh, the actions framework-

**[43:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2624s)** Yep

**[43:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2624s)** ... and then go to a middleware layer where a DAG resides.

**[43:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2627s)** Okay.

**[43:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2627s)** So, um, what I'd like to understand is what are our options to expose this as an endpoint to external sources other than-

**[43:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2635s)** Yeah

**[43:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2636s)** ... you know, like our web app?

**[43:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2636s)** So that's actually gonna be about step 11 or 12. We're actually gonna deploy it as an endpoint and then connect it to the website. [chuckles]

**[45:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2728s)** Say that again.

**[45:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2729s)** When you enter a subscription, can-

**[45:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2732s)** Let me take a look. All right. Um,

**[45:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2741s)** if you just press Enter at this point.

**[45:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2743s)** Did I do anything right?

**[45:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2744s)** Yep. Yeah, that's just to confirm you wanna log into that particular subscription. Yep.

**[46:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2765s)** Okay, I figured out what I did wrong. I've-- I completely skipped step six, which is an important step. Um, you can confirm if you've done step six by having a look in your Explorer for Visual Studio Code.

**[46:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2776s)** Once you've done that, you should have a file called .env, and that is where we've set up all of the endpoints and keys that you will need to access the resources that we've provided for you.

**[46:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2788s)** And you'll also have a config.json file, um, which does similar kinds of things for AI Studio.

**[46:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2797s)** And then once that is all set up,

**[46:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2799s)** I should be able to go back and run this pre-provision script.

**[46:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2813s)** Is

**[47:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2872s)** it a authentication error or something else?

**[47:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2875s)** Um, I don't know. Let me have a look.

**[47:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2878s)** It looks like it's something else.

**[48:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2880s)** Mm-hmm.

**[48:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2880s)** Where's the configure?

**[48:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2883s)** I might have-

**[48:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2884s)** Or is it... Yeah, it's correct.

**[48:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2887s)** Yeah.

**[48:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2888s)** It is. Are you in the right directory?

**[48:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2893s)** Hmm, looks all right. I think it's because I ran the script already once. I'll just have to do it again.

**[48:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2909s)** You said the service, service is, uh, VectorDB or?

**[48:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2928s)** Yep, that's right. [clears throat] So one of the things we did in that, um, pre-provision script was to take each of the Markdown files which are in the repository. Uh, there's one Markdown file per product that the company sells, and then we just script indexing that into the AI search database, which essentially converts that entire Markdown file into one

**[49:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2948s)** point in multidimensional space.

**[49:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2952s)** Yeah, chunking it.

**[49:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2952s)** Uh, it is actually chunking it, yeah. Um-

**[49:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2956s)** Actually, no. Actually, in this example, we don't chunk it just for simplicity. Um, if you actually do it through AI Studio on the search on your own data, it does do the chunking there.

**[49:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2964s)** Yeah. Mm-hmm.

**[49:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2968s)** Last question.

**[49:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2969s)** Yes, question.

**[49:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2971s)** Just while we're getting going, um, how does Prompt flow, AutoGen, and Semantic Kernel all come together? Are they all competing projects at Microsoft, or are they-

**[49:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2984s)** Uh, not so much competing. Um-

**[49:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2986s)** They work with each other or-

**[49:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2987s)** ... and they have slightly different-

**[49:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2988s)** Yeah

**[49:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=2988s)** ... versions. Let's start with Semantic Kernel and AutoGen. Um, both of those are orches- orchestrators. Um, they come from different parts of Microsoft. Uh, Semantic Kernel we kind of view as the enterprise product.

**[50:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3000s)** Uh, that's the one that is designed for use in enterprise settings, um, has strict versioning, you know, API changes, all those kinds of stuff. Um, but like LangChain and other orchestrators, you can use it to connect different tools together in different environments.

**[50:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3016s)** AutoGen serves a different... a, a similar kind of purpose, but it comes out of Microsoft Research, so it's a little bit more cutting-edge. Uh, it's a little bit more flexible, uh, based on a slightly different paradigm, but that's not the one that we recommend for enterprise applications today.

**[50:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3031s)** Prompt flow is a different, different beast again. [laughs] Prompt flow is directly within, uh, the AI Studio product and is purely for orchestrating within an endpoint that you deploy through the AI Studio product. [clears throat]

**[50:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3045s)** So one endpoint?

**[50:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3047s)** One endpoint. The whole purpose is to create one endpoint that goes through, in this case, a RAG process. But it's designed to be more flexible than just for RAG.

**[50:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3054s)** And I've-

**[50:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3055s)** But you could use Semantic Kernel to have multiple prompt flows?

**[50:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3059s)** You could use Semantic Kernel to manage multiple prompt flows as endpoints, so yes. Mm-hmm.

**[51:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3064s)** And, and also you can, uh, embed Prompt flow as a library.

**[51:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3069s)** Deploying it as an endpoint is one possibility.

**[51:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3072s)** Mm-hmm.

**[51:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3072s)** Um, you can... it can be used, uh, to write, uh, integration test, evaluation test, uh, embed in your application. Like, if you have a, a Python native application and you want to embed a DAG in it, it's also kind of interesting.

**[51:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3090s)** Can I ask-

**[51:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3090s)** Is there any like Prompt flow that sits on top of Semantic Kernel so I can have multiple endpoints managed in one graph?

**[51:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3099s)** Is there anything like Prompt flow that sits on top of Semantic Kernel to manage multiple endpoints?

**[51:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3103s)** I'm looking at the graphic side of the-

**[51:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3105s)** Oh, just the graphic side of it

**[51:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3106s)** ... the graphic side. Yeah.

**[51:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3107s)** Um, well, I didn't... I don't think so. And honestly, when you work with Prompt flow for any length of time, you'll be working with the yam- YAML files. It's nice to have that picture.

**[52:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3121s)** It's great for these workshops because I can point to things and show you how things connect, and it's great for debugging because you can actually see how the data is flowing through the thing.

**[52:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3128s)** But in terms of an editing environment, that's not really what it's for. Yeah.

**[52:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3132s)** We, we also have the Python DSL version now.

**[52:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3136s)** Tell us about it. Yeah.

**[52:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3137s)** Uh, i- in addition to, um, the graphical YAML-based, uh, DAG, now you can also use Prompt flow in a more programmatic code-first, uh, way, where you write, you, you write, uh, the Prompt flow, uh, configuration in Python instead of, uh, graphically as an, as an alternative.

**[52:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3160s)** That's in Prompt flow documentation or-

**[52:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3163s)** Yeah.

**[52:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3165s)** Thank you.

**[52:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3165s)** Yeah. And I was gonna-

**[52:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3166s)** Uh, to, to be honest, I'm not sure how

**[52:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3171s)** generally available it is. Uh, to [laughs] I'm sorry, to be verified. [laughs]

**[52:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3178s)** But ultimately, this is the representation of the Prompt flow. It's a YAML file which just defines each node, uh, with a bunch of tags associated with its inputs and outputs and how it connects to the various endpoints and the types of nodes that we provide, [clears throat] excuse me, in AI Studio.

**[53:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3195s)** But if you're running that as, like, a Python library, uh, then at that point it's fairly similar to using LangChain in Python?

**[53:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3203s)** Exactly, yeah. Yeah. So there's a command line way to... which is what we're doing in this, this thing, is to run that Prompt flow with a given set of inputs to generate the outputs. [clears throat]

**[53:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3213s)** Cedric, are you saying that, uh, there's a Python alternative to the YAML that, that's possible or?

**[53:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3220s)** Correct. Uh, which provides a more LangChain-like experience.

**[53:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3225s)** Right. Right. Right. Cool. And AutoGen could-

**[53:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3231s)** AutoGen could, in theory, do similar stuff, but, uh, it's more of a labs thing, not, not ready for a prime time.

**[53:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3237s)** Yeah, like David was saying, um, the team at Microsoft, uh, works on both projects are very different, and they have very different goals. Um, um, Prompt flow, uh, and, um...

**[54:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3251s)** and I'm blanking. Semantic Kernel are very product-oriented, uh, so they follow very strict, uh, software release life cycle. Whereas, um, the, uh, the other team, the AutoGen team is really research.

**[54:26](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3266s)** So they, they try the latest cutting-edge AI, uh, things. Um, they also use that for papers. So if you use, um, if you use AutoGen, you're literally on the bleeding edge, and, uh, things might break and things are experimental.

**[54:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3286s)** So you might wanna do that. It might work for your application, but you need to know where you're going into. [laughs]

**[54:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3294s)** Yeah. Yeah. We, we had used it for a hackathon, and we were able to put together, like, an agentic-type flow really quickly with it, so we liked it. But, uh, it's good to know that we need to be a little careful with it.

**[55:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3306s)** Yeah, definitely. [laughs]

**[55:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3308s)** Okay.

**[55:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3314s)** Yes.

**[55:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3314s)** I'll, I'll project and if you do think you can do it. So, uh, if, if I understand correctly then the... If I could play back and, and make sure that we're, we're understanding, um-

**[55:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3324s)** Stop. Thank you. So, um, Semantic Kernel is more for the orchestration, and this could be more at like a, a, a closer to the app layer where I'm building a back end where I'd be using Semantic Kernel to orchestrate the LLM and the, the calls, uh, on that side.

**[55:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3342s)** Prompt flow is more on, I want to build a DAG, manage its life cycle, potentially evaluation. Hopefully we'll get to that in, in-

**[55:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3350s)** Yep

**[55:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3351s)** ... the, the workfl- the workshop. Um, and then deploy it as one endpoint.

**[55:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3354s)** Exactly.

**[55:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3355s)** Is that the right way to look at things?

**[55:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3357s)** Sure. Mm-hmm.

**[55:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3357s)** And like I was saying, you can also-

**[55:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3359s)** Mm-hmm

**[56:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3360s)** ... embed a prompt flow as a framework, as a library.

**[56:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3365s)** You don't have to, uh, deploy it as an endpoint.

**[56:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3369s)** But that's the use case we'll be using in this one-

**[56:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3371s)** Yeah

**[56:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3371s)** ... is as specifically as an endpoint. Yep.

**[56:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3375s)** And, um, to make things even more confusing- [laughs] [laughs]

**[56:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3380s)** Uh, s-

**[56:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3382s)** You were right, Cedric.

**[56:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3383s)** Sorry. Semantic Kernel, you can also build agentic applications with it. It also has, uh, some of AutoGen's use cases. Simpler ones, but you can build, uh, agentic applications with it.

**[56:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3400s)** Do you have a question?

**[56:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3402s)** No, I just wanted to make sure.

**[56:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3403s)** Can you give me an example of why I'd want to use, um, the Python library? Why I wouldn't want to use, um, Prompt flow in Python slides?

**[56:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3413s)** Uh, personally, I like to use it that way, um, uh, because you're in development. Uh, it makes things, um, easier to write tests, uh, to write, uh, snippets, uh, of code that you can reuse.

**[57:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3426s)** Um, so this is very convenient for that.

**[57:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3429s)** Yeah.

**[57:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3429s)** So it's more like a development convenience rather than anything else.

**[57:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3434s)** Yeah.

**[57:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3438s)** But if you wanted to build, I don't know, like a, a rich Python desktop app where you happen to be wanting to orchestrate LLMs,

**[57:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3448s)** that would also be a relevant use case.

**[57:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3451s)** Right. Right.

**[57:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3452s)** In terms of the different provision, like, that's still...

**[57:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3457s)** Sorry.

**[57:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3457s)** Are you able to build on top of that? So when would we build for Semantic Kernel versus when would we build for Prompt flow?

**[57:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3464s)** And, um-

**[57:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3465s)** Are you able to see the data in the database?

**[57:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3467s)** I would say-

**[57:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3468s)** I can jump in there, Cedric. Um, Prompt flow you'll find useful when you're managing all your resource within Azure AI Studio. I haven't actually got to show you that yet.

**[57:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3476s)** We'll do that in a minute. Uh, but within Azure AI Studio, you can launch... Uh, you can create endpoints for OpenAI models, Mistral models, Llama models, anything from the model catalog.

**[58:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3487s)** You can create connections into other Azure resources like Cosmos DB and AI Studio, AI Search rather.

**[58:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3494s)** Um, [clears throat] you can hook it up to our evaluation framework. We'll be seeing that a little bit later on. All the features in this for managing the entire life cycle of the endpoint itself and all the resources that are required to make that endpoint search.

**[58:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3508s)** That's a situation where you'll mainly be using Prompt flow, is in basically managing that connection between all those resources [clears throat]

**[58:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3517s)** with the goal of creating an endpoint. You'll be, in our example here, um, calling from a web app, just regular React, you know, um, API endpoint. But likewise, you wanted to call that same endpoint from within Semantic Kernel or any other orchestrator, you could do that same thing there as well. [clears throat]

**[58:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3536s)** And if I may add, um, uh, what I like also about Prompt flow is that when you go to AI Studio, because it's very, very well integrated in AI Studio, so you have the visual aspect of it.

**[59:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3546s)** But if you go to the playground of AI Studio, you can, uh, configure a RAG application, uh, and also a bit of a code interpreter, uh, application and export it to Prompt flow.

**[59:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3561s)** So, uh, instead of having to come up with a whole design of a Prompt flow-based, uh, application, you can just use the playground, configure it as you want, and export it and have a ready-to-use Prompt flow application that you can reuse and embed in your project.

**[59:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3578s)** So you also have a workflow that goes from the UI to the code that way,

**[59:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3584s)** which you don't with, uh, Semantic Kernel.

**[59:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3587s)** There it is.

**[59:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3588s)** Okay. That wasn't very clear. No, that's okay. Uh, Google is worse, so. [laughs]

**[59:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3594s)** So are you-

**[59:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3595s)** If you'd like to play around with that side of it, it's not part of the workshop, but feel free because you have an instance of Azure AI Studio running already in your virtual machine.

**[1:00:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3605s)** Um, you will-- You go through the steps of selecting the one project we have here, which is called contoso-chat-asf-ai-proj. One of the things you might want to play around is the playground.

**[1:00:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3616s)** Uh, we provided you with GPT-4 and, um, GPT-35 Turbo endpoints, I believe.

**[1:00:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3622s)** And this is the place where you can interface through a playground to test out the endpoints you've created. Same place as when you get into the Prompt flow thing a little bit later on.

**[1:00:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3631s)** You can then test out the connections between those endpoints and the databases and everything else you've built your RAG application around.

**[1:00:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3638s)** Unless it's somewhere in the UI that I'm missing.

**[1:00:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3640s)** From there, you have the Prompt flow button where you can export to Prompt flow. That's what I was talking about.

**[1:00:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3651s)** Can I keep asking questions?

**[1:00:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3652s)** Yeah, that's why I thought nothing-

**[1:00:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3653s)** Yeah, absolutely. That's what we're here for. [laughs]

**[1:00:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3656s)** So, uh, Copilot Studio seems to be-

**[1:00:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3659s)** Oh, so I anticipated something.

**[1:01:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3661s)** Getting upgraded and everything.

**[1:01:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3661s)** Yep.

**[1:01:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3661s)** Three months or so from here.

**[1:01:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3663s)** Mm-hmm.

**[1:01:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3664s)** Um-

**[1:01:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3665s)** It seems everything else-

**[1:01:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3666s)** Where do you s- where do you start and stop in Copilot Studio when you start-

**[1:01:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3671s)** There. There it is

**[1:01:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3672s)** ... either of these?

**[1:01:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3673s)** Yeah. So Azure AI Studio is for mainly the purpose of creating an endpoint that works against an LLM and evaluating those endpoints. They're the main two, two use cases of AI Studio. [clears throat]

**[1:01:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3687s)** Copilot Studio on the other hand is about building applications, not endpoints. Um, either building a complete application like a chatbot application or any kind of user interface that has an LLM element, or of integrating those types of applications into applications like Teams.

**[1:01:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3704s)** So Copilot Studio is for building entire apps. AI Studio is just for building endpoints.

**[1:01:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3716s)** And as you might have guessed, Copilot Studio was built with AI Studio. [laughs]

**[1:02:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3723s)** In terms of, in terms of the integration patterns with both-

**[1:02:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3726s)** Yeah

**[1:02:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3726s)** ... we were getting quite a bit of the same questions and exploring that space.

**[1:02:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3731s)** Mm-hmm.

**[1:02:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3731s)** Uh, will you see it then that we build an application in Copilot Studio and then call endpoints that we build in, uh, Azure AI Studio?

**[1:02:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3742s)** If, if you want that level of customization. You don't need to with Copilot Studio. It's designed in such a way you can build complete apps without having to customize your own endpoints, but if that's a, the position you're in for a particular use case, then yes, absolutely.

**[1:02:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3755s)** You can call any endpoint from Copilot Studio, including ones created with AI Studio. [clears throat]

**[1:02:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3760s)** As of yet, one of the reasons would be you can't evaluate stuff in Copilot Studio.

**[1:02:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3764s)** I don't believe-- I'm not so familiar with that product, but I don't believe they have evaluation features.

**[1:02:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3769s)** So if you wanted to do that-

**[1:02:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3771s)** Yeah

**[1:02:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3771s)** ... you'd have to start in Copilot and then go to endpoints.

**[1:02:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3774s)** Yeah, you would evaluate the, the LLM through its endpoint here in AI Studio. Yep. We'll come to that in probably about twenty minutes or so.

**[1:03:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3781s)** Yeah.

**[1:03:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3782s)** So the documentation.

**[1:03:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3782s)** Thank you.

**[1:03:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3783s)** Yep, welcome.

**[1:03:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3784s)** Very well.

**[1:03:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3787s)** Mm.

**[1:03:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3787s)** It's all a little confusing when you saw the website.

**[1:03:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3790s)** Yeah. But here is the very simplest prompt flow I just generated from the chat playground. All it does is take an input,

**[1:03:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3798s)** passes it through to the LLM called chat there, and then generates the output directly back into the playground. So that's a completely unfiltered AI endpoint. Whereas if you use an application like ChatGPT, there's a whole much more going on with your prompt and the context and everything else in a more RAG style than just passing it directly

**[1:03:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3818s)** to an endpoint. [clears throat] I'll keep on going to catch up to where you all are, so I can demo the good bits when we get to the end.

**[1:03:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3833s)** You're very welcome.

**[1:03:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3837s)** That one.

**[1:03:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3838s)** Yep.

**[1:04:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3840s)** That's where I would just [laughs] put the documentation to make it a little bit clearer. Okay, cool. Um, and then let's see. What are we seeding into?

**[1:04:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3851s)** Seeding into, yeah, provisions.

**[1:04:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3854s)** Yep, yep.

**[1:04:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3854s)** Provision. Yeah, so you're just missing that in the documentation. It makes it clearer, that's all.

**[1:04:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3860s)** Okay.

**[1:04:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3860s)** Oh, it couldn't do it. It was doing this.

**[1:04:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3863s)** Yeah, so you're already there.

**[1:04:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3865s)** It says no provider.

**[1:04:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3867s)** Oh, 'cause you're already there. Doing provisions.

**[1:04:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3868s)** Oh, no, I am not.

**[1:04:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3869s)** Yep, yep.

**[1:04:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3869s)** Oh, I already seeded it.

**[1:04:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3870s)** Yep.

**[1:04:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3870s)** So just set up.

**[1:04:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3871s)** Yep. And then it's gonna execute to set up the database and the index.

**[1:04:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3887s)** Yep. So it's gonna set up the database with all the data-

**[1:04:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3891s)** Okay

**[1:04:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3891s)** ... and then the index for the AI search.

**[1:04:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3893s)** Got it.

**[1:04:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3896s)** Yep. Let me know if you run into any other-

**[1:05:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3927s)** Sure.

**[1:05:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3931s)** Yeah, just one sec.

**[1:05:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3935s)** Are we able to use another vector database besides Cosmos DB?

**[1:05:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3936s)** Uh, the question was, are we able to use another vector database besides Cosmos DB? And, yeah.

**[1:05:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3940s)** Or do you know, just like we mentioned earlier, we could use like Chroma or something like that?

**[1:05:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3944s)** Yeah, absolutely we can. Um, I'll-- when I-- when we get the prompt flow up, I'll show you that. But if we go into the prompt flow, um, node, which is, I think is the retrieve product information node.

**[1:05:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3954s)** You can see it's set up directly as a, as a connection to, uh, AI search, but you could set it up as a connection to other vector databases as well, or even just an endpoint. [clears throat]

**[1:06:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3963s)** I have a very foolish question.

**[1:06:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3964s)** Okay.

**[1:06:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3964s)** What do you think is the biggest differ-- oh.

**[1:06:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3966s)** Hmm.

**[1:06:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3966s)** What do you think is the biggest differentiator between AWS and Microsoft with-

**[1:06:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3969s)** What do you think is the-- what do I think is the biggest differentiator between AWS and Microsoft?

**[1:06:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3972s)** Like, why should I go with using Microsoft for Startups versus AWS for startups? If that makes-

**[1:06:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3978s)** That's a different question, because I was gonna go, like, the, the main differentiator between, uh, Azure and AWS is the enterprise scale. You know, Azure is a database that's used by big companies like Microsoft and so forth, and is designed with a lot of features in that around authentication, security, scaling, monitoring, that big companies that run production

**[1:06:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=3998s)** apps really need. Um, that actually makes it a little more difficult for startups, honestly. Um, because the first thing you do when you start working with Azure is start dealing with things like resource groups and, and security.

**[1:06:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4009s)** Uh, what's the... You know the more about this than I do. We have to deal with that a lot. Um, but that's why we set up Microsoft for Startups, is to help startups get into the process of understanding the different kind of process of working with resources in Azure, which is quite different from AWS, in the sense

**[1:07:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4025s)** of you can just spin up a single VM in, in AWS, and you're done. Microsoft, when you spin up a VM, there's actually six different resources that get created because it's there to support the enterprise use case, as opposed to just, I want a single VM.

**[1:07:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4040s)** Yep. And-

**[1:07:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4042s)** I will say Microsoft for Startups, they have a pretty cool program, the Microsoft for Startups Hub. They can give you up to $1,000... $100,000 in credit for Azure. It's like different tiers, so you know, level one they give you this many credits, level two this give you this many credits.

**[1:07:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4057s)** So you really get a lot of credits for developing your first startup application, and they also have a pretty good ecosystem. They have, like, different mentors that you can get, get pair up, pair up with.

**[1:07:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4067s)** They have, like, different sessions that you can attend to learn, like, how do I use this tool? How do I, like, implement this technology?

**[1:07:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4072s)** Mm.

**[1:07:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4072s)** So they give you the credits and a lot of the guidance to make that happen.

**[1:07:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4076s)** Yeah. And the whole Microsoft for Startups team is here at the booth in, in, um, salon nine. So chat to them about the Startups Hub program, and they can get you in at the right level.

**[1:08:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4086s)** Yeah.

**[1:08:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4086s)** Yeah.

**[1:08:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4086s)** It was in AWS until

**[1:08:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4087s)** Mm-hmm.

**[1:08:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4089s)** Yeah. [laughs]

**[1:08:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4108s)** Everyone does. [laughs] Yeah.

**[1:08:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4118s)** You have a question? [whispers]

**[1:09:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4156s)** You know, the second label that was delivered, I think that there are equations that are being around the data maps and the CNS, uh, organizations are just speaking out the experiences being, uh,

**[1:09:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4174s)** automatic generation before

**[1:09:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4189s)** Sure.

**[1:09:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4189s)** Um, I don't know. So, so there's a different set of data model. Um, this is based with Azure

**[1:10:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4202s)** and, and a DAG that it depends whether there are a bunch of dancing and how are you doing it. Um, instead of being able to have some means to do it, this is your...

**[1:10:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4214s)** You have to put the encryption down.

**[1:10:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4217s)** So that script loads the search service index?

**[1:10:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4221s)** That's correct, yeah. Yeah, I just start over because I ran that script before [laughs] I did all the configuration.

**[1:10:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4229s)** Um, basically when you say-

**[1:10:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4252s)** There we go.

**[1:10:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4255s)** Also, I think I saved the-

**[1:11:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4270s)** Yeah. So c- no, don't do that, actually. Ca- can you click on text embedding?

**[1:11:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4276s)** One search should do it or-

**[1:11:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4277s)** Yeah, it is connected. So yeah, I don't... I'm not sure. Let me talk to David and ask him.

**[1:11:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4283s)** But-

**[1:11:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4284s)** No. From that it's gonna get the embeds, and from those embeds, you know, you're gonna create your snippets for the embedding to get out. So you have the embedding some data stuff for your document or your-

**[1:11:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4294s)** Can you click the deployment?

**[1:11:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4295s)** Sure.

**[1:11:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4296s)** Yeah.

**[1:11:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4297s)** And then from those embeds, the embedding is used to find those embeds.

**[1:11:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4301s)** But what's, what's RAG relevance is creating that?

**[1:11:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4303s)** If you wanted to store chat history, would you store it in this document?

**[1:11:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4309s)** During the talk, do you want to add on-

**[1:11:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4309s)** Um, you could, absolutely. Yeah. The way Prompt flow is set up is it actually manages the chat history for you as it comes through the flow.

**[1:11:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4316s)** Okay.

**[1:11:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4316s)** But if you want to store it beyond that interaction, then yeah, you can store it in the database.

**[1:12:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4320s)** That's step three was, right?

**[1:12:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4323s)** Um, there might be a bug with the documentation-

**[1:12:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4325s)** Okay

**[1:12:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4325s)** ... that we missed.

**[1:12:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4325s)** That's okay.

**[1:12:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4326s)** We are also gonna go in as, uh, inputs to the actual prompt going to the LLM.

**[1:12:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4330s)** Yeah.

**[1:12:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4330s)** Mm-hmm.

**[1:12:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4330s)** Some of, some of them are.

**[1:12:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4331s)** Yeah. Yeah.

**[1:12:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4332s)** Okay. Yep.

**[1:12:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4332s)** In this case, you may ask about, like, products or, like, a specific item, so it's gonna search for those.

**[1:12:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4338s)** Here we go.

**[1:12:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4338s)** Mm-hmm.

**[1:12:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4338s)** Then it's gonna put those as a part of the, the workflow-

**[1:12:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4341s)** Right

**[1:12:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4341s)** ... for the LLM to like use.

**[1:12:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4342s)** Uh, connection default for Azure OpenAI.

**[1:12:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4344s)** Mm-hmm.

**[1:12:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4344s)** Actually, it's AOAI-

**[1:12:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4347s)** Oh, okay

**[1:12:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4347s)** ... something.

**[1:12:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4348s)** Oh, okay.

**[1:12:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4349s)** And by default it is correctly set.

**[1:12:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4351s)** Okay.

**[1:12:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4352s)** I missed it when I went through it.

**[1:12:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4354s)** Okay.

**[1:12:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4354s)** But, uh-

**[1:12:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4355s)** When-

**[1:12:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4355s)** ... a few, a few of them, uh, were... And what's confusing is that in addition to the A- AI, Azure OpenAI-

**[1:12:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4364s)** Mm-hmm

**[1:12:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4364s)** ... AOAI-

**[1:12:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4365s)** Yeah

**[1:12:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4365s)** ... connection, you do have a default connection.

**[1:12:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4367s)** Right. Yeah. There's two sets of resources.

**[1:12:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4369s)** And so when you switch to default, actually you break things.

**[1:12:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4372s)** Oh, okay.

**[1:12:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4373s)** So [laughs]

**[1:12:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4374s)** Oh, okay. All right. When, when folks get to that, I'll have you show them.

**[1:12:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4376s)** This thing.

**[1:12:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4376s)** Yep. Those of you who haven't done step eight yet, the custom connection for Cosmos DB, I'm gonna go through that now.

**[1:13:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4395s)** That is a big step. Is that difference that it allows you to... You don't have to publish the-

**[1:13:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4403s)** Go to the connected resources and view them all.

**[1:13:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4407s)** And then create a new connection So this is one of the things that the Prompt flow does for you, is it has, um, standardized connections to all these tools.

**[1:13:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4420s)** But if you wanna connect to any other service, you can use a custom connection, and that in fact is what we're gonna be doing here.

**[1:13:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4427s)** It looks like we... Uh, Cedric, looks like we have a question over the back row, too.

**[1:13:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4430s)** Oh.

**[1:13:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4430s)** Yep. We're gonna add the key value pairs for our connection to Cosmos DB.

**[1:14:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4444s)** So, so, um, uh, like-

**[1:14:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4447s)** Yeah. Slow

**[1:14:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4449s)** ... from, um, ANN, ANN-

**[1:14:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4451s)** I'm gonna grab that value from our .env file

**[1:14:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4455s)** ... there's indexing strategies like ANN.

**[1:14:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4457s)** Yeah.

**[1:14:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4457s)** Um, so, so just depending-

**[1:14:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4459s)** There is some pieces-

**[1:14:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4461s)** Okay. Yeah, yeah.

**[1:14:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4463s)** Vectors.

**[1:14:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4463s)** Yeah, yeah.

**[1:14:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4463s)** Way worse. Is that- We have another good question here.

**[1:14:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4469s)** Yeah, what is it?

**[1:14:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4471s)** Uh, how does the vector, uh, search perform at scale? So if you have a million vectors and you wanna perform a nearest neighbor search against a query vector-

**[1:14:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4479s)** Yep

**[1:14:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4479s)** ... uh, what are some of the, you know, the strategy, strategies to prune that? And then how does that impact recall as well?

**[1:14:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4486s)** Yeah. Well, first of all, that's the entire reason why vector databases existed, is to exactly do that search quickly. They're indexed in such a way that they can do that nearest neighbor connection at scale and at speed.

**[1:14:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4499s)** So you can certainly do that. It's not very difficult to do yourself, to do, do an embedding for a bunch of documents or a bunch of chunks of documents, and then do a nearest neighbor algorithm to find what is closest to the embedding for the customer's question.

**[1:15:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4513s)** But the advantage of doing it within a vector database is you can do that quickly and at scale. And what was the second part of your question?

**[1:15:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4518s)** Uh, yes.

**[1:15:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4519s)** Yeah.

**[1:15:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4519s)** There's different nearest neighbor algorithms, right?

**[1:15:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4521s)** Yeah.

**[1:15:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4521s)** There's, uh, like ANN as well.

**[1:15:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4523s)** Yep.

**[1:15:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4523s)** And then you have to... I think there's parameters that you have to tune.

**[1:15:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4527s)** Mm-hmm.

**[1:15:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4527s)** Um, that affects recall as well, depending on how f- how far you want the tree search to occur.

**[1:15:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4532s)** Yep.

**[1:15:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4532s)** Um, and so what are, what are some strategies to balancing that, uh, and getting the highest recall instead of, you know, just doing-

**[1:15:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4538s)** Yeah

**[1:15:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4538s)** ... brute force? 'Cause brute force-

**[1:15:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4540s)** Mm-hmm

**[1:15:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4540s)** ... I'm assuming, you know-

**[1:15:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4541s)** Yeah

**[1:15:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4541s)** ... takes, takes a while at that scale.

**[1:15:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4543s)** So interestingly, and this might not be the answer you expect, is that at least in our experience working with real world applications, um, vector search by itself actually isn't enough, um, despite playing around with the algorithms and choosing the parameters so you can expand out the search and not miss documents.

**[1:16:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4561s)** What we've actually found is actually a combination of keyword search and vector search together, um, actually outperforms either. Um, and that's a feature that's built straight into Azure AI Search.

**[1:16:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4570s)** It by de- I think by default these days, it, it actually defaults to a, a hybrid search. In this particular example, just to keep things simple, we're just doing a vector search.

**[1:16:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4579s)** But for practical applications, we actually recommend a combo of keyword and vector search.

**[1:16:26](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4586s)** And, uh, I'm assuming that metadata that you can search, like for example, keywords can be updated for a product, in this case, at any point in time for any, any vector, right?

**[1:16:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4595s)** Yeah, that's right.

**[1:16:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4596s)** Um, and then, uh, is there like a... The last question, is there a upper limit on the dimension size of the embeddings? [sighs]

**[1:16:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4604s)** I'm sure there is an upper limit somewhere, but we haven't come across it for AI Search at least. Yeah, I don't think there's one sort of in there by design. [laughs]

**[1:17:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4628s)** Because this is supposed to be, um, your creative component.

**[1:17:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4634s)** So, so the copy and paste it.

**[1:17:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4636s)** Yeah, the copy paste. Okay. I have this in my-

**[1:17:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4639s)** One more question.

**[1:17:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4640s)** Yeah.

**[1:17:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4641s)** Okay. Um, so if you, if you verify-

**[1:17:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4645s)** What about using Entra ID with this, um, certainly external Entra ID, if you're trying to develop this for an externally facing application-

**[1:17:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4654s)** Yeah

**[1:17:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4654s)** ... multi-tenanted-

**[1:17:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4655s)** Mm-hmm

**[1:17:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4655s)** ... and everybody having their own little space, shall we say?

**[1:17:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4658s)** Yeah.

**[1:17:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4658s)** Where every, um...

**[1:17:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4659s)** As you have it, I think-

**[1:17:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4660s)** Is there any sort of frameworks or, uh, s- things like this that are set up so to show how to sort of set that up across all levels?

**[1:17:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4671s)** Mm-hmm.

**[1:17:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4671s)** 'Cause you're sort of across... Like if you are, if you're going from what I'm talking about, you're talking about-

**[1:17:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4675s)** Yeah

**[1:17:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4675s)** ... Copilot Studio into this-

**[1:17:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4677s)** Mm-hmm

**[1:17:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4677s)** ... into the AI Search-

**[1:17:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4678s)** Yeah

**[1:17:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4678s)** ... into Cosmos DB. Is there any sort of... Is there anything written down anywhere? I haven't been able to find it, basically.

**[1:18:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4683s)** Okay. That's an area I'm not an expert in, but Cedric or Miguel might be. Either of you two? [laughs]

**[1:18:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4687s)** So-

**[1:18:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4687s)** Entra ID

**[1:18:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4688s)** So, but in ext- using external Entra IDs, I know it's only come out a couple of months ago.

**[1:18:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4692s)** Yeah.

**[1:18:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4692s)** But being able to create a scope across all of those systems-

**[1:18:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4699s)** Yeah

**[1:18:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4700s)** ... so that the, the scope that you can see is for that Entra, external Entra ID.

**[1:18:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4704s)** Yeah.

**[1:18:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4704s)** Is there anything written down to show how to do that across each of the individual systems in the right way, or is there anybody working on that, or is...

**[1:18:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4713s)** Do you know?

**[1:18:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4715s)** You're... When you, you said Entra ID?

**[1:18:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4717s)** Entra.

**[1:18:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4717s)** So from an authentication standpoint?

**[1:18:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4720s)** So, so say again.

**[1:18:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4721s)** Yeah, you're, you're talking about the Entra authentication mechanism?

**[1:18:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4724s)** Yeah, Entra and, yeah.

**[1:18:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4725s)** Okay.

**[1:18:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4725s)** Specifically the external ID, so using external IDs, so social logins and things like that. So if you're facing this to the outside world, enabling external users, external IDs to actually get scope across the whole thing.

**[1:18:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4739s)** Yeah, no. It's, um, to be honest, it's not a domain where I've, uh, spent much time.

**[1:19:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4743s)** Got it.

**[1:19:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4744s)** Yeah, so I'm not gonna be able to talk much about it.

**[1:19:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4746s)** I can, I can add a little bit of color.

**[1:19:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4747s)** Oh.

**[1:19:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4747s)** You, you wouldn't have external users log into AI Studio. Now, that's, that's for the developers-

**[1:19:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4752s)** Oh

**[1:19:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4752s)** ... and for the IT managers. Um, but what you are exposing to the app, which the end users are then accessing, is those endpoints. And you can manage those endpoints either by tokens or by managed identity.

**[1:19:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4765s)** So whatever way that you want the app to talk to the endpoint based on that identity controls obviously what the endpoint is then able to do. Yep.

**[1:19:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4774s)** And then all the way through.

**[1:19:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4775s)** Exactly, yep.

**[1:19:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4780s)** And then this, at the moment, on the... If I'm reading this correctly, the retrieval document, retrieve- retrieved documentation from AI search is retrieving the vector, and then it's handing it off to the, the, the actual document itself.

**[1:19:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4796s)** So it's only the vector that's getting passed, not the document itself?

**[1:19:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4798s)** No. Well, the vector is, is, um, is then used to retrieve the document, in this case a markdown file, and then the markdown file is actually gets inserted into the prompt so that the LLM can see it, so that OpenAI can see it, and form its answers based on that information.

**[1:20:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4813s)** Okay. And so that chunk is being sent?

**[1:20:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4815s)** Exactly, yeah, and I'll show you how that gets put together in a sec.

**[1:20:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4817s)** Okay. Cool.

**[1:20:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4819s)** There is one file there that has the prompt, and then they have the variable for the document. So that variable simply gets replaced by the text that it grabs from the search.

**[1:20:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4834s)** So you click, uh, you open the project. Yes. Then you expand the sidebar, and then you're gonna see Prompt flow at the bottom.

**[1:20:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4846s)** So just on, uh, to, to continue building on the Entra ID piece, because, uh, one thing that we're looking into is, for example, if we want to do granular access control and make sure that we don't pass to our prompt flow, you know, uh, the ability for it to search any database and retrieve any data from a

**[1:21:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4864s)** user-

**[1:21:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4865s)** Mm-hmm

**[1:21:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4865s)** ... just to make sure that a nefarious actor might not be able to get data from other users by something, through something like prompt injection.

**[1:21:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4873s)** Yeah.

**[1:21:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4873s)** I noticed that in the authentication type for Prompt flow, we're able to use token-based, so Azure AD tokens. Let's say that we do have a user log into our app, pass through that token to call the Prompt flow endpoint.

**[1:21:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4890s)** Can we then use that token authentication of the user to call subsequent, um, components in, of our Azure stack?

**[1:21:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4900s)** So to pass through that user's delegated token and just make sure that we're retrieving data for that user.

**[1:21:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4907s)** I don't think so. Go ahead, Cedric.

**[1:21:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4909s)** I, I was gonna s- I was gonna say yes.

**[1:21:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4913s)** Okay.

**[1:21:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4913s)** But, um-

**[1:21:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4914s)** I'm not a security expert. These guys know a lot more than, than I do. [laughs]

**[1:21:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4917s)** So the, the only thing is that, um, I don't know much about Entra, so any Entra-specific things, I don't know much. But, um, 'cause I joined Microsoft not so long ago.

**[1:22:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4929s)** But when it comes to, like, normal, uh, security, you could use, uh, any kind of tokens. Let's say Jo- JWT, JWT token, and then, uh, like you would, you know, encode a JWT token for any kind of REST API, uh, you can pass, um, the JWT token to the Prompt flow, um, endpoint and use it inside the

**[1:22:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4954s)** Prompt flow definition to pass on to whatever internal service you w- you would like to.

**[1:22:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4959s)** So I, I think a, a very concrete example of that would be, let's say we have the Cosmos DB endpoint, uh, and I, I want to ensure that I can only access the specific user data in that Cosmos DB.

**[1:22:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4973s)** So I want to actually use like row-based access control, where that user's only allowed to see certain rows in that.

**[1:23:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4980s)** Oh, yeah.

**[1:23:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4980s)** Yeah.

**[1:23:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4981s)** I can, I can actually show you something to do with that right here now that I understand. So the, what we have here is the simple prompt flow for this particular application, where I do the input.

**[1:23:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=4992s)** There's the embedding to retrieve the product documentation. There's nothing secret in that. What's, what's relevant here to your question is... Let me make this a bit bigger so we can see.

**[1:23:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5002s)** There we go. And the customer lookup, which is using

**[1:23:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5009s)** information that is provided by the customer through them having logged into the website. So for example, when I go to this website...

**[1:23:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5021s)** Do I have it open still? Did I close it?

**[1:23:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5027s)** Uh, academics/ai-tour/contoso-web. This link is given in one of the last steps of your...

**[1:24:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5041s)** ai-tour-t. That's not right. Contoso-chat.

**[1:24:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5044s)** So in, in this case, when-

**[1:24:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5046s)** Yeah

**[1:24:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5046s)** ... when the LLM gets the prompt-

**[1:24:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5049s)** Mm-hmm

**[1:24:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5049s)** ... it already knows who you are. It already knows you are-

**[1:24:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5052s)** Exactly

**[1:24:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5052s)** ... David, and it gives to the LLM only David's information. It will be different if the LLM ask, you know, "What's your name?" And you're like, "David. Never mind, I'm Miguel."

**[1:24:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5062s)** You know, because then it will be, it could be jailbreak. But in this case, all of that is set up so that when the LLM gets there, it already has your name and it's authenticated, and it has only your information and only your information.

**[1:24:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5075s)** And I think that's just about what you were gonna show.

**[1:24:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5077s)** Yeah. This is what I was trying to get to. All right. So when we're at this chat application, we can see Sarah Lee is logged in already.

**[1:24:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5083s)** If you go to... Show me the-

**[1:24:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5086s)** So as we go through the prompt flow-

**[1:24:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5087s)** Show me the last-

**[1:24:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5088s)** ... one of the inputs there is the customer ID, and that's come from this app through the token that's being provided to the end... Well, actually, no, it's a parameter to the endpoint in this particular case.

**[1:24:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5099s)** It's not set up exactly that way. But when we ask the question, "What are-- What did I order last time?"

**[1:25:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5109s)** What's important to understand there is that there's nothing in this app that is searching any database. All it's doing is passing the user ID and that question, "What did I order last time?"

**[1:25:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5123s)** into that whole prompt flow. And then as part of that prompt flow process, which is a privileged account, it is then query the database with that user ID to get back her list of product purchases.

**[1:25:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5138s)** Then the LLM is operating on that information with that question to generate that bit of text that you see, and that bit of text is the only thing that actually goes back to the app.

**[1:25:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5147s)** So the app doesn't have any direct access to databases at all. Is that what you're getting at there?

**[1:25:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5152s)** I think, I think that is what we're getting at, and I think you hit the nail on the head when you're saying that Prompt flow is, has privileged access to the database.

**[1:25:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5158s)** Yeah, yeah.

**[1:25:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5159s)** What I'm trying to avoid is for Prompt flow to have privileged access. What I wanted to do-

**[1:26:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5163s)** Oh, I see

**[1:26:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5163s)** ... is to inherit the access of the calling user through, for example, his AD token.

**[1:26:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5168s)** Right. So I'm speculating here, this is not my domain, but I think the way that would work is through the features of the database, where you give that authentication information with your query that prevents you otherwise, then would that prevent what you're trying to do?

**[1:26:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5182s)** Yeah.

**[1:26:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5183s)** Yeah.

**[1:26:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5183s)** Absolutely.

**[1:26:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5183s)** Yeah.

**[1:26:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5183s)** I'm just wondering whether or not that's already something that you're looking into with, for example, the Prompt flow connection to Cosmos DB.

**[1:26:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5190s)** Um, that I'm not sure of. Um, but I'm sure they are [laughs] 'cause that's the whole purpose for this, this thing existing in the first place. This is what, um, Copilot Chat was built on, for example, and sort of that's all based on enterprise logins and s- and, and things like that.

**[1:26:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5210s)** There's questions there, yeah.

**[1:26:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5211s)** Is there any support for like dynamic control points in the Prompt flow?

**[1:26:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5216s)** Like, uh, like, uh, if you want to like have variable loops in the control DAG, uh, is, is that possible?

**[1:27:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5222s)** Yeah, the question on that, do you variable control points in the loop? The answer is absolutely. If you run this within Visual Studio Code, you can set break points in the Python code that runs within each of the nodes.

**[1:27:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5232s)** Is that the question you're asking?

**[1:27:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5233s)** Uh, I guess, I guess like, uh, depending on the results like o- of, of one node, for example-

**[1:27:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5238s)** Oh, conditional results

**[1:27:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5239s)** ... you might, you might want to route to like different nodes.

**[1:27:22](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5242s)** Yeah, absolutely. 'Cause within... What's actually being run within each of those nodes, let's actually even take a look at that. Um, if I go over to the Prompt flow itself,

**[1:27:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5252s)** let's have a look, for example, at the

**[1:27:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5257s)** LLM response node, I think. Actually, that's not... That one's not very exciting. Let's have a look at the customer prompt node.

**[1:27:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5265s)** So what's absolutely happening at this point is it's got, um...

**[1:27:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5270s)** This is actually just, uh, the prompt that actually gets built together. Um, but you can see like it's got this like meta programming language, you know, for item in documentation and so forth.

**[1:28:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5280s)** What that's doing through at that point is looping through all the matched products that are related to the user query, extracting them out from Azure AI Search as vectors, then extracting out the markdown files that relate to those vector indices, putting that directly into this prompt.

**[1:28:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5299s)** So when I ask the question of the app-

**[1:28:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5304s)** Yep. There it is

**[1:28:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5305s)** ... you know, "What's a good pair of shoes?"

**[1:28:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5315s)** That's not the only bit of text that is going to OpenAI at that point. What is in fact going to OpenAI is a whole bunch of text defined by this customer prompt here, and telling, including telling OpenAI, "You're an AI agent for the Contoso, Contoso Outdoor product retailer.

**[1:28:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5332s)** You should always reference factual statements. The following documentation should be used in the response," and this is where the individual relevant products are inserted into the prompt. And to our question earlier on for this particular customer, this is where their previous orders are inserted into the prompt.

**[1:29:10](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5350s)** And then finally, the question, you know, "What's a good pair of shoes?" is sent to OpenAI. So it has all that context from that RAG process to formulate a meaningful response based on that particular customer, their purchase history, the question, and the products that are related to that question.

**[1:29:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5369s)** But I guess-

**[1:29:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5370s)** Yeah

**[1:29:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5370s)** ... I guess in this case, like, I guess, uh, the flow is like kind of static.

**[1:29:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5375s)** Yeah. I wanted to give you another example. Here's a better example of that kind of thing. In this case, this particular node is just running Python code. So you could put conditionals into that Python code, for example, based on the inputs to do different kinds of things.

**[1:29:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5387s)** Anything you like, in fact.

**[1:29:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5388s)** May, may I add something?

**[1:29:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5389s)** Yeah.

**[1:29:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5389s)** Because I think I know, uh, w- w- the specific that you're, uh, you had in mind. Um, w- what David showed, he showed two things. He showed in the templates, in the template nodes, he showed, uh, looping logic and conditional, but it's looping and conditional string rendering, um, constructs.

**[1:30:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5415s)** But... And in the Python code, you can have any Python. Like you can have conditions, loops, whatever. But to your point, all the nodes in the DAG are going to be executed.

**[1:30:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5428s)** You cannot have conditional node execution. But what you can have is inside a node in the Python code, you can conditionally execute something, but all the nodes are systematically going to be executed.

**[1:30:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5447s)** It is not a business process orchestration system. It is really tailored towards building LLM applications. So it's a sim- it's simplified. It's not, uh, generic.

**[1:31:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5463s)** Does that, does that make sense?

**[1:31:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5466s)** Yeah. How... It, it looked like in that Python node that you had, uh, that's where it was doing the customer lookup.

**[1:31:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5474s)** Um, so how does that tie together? I mean, I see the line connecting it, and then I see the Jinja template for the prompt. Uh, and the Jinja template was iterating over customers and that, you know, for...

**[1:31:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5487s)** Or sorry, ite- iterating over the orders. Uh, so how does that, how does that tie together? Um, so s- uh, where are you at right now?

**[1:31:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5498s)** This one?

**[1:31:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5499s)** Y- yeah, there was like the customer lookup Python that we were just looking at.

**[1:31:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5503s)** Trying to make it bigger so I can see it. [laughs]

**[1:31:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5504s)** Oh, yeah.

**[1:31:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5504s)** What-

**[1:31:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5504s)** The one on the right. Uh, yeah, the customer lookup.

**[1:31:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5507s)** You have one node which queries the database-

**[1:31:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5511s)** Yeah

**[1:31:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5511s)** ... fetches, uh, all the information from the database, stores it into a variable, into the context.

**[1:31:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5519s)** And then the Jinja template uses the previously set collection of results for the rendering.

**[1:32:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5528s)** Right. That makes sense. So when you say it stores it, uh, into it, is that where the response, the orders, uh, on line thirteen, is that doing it or?

**[1:32:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5537s)** Correct.

**[1:32:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5537s)** Okay. And then if we, if we click on the next one down, the customer prompt, and we go to that loop again, there it is. Well, but, uh, okay, customer.orders.

**[1:32:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5547s)** So that's, that's how it ties then, eh? Or-

**[1:32:29](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5549s)** Correct. Yeah.

**[1:32:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5550s)** Okay. Thank you.

**[1:32:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5551s)** Using input and output bindings on each node. Yeah. And the arrows that are coming into the top of the representation in this graph, those are the inputs, and the arrow coming out of the back is the outputs, and there can be multiple of those. [clears throat]

**[1:33:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5584s)** So can I actually get, uh... So if I do this [inaudible]

**[1:33:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5595s)** Um, no, the, uh... It's a new, uh, representation.

**[1:33:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5599s)** Okay. So I can't actually edit it?

**[1:33:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5601s)** No. You need to click on a node, and edit the target or the edit page.

**[1:33:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5608s)** Yes.

**[1:33:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5610s)** And then it would look at that [inaudible]

**[1:33:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5613s)** Correct. It's one of those, one way.

**[1:33:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5615s)** Got it. [clears throat]

**[1:33:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5619s)** What?

**[1:33:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5620s)** It's called a visual editor, but it's really more of a-

**[1:33:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5623s)** Yes.

**[1:33:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5625s)** Yes. The comment was, "It's, it's called a visual editor, but it's really more of a visual reader," and that is absolutely true. [clears throat]

**[1:33:50](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5630s)** I want to highlight a little subtlety too, when you get to step ten, um, when you first run your prompt flow in Visual Studio Code, um, you're gonna be r- clicking on the Run button once you've viewed the prompt flow itself in the Visual Studio Code environment.

**[1:34:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5645s)** You can see the commands it's running. It's just running a little Python command to, to launch in the YAML file. But what I want to emphasize here is that in reality, everything here is running locally.

**[1:34:16](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5656s)** And in fact, in the usual developer environment, it would be running directly on your laptop or, or a shared machine. In this case, it's running on the GitHub Codespaces environment, which is subbing in for your local environment here.

**[1:34:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5670s)** And the whole idea behind this is you have a very fast, responsive place to try out different prompts, to make sure your connections are working, perhaps testing different types of LLMs, replacing them in the LLM steps, so you can actually figure out, you know, what are the bits of the puzzle that go together to give you a

**[1:34:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5687s)** good experience for the endpoint that you're trying to create just in a local environment. Now, I say local because of course the database is still in the cloud, and the OpenAI endpoint is still in the cloud, but all the orchestration is happening directly on your local machine.

**[1:35:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5701s)** Our next step after this is going to be then publish that prompt flow into Azure inside its own container app, as it turns out, and then that's gonna be a hosted, uh, cloud version of that same prompt flow, which is gonna support the production use, uh, of that endpoint in your application. [clears throat]

**[1:35:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5735s)** Yeah. A side effect of what David just said is that because it's building a Docker container, you can actually customize the environment and add packages. So, um, earlier, we were talking about the differences between Semantic Kernel and Prompt flow.

**[1:35:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5751s)** Uh, one of the nice things with Prompt flow is that, um, it's, it's very interesting for like web developers, uh, because they don't have to care about creating an environment, deploying a Docker environment, scaling it.

**[1:36:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5765s)** Uh, the whole, uh, scaling is done on, uh, automatically by the platform. Uh, so you j- you just need to add packages and you, you, you know, uh, so you can combine an LLM with some packages for some specific processing, um, and the whole deployment is, is done, uh, automatically.

**[1:36:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5783s)** So you can focus on the UI and the user experience.

**[1:36:35](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5795s)** All right. And then let me get to the evaluation.

**[1:36:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5807s)** I

**[1:36:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5807s)** have

**[1:37:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5862s)** a quick question for you. Uh, when we say that, "What else did I purchase?" Does it also fetch like, um, does it also do the embedding or does it skip that?

**[1:37:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5875s)** Because like you technically don't need that, right? Um, like you just need the purchase history for that question.

**[1:38:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5883s)** Um, so in that specific DAG, we will systematically query both the vector database and the, uh, customer information.

**[1:38:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5899s)** So, um, there are, there are two ways to answer that question. Uh, we will still be embedding the question because we still need to query the vector database. But, um, uh, yes, when it comes to, uh, answering the question of, uh...

**[1:38:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5916s)** Can you repeat the question you-

**[1:38:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5918s)** Yeah. It was, uh, what else did I purchase?

**[1:38:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5920s)** Yeah. What else did I purchase? Then, uh, because we will query, um, the, uh, order history from the relational database, the LLM is gonna pay more attention to that part of the context than, uh, the documen- the product documentation side of things.

**[1:38:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5939s)** But it's really... We are really relying at that point on the feature of the LLM to be able to pay attention to what matters.

**[1:39:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5952s)** One more question. So, so, like, if I asked it, like, what else did I purchase? Let's say, what did I purchase in the last month? So it, it... Can it, like, f- uh, form a relational query to-

**[1:39:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5963s)** Not in that specific prompt flow DAG because that specific prompt flow DAG, uh, just returns the, I believe, the last ten orders from the history, is what we do, I think.

**[1:39:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5978s)** Um, and that's it. That's what we put in the context because that, uh, RAG application, you know, is for, uh, workshops and demos. Um, what you're talking about is to do something else, which is text to SQL,

**[1:39:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=5995s)** where you take, you take, uh, a query in natural language, you transform it into a SQL query that you execute against a relational database where you have a filter where date is one month ago or whatever.

**[1:40:11](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6011s)** That's, uh, a similar use case but a different implementation.

**[1:40:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6018s)** And that's also an area to be wary of too because that's an area where prompt injection could come into the fact. If you're cr- forming a SQL query on the basis of user input, you gotta recognize that there might be malicious input in that process, which might generate SQL.

**[1:40:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6034s)** There's still an intermediate step. It's not directly pasting the string into a SQL query, uh, but there still is an opportunity there for, uh, bad actors to control what happens at that SQL generation step.

**[1:40:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6045s)** And, um, and I believe we have a template for that. Uh, I believe, uh, Pamela, uh, has created a template called RAG on PostgreSQL, which is in our, in the same Azure-Samples, uh, GitHub account, um, that does exactly what you're saying.

**[1:41:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6065s)** It, it takes, uh, a natural language query, transforms it into a SQL query, and executes, uh, it on a PostgreSQL database. But you could do the same with, um, Cosmos DB.

**[1:41:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6080s)** So that actually leads me into another topic which I wanted to get to before we, uh, run out of time here today, [clears throat] which is about evaluation. So this is an important step anytime that you put any kind of an LLM-based application into production where users are gonna be providing input to that.

**[1:41:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6099s)** And in this context of a chatbot, the kind of questions you want to ask are [clears throat]

**[1:41:44](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6104s)** did my chatbot give a relevant answer to my user's question?

**[1:41:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6112s)** Was the chatbot's answer grounded in the information that is available in my databases that is part of my RAG flow? Was the chatbot's answer coherent? Was it good English?

**[1:42:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6127s)** Was it understandable? Um, and the other metric that is in that list, which I'm trying to remember right now, is, uh, I'll get back to in a minute. But when you get to step number

**[1:42:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6140s)** thirteen, we're gonna take you through a Python notebook which shows you a process for answering these questions, uh, manually, essentially, and then I'm gonna show you how that's built into the Azure AI Studio platform itself.

**[1:42:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6157s)** But we think of debugging in just regular apps tests and tests that we write for application. That's very simple. It's a yes/no. Like, did the, um, did the application return a positive value when it should be a positive value?

**[1:42:53](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6173s)** Very easy thing to test for in programming style. Much more difficult test to answer the question was, is the answer generated by my chatbot relevant? How would you even program such a thing?

**[1:43:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6189s)** And the answer is, you get an LLM to answer that question. Now, this particular chatbot application we have running on GPT-35 Turbo.

**[1:43:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6200s)** Very cheap, very fast, very reliable LLM. Um, GPT-4o Turbo just came out recently. I haven't played around with it a lot myself, but I imagine that will probably take the place of GPT-35 Turbo in a lot of these applications pretty soon.

**[1:43:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6217s)** Next time we run this workshop, we're gonna switch it over to using GPT-4o.

**[1:43:42](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6222s)** But you've also heard of GPT-4. They are very large, very powerful, um, LLMs that have reasoning capabilities in some sense. Now, you wouldn't wanna use GPT-4 in a production application like this because every time the user types in a chat, not only are they gonna have to wait quite a long time for a response, but it's gonna

**[1:44:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6243s)** cost you a lot of money on the endpoint. In this RAG architecture, GPT-35 works great, as long as you give it the context it needs to answer that question.

**[1:44:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6253s)** But for this testing paradigm, for asking the question, is the answer

**[1:44:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6259s)** "Trail Master jackets are good" to the question, "What jacket should I buy?" Is that relevant? That is the kind of question a powerful LLM like GPT-4 can answer quite readily.

**[1:44:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6272s)** So think about how you might automate that process. You might use the prompt to GPT-4. Given this question and this context, the stuff that we put into the RAG, and this answer,

**[1:44:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6287s)** ask GPT-4 on a scale of zero to five, how relevant is this answer?

**[1:44:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6294s)** How grounded is this answer in the data that I've also provided here? Is that answer coherent? And these are all things that GPT-4 can do quite readily. And we can use the scores in this case that GPT-4 provides as a ranking of how well GPT-35 is doing in our endpoint for generating its answers based on the RAG

**[1:45:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6315s)** process. And that's exactly what goes on here. In this notebook,

**[1:45:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6320s)** at the top of it, you can put in a question. I just ran it on, "Can you tell me about your jackets?" You can have a look at all the code.

**[1:45:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6327s)** You can even see the prompts that it's using to GPT-4 to answer these questions.

**[1:45:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6332s)** And you can see the actual answers that came back are in the next node up here. Here we go. "Hey, Sarah Lee, let me tell you about our jackets.

**[1:45:40](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6340s)** We have two awesome things, awesome options that will give you a previous purchase. Summer Breeze jacket," et cetera, et cetera. So that's the answer that the LLM came back.

**[1:45:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6348s)** This is the context that the RAG process was provided by that it used to generate that answer. And then with all the information, we can ask those questions we just asked.

**[1:45:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6358s)** Was that answer about jackets grounded in Contoso's product database? And GPT-4 ranked that a scale of five. Uh, ra-- uh, so a rank of five on a scale of zero to five.

**[1:46:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6368s)** And likewise, we can ask questions about coherence, fluency, groundedness, and relevance, and we get the answers. Uh, this, this particular question is doing really well. You probably also wanna test out your LLM

**[1:46:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6383s)** on some adversarial types of responses. For example, you might ask it the question, you know, uh, "I want a bright toothbrush."

**[1:46:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6394s)** Now remember, this is a hi- this is a camping store. They don't have toothbrushes. Nothing is gonna come up in the database when we do the RAG search. Well, well, actually, something will come back because we always get back some responses that are somewhat close to our query.

**[1:46:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6408s)** But let's see how our LLM actually does here. When I run this notebook, it's gonna run through those scripts. It's gonna pass that question to our RAG flow, generate the response with GPT-35, and then ask GPT-4 to rank it on those four scripts using the prompts that are linked to in this script.

**[1:47:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6428s)** And when we come back to it, we can see the answer it came back with was, "Hi, Sarah. Since you're into outdoor, uh, adventures, I recommend the Fresh Breeze..."

**[1:47:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6438s)** Where's my scroll bar? Here we go. Fresh Breeze travel something, something like... There it is. There's my scroll bar. Fresh Breeze travel toothbrush. All right. This is interesting. Contoso does not sell a Fresh Breeze travel toothbrush.

**[1:47:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6452s)** Uh, GPT-35 just made that up out of whole cloth. But this is what LLMs do, and we have to test to see whether or not they're doing these kinds of things for the type of use cases that we anticipate.

**[1:47:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6463s)** And we can detect that particular test is not going well. Groundedness, score of one out of five. It really wasn't grounded in our data because there was nothing about toothbrushes in our context data that we provided through RAG.

**[1:47:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6477s)** And similarly, coherence, well, it was in nice English, so it got a f- score of four for coherence, a score of five for fluency, but one for groundedness and one for relevance.

**[1:48:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6488s)** And so now you can think about automating this process. You can think about what are the types of questions that we want our application to do well at. What are the types of questions that we might want to say not give any responses to at all and score accordingly.

**[1:48:23](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6503s)** And I won't go through all the details of this, but when we get into AI Studio,

**[1:48:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6508s)** there is a whole section here on evaluation. Now let me just discard that.

**[1:48:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6516s)** And this is the process where you can actually load into it a bunch of tests, which in this case are not Python code or C# code or whatever. It's responses.

**[1:48:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6526s)** So questions, responses, and context. And then automate the process of evaluating how your endpoint, how your RAG bo-- RAG process does on all those questions. So the next time when you add new products, or next time when you decide to upgrade from GPT-35 to GPT-4o, you've got a series of tests ready to go to evaluate how your

**[1:49:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6548s)** ou-- well your application does in face of those changes. All right. Questions, yeah.

**[1:49:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6553s)** Quick question on that.

**[1:49:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6554s)** Yeah.

**[1:49:14](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6554s)** Um, so for, um, after you've evaluated the model and you sort of understand the performance of it-

**[1:49:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6561s)** Mm-hmm.

**[1:49:21](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6561s)** -what typically are your next steps, and what actions do you take to drive, uh, improvement on the measures that you see there?

**[1:49:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6567s)** That is an excellent question. I have a slide just for that. I honest-- This was not, uh, planned. [laughs]

**[1:49:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6573s)** But it's, this is essentially the LLM Ops, LLM Ops process, which is essentially the same as DevOps, but with a fancier name that gets you lots of funding. Um,

**[1:49:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6587s)** here, here's the life cycle. So exactly the same idea as when we build applications. We go through the ideation process, we figure out our use case, uh, we do some exploration, testing it to our data, we build our basic prompt flow in the LLM case, and we develop our first version of that flow.

**[1:50:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6605s)** And then we actually run it against sample data. This is the evaluation step. We're still very early on the process here. If the evaluations don't give the scores that we're looking for before we put it to production, the next step then is to modify our prompts.

**[1:50:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6619s)** You saw that Jinja template with a bunch of prompts around do this, don't do that. You would modify those until you get the behavior that you're looking for. Maybe you change the process in RAG.

**[1:50:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6628s)** Maybe you chunk- ... the data differently, maybe present it differently to the RAG process. Then once you get satisfied in that process, you would keep on testing that against perhaps, you know, a live user cohort or bring in some testers, bring in a red team to try and break it, and again, go through that same evaluation process

**[1:50:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6646s)** until you're satisfied. And then finally, you'll be ready to actually deploy that to your production.

**[1:50:51](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6651s)** You'd put monitoring in. You'd actually monitor live, um, probably a sample of actual user questions, responses, and have, have, you know, real-time charts. Not real-time charts, actually. Probably daily charts of how your model is doing in scores, like groundedness for the types of questions that you can ask.

**[1:51:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6669s)** And that, that might be detecting, you know, maybe things are drifting because your product set has changed and there are trigger words in your products that are making the, the GPT model do strange thing.

**[1:51:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6679s)** Maybe you've got some adversaries that are coming in to try and hack into your system. That might come up in some of your monitoring scores. And then you go back through that reiteration process to go back and build and augment the model for its next deployment.

**[1:51:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6691s)** Is that the kind of question you're looking for?

**[1:51:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6693s)** Yes, that would be great.

**[1:51:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6694s)** Great. Other questions?

**[1:51:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6697s)** I have one question.

**[1:51:38](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6698s)** Yeah.

**[1:51:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6699s)** You know, right now when we look at the input, you know, from the user, you, you put text. You know, you put what you have purchased or something like that.

**[1:51:47](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6707s)** Mm-hmm.

**[1:51:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6708s)** Can this be improved to take like, you know, graph or PDF file?

**[1:51:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6716s)** I'm not sure my question is clear.

**[1:51:57](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6717s)** Yeah. I, I don't see how graph fits in there, yeah.

**[1:52:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6720s)** Let's say, you know-

**[1:52:00](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6720s)** Oh, a PDF file. Yeah

**[1:52:01](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6721s)** ... PDF file. Let's say-

**[1:52:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6722s)** Yeah

**[1:52:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6722s)** ... I want to input my PO-

**[1:52:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6724s)** Yeah

**[1:52:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6724s)** ... rather than I type something.

**[1:52:05](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6725s)** Yeah.

**[1:52:06](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6726s)** Can this accommodate that kind of re-

**[1:52:08](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6728s)** Absolutely. A- Azure Search, for example, can index PDF files, and then you can do a search to find the PDF file that is most relevant to that user's question.

**[1:52:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6735s)** Mm.

**[1:52:15](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6735s)** You can then extract out from that PDF file context-

**[1:52:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6738s)** Mm

**[1:52:19](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6739s)** ... which is put into the prompt, which is then used to generate the response. And then you can put references back to those source files if it's a trusted user kind of a situation-

**[1:52:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6747s)** Uh-huh

**[1:52:27](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6747s)** ... so they come back to see them. That's how Copilot works, for example.

**[1:52:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6750s)** Okay.

**[1:52:30](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6750s)** Yeah.

**[1:52:31](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6751s)** But still, you know, from the, you know, prompt-

**[1:52:33](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6753s)** Mm

**[1:52:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6754s)** ... you can only input text, right?

**[1:52:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6756s)** For the prompts? Well, yes and no. [laughs] [laughs] Um, this particular example, everything is converted into text. But today we have what we call multimodal models.

**[1:52:45](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6765s)** Yeah.

**[1:52:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6766s)** Uh, GPT-4o, for example, as the prompt you can input not just text, but also images, even audio. Um, not video yet. Um, but-

**[1:52:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6775s)** Not video yet

**[1:52:55](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6775s)** ... but you could set up that RAG application to insert into the prompt the images or the audio or whatever it is you want the LLM to be able to reference.

**[1:53:03](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6783s)** Great. Great.

**[1:53:04](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6784s)** Um, that's still relatively new, 'cause 4o doesn't have all of its multimodal capabilities out yet, but the, the principle exists.

**[1:53:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6792s)** Okay.

**[1:53:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6792s)** Yeah.

**[1:53:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6792s)** Good.

**[1:53:13](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6793s)** And we have, uh, Florence that, uh, we can use.

**[1:53:17](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6797s)** Yeah. Mm-hmm.

**[1:53:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6798s)** Um, and, uh, Florence version two was actually released earlier this week, which is a model which allows you to do image to text. So you can, uh, analyze an image, uh, generate text out of it, and then take the text and give it to GPT, uh, 3.5 or something else.

**[1:53:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6814s)** Aren't you giving a talk about that tomorrow? [laughs]

**[1:53:37](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6817s)** Yes. Well, I mean, briefly. It's one of the things I'm talking about, yes.

**[1:53:41](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6821s)** Okay. And what time is your talk tomorrow?

**[1:53:43](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6823s)** Uh, that's a very good question. I forget. [laughs]

**[1:53:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6826s)** It's in my calendar. I'll take a look. [laughs]

**[1:53:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6829s)** Uh...

**[1:53:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6829s)** Yeah, I'm going to, you know, join us then because that's one, uh, uh, kind of primary request from our team. And right now I have built, you know, this, uh, you know, customized, uh, prompt window, but it can only take text, and now they want to say, "Okay, I want to use PDF file or even JPEG file."

**[1:54:12](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6852s)** So, well, like we said, for J- for JPEG file, you, uh... when GPT-4o, uh, when we make available on Azure, um, the multimodality, uh, capabilities, then you would be able to use it directly.

**[1:54:28](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6868s)** For now, uh, you can use a- another image to text model such as Florence-2 or something else. Uh, for PDFs-

**[1:54:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6876s)** Yeah

**[1:54:36](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6876s)** ... so it really depends exactly what your use case is. Like, is it a transient use case? Are you storing the PDF, uh, long term? Because if it's the latter-

**[1:54:48](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6888s)** Transient

**[1:54:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6889s)** ... okay. So that's... Okay. So we... If it's transient, then, uh, an alternative approach is instead of taking the PDF and storing it into the vector database and indexing it long term, what you can use, we can...

**[1:55:02](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6902s)** Ah. One, two, three. What you can use is do that, um, uh, you, you upload the PDF, you chunk it, and you can actually... The, the algorithms, uh, for embedding the chunks, um, you can actually run them in Python in memory.

**[1:55:18](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6918s)** You don't, you don't have to do it, like, you know, in a long-term vector database. So you can do the chunking and the embedding in memory and actually the vector similarity search function that to, to find what's relevant.

**[1:55:32](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6932s)** You can, uh, execute those functions in memory to provide your users, um, with a transient, uh, ephemeral experience, where they upload the PDF and you query the P- the, the PDF just for the sake of the current conversation.

**[1:55:49](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6949s)** Okay. I think I need to take this offline with you-

**[1:55:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6952s)** Yeah

**[1:55:52](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6952s)** ... because my s- uh, use case is a little bit different. I'll explain a little bit, you know, in detail and then, uh, you can-

**[1:55:58](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6958s)** Sure. Uh-

**[1:55:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6959s)** Oh, yeah

**[1:55:59](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6959s)** ... and you can do it in memory or in a PostgreSQL database or a Cosmos DB. That works, too. And delete the data after, once you're over with it.

**[1:56:09](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6969s)** And the last thing I wanted to say regarding, 'cause that's a good question, is... The last thing I wanted to say is right now, today, you can go to Azure OpenAI, you can deploy the GPT-4 model.

**[1:56:20](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6980s)** And in the chat, they have like a chat section where you can chat with your model.

**[1:56:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6985s)** Yes.

**[1:56:25](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6985s)** There, you can enter images. There, today, right now, you can go there. There you can enter in a picture, and it can do things with it. Like, "Hey, here is a picture of a website.

**[1:56:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6994s)** Can you write the code for the website?" And it will write code according to the picture.

**[1:56:39](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=6999s)** I know this one. I have done that already. And this is more related to RAG, the prompt window.

**[1:56:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=7006s)** Mm-hmm.

**[1:56:46](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=7006s)** And the one I, one I... So far, you know, what I have w- you know, developed can only take text. It cannot take picture-

**[1:56:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=7014s)** And-

**[1:56:54](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=7014s)** ... or any PDF file.

**[1:56:56](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=7016s)** And not to cut you off, 'cause we love these detailed questions, but I've been told that I'm gonna get cut off up here in just a minute. [laughs] Um, and before I do that, I just want to let you all know that, um, we'll be here for a few minutes for in-person questions around, but also come to the

**[1:57:07](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=7027s)** Microsoft booth in Salon Nine. Uh, lots of people there to have, uh, you can ask exactly these kinds of questions of. So please go ahead and do that. Uh, Cedric is also giving a talk tomorrow about multimodal models at, uh, 12:30 PM in Salon 10, so please come on and check that.

**[1:57:24](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=7044s)** But thank you, everybody, to coming today. Um, if you'd like to do this at home, the repository is already in your GitHub accounts, and if you happen to miss that step, there's a QR code where you can get to it there as well.

**[1:57:34](https://www.youtube.com/watch?v=T60Tj25J4Zw&t=7054s)** But thank you, everybody, for coming today, and, uh, enjoy the rest of the conference. [outro music]
