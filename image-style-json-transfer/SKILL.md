---
name: image-style-json-transfer
description: Extract a reference image's reusable visual-design system into rigorous valid JSON, or apply an existing visual-design JSON to a new or attached target image. Use for requests such as "send me the design code as JSON," "analyze this image into JSON," "use this JSON on my image," "recreate this art direction with another subject," or any image workflow that separates transferable style, composition, camera, lighting, material, color, styling, and controlled structural character traits from target identity.
---

# Image Style JSON Transfer

Convert visual art direction into a portable structured specification, then use that specification to direct a new image or an edit.

## Select the operation

Choose one mode from the request:

1. `extract` - image reference to JSON.
2. `apply` - target image plus JSON to an image-generation or image-editing instruction.
3. `extract_and_apply` - reference image plus target image; extract the style JSON internally, then apply it.

If the requested mode is clear, proceed without asking. Ask one focused question only when the user has supplied multiple images and their roles are ambiguous.

## Inspect inputs

- View every relevant image before analyzing or editing it.
- Treat an image described as target, subject, identity, product, logo, or source asset as content authority.
- Treat an image described as reference, look, style, lighting, layout, or inspiration as design authority.
- Never infer unreadable text, hidden geometry, exact camera metadata, brand specifications, or identity details as facts. Mark estimates explicitly.
- If an expected attachment is unavailable, state which input is missing instead of pretending to inspect it.

## Mode: `extract`

Analyze the visible evidence from macro structure to micro detail. Return exactly one valid JSON object in a fenced `json` block unless the user requests commentary.

Use this canonical top-level structure, omitting sections that genuinely do not apply:

```json
{
  "schema_version": "1.1",
  "operation": "extract",
  "image_type": "",
  "format": {},
  "art_direction": {},
  "subject": {},
  "composition": {},
  "environment": {},
  "wardrobe_and_styling": {},
  "camera": {},
  "lighting": {},
  "color_grade": {},
  "materials_and_surface_detail": {},
  "typography_and_graphics": {},
  "design_principles": {},
  "transfer_policy": {
    "transfer": [],
    "controlled_transfer": [],
    "preserve_from_target": [],
    "do_not_invent": []
  },
  "avoid": [],
  "uncertainties": []
}
```

### Extraction rules

- Describe relationships, not only objects: hierarchy, scale, rhythm, balance, tension, negative space, contrast, repetition, and focal order.
- Record exact visible colors when sampling is possible; otherwise use qualified color language rather than invented hex values.
- Separate photographic capture from post-production: lens/perspective, camera height and angle, depth of field, lighting direction/quality/ratio, then grade and texture.
- For multi-panel work, specify each panel independently and explain their shared logic.
- Preserve visible text exactly only when fully legible. Otherwise use `"unreadable"` or a functional placeholder.
- Use observable language. Put uncertain estimates in `uncertainties`, for example `"lens estimate: 70-105mm equivalent"`.
- Do not encode the reference person's biometric identity as transferable style.
- Put exaggerated facial anatomy, body proportions, age treatment, expression, or other character-defining morphology in `controlled_transfer` when it is clearly central to the concept. State which traits may transfer and to what degree.
- Do not encode incidental subject traits as mandatory.
- Keep JSON syntactically valid: double quotes, no comments, no trailing commas, and consistent value types.

## Mode: `apply`

Translate the JSON into an image edit or generation while resolving authority in this order:

1. Explicit instructions in the current user request.
2. Target-image identity, product geometry, logo, supplied text, and essential subject content.
3. JSON fields listed under `preserve_from_target`.
4. JSON fields listed under `controlled_transfer` at the stated intensity.
5. Transferable reference design in the JSON.
6. Reasonable implementation choices needed to complete the image.

### Application rules

- Transfer art direction, composition logic, lighting, palette, camera behavior, material treatment, styling language, and finishing.
- Preserve the target's recognizable identity and defining attributes unless the user explicitly requests a transformation.
- Do not transplant the reference person's exact face or biometric identity into the target.
- When facial or anatomical exaggeration is a primary design device, transfer the specified structural traits while retaining enough target landmarks for recognition. Examples include an enlarged jaw, elongated forehead, compressed midface, stylized nose, or altered body proportion.
- Do not copy incidental reference text, logos, brands, or watermarks.
- Adapt rather than force incompatible specifications. Preserve a target product's geometry even when the reference object differs.
- Maintain requested aspect ratio and crop-safe margins. If JSON and user request conflict, follow the user request.
- Convert `avoid` into explicit negative constraints.
- When the user requests an image result, use the available image-generation/editing tool directly. For edits, include every target and reference image through the supported attachment mechanism.
- When the user requests only a prompt, return the final prompt in English inside one Markdown code block, with no prefix or suffix inside the block.

## Mode: `extract_and_apply`

Perform the extraction first, but do not show the intermediate JSON unless requested. Apply the transferable and controlled-transfer fields while preserving target authority. If the result is an image, generate or edit it directly.

## Quality check

Before returning:

- Confirm the output matches the requested mode.
- Confirm every major visible design decision is represented.
- Confirm style, controlled structural transfer, and identity are separated.
- Confirm text and logos were not invented.
- Confirm camera, lighting, materials, color, composition, and exclusions are operational rather than vague.
- Validate JSON syntax in `extract` mode.
- In `apply` mode, check that conflicts were resolved using the authority order.

## Minimal trigger examples

- "Analyze this poster and send its design code as JSON."
- "Apply this JSON art direction to my portrait but keep my identity."
- "Use image one as the visual reference and image two as the subject."
- "Transfer the caricatured jaw and proportions too, but keep me recognizable."
- "Extract the look from this campaign and generate a new product shot."
