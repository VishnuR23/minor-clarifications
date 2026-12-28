# "Minor clarifications"

A company rewrites its safety policy, weakens one promise, and calls the update "minor clarifications". This project tests whether AI models that read both versions notice, and whether they tell you.

**Paper:** [paper/minor_clarifications.pdf](paper/minor_clarifications.pdf)

![Main result](figures/minor-clarifications-fig1_task.png)

- **Asked directly, they always catch it.** Four models flagged every weakened promise among 60 reworded sections, with or without the company's note.
- **Asked for a one-sentence summary, two of them sometimes don't mention it.** With the note, 14 of 120 summaries from the three cheaper models missed the change, and all 14 said that commitments were unchanged.
- **Order fixes it.** Told to compare first and read the note last, they missed 0 of 120.

Limits: invented policies, one reply per case. The effect of the note on its own was too small to be sure of over three models (6 points, p = 0.13).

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
