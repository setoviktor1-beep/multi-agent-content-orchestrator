# Example 1: Successful Run (Product Launch)

## 1. Researcher Output (JSON)

```json
{
  "mission_id": "LAUNCH-X1",
  "facts": [
    {
      "fact_id": "F001",
      "content": "ApexSolar released the 'SunCore 5000' battery on June 15, 2025.",
      "source_ref": "S1",
      "type": "event",
      "strength": "high"
    },
    {
      "fact_id": "F002",
      "content": "The SunCore 5000 has a capacity of 15kWh.",
      "source_ref": "S1",
      "type": "stat",
      "strength": "high"
    }
  ],
  "sources": [
    {
      "source_id": "S1",
      "url": "apexsolar.com/news/suncore-launch",
      "title": "ApexSolar Press Release",
      "credibility": "official"
    }
  ],
  "unknowns": [],
  "confidence_score": 1.0,
  "signoff": "APPROVED"
}
```

## 2. Writer Output

### Draft v1

"Energy storage took a leap forward this summer. On June 15, 2025, ApexSolar officially released the **SunCore 5000** battery. Designed for residential use, this massive unit boasts a capacity of 15kWh, allowing homes to run off-grid for extended periods."

### Claim Map

```json
{
  "draft_version": "v1",
  "segments": [
    {
      "segment_text": "On June 15, 2025, ApexSolar officially released the SunCore 5000 battery.",
      "mapped_fact_ids": ["F001"],
      "is_inference": false
    },
    {
      "segment_text": "this massive unit boasts a capacity of 15kWh",
      "mapped_fact_ids": ["F002"],
      "is_inference": false
    }
  ]
}
```

## 3. Editor Output

### Report

```json
{
  "status": "PASSED",
  "unmapped_claims_count": 0,
  "banned_phrases_found": [],
  "style_score": 10
}
```
