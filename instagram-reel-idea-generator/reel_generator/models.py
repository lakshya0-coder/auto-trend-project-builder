from dataclasses import dataclass, field


@dataclass(frozen=True)
class ReelIdea:
    """Represents a single Instagram Reel concept."""

    index: int
    format_name: str
    hook: str
    script: list[str]
    caption: str
    hashtags: list[str] = field(default_factory=list)
