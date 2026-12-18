# North Campus on foot

Walk across the Columbus North Residential District, enter furnished public spaces and come back outside in one continuous world. The player never opens a map, loads a panorama or changes scenes to go inside. The build contains no Google imagery, API calls or keys.

## Scope and evidence

Reconstruct the ground floor of Traditions at Scott, North Recreation Center and Curl Market. Keep surrounding residences as exterior context. Use public sources and plausible human dimensions. Do not present estimated layouts as plans or model private rooms. The clock tower, opposite facades, furniture, food service and exercise equipment must read from eye height. The goal is visual resemblance, not a survey or an evacuation map.

The existing `controls.js` tests whole building polygons. Every point inside is forbidden, so a doorway mesh alone cannot work. Replace that boundary with the actual pieces of wall, furniture and operable doors. Use Blender as the asset author, glTF as the portable scene and Three.js for low-latency input and rendering. A second hand-authored collision map would drift each time a doorway moves.

## Authoring contract

Every Blender module implements `build(s)` in Python. Work in metres, local X right, Y into the room, Z up. The front door is at (0,0,0). All positions are object centres. The shared builder provides:

- `s.box(material, x,y,z, width,depth,height, a=0, solid=False)` with rotation `a` in radians around Z. Use `solid=True` on wall segments, counters, columns and furniture. Single collision proxy per piece. Never give the floor a collider.
- `s.cyl(material, x,y,z, radius,height, axis='z', solid=False)` with axis x, y or z.
- `s.text(string, material, x,y,z, size, a=0)` faces negative Y. Rotate by pi for positive Y.
- `s.beam(material, (x,y,z), (x,y,z), radius)` for round rods between points.
- Materials `brick, concrete, stone, plaster, tile, oak, walnut, grass, steel, chrome, black, rubber, white, red, glass, light, slate, gold, denim, green`. A hex string like `#ab3322` is also valid. Glass is tinted but transparent. Light is emissive.

The host builds the floor, ceiling, exterior, sliding glass doors and upper volumes. Interior modules furnish inside these envelopes. Keep an accessible central aisle at least 3 m wide from the front door to 9 m inside. Keep the central 4 m of the first 3 m empty. No coplanar surfaces. Put realistic detail on accessible objects and use real structure, not image planes. The host batches by material. Limit each interior to roughly 3,000 primitive calls.

| Module | Front centre east, north | Rotation | Interior bounds | Clear height |
| --- | --- | --- | --- | --- |
| scott.py | -14, 33 | +90° | x ±24, y 0..32 | 5.2 |
| rec.py | 18, 129 | 0° | x ±20, y 0..24 | 5.8 with open atrium above centre |
| curl.py | 163, 30 | -90° | x ±17, y 0..21 | 4.6 |

World origin is 40.004° N, 83.013° W. Blender uses east, north, elevation. glTF uses east, elevation, negative north. Gameplay metadata stays in east/north metres. The avatar has a 0.31 m radius, 1.67 m eye level, 1.82 m standing height, walking acceleration, wall sliding and gravity. Door leaves and their solid extents move together. The route supports keyboard, mouse and touch.

## Acceptance

Measure completed round trips into furnished rooms, not the number of meshes. Baseline zero. Target three independent doorways across at least three build iterations. From the path cross a threshold, advance eight metres without teleporting, turn around and exit. Repeat with a path into adjacent glazing as a negative control. Check furniture collision, open space, a door closing after exit, and outdoor travel between buildings. Check the Blender file and exported scene, then inspect desktop and mobile browser frames. Record failed checks as failures, not partial passes.
