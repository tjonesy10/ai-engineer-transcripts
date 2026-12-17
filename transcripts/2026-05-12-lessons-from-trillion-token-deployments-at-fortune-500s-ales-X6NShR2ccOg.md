---
title: "Lessons from Trillion Token Deployments at Fortune 500s — Alessandro Cappelli, Adaptive ML"
video_id: "X6NShR2ccOg"
url: "https://www.youtube.com/watch?v=X6NShR2ccOg"
upload_date: "2026-05-12"
date_precision: "exact"
duration: "18:35"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 3071
---

# Lessons from Trillion Token Deployments at Fortune 500s — Alessandro Cappelli, Adaptive ML

[Watch on YouTube](https://www.youtube.com/watch?v=X6NShR2ccOg) · uploaded 2026-05-12 · 18:35 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/X6NShR2ccOg-scaling-reinforcement-learning-lessons))

## Transcript

**[00:00](https://www.youtube.com/watch?v=X6NShR2ccOg&t=0s)** [on-hold electronic music] Hello, everyone.

**[00:15](https://www.youtube.com/watch?v=X6NShR2ccOg&t=15s)** Uh, I am Alessandro Cappelli. I'm co-founder and chief customer officer at AdaptiveML.

**[00:23](https://www.youtube.com/watch?v=X6NShR2ccOg&t=23s)** At AdaptiveML, we build an RL ops platform, as in reinforcement learning operation, that allows large enterprises like AT&T, Manulife, CCS to build, evaluate, and serve in production their own specialized large, large language models.

**[00:45](https://www.youtube.com/watch?v=X6NShR2ccOg&t=45s)** Um, I'm here to show you how reinforcement learning, RL, is not just any other algorithm for post-training, but is an, an algorithm that at its core will bring models to production.

**[01:01](https://www.youtube.com/watch?v=X6NShR2ccOg&t=61s)** Around three years ago, uh, I was part of a team that trained Falcon. Falcon, around three years ago, was one of the most widely adopted, uh, open source models.

**[01:13](https://www.youtube.com/watch?v=X6NShR2ccOg&t=73s)** And we realized with, you know, my team that is actually the core founding team of AdaptiveML, that the gap that was missing between bringing an open source model to production versus proprietary models like of frontier labs like OpenAI was actually reinforcement learning.

**[01:34](https://www.youtube.com/watch?v=X6NShR2ccOg&t=94s)** Ninety-five percent of GenAI pilots fail to reach production. Why that is the case? Uh, I believe it's what we call the myth of the last mile. Here you see, let's say, a time description of what does it get to get to production, which, uh, I believe i-it's false.

**[01:53](https://www.youtube.com/watch?v=X6NShR2ccOg&t=113s)** And this idea is that the hard part is to get to an MVP is to, you know, come up with a demo that looks nice in front of stakeholders, in front of your colleagues, and that is the, the hard part.

**[02:04](https://www.youtube.com/watch?v=X6NShR2ccOg&t=124s)** And then, you know, there will be just the last mile, where the last mile will actually get the model into production. The issue is that most MVP are built on top of proprietary models or are built on top of open source model using instruction fine-tuning.

**[02:18](https://www.youtube.com/watch?v=X6NShR2ccOg&t=138s)** Both of these solutions won't let you systematically improve your solution. They don't integrate in a really systematic and mathematical way what are the defects you might find, uh, in the journey to get to production.

**[02:32](https://www.youtube.com/watch?v=X6NShR2ccOg&t=152s)** I will give you an example. If you test, let's say, your solution and there will be some defects and you're using a proprietary models, all you can do is to change the system prompt.

**[02:43](https://www.youtube.com/watch?v=X6NShR2ccOg&t=163s)** Now, you change the system prompt in one direction, you might have other defects, and there is no really like a really scientific systematic way to improve that system prompt nicely in a way that you can easily monitor.

**[02:55](https://www.youtube.com/watch?v=X6NShR2ccOg&t=175s)** Likewise, for instruction fine-tuning. Best you can do is to iterate over the dataset. That might be expensive. And what after production? Will you keep creating a new dataset every single week?

**[03:07](https://www.youtube.com/watch?v=X6NShR2ccOg&t=187s)** This is what I believe is a more realistic view of what getting to production and beyond actually looks like. Getting to an MVP is not easy, but it's just the first mile.

**[03:20](https://www.youtube.com/watch?v=X6NShR2ccOg&t=200s)** What actually the real journey, the real marathon is to get from an MVP to production and beyond. And the secret to do that is to accelerate model lifecycle. Is to be able to integrate every single feedback you can get from a variety of sources to keep improving your solution.

**[03:39](https://www.youtube.com/watch?v=X6NShR2ccOg&t=219s)** This continuous retraining, refinement, and improvement driven by real client feedback, business metrics, and environmental reward is unlocked in a systematic way only by reinforcement learning.

**[03:52](https://www.youtube.com/watch?v=X6NShR2ccOg&t=232s)** Reinforcement learning, as I mentioned before, my entire point is that by almost by design, by nature, allows to integrate feedbacks in a almost a mathematical way. But reinforcement learning is not just like-- not just that.

**[04:06](https://www.youtube.com/watch?v=X6NShR2ccOg&t=246s)** Compared to other post-training techniques or steering behavior techniques like, you know, prompting and instruction fine-tuning, they all, let's say, reach the same goal, which is steer a model's behavior,

**[04:20](https://www.youtube.com/watch?v=X6NShR2ccOg&t=260s)** but they're not equally effective. Reinforcement learning is disproportionally more effective than instruction fine-tuning and likewise versus, versus, uh, prompting. Reinforcement learning unlocks, let's say, outsized performance. So what does it mean?

**[04:35](https://www.youtube.com/watch?v=X6NShR2ccOg&t=275s)** What you can see in the plot that, you know, you can get the same performance with a RL with respect to SFT with a much smaller model. What it unlocks that actually help you to get to production.

**[04:48](https://www.youtube.com/watch?v=X6NShR2ccOg&t=288s)** RL enabled scale at adoption. What do I mean by that? As you train smaller model, those models will be cheaper to serve at scale, and the tokenomics of your use case will eventually make sense.

**[05:02](https://www.youtube.com/watch?v=X6NShR2ccOg&t=302s)** When you are a big enterprise like AT&T, any use case, any feature that you want to be a commodity, either for internal employees or, you know, any, you know, facing customer features you might think at scale will cost you millions of dollars.

**[05:18](https://www.youtube.com/watch?v=X6NShR2ccOg&t=318s)** As an example, AT&T, they summarize every single transcript that might happen between, you know, a customer and an agent. Just summarizing that costs them millions of dollars.

**[05:31](https://www.youtube.com/watch?v=X6NShR2ccOg&t=331s)** If you can train a model that is much smaller than, you know, uh, you know, a, a ChatGPT or a Sonnet, you will save money. Another things you unlock is that smaller model will be faster.

**[05:44](https://www.youtube.com/watch?v=X6NShR2ccOg&t=344s)** Now, not all use cases require speed, but many of them, they have

**[05:49](https://www.youtube.com/watch?v=X6NShR2ccOg&t=349s)** a threshold of latency That is not just something nice to have, it's a constraint that will prevent you to get into production. Let's say you have a model for customer support that is powering, you know, a speech-to-speech system.

**[06:04](https://www.youtube.com/watch?v=X6NShR2ccOg&t=364s)** You can't go above half of a second. And I would say half of a second is already weird. When you're talking to someone and you g-- and you have to wait half of a second, that's already weird.

**[06:12](https://www.youtube.com/watch?v=X6NShR2ccOg&t=372s)** Ideally, it should be a third of a second, and a third of a second is something you will never get if you're re-- using large language models. You need to use small models.

**[06:20](https://www.youtube.com/watch?v=X6NShR2ccOg&t=380s)** Might be, you know, the latest Gemma, the latest Mistral, the latest Qwen of, you know, in that ten B family, but you can't use m-much larger models. The last thing you unlock is ownership.

**[06:31](https://www.youtube.com/watch?v=X6NShR2ccOg&t=391s)** You will own the data that you give to the model 'cause the model will be trained on your own business data, and you will own the solution. So you don't need to worry about, you know, the latest update of the model that may shift performance underneath your feet.

**[06:48](https://www.youtube.com/watch?v=X6NShR2ccOg&t=408s)** Everything I've said so far, it is true for any use case you might think. I've mentioned summarization. Could have been classification, uh, could have been OCR, could have been anything you can think of.

**[07:01](https://www.youtube.com/watch?v=X6NShR2ccOg&t=421s)** And reinforcement learning is already the better choice. But now we are in the era of agents, and agents actually make everything more complicated. Agents require more tokens, more complexity.

**[07:13](https://www.youtube.com/watch?v=X6NShR2ccOg&t=433s)** There is less room for errors because now agents will have access to the data, will change things in the database connected to, you know, either, you know, internal employees or clients you, you might have.

**[07:25](https://www.youtube.com/watch?v=X6NShR2ccOg&t=445s)** So all of that raises the standard of what can be brought into production, and it raises further question on whether the tokenomics of an agent actually makes sense or not.

**[07:36](https://www.youtube.com/watch?v=X6NShR2ccOg&t=456s)** I mentioned before, you know, just for a summarization use case, you might spend millions. Imagine if you scale an agent to actually ten X the number of tokens.

**[07:48](https://www.youtube.com/watch?v=X6NShR2ccOg&t=468s)** RL advantage that already existed only widens when it comes to, you know, training agents. 'Cause RL at its core was actually made to train robots, you know, to, to train agents, uh, to, to live in an environment.

**[08:02](https://www.youtube.com/watch?v=X6NShR2ccOg&t=482s)** And environments are where, you know, agents actually behave. So RL naturally fits in a narrative where you want to train a model to be, uh, a good agent. Now, there are two scenarios.

**[08:15](https://www.youtube.com/watch?v=X6NShR2ccOg&t=495s)** Uh, either you already have an agent in place. Uh, as an example, you know, like, um, we work for, uh, uh, Manulife, and Manulife already have agents, so they already have a NACA workflow that has been settled.

**[08:28](https://www.youtube.com/watch?v=X6NShR2ccOg&t=508s)** Like, we don't need to recreate it on our side. You can directly plug a model that you might train. Can be, you know, the latest Qwen 3.5 and you can directly train the model on an environment that already exists.

**[08:42](https://www.youtube.com/watch?v=X6NShR2ccOg&t=522s)** If such environment doesn't exist, it can still be built. You can still mock the tools and you can mock if you need one for this specific case, a mock user.

**[08:51](https://www.youtube.com/watch?v=X6NShR2ccOg&t=531s)** Like if you want to create a chatbot that has access to tools, a mock user might be, uh, an LLM. What about the reward? The reward will be just, you know, any business outcome, any KPIs, any LLM as a judge that might define what success looks like to you.

**[09:07](https://www.youtube.com/watch?v=X6NShR2ccOg&t=547s)** Like, was the agent helpful? Was the agent useful? Was the agent using, you know, a tone and a vocabulary that is following, uh, business guidelines?

**[09:17](https://www.youtube.com/watch?v=X6NShR2ccOg&t=557s)** On this topic, uh, two colleagues of mine, Laetitia and João, they recorded a workshop that you might find, you know, on our engineering website that will show you exactly how you can actually train a model by plugging into an existing, uh, environment.

**[09:33](https://www.youtube.com/watch?v=X6NShR2ccOg&t=573s)** When I talk to clients, one of the main, you know, sources of doubt on whether they will ever get to an MVP or to production is because they don't have the data to do it.

**[09:42](https://www.youtube.com/watch?v=X6NShR2ccOg&t=582s)** Data was already an issue before agents. After agent is even more of an issue because agents' training data doesn't exist in the wild. Like, there's no such a dataset you can scrape from the web where, you know, an agent is using tool.

**[09:55](https://www.youtube.com/watch?v=X6NShR2ccOg&t=595s)** Uh, you don't have such, uh, such a dataset. The nice thing is that when you train a model with reinforcement learning and you have an environment and you have a reward in place, basically you just build what is, uh,

**[10:11](https://www.youtube.com/watch?v=X6NShR2ccOg&t=611s)** as a by-product of your, of your environment, you created a synthetic dataset pipeline. Basically, as you have an environment, you can literally create trajectories that are good because the reward that you put in place will tell you what is good and what is not.

**[10:26](https://www.youtube.com/watch?v=X6NShR2ccOg&t=626s)** So basically, you can do rejection sampling and create a dataset that you can use to bootstrap, you know, the first training of a model. And the nice thing is that even though many company don't have the data, uh, exa-- the exact data that is required to train agents, they still have a lot of datasets that can be

**[10:43](https://www.youtube.com/watch?v=X6NShR2ccOg&t=643s)** leveraged to improve the entire experience in the environment. Such data might be, you know, real transcript between a customer and an agent that can be given to the mock user.

**[10:53](https://www.youtube.com/watch?v=X6NShR2ccOg&t=653s)** The mock user can even be trained on that to be the actual realistic person that might be annoying, that might ask things three times in a row. Uh, we work with, you know, like with, with customers like, uh, medical supply, where people might call, they might be in panic.

**[11:07](https://www.youtube.com/watch?v=X6NShR2ccOg&t=667s)** So the correct behavior might be, you know, "I will escalate you, uh, to a, uh, to a human agent," or, "We'll call nine one one for you." And that kind of, let's say, dirty real conversation is something that can be easily mocked by using proprietary, uh, datasets.

**[11:24](https://www.youtube.com/watch?v=X6NShR2ccOg&t=684s)** Where is the human in the loop? Um, RL became famous, uh, in the LLM world thanks to ChatGPT because OpenAI published a blog post where it was saying, "We did RLHF," so reinforcement learning from human feedback.

**[11:40](https://www.youtube.com/watch?v=X6NShR2ccOg&t=700s)** But sometimes the human in the loop, which is nice to hear, sometimes what actually hides behind are expensive annotation campaign. So in my experience, nobody wants to run a, an annotation campaign.

**[11:52](https://www.youtube.com/watch?v=X6NShR2ccOg&t=712s)** It is either ex-expensive or it is really useless because the reality is that people don't wanna do it. But you still want to keep a human in the loop.

**[12:00](https://www.youtube.com/watch?v=X6NShR2ccOg&t=720s)** So where does the human-in-the-loop come in the equation that I just showed you? When you train with RL, the most important thing you want to do is to build a reward signal.

**[12:11](https://www.youtube.com/watch?v=X6NShR2ccOg&t=731s)** A reward signal might come from different sources. Might be a systematic reward when it comes from, you know, does the code run? Is the syntax is correct? It can come from direct KPIs or bit- business outcomes.

**[12:24](https://www.youtube.com/watch?v=X6NShR2ccOg&t=744s)** One of our clients, CCS, the medical supply company I was mentioning before, as, as a customer support system that as any other customer support system, what is trying to maximize is containment rate.

**[12:36](https://www.youtube.com/watch?v=X6NShR2ccOg&t=756s)** Like how many calls are actually brought end-to-end by the model. And that reward, that percentage of calls that actually brought end-to-end is something you can directly maximize. Many other things like was the tone correct?

**[12:48](https://www.youtube.com/watch?v=X6NShR2ccOg&t=768s)** Were the business requirement followed? It's a bit of an open-ended question when it comes to systematic reward, but that issue can be solved with LLMs as judges. So the human-in-the-loop is helping just by defining the rubrics, defining the system prompt to these LLM as judges, and defining these scenarios, as in making sure that it's just aligned with

**[13:09](https://www.youtube.com/watch?v=X6NShR2ccOg&t=789s)** what they see. But this, let's say, activity that, that the human will do will take from few minutes to hours, but they will not take weeks, and you don't have to do it iteratively

**[13:21](https://www.youtube.com/watch?v=X6NShR2ccOg&t=801s)** dozens of times. For everything I mentioned before, RL not being just one algorithm, but the one algorithm that industrializes bringing model into production. In the last two years at Adaptive, we built Adaptive Engine that is an RL ops platform to evaluate, tune, and serve the best LLMs for your business.

**[13:44](https://www.youtube.com/watch?v=X6NShR2ccOg&t=824s)** The Adaptive Engine is an holistic platform where you can observe, train, and serve at once. When I mentioned at the very beginning that the goal is to accelerate the life cycles, that doesn't mean to accelerate training per se, right?

**[14:00](https://www.youtube.com/watch?v=X6NShR2ccOg&t=840s)** You also want to evaluate, be sure that the model is actually behaving, and you want a systematic way to find defect pre and post-production and to act accordingly. This is something you can do only if you have a systematic, holistic approach.

**[14:17](https://www.youtube.com/watch?v=X6NShR2ccOg&t=857s)** Our models are built on top of the best open source models. Any, let's say, m- most open source model you can think of that are available, like the latest Gemma, uh, Gemma 4 that you heard a few days be- uh, ago.

**[14:30](https://www.youtube.com/watch?v=X6NShR2ccOg&t=870s)** The latest Mistral, the latest Qwen, they're all, you know, available in your company, and depending on, you know, the model of your preference, you can start building on, on top of it.

**[14:40](https://www.youtube.com/watch?v=X6NShR2ccOg&t=880s)** And finally, what, what's the catch with RL? The only catch with RL is that reinforcement learning is actually hard. Reinforcement learning is not as easy as changing a system prompt, and it's not as easy as just building a dataset for instruction fine-tuning.

**[14:54](https://www.youtube.com/watch?v=X6NShR2ccOg&t=894s)** Uh, one of the most famous RL algorithms, which is a PPO, uh, requires orchestrating not one but four large language models at the same time. That is where, you know, Adaptive Engine shines because we let you define the rubrics and the rest, but we take care, we take care of the complexity of reinforcement learning by exposing a

**[15:15](https://www.youtube.com/watch?v=X6NShR2ccOg&t=915s)** series of pre-built recipes for you. So you don't need to implement the latest algorithm, say, GSPO, and you don't need to build like, you know, the training recipe to run an actual training.

**[15:28](https://www.youtube.com/watch?v=X6NShR2ccOg&t=928s)** So once again, RL is the one algorithm that will let you bring model into production in a systematic and industrialized way, and all of that is possible with the Adaptive Engine.

**[15:41](https://www.youtube.com/watch?v=X6NShR2ccOg&t=941s)** Thank you very much for your attention. [audience clapping]

**[15:50](https://www.youtube.com/watch?v=X6NShR2ccOg&t=950s)** I have a question about, um, uh, some of the human feedback portion that can get incorporated into RL.

**[15:56](https://www.youtube.com/watch?v=X6NShR2ccOg&t=956s)** Yeah.

**[15:56](https://www.youtube.com/watch?v=X6NShR2ccOg&t=956s)** Uh, for example, um, last year Cursor had a blog post where they outlined how they take human feedback from production data-

**[16:05](https://www.youtube.com/watch?v=X6NShR2ccOg&t=965s)** Yeah

**[16:05](https://www.youtube.com/watch?v=X6NShR2ccOg&t=965s)** ... such as whether or not the tab completion is accepted or not.

**[16:09](https://www.youtube.com/watch?v=X6NShR2ccOg&t=969s)** Yeah.

**[16:09](https://www.youtube.com/watch?v=X6NShR2ccOg&t=969s)** And they constantly use it to update the model.

**[16:12](https://www.youtube.com/watch?v=X6NShR2ccOg&t=972s)** Yeah.

**[16:12](https://www.youtube.com/watch?v=X6NShR2ccOg&t=972s)** Um, in settings like this where an LLM is at play, um, like in a more traditional LLM RL style, you would do like several rollouts per prompt and pick the ones that, uh, work and train on just these samples.

**[16:26](https://www.youtube.com/watch?v=X6NShR2ccOg&t=986s)** Yeah.

**[16:26](https://www.youtube.com/watch?v=X6NShR2ccOg&t=986s)** When it's human feedback and there's a single signal-- uh, a single signal, um, do you do, uh, like replays to, um, have many variations of outputs for that problem and train on it?

**[16:38](https://www.youtube.com/watch?v=X6NShR2ccOg&t=998s)** Or is it effective to just have a single, uh, implicit feedback from production train on as a reward signal?

**[16:45](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1005s)** So I would say, you know, like what, what you ask is how do we, you know, uh, leverage a human feedback? Uh, I would say there's two, let's say, scenarios.

**[16:55](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1015s)** There's a scenario where, you know, sometimes the human feedback is like, uh, it doesn't come from production, right? It comes from, you know, uh, like ten to twenty feedbacks.

**[17:04](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1024s)** I- in that scenario, what we do is that we basically usually use it to improve the LLM as judges, as in that is good, that is bad. Like how does it fit into the current description of, you know, of what you are trying to do?

**[17:18](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1038s)** And the nice thing is that as you go to production, then you will have thousands of such feedbacks. So what we do is that we usually, rather than using-- for LLM as judges, at the very beginning, we just use prompted a really big large language model, say, uh, Qwen, uh, twen- two hundred and thirty-five B.

**[17:33](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1053s)** As we move to production, we have so much data that what we do is that we use this data to train reward models so that we can basically scale that, uh, human feedback in, uh, like to actually train actively the, the LLM.

**[17:46](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1066s)** Got it.

**[17:46](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1066s)** Uh, and then, you know, with respect to, you know, to the question when these feedbacks are not as explicit, but more like implicit, I think it really depends on the specific use case, and then we can build a reward model, uh, accordingly.

**[17:59](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1079s)** You know, because we already have the data, we can have do two different scenarios to see which kind of training actually gives you the best, uh, output, give, uh, the best performance given a certain evaluation.

**[18:10](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1090s)** Got it. Thank you.

**[18:11](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1091s)** You're welcome. Okay. And, um, thank you very much.

**[18:18](https://www.youtube.com/watch?v=X6NShR2ccOg&t=1098s)** Thank you. [audience clapping] [outro music]
