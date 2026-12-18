# North Recreation Center (NRC) · Columbus

`rec.py` furnishes the public ground floor at 149 W. Lane Ave. This is **not Jesse Owens North**. Only the ground floor is playable. The upper galleries and open stairs are scenery; a retractable belt and glass returns block the first flight while leaving the space under the high landing open.

## Public evidence

- [HKS — North Residential District Transformation](https://www.hksinc.com/what-we-do/projects/the-ohio-state-university-north-residential-district-transformation/) describes a three-story atrium, open stairs, fully glazed facade and open gym. HKS lists 27,000 ft²; [Ohio State Rec Sports — NRC](https://recsports.osu.edu/fms/facilities/nrc) lists 28,000 ft², three floors of fitness equipment and four multipurpose rooms. Neither figure is a measured footprint for this model.
- [Ohio State — Inclusive Recreation](https://recsports.osu.edu/membership-access/inclusive-recreation) lists cable machines, Human Sport, Kinesis, Techno Gym and a Synergy 360 at NRC. [The Lantern's opening coverage](https://www.thelantern.com/2016/08/north-recreation-center-opens/) reports BuckID entry, free weights, machines and a multifunction station.
- Student accounts on r/OSU describe [ground-floor weights, upstairs cardio and ID checks](https://www.reddit.com/r/OSU/comments/qmfctk/questions_about_the_north_recreation_center/), [ellipticals, treadmills, rear bikes, lockers and bottle fillers](https://www.reddit.com/r/OSU/comments/lhnwq0/any_advice_for_a_newbie_trying_a_campus_rec_center/) and [two squat racks with limited lifting space](https://www.reddit.com/r/OSU/comments/cgn6mq/north_rec_free_weights/). These are dated anecdotes, not current inventory. Accounts disagree about downstairs cardio.

## Reconstruction choices

The host supplies a 40 × 24 × 14 m envelope. The 5.8 m gallery clearance, decks at 6.12 and 10.20 m, stair runs and landings, desk location, equipment counts, finishes, light fixtures, signs and access barrier are modeling choices, not surveyed dimensions or official wayfinding. Ellipticals share the ground floor with strength equipment; treadmills and bikes occupy the galleries. Machines use generic geometry. No private spaces or image planes are modeled.

## Local check

Python mock builder: **PASS** — 2,322 primitive calls, 54 ground-floor collision shapes. Estimated bounds in metres: X −19.775…19.775, Y 0.50…23.79, Z 0…13.91 (text widths approximated). A 0.31 m-radius avatar cleared the central 4 m through Y=3 and 3 m through Y=9 on a 0.1 m grid. The base barrier and side returns blocked approach; X=1 remained open through Y=16.9. This checks the module, not Blender export, host doors or browser gameplay.
