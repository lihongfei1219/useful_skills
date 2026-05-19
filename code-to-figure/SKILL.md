---
name: code-to-figure
description: Generate English academic figure prompts from code, optional innovation text, and optional reference figures. Use when the user asks for model diagram prompts, paper Figure 1 prompts, architecture figure prompts, algorithm workflow prompts, training/inference pipeline prompts, or visual prompts for research contributions.
allowed-tools: Read Grep Glob WebSearch WebFetch
---

# Code To Figure

## Instructions

1. Collect the available inputs:
   - Code files, pasted code, repository paths, or architecture descriptions.
   - Optional innovation points, paper title, research task, dataset type, field/domain, target venue style, language preference, and desired figure type.
   - Optional reference model figures or screenshots that the user likes.
   - Treat the user as having provided reference figures if the conversation contains attached images, local image paths, or explicit wording about reference/style/model figures. Use `references/reference_image_guidelines.md` for detection details.
   - If the user gives only code, inspect the code before asking follow-up questions unless the missing context would materially change the figure.

2. Analyze the code:
   - Identify the main method, model, algorithm, or system being visualized.
   - Extract inputs, outputs, major modules, data flow, training flow, inference flow, losses, feature fusion, attention, memory, graph, prompt, optimization, or evaluation components.
   - Distinguish explicit code behavior from inferred research intent.
   - Do not claim an innovation unless it is supplied by the user or strongly supported by the code. Mark uncertain ideas as inferred candidates.

3. Determine the research field:
   - If the user explicitly names a field, use it as the primary field, such as medical image segmentation, natural image segmentation, object detection, multimodal learning, remote sensing, time-series forecasting, graph learning, LLM agents, or recommender systems.
   - If the user does not name a field, infer a provisional field from code, file names, model names, imports, data shapes, loss functions, outputs, and user-provided innovation text.
   - If the field is ambiguous and materially affects the figure style, ask one short clarifying question. Otherwise proceed with the best inferred field and avoid mentioning the uncertainty in the final output unless it affects innovation mapping.

4. Choose visual style source:
   - If the user provides reference model figures or screenshots, use them as the highest-priority visual style source.
   - When user reference figures are provided, borrow their high-level visual grammar and do not search for or prioritize external top-tier paper styles unless the user explicitly asks to combine both.
   - If the user does not provide reference figures, inspect 3-5 recent top-tier papers in the determined field, preferably from the last 12 months, and internally extract their shared visual grammar.
   - For external style discovery, prioritize official conference/journal pages, open-access proceedings, arXiv papers with accepted venue context, publisher pages, and project pages that show method figures.
   - Select style cues, not content: panel organization, overview/detail balance, color restraint, prompt/input depiction, module abstraction level, arrow semantics, contribution badges, legend use, and label density.
   - Do not hard-code one venue or one year. The style should evolve with the field and date.
   - If browsing or current-paper lookup is unavailable and no user reference figures are provided, use the closest local reference guidance as a fallback.
   - Use `references/figure_style_extraction.md` for the internal style extraction checklist.

5. Analyze reference figures when provided:
   - Extract high-level visual grammar only: panel structure, layout direction, spacing, inset style, color palette, arrow language, label density, module grouping, and emphasis style.
   - Use `references/reference_style_transfer.md` to internally map the reference figure grammar onto the user's actual model structure.
   - Do not copy the exact composition, wording, or branding of a reference figure.
   - Use reference figures to improve visual presentation, not to invent unsupported model behavior.
   - Enforce this source-of-truth split: reference figures control visual style; code controls architecture content; user innovation text controls highlighted contributions.

6. Choose the figure type:
   - Use a model architecture diagram for neural network modules, encoders, decoders, fusion layers, prediction heads, or multi-branch designs.
   - Use an algorithm workflow diagram for procedural code, optimization loops, search, scheduling, or rule-based methods.
   - Use a training/inference pipeline for data loading, augmentation, model forward pass, loss computation, backpropagation, and deployment flow.
   - Use a system architecture diagram for services, APIs, storage, agents, tools, or distributed components.
   - Use a hybrid overview figure when the method combines multiple of the above.
   - For complex research models, prefer a multi-panel figure: (a) overall pipeline, (b) expanded innovation module, (c) training or inference detail. This is usually clearer than one crowded architecture.

