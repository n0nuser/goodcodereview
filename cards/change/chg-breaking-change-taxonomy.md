---
id: chg-breaking-change-taxonomy
level: change
tags: [compatibility, api]
severity: block
status: stable
lang: core
applies_when: The change alters anything a caller can observe, documented or not.
tool_gate: Contract tests and API-diff tooling.
note: Google AIP-180, Microsoft and Kubernetes cover observable behaviour and defaults. Python PEP 387 names return values, side effects and raised exceptions; OpenJDK treats a changed thrown error as a compatibility issue. The consumer check has AWS (contract tests on every producer change), Pact (can-i-deploy against known consumers; a vendor) and Spring Cloud Contract (a vendor). The Python devguide states nothing on this and does not count. Recording the break has Conventional Commits (a `BREAKING CHANGE` footer), Kubernetes ("action required" in the release note) and the .NET breaking change process (an issue with old and new behaviour, then a docs issue). Ordering and timing have no support, and Microsoft allows performance changes
borrowed_from:
  - https://www.hyrumslaw.com/
  - https://michaelfeathers.silvrback.com/characterization-testing
  - https://devguide.python.org/getting-started/pull-request-lifecycle/
  - https://google.aip.dev/180
  - https://learn.microsoft.com/en-us/dotnet/core/compatibility/library-change-rules
  - https://kubernetes.io/docs/reference/using-api/deprecation-policy/
  - https://peps.python.org/pep-0387/
  - https://wiki.openjdk.org/spaces/csr/pages/32342052/Kinds+of+Compatibility
  - https://docs.aws.amazon.com/wellarchitected/latest/devops-guidance/qa.nt.7-verify-service-integrations-through-contract-testing.html
  - https://docs.pact.io/pact_broker/can_i_deploy
  - https://docs.spring.io/spring-cloud-contract/reference/project-features-stubrunner/stub-runner-stubs-per-consumer.html
  - https://www.conventionalcommits.org/en/v1.0.0/
  - https://github.com/kubernetes/community/blob/main/contributors/guide/release-notes.md
  - https://github.com/dotnet/runtime/blob/main/docs/project/breaking-change-process.md
---

**Rule.** Treat any change that callers can observe in a signature, return values, error types, defaults, or side effects as breaking until a consumer check says otherwise, and record each breaking one in the commit, change description, or release note.

**Why.** A consumer check looks at who calls the code and whether any caller relies on the old behaviour. With enough users, every observable behaviour is depended on, so "undocumented" does not mean "safe to change". Result ordering and timing can break callers too, but no published guide treats them as breaking, so weigh them case by case. A recorded break lets callers plan the upgrade.

**FAIL**

```text
list_orders() now returns newest-first (was insertion order).
PR says "no API change"; docs never promised an order.
```

**PASS**

```text
PR states: "ordering changes, known consumers A and B checked,
flag orders_newest_first defaults off for one release".
```

**Counterpoint.** Treating everything as breaking freezes the code. Weigh each change by known consumers and blast radius, and use a staged rollout instead of a ban. Optional parameters with defaults are the safe way to add.
