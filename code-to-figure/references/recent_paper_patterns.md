# Recent Paper Figure Patterns

Use these patterns as fallback heuristics when dynamic field-specific style lookup is unavailable, when the user provides no reference images, or when a generated figure looks too plain, crowded, or unlike a real paper figure. Prefer `dynamic_style_discovery.md` for current field-specific style selection.

## Sources To Emulate At A High Level

Recent open-access examples in medical image segmentation and promptable segmentation are useful examples of figure grammar, but they must not define the style for every field:

- MICCAI 2024 promptable/interactive segmentation papers often use pipeline diagrams that separate prompts, image encoder, mask decoder, iterative refinement, and output masks.
- CVPR 2024 medical segmentation posters commonly present a method as an overview pipeline plus highlighted task-specific prompt or adaptation mechanism.
- Recent Nature-family and Scientific Reports medical AI figures tend to use cleaner, less crowded diagrams with restrained colors, whitespace, and fewer low-level layer labels.

Do not copy any exact figure. Borrow only high-level layout grammar: grouped stages, clear data flow, compact labels, inset modules, contribution callouts, and consistent vector styling.

## Preferred Top-Tier Layout Grammar

Use one of these layouts:

1. Three-panel method figure:
   - Panel (a): Overall framework or inference pipeline.
   - Panel (b): Simplified highlight of the main contribution, not full internals unless requested.
   - Panel (c): Optional training strategy, supervision heads, refinement loop, or output examples.

2. Main pipeline plus insets:
   - Put the full model flow in the center.
   - Attach only one small simplified inset above or below the most important module when the overview would benefit from it.
   - Use thin connector lines from the main module to the inset.

3. Encoder-decoder architecture with side legends:
   - Put encoder stages on the top or left, decoder stages on the bottom or right.
   - Use skip connections as curved or straight bridges.
   - Put repeated blocks in brackets, e.g. "x4 scales".
   - Put a legend for solid arrows, dashed arrows, prompt arrows, and supervision arrows.

4. Promptable segmentation style:
   - Show image input and user prompts as separate inputs.
   - Convert prompts into prompt maps/tokens before fusion.
   - Use a distinct prompt-guidance color such as orange or magenta.
   - Show final mask output with a small image-mask pair when appropriate.

## Visual Detail Rules

- Use a white or very light gray background.
- Use muted blue/teal/gray as the base palette; use one accent color for the proposed module.
- Use flat vector boxes, no 3D cubes unless the method truly uses volumetric data and the user requests it.
- Use short labels: 1 to 4 words when possible.
- Avoid listing every convolution, normalization, activation, or tensor size. Put those in labels only if they are central to the contribution.
- Avoid expanding all innovation internals in the overview. A top-level paper figure should reveal where each contribution acts, not fully specify how every submodule works.
- Use numbered badges C1, C2, C3 for contributions instead of long callout sentences.
- Use module abbreviations inside the image prompt when helpful. Do not output a separate label map.
- Use dashed arrows only for training-only supervision, loss feedback, iterative correction, or optional prompt feedback.
- Use small inset thumbnails for image/mask examples only if the user asks for a more visual figure.

## Prompt Formula

Use this formula only after replacing `[FIELD]` and `[STYLE_CUES]` with current field-specific cues:

```text
Create a publication-quality overall method figure with visual grammar informed by recent top-tier [FIELD] papers: [STYLE_CUES]. Show the full [METHOD] pipeline: [FLOW]. Represent the proposed innovation modules as compact highlighted blocks with contribution badges, showing where they act in the pipeline without expanding all internal operations. Use clean vector graphics, white background, restrained colors, aligned grid layout, thin consistent arrows, grouped stage bands, concise English labels, and journal-ready typography. Avoid photorealism, 3D decoration, crowded text, fake equations, dense submodule details, and overlapping arrows.
```

## PLWM-Net-Like Models

For interactive U-Net/Mamba/frequency models, prefer:

- Main overview: Image and clicks -> click map -> image-click fusion -> encoder -> abstract skip-refinement blocks -> decoder -> abstract dynamic prediction block -> mask.
- Optional small inset: show only a symbolic frequency decomposition or click-guided dynamic prediction, not every internal branch.
- Separate detailed submodule figure: expand learnable DWT, LL/LH/HL/HH subbands, mid-spatial fusion, high-low fusion, RMC mixer, or dynamic attention branches only when the user asks for a detailed module figure.

Use contribution badges:

- C1: Click-guided interaction.
- C2: Frequency-aware skip refinement.
- C3: Click-aware dynamic prediction.

Treat these as inferred candidates unless the user confirms them as official paper innovations.