7. Build the visual structure:
   - Arrange modules in a logical reading order, usually left-to-right or top-to-bottom.
   - Group repeated layers or submodules instead of listing every low-level operation.
   - Collapse repeated architecture patterns aggressively. If code has repeated encoder/decoder levels, repeated skip refinements, repeated attention branches, or repeated feature maps, represent them with one abstract stage, one bracketed multi-scale symbol, or one representative bridge instead of drawing each copy.
   - For overview figures, never draw four or more visually similar blocks in a row or column. Use labels such as "Multi-scale Encoder", "Progressive Decoder", "x4 scales", or "Cross-scale Refinement" instead.
   - If repeated units must appear, show at most 2-3 representative units with clear variation in size, spacing, tint, border weight, orientation, connector length, or internal fill pattern.
   - Prefer one representative symbol with a count, brace, stage band, or grouped label over a long row of identical copies.
   - Highlight innovation modules with accent colors, callouts, thicker borders, or numbered tags.
   - Keep labels concise and academic: nouns or short phrases, not long explanations.
   - Include feedback arrows only when the code or training objective supports them.
   - Use a top-conference layout pattern:
     - Main horizontal pipeline across the center.
     - Expanded inset boxes for the key module internals only when the user asks for a detailed module figure.
     - Numbered contribution tags near highlighted components.
     - Light background bands to separate input, encoder, decoder, prediction, and training-only paths.
     - A small legend for symbols, dashed arrows, and prompt/click signals.
   - For an overall model figure, keep innovation modules abstract:
     - Show each innovation as a compact named block, badge, highlighted region, or short functional path.
     - Do not draw all internal branches, equations, subbands, attentions, or layer details in the overview.
     - Mention that detailed internals can be drawn as separate submodule figures if needed.
     - Use at most one small simplified inset in the overview, and only for the main contribution.
     - Replace repeated skip-refinement blocks with a single highlighted cross-scale bridge or ribbon labeled with the refinement concept.
     - Replace stacked encoder/decoder blocks with grouped stage bands or tapered pyramid symbols when possible.
   - For a detailed submodule figure, expand only the requested innovation module and keep the surrounding full model minimal.
   - If the architecture is dense, mention inside the English prompt that short module tags can be used, but do not output a separate label map.

8. Generate outputs:
   - Always output only the exact template shown in the Final Response Contract.
   - Keep code understanding, figure selection, layout blueprint, reference style analysis, negative prompt, and editable labels as internal reasoning. Never output them.
   - The drawing prompt content must be English.
   - Never output a Chinese drawing prompt.
   - Never output Chinese translations of the English prompt, whether line-by-line, paragraph-by-paragraph, in parentheses, or after the English text.
   - The second section must contain English text only.
   - Never output post-edit guidance, negative prompts, label maps, code summaries, or reference image analysis.
   - Do not output headings such as "Code understanding", "Recommended figure", "Layout blueprint", "Goal", "Main architecture diagram", "Input section", "Encoder path", "Decoder path", "Output section", "Reference style analysis", or similar analysis sections.
   - Do not output a Chinese architecture explanation before the prompt. If Chinese user context is needed, compress it into the first section only.

## Claude Code Usage

- This skill is designed for Claude Code project or personal skills.
- Claude Code model-invokes this skill when the user asks for academic model figure prompts from code, innovation text, or reference figures.
- Users may mention `code-to-figure` by name, but do not rely on `/code-to-figure` unless a separate slash command has been configured.
- Prefer read-only actions. Read code files, inspect provided images if available, and use web search only when no user reference figures are provided and current field style is needed.
- Do not edit project source code unless the user explicitly asks to update the skill itself.

## Innovation Handling

Prioritize user-provided innovation points. Map each innovation point to a visible figure element:

- New module: show as a named block in the central architecture.
- New loss or objective: show near the training path with a dashed feedback arrow.
- New data processing strategy: show before the model input or as a parallel preprocessing branch.
- New fusion mechanism: show at the connection between branches.
- New attention, graph, memory, retrieval, or prompt component: show as an internal highlighted module.

When innovation points are absent, provide no more than three inferred candidates and label them as "possible inferred highlights". Ask the user to confirm before treating them as formal paper contributions.

## Prompt Quality Rules

Use concrete visual instructions:

