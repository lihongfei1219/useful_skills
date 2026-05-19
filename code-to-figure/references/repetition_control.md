# Repetition Control

Use this file internally when the figure risks becoming visually repetitive, crowded, or template-like.

## Core Rule

The figure should communicate structure, not repetition. Do not render many identical objects when one grouped object or one representative object with a count is enough.

For top-tier paper style, abstraction is preferred over literal code expansion. Repeated modules in code should usually become one visual concept in the overview figure.

## Compression Rules

- Merge repeated low-level operations into one grouped block.
- Replace long chains of identical blocks with a single stage label such as "x3", "x4", or "multi-scale".
- Replace repeated feature maps with one representative feature-map symbol plus a grouped label.
- Replace repeated tokens, anchors, or nodes with a compact set of representative symbols.
- Use grouped bands, braces, or stage containers instead of line-by-line duplication.
- Replace repeated skip-refinement modules with one cross-scale refinement bridge, ribbon, or band.
- Replace encoder/decoder ladders with abstract pyramid shapes, stage bands, or two representative levels plus an ellipsis.
- Replace repeated arrows with one main flow arrow and one grouped cross-scale connector.

## Variation Rules

When repeated units must appear, vary at least one of the following:

- Size
- Spacing
- Tint
- Border weight
- Shape emphasis
- Orientation
- Connector length
- Internal fill pattern

Do not keep duplicated units visually identical unless the user explicitly asks for a schematic repetition pattern.

## Overview Figure Priority

For overview figures:

- Prefer conceptual stages over repeated micro-blocks.
- Show one representative path per major function.
- Compress redundant decoder or encoder details into grouped labels.
- Avoid parallel rows of visually identical boxes or repeated icon grids.
- Show at most 2-3 representative repeated units if a repetition must be visible.
- Avoid literal "E1/E2/E3/E4 -> block -> D1/D2/D3/D4" ladders; use "Multi-scale Encoder -> Cross-scale Refinement -> Progressive Decoder" instead.

## Submodule Figure Priority

For detailed submodule figures:

- Show only the internal structure that explains the contribution.
- Keep repeated internal operations compact and non-uniform.
- If the module contains many similar steps, summarize them with a grouped abstraction instead of drawing all copies.

## Negative Visual Patterns

Avoid:

- Repeated identical feature-map thumbnails.
- Repeated identical icons or shapes across the canvas.
- Rows of the same box with no variation.
- Four or more similar blocks in a row or column.
- Repeated refinement blocks at every scale in an overview diagram.
- Symmetric ladder diagrams that mirror code but create visual fatigue.
- Template-like grids that consume space without adding meaning.
- Overly symmetric diagrams that feel mechanically generated.

## Prompt Integration

Use wording like:

```text
Avoid repetitive visual motifs, cloned feature maps, and long sequences of identical blocks. Compress repeated operations into grouped stages, vary repeated units visually, and use representative symbols instead of duplication.
```

For encoder-decoder segmentation models, use wording like:

```text
Do not draw every encoder and decoder level separately. Represent the backbone as grouped multi-scale encoder and progressive decoder regions, connected by one highlighted cross-scale refinement bridge that summarizes repeated skip refinements.
```
