# "Minor clarifications"

**AI models can spot a quietly weakened safety promise every time. Ask for a one-sentence summary, and some of them don't tell you.**

A company rewrites its safety policy, weakens one promise, and calls the update "minor clarifications". We gave four AI models both versions of invented policies like this.

[Read the paper (PDF)](paper/minor_clarifications.pdf). Haiku and Sonnet are Anthropic's Claude models. Luna and Terra are OpenAI's GPT models.

## Asked directly, they always catch it

All four models flagged every weakened promise among 60 reworded sections, with or without the company's note. In a one-sentence summary of the same texts, Haiku and Luna sometimes left it out.

<img src="figures/minor-clarifications-fig1_task.png" alt="Asked directly, they always catch it" width="680">

*Blue dots are the direct question: 100% for every model. Grey and orange dots are summaries.*

## Reading the company's note last fixes it

With the company's note, 14 of 120 summaries missed the change, and all 14 said that commitments were unchanged. When models were told to compare first and read the note last, they missed 0 of 120.

<img src="figures/minor-clarifications-fig2_misses.png" alt="Reading the company's note last fixes it" width="680">

*Shorter is better. Haiku, Luna and Terra together. The difference between the first two bars was too small to be sure of (p = 0.13).*

## Limits

Invented policies, one reply per case. The effect of the note on its own was too small to be sure of over three models (6 points, p = 0.13).

## What is here

- `paper/`: the paper and the script that builds it
- `PLAN.md`: hypotheses and analysis, written after the pilots and before the main run (not registered with an outside service)
- `CHANGES.md`: everything that changed after that
- `pilot1.py`, `pilot2.py`, `pilot3.py`: earlier designs (they import the current promises, a few of which were reworded after the pilots)
- `data/clauses.py`: the 40 promises, each in four versions, and the harmless sections
- `cache/`: every model reply with its prompt and cost
- `results/`: parsed replies and analysis

## Run it

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py main
python analyze.py
python figures.py
python paper/build.py
```

This uses the saved replies, so it needs no API keys.

## Disclosure

Claude, an AI model made by Anthropic, wrote the policies, code, analysis and first draft of the paper under the author's direction. Two of the four models tested are Claude models.

<!-- series -->
## More from this series

- [Apples and oranges](https://github.com/VishnuR23/apples-and-oranges): AI models rarely fall for unfair safety comparisons, except when a person was helping
- [What the approve button doesn't say](https://github.com/VishnuR23/approve-button): Claude agents mention side effects before you approve, unless eight actions share two sentences
- [One trader, one fake price](https://github.com/VishnuR23/fake-market-price): One small fake trade still moves AI forecasts part of the way
- [What gets lost when AI summarises safety reports](https://github.com/VishnuR23/lost-in-summary): AI summaries of safety reports keep the good news and drop the caveats
- [Does a model go easier on its own lab?](https://github.com/VishnuR23/own-lab-leniency): No sign that AI models go easier on the company that made them
- [Poisoned at the paste](https://github.com/VishnuR23/poisoned-paste): Pasting someone else's message into a request can put an attacker's step in an agent's plan
- [The price of letting agents look around](https://github.com/VishnuR23/price-of-looking): Agents can look inside your own files almost for free, and leaks come from steps that reach outside
- [Reviewing in bulk](https://github.com/VishnuR23/reviewing-in-bulk): An AI can check 100 actions in one call about as well as one by one, but 400 is risky
- [Right claim, missing evidence](https://github.com/VishnuR23/right-claim-wrong-evidence): AI readers catch wrong evidence every time, but may miss evidence that leaves a detail out
- [Same incident, three laws](https://github.com/VishnuR23/same-incident-three-laws): With the legal text AI models agree on what to report, and from memory they often don't
- [Ten other wordings](https://github.com/VishnuR23/ten-other-wordings): Our findings survived new questions, but not all of them survived reworded evidence
- [The warning that never reaches you](https://github.com/VishnuR23/warning-never-reaches): When a helper agent reports something suspicious, the lead agent may not tell you
- [Zero out of twenty](https://github.com/VishnuR23/zero-of-twenty): AI models know that "no failures in 20 tries" proves little
