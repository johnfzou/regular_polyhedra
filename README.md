# The 48 regular polyhedra

An interactive page showing all 48 regular polyhedra (Grünbaum–Dress): the 9 Platonic and Kepler–Poinsot
polyhedra, their 9 Petrials, and the 30 infinite ones. Every face is drawn as a coloured strand running along its
edges, so faces that share an edge, or wind around each other, can be told apart.

## Files

| File | What it is | Needed on the website |
|---|---|---|
| `index.html` | the page: code, geometry and text | yes |
| `config.js` | drawing settings, one block per polyhedron | yes |
| `README.md` | this file | no  |
| `tools/` | rebuilds the geometry inside `index.html` (see the end) | no |

The page loads three.js from a CDN, so it needs an internet connection; nothing else.

## Changing how a polyhedron is drawn

Each polyhedron has one block in `config.js`, named by its symbol:

```js
P['{4,4}#{oo}'] = {
  cells: 31,
  layers: 7,
  strand: 0.02,
  edge: 0.02,
  ...
};
```

Change a number, save, reload the page. Each block affects only that polyhedron. If the same polyhedron has two
blocks, the lower one wins, so a block can simply be pasted at the end of the file.

A block lists only the settings that do something for that polyhedron. A setting left out falls back to a default;
a setting that does nothing for that polyhedron is ignored.

### The dev panel

Open the page with `?dev` in the address, e.g. `index.html?dev#p-5-5s2` (locally) or
`https://…/?dev#p-5-5s2` (online). Under the picture appear sliders for exactly the settings that do something for
the polyhedron shown, and a text box with its block in `config.js` form. Move the sliders, then press *Copy* and paste the
block into `config.js` (over the old one, or at the end). Slider changes are kept in your browser until you press
*Reset to config.js*, and only show with `?dev`; visitors never see them.

### Settings

Sizes are radii, in edge lengths of the drawing; a bigger number is thicker. Small polyhedra are scaled down
automatically, so the same number looks about the same everywhere.

| Setting | Used by | What it does |
|---|---|---|
| `strand` | all | the coloured face strands |
| `edge` | all | the grey edges |
| `dot` | all | the vertex dots |
| `marker` | all | the highlighted vertex in *Faces at one vertex* |
| `ball` | all | the corner balls in *One face* |
| `faint` | all | the other faces, greyed out, in *Faces at one vertex* |
| `model` | the first 18 | how the strands are placed (below) |
| `step` | `model: 'step'` | how far each corner is moved onto the middle edge, in edge lengths |
| `cross` | where strands swap sides (below) | half-length of the swap, in edge lengths (0.5 = the swap takes the whole edge) |
| `weave` | where strands swap sides | 0 = the two strands of the edge pass through each other, 1 = one goes over the other |
| `lift` | `weave: 1` | how far over, in strand radii (add it to a block when you set `weave: 1`; default 2.2) |
| `cells` | infinite ones | how many faces are shown (below) |
| `layers` | the helix ones and their Petrials | how many layers of vertices high (below) |
| `radius` | `{oo,3}^(a)`, `{oo,3}^(b)` | everything within this many edge lengths of the centre vertex |

**model** (the first 18 only; the infinite ones always place strands against the edges):

- `'hug'`: each strand runs alongside its edge, touching it. For faces that are flat polygons.
- `'step'`: each face corner is moved a little way (`step`) from the vertex onto the edge lying between the face's
  two edges there. Used for {5,5/2}, {3,5/2} and their Petrials {6,5/2}, {10/3,5/2}, whose faces wind twice round
  each vertex.
- `'petrie'`: Petrials. The corners are those of the partner's `'hug'` drawing; the two strands on an edge swap sides
  in the middle of it (`cross`, `weave`, `lift`).

**Where strands swap sides:** on a skew face, a zigzag or a helix, the strand of an edge is on one side of the edge
at one end and on the other side at the other end, so it changes sides mid-edge; `cross`, `weave` (and `lift`) say
how. Polyhedra whose faces are all flat (the 9, the three plane tilings {4,4}, {3,6}, {6,3}, and the three sponges
{6,6|3}, {6,4|4}, {4,6|4}) have no such edges, so these settings are not in their blocks.

**How much of an infinite polyhedron is shown:**

- `cells`: the faces nearest the centre vertex, this many (faces at the same distance as the last one are added
  too, so the picture keeps its symmetry; the dev panel says how many are actually shown).
  A Petrial with infinite faces counts its partner's faces and shows exactly its partner's edges.
- The helix ones, {4,4}#{oo}, {3,6}#{oo}, {6,3}#{oo}: every helix winds up a column over one tile of the plane
  tiling, so `cells` counts tiles, as for the tiling and its #{} blend, and `layers` says how many layers of
  vertices high the columns go. A helix rises one layer per edge: one full turn is 4 layers over a square, 3 over a
  triangle, 6 over a hexagon.
- `radius`: for `{oo,3}^(a)` and `{oo,3}^(b)`, whose faces are infinite in both of them.

**Keep these numbers equal**, so polyhedra with the same edges show the same piece of them:

| Same edges | Setting |
|---|---|
| {4,4} and {oo,4}_4 | `cells` |
| {3,6} and {oo,6}_3 | `cells` |
| {6,3} and {oo,3}_6 | `cells` |
| each blend with its Petrial, e.g. {4,4}#{} and {oo,4}_4#{}, {4,4}#{oo} and {oo,4}_4#{oo} | `cells` (and `layers`) |
| {6,6\|3} and {oo,6}_6,3; {6,4\|4} and {oo,4}_6,4; {4,6\|4} and {oo,6}_4,4 | `cells` |
| {6,6}_4 and {4,6}_6 | `cells` (counts {6,6}_4's faces) |
| {6,4}_6 and {oo,4}_.,*3 | `cells` (counts {6,4}_6's faces) |
| {oo,3}^(a) and {oo,3}^(b) | `radius` |

The blends #{} and #{oo} of a tiling also use the tiling's `cells`, so they cover the same tiles.

## Rebuilding the geometry (rarely needed)

`tools/geometry.json` holds the vertices and faces; `tools/build.py` writes them into `index.html`, together with
what the page needs to extend the infinite ones (`complete.py`, `opentile.py`). Run it only if the geometry
changes, not for drawing settings:

```
python3 tools/build.py
```

It needs only Python 3 and takes about half a minute.
