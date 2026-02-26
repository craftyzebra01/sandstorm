# Architecture

## Data Management

### Story Files

Stories are stored in the `data/stories` directory. Each story is a directory containing the following files. The directory name is the key for the story.

- `persona.md`: The instructions for the AI.
- `scenario.md`: The story content.

## AI

The AI is powered by the `ollama` library. It uses the `llama3.1` model to generate responses.

## UI

The UI is built using the `streamlit` library. It provides a simple interface for interacting with the AI.  