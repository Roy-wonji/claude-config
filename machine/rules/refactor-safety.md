---
description: Safety guardrails for structural refactors and bulk renames
paths:
  - "**/*.ts"
  - "**/*.tsx"
  - "**/*.js"
  - "**/*.jsx"
  - "**/*.py"
  - "**/*.go"
  - "**/*.rs"
  - "**/*.swift"
  - "**/*.kt"
  - "**/*.kts"
---

# Refactor Safety

- Before a structural refactor of a large file, first remove dead code (unused imports, exports, props, debug logs) as a separate change, so the refactor's diff shows only the restructuring. Commit it separately when the user has asked for commits.
- Split multi-file refactors into phases small enough to verify on their own and run verification after each phase. Continue to the next phase when verification passes. Stop and ask the user when verification fails, or before a phase that deletes files, changes a public interface, or goes beyond the refactor the user asked for.
- Never report a task as complete until the project's type-checker and linter pass with zero errors. If none are configured, state that explicitly.
- When renaming any function, type, or variable, search separately for: direct calls, type-level references, string literals containing the name, dynamic imports/require(), re-exports and barrel files, and test files/mocks.
