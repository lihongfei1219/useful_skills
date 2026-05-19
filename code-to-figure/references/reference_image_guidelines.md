# Reference Image Guidelines

Use this file when the user provides one or more favorite model figures, screenshots, or paper diagrams as visual references.

## Detection

Treat reference figures as provided when the conversation contains any of:

- Attached images.
- Local image paths, such as `.png`, `.jpg`, `.jpeg`, `.webp`, `.bmp`, or `.tiff`.
- Explicit phrases such as "reference figure", "style image", "model diagram", "see attached image", "uploaded image", "favorite figure", "参考图", "模型图", "见附件", "上传了图片", or "喜欢的图".

When detected, user-provided reference figures become the highest-priority visual style source.
Use `figure_style_extraction.md` to extract visual grammar from the provided figures.
Use `reference_style_transfer.md` to map that visual grammar onto the user's actual model.

## What To Extract

Extract only reusable visual grammar:

- Panel count and arrangement: single overview, two-panel, three-panel, main pipeline with insets, vertical stack, swimlane, circular loop.
- Reading direction: left-to-right, top-to-bottom, encoder-decoder U shape, center-out, iterative loop.
- Grouping style: colored stage bands, rounded module groups, bracketed repeated blocks, zoomed inset boxes, side legends.
- Arrow language: solid feature arrows, dashed supervision arrows, colored prompt arrows, feedback loops, skip connections.
- Emphasis style: numbered badges, colored outlines, callout boxes, thicker borders, zoom connectors, highlighted module backgrounds.
- Visual density: sparse journal style, dense engineering diagram, poster-style overview, module-heavy architecture.
- Color palette: base colors, accent colors, background, contrast level.
- Label style: short module labels, abbreviations, numbered tags, equations, legends.

## What Not To Copy

Do not copy:

- Exact layout, figure identity, paper-specific labels, icons, dataset examples, titles, logos, or equations.
- Any claim or module that is not supported by the user's code or provided innovation text.
- A reference figure's method structure when it conflicts with the user's code.

## Synthesis Strategy

When multiple reference figures are provided:

1. Summarize the shared style pattern.
2. Identify one primary layout reference if the user appears to prefer it.
3. Borrow secondary cues from other figures, such as color palette or callout style.
4. Resolve conflicts in favor of clarity and faithfulness to the user's code.

Maintain this source-of-truth split:

- Reference figures control visual style.
- Code controls architecture content.
- User innovation text controls highlighted contributions.

Do not treat reference figures as simple style keywords. Treat them as structured visual grammar sources that must be mapped onto the user's model.

## Internal Use Only

Use reference-image observations only to shape the English prompt. Do not output a reference analysis, style transfer plan, or "what will not be copied" section.

## Prompt Pattern With Reference Images

Use wording like:

```text
Use the provided reference figures only as high-level style references. Borrow their multi-panel layout, clean vector styling, compact labels, colored stage grouping, and inset callout style, but do not copy their exact composition, labels, icons, equations, or method content. Adapt the visual grammar to the user's actual architecture: [USER_MODEL_FLOW].
```
