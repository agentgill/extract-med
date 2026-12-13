# Pipeline diagram

How one referral moves through the service. Everything runs on the local machine; the only network call is to the local Ollama endpoint.

```mermaid
flowchart TD
    drop["Referral dropped in io/inbound_referrals/"]
    cli["referral-triage process FILE"]
    watcher["watcher.py<br/>waits for the file size to settle"]
    hash["pipeline.py<br/>SHA-256 hash and duplicate check"]
    dup["io/review_queue/duplicates/"]
    parse["parsers.py<br/>PDF, DOCX, C-CDA XML or image"]
    failed["io/review_queue/failed/<br/>with an error sidecar"]

    subgraph model["Local model: medgemma2:26b through Ollama"]
        first["First pass (agent.py)<br/>extract data, assign tier P1 to P4,<br/>quote the letter"]
        second["Second opinion (agent.py)<br/>objective findings only,<br/>worst plausible cause, tier"]
    end

    subgraph safety["Deterministic safety layer (safety.py)"]
        vitals["Vital-sign guardrails<br/>can raise the tier to P1"]
        cites["Citation check<br/>each quote must appear in the letter"]
        flags["Red-flag phrases and<br/>prompt-delimiter check"]
        compare["Compare tiers<br/>second opinion more urgent or failed"]
        review{"Human review<br/>needed?"}
    end

    out["io/output/P1..P4/<br/>triage.json, summary.md, source file"]
    queue["io/review_queue/<br/>copy of the source file"]
    audit["logs/audit.jsonl and data/state.db"]
    worklist["io/output/worklist.html<br/>all referrals, most worrying first"]
    clinician["Clinician verifies every output"]

    drop --> watcher --> hash
    cli --> hash
    hash -- "already completed" --> dup
    hash -- "new" --> parse
    parse -- "cannot be parsed" --> failed
    parse --> first
    parse -- "text referrals only" --> second
    first -- "model error after retries" --> failed
    first --> vitals --> cites --> flags --> compare --> review
    second --> compare
    review -- "always" --> out
    review -- "yes" --> queue
    out --> audit
    out --> worklist --> clinician
    queue --> clinician
```

## Reading the diagram

- **Tier changes:** only the vital-sign guardrails change a tier, and only upwards to P1. Nothing lowers a tier the model assigned.
- **Second opinion:** it never changes the tier. If it is more urgent than the final tier, or it fails to run, the referral is sent to human review. Image-only referrals skip it because they are always reviewed.
- **Human review is forced for:** any P1, an unverified or missing citation, a truncated or image-only document, a guardrail override, a red-flag phrase below its minimum tier, prompt-delimiter markup, low model confidence, and a second-opinion disagreement or failure.
- **Retries:** both model calls retry twice if Ollama is unreachable. Other failures send the file to `io/review_queue/failed/`.
- **Summary:** `summary.md` opens with the review priority, which is the more urgent of the assigned tier and the second-opinion tier. The file is still stored under the assigned tier.
