from dataclasses import dataclass


@dataclass(frozen=True)
class NicheContext:
    """Domain-specific context used to make reel ideas sharp and relevant."""

    mistake: str
    myth: str
    truth: str
    quick_win: str
    relatable_moment: str
    action_step_1: str
    action_step_2: str
    action_step_3: str
    niche_tags: tuple[str, ...]


NICHE_PRESETS: dict[str, NicheContext] = {
    "gym": NicheContext(
        mistake="ego-lifting with sloppy form and zero progressive overload",
        myth="you need 2 hours in the gym every day to build muscle",
        truth="45 focused minutes with progressive overload beats 2 hours of junk volume",
        quick_win="track every set and add just 1 rep or 2.5 kg each week",
        relatable_moment="walking into the gym tired and hitting a surprise PR anyway",
        action_step_1="pick 4-5 compound exercises and stick to them for 8 weeks",
        action_step_2="log your weights and reps in your phone after every set",
        action_step_3="hit your daily protein target and sleep 7+ hours",
        niche_tags=("gymmotivation", "fitnesstips", "workoutroutine", "gymreels", "musclebuilding"),
    ),
    "fitness": NicheContext(
        mistake="skipping recovery and changing workout plans every week",
        myth="sweating more means you're burning more fat",
        truth="consistency, calorie balance, and strength progression drive real results",
        quick_win="aim for 8,000+ daily steps alongside 3-4 strength sessions",
        relatable_moment="saying 'just 5 more minutes' on cardio and actually finishing",
        action_step_1="set a realistic weekly schedule you can actually repeat",
        action_step_2="focus on whole foods and 80% consistency over perfection",
        action_step_3="measure progress with strength logs and photos, not just the scale",
        niche_tags=("fitnesstips", "fitnessmotivation", "workoutreels", "healthylifestyle", "fitnessjourney"),
    ),
    "coding": NicheContext(
        mistake="watching 10 hours of tutorials without writing a single project",
        myth="senior developers never Google basic syntax",
        truth="reading docs, debugging errors, and shipping small projects teaches 10x faster",
        quick_win="build one tiny CLI or web tool this weekend and push it to GitHub",
        relatable_moment="spending 2 hours debugging only to find a missing semicolon or typo",
        action_step_1="pick one language and build a 50-line tool from scratch",
        action_step_2="read the error traceback carefully before copying into search",
        action_step_3="refactor your code once it works and write 3 basic tests",
        niche_tags=("codinglife", "programmingtips", "developer", "learntocode", "techreels"),
    ),
    "cooking": NicheContext(
        mistake="overcrowding the pan and cooking everything on max heat",
        myth="restaurant-style food needs 20 fancy ingredients",
        truth="heat control, proper seasoning, and fresh aromatics do 90% of the work",
        quick_win="toast your spices and salt in layers instead of only at the end",
        relatable_moment="tasting the sauce 'just to check' until half the pan is gone",
        action_step_1="prep and chop all ingredients before turning on the stove",
        action_step_2="preheat your pan properly before adding oil or protein",
        action_step_3="finish with a squeeze of acid like lemon or vinegar to brighten flavor",
        niche_tags=("cookingtips", "easyrecipes", "homecooking", "foodreels", "kitchenhacks"),
    ),
    "finance": NicheContext(
        mistake="investing in hype trends before building an emergency fund",
        myth="you need a huge salary to start investing",
        truth="automating small, boring monthly investments compounds faster than timing the market",
        quick_win="set up an auto-transfer on payday before you spend a single rupee",
        relatable_moment="checking your budget app after a weekend out and questioning everything",
        action_step_1="save 3-6 months of bare-minimum expenses in a liquid account",
        action_step_2="kill high-interest debt before chasing risky returns",
        action_step_3="automate a monthly index fund SIP and leave it untouched",
        niche_tags=("personalfinance", "moneytips", "investing101", "wealthbuilding", "financialliteracy"),
    ),
    "study": NicheContext(
        mistake="re-reading highlighted notes and calling it 'studying'",
        myth="pulling all-nighters helps you remember more for exams",
        truth="active recall and spaced repetition cut study time in half",
        quick_win="close your book and write down everything you remember on a blank page",
        relatable_moment="opening your laptop to study and somehow cleaning your whole room instead",
        action_step_1="study in focused 25-minute blocks with your phone in another room",
        action_step_2="test yourself with past questions instead of passive reading",
        action_step_3="review weak topics after 1 day, 3 days, and 7 days",
        niche_tags=("studytips", "productivity", "studywithme", "studentlife", "examhacks"),
    ),
    "travel": NicheContext(
        mistake="packing 10 outfits for a 3-day trip and rushing 8 spots in one day",
        myth="budget travel means sacrificing every good experience",
        truth="traveling off-peak and staying near local transit saves money and stress",
        quick_win="download offline maps and pin 3 local food spots before landing",
        relatable_moment="missing the sunrise alarm on vacation and blaming jet lag",
        action_step_1="book flights mid-week and travel with a carry-on only",
        action_step_2="plan 1-2 anchor spots per day and leave room to wander",
        action_step_3="eat where locals eat two streets away from tourist traps",
        niche_tags=("traveltips", "travelreels", "wanderlust", "budgettravel", "exploremore"),
    ),
    "photography": NicheContext(
        mistake="blaming your camera gear instead of fixing lighting and composition",
        myth="you need an expensive DSLR to shoot cinematic photos",
        truth="good natural light and clean framing on a phone beat bad lighting on a pro camera",
        quick_win="lower your exposure slightly and shoot during golden hour",
        relatable_moment="taking 47 shots of the exact same angle just in case",
        action_step_1="clean your lens and turn on the 3x3 gridlines",
        action_step_2="place your subject near a window or open shade for soft light",
        action_step_3="leave negative space and straighten your horizon before posting",
        niche_tags=("photographytips", "mobilephotography", "creativeframing", "photoreels", "lightroom"),
    ),
}

