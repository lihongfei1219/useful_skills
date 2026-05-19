# Reference Style Transfer

Use this file internally when the user provides reference figures. The goal is to transfer visual grammar, not content.

Never output this analysis as a separate section.

## Required Internal Extraction

For each reference figure, extract these variables:

1. Layout grammar
   - single overview, dual-stream, three-panel, main flow plus inset, top/bottom branches, left-to-right pipeline, vertical stack, or loop.

2. Information hierarchy
   - main path, auxiliary branch, proposed region, shared backbone, supervision path, output region, legend, and visual emphasis order.

3. Module grouping
   - large colored regions, dashed boxes, stage bands, braces, ribbons, compact blocks, shared modules, or separate task branches.

4. Arrow semantics
   - solid flow arrows, dashed supervision arrows, colored guidance arrows, feedback arrows, alignment arrows, interaction arrows, skip connections.

5. Visual rhythm
   - density, whitespace, repeated motifs, compactness, symmetry, spacing, and whether repeated structures are compressed or expanded.

6. Innovation emphasis
   - contribution badges, highlighted boxes, callout regions, colored frames, inset modules, thicker borders, or proposed-method areas.

7. Repetition compression
   - how repeated components are collapsed, grouped, represented by icons, summarized by labels, or visually varied.

8. What not to copy
   - labels, equations, dataset examples, task semantics, icons, exact geometry, paper-specific colors, method names, and visual identity.

## Required Internal Mapping

Create an internal mapping from the reference figure grammar to the user's model:

```text
reference main flow -> user's main model flow
reference auxiliary branch -> user's prompt/click/guidance branch
reference shared backbone -> user's backbone or common feature path
reference highlighted/proposed region -> user's innovation module
reference inset/detail box -> user's submodule detail if requested
reference legend style -> user's arrow/badge legend if needed
reference repeated modules -> user's grouped or compressed repeated stages
```

Use this mapping to write the English prompt. Do not output the mapping.

## Transfer Rules

- Preserve the user's actual architecture from code.
- Preserve the user's innovation text as the source of highlighted contributions.
- Transfer only visual grammar from reference figures.
- Prefer abstraction over literal module stacking.
- If the reference figure has many repeated objects, compress repetition in the generated prompt unless repetition itself communicates meaning.
- If multiple reference figures conflict, use the layout of the clearest reference and borrow secondary cues such as color, arrows, or grouping from the others.

## Prompt Integration

The English prompt should include a sentence like:

```text
Use the provided reference figures as visual grammar references: borrow their [LAYOUT_GRAMMAR], [MODULE_GROUPING], [ARROW_SEMANTICS], [INNOVATION_EMPHASIS], and [VISUAL_RHYTHM], but adapt these cues to the user's actual architecture and do not copy their labels, icons, equations, examples, or task-specific content.
```

For medical image segmentation, a typical adaptation is:

```text
Map the reference main flow to the segmentation pipeline, map the auxiliary branch to click or prompt guidance, map the highlighted region to the proposed refinement or prediction module, and map repeated reference components to compressed multi-scale stages.
```