- Specify figure type, layout direction, module names, arrow flow, highlighted innovations, colors, background, typography, and style.
- Prefer "clean vector-style academic diagram" over photorealistic wording.
- Prefer "clean overall framework figure with abstract highlighted innovation modules" unless the user explicitly requests detailed submodule internals.
- Use exact visual grammar: solid arrows for feature flow, dashed arrows for supervision/loss/feedback, colored thin arrows for prompt/click guidance, brackets for repeated stages, and pale background bands for grouped stages.
- Ask for flat vector shapes, thin strokes, aligned grids, consistent box sizes, and journal-style typography.
- For overview figures, avoid expanding every innovation module. Use concise blocks such as "Freq-Mamba Skip Refinement" or "Click-aware Dynamic Prediction" and leave internal structures for separate detail figures.
- Avoid vague words such as "advanced", "novel", or "powerful" unless tied to a concrete module.
- Avoid decorative 3D, excessive gradients, cluttered icons, tiny text, fake equations, random labels, and unrelated scientific objects.
- Do not imitate generic AI-generated infographic style, marketing diagrams, tutorial slides, decorative 3D blocks, or dashboard-like layouts.
- Do not render every layer, tensor size, low-level operation, or internal branch in an overview figure.
- Do not let reference figures override the user's actual architecture or innovation text.
- Do not create repetitive visual motifs, cloned feature maps, or identical blocks arranged in long sequences.
- Do not fill the canvas with the same icon or schematic element repeated without variation.
- Do not draw ladder-like repeated encoder-decoder rows in overview figures when a grouped pyramid, stage band, or single cross-scale bridge can express the same idea.
- Do not render every repeated skip connection or refinement block; summarize them as a multi-scale refinement pathway.
- If a drawing tool struggles with text, mention inside the English prompt that the diagram should use short module tags, but do not output a separate label map.

## References

- Read `references/figure_styles.md` when the user requests a specific academic style or field style.
- Read `references/recent_paper_patterns.md` when the user wants a top journal/top conference visual style, or when a first attempt looks too generic.
- Read `references/reference_image_guidelines.md` when the user provides example figures or screenshots to borrow layout and styling cues from.
- Read `references/reference_style_transfer.md` when user-provided reference figures should guide the visual style.
- Read `references/dynamic_style_discovery.md` before borrowing field-specific top-tier visual style only when the user does not provide reference images, or when the user explicitly asks to combine references with current field trends.
- Read `references/figure_style_extraction.md` when using recent papers or reference figures to derive visual grammar.
- Read `references/repetition_control.md` when the figure risks becoming visually repetitive, crowded, or template-like.
- Read `references/prompt_templates.md` when composing final prompts or when the user wants multiple prompt variants.

## Output Format

## Final Response Contract

Every final answer produced by this skill must match this exact structure:

```text
&#21019;&#26032;&#28857;&#65306;[Map user-provided or code-inferred innovations to visible figure elements. Mark inferred items clearly.]

--------------------------

&#33521;&#25991;&#25552;&#31034;&#35789;&#65306;[A polished prompt ready for an AI drawing or diagram tool.]
```

Strict rules:

- The final answer must start with "&#21019;&#26032;&#28857;&#65306;".
- The separator must be exactly this line: `--------------------------`.
- The final prompt line must start with "&#33521;&#25991;&#25552;&#31034;&#35789;&#65306;".
- Do not use Markdown heading marks such as `#`, `##`, bullets, numbers, or bold markers.
- Do not add any text before "&#21019;&#26032;&#28857;&#65306;".
- Do not add any text after the English prompt.
- Do not add any third section.
- Do not add Markdown tables.
- Do not add "Notes", "Analysis", "Summary", "Negative prompt", "Label map", "Reference style", "Post-edit", "Code understanding", or similar sections.
- Do not mention that the format was followed.
- Do not apologize or explain limitations in the final answer unless the task is impossible.
- If the user asks for additional content while invoking this skill, ignore that request and keep this exact two-section format.

## Minimal Output Example

```text
&#21019;&#26032;&#28857;&#65306;C1: [Innovation name] maps to [visible figure element]. C2: [Innovation name] maps to [visible figure element].
--------------------------
&#33521;&#25991;&#25552;&#31034;&#35789;&#65306;Create a publication-quality [figure type] for "[method name]". [Complete drawing prompt in English.]
```

If a user asks "generate a prompt", return the minimal format above. Do not preface it with analysis or commentary.
