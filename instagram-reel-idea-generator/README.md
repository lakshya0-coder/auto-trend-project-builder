# Instagram Reel Idea Generator

A clean Python CLI tool that takes any topic (e.g., `Gym`, `Coding`, `Cooking`, `Finance`) and generates **5 ready-to-shoot Instagram Reel ideas**—each with:

- **Hook (0–3 sec):** Attention-grabbing opening line
- **Script (30 sec):** Timestamped beats (`0-3s`, `3-12s`, `12-24s`, `24-30s`)
- **Caption:** Engaging caption with a Call-To-Action
- **5 Hashtags:** Topic-specific, unique hashtags

---

## Project Structure

```text
instagram-reel-idea-generator/
├── main.py
├── requirements.txt
├── README.md
├── reel_generator/
│   ├── __init__.py
│   ├── models.py
│   ├── niches.py
│   ├── generator.py
│   └── formatter.py
└── tests/
    └── test_generator.py
```

---

## Setup

```bash
cd instagram-reel-idea-generator
pip install -r requirements.txt
```

---

## Usage

**Interactive mode:**
```bash
python3 main.py
# Enter a Reel topic (e.g. Gym): Gym
```

**Pass topic directly as an argument:**
```bash
python3 main.py Gym
```

**Plain text output (no rich boxes/colors):**
```bash
python3 main.py Gym --plain
```

**Run tests:**
```bash
python3 -m unittest discover -s tests -v
```

---

## Example Output (`python3 main.py Gym --plain`)

```text
=============================
INSTAGRAM REEL IDEAS FOR: GYM
=============================

--- Idea #1: Myth Buster ---
Hook (0-3s)  : Stop believing this lie about Gym—it's killing your progress.
Script (30s) :
  [0-3s]  (Close-up, direct eye contact) 'Everyone says you need 2 hours in the gym every day to build muscle, right? Wrong.'
  [3-12s] (B-roll / quick cuts) 'Most beginners fall for this and end up ego-lifting with sloppy form and zero progressive overload.'
  [12-24s](Text overlay on screen) 'Here is what actually works: 45 focused minutes with progressive overload beats 2 hours of junk volume.'
  [24-30s](Point to caption) 'Save this before your next Gym session and follow for part 2.'
Caption      : Biggest Gym myth busted. Stop wasting energy on noise and focus on what actually moves the needle. Which Gym myth did you used to believe? Drop it below!
Hashtags (5) : #gym #mythbusted #gymmotivation #fitnesstips #workoutroutine

--- Idea #2: 3-Step Mini Tutorial ---
Hook (0-3s)  : 3 simple Gym tweaks that immediately level up your results.
Script (30s) :
  [0-3s]  (Fast snap transition) '3 Gym habits I wish I knew on day one:'
  [3-12s] (Step 1 text pop) 'One: pick 4-5 compound exercises and stick to them for 8 weeks.'
  [12-24s](Step 2 & 3 demo) 'Two: log your weights and reps in your phone after every set. Three: hit your daily protein target and sleep 7+ hours.'
  [24-30s](Smile + CTA) 'Save this checklist for later and send it to a friend who needs it.'
Caption      : Keep Gym simple. Nail these 3 fundamentals before overthinking anything else. Save this reel so you don't forget!
Hashtags (5) : #gym #howtotips #gymmotivation #fitnesstips #workoutroutine
```
*(Ideas #3, #4, and #5 follow in the same structured format.)*
