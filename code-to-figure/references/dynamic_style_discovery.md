# Dynamic Style Discovery

Use this file when choosing figure style for a user's field and the user has not provided reference model figures. The goal is to keep the skill current rather than freezing it to one year, venue, or example.

## Style Source Priority

1. User-provided reference figures have highest priority.
2. Recent top-tier field papers are used only when no user reference figures are provided, or when the user explicitly asks to combine both.
3. Local fallback style guidance is used only when neither reference figures nor current paper lookup are available.

When user reference figures are present, do not override their visual style with external paper trends. Use external trends only to avoid obviously outdated or non-academic presentation.

## Field Selection

Use the user-provided field when available. If absent, infer a provisional field from:

- Model and file names, such as `UNet`, `SAM`, `Mamba`, `Transformer`, `GNN`, `Diffusion`, `Recommender`.
- Imports and libraries, such as `torchvision`, `monai`, `transformers`, `torch_geometric`, `mamba_ssm`.
- Tensor shapes and outputs, such as masks, boxes, class logits, sequences, graphs, rankings, or generated images.
- Losses and heads, such as Dice, BCE, CE, contrastive, diffusion noise prediction, forecasting, retrieval, or ranking losses.
- User innovation text and reference images.

## Recent Style Lookup

When no user reference figures are provided and current browsing or paper lookup is available:

1. Search 3-5 recent top-tier papers in the inferred field from roughly the last 12 months.
2. Prefer official or primary sources:
   - Conference open-access pages.
   - Journal or publisher pages.
   - arXiv pages when linked to accepted work or clearly recent.
   - Official project pages with method figures.
3. Inspect only enough examples to infer figure style. Do not summarize papers in the final response.
4. Use `figure_style_extraction.md` to extract the shared visual grammar:
   - Overall versus detailed-module balance.
   - Single-panel or multi-panel organization.
   - Use of simplified blocks versus internal operation diagrams.
   - Color palette and accent treatment.
   - Arrow semantics and feedback/supervision depiction.
   - How inputs, prompts, masks, tokens, graphs, or generated outputs are shown.
   - Label density and use of abbreviations.

When current browsing is unavailable:

1. Use user-provided reference images first.
2. Use `figure_styles.md` and `recent_paper_patterns.md` as fallback style heuristics.
3. Avoid claiming the style is from the latest papers.

## Style Synthesis Rules

- Borrow high-level visual language only; never copy exact layouts, labels, icons, data examples, equations, or paper-specific structure.
- Keep the user's code and innovation text as the source of truth for model content.
- If recent field figures are detailed but the user asks for an overview, keep innovation internals abstract.
- If recent field figures use many insets, still limit overview figures to compact modules unless the user asks for submodule detail.
- Reference figures control visual style; code controls architecture content; user innovation text controls highlighted contributions.
- Do not imitate generic AI-generated infographic style, marketing diagrams, tutorial slides, decorative 3D blocks, or dashboard-like layouts.
- Adapt venue style to the domain:
  - Segmentation: image/prompt inputs, encoder-decoder flow, mask output, skip or refinement modules, optional supervision paths.
  - Detection: image input, backbone, neck, query/proposal/head modules, boxes/classes output.
  - Multimodal: separate modality streams, encoders, alignment/fusion, contrastive or generative objective.
  - LLM/agents: user/query input, planner, tools, memory/retrieval, execution loop, response.
  - Graph learning: graph input, message passing, pooling/readout, prediction.
  - Time series: sequence windows, temporal/frequency branches, fusion, forecasting/classification output.

## Prompt Wording

Use language like:

```text
Use a visual style informed by recent top-tier papers in [FIELD]: clean left-to-right method overview, restrained color palette, compact highlighted innovation blocks, concise labels, and clear arrow semantics. Borrow only high-level figure grammar from recent papers; do not copy any specific paper layout, labels, icons, equations, or method content.
```
