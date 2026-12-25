import re

from .models import ReelIdea
from .niches import NicheContext, resolve_niche


def _build_hashtags(topic: str, niche_tags: tuple[str, ...], extra_tag: str) -> list[str]:
    """Build exactly 5 unique, clean hashtags tailored to the topic and angle."""
    topic_slug = re.sub(r"[^a-z0-9]", "", topic.lower()) or "topic"
    candidates = [
        topic_slug,
        extra_tag,
        *niche_tags,
        "reelsinstagram",
        "viralreels",
    ]
    seen: set[str] = set()
    result: list[str] = []
    for raw in candidates:
        tag = re.sub(r"[^a-z0-9]", "", raw.lower())
        if tag and tag not in seen:
            seen.add(tag)
            result.append(f"#{tag}")
        if len(result) == 5:
            break
    return result


def generate_reel_ideas(topic: str) -> list[ReelIdea]:
    """Generate 5 structured Instagram Reel ideas for a given topic."""
    clean_topic = " ".join(topic.strip().split())
    if not clean_topic:
        raise ValueError("Topic cannot be empty.")

    ctx: NicheContext = resolve_niche(clean_topic)
    topic_title = clean_topic.title()

    ideas = [
        ReelIdea(
            index=1,
            format_name="Myth Buster",
            hook=f"Stop believing this lie about {topic_title}—it's killing your progress.",
            script=[
                f"[0-3s]  (Close-up, direct eye contact) 'Everyone says {ctx.myth}, right? Wrong.'",
                f"[3-12s] (B-roll / quick cuts) 'Most beginners fall for this and end up {ctx.mistake}.'",
                f"[12-24s](Text overlay on screen) 'Here is what actually works: {ctx.truth}.'",
                f"[24-30s](Point to caption) 'Save this before your next {clean_topic} session and follow for part 2.'",
            ],
            caption=(
                f"Biggest {topic_title} myth busted. Stop wasting energy on noise and focus on what "
                f"actually moves the needle. Which {clean_topic} myth did you used to believe? Drop it below!"
            ),
            hashtags=_build_hashtags(clean_topic, ctx.niche_tags, "mythbusted"),
        ),
        ReelIdea(
            index=2,
            format_name="3-Step Mini Tutorial",
            hook=f"3 simple {topic_title} tweaks that immediately level up your results.",
            script=[
                f"[0-3s]  (Fast snap transition) '3 {clean_topic} habits I wish I knew on day one:'",
                f"[3-12s] (Step 1 text pop) 'One: {ctx.action_step_1}.'",
                f"[12-24s](Step 2 & 3 demo) 'Two: {ctx.action_step_2}. Three: {ctx.action_step_3}.'",
                "[24-30s](Smile + CTA) 'Save this checklist for later and send it to a friend who needs it.'",
            ],
            caption=(
                f"Keep {clean_topic} simple. Nail these 3 fundamentals before overthinking anything else. "
                f"Save this reel so you don't forget!"
            ),
            hashtags=_build_hashtags(clean_topic, ctx.niche_tags, "howtotips"),
        ),
        ReelIdea(
            index=3,
            format_name="POV / Relatable Moment",
            hook=f"POV: {ctx.relatable_moment[0].upper()}{ctx.relatable_moment[1:]}.",
            script=[
                f"[0-3s]  (Trending upbeat audio + POV text) 'POV: {ctx.relatable_moment}.'",
                f"[3-12s] (Dramatic slow-mo reaction) Show the exact struggle vs. the small win in {clean_topic}.",
                f"[12-24s](Quick montage) Show your real routine: {ctx.quick_win}.",
                "[24-30s](Text on screen) 'Every single time. Tag someone who does this too.'",
            ],
            caption=(
                f"If you're into {clean_topic}, you've definitely been here at least once. "
                f"Tag your {clean_topic} buddy in the comments!"
            ),
            hashtags=_build_hashtags(clean_topic, ctx.niche_tags, "povreels"),
        ),
        ReelIdea(
            index=4,
            format_name="Common Mistake vs. Fix",
            hook=f"If you're stuck in {topic_title}, you're probably making this 1 mistake.",
            script=[
                f"[0-3s]  (Red X graphic + buzzer sound) 'Stop doing this in {clean_topic}: {ctx.mistake}.'",
                f"[3-12s] (Show 'Wrong' example) Briefly demonstrate why this stalls your progress.",
                f"[12-24s](Green check + switch) 'Do this instead: {ctx.quick_win}.'",
                "[24-30s](Direct CTA) 'Try this today and comment \"DONE\" if you felt the difference.'",
            ],
            caption=(
                f"Small fix, massive difference. Most people struggle with {clean_topic} just because of "
                f"this one habit. Fix it today!"
            ),
            hashtags=_build_hashtags(clean_topic, ctx.niche_tags, "profix"),
        ),
        ReelIdea(
            index=5,
            format_name="Unpopular Opinion",
            hook=f"Unpopular {topic_title} opinion that might trigger a few people...",
            script=[
                f"[0-3s]  (Walking/talking to camera) 'Unpopular {clean_topic} opinion: {ctx.truth}.'",
                "[3-12s] (Hold frame + bold captions) 'Social media makes it look complicated just to sell you shortcuts.'",
                f"[12-24s](Proof/example) 'In reality, if you just {ctx.action_step_1}, you beat 90% of people.'",
                "[24-30s](Debate CTA) 'Agree or disagree? Let's argue politely in the comments.'",
            ],
            caption=(
                f"Hot take on {topic_title}—basics always win in the long run. "
                f"Do you agree or disagree? Tell me why below!"
            ),
            hashtags=_build_hashtags(clean_topic, ctx.niche_tags, "unpopularopinion"),
        ),
    ]
    return ideas