ALIAS_MAP: dict[str, str] = {
    "workout": "gym",
    "bodybuilding": "gym",
    "weightlifting": "gym",
    "health": "fitness",
    "programming": "coding",
    "software": "coding",
    "python": "coding",
    "webdev": "coding",
    "food": "cooking",
    "recipes": "cooking",
    "money": "finance",
    "investing": "finance",
    "productivity": "study",
    "students": "study",
    "camera": "photography",
}


def resolve_niche(topic: str) -> NicheContext:
    """Return a preset NicheContext if matched, else build a dynamic context for any topic."""
    normalized = topic.strip().lower()
    for key, target in ALIAS_MAP.items():
        if key in normalized:
            return NICHE_PRESETS[target]
    for key, ctx in NICHE_PRESETS.items():
        if key in normalized:
            return ctx

    clean = topic.strip()
    slug = "".join(ch for ch in clean.lower() if ch.isalnum()) or "niche"
    return NicheContext(
        mistake=f"overcomplicating {clean} and copying random trends without mastering the basics",
        myth=f"you need expensive gear or years of luck to get good at {clean}",
        truth=f"mastering the core fundamentals of {clean} for 20 minutes a day beats sporadic grind",
        quick_win=f"focus on one measurable {clean} habit every day for the next 7 days",
        relatable_moment=f"telling yourself 'just 10 minutes of {clean}' and suddenly 2 hours are gone",
        action_step_1=f"nail the basic fundamentals of {clean} before chasing advanced tricks",
        action_step_2=f"track your daily {clean} progress so you can actually see improvement",
        action_step_3=f"learn from one mistake each session and keep showing up",
        niche_tags=(
            slug,
            f"{slug}tips",
            f"{slug}reels",
            f"{slug}community",
            "dailygrowth",
        ),
    )
