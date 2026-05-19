# Figure Style Extraction

Use this file internally when borrowing visual style from user-provided reference figures or recent top-tier papers. Never output the extraction as a separate section.

## Source Priority

1. User-provided reference figures.
2. If no reference figures are provided, inspect 3-5 recent top-tier papers in the inferred or user-provided field, preferably from the last 12 months.
3. If current lookup is unavailable, use local fallback guidance.

## Source Of Truth

- Reference figures control visual style.
- Code controls architecture content.
- User innovation text controls highlighted contributions.
- Recent papers control field-appropriate visual grammar only when user reference figures are absent.

Do not copy paper-specific labels, icons, equations, example images, dataset names, architecture content, or exact composition.

## Internal Extraction Checklist

Extract these style variables before composing the English prompt:

1. Panel layout:
   - single overview, two-panel, three-panel, main pipeline plus inset, encoder-decoder U shape, vertical stack, loop, or swimlane.

2. Abstraction level:
   - abstract blocks, medium module details, or detailed internal operations.
   - For overview figures, prefer abstract or medium abstraction.
   - For submodule figures, expand only the requested module.

3. Module grouping:
   - stage bands, rounded highlighted regions, bracketed repeated blocks, stacked encoders, grouped modalities, or separate training/inference zones.

4. Arrow semantics:
   - solid feature flow, dashed supervision/loss/feedback, colored prompt or auxiliary guidance, curved skip connections, bidirectional alignment, loop arrows.

5. Innovation emphasis:
   - contribution badges, accent color, highlighted block, callout, simplified inset, thicker border, or separate proposed-method region.

6. Color and typography:
   - restrained palette, pastel modules, grayscale with accent, white/light background, thin strokes, concise labels, paper-style typography.

7. Label density:
   - short labels, abbreviations, module tags, minimal equations, or detailed annotations.
   - Avoid long paragraphs in figure boxes.

8. Overview/detail balance:
   - keep overall figures clean and abstract.
   - move low-level internals, equations, subbands, attentions, and branches into separate submodule prompts.

## Negative Visual Constraints

Always avoid:

- Generic AI infographic style.
- Marketing or product diagram style.
- Tutorial-slide style with excessive explanation.
- Decorative 3D blocks or glossy icons.
- Over-expanded innovation internals in overview figures.
- Every layer, tensor size, activation, or normalization detail.
- Crowded arrows, overlapping modules, and unreadable labels.

## Prompt Integration

Use the extracted grammar inside the English prompt with phrases like:

```text
Use visual grammar derived from [STYLE_SOURCE]: [PANEL_LAYOUT], [MODULE_GROUPING], [ARROW_SEMANTICS], [INNOVATION_EMPHASIS], restrained colors, concise labels, and a clean paper Figure 1 appearance.
```

Do not output the extracted checklist itself.
