# North Campus, Columbus

Explore Ohio State's North Residential District and walk through the doors of three public spaces. Collect a bowl at Traditions at Scott, check in at North Rec and find order 143 at Curl Market. No Google Maps, photographs of interiors, API keys or server-side services are needed to play.

Run `npm ci` and `npm run dev` with Node 20 or newer. Open the printed URL in a WebGL 2 browser. For production run `npm run build` and serve `dist/` with a static host.

Walk with WASD or arrows, drag to look, hold Shift to run, jump with Space and press E to interact. Double-click to lock the mouse and press Esc to release it. The arrow points to the next entrance, then the pickup, then the exit. It shows bearing, not a path around walls. On a phone, use the left pad to walk, drag the scene to look and tap the prompt. The dropdown resets you outside a landmark. F switches to aerial view and returns you to where you started. Q/E change altitude. Use Performance mode for a lighter render.

## Models and verification

Open `NorthCampus.blend` in Blender 5.3 to inspect the three venues. Each collection contains a shell, interior, sliding leaves and a pickup. `public/campus.glb` is the game asset. The surrounding district, trees and paths are drawn separately by Three.js from `map.json`. The [spec](SPEC.md) describes the shared coordinate and collision contract.

`npm run model` rebuilds the generated blend, glTF and `venues.json` from Python if `blender` is on PATH. Save manual Blender edits separately before rebuilding. The game itself never needs Blender installed.

For the same build through [Blender Lab MCP](https://www.blender.org/lab/mcp-server/), clone the official bridge locally and set up its dependencies once:

```sh
git clone --depth 1 --branch v1.0.3 https://projects.blender.org/lab/blender_mcp.git .tools/blender-mcp
uv --directory .tools/blender-mcp/mcp sync
.tools/blender-mcp/mcp/.venv/bin/python blender_build.py
.tools/blender-mcp/mcp/.venv/bin/python blender_build.py --build
```

The first Python invocation inspects the file. The second requests a rebuild through `execute_blender_code_for_cli` over stdio. Set `BLENDER_PATH` if Blender isn't installed at the default Mac location or on PATH elsewhere.

Run `npm test` to exercise the exported doors, collision shapes and connected walk. Run `npm run preview -- --port 4180` after building, then `npm run smoke` in a separate terminal with Chrome installed. It enters each building from its own exterior, collects each item and checks exits, aerial mode and graphics switching. Captures go to `evidence/`.

## Sources and limits

- `map.json` is a derived database © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licensed under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). To refresh, download [the map extract](https://api.openstreetmap.org/api/0.6/map?bbox=-83.0194,40.0018,-83.0082,40.0068) as `campus.osm`, then run `npm run map` with Python 3. Map coordinates are local metres relative to 40.004, -83.013.
- [Poly Haven](https://polyhaven.com/license) CC0 sky, bark, brick and concrete, and EZ-Tree foliage. See [asset credits](public/credits.txt).
- Architectural references: [HKS](https://www.hksinc.com/what-we-do/projects/the-ohio-state-university-north-residential-district-transformation/) and [MKSK](https://mkskstudios.com/work/the-ohio-state-university-north-residential-district-transformation).

- Exterior references by Blervis on Wikimedia Commons: [Scott](https://commons.wikimedia.org/?curid=57973923) and [North Rec](https://commons.wikimedia.org/?curid=57973525). Used for visual reference, not embedded.
- Research notes and interpretation for [Scott](scott.md), [North Rec](rec.md) and [Curl](curl.md).

This unofficial reconstruction uses simplified building outlines and flat terrain. The room layouts, finishes, equipment, doorway positions and game interactions are estimates. Only the three public ground floors are playable. Stairs, upper galleries, housing and other buildings are scenery. Do not use the game for navigation.
