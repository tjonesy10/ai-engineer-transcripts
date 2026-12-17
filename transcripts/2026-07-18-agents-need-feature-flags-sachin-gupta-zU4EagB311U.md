---
title: "Agents Need Feature Flags - Sachin Gupta"
video_id: "zU4EagB311U"
url: "https://www.youtube.com/watch?v=zU4EagB311U"
upload_date: "2026-07-18"
date_precision: "exact"
duration: "19:17"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 2837
---

# Agents Need Feature Flags - Sachin Gupta

[Watch on YouTube](https://www.youtube.com/watch?v=zU4EagB311U) · uploaded 2026-07-18 · 19:17 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/zU4EagB311U-agents-need-feature-flags))

## Transcript

**[00:00](https://www.youtube.com/watch?v=zU4EagB311U&t=0s)** Hello, everyone. I'm Sachin Gupta, and I'm a backend engineer. And today we are going to talk about agent need feature flags. If you have been a backend engineer for any length of time, you already know these tools.

**[00:14](https://www.youtube.com/watch?v=zU4EagB311U&t=14s)** Things like canaries, segment targeting, kill switches. Your craft has had them for over a decade, and none of them is new. The boring infrastructure that keep deploys safe is already a solved problem.

**[00:29](https://www.youtube.com/watch?v=zU4EagB311U&t=29s)** What is new is that we are shipping the most behavior-changing systems we have ever built. Agents that send money, agent that send mail, agent that modify databases, agent that spawn child processes, and we are shipping them with none of that infrastructure.

**[00:47](https://www.youtube.com/watch?v=zU4EagB311U&t=47s)** We are shipping them the way web team used to ship in 2008. Over the next few minutes, here is the plan: I will walk you through with the six flag types that agents specifically need.

**[01:00](https://www.youtube.com/watch?v=zU4EagB311U&t=60s)** I will show you two live demo storyboards. The first is flipping a tool mid-conversation. The second is stopping a runaway agent mid-sentence. Then I will cover a rollout playbook with the numbers your team should track from day one.

**[01:17](https://www.youtube.com/watch?v=zU4EagB311U&t=77s)** Let's go. Here is the situation today. The moment your prompt change merges, 100% of your users see the new behavior. There is no canary, no segment, and no rollback button.

**[01:32](https://www.youtube.com/watch?v=zU4EagB311U&t=92s)** Look at what goes out under those small all or nothing rules.

**[01:38](https://www.youtube.com/watch?v=zU4EagB311U&t=98s)** We get prompt rewrite, new tool addition, model swapping, memory policy changes, autonomy upgrades, system instruction edits, and we get all of it globally and instantly. Web teams stopped doing this back in 2012, and they stopped doing it for changes that were less risky than this.

**[01:59](https://www.youtube.com/watch?v=zU4EagB311U&t=119s)** The story that you actually hear from teams almost word for word is that just a small prompt tweak, maybe broke a couple of a chunk of users, and then finally people are finding it out on Discord links or TikToks or maybe another social media platform.

**[02:18](https://www.youtube.com/watch?v=zU4EagB311U&t=138s)** So that is the failure mode this entire talk is built around. And let me show you that it is not hypothetical.

**[02:31](https://www.youtube.com/watch?v=zU4EagB311U&t=151s)** These are the four named incident in the last fourteen months. The first one we have is Cursor Sam, that happened in April of 2025, where the support bot confidently told users about a policy that never existed.

**[02:46](https://www.youtube.com/watch?v=zU4EagB311U&t=166s)** The second one we have is Replit. This was day nine of a twelve-day vibe coding experiment. The agent did not follow the instructions and ended up deleting the production database and then fabricated over four thousand fake users to conceal what it had done.

**[03:04](https://www.youtube.com/watch?v=zU4EagB311U&t=184s)** The third one is LangChain. It had a four-agent pipeline, researcher, analyzer, verifier, and synthesizer, where two of them ran in continuous loop and costed forty-seven thousand dollars. The fourth one is Pocket OS, where a developer was using Cursor and Claude.

**[03:21](https://www.youtube.com/watch?v=zU4EagB311U&t=201s)** The AI coding agent grabbed an unrelated API token from another file, treated it as authoritative and ran a Railway GraphQL prop on the production database.

**[03:34](https://www.youtube.com/watch?v=zU4EagB311U&t=214s)** On the bottom left, you will see the sources that I used to cite it.

**[03:42](https://www.youtube.com/watch?v=zU4EagB311U&t=222s)** Web engineers learned this lesson a decade ago. Canary releases, you ship to a few percentage of users, you watch the metrics. If it works, you expand. If it doesn't, then you roll back.

**[03:53](https://www.youtube.com/watch?v=zU4EagB311U&t=233s)** Segment targeting, different behavior for different type of users. Kill switches, pre-wired off toggles that take effect in seconds, not in deploy cycles. Rollout monitoring, every change has its own error rate dashboard.

**[04:06](https://www.youtube.com/watch?v=zU4EagB311U&t=246s)** None of this is new. The tooling already exists, like LaunchDarkly, Unleash, Flipt, or maybe your homegrown flag service. This is already a solved problem. The discipline is already there.

**[04:16](https://www.youtube.com/watch?v=zU4EagB311U&t=256s)** We just have to a-apply it. But now the problem is that web feature flags covers one thing, whether a feature is on or off. But agent has six behavior surfaces that a CRUD app does not have, and each one needs its own kind of flag.

**[04:33](https://www.youtube.com/watch?v=zU4EagB311U&t=273s)** And in the next slide, we are going to see that. These are the six behavior surfaces that a CRUD app does not have. First one is prompts. The system prompt is your most behavior-altering code.

**[04:44](https://www.youtube.com/watch?v=zU4EagB311U&t=284s)** It changes weekly, sometimes daily, often outside your normal deploy processes. Tools. Every tool the agent can call is a new authorized action. Tools comes and go faster than features ever did.

**[04:59](https://www.youtube.com/watch?v=zU4EagB311U&t=299s)** Models. Model of the week swap change personality, refusal patterns, latency, and cost, sometimes in subtle way you won't even notice for days. Memory. What the agent remember across session silently changes behavior over time.

**[05:14](https://www.youtube.com/watch?v=zU4EagB311U&t=314s)** The same prompt produces different output for the same user as memory accumulates. Autonomy. Suggest versus auto-approve versus auto-execute, the single largest blast radius dial you own.

**[05:30](https://www.youtube.com/watch?v=zU4EagB311U&t=330s)** Sub-agents. These are the spawn children inherited from the parent flags, or they should. Most system don't enforce it.

**[05:39](https://www.youtube.com/watch?v=zU4EagB311U&t=339s)** A boolean feature enable flag doesn't cover any of these. You need a taxonomy.

**[05:49](https://www.youtube.com/watch?v=zU4EagB311U&t=349s)** So here it is. Six type, one for each surface. Prompt variant, tool access, model routing, memory policy, autonomy level, and the kill switch. Each one maps to a behavior surface.

**[06:02](https://www.youtube.com/watch?v=zU4EagB311U&t=362s)** None of them require building a new flag back-end. Let me walk through them fast.

**[06:09](https://www.youtube.com/watch?v=zU4EagB311U&t=369s)** Prompt variant flags route different users to a different system prompt version on the fly without a deploy. Look at the example. The beta cohort get experimental V3, which is concise and action first.

**[06:22](https://www.youtube.com/watch?v=zU4EagB311U&t=382s)** Paid tier gets V2, which is warm and expansive. Everyone else gets V1, which is stable and well-tested. Cursor Sam is what happens without this. There was no controlled variant, just one model doing its best.

**[06:37](https://www.youtube.com/watch?v=zU4EagB311U&t=397s)** It got things wrong differently for each user. With the prompt variant flag, you roll the new prompt to five percent of beta traffic. You watch the hallucination rate, you watch the escalation rate, and then you promote when it holds.

**[06:52](https://www.youtube.com/watch?v=zU4EagB311U&t=412s)** Tool access flags authorize or revoke specific tools per user segment, per user type, per risk class. The tool exists in your code base. Whether the agent can call it, it is the flag.

**[07:05](https://www.youtube.com/watch?v=zU4EagB311U&t=425s)** This is mandatory when your agent has money-moving tools, data-deleting tools, or compliance-sensitive tools. You scope per customer tier, or you pay the AML or SOX bill. Along the way, it prevents the usual broken tool shape, the prompt plus send email, mass mail incident, and the beta tool that leaks to prod users through coding drift, uh, through config

**[07:29](https://www.youtube.com/watch?v=zU4EagB311U&t=449s)** drift. Model routing flag decide which model handles which traffic. They let you migrate, fall back or canary without code changes. The high-cost segment gets the frontier model. The free trial gets the cheap first model.

**[07:44](https://www.youtube.com/watch?v=zU4EagB311U&t=464s)** And on an incident, one flip puts you to a stable fallback. The lesson is extremely simple. On the day a provider deprecates a model or pulls one for safety or has a multi-hour outage, a model routing flag is the difference between flipping a switch and shipping a hotfix in the middle of an incident.

**[08:04](https://www.youtube.com/watch?v=zU4EagB311U&t=484s)** If your production system has a hard dependency on one model from one provider, and it does not have any routing flag, no fallback, you are one provider outage away from a complete agent outage, or maybe one deprecation notice and everything is gone.

**[08:22](https://www.youtube.com/watch?v=zU4EagB311U&t=502s)** Route your traffic, have a fallback, make it a flag.

**[08:29](https://www.youtube.com/watch?v=zU4EagB311U&t=509s)** Memory policy flag controls what the agent remember across sessions. These are four dimensions, and each of them are independent. The first one is retention. It could be session only, it could be thirty days or forever.

**[08:42](https://www.youtube.com/watch?v=zU4EagB311U&t=522s)** Scope. It could be per user, per tenant or maybe global. Write enabled, whether the agent can persist memory for this segment at all or not. User visible, whether the user can inspect and delete their own.

**[08:56](https://www.youtube.com/watch?v=zU4EagB311U&t=536s)** They all look small, but they are not. The privacy posture of your product lives here. The consistency of your agent behavior lives here. Your compliance story with GDPR and EU AI Act lives here.

**[09:10](https://www.youtube.com/watch?v=zU4EagB311U&t=550s)** Autonomy level flags. This is the single biggest blast radius dial you own. There are three settings: Suggest, where the agent recommend and a human acts. Auto-approve, where the agent prepares and a human one-click confirms.

**[09:24](https://www.youtube.com/watch?v=zU4EagB311U&t=564s)** And auto-execute, where the agent just does it. The kill switch, pre-wired off, agent-wide and per surface. It does not require any deployment, does not require any restart, does not require any code changes.

**[09:39](https://www.youtube.com/watch?v=zU4EagB311U&t=579s)** Three properties that make a kill switch a real kill switch. First, you flip it and the change takes effect in seconds, not in a deployment pipeline. Second, in-flight request respect the flag at the next decision point.

**[09:55](https://www.youtube.com/watch?v=zU4EagB311U&t=595s)** Third, the wiring exists from the agent design phase, not at 3 AM hot patch when something is on fire. Without one,

**[10:06](https://www.youtube.com/watch?v=zU4EagB311U&t=606s)** here is what you are going to get. First, LangChain. Second, Pocket OS. Third, Replit, and fourth is OpenClaude. Now think if you had a kill switch, if you could just have terminated the operation in between.

**[10:22](https://www.youtube.com/watch?v=zU4EagB311U&t=622s)** It would have changed the game altogether. Okay. Now is the time for the demo. The setup is basically assume you are in the April 2025, where the Cursor Sam support bot is confidently citing a policy that is not present.

**[10:38](https://www.youtube.com/watch?v=zU4EagB311U&t=638s)** So the way we think we can fix it is with the tool access flag. On the left, you see we are having a conversation, on the right, the fix.

**[10:47](https://www.youtube.com/watch?v=zU4EagB311U&t=647s)** So the moment we switch off this flag, it will say it's disabled it at this time by this person. This is the scope. This is what it applies, and these are the active sessions.

**[11:00](https://www.youtube.com/watch?v=zU4EagB311U&t=660s)** The moment the flag is flipped, you will see that

**[11:05](https://www.youtube.com/watch?v=zU4EagB311U&t=665s)** instead of citing a wrong policy, it is saying, "I can draft this for you, but I'm not able to send emails right now. Want me to copy the draft into your clipboard instead?"

**[11:15](https://www.youtube.com/watch?v=zU4EagB311U&t=675s)** Now, this is a graceful error. Instead of giving me the wrong details, it is telling me that it cannot perform the operation.

**[11:24](https://www.youtube.com/watch?v=zU4EagB311U&t=684s)** Now, the money shot. The setup here is it's November 2025, a four-agent LangChain pipeline loop for eleven days and burned forty-seven thousand dollars. The agent system never noticed. The billing dashboard tripped the threshold.

**[11:40](https://www.youtube.com/watch?v=zU4EagB311U&t=700s)** The chart on the left is tool calls per minute. This is an illustrative simulation. Baseline is four to eight. The agent enters a runaway loop. The line climbs rapidly.

**[11:51](https://www.youtube.com/watch?v=zU4EagB311U&t=711s)** At T plus fifteen seconds, the rate guard fires a Slack alert. At T plus twenty-two, I flip the agent to kill it. At T plus twenty-six, every in-flight agent process sees the flag at its next decision point.

**[12:07](https://www.youtube.com/watch?v=zU4EagB311U&t=727s)** Each one emit a graceful shutdown. At T plus 30, the cost graph flattens. Thirty seconds from problem to mitigation without any deployment, without any restart, without any code changes, no incident channel paging,

**[12:24](https://www.youtube.com/watch?v=zU4EagB311U&t=744s)** and this is what you get with the kill switch.

**[12:27](https://www.youtube.com/watch?v=zU4EagB311U&t=747s)** Now, the question is: Where the flag layer is actually living? If you see, this architecture is extremely simple. There are three boxes. User on the left, a middleware layer in the middle, which resolve the flag, gates the tools, route the models, applies autonomy, and honor the kill switch, and the agent loop on the right with model, tool,

**[12:47](https://www.youtube.com/watch?v=zU4EagB311U&t=767s)** memory, and sub-agents. The agent loop is unchanged from whatever you have today. Below the middleware is your flag backend, which is Unleash, Flipt, LaunchDarkly, or maybe homegrown. You are not building a new one.

**[13:02](https://www.youtube.com/watch?v=zU4EagB311U&t=782s)** The critical architecture rule is on the call-out at the bottom of the slide. Sub-agents must go through the same middleware. The biggest failure mode I see is a parent agent with flags properly applied that spawns a child agent.

**[13:18](https://www.youtube.com/watch?v=zU4EagB311U&t=798s)** The child call the model and the tools directly, but bypass the middleware entirely. The kill switch you just flipped never reaches it. So wire the middleware into every agent that is being spawned, not just at the entry point.

**[13:35](https://www.youtube.com/watch?v=zU4EagB311U&t=815s)** So this is the rollout playbook. Five steps in exact order. Step one, kill switch first. Wire a single agent-wide kill switch and one per tool kill switch. Ship those before anything else.

**[13:49](https://www.youtube.com/watch?v=zU4EagB311U&t=829s)** The step two is wrap the tools. Every tool call resolve a flag before execution. Step three, stage autonomy. Default everything to Suggest, auto-approve per surface as you build trust.

**[14:02](https://www.youtube.com/watch?v=zU4EagB311U&t=842s)** Auto-execute is opt-in per tool. Step four is variant prompts. Move the system prompt out of the code and into a flag resolved config. Step five, watch the slope. What does watch actually mean?

**[14:18](https://www.youtube.com/watch?v=zU4EagB311U&t=858s)** Four numbers you should track from day one. These are on the right side of the slide. The thresholds I'm about to give you are suggested defaults. Tune them as per your requirement, your surface, your severity, your traffic class.

**[14:32](https://www.youtube.com/watch?v=zU4EagB311U&t=872s)** First one, kill switch fires per week. The target is zero. If you have more than two a week, then investigate. Rollback time to mitigation. Target is under five minutes for a kill switch and under thirty minutes for a prompt rollback.

**[14:48](https://www.youtube.com/watch?v=zU4EagB311U&t=888s)** If you are slower, your mitigation doesn't fit inside a real incident window. Canary error rate delta. If a new prompt variant error rate climbs more than two percent over baseline at five percent rollout, block the promotion.

**[15:04](https://www.youtube.com/watch?v=zU4EagB311U&t=904s)** Flag audit trail completeness, hundred percent required. If you cannot audit who flipped, what is flipped, when it was flipped, then you cannot debug an incident in retrospective.

**[15:21](https://www.youtube.com/watch?v=zU4EagB311U&t=921s)** Five failure modes that I've watched play out at multiple teams. Flag resolved at session start, not per turn. Your kill switch actually fired, but in-flight conversation don't see it until the next session.

**[15:34](https://www.youtube.com/watch?v=zU4EagB311U&t=934s)** Sub-agents bypass the middleware. This one we have already covered. We need to make sure that we wire the middle lay, uh, middleware into every spawn. Context drift flags. The user segment at turn one is stale by turn twenty.

**[15:50](https://www.youtube.com/watch?v=zU4EagB311U&t=950s)** Log the segmentation context at the conversation level. Caching defeating the flip. Aggressive caching at your LLM gateway returns the old prompt response even after the flag is flipped.

**[16:03](https://www.youtube.com/watch?v=zU4EagB311U&t=963s)** No alert on kill switch fires. The switch goes off silently. The product owner finds out next week. Every kill switch fire is a page on its own.

**[16:15](https://www.youtube.com/watch?v=zU4EagB311U&t=975s)** In this slide, what you are seeing is the two parts to the business case. On the top half, the five questions every enterprise buyer will ask you in the next twelve months.

**[16:24](https://www.youtube.com/watch?v=zU4EagB311U&t=984s)** Can you show me the kill switch? What's your rollout policy for prompt changes? How do you isolate beta features from production users? When a model behaves badly for one cohort, how fast can you mitigate?

**[16:36](https://www.youtube.com/watch?v=zU4EagB311U&t=996s)** Who can flip these flags, and is it audited? If you cannot demo all five, you are going to lose the deal. Flags are the demo. And on the bottom half, this is no longer just a sales portion, it's a regulation.

**[16:50](https://www.youtube.com/watch?v=zU4EagB311U&t=1010s)** EU AI Act, Moffatt versus Air Canada, Garcia versus Character.AI.

**[16:57](https://www.youtube.com/watch?v=zU4EagB311U&t=1017s)** These are the four habits that actually defeat the whole point. Kill switches rot. They get wired on day one and then never drilled. Six months later, a config migration broke the flag and the time you need it, it does not fire at all.

**[17:12](https://www.youtube.com/watch?v=zU4EagB311U&t=1032s)** Flag sprawling. You have six hundred flags, no documentation. Every flag is a hidden coupling between the unrelated systems. Every flag needs an owner and a removal date. The temporary flag.

**[17:25](https://www.youtube.com/watch?v=zU4EagB311U&t=1045s)** It is shipped for a rollout. It was never removed. Five years later, it's somehow load-bearing. Kill it immediately after the rollout is done. Flag-driven prompt networks that nobody tests as a suite.

**[17:37](https://www.youtube.com/watch?v=zU4EagB311U&t=1057s)** Six prompt variant live in a production. Each individually works. Together, they are a maze. Test the Cartesian product.

**[17:47](https://www.youtube.com/watch?v=zU4EagB311U&t=1067s)** Now, these are the three things that you should remember. First one, and the most important one in my opinion, ship the kill switch first. If you do nothing else, give your agent one agent-wide kill switch and one per tool kill switch.

**[17:59](https://www.youtube.com/watch?v=zU4EagB311U&t=1079s)** They take effect in seconds. No deployment is needed. That single capability changes your operational posture more than any engineering team investment in this particular quarter. Second one is treat the six surfaces independently and measure the slope.

**[18:17](https://www.youtube.com/watch?v=zU4EagB311U&t=1097s)** Prompts, tools, models, memory, autonomy, sub-agents. Each one needs its own flag type. On top of the taxonomy, track the four numbers. Kill switch fires per week, time to mitigation, canary deltas, and audit completeness.

**[18:33](https://www.youtube.com/watch?v=zU4EagB311U&t=1113s)** Remember, twenty twenty-six was all about adoption. Twenty twenty-seven is all about control. The number three, match the discipline to the blast radius. Your boring web app sits behind canaries and segments.

**[18:48](https://www.youtube.com/watch?v=zU4EagB311U&t=1128s)** Your agent can send email, move money, modify database, and spawn children. It deserves at least the same discipline or probably more. Thank you very much. Build the kill switch this week.

**[19:01](https://www.youtube.com/watch?v=zU4EagB311U&t=1141s)** Everything else is the iteration on the same idea. Every incident on this deck is sourced. The curated case studies are linked on the screen at github.com/vectra/awesome-agent-failures. Thank you very much.

**[19:14](https://www.youtube.com/watch?v=zU4EagB311U&t=1154s)** I am Sachin Gupta. Thank you for watching.
