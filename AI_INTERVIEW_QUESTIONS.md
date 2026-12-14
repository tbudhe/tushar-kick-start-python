# AI Interview Questions (micro1)

Questions from AI-interviewer rounds. Each answer is a short cue (4 words or fewer), with a repo file to back it up where one exists. Follow-up questions stay right after the question they follow.

## Agents vs workflows

1. What distinguishes an LLM agent from a predefined workflow when building an application in Python?
   **A:** LLM picks next step. Ref: [day46_llm_router.py](agents/day46_llm_router.py) vs [day45_stategraph.py](agents/day45_stategraph.py)
2. In a Python customer-support application, how would you decide whether the LLM should choose its next action or follow a predefined sequence?
   **A:** Predictable steps → workflow.

## Tool safety and retries

3. When a Python agent can modify ServiceNow records, how would you enforce authorization independently of the LLM's decisions before allowing a tool call to execute?
   **A:** Code-side write-tool gate. Ref: `WRITE_TOOLS` + `interrupt()` in [day81_hitl_api.py](agents/day81_hitl_api.py)
4. How would you design retry behavior for a Python agent whose external tool call times out after potentially completing a production-changing operation successfully?
   **A:** Idempotency key, then backoff. Ref: [day59_tasks.py](celery_lab/day59_tasks.py)
5. How would your retry mechanism distinguish a timed-out operation that already succeeded from one that never executed, without creating duplicate changes in the downstream system?
   **A:** Check key before writing. Ref: `charge_task` in [day58_tasks.py](celery_lab/day58_tasks.py)

## Air-gapped deployment and separation of duties

6. What security controls would you require before allowing a software artifact built outside an air-gapped government environment to be deployed inside it?
   **A:** Signed, scanned, SBOM-verified.
7. How would you determine whether an externally built artifact is trustworthy before importing it into an air-gapped environment where external authentication services are unavailable?
   **A:** Offline signature + checksum.
8. How would you enforce separation of duties for production deployments in a restricted government environment while preserving the ability to deliver urgent security patches?
   **A:** Two-person rule, break-glass.
9. How would you prevent an engineer who authored an urgent production patch from approving or bypassing its deployment approval in your automated pipeline?
   **A:** Pipeline blocks author approval.
10. In your Helm pipeline, who specifically holds the authority to approve deployment to production, and how is that role prevented from being the same person who authored the code?
    **A:** Release owner, never author. Ref: [helm-lab/rag-service](system-design/helm-lab/rag-service/)

## Deploying LLM services

11. How would you design Kubernetes readiness probes for an LLM inference service whose model takes several minutes to load into GPU memory?
    **A:** Startup probe, ready-after-load. Ref: `readinessProbe` in [values.yaml](system-design/helm-lab/rag-service/values.yaml)
12. What criteria would you use to automatically roll back a canary deployment of an LLM service when infrastructure metrics remain healthy?
    **A:** Eval score below threshold. Ref: `THRESHOLD = 0.75` in [day77_eval_gate.py](revit_rag/day77_eval_gate.py)
13. How would you ensure an ML deployment can be reproduced exactly when its container image, model weights, and configuration are maintained in separate systems?
    **A:** Pin digests, hashes, versions.

## API gateways

14. What responsibilities belong in an API gateway rather than in individual backend services when integrating internal and external APIs across a production environment?
    **A:** Auth, rate limits, routing.
15. How would you decide whether a validation rule belongs in the API gateway or in a downstream service when multiple clients consume that service?
    **A:** Business rules → service. Ref: Pydantic `AskRequest` in [app.py](revit_rag/app.py)

## Data pipelines

16. How would you manage schema evolution in a data pipeline so that changes from an upstream producer do not break existing downstream consumers?
    **A:** Backward-compatible, versioned schemas.
17. How would you handle an upstream field changing from optional to required when existing producers and consumers cannot all be upgraded simultaneously?
    **A:** Default value, phased rollout.
18. How would you manage backpressure in a data pipeline when an external API consistently accepts records more slowly than your upstream systems produce them?
    **A:** Bounded queue + rate limit. Ref: `rate_limit="1/s"` in [day59_tasks.py](celery_lab/day59_tasks.py)
19. If an external API permits 100 writes per second while your pipeline receives 1,000 records per second, how would your approach prevent unbounded backlog growth?
    **A:** Batch writes, cap queue.

## Stakeholders and communication

20. How would you turn a vaguely stated mission need from government stakeholders into measurable criteria for accepting a technical solution?
    **A:** Agree acceptance metrics upfront. Ref: golden dataset in [day74_dataset.py](revit_rag/day74_dataset.py)
21. How would you validate that a stakeholder's proposed 40% success threshold is acceptable for a system supporting high-stakes government decisions before recommending deployment?
    **A:** Golden-set eval, human review.
22. How would you resolve conflicting technical requirements from two government stakeholder groups when both claim decision authority and the delivery deadline cannot be moved?
    **A:** Escalate to single owner.
23. What technical evidence would you include in an escalation brief to help the decision-maker resolve conflicting requirements without needing another alignment meeting?
    **A:** Options, trade-offs, data, recommendation.
24. How would you communicate a newly discovered technical limitation to a government customer when it threatens a committed milestone and no workaround has been validated?
    **A:** Early, honest, with options.
25. What would you include in your written customer update if the requested investigation time expires without a validated workaround and the committed milestone remains at risk?
    **A:** Impact, options, new date.
