import os
from pathlib import Path

class DataManager:
    def __init__(self, stories_dir: str = "data/stories"):
        # path needs to exist already
        self.stories_dir = Path(stories_dir)

    def list_stories(self) -> list[str]:
        """List all .txt files in the stories directory."""
        return [d.name for d in self.stories_dir.iterdir() if d.is_dir()]

    def load_story(self, story_name: str) -> tuple[str, str]:
        """Return the content of scenario.md and persona.md for the given story."""
        story_path = self.stories_dir / story_name
        scenario_content = (story_path / "scenario.md").read_text(encoding="utf-8")
        persona_content = (story_path / "persona.md").read_text(encoding="utf-8")
        return scenario_content, persona_content

    def save_story(self, story_name: str, scenario_text: str, persona_text: str) -> None:
        """Save scenario and persona content to the story directory, overwriting existing files."""
        story_path = self.stories_dir / story_name
        story_path.mkdir(parents=True, exist_ok=True)
        (story_path / "scenario.md").write_text(scenario_text, encoding="utf-8")
        (story_path / "persona.md").write_text(persona_text, encoding="utf-8")

