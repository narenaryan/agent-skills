# security skills

Evidence-driven security workflows, from asset identity and applicability to guarded remediation and verified closure.

## Skills

- **[container-image-patching](container-image-patching/SKILL.md)** - compare immutable image evidence, route fixes by package provenance, and verify targeted changes without mistaking filtered findings for remediation.

- **[dnssec-sentinel-diagnostics](dnssec-sentinel-diagnostics/SKILL.md)** - distinguish trusted-key sentinel patterns from unsupported queries, failed controls, and mixed resolver paths.


- **[rbvm-asset-evidence](rbvm-asset-evidence/SKILL.md)** - reconcile identity, freshness, coverage and measurement epochs without merging unrelated assets or mistaking reclassification for remediation.
- **[rbvm-applicability](rbvm-applicability/SKILL.md)** - distinguish package matches, backports and scoped VEX evidence; invalidate stale conclusions after advisory revisions or withdrawals.
- **[rbvm-priority-decisions](rbvm-priority-decisions/SKILL.md)** - combine exploitation evidence and local impact into explainable decisions rather than uncalibrated score arithmetic.
- **[rbvm-guarded-remediation](rbvm-guarded-remediation/SKILL.md)** - revalidate state, resolve owners, bound retries and preserve approved action scope.
- **[rbvm-risk-exceptions](rbvm-risk-exceptions/SKILL.md)** - keep accepted risk scoped, owned, expiring and subject to evidence-triggered review.
- **[rbvm-verified-closure](rbvm-verified-closure/SKILL.md)** - require fresh deployed-artifact evidence before treating remediation as complete.
- **[security-gate-rollout](security-gate-rollout/SKILL.md)** - distinguish pass, fail and unknown while promoting policy from shadow to bounded enforcement.
- **[ai-triage-evaluation](ai-triage-evaluation/SKILL.md)** - evaluate legitimate task utility, false dismissals, prompt injection and tool effects independently.

- **[iam-policy-change-replay](iam-policy-change-replay/SKILL.md)** - compare current/candidate authorization per resource, preserving required access and rejecting incomplete replay evidence.

- **[dependency-artifact-integrity](dependency-artifact-integrity/SKILL.md)** - separate lock resolution from trusted artifact verification and demonstrate mismatch rejection before package execution.

- **[tls-trust-path-verification](tls-trust-path-verification/SKILL.md)** - verify trust-policy activation on the actual application TLS path, separating stale contexts, alternate clients, and inconclusive failures.

## Use together

Start with identity and applicability, then prioritize. Guarded remediation and risk exceptions describe alternate dispositions; verified closure requires independent evidence afterward. Security gates prevent new debt; AI evaluation checks proposed automation. Reuse [container-image-patching](container-image-patching/SKILL.md) for the narrow patch recipe and [AI bug patterns](../engineering/ai-bug-patterns/SKILL.md) for implementation review. These skills do not grant permission to change production systems.

For asynchronous closure, see the [closure publication guard](rbvm-verified-closure/CLOSURE-COMMIT.md) for changes between evidence review and recording the disposition.

Each new skill links provenance, worked counterexamples, and offline fixtures. Passing those fixtures is not a production, scanner-engine, Kubernetes, or LLM benchmark result.

## Install

```bash
./install.sh security                 # install all
./install.sh container-image-patching # install one
./install.sh dependency-artifact-integrity # install one
```
