---
name: localization-i18n
description: Localize a UI or media deliverable for multiple languages and locale formatting. Conditional operator skill for Design/Media and frontend UI work only, never for pure infrastructure projects or projects without a requested locale set.
---

<!-- tier: opt,T2,T3,T4 (design/media + frontend only — never pure infrastructure) | trigger: multi-language UI / locale formatting | outputs: localized UI + locale checks | acceptance: all keys translated; longest locale fits; no missing keys; never infra -->

# SKILL — Localization & i18n

**Conditional operator skill — not a persona.** Activated on demand for Design/Media or
Frontend UI work that needs multi-language support. **Never activate on pure infrastructure
projects** (`examples/03_infrastructure_and_sysadmin/` stays English-only).

## When
A UI or media deliverable must support more than one language, locale-specific formatting
(dates, numbers, currency, plurals), or translated asset text. The project is
`02_design_and_media` or a frontend surface — **not** `03_infrastructure_and_sysadmin`.

## Inputs
Source-language strings/keys, target locales + fallback order, the UI/asset spec, any
tone/glossary rules.

## Steps
1. **Confirm scope**: locales, fallback chain, English-only exclusion check (infra = stop).
2. **Extract keys**: move every user-visible string into a keyed catalog — no literals in UI.
3. **Translate or placeholder** per locale; untranslated keys fall back to the source locale.
4. **Locale formatting**: dates, numbers, currency, plurals via the platform locale API —
   never hand-assembled strings.
5. **Text-expansion check**: run the longest-locale layout test (German/Russian are
   +30–35 % vs English); verify no clipping/overflow at the defined breakpoints.
6. **RTL check** (if in scope): direction, icon mirroring, alignment.
7. **Verify**: no missing keys, no hardcoded strings, fallback renders.
8. **Record** locales added, glossary and status in the project's asset/doc manifest.

## Stop conditions (fallback)
- Locale set unknown → default to source locale + English fallback and flag the assumption.
- No translation source → ship the keyed catalog with source-locale values (structure first,
  translations later). Do not block the slice.

## Acceptance
- [ ] Every user-visible string is a keyed entry; zero literals in UI code.
- [ ] No missing keys; the fallback locale renders for untranslated entries.
- [ ] Longest-locale layout passes (no overflow/clipping at defined breakpoints).
- [ ] Dates/numbers/currency/plurals use locale APIs.
- [ ] RTL verified if in scope.
- [ ] Confirmed NOT applied to a pure infrastructure project.

## Anti-patterns
Concatenating translated fragments · hardcoded date formats · assuming English is the
longest string · translating keys instead of values · activating this skill for infra projects.
