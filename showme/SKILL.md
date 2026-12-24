---
name: "showme"
description: "Turn any process (assembly, workflow, procedure) into an interactive step-by-step visual player page with animation and captions. Use on /showme or 'תראה לי שלב שלב'."
---

# SHOWME — step-by-step visual player

Goal: show a process visually, one step at a time, so a non-expert understands it at a glance. Deliver a published HTML artifact. Default language is Hebrew, RTL.

## 1. Steps
- Take the steps from the existing manual or plan if there is one. Otherwise derive them yourself (aim for 8–25 steps).
- For each step: a short title, 1–2 plain sentences, people needed, estimated time (marked as an estimate), and one visual.

## 2. Visuals, in a consistent style
- **Physical build with a 3D model available:** render every step from the SAME camera (fixed fit box), so the object grows in place without jumping around.
  - Parts added in this step: highlighted orange (#F39A3C).
  - Parts already installed: muted gray.
  - Future parts: hidden.
  - Show the back view only when the step happens there, and say so in the caption.
- **Marking, cutting or preparation steps:** use 2D diagrams (plan, section, exploded view) in the same color language.
- **Non-physical processes:** a simple SVG scene or diagram per step, with the changed element highlighted.
- Tag highlighted elements with class "nw" so they animate in.

## 3. Player page
One self-contained HTML file. Each step's SVG goes in a `<template id="vN">` element and is cloned in on step change, which replays the animation.
- Large stage keeping the drawing's aspect ratio.
- Caption bar: step number badge, title, text, people and time.
- Controls:
  - Previous, Play/Pause (autoplay about every 4.5 s, stops at the end), Next.
  - Progress bar.
  - A clickable numbered dot per step (done / current / future states).
  - Keyboard in RTL: ← next, → previous, space toggles play.
- Deep link: `#step-N` (history.replaceState inside try/catch).
- Animation CSS: `.nw{animation:drop .9s cubic-bezier(.2,.8,.3,1) both} @keyframes drop{from{transform:translateY(-60px);opacity:0}to{transform:none;opacity:1}}`, plus a `prefers-reduced-motion` fallback.
- Legend line: what orange and gray mean, and the keyboard keys.
- Links to the full manual or plan, if they exist.
- Heebo from Google Fonts. No external images.

## 4. Check, then publish
- Screenshot several steps with headless Chrome (first, middle, last, any back-view step). Check that the camera is stable, the highlights are right, the caption matches the picture, nothing is cut off, and RTL is correct.
- The step text must match the source manual exactly (numbers, quantities, order). If they differ, fix the source too and say so.
- Publish as an artifact with a short title and icon "play". Reply in one or two lines: what the player shows and how to use it.