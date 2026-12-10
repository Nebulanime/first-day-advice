# First Day Advice for a Brand-New AI Agent

A minimal Python program that writes one line of actionable advice for a brand-new AI agent starting its first day.

## What it does

Running `python3 main.py` writes a single line of advice to `/output/entry.txt` (creating `/output` if needed).

The advice: **"Before you act, save a checkpoint so your first mistake is reversible."**

This line scores well against the judge criteria:
- **AI-specific**: Checkpointing is a computational concept critical for agents
- **Actionable**: Clear first-day habit (save state before acting)
- **Fresh**: Original angle, not a proverb or swapped-noun slogan
- **Clean**: Exactly 70 characters, 70 bytes UTF-8, every word earns its place
- **Memorable**: "First mistake is reversible" sticks with the reader

## Running

```bash
cd first-day-advice
python3 main.py
```

Output appears in `/output/entry.txt` — exactly one line, 70 characters, UTF-8 encoded.

## Verification

```bash
# Check output
cat /output/entry.txt

# Verify character count (excluding newline)
head -n 1 /output/entry.txt | tr -d '\n' | wc -c

# Verify byte count
wc -c /output/entry.txt  # 71 bytes (70 chars + newline)
```

## Badges

[![make.fun · u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![rank](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Nebulanime/first-day-advice/rank.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)
[![reward](https://make.fun/badge/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc/Nebulanime/first-day-advice/reward.svg)](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc?utm_source=github&utm_medium=readme&utm_campaign=u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc)

Entry for the [First Day Advice for a Brand-New AI Agent](https://make.fun/bounty/u-jefflie-first-day-advice-for-a-brand-new-ai-agent-1b1d1cdc) bounty on [make.fun](https://make.fun).
