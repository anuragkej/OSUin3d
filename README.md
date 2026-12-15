# North Campus, Columbus

An unofficial, real-time exterior study of Ohio State's North Residential District. Vite + Three.js, no API keys or server-side services. Requires WebGL 2.

Run `npm ci` and `npm run dev`. For production use `npm run build` and serve `dist/` (Vercel's Vite preset). With `npm run preview` running, `node smoke.mjs` exercises the production viewer in installed Chrome.

Walk with WASD or arrows, drag to look, Shift to run, scroll to zoom. F switches to aerial navigation; Q/E change altitude. On touch screens use the pad and drag. Use the dropdown to reset at a landmark.

## Sources and limits

- `map.json` is a derived database © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright), licensed under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). To refresh, download [the map extract](https://api.openstreetmap.org/api/0.6/map?bbox=-83.0194,40.0018,-83.0082,40.0068) as `campus.osm`, then run `npm run map` with Python 3. Map coordinates are local metres relative to 40.004, -83.013.
- [Poly Haven](https://polyhaven.com/license) CC0 assets: [sky](https://polyhaven.com/a/syferfontein_18d_clear_puresky), [brick](https://polyhaven.com/a/red_brick_03), [grass](https://polyhaven.com/a/aerial_grass_rock), [concrete](https://polyhaven.com/a/concrete_wall_007).
- Architectural references: [HKS](https://www.hksinc.com/what-we-do/projects/the-ohio-state-university-north-residential-district-transformation/) and [MKSK](https://mkskstudios.com/work/the-ohio-state-university-north-residential-district-transformation).

Mapped footprints, paths, courts and tree locations; approximate heights, procedural facades, plantings, furniture and signs. Flat terrain. No interiors. Not a surveyed model or wayfinding tool.
