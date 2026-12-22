# UI/UX Guidelines — Design Tokens, Components & Accessibility

> Rules for every piece of user-facing UI. Deep-dive blueprints:
> `blueprints/frontend/frontend-architecture.md`,
> `blueprints/testing/layout-regression.md`, `blueprints/security/security-headers.md`.

## 1. Design tokens first

| Rule | Value |
|---|---|
| Single token source | one token stylesheet with CSS custom properties |
| Themes | light + dark from the same token set (no hardcoded colours) |
| Spacing / type scale | token values only — no magic numbers in components |
| Colour contrast | WCAG AA minimum (4.5:1 text, 3:1 large text/UI) |

- Components consume tokens (`var(--color-primary)`), never raw hex/px values.
- A new colour/shadow/radius is a token change first, component change second.

## 2. Component discipline

| Rule | Value |
|---|---|
| Naming | one project prefix + BEM (`ds-nav__link`, `ds-btn--primary`); state classes `is-*` |
| Structure | one component stylesheet section; tokens only |
| Variants | modifier classes — no copy-pasted component blocks |
| Reuse | second usage → extract a component before a third copy exists |

- No inline style attributes, no inline event handlers, no inline `<script>` blocks —
  strict CSP stays possible (`blueprints/security/security-headers.md`).
- One primary action per screen; destructive actions require confirmation.

## 3. JavaScript behaviour

- Vanilla ES modules: one module per behaviour, `export function xInit(root = document)`.
- `data-*` attributes as behaviour hooks — never bind logic to styling classes.
- Progressive enhancement: core flows work without JS where practical.
- No framework, no bundler without an ADR (`AGENTS.md` Never-list).

## 4. Accessibility baseline

- Semantic HTML first (`<button>`, `<nav>`, `<label for=…>`); ARIA only when semantics
  cannot express the state.
- Keyboard: every interactive element reachable and operable; visible focus states.
- Forms: every input has a label; errors announced and linked to the field.
- Images: `alt` text (decorative → empty `alt=""`).
- Modals: focus trap, `Esc` closes, focus returns to the trigger.

## 5. Layout & responsive rules

- Mobile-first; breakpoints from tokens; no horizontal scroll down to 320 px.
- Layout verification before "done": `blueprints/testing/layout-regression.md`
  (structure + visuals checked at the tier's standard viewports).
- No layout regression: after any UI change, re-check the affected screens.

## 6. UI copy & localisation

- User-facing labels in the project's primary language; new labels added through the
  project's i18n mechanism (`__t('Primary', 'English')` style).
- Error messages: what happened + what to do next; no raw error codes.
- Localisation applies to UI strings only — code, comments and docs stay English.

## 7. Acceptance checklist (every UI change)

- [ ] Tokens only — no hardcoded colours/spacing.
- [ ] No inline styles, handlers or scripts.
- [ ] Semantic markup + labels + keyboard reachable + focus visible.
- [ ] Light and dark theme both checked.
- [ ] Layout verified against the spec (no regression).
- [ ] New behaviour is an ES module with `data-*` hooks.
