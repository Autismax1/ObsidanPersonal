---
tags:
  - "#utility"
created: 2026-11-29
---

# Advanced Canvas

Everything is set from the canvas UI: **select a node or edge → popup menu** above it, or **right-click**, or the **command palette** (Ctrl+P → "Advanced Canvas: …").
Some features are off by default: Settings → Advanced Canvas.

Live examples of every style: [[Advanced Canvas Demo.canvas|Advanced Canvas Demo]]

![[Advanced Canvas Demo.canvas]]

## Node styles (popup menu)
| Option | Values |
|---|---|
| Shape (text nodes) | Round Rectangle · Pill · Diamond · Parallelogram · Circle · Predefined Process · Document · Database |
| Border | Solid · Dashed · Dotted · Invisible |
| Text Alignment | Left · Center · Right |

## Edge styles (popup menu)
| Option | Values |
|---|---|
| Path Style | Solid · Dotted · Short Dashed · Long Dashed |
| Arrow Style | Triangle · Triangle Outline · Thin Triangle · Halved Triangle · Diamond · Diamond Outline · Circle · Circle Outline · Blunt |
| Pathfinding Method | Bezier · Direct · Square · A* (routes around nodes) |
| Flip Edge | swaps the arrow direction |

## Commands (Ctrl+P)
| Command | What it does |
|---|---|
| Create text node / Create file node | new node without the toolbar |
| Group selected nodes | wraps the selection in a group |
| Toggle collapse group | fold a group to its title |
| Encapsulate selection | moves the selection into a new canvas, linked from here |
| Swap nodes | swaps the positions of 2 selected nodes |
| Flip selection horizontally / vertically | mirrors the layout |
| Select connected / incoming / outgoing edges | edge selection from the selected nodes |
| Select all edges | |
| Next node / Previous node | jump along edges |
| Zoom to fit / Zoom to selection | |
| Toggle Focus Mode | blurs everything except the selected node |
| Toggle readonly | lock the canvas (optionally no zoom, pan or popups) |
| Copy wikilink to node | link to one node from a note |
| Pull backlinks / outgoing links to canvas | adds the linked notes as file nodes |
| Save node as template | reuse a styled node |
| Export canvas as image / Export selected nodes as image | PNG/SVG, transparent background possible |
| Insert PDF for annotation / Pin PDF page | PDF pages as nodes you can draw on |

## Presentations
1. Drag a **slide** from the canvas toolbar (or "Create new slide") around the content of each slide.
2. Connect slides with edges in the order you want them shown.
3. Right-click the first slide → **Set as start slide**.
4. **Start presentation** · arrow keys or PgUp/PgDown · **End presentation** / **Continue presentation**

## Other features
- **Portals**: a file node pointing at another `.canvas` can show that canvas inline (portal button in the node popup).
- **Collapsible groups**: fold/unfold button on the group title.
- **Floating edges**: an edge dropped on a node's center picks the best side by itself.
- **Auto file node edges**: links in a note's `canvas-edges` frontmatter become edges between file nodes.
- **Edge highlight**: outgoing (optionally incoming) edges of the selected node light up.
- **Auto resize node**: a node grows to fit its text.
- **Z-ordering** and **aspect ratio** controls: right-click a node.
- **Metadata compatibility**: canvas links show in backlinks and the graph view.

[[Markdown Cheatsheet]] · [[Advanced Multi Column Cheatsheet]]
