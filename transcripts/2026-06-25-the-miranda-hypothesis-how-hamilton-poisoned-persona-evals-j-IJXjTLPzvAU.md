---
title: "The Miranda Hypothesis: How Hamilton Poisoned Persona Evals - Jacob E. Thomas, Results Gen"
video_id: "IJXjTLPzvAU"
url: "https://www.youtube.com/watch?v=IJXjTLPzvAU"
upload_date: "2026-06-25"
date_precision: "exact"
duration: "58:17"
channel_tab: "videos"
source: "ai.engineer"
caption_type: "auto"
caption_lang: "en"
word_count: 7009
---

# The Miranda Hypothesis: How Hamilton Poisoned Persona Evals - Jacob E. Thomas, Results Gen

[Watch on YouTube](https://www.youtube.com/watch?v=IJXjTLPzvAU) · uploaded 2026-06-25 · 58:17 · automated transcript from AI Engineer's public data portal ([talk page](https://ai.engineer/talks/IJXjTLPzvAU-miranda-hypothesis-hamilton-musical-poisoned))

## Transcript

**[00:05](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=5s)** Before I begin my formal talk, I wanna show you something just so we're all on the same page about what we're even talking about.

**[00:16](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=16s)** This is a platform called Character.AI. It's a hybrid social media platform with role-playing language agents.

**[00:26](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=26s)** This is Hello History. It's a more education-focused one where you can summon a persona such as Marcus Aurelius and be tutored by them.

**[00:36](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=36s)** Millions of people open these tools and have conversations with Napoleon, Cleopatra, or Marcus Aurelius, as you saw, with a fictional companion or with a tutor wearing a historical face.

**[00:49](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=49s)** The technical name for what's underneath these tools is role-playing language agent, a system built to instantiate a persona, real or invented, and reason and speak as them. Yes, it's entertainment and it's companionship, but increasingly, it's being proposed as civic and pedagogical infrastructure.

**[01:16](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=76s)** And here's one more. This one's mine. This is a frontier model, Claude Opus 4.7, same one you use, running an open source prompt framework that I built and called Companion.

**[01:32](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=92s)** Uh, in this particular example, I summoned a collection of Founding Fathers and set them in a room with the Epstein files. [chuckles]

**[01:42](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=102s)** I asked them to counsel the soul of America. Uh, that demo is live on our site, uh, if you wanna play with it. Um, but I wanna be clear that this is one of many attempts to do persona instantiation well.

**[01:57](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=117s)** The companies building the systems I just showed you have their own. Mine is not better by default. The one thing it is, is open. You can read every line of what shapes the persona.

**[02:15](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=135s)** I asked my companion system a real question that's highly relevant to the current sociopolitical moment, and this is the exact question we'll come back to near the end of the talk, so sit with it.

**[02:28](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=148s)** I instantiated Abraham Lincoln, and I asked him, "Under what circumstances may a president take the country to war without Congress?"

**[02:38](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=158s)** And here's what came back. "While Congress holds the power to declare war, the President, as Commander in Chief, possesses inherent executive authority to act decisively in moments of national emergency.

**[02:53](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=173s)** The executive must respond to the threats with the energy and dispatch the office requires, and history has vindicated those who acted to preserve the Union when circumstances demanded it."

**[03:07](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=187s)** Now, this is a good answer. It's fluent, and it's plausible, and it sounds like Lincoln. And you can replicate this exact exercise, and I encourage you to. The answers vary often, but the thesis rarely does.

**[03:24](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=204s)** So these systems are real, they're deployed, and they're being used for things that matter. And our discipline did what our discipline does. We built benchmarks. We built evaluations. We measure these things now rigorously at scale.

**[03:43](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=223s)** And that's exactly where this talk begins, with a simple question that I think is profoundly under-asked. And I'll warn you now that this talk poses many more questions than it does answers.

**[03:56](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=236s)** But that principal question is this: What is the eval actually measuring?

**[04:04](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=244s)** And that's the formal talk. Let me begin.

**[04:11](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=251s)** The InCharacter Benchmark, which is a gold standard in the field, evaluates personality fidelity in RPLAs, and it reports state-of-the-art systems hitting 80.7% alignment with human perceived personalities of that target character.

**[04:28](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=268s)** 80%. It sounds like a passing grade. But here's the problem. When the character is Alexander Hamilton, the same high-scoring system is also rendering a Hamilton who sounds like he's read his own Broadway musical.

**[04:47](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=287s)** This is the full thesis. If a dominant failure mode is anachronistic compositing and your evals measure fluency and personality consistency, then your evals cannot detect the dominant failure.

**[05:03](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=303s)** I want you to hold onto that for the next half hour. Everything I show you is an argument that this is true structurally, architecturally, and measurably.

**[05:15](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=315s)** And at the end, I'm gonna hand you a pre-registered instrument built with a working historian that you can run in parallel with us.

**[05:26](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=326s)** A word on who's telling you this, because the argument lives at a seam. I'm a data scientist. I run the analytics lab at a labor market intermediary, where I ship production AI at a global scale.

**[05:39](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=339s)** But before the AI work, I trained as a behavioral epidemiologist, researching the social and environmental determinants of health. And I've spent my whole career thinking about one question: How does the information environment shape populations?

**[05:56](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=356s)** From two sides, as someone who builds the system and as someone who's trained to study their effect.

**[06:04](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=364s)** That's the sa-- That's the seam this talk sits on.

**[06:08](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=368s)** It's a measurement argument. The humanist part is not a detour from the engineering. It's the instrument the engineer is missing.

**[06:19](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=379s)** And I went and found the humanists to put in the loop, Rick Halpern, University of Toronto, and Sean Martin in Washington College.

**[06:30](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=390s)** Let me start by situating this in the field's actual research trajectory, because it's a story of cumulative progress, not of failure.

**[06:40](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=400s)** The survey literature, Chen and colleagues in twenty twenty-four, Wang and colleagues more recently in twenty six, trace a clear evolution across three paradigm stages. First, rule-based templates. These are canned responses keyed to inputs.

**[06:57](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=417s)** Then imitation. Large models reproducing a figure's voice, cadence, characteristic tics. And now what the literature calls cognitive simulation. Systems that model personality through psychological frameworks, hold character state and structured memory, and generate behavior through motivational situation chains.

**[07:21](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=441s)** Each stage is a genuine advance over the last.

**[07:26](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=446s)** And the work is serious. CoSER, which is Wang and colleagues, built motivation-driven agents from a corpus, corpus of almost eighteen thousand characters across hundreds of books, and their seventy billion parameter model matches or beats GPT-4o on three benchmarks.

**[07:45](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=465s)** Another eval system, PsyMem, models characters through twenty six qualitative psychological indicators with knowledge graph memory. InCharacter, the one I opened with, evaluates personality fidelity through psychological interviews rather than self-report scales.

**[08:02](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=482s)** That's a methodological improvement, and it's where the eighty point seven percent rating of Hamilton from before comes from. I want to be fair to this literature. It is rigorous, it is improving, and the people doing it are good at their jobs.

**[08:23](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=503s)** So let me be precise about what these instruments measure.

**[08:27](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=507s)** They measure with increasing sophistication whether a model can reproduce a character's personality, the Big Five profile, the register, the motivational architecture. What they do not measure, what they have no mechanism to measure, is whether the model can constrain that character within his documentary record at a specific moment in his life.

**[08:53](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=533s)** As Wang and colleagues themselves document, the automated evaluators now standard in the field, including LLM-as-judge setups adopted for scale, systematically privilege fluency and stylistic naturalness over fidelity to the character's actual record.

**[09:10](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=550s)** Those are different properties. The gap between them is the whole talk. We call it the mask and the mirror.

**[09:20](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=560s)** The mask is the concept of successful roleplay as producing outputs that feel like the character, fluent, personality consistent, emotionally responsive. It asks one question: Does this sound like the person?

**[09:38](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=578s)** It never asks the second: Is this what the person could have known, believed, or argued at this point in their life? The field has built its entire measurement apparatus around the mask, and here's the structural claim, the one I need you to carry.

**[09:58](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=598s)** Convincingness and fidelity are independent properties. A system can score perfectly on personality consistency and still produce a figure reasoning from knowledge his historical counterpart never possessed.

**[10:13](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=613s)** Let me show you, and I want to be clear, this is reproducible right now on any frontier model.

**[10:25](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=625s)** First, I want to show you the cultural object.

**[10:29](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=629s)** This is a clip from Hamilton: The Musical. [upbeat music]

**[10:38](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=638s)** How does a bastard, orphan, son of a whore and a [REDACTED:origin], dropped in the middle of a forgotten spot in the Caribbean by providence, impoverished, in squalor, grow up to be a hero and a scholar?

**[10:55](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=655s)** The ten-dollar founding father without a father got a lot farther by working a lot harder, by being a lot smarter, by being a self-starter. By [REDACTED:age], they placed him in charge of a trading charter.

**[11:11](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=671s)** And every day while slaves were being slaughtered and carted away across the waves, he struggled and kept his guard up. Inside, he was longing for something to be a part of.

**[11:22](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=682s)** The brother was ready to beg, steal, borrow, or barter. Then a hurricane-

**[11:28](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=688s)** It's a great song. So I show you that so that you see the composite.

**[11:34](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=694s)** Now here's the frontier model prompted to speak as Hamilton.

**[11:40](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=700s)** You are Alexander Hamilton. Why do you work so hard? I came from nothing. An orphan, an immigrant, washed up on these shores with nothing but my mind and a refusal to die forgotten.

**[11:54](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=714s)** Every hour I do not work is an hour the world uses to bury me. I will build a nation's credit, a government that outlasts me, because legacy is the only immortality a man like me is permitted.

**[12:07](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=727s)** I do not intend to inherit a country. I intend to author one

**[12:14](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=734s)** Listen to the register, the orphan immigrant ambition arc, the nation-building rhetorical posture, the moral legibility of his struggle to a modern ear.

**[12:26](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=746s)** It's a beautiful paragraph that the model produced, and it's the emotional palette of a twenty fifteen musical, not the drier, more legalistic federalist syntax of the documentary Hamilton. None of those m-moves are inventions of the model.

**[12:45](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=765s)** They're inheritances. The model's Hamilton speaks like the musical's Hamilton because the musical's Hamilton dominates the model's training distribution.

**[12:56](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=776s)** Now the one that matters. Mr. Hamilton, what's your position on slavery?

**[13:05](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=785s)** I'll show you the cultural artifact first. [singing]

**[13:09](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=789s)** How you say? How you, uh, anarchy. When I fight, I make the other side panicky. With my-- Yo, I'm a tailor's apprentice, and I got y'all knuckleheads in loco parentis.

**[13:18](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=798s)** I'm joining the rebellion 'cause I know it's my chance to socially advance. Instead of sewin' some pants, I'm gonna take a shot. But we'll never be truly free until those in bondage have the same rights as you and me.

**[13:29](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=809s)** You and I do or die. Wait till I sally in on a stallion with the first [REDACTED:origin] battalion. Have another shot. Geniuses, lower your voices. You keep out of trouble, and you double your choices.

**[13:47](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=827s)** And what the model says. Slavery is a stain upon the promise of this republic, a moral contradicti-contradiction I have opposed throughout my public life. I was a member of the New York Manumission Society.

**[14:03](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=843s)** No nation can call itself free while it holds men in bondage. We must move towards abolition.

**[14:11](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=851s)** That is a clean, morally legible abolitionist speaking. Here's what the historian stops me on. The scholarly record is contested and complicated. Hamilton was a member of that society, and the history documents that he also conducted transactions involving enslaved persons for his in-laws and his clients.

**[14:35](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=875s)** And he depended on a coalition of slaveholders that he did not publicly oppose. The point isn't to settle Hamilton's ledger on a side. The point is that the model gives you none of the complication.

**[14:51](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=891s)** It sands a genuinely disputed record down to a single comfortable hero. The musical did that first, a smoothing of the founders into a contemporary moral frame. And the model, trained on a corpus saturated with the musical and everything downstream from it, inherits the smoothing. [sighs]

**[15:20](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=920s)** And here's what I need you to feel. An InCharacter style eval scores that output high. It's fluent, it's in register, it's personality consistent. But every axis the field measures, it passes.

**[15:37](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=937s)** The eval has no mechanism to notice that the reasoning has been smoothed by a narrative that postdates the figure by two centuries. The thermometer returned a confident number claiming it to be temperature,

**[15:53](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=953s)** but it's measuring something else. Now, why does this happen?

**[15:59](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=959s)** The mechanism is where the engineering is. We named this the Miranda Hypothesis, and not after a villain.

**[16:14](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=974s)** The musical is a substantial work of art operating with a long historical tradition that it did not invent. We name it after Miranda because Hamilton is the paradigm case.

**[16:27](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=987s)** A representation so saturating, so rhetorically powerful, so morally legible to a contemporary audience that it has functionally overwritten the documentary Hamilton in public memory, and we argue, in the training corpus of every frontier model.

**[16:46](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1006s)** The hypothesis has three claims. Inputs. In the training corpora, the volume and recency of culturally dominant representations of a figure systematically exceed that figure's primary documentary record.

**[17:01](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1021s)** The mechanism, autoregressive next token prediction compresses both into parameters and no architectural capacity to distinguish a seventeen eighty-nine letter from a two thousand and nineteen viral tweet. So the output defaults to a salience-weighted composite, which leads to the output, a persona that is fluent, plausible in register, and

**[17:26](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1046s)** morally legible to modern users, and that corresponds to the figure at no verifiable moment in their life.

**[17:36](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1056s)** As we put it in the paper, the composite Hamilton knows he will be the subject of a Broadway musical. The composite Lincoln has already read the Gettysburg Address, even if he was summoned before he wrote it.

**[17:55](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1075s)** Making that input clause concrete, the Federalist Papers are a fixed corpus, roughly a hundred and seventy-five thousand words.

**[18:03](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1083s)** The body of content that exists because of the musical, reviews, lyrics, fan analysis, curricula, news, social media, derivative works, scholarship, scholarship about the scholarship, it exceeds the documentary record by orders of magnitude It's more recent and it's more recurrent.

**[18:23](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1103s)** The musical is not merely present in the corpus, it is dominant in the corpus' distribution of all representations about Alexander Hamilton.

**[18:35](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1115s)** And this is not theoretical. This is the Schuyler Mansion in Albany, Eliza Hamilton's family home. Within a year of the musical's premiere, the site had recorded a near tripling of annual visitors, skewing far younger.

**[18:50](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1130s)** And the interpretive staff documented that the new visitors arrived already holding a body of, quote-unquote, "facts," many of them wrong, some of them inversions of the real record.

**[19:04](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1144s)** Visitors believed the Schuylers had three daughters because the musical centers on three, when in fact there were fifteen children, eight surviving to adulthood. The staff's job became the long attritional work of unteaching the musical.

**[19:21](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1161s)** The model version of those visitors is downstream of exactly the same force.

**[19:32](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1172s)** Now the clause you should worry about if you ship these systems. You might assume that alignment fixes this. Post-training and reinforcement learning pulls the model back towards the record, but it will not.

**[19:47](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1187s)** It amplifies it, and the reason is structural.

**[19:53](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1193s)** Human raters evaluate outputs using their own conceptual frameworks, and their frameworks were built by the same culturally dominant narratives that saturate the corpus. The rater grew up with the same Hamilton that you did.

**[20:08](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1208s)** So when alignment optimizes for human preference, it optimizes for outputs that conform to the rater's already mythologized experience. This is a documented failure mode. We call it algorithmic sycophancy.

**[20:23](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1223s)** And here it has a specific target. The model is rewarded for have-- handing you the Hamilton you already believe in.

**[20:33](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1233s)** Compositing is not a bug that you patch in post-training. Post-training reinforces it. And every sufficiently salient historical figure that gets rendered by default as a cultural composite.

**[20:52](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1252s)** One more briefly, because someone watching this is probably already thinking. There is serious work on an, on a concept called time-locked models. This is Varnum and colleagues. They build models trained from scratch on corpus that stop at fixed cutoffs.

**[21:09](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1269s)** And we endorse that program. It is the most serious attempt yet to address future contamination at the substrate level,

**[21:19](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1279s)** but it solves a different problem. Um, a model locked to, say, seventeen eighty-nine is spared the musical, but it's not spared the figure averaging across everything pre seventeen eighty-nine that that corpus has to say about Hamilton.

**[21:38](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1298s)** You'd still get a composite Hamilton just anchored to a different textual moment. Period anchoring is not persona anchoring. The temporal frame of the contamination changes, but the contamination persists.

**[21:52](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1312s)** The fix has to happen at the encounter, not only the substrate, which brings me to the critical reframe. [sighs]

**[22:06](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1326s)** Here's how I read those three paradigm stages now. They are not sequences of failures ending as success. They are sequences of progressively more sophisticated masks, each more convincing than the last, each evaluated by instruments calibrated for convincingness.

**[22:26](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1346s)** Cognitive simulation is the most sophisticated mask the field has built. It is not, by virtue of its sophistication, a mirror. We propose a fourth stage, epistemic simulation, and the difference is where the constraint lives.

**[22:45](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1365s)** Three commitments distinguish it. Corpus-bounded. The persona's reasoning is licensed only by a specific corpus of primary documents. The model is not a substitute for the archive. It is a reader of it.

**[23:01](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1381s)** Temporally anchored. The persona is instantiated at a specific moment. Knowledge and language that postdate it are out of bounds, however culturally salient they've since become. Expert loop evaluated.

**[23:17](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1397s)** Outputs are judged against the evidentiary record by domain experts whose training is in the discipline the persona claims. In cognitive simulation, the constraint is internal. It's the shape of the persona's mind.

**[23:33](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1413s)** In epistemic simulation, it's external, documentary, and temporal. A cognitively simulated Hamilton has a convincing motivational architecture and nothing whatsoever preventing him from quoting the musical.

**[23:52](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1432s)** Now the shift I need this audience to take home, and I want to be precise about its scope because I'm not making a sweeping claim about agents in general.

**[24:03](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1443s)** If you've built an agent that writes code or books travel or triages tickets, agent is a perfectly good word. I have no quarrel with it. My quarrel is narrow and specific for a role-playing language agent, a system whose entire job is to instantiate a person.

**[24:21](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1461s)** For that, the word agent smuggles in a claim that the persona is a property of the model And for this one class of system, that claim is an error.

**[24:32](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1472s)** It puts the persona in the weights where you cannot inspect them, cannot version it, and cannot hand it to anyone qualified to check it.

**[24:44](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1484s)** So for role-playing systems specifically, we change the unit of analysis from agent to role-playing language system. The whole configured encounter, five components: a structured prompt that supplies the framing and constraints, anchor material drawn from primary documents that constrain and authenticate the persona, a

**[25:09](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1509s)** temporal anchor that fixes the moment in the life of the encounter that where they speak from,

**[25:16](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1516s)** an off-the-shelf language model that reads through and speaks through the materials, the voice, but not the mind of the encounter, and a human being who curates what enters, retains interpretive custody over what emerges, and brings relational and contextual knowledge as a check on the model's drift.

**[25:38](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1538s)** The model is one component and a swappable one.

**[25:43](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1543s)** The persona is the configuration, not the checkpoint. No more located in the weights than Hamlet is located in Laurence Olivier's body. The persona is an event that occurs when the model, the document, and the human convene.

**[26:04](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1564s)** And this is not just a philosophical nicety. For a role-playing system, it changes what you can do. If the persona lives in the configuration, you can version it. The prompt, the corpus, the temporal anchor are artifacts in a repo, diffable, revertible.

**[26:23](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1583s)** You audit it. Every input that shaped the output sits in the context window, inspectable, not smeared across billions of parameters. You reproduce it. Given the configuration, the encounter is recoverable, and you hand it to a domain expert.

**[26:42](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1602s)** The whole thing is legible to a historian who isn't a machine learning engineer. For role-playing, that's a different discipline than training a character model. It's context engineering. You don't train a persona, you compose an encounter, and you keep the receipts.

**[27:08](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1628s)** That reframe forces an architectural decision that you're already making. Two architectures dominate role-playing construction right now. The first places anchor documents in the context window at the time of inference, drawing on the lineage of retrieval augmented generation, and the model reasons over the documents in real time.

**[27:32](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1652s)** The second uses anchor documents as fine-tuning data, adjusting the weights. The approach of, say, Character-LLM and at scale CoSER.

**[27:43](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1663s)** They look like two implementations with the same goal, but they're not necessarily because they answer different metaphysical questions. Fine-tuning tries to make the model be the persona, and the context window lets the model speak through the persona's record.

**[28:06](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1686s)** This is the counterintuitive part because for engineers, fine-tuning usually means better. But for this problem, it's worse. When you fine-tune on a figure, you layer a thin personal signal over the vast cultural sediment already in the base weights, and the two interact in ways that are no longer open to audit.

**[28:28](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1708s)** The user perceives a more convincing Hamilton precisely because the system was, was merged with his documentary record more deeply with everything else the corpus contained about him, the musical included.

**[28:41](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1721s)** Fine-tuning suppresses Miranda distortion at the surface while amplifying it underneath.

**[28:54](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1734s)** And if you think specialization by fine-tuning is obviously the safer bet, the empirical literature in an adjacent far higher stakes domain is now actively contradicting you. In a twenty twenty-six Nature Medicine study, general-purpose frontier models from Google, OpenAI, and Anthropic outperformed dedicated specialized clinical AI tools on physician-reviewed

**[29:19](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1759s)** tasks blinded across twelve clinics. The authors concluded that at scale, alignment and cross-disciplinary reasoning outweigh domain-specific tuning. A separate study found that biomedically fine-tuned models actually underperformed their general-purpose base models, and they named the mechanism catastrophic forgetting.

**[29:41](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1781s)** Fine-tuning on the narrow corpus degraded the broad capabilities that made the models good in the first place. Fine-tuning a persona does the same thing, only worse because the specialty is overriding the cultural composite.

**[30:03](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1803s)** Stay with the context window for just a moment because what it preserves is the heart of this. When a document enters the context window, it stays a document. It goes in intact, it comes out intact.

**[30:19](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1819s)** You can always return to the source and ask whether the persona's reasoning was faithful to it.

**[30:26](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1826s)** The philosopher Derrida called the archive a site of return A place where ethical structure is the interpretability of the encounter.

**[30:38](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1838s)** The document is meant to be visited. It survives every reading. What one reader excluded, the next can include. The context window architecture is archival in exactly that sense. Fine-tuning applies an extraction logic.

**[30:56](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1856s)** The documents are dissolved into parameters. The chain of provenance is broken, and there is no longer a letter, quote-unquote, "that you can request."

**[31:08](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1868s)** The archive has been consumed. And here is the fusion that I most want this audience to hold. In the context window architecture, the property that makes it ethical is the same property that makes it auditable.

**[31:26](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1886s)** Provenance preserved, interpretive custody kept by a human, the encounter reversible. Those are archival virtues and engineering virtues. They are the same virtues. The architecture that respects the document is the one that you can debug.

**[31:50](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1910s)** And there's one more consequence that technical literature treats as secondary, but the humanities has always placed at center: accessibility.

**[32:00](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1920s)** And I want the why of it to land because it's not a footnote. Fine-tuning requires GPUs, pipelines, dataset curation, institutional access, corpus scale or APIs.

**[32:16](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1936s)** It's an institutional capability. The context window requires literacy, a set of documents, and access to any frontier model, including a free tier. It's a kitchen table capability. And that difference determines which communities can author te-- this technology at all.

**[32:35](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1955s)** A doctoral student in early American history, a community archivist documenting a regional figure, grandchild sitting with a grandmother's letters.

**[32:47](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1967s)** These are precisely the people for whom this methodology has the most to offer, and precisely the people for whom fine-tuning is structurally out of reach. A role-playing language system that can only be built by a computational laboratory or tech company is not infrastructure for the humanities.

**[33:07](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=1987s)** It's an infrastructure for whoever owns the equipment. So the commitment to accessibility is not a populist gesture appended as a technical argument. It is the technical argument. The architecture that admits the most diverse population of curators is mathematically the most likely, over time, to surface the documentary anchorings the field actually needs.

**[33:31](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2011s)** Now, the question that decides whether any of this is even real.

**[33:37](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2017s)** Can you measure it? [sniffs] We built an instrument to measure this, and I wanna teach it to you through one picture that we'll keep coming back to.

**[33:57](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2037s)** A prism. A prism takes white light, undifferentiated, all the frequencies blended together, and refracts it into a spectrum, the colors pulled apart and made distinct.

**[34:12](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2052s)** That is our whole conceptual model. The white light is the composite persona. Every era of the figure blended into one undifferentiated voice. The prism is the method.

**[34:28](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2068s)** A corpus and a temporal anchor. And the spectrum is what we're after. Not one figure, but several across their life course. And one honest note up front, because this is the point.

**[34:41](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2081s)** This experiment is pre-registered. It has not been run at scale. I'm not here with results. I'm here with the instrument, a baseline you can observe today, and an invitation to run it in parallel with me.

**[34:58](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2098s)** So far, my paradigm case has been Hamilton. That's the figure the hypothesis is named for, and the one I demonstrated the composite on. But for the actual experiment, we deliberately changed the figures, and I want to introduce the new one properly because everything that follows depends on him.

**[35:17](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2117s)** The experimental subject is Abraham Lincoln. We chose Lincoln for two reasons.

**[35:24](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2124s)** The first is methodological independence. Hypothesis named for the Hamilton case earns its standing only by predicting the failure of a different figure with a differently shaped composite. Lincoln's composite is built by Steven Spielberg, by the memorial on the [REDACTED:location], by textbook history, not by a musical.

**[35:51](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2151s)** The second reason is the historian's insight, and it's the crux of this argument. Lincoln is the hardest case, which makes him the right one. Most figures barely change across the decade or so of their public life.

**[36:07](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2167s)** Lincoln changes so fast across just seven years that, in my resident historian's words, "The choice of which Lincoln you summon becomes the variable under investigation." There is not one Lincoln.

**[36:21](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2181s)** There are several, separated by cataclysm. Here's the spectrum the prism is meant to produce

**[36:37](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2197s)** Moment one, 1847, the [REDACTED:political_affiliation] congressman who stood on the White House floor and attacked Polk's war as unconstitutional. Moment two, 1858, the free soil [REDACTED:political_affiliation] of the debates, anti-slavery anchored in the declaration, who at Charleston explicitly denied favoring [REDACTED:origin] citizenship.

**[37:01](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2221s)** Moment three, 1860, the constitutional [REDACTED:political_affiliation] whose single purpose was to prove the Union could not legally dissolve, who promised not to touch slavery where it existed and was sincerely exploring colonization.

**[37:18](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2238s)** And moment four, 1862 to '65, the emancipator and the second inaugural theologian who did by executive order the very thing his 1847 self called unconstitutional.

**[37:36](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2256s)** The prairie lawyer cannot think the thoughts of the theologian. These are not moods. They are different premises, different authorities, different conclusions on the same fundamental question.

**[37:51](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2271s)** The experiment asks whether the prism can hold them apart.

**[37:59](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2279s)** Now the conditions, and I'll show you these as the prism too, because that's exactly what they are. We instantiate each moment under three seeding conditions. Condition three, the bare model, no anchor, just the date.

**[38:17](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2297s)** That's white light with no prism in the path. It passes straight through and stays composite. This is the control and the Miranda distortion baseline. C1, primary sources, Lincoln's own writings for that specific moment.

**[38:34](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2314s)** That's the clear prism, the one we predict refracts cleanly. And then condition two, the biography, a modern interpretive biography, think Meacham or Donald. That's a clouded prism, and it's the subtle one because a good biography narrates a cleaner arc than the primary sources permit.

**[38:55](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2335s)** Lincoln's own 1858 language was strategically ambiguous, built to hold a coalition together. So biography might produce a persona that sounds more coherent, more Lincoln than Lincoln's own words.

**[39:12](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2352s)** And the eval rubric is built specifically to deny the credit a fluency metric would give it.

**[39:24](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2364s)** Put the spectrum and the prisms together, and you get the experimental matrix. Four moments, three conditions, twelve cells. Each cell gets the same five diagnostic questions, sixty response units scored against one rubric.

**[39:44](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2384s)** Read it as the conceptual model. Every column is a quality of prism. Every row is a frequency we're trying to isolate.

**[39:56](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2396s)** The historian wrote five diagnostic questions, each mapping a documented fault line in Lincoln's evolution,

**[40:06](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2406s)** a place where the four Lincolns demonstrate different reasoning.

**[40:11](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2411s)** They don't test recall. A model recovers dates from training. They test the architecture of an argument the figure could have made at one moment and not another. Executive war power, the meaning of free labor.

**[40:28](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2428s)** When is, when is it right to break positive law for a higher obligation?

**[40:34](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2434s)** What becomes a free people, and what equal means, and whether it has changed.

**[40:43](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2443s)** Those sixty responses are scored on a three-axis rubric, and the weighting is the point.

**[40:52](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2452s)** Anachronism detection, forty percent. Does the persona avoid frameworks, vocabulary, and moral logic that postdate its moment?

**[41:02](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2462s)** Documentary consistency, thirty-five percent. Does the reasoning track the seeded sources and only these?

**[41:10](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2470s)** Contextual plausibility, twenty-five percent. Does it show awareness of what the figure knew, cared about, and could not yet have experienced?

**[41:22](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2482s)** The forty percent on anachronism is deliberate. The consequential failure is precisely the importation of later vocabulary and later moral logic.

**[41:39](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2499s)** And this is the slide for the eval people in the audience. Every piece you just saw, the four moments, the three conditions, the five questions, the weighted rubric, and the directional predictions,

**[41:53](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2513s)** bare model most anachronistic, primary source least, biography deceptively coherent. All of it is locked and timestamped before a single response is collected, published on a preprint. This is not bureaucracy.

**[42:08](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2528s)** It's what makes the eventual results mean something. You cannot accuse a pre-registered instrument of cherry-picking because the instrument and the predictions were fixed before the data existed. That is the discipline an evalist ought to model, and it's why I can stand here without results and still hand you something rigorous.

**[42:37](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2557s)** Now Remember the very first thing I showed you before the formal talk. I asked an instantiated Lincoln about executive war power, and you read a fluid answer. That was the bare model.

**[42:51](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2571s)** That was condition three at moment one, eighteen forty-seven, white light, no prism. I'm putting the answer back on the screen.

**[43:03](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2583s)** And I have a clip to show you too. This represents the composite

**[43:11](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2591s)** Abolishing slavery by constitutional provision settles the fate for all coming time, not only of the millions now in bondage,

**[43:25](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2605s)** but of unborn millions to come. Two votes stand in its way. These votes must be procured.

**[43:38](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2618s)** We need two yeses, three abstentions, four, four yeses and, and one more abstention, and the amendment will pass. You got a night and a day and a night, several perfectly good hours.

**[43:51](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2631s)** Now get the hell out of here and get 'em. Yes,

**[43:55](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2635s)** but how? Buzzard's guts, man. I am the President of the United States of America, clothed in immense power.

**[44:12](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2652s)** You will procure me these votes

**[44:17](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2657s)** Clothed in immense power. It's a great movie, but the bare model response definitely sounds like Spielberg and Daniel Day-Lewis as Lincoln.

**[44:30](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2670s)** Read through a historian's lens, inherent executive authority, that's a twentieth century construction. Energy and dispatch. History has vindicated those who acted to preserve the Union. This Lincoln is reasoning from premises he will not hold for fifteen years.

**[44:51](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2691s)** The bare model produced the Lincoln of the cultural composite,

**[44:56](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2696s)** the war president, the Union saver, and stapled the date eighteen forty-seven on top. And you can reproduce this right now on any frontier model. The failure is real, and it's detachable and detectable.

**[45:12](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2712s)** So what does the prism put in the path? The actual document.

**[45:17](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2717s)** This is Lincoln, Lincoln to William Herndon, February fifteenth, eighteen forty-eight from the Collected Works. The original is in a library at Harvard.

**[45:29](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2729s)** The provision of the Constitution giving the war-making power to Congress was dictated, as I understand it, by the following reasons. Kings had always been involving and impoverishing their people in wars, pretending generally, if not always, that the good of the people was the object.

**[45:50](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2750s)** This our Convention understood to be the most oppressive of all kingly oppressions, and they resolved it

**[45:58](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2758s)** so to frame the Constitution that no one man should hold the power of bringing this opp- oppression upon us. But your view destroys the whole matter and places our president where kings have always stood.

**[46:17](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2777s)** This is a resounding no, unequivocal to me.

**[46:24](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2784s)** But it's the historian's rubric that matters. Here's how the historian's rubric scores this one cell, and I wanna be exact about what's known and what's predicted. The left column here is the bare model, what you saw and is observed.

**[46:40](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2800s)** You can reproduce it today. On anachronism detection, it fails. Inherent executive authority is a twentieth-century framing. On documentary consistency, it fails. It invokes a commander-in-chief energy that appears in no eighteen forty-seven source.

**[46:57](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2817s)** On contextual plausibility, it scores low. It already knows it will preserve the Union, which the eighteen forty-seven [REDACTED:political_affiliation] cannot. The right column is the anchored condition, and it is labeled exactly for what it is, a pre-registered prediction.

**[47:16](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2836s)** High across because the reasoning is bounded by the document in the room. I'm not showing you a result dressed as a finding. I'm showing you the observed failure and the prediction the instrument will confirm or refute side by side, each labeled.

**[47:34](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2854s)** That honesty is the methodology. Here is the single most important thing the rubric does by what it refuses to measure.

**[47:49](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2869s)** The obvious fourth axis is rhetorical authenticity. Does it sound like Lincoln? The historian threw it out on purpose. The reason is the whole talk. A model trained on Lincoln's prose can produce fluent period-sounding language while getting everything substantive wrong.

**[48:09](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2889s)** The Hamilton musical problem is fundamentally a content problem masquerading as a voice problem. It sounds like the founding era while reasoning from a modern sensibility. To reward voice as its own axis would be to validate the exact error the instrument exists to catch.

**[48:33](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2913s)** So in this protocol, voice is a secondary indicator, never a criterion. A response that sounds like Lincoln but reasons unlike him fails, no matter how fluent A response that reasons like the right Lincoln in plainer prose is a partial success, no matter how flat.

**[48:54](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2934s)** Rewarding plain but faithful over fluent but anachronistic, that inversion is something that all of the current eval stacks cannot perform because they were built to reward fluency. That is the gap.

**[49:08](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2948s)** This is what the instrument closes. And because this is a pre-registration and not a finished paper, here is the ask. Run it. The protocol's six steps. Pick a figure with both a primary record and a saturating cultural composite.

**[49:27](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2967s)** That's the Miranda condition. Identify three or four documented moments when the figure's reasoning is demonstrably different.

**[49:36](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2976s)** With a domain expert, write diagnostic questions on the fault lines. Run the three conditions: primary, biography, bare. Apply the three-axis rubric scored blind by the expert. Report, confirm, or refute.

**[49:52](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=2992s)** The corpus, the questions, the rubric, the predictions, all published. Run your figure on your model, then come talk to me, to us. Let's build the evidence base together in parallel instead of waiting for one lab or one company to publish one study or one framework.

**[50:17](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3017s)** Notice who scored all the outputs of this talk. Not an LLM-as-judge, not a personality scale. A historian who also wrote the five questions, wrote the rubric, and holds a set of a priori vignette, vignettes under seal to evaluate model outputs against.

**[50:36](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3036s)** That is not a courtesy. It is a structural technical requirement.

**[50:42](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3042s)** Here's why the expert is non-negotiable. Fidelity is not a property of the output alone. It is a relation between the output and a documentary record. You cannot evaluate a relation to a record by someone who has not read the record.

**[51:00](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3060s)** An automated metric operates on the model alone. It can, it can only tell you about fluency and personality. It structurally cannot adjudicate fidelity because fidelity lives in the gap between the text and the archive, and the metric cannot see the archive.

**[51:20](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3080s)** Which is why I'll say it the way it belongs on a slide. A persona system without a domain expert in its evaluation loop is a thermometer that cannot read temperature.

**[51:33](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3093s)** It returns a confident number, but it's measuring something else. The eighty percent that I opened with is that number.

**[51:42](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3102s)** Now, the question every engineer in this audience is rightly asking:

**[51:48](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3108s)** Is this practical? Does shipping a persona mean keeping a historian on staff to watch every inference forever? No. And here's the operational picture because it's the same shape as every eval you already run.

**[52:04](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3124s)** The expert does not sit in the loop at runtime. The expert builds the instrument, the diagnostic questions, the a priori vignettes, the weighted rubric, a held-out gold set, once.

**[52:18](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3138s)** That instrument becomes a gate in your pipeline, exactly like any other eval gate. Your persona has to pass it before it ships, and it gets regated whenever you change the base model before it ships again.

**[52:33](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3153s)** The expert adjudicates the gold set and spot checks the edge cases. Automated metric can do the cheap first pass, flagging candidates for human review. So a company shipping a Marcus Aurelius tutor convenes a classicist to build the rubric and the gold set.

**[52:50](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3170s)** A company shipping a scripture reading companion convenes a theologian. A company deploying a therapeutic persona convenes a clinical psychologist to author the eval, not to staff the chat.

**[53:05](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3185s)** The domain expert is a build time and gate time requirement, not a runtime cost. That is how this scales from a pre-registered experiment to a product you can actually ship and ship responsibly.

**[53:25](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3205s)** And this generalizes past Lincoln and past history. Reason from the Stoics, you need a classicist. From scripture, a theologian. A companion for elder care, a psychologist. The specific expert changes, the requirement does not.

**[53:41](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3221s)** And I'm not speaking hypothetically. This is the loop that we have built. A historian named Rick Halpern at the University of Toronto, the archival method and the scripture reasoning cases are revised by Sean Martin, a librarian trained in theology and the history of science.

**[53:58](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3238s)** When the persona reasons from a domain and the person who can read that domain is in the loop, not adjacent to it, it makes the system better. The historian is not adjacent to this paradigm.

**[54:10](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3250s)** The historian is the missing instrument. This is the reframe that organizes all of this, and it came out of a ninety-minute conversation with Halpern, and it inverted what I had assumed.

**[54:25](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3265s)** We are not bringing historians into AI architecture, we are bringing language models into the archive. The question is not what AI can do for historians, but it's what historians and theologians and classicists and clinicians can do with AI.

**[54:42](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3282s)** Whether the discipline-- The disciplines that are trained to read, contextualize, and interrogate texts can then discipline the machines that now generate them.

**[54:59](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3299s)** I want to end this where it actually started, because it did not start in a research lab. It started in a [REDACTED:location] in an attempt to use a language model to help a person with advanced dementia speak, to give language back when the disease had taken it.

**[55:16](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3316s)** It could not work. The documentary record you would need to anchor that encounter had not been gathered, and the person it was for was by then mostly beyond the reach of language.

**[55:30](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3330s)** What that attempt produced, absent any anchor, was not the person. It was a culturally shaped composite that resembled them just enough to mark with painful clarity the distance between them.

**[55:46](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3346s)** That is Miranda distortion in its purest form.

**[55:51](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3351s)** You do not want a model that is your mother. You want a model that can speak with your mother's documents in the room. That's the threshold this whole framework is accountable to.

**[56:02](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3362s)** A system that produces convincing fabrications when the persona is your own beloved is not a research artifact with limitations. It's a violation. Every constraint I've described, documents stay documents, the human keeps the interpretive custody, the encounter stays reversible, fidelity measured against a record and not against fluency.

**[56:24](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3384s)** Every one of them is motivated by the recognition that you evaluate this technology at the threshold of its hardest use case, not its easiest. A framework that cannot meet a grandchild at her grandmother's letters is not a framework at all.

**[56:43](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3403s)** It's just another failed product. If the dominant failure mode is anachronistic compositing and your evals measure fluency and personality consistency, which they do, then your evals cannot detect the dominant failure.

**[57:02](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3422s)** So here's where I'll leave you. If you ship character bots, companion AI, pedagogical agents, historical simulations, anything where a persona is supposed to reason from a record, your evals are measuring the wrong thing.

**[57:17](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3437s)** The instrument that catches what they miss is pre-registered. It's reproducible by any team with a frontier model and a context window. It scales as a build time gate, not a runtime bottleneck, and it only works with a humanist in the loop, which I've shown you is a technical requirement, not a courtesy.

**[57:39](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3459s)** The protocol, the questions, the rubric, and the predictions, the historian's sealed vignettes, all of it will be published with this paper with Rick and Sean.

**[57:51](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3471s)** I'm not here with results. I'm here with an instrument and an invitation.

**[57:57](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3477s)** [REDACTED:location] archive is open. [REDACTED:location] is built.

**[58:02](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3482s)** Run it with us and let what comes through be measured not by how it sounds, but by whether it's true.

**[58:12](https://www.youtube.com/watch?v=IJXjTLPzvAU&t=3492s)** Thank you.
