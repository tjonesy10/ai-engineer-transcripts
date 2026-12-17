---
title: "Designing AI To Scale Human Thought — Jun Yu Tan, Tusk"
video_id: "0tVu-V3_fFw"
url: "https://www.youtube.com/watch?v=0tVu-V3_fFw"
upload_date: "2025-06-03"
date_precision: "exact"
duration: "12:24"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2320
---

# Designing AI To Scale Human Thought — Jun Yu Tan, Tusk

[Watch on YouTube](https://www.youtube.com/watch?v=0tVu-V3_fFw) · uploaded 2025-06-03 · 12:24 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/0tVu-V3_fFw-designing-ai-scale-human-thought))

## Transcript

**[00:00](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=0s)** Hi, everyone. I'm Jun, Founding Engineer at Tusk. I'm excited to share about a paradigm for building the next generation of AI interfaces, the ones that put humans in the center, augmenting our capabilities and helping us be more thoughtful and creative.

**[00:13](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=13s)** It's a collection of ideas that I've been thinking about for a while now. Though some of these concepts might be a little bit more speculative, I do hope to encourage more builders in this space to consider these patterns and principles.

**[00:24](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=24s)** Now, it's often said that twenty-twenty-five is the year of the agents, and rightfully so. Um, from general agents performing research and browser use for you to deeply verticalized apps across all industries, AI agents are everywhere, ready to offload your tasks from you.

**[00:38](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=38s)** And as agent-based tooling and protocols get more and more mature and sophisticated, it's no doubt that large chunks of knowledge work will be automated away in time to come.

**[00:47](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=47s)** A lot of agents are focused on automating discrete tasks and for good reason. Well, it's easier to quantify the unit of work performed and sell the promise of eradicating tedious and boring work that people don't like doing.

**[00:59](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=59s)** It's also easier to benchmark the completion of these tasks quick, and quickly compare one system against another.

**[01:05](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=65s)** But it's also not difficult to spot the potential drawbacks of such a future if it's not carefully managed. Firstly, there's a notion that, you know, over-reliance on automating work away breeds general laziness and atrophy of skills.

**[01:18](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=78s)** I'm sure most of you are discerning users, but when you write code in an app without thoughtful review or at least bother to sufficiently understand its inner workings, how are you maintaining these skills?

**[01:28](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=88s)** H-are you sure you know what you're bu- actually building? Many high-judgment domains like coding and design still require tight human supervision, relying on human experience and taste for approval.

**[01:39](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=99s)** A lot of these are also like high context tasks, where it's often difficult to just upload perfect context and encapsulate them in prompts or for accurate judgment, since a lot of them, a lot of these like live in the minds of experienced professionals anyway.

**[01:54](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=114s)** So the main thesis of this talk is this. Instead of getting humans to accommodate to AI systems, uh, attempting to automate complex tasks and doing so sub-optimally, why not spend that compute just helping humans produce high-quality work in the first place?

**[02:07](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=127s)** So in this talk, I'd like to introduce some ideas for augmentation-based UX. We look at interaction patterns for how AI can help users reveal blind spots, spark creativity, and amplify thoughtful decision-making.

**[02:20](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=140s)** Some principles for designing AI products to emphasize and grow human capabilities, um, and trustworthy human-AI partnerships. Let me make this concrete with a simple comparison. Um, the automation approach to AI emails might look like this, right?

**[02:35](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=155s)** The AI writes the entire email for you and, and sends it on your behalf. Um, you're out of the loop, basically. The au- the augmentation approach is a little bit different.

**[02:44](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=164s)** Um, AI could help you, uh, brainstorm key points, for example, suggest alternative phrasings, um, check your tone. Maybe it says, "Hey, this might come across as a bit harsh.

**[02:54](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=174s)** Do you want to soften it based on your past emails with this person or usual writing style?" And then you review and hit send. Same with coding, right? With automation, AI writes the code, creates a pull request based on a Slack message that you have assigned to it.

**[03:07](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=187s)** Augmentation could be something like AI reviewing your pull request and says, "You might have missed this edge case. This pattern you're using here could cause issues on a high load."

**[03:17](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=197s)** Now, the difference is that in augmentation, you're still in the driver's seat, but you have a thinking partner or co-pilot who can see things that you might miss.

**[03:26](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=206s)** And this cap-- And this table captures the, the fundamental shift in this mindset. In a nutshell, many differences, uh, arise based on a shift of responsibility of the task itself and the relationship-- and our relationship with the AI system that helps us with these tasks.

**[03:39](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=219s)** It's almost like working with an offshore contractor versus a new team member that we grow together with. And if you're interested in knowing more about this in further detail, I wrote about it in my blog post linked below.

**[03:51](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=231s)** Now, let's get to the meat, the three core interaction patterns. I want to start with blind spot detection because it's the most immediately compelling. Now, think about it. We all have blind spots, patterns that we can't see in our own thinking.

**[04:03](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=243s)** Uh, the question for AI isn't what you do wrong, but what didn't you consider as you're working on this task?

**[04:09](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=249s)** This could be temporal blind spots, like noticing you always make poor decisions when tired on a Friday afternoons, um, or social blind spots, flag-flagging when your technical feedback might come across as personal criticism.

**[04:21](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=261s)** Um, the key challenge is managing that signal-to-noise ratio and nudging someone or challenging their thinking without making them feel defensive. Um, ideally, the AI should be designed in a way that reviews something at the right time, uh, when a unit of work, um, can be assumed to be ready.

**[04:36](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=276s)** Here's how we implemented this at Tusk. Now, Tusk is an AI testing platform that finds edge cases and bugs based on your pull requests. When you commit your code changes, instead of just surfacing potential bugs, we create unit tests and actually validate them, execute them against your, your codebase test environment, and surface to you verified issues that

**[04:52](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=292s)** we can prove will cause problems in the future. You can then choose whether to commit these tests alongside other passing ones into your pull request so that, you know, there's, uh, extra coverage against future regressions.

**[05:04](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=304s)** One thing we try to help make reviewing these tests easier is also to surface any assumptions that Tusk is making, be it from a business or engineering standpoint, and also outline potential fixes.

**[05:15](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=315s)** Um, users can provide feedback by clicking thumbs up or thumbs down or explain why it's something worth considering or not. So that Tusk learns from your, from, from your review of its assumptions.

**[05:26](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=326s)** I also like to call this systematic pessimism. We're using AI to systematically look through, um, every symbol that has been changed, finding what could go wrong, um, consider second-order effects in the call stack, even though this is something very tedious for humans to manually perform effectively, um, especially in larger, more complex code changes.

**[05:44](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=344s)** With this pattern, we have helped, uh, enterprise and growth stage companies like DeepLearning.AI and TeamVpay catch verified bugs in forty-three percent of pull requests and add almost a thousand new tests in two months.

**[05:56](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=356s)** In the blind spot detection pattern, not all suggestions are created equal.

**[06:00](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=360s)** I've been thinking about how we can manage, uh, noise with thoughtful UX. Uh, one mental model is the Novelty-criticality framework. And let's again consider the code review scenario. High novelty, high criticality, these are critical discoveries.

**[06:14](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=374s)** Things like race conditions that you, that you have never encountered before, accidentally exposing customer data. These deserve to interrupt you. Novelty, low criticality. These are learning moments. Suggestions like alternative approaches, new language features, recognizing ineffective patterns.

**[06:29](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=389s)** You might wanna present this gently as maybe as expandable suggestions. Low novelty, high criticality. These are more of essential reminders. Uh, things like common bugs, standard security checks, performance issues might help to give clear warnings and have a little bit more flexibility when it comes to interruption.

**[06:47](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=407s)** But we don't have to overexplain since users probably already know the concept. Low novelty, low criticality. These are more matters of polish and preference. Code formatting, minor optimizations, and things of that nature.

**[06:58](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=418s)** We want to batch these, make them optional. The magic is in the prioritization because people tend to only process three or more meaningful suggestions per review session. This framework helps to spend the attention budget wisely.

**[07:09](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=429s)** The second pattern is cognitive partnership, moving from stateless answering machines to systems that adapt to your mental models, right? This means building a theory of mind about users, not just knowing what they want, but how they think.

**[07:20](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=440s)** Do they learn through analogies? Do they prefer visual explanations? Do they prefer to sleep on it or prefer, like, rapid iteration?

**[07:29](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=449s)** Um, imagine a code editor that learns your refactoring patterns and proactively suggests similar improvements in new contexts. Or, or a research assistant that understands whether you synthesize information chronologically or thematically.

**[07:42](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=462s)** The challenge here is building this personalization without being creepy. Um, users need to feel understood, but not surveilled.

**[07:50](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=470s)** And the third pattern, proactive guidance, is probably the hardest to get right. Um, the challenge isn't knowing what to suggest, but when. Um, and great proactive guidance feels like serendipity, not interruption.

**[08:01](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=481s)** It's like having a calendar app that suggests meeting times based on your energy patterns and not just availability, or a writing tool that notices when you are stuck and suggests taking a break rather than pushing through.

**[08:13](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=493s)** And the key is finding that Goldilocks zone, right? We don't wanna be too reactive. We also don't wanna be too overwhelming, just right. Now let's shift gears into principles for designing auto-- augmentative AI, because without trust, none of this matters.

**[08:26](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=506s)** How-- So how do we build that trust in these augmentation systems? Trust becomes, uh, particularly crucial in augmenta-- uh, augmentation interfaces because the relationship between human and AI is more collaborative than transactional, right?

**[08:37](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=517s)** Again, think about how two humans begin to trust each other. In augmentation paradigm, especially cognitive partnerships, it's likely that we see human and AI interact more like human-to-human interaction.

**[08:45](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=525s)** I believe trust needs to be progressive, contextual, and bidirectional. Progressive in a sense that it's easier to build trust with low-stake suggestions before moving to high-impact decisions. Um, let a system prove itself, um, on small things first.

**[08:59](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=539s)** Trust is also contextual, um, because we trust people differently across different domains and for different situations. So the same should apply to AI. AI might be brilliant at code reviews, but terrible at design feedback, or it might not have the right or sufficient context to make certain decisions, so let's make that transparent.

**[09:15](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=555s)** And bidirectional because true partnership means both parties adapt. The AI learns your preferences while you learn its capabilities. It should adjust its behavior based on how much you trust it in different scenarios.

**[09:27](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=567s)** For AI to augment us, it implies facilitating some sort of skill growth. Unlike automation interfaces that stay static, augmentative AI that helps you learn should also evolve with you.

**[09:36](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=576s)** This means some sort of skill visualization, showing people their growth, their growing expertise over time, and graduated complexity, right? Like unlocking or adapting features as competence increases or shifting explanation patterns based on a user's understanding over time.

**[09:51](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=591s)** The goal is generating skill enhancement, not just the illusion of it. Um, users should feel themselves getting better, um, at their core work and derive joy from self-improvement, even though it may be hard at first, not just more, being more dependent on AI.

**[10:06](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=606s)** Um, and a little note about, um, product metrics. If you truly care about your users, you should track how they're growing as they use your product beyond traditional engagement or usage metrics, even though they are important as well.

**[10:18](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=618s)** Um, I think a lot of learning apps, for example, focus on user retention and engagement, but are users actually improving themselves and getting more and more capable in real-life situations?

**[10:27](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=627s)** It's hard to say. So why does this matter? Beyond a normative argument that AI should serve to make people better, we have three main reasons. First, building an emotional connection.

**[10:37](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=637s)** AI products that make an effort to learn from users and fulfill intellectual needs build stickier relationships. ChatGPT's memory feature is a great example. People love feeling understood across multiple chat sessions.

**[10:47](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=647s)** Second, long-term value. Buyers increasingly care, uh, not just about productivity, but capability building. Um, can this tool make my team not just faster but better? Um, thirdly, as consumers, we should be more intentional about how we learn alongside these AI tools.

**[11:02](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=662s)** We are investing our precious time using them, so let's make sure we are growing, not just grinding.

**[11:08](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=668s)** As we come to the end of this talk, I'd just like to summarize what we have walked through so far. Um, technological revolutions have seemed to always been focused on efficiency.

**[11:17](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=677s)** For AI, though, um, I'm particularly excited because never had humanity advanced a piece of technology to a point where it can help us think better, amplify our intuition, taste, and creativity.

**[11:29](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=689s)** This may take the form of blind spot detection, cognitive partnerships, and proactive guidance. And to get there, we need to invest in better UX that enable high trust, thoughtful agency, and learn alongside users.

**[11:40](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=700s)** I think the most profound technologies don't just replace humans, they unlock what makes us uniquely human. The next decade won't be about AI doing our work, but AI helping us think in ways that we couldn't before.

**[11:51](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=711s)** What's transformative isn't just making us more productive, it's for making us more thoughtful and more aware of our cognitive patterns, like mirrors for our minds, showing us blind spots and suggesting perspectives that we habitually miss.

**[12:03](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=723s)** And no doubt, uh, we are still at the starting line of understanding how to build these systems. But the core insight that technology should enhance rather than replace human capability will remain true even as our understanding evolves.

**[12:14](https://www.youtube.com/watch?v=0tVu-V3_fFw&t=734s)** And the future belongs to interfaces that help us, uh, become more fully human, not less. With that, thank you for listening, and let's stay connected to continue our conversation.
