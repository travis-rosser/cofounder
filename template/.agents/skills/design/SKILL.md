---
name: design
description: Standards for any screen a user will see. Use whenever a page, screen, form or component is built or changed, or when the founder brings in a design from another tool.
---

# Design

The goal is an interface that looks intentional, not like every other AI-built app.

- **Make deliberate choices** about type, colour, spacing and layout. Avoid the stock
  gradients, glass effects and default font trio.
- **Shared parts from the first screen.** Build the buttons, fields and cards that screen
  uses as shared parts in one place, plus one short list of text sizes, spacing steps,
  corner radii and named colours. Don't build a component catalogue upfront.
- **Every later screen reuses them.** Check whether a part exists before building it. If
  it's missing, add it to the shared parts. If it needs to look different, give it a new
  option rather than overriding it on one screen. If the stack ships its own component
  set, build on that.
- **Designs from elsewhere come in as parts.** Take a mockup's colours, type, spacing and
  components as the starting shared parts, then build screens from them. Never keep two
  styles side by side.
- **Real icons.** Use the project's icon set; default to Font Awesome Free. Never a typed
  symbol or a hand-drawn shape standing in for an icon.
- **Every state:** empty, loading, error, partial and success. The empty state is the
  first thing a new user sees.
- **Works for everyone:** phone width, readable contrast, reachable by keyboard.
- **Placeholder data is fine** to judge a layout. Label it, and replace it before real
  people rely on the screen.
- **Look at it yourself.** Open the screen in a browser at desktop and phone width and fix
  what's off. Reading the code is not looking. The founder should never be the first to
  see a broken screen.

Record the shared parts, where they live, and the size and colour lists in
`docs/DESIGN.md` (create it with the first screen) so the next session reuses them.

If a design skill such as `frontend-design` or `impeccable` is installed, use it too; the
standards above apply either way.
