# Prompt Templates

Use these templates only to compose the second required section, `English prompt`. The second section must contain English text only. Never output Chinese translations, bilingual explanations, separate Chinese prompts, negative prompts, label maps, notes, or extra sections.

## Overall Framework With Abstract Innovations

```text
Create a publication-quality overall framework figure for "[METHOD_NAME]". Focus on the complete pipeline and the positions of the innovation modules. Do not expand the internal details of every innovation module, because detailed submodule diagrams will be drawn separately. Use a visual style informed by [STYLE_SOURCE], borrowing only high-level figure grammar such as layout, grouping, color restraint, arrow language, and label density.

Use a white background, flat vector graphics, restrained colors, and one accent color for highlighted innovation modules. Arrange the main flow as: [INPUT] -> [AUX_INPUT_OR_PROMPT] -> [FUSION] -> [ENCODER] -> [ABSTRACT_INNOVATION_BLOCK_1] -> [DECODER] -> [ABSTRACT_INNOVATION_BLOCK_2] -> [OUTPUT]. Draw each innovation as a compact highlighted functional block or rounded region, with contribution badges C1, C2, C3 showing where they act in the pipeline.

Use solid arrows for feature flow, colored arrows for prompt or auxiliary guidance, and dashed arrows only for training-only supervision or feedback. Use clean arrows, grouped stages, consistent thin strokes, concise English labels, and professional paper Figure 1 typography. Avoid dense submodule details, long text inside boxes, fake equations, decorative 3D rendering, dark backgrounds, heavy gradients, messy arrows, overlapping modules, unreadable tiny text, and any copied content from reference figures.

Avoid repetitive visual motifs, cloned feature maps, and long sequences of identical blocks. Compress repeated operations into grouped stages, vary repeated units visually, and use representative symbols instead of duplication. Do not draw every encoder and decoder level separately; represent repeated backbone stages as grouped multi-scale regions and repeated skip refinements as one highlighted cross-scale refinement bridge or ribbon.
```

## Detailed Submodule Figure

Use this only when the user explicitly asks for a detailed submodule diagram.

```text
Create a publication-quality detailed submodule figure for "[MODULE_NAME]" from "[METHOD_NAME]". Focus on the internal mechanism of this module while keeping the surrounding architecture minimal. Show [MODULE_INPUT] entering [INTERNAL_STEP_1], [INTERNAL_STEP_2], and [INTERNAL_STEP_3], then producing [MODULE_OUTPUT]. Use concise English labels, clean vector graphics, aligned blocks, thin arrows, and one accent color for the core operation. Keep the diagram faithful to the code and provided innovation text. Avoid unrelated components, fake equations, crowded annotations, and decorative effects.

Avoid repetitive motifs, identical repeated blocks, and template-like duplication. If the module has repeated internal operations, summarize them with grouped labels rather than drawing every copy.
```

## Text-Robust Prompt

Use this style inside `English prompt` when long text may render poorly.

```text
Use short module tags such as M1, M2, M3, C1, C2, and C3 inside the figure instead of long labels. Keep all labels concise and avoid paragraph text inside boxes. The diagram should remain understandable through layout, arrows, grouping, and contribution badges.

Use the same tag style consistently, but do not repeat the same visual glyph many times without variation.
```

## Reference-Image-Aware Addition

Append this idea inside `English prompt` when the user provides reference figures:

```text
Use the provided reference figures only as high-level visual style references. Borrow their layout rhythm, module grouping, color palette, arrow style, highlighted regions, and label density, but do not copy their exact structure, text labels, icons, equations, examples, or paper-specific content. Adapt the visual grammar to the actual model architecture extracted from the user's code.

Map the reference main flow to the user's model pipeline, the reference auxiliary branch to the user's prompt/click/guidance branch, the reference highlighted region to the user's innovation module, and the reference repeated components to compressed grouped stages. Borrow visual grammar, not method content.
```

## Current Field Style Addition

Append this idea inside `English prompt` when no user reference figures are provided and field-specific current style is available:

```text
Use a visual style informed by recent top-tier papers in [FIELD]: clean method overview, restrained palette, compact highlighted innovation blocks, concise labels, and clear arrow semantics. Borrow only high-level figure grammar from recent papers; do not copy any specific paper layout, labels, icons, equations, or method content.
```
