# Web Frontend — Abstract Rules

## HTML5
- Semantic elements for structure (header, nav, main, section, article, aside, footer); no div-soup.
- One main landmark per page; heading hierarchy strictly nested.
- All interactive elements are real interactive elements, not clickable divs.
- Accessibility: WCAG AA baseline — labels on inputs, alt text on meaningful images, keyboard operability, visible focus, sufficient contrast, ARIA only when native semantics fail.
- Technical SEO: descriptive titles and meta descriptions per page, canonical URLs, structured data where relevant, crawlable links (no JS-only navigation for primary content).
- Media: lazy-load below-the-fold images; explicit dimensions to prevent layout shift.

## CSS3
- Layout with Grid and Flexbox; no float hacks, no absolute positioning for page structure.
- Zero-bloat stylesheets: no unused frameworks; design tokens (custom properties) for spacing/color/type scales.
- Animations animate only transform and opacity (GPU-composited); never animate layout properties.
- Mobile-first responsive breakpoints; container queries where appropriate.
- Critical CSS inlined for first paint; the rest deferred.
- Specificity kept low and flat; no !important except emergency overrides.

## JavaScript (ESNext)
- Strict mode everywhere; modules only, no global pollution.
- Event loop hygiene: no long synchronous work on the main thread; chunk or offload CPU-bound work to workers.
- Async: promise-based I/O, explicit error handling on every await; no floating promises.
- DOM access batched; minimize layout thrash (read-then-write phases).
- Event listeners cleaned up on teardown; no leaks on SPA navigation.
- Progressive enhancement: core content works without JS where feasible.

## TypeScript
- Strict mode enabled; zero `any` (use `unknown` + narrowing).
- Discriminated unions for state machines and result types.
- Exhaustive switch checks on unions.
- Types describe domain contracts; no type assertions to silence errors.
- Prefer `readonly` and immutable structures for shared state.

## React
- Components are pure functions of props + state; same inputs → same output.
- State colocation: state lives at the lowest common ancestor that needs it.
- Memoization only where measured (render cost or referential stability); no blanket memo.
- Effects: only for synchronization with external systems; cleanup on every effect.
- Lists keyed by stable ids, never array index.
- Derived state computed, not stored; no redundant state duplication.
- Server state separated from UI state; caching layer owns server data.
- Suspense/error boundaries at meaningful route/section boundaries.

## Performance Checklist
- [ ] Semantic HTML + WCAG AA
- [ ] Grid/Flexbox layout, tokenized styles
- [ ] Main thread never blocked
- [ ] Strict TS, no `any`
- [ ] Effects cleaned up
- [ ] Memoization measured, not speculative
