---
name: figure-to-svg
description: Explicit-invocation-only workflow for reverse-engineering a supplied reference figure into a high-fidelity, fully editable, native SVG plus same-size PNG preview and visual comparison artifacts. Activate only when the current user message contains the exact token `$figure-to-svg`; never invoke implicitly, including for semantically similar requests, attachments, prior-turn use, plain-text mentions without the dollar sign, or UI visibility.
---

# Figure to SVG

## Invocation gate

Proceed only when the current user message contains the exact token `$figure-to-svg`, including the leading dollar sign. If it does not, do not inspect the image, announce this skill, or apply any part of this workflow.

## Governing specification

Before acting, read [references/reconstruction-spec.md](references/reconstruction-spec.md) completely. Treat it as the authoritative execution contract. If this file, older skill wording, a bundled script, or a habitual SVG workflow conflicts with that specification, follow the specification.

Apply these resolved precedence rules:

- Preserve fidelity and editability in the canonical SVG. Never flatten markers, text, groups, IDs, or gradients merely for importer convenience.
- Use SVG markers for arrows and set `markerUnits="userSpaceOnUse"`; do not replace them with generic arrow polygons in the canonical SVG.
- Keep `<defs>`, `<style>`, `<tspan>`, gradients, and simple filters when the reference genuinely requires them and the specification permits them.
- Because the supplied specification mentions both “at least one” and “2–3” correction rounds, follow the stricter requirement: complete at least two render–compare–correct rounds before delivery.
- Favor the exact reference over aesthetic improvement. Reconstruct; do not redesign.

## Required workflow

### 1. Confirm usable input

Locate the reference image attached to the current request or explicitly identified by the user. If no readable image is available, ask the user to attach or identify it; do not invent a reference.

### 2. Measure before drawing

Inspect the image at original resolution. Record an internal coordinate model and element inventory before writing SVG:

- exact pixel width, height, aspect ratio, margins, and `viewBox`;
- each region, node, icon, table, legend, axis, label, and text box;
- bounding boxes, centers, alignment guides, spacing, radii, strokes, colors, and layer order;
- every connector’s start, end, route, direction, arrow class, dash pattern, and semantic role;
- exact visible text, explicit line breaks, font estimates, baseline, alignment, weight, and color.

Sample colors from multiple interior pixels, avoiding antialiasing edges. Use OCR only as an aid; mark uncertain text as `待确认文字` and report it instead of guessing.

### 3. Build the canonical SVG

Use the source pixel coordinate system directly. Create a UTF-8 standalone SVG with explicit `width`, `height`, matching `viewBox`, `xmlns`, and a background matching the reference.

Use editable primitives and semantic groups: `g`, `rect`, `circle`, `ellipse`, `line`, `polyline`, `polygon`, simple `path`, `text`, `tspan`, and reference-justified definitions. Give every major module and connector a unique semantic `id`. Keep text editable and reproduce line breaks explicitly with `tspan`.

Use the simplest faithful primitive. Do not embed any raster image, external resource, base64 payload, screenshot, `foreignObject`, emoji substitute, automatic-trace debris, or monolithic path. Do not globally scale a differently designed canvas or use transforms to conceal incorrect coordinates.

### 4. Validate without flattening

Run:

```powershell
python scripts/validate_svg.py <canonical.svg>
```

Fix every reported error. This validator checks structural and portability requirements without rewriting the artwork. The legacy `scripts/sanitize_svg_for_visio.py` is retained only as a non-destructive validate-and-copy compatibility entry point; it must never strip editable structure.

### 5. Render and compare

Render the canonical SVG to a PNG at the exact source dimensions. Produce:

1. same-size SVG preview PNG;
2. side-by-side comparison;
3. approximately 50% opacity overlay;
4. pixel or perceptual difference image.

Complete at least two correction rounds. In each round, inspect overall geometry, margins, panels, centers, arrows, endpoints, text baselines, icon scale, colors, and layer order. Correct only the responsible elements; never compensate with global scaling.

If a renderer or comparison dependency is missing, use an available equivalent. Do not silently skip comparison. If execution is genuinely impossible after exhausting available tools, state the exact blocker and do not claim completion.

### 6. Final verification

Re-run structural validation and verify visually that:

- the canvas exactly matches the source dimensions;
- all major geometry and alignment meet the tolerances in the governing specification;
- text remains editable and no bitmap is embedded;
- connectors do not cross text or unintentionally cover borders;
- arrow classes, endpoints, directions, and dash rhythms match the reference;
- the SVG opens directly in a browser and remains practical for Inkscape, Illustrator, Figma, Visio, and svg2pptx within the allowed feature set.

Count native editable elements for the delivery summary. Never claim exact 1:1 fidelity when unresolved uncertainty or measurable deviation remains; describe residual differences honestly.

## Deliverables

Save files rather than pasting only a code sample. Use descriptive source-based names and provide clickable paths for:

- complete canonical `.svg`;
- same-size `.png` preview;
- overlay and/or difference image;
- optional side-by-side comparison.

Reply concisely using the delivery fields defined in the governing specification: canvas, editable element count, fonts, colors, arrow types, bitmap status, editable-text status, svg2pptx suitability, correction focus, and remaining small differences.
