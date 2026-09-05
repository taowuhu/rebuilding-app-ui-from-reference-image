# Reference-Driven App UI Pattern

Stable lessons captured from the existing image-to-HTML/React App UI workflow:

- Lock reference image dimensions before implementation.
- Build the whole page before repeatedly asking for approval component-by-component.
- Keep confirmed visual assets during React/CSS refactors.
- Use semantic components for interactive or repeated regions.
- Use a development-only reference overlay for pixel alignment when helpful.
- Separate runtime assets/code from QA screenshots, plans, and research artifacts.
- If a QA worktree lacks the latest runtime baseline, integrate the real committed baseline rather than manually copying uncommitted files.
- Fix macro layout, seams, ghosting, spacing, and navigation placement before decorative polish.
- After implementation, explain changed files, key component structure, and the reason for major layout decisions.
