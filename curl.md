# Curl Market — public ground floor

From the threshold, look between the pickup shelves toward the clock-tower mural. Walk either side of the cooler island to reach the hot line. Sushi and parfaits flank the island, and both glazed sides have window seats. The host supplies the doors, shell, floor and exterior.

## What the sources establish

- [Ohio State Department of Design, January 2020](https://design.osu.edu/news/design-students-unveil-new-coca-cola-mural-curl-market): the real *Oval Beach* mural is nearly 20 feet wide, in raised sections on a gray wall above the central refrigerated coolers. The model uses that relationship and a 6 m width. Its layered sunset, campus clock, buildings, trees and birds are original geometry, not a copy of the students’ artwork.
- [OSU Dining, Curl Market](https://dining.osu.edu/dms/dininglocations/details/40): 80 W. Woodruff Ave.; retail marketplace with burritos, toasted subs, pasta, Choolaah Indian BBQ, sushi and a yogurt parfait bar. [Dining’s ordering instructions](https://dining.osu.edu/locations/online-ordering-grubhub/) describe mobile preorder and pickup, not specific shelf arrangements.
- [Foodservice Equipment Reports, “Buckeye Bullseye”](https://www.fermag.com/articles/6628-buckeye-bullseye/): the opening-era account describes Curl as an 8,000-plus sq ft marketplace with 242 seats and individual restaurant-like platforms. It discusses refrigeration, drop-in pans and exhaust equipment across the two dining projects; its detailed Scott layout is not evidence of Curl’s layout.
- [Metropolitan Architecture Studio](https://metroarchstudio.com/work/ohio-state-university-north-residential-district) and [MKSK](https://mkskstudios.com/work/the-ohio-state-university-north-residential-district-transformation) describe the district’s pedestrian spine, green spaces, dining and recreation. These are district references, not interior plans.
- Public video references: [Cody Laux’s 2017 Curl Market Tour](https://www.youtube.com/watch?v=cm-GSBKl-3U) and [Ohio State Design’s 2020 mural unveiling](https://www.youtube.com/watch?v=TdWGG-mEW60). Verified titles, dates and descriptions only. The tour predates the mural; neither was used for dimensions.

## Estimates and verification

The 34 × 21 × 4.6 m envelope follows `SPEC.md`. Counter order, shelf counts, colors, glazing details, 68 modeled seats, equipment, ceiling services, bag numbers, kiosk screens and secondary menu text are illustrative. Seating is reduced for circulation, not a capacity claim. Pickup and ordering fixtures are scenery, not interactive terminals. No private spaces or external media are included.

`python3 -B` mock-builder check: 2,537 calls and 105 solid footprints. Estimated bounds including conservative text boxes: X ±16.756 m, Y 0.508–20.544 m, Z 0–4.598 m. The first 4 × 3 m is empty. The narrowest solid-to-solid width on the first 9 m is 5.484 m. A 0.31 m radius cleared 543 samples at X −1.5, 0 and +1.5 m every 5 cm from Y 0 to 9 m. No overlapping solid footprints or co-facing overlapping box faces were detected. This checks local geometry, not the host’s door animation, Blender export or browser rendering.
