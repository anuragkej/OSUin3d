# Traditions at Scott — ground floor

From the doors, walk between the BuckID readers toward the curved salad counter. Turn right for breakfast, or pass the stairs on the left. The dessert case is in the middle; the grill, dish return and beverages are at the back. These are directions through the model, not the real building.

## Evidence

- [Ohio State Dining Services](https://dining.osu.edu/dms/dininglocations/details/traditions-at-scott) identifies Scott House at 160 W. Woodruff Ave., the hot and cold stations and reusable to-go boxes issued at entry.
- [Janice Cha, *Buckeye Bullseye*, Foodservice Equipment Reports, 2016](https://www.fermag.com/articles/6628-buckeye-bullseye/) interviews the dining and design teams. This is the spatial reference: checkpoint, stairs and lift, curved Greens & Grains first, production visible beyond it, desserts with four soft-serve machines near the middle, Local Grill and dish drop farthest in. The other five downstairs concepts are breakfast, buffet/carving, fruits and salads, soup and grilled cheese, and Solutions. Latin and Pan-Asian are upstairs.
- [Alaina Lancaster, *FoodService Director*, 2015](https://www.foodservicedirector.com/foodservice-design/osu-s-revamped-dining-facility-highlights-health-community) reports BuckID readers, large group booths, movable square tables and the progression from salad to burgers. The two trade accounts count stations differently; the model follows Cha's explicit eight-plus-two breakdown. Neither publication's total seat count is a ground-floor target.
- [Kaylin Reusser, *Campus Buildings 101*](https://u.osu.edu/buildinghistory/traditions-dining/) describes frequent visits, omelet kiosks, downstairs fruit and yogurt, and cupcakes, cookies and ice cream in the central dessert area. [A self-described employee's directions on r/OSU](https://www.reddit.com/r/OSU/comments/198jmlp/scotts/) place the kiosks on the right on entry; this detail is anecdotal.
- [Ohio State, *Asking Buckeyes about their favorite meals on campus!*, 2025](https://www.youtube.com/watch?v=vHBWVMah6B4) includes student mentions of Scott omelets and greens. Used the indexed interview transcript for food choices, not as a visual walkthrough. [The Columbus Dispatch's opening-week photo captions](https://www.dispatch.com/picture-gallery/news/local/2015/08/31/traditions-at-scott-dining-hall/532359007/) also document made-to-order omelets and cupcakes.
- [Fortner's own project description](https://fortnerinc.com/osu-traditions-at-scott-booths) places its custom window banquettes on the **second** floor. They inform the type of furniture, not the placement or dimensions of these downstairs booths.

## Interpretation

The 48 × 32 × 5.2 m envelope is the game contract. All coordinates, table counts, circulation widths, ornament, graphic design and equipment dimensions are estimates. The hanging timber drum and scarlet sign are invented to make the curved salad counter easy to spot from the plaza. The warm brown and charcoal palette draws on sampled colors from the [Dining Services banner](https://dining.osu.edu/dms/posts/images/RS163678_Traditions_at_Scott12_scr-1920x640.jpg) and [FoodService Director seating photo](https://eu-images.contentstack.com/v3/assets/blt517884d3ef6fd53e/blt0326d6c62231f334/66d976015405f14d6906c0f5/OSU-seating-large-body.jpg), not identified finish specifications. No source imagery is embedded.

The stair and lift are scenery with solid footprints. Only the public ground floor is playable. Serving trays, food combinations and signs are illustrative, not a current menu or dietary guidance.

## Module verification

Python mock of the shared API: 2,897 calls (1,562 boxes, 1,007 cylinders, 282 beams, 46 text labels), 175 solids. Conservative local bounds in metres: X ±23.842, Y 0.54–31.84, Z 0.001–5.199. The first 9 m have a clear central width of 4.19 m. Checked material names, positive dimensions, all eight station labels and overlapping same-facing box faces at matching rotations.

Sampled five paths from `(0,0)` against rotated solid footprints: straight to `(0,9)`, via `y=5.67` to `(±4.93,28)`, and via `y=1.3` to `(±18,30)`. Minimum center-to-solid distance was 0.506 m for a 0.31 m radius player. `(0,10.4)` correctly intersects the salad counter. These checks exclude the host shell and doors; they are not Blender render or browser tests.
