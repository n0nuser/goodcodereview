# Recording a breaking change

Fetched 2026-11-29 with `curl`, tags stripped. Quotes are verbatim. Backs the second clause of `chg-breaking-change-taxonomy`: record each breaking change in the commit, change description, or release note.

1. https://www.conventionalcommits.org/en/v1.0.0/ (org: Conventional Commits). "a commit that has a footer BREAKING CHANGE:, or appends a ! after the type/scope, introduces a breaking API change". Backs the commit as a place to record it.
2. https://github.com/kubernetes/community/blob/main/contributors/guide/release-notes.md (org: Kubernetes). "For pull requests that require additional action from users switching to the new release, include the string "action required" (case insensitive) in the release note". Backs the change description and release note.
3. https://github.com/dotnet/runtime/blob/main/docs/project/breaking-change-process.md (org: Microsoft). "Create or link to an issue that describes the breaking change, including the following information" (goals, pre-change and post-change behaviour), then "Once the PR is merged, create a docs issue". Backs recording the break; the place is an issue and the docs.

Count: 3 organisations. The sources record the break in different places, so the Rule names the places as alternatives.
