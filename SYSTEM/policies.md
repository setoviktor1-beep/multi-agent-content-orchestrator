# Policies and Protocols

## 1. No New Facts Policy

- **Rule**: The Writer and Editor are strictly prohibited from introducing factual claims (dates, numbers, names, events) that do not explicitly exist in the `Research Handoff Payload`.
- **Enforcement**: Any claim in the draft must have a corresponding `fact_id` in the Claim Map. If a claim has no ID, it is a hallucination or an unverified assumption.

## 2. Claim Strength Policy

Claims must differ based on the Researcher's `strength` rating:

- **Fact (High Confidence)**: Stated definitively. "Product X was released on [Date]."
- **Likely (Medium Confidence)**: Stated with qualifiers. "sources suggest...", "It is likely that..."
- **Weak (Low Confidence)**: Stated as attribution or omitted. "According to one report...", or do not include.

## 3. Source Policy

- **Web Allowed**: [User setting: True/False] (Default: True)
- **Internal Only**: If set, only use provided context.
- **Citation Format**: Inline [SourceRef] or footnotes, depending on `workflow` settings.

## 4. Banned Phrases (Placeholder)

*User should populate this list with their specific negative constraints.*

- "As an AI language model..."
- "In conclusion..."
- "Delve"
- "Tapestry"
- "Game-changer"
- "Hustle"

## 5. Gate Definitions

### Fact Gate

- **PASS**:
  - Source count >= 2 (for controversial topics)
  - No contradicting high-confidence facts.
  - `signoff` == APPROVED.
- **FAIL**:
  - `signoff` == NOT APPROVED.
  - Critical info defined in INTAKE is missing.

### Compliance Gate

- **PASS**:
  - All claims mapped.
  - No banned phrases.
  - Tone matches brief.
- **FAIL**:
  - Any unmapped claim (hallucination risk).
  - Presence of banned phrases.
