# 📚 AI Book Club Skill (与AI共读)

An OpenClaw AgentSkill that orchestrates a multi-LLM "Book Club" experience. It assigns different personas to multiple AI models (or simulates them in one context) to deeply analyze, debate, and discuss recent popular non-fiction books with you.

## ✨ Features

- **Multi-Persona Simulation**: Includes pre-configured AI roles:
  - 🧠 **The Context Provider (背景知识增强器)**: Provides historical/academic context.
  - 😈 **The Devil's Advocate (魔鬼代言人)**: Critiques and challenges the book's core thesis.
  - ✍️ **The Author Avatar (作者数字分身)**: Defends the book from the author's perspective.
  - 🌐 **The Cross-Domain Thinker (跨界连接者)**: Applies concepts to unrelated fields (e.g., biology to business).
  - 📊 **The Synthesizer (结构化总结者)**: Summarizes chaotic discussions into clear mental models.
- **Live Trending Data**: Includes a Python script to fetch currently trending non-fiction books via the Open Library API.

## 🚀 How to Use

1. Install this skill in your OpenClaw environment.
2. Trigger the skill by saying something like: 
   - *"我想做一个与AI大模型一起读书的读书会"*
   - *"Let's start the AI Book Club with Sapiens"*
3. The AI will either suggest trending books using the included script or start discussing your chosen book using the personas.

## 📂 Structure

- `SKILL.md`: The core logic and prompt instructions for the AI.
- `references/personas.md`: The detailed system prompts for each book club persona.
- `scripts/fetch_amazon_books.py`: A script to fetch trending non-fiction books (uses Open Library API for better open-source reliability).

## 💡 Example

**User:** Let's discuss the Cognitive Revolution in *Sapiens*.
**Devil's Advocate:** Harari oversimplifies. Without the caloric increase from cooking fire, the brain couldn't support a cognitive revolution. It's not just about "stories", it's about thermodynamics.
**Cross-Domain Thinker:** But think of those "stories" as the first Distributed Consensus mechanism, much like a blockchain protocol for ancient hominids...

---
*Created for OpenClaw*