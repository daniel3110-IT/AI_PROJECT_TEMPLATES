# Anti-Over-Engineering Rules — what not to build

> Source: the source project's `CODING_GUIDELINES.md` §7 plus the template's own
> anti-drift rules (`AGENTS.md` §2d). Purpose: stop an AI agent — or a human on a
> roll — from adding structure the project does not need.

## 1. Never build for a single call site

- No new abstraction layer, repository pattern, DI container, event bus or
  "manager" class for one call site.
- No helper file for a single consumer; no generic util module.
- No configuration for a value that never changes.

## 2. No speculative code

- No speculative flags, "future" parameters or unused getters.
- No "reserved for later" code — delete dead code instead of commenting it out.
- No defensive `try`/`catch` around code that cannot throw.
- No duplicate validation on both sides of a boundary.

## 3. Stay inside the task scope

- No refactor outside the task scope.
- No renamed symbols inside a bug-fix diff.
- **Copy-paste rule:** a second usage → extract ONE helper in `includes/`; never
  ship a third copy.

## 4. Size limits (soft — flag when exceeded)

| Unit | Target | Over limit → |
|---|---|---|
| Function | ≤ 40 lines, one job, ≤ 3 params | extract helper |
| Page file | ≤ 600 lines | move logic to `includes/` |
| Include / module | ≤ 700 lines | split by domain |
| Query | explicit columns, ≤ 2 joins | helper function instead of inline SQL |
| Comment | explains **why**, never **what** | delete |

## 5. When an abstraction IS justified

- at least two real call sites (not "maybe later");
- the duplicated logic is non-trivial and has one clear responsibility;
- it removes a real bug class (escape helper, connection wrapper, audit helper);
- an ADR records why (`adr/000-template.md`).

## 6. Agent self-check before adding a file or class

1. Who else calls this? If one caller only → do not abstract.
2. Does the task require it, or do I just like it?
3. Would a smaller diff still satisfy the spec?
4. Is the file under the size limit?
5. Does an existing helper already do 80 % of it?

## 7. Acceptance

- [ ] No abstraction without ≥ 2 real call sites.
- [ ] No dead code, no commented-out blocks.
- [ ] Diff touches only the task scope.
- [ ] Size limits respected — or the split is part of the same slice.
