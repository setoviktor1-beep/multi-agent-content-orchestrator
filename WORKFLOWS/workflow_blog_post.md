# Workflow: Corporate Blog Post

**Goal**: Create a 1000-word blog post announcing a new feature or discussing an industry trend.

## Step 1: Intake (The Orchestrator)

**You (User)**: "I want a blog post about the rise of 'Agentic AI' in 2025. Focus on enterprise adoption stats."
**Orchestrator**: "Acknowledged. Activating Researcher. Mission ID: B-001."

## Step 2: Research Phase

**Orchestrator** sends `researcher_prompt.md` + Query to **Researcher**.
**Researcher** Output:
> `Research Handoff Payload` (JSON) with 5-10 facts about Agentic AI market size, key players, and adoption rates.

## Step 3: Fact Gate

**Orchestrator** checks:

- [x] `signoff`: APPROVED
- [x] `confidence`: 0.9
- [x] `unknowns`: Empty
**Decision**: PASS.

## Step 4: Writing Phase

**Orchestrator** sends `writer_prompt.md` + `Research Payload` to **Writer**.
**Writer** Output:
> Draft v1 (Markdown)
> Claim Map (JSON) linking every statistic to F-IDs.

## Step 5: Editing Phase

**Orchestrator** sends `editor_prompt.md` + Draft + Map to **Editor**.
**Editor** Output:
> `Editor Report` (JSON)
> Final Draft

## Step 6: Compliance Gate

**Orchestrator** checks `Editor Report`.

- [x] `status`: PASSED
- [x] `unmapped_claims`: 0
**Decision**: PUBLISH.
