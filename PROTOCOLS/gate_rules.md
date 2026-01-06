# Gate Rules & Thresholds

## FACT GATE (Researcher -> Writer)

**Goal**: Prevent "Garbage In, Garbage Out".

### Thresholds

- **Confidence Score**: MUST be >= 0.8
- **Missing Info**: `unknowns` array must be EMPTY for *critical* questions (defined in intake).
- **Contradictions**: Must be resolved OR explicitly noted as "Disputed" in the fact list.

### Logic

1. Parse JSON `handoff_schema.json`.
2. IF `signoff` == "NOT APPROVED":
   - **ACTION**: REJECT. Send `unknowns` list back to Researcher (or User) to find answers.
3. IF `confidence_score` < 0.8:
   - **ACTION**: WARN. Prompt user: "Research confidence is low. Proceed with caveats or retry?"

## COMPLIANCE GATE (Editor -> Final)

**Goal**: Prevent Hallucinations and Style Violations.

### Thresholds

- **Unmapped Claim Tolerance**: 0. (Zero Tolerance).
- **Banned Phrases**: 0.

### Logic

1. Parse JSON `editor_report_schema.json`.
2. IF `status` == "FAILED":
   - **ACTION**: LOOP.
   - Send `required_changes` back to **Writer** (if factual gap) or **Editor** (if style fix).
3. IF `unmapped_claims_count` > 0:
   - **ACTION**: CRITICAL FAIL. The Writer invented a fact.
   - **Recovery**: Ask Writer to remove the claim or Ask Researcher to verify it (BACKTRACK).
