# Multi-Agent Content Orchestrator

A strict, production-grade 3-agent newsroom system for LLMs. This system eliminates hallucinations and enforces quality control through structured handoffs and hard gates.

## The Concept available

This is not just a prompt; it is a **System**.

- **Researcher**: Fetches facts. No creativity.
- **Writer**: Writes narrative. No new facts.
- **Editor**: Checks compliance. No mercy.

## Quickstart

### Option 1: Manual Run (In any Chat LLM)

1. Copy `SYSTEM/orchestrator_system_prompt.md` into the chat first to set the stage.
2. When the Orchestrator asks for **Research**, copy `AGENTS/researcher_prompt.md`.
3. When research is done, copy `AGENTS/writer_prompt.md`.
4. Finally, copy `AGENTS/editor_prompt.md`.

### Option 2: API Integration

Use the schemas in `PROTOCOLS/` to build a Python/Node wrapper that calls the LLM API with these system prompts.

## Directory Structure

- **SYSTEM**: The brain. Orchestrator rules and global policies.
- **AGENTS**: The workers. Specific personas for Research, Writing, Editing.
- **PROTOCOLS**: The logic. JSON schemas and Gate definitions.
- **WORKFLOWS**: Recipes for different content types.
- **EXAMPLES**: References for how the JSON should look.

## Common Pitfalls

1. **The "Helpful" Writer**: LLMs love to help. The Writer *will* try to invent facts to make the story better. The `Claim Map` is the defense against this. Check it carefully.
2. **Lazy Research**: If the Researcher gives generic info, the Writer fails. Enforce specific `stat` and `quote` types.

## License

MIT
