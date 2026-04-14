---
name: ai-book-club
description: Host a multi-LLM book club reading recent popular non-fiction books. Fetches book data from Amazon, assigns different personas to multiple AI models, and orchestrates a collaborative reading and discussion session. Use when the user wants to read a book together with AI, analyze a non-fiction book from multiple perspectives, or simulate a book club discussion.
---

# AI Book Club

This skill orchestrates a multi-model "Book Club" where different AI personas read and discuss a recently popular non-fiction book together with the user.

## Workflow

1. **Book Selection**: Fetch recent non-fiction bestsellers from Amazon using the provided script, or let the user specify a book.
2. **Persona Assignment**: Load the different AI personas (Critic, Synthesizer, Author Avatar, etc.) from `references/personas.md`.
3. **Pre-reading**: Generate a personalized reading guide based on the user's interests.
4. **Discussion Orchestration**: Facilitate a round-table discussion where each AI persona contributes from their unique perspective. The user participates as a book club member.

## Resources

### Scripts

- `scripts/fetch_amazon_books.py`: Fetches the current top non-fiction books from Amazon (requires `requests` and `beautifulsoup4`). Run this to give the user a list of trending books to choose from.

### References

- `references/personas.md`: Contains the prompt templates for configuring the different AI personas in the book club. Read this when setting up the discussion.

## Execution Steps

1. If the user hasn't chosen a book, run `python scripts/fetch_amazon_books.py` to get a list of trending non-fiction books and ask the user to pick one.
2. Once a book is selected, read `references/personas.md` to understand the available AI roles.
3. Ask the user which roles they want to include in the book club (e.g., The Critic, The Synthesizer).
4. Spawn subagents or use the current session's LLM to simulate the chosen personas discussing the core concepts of the book. Encourage the user to ask questions and debate with the AI personas.
