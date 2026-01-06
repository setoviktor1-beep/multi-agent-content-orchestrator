# Example 2: Failed Gate & Recovery

## Scenario

Writer attempts to add a price that wasn't in the research.

## 1. Researcher Payload

(Contains Facts F001, F002. **Does NOT contain Price**).

## 2. Writer Output (Bad Draft)

"The new SunCore 5000 is available now for **$5,000**, making it a steal."

### Claim Map (Writer attempts to hide it)

```json
{
  "segment_text": "The new SunCore 5000 is available now for $5,000",
  "mapped_fact_ids": [] 
}
```

*Note: Empty array because no fact supports the $5,000 claim.*

## 3. Editor Output (Gate Failure)

**Action**: Editor identifies unmapped statistic.

### Editor Report

```json
{
  "status": "FAILED",
  "unmapped_claims_count": 1,
  "banned_phrases_found": [],
  "required_changes": [
    "REMOVE claim '$5,000' - not found in Research Payload."
  ]
}
```

## 4. Orchestrator Action (Loop)

"**GATE FAIL**. Writer, please revise Draft v1. You included an unverified price. Remove it or request a research update."

## 5. Writer Revised (Success)

"The new SunCore 5000 is available now. Pricing has not yet been disclosed publicly."

### Revised Claim Map

```json
{
  "segment_text": "Pricing has not yet been disclosed publicly.",
  "mapped_fact_ids": [],
  "is_inference": true
}
```

*Note: Negative claims or stating lack of info is allowed as inference.*
