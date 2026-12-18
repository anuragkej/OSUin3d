"""Traditions at Scott: public servery and dining wings, in local metres."""

from math import cos, pi, sin
from random import Random


CHERRY = "#985848"
CHARCOAL = "#383838"
CREAM = "#f6e8ca"
CRUST = "#c67c36"
CHEDDAR = "#ffb62b"
TOMATO = "#d94229"
LETTUCE = "#86ad3e"
COCOA = "#562e23"


def pendant(s, x, y, bottom, shade="red", r=.29):
    s.beam("black", (x, y, 5.18), (x, y, bottom + .24), .014)
    s.cyl("chrome", x, y, bottom + .25, .065, .12)
    s.cyl(shade, x, y, bottom + .12, r, .22)
    s.cyl("light", x, y, bottom + .01, r * .91, .035)


def checkpoint(s):
    for side in (-1, 1):
        x = side * 2.95
        s.box("walnut", x, 3.8, .5, 1.33, 1.63, .98, solid=True)
        s.box("stone", x, 3.8, 1.02, 1.45, 1.75, .075)
        s.box("red", x, 2.976, .64, 1.25, .025, .44)
        s.text("BuckID", "white", x, 2.955, .65, .21)
        s.box("chrome", x, 3.38, 1.19, .095, .09, .27)
        s.box("black", x, 3.38, 1.37, .43, .095, .29)
        s.box("green", x, 3.327, 1.37, .385, .015, .25)
        s.text("SCAN", "light", x, 3.314, 1.38, .083)
        for i in range(5):
            s.box("green", x + side * .39, 4.06, 1.095 + .065*i, .34, .23, .059)
        pendant(s, x, 3.84, 2.52, "walnut")
        # Open gate leaves parallel to the path, clear of the approach.
        s.box("steel", x - side*.78, 4.53, .54, .15, .25, 1.07, solid=True)
        s.box("glass", x - side*.78, 4, .64, .033, .96, .73)
        s.box("red", x - side*.78, 4, .94, .041, .97, .047)
    for x in (5.12, 6.12):
        s.box("black", x, 4.34, .062, .63, .56, .112, solid=True)
        s.box("steel", x, 4.34, .62, .19, .15, 1.1)
        s.box("black", x, 4.32, 1.39, .52, .14, .77)
        s.box("white", x, 4.244, 1.39, .46, .018, .70)
        s.text("OMELETS", "red", x, 4.228, 1.63, .077)
        for j in range(3):
            s.box(("red", "green", "slate")[j], x, 4.228, 1.47 - j*.137, .36, .013, .10)


def stairs(s):
    # A closed flight and lift express the second level without a walkable
    # route into the host's ceiling. The entire stepped plinth is one solid.
    x = -6.85
    s.box("walnut", x, 10.25, .065, 2.53, 7.84, .12, solid=True)
    for i in range(28):
        y = 6.47 + .28*i
        h = .159*(i+1)
        s.box(CHARCOAL, x, y, .065+h/2, 2.39, .278, h-.12)
        s.box("oak", x, y-.01, h, 2.46, .28, .04)
        s.box("chrome", x, y-.15, h, 2.44, .022, .025)
    for dx in (-1.24, 1.24):
        for i in range(0, 27, 3):
            y, z = 6.47 + i*.28, .159*(i+1)
            s.beam("chrome", (x+dx, y, z-.1), (x+dx, y, z+.97), .031)
        for z, r in ((1.12, .052), (.69, .02), (.39, .02)):
            s.beam("walnut" if z > 1 else "steel", (x+dx, 6.47, z),
                   (x+dx, 13.55, z+4.02), r)
    s.box(CHARCOAL, x, 14.4, 2.59, 2.6, .5, 5.16, solid=True)
    s.box("walnut", -9.93, 7.83, 2.59, 3.31, 3, 5.16, solid=True)
    s.box("black", -9.93, 6.32, 1.20, 1.94, .08, 2.36)
    for dx in (-.436, .436):
        s.box("steel", -9.93+dx, 6.27, 1.16, .86, .055, 2.26)
    s.box("chrome", -8.69, 6.31, 1.17, .15, .065, .35)
    s.cyl("light", -8.69, 6.27, 1.21, .04, .025, axis="y")
    s.text("1", "white", -9.93, 6.30, 2.69, .32)
    s.text("LEVEL 2   /   LATIN + WOK", "white", -9.93, 6.30, 3.22, .18)


def dishes(s, x, y, z):
    for i in range(6):
        s.cyl("white", x, y, z+.009+.019*i, .15, .018)
    s.cyl("tile", x, y, z+.111, .116, .013)


def tray_cart(s, x):
    for dx in (-.332, .332):
        for y in (9.28, 9.82):
            s.cyl("rubber", x+dx, y, .083, .08, .054, axis="x")
            s.box("chrome", x+dx, y, .55, .041, .041, .9)
    s.box("steel", x, 9.55, .448, .784, .66, .62, solid=True)
    s.box("walnut", x, 9.214, .455, .716, .025, .526)
    s.box("chrome", x, 9.55, .778, .806, .7, .052)
    for j in range(11):
        s.box("red", x, 9.411, .818+.021*j, .546, .35, .017)
    for dx in (-.21, 0, .21):
        u = x+dx
        s.cyl("chrome", u, 9.738, .881, .08, .16)
        s.cyl("black", u, 9.738, .961, .067, .006)
        for j in range(5):
            a = 2*pi*j/5
            s.beam("chrome", (u, 9.738, .917),
                   (u+.081*cos(a), 9.738+.081*sin(a), 1.107+.019*cos(j)), .012)


def greens(s):
    # Five tangent segments with independently cut stone tops. The front
    # edge of the crown and the serving rail both stay beyond the entry run.
    colors = (LETTUCE, TOMATO, CHEDDAR, "green", CREAM, "#7b4874",
              "#e57e2e", LETTUCE, "#abce73", TOMATO)
    labels = ("ROMAINE", "TOMATO", "CORN", "KALE", "RICE", "CABBAGE",
              "CARROT", "PEAS", "CUCUMBER", "PEPPER")
    rng = Random(78)
    for i in range(-2, 3):
        a = i*.24

        def point(u, v):
            return (6-v)*sin(a)+u*cos(a), 16.42-(6-v)*cos(a)+u*sin(a)

        def panel(mat, u, v, z, w, d, h, solid=False):
            s.box(mat, *point(u, v), z, w, d, h, a=a, solid=solid)

        # Adjacent facets have subtly staggered levels to avoid z-fighting
        # at the mitres where their inside edges meet.
        dz = (i % 2)*.003
        panel("black", 0, 0, .08+dz, 1.52, 1.03, .146)
        panel(CHERRY, 0, 0, .53+dz, 1.56, 1.12, .768, True)
        panel("stone", 0, 0, .94+dz, 1.61, 1.31, .085)
        panel("light", 0, -.572, .835, 1.56, .024, .026)
        for j in range(-4, 5):
            panel("walnut", .173*j, -.575, .475, .047, .038, .637)
        panel("chrome", 0, -.76, .86, 1.62, .053, .053)
        for u in (-.57, .57):
            panel("steel", u, -.65, .86, .031, .22, .036)
            panel("chrome", u, .34, 1.33, .04, .04, .72)
            panel("steel", u, .05, 1.665, .032, .61, .034)
        panel("glass", 0, -.24, 1.535, 1.49, .016, .26)
        panel("glass", 0, .05, 1.69+dz, 1.48, .64, .017)
        panel("light", 0, .18, 1.642, 1.15, .043, .023)
        for j, u in enumerate((-.285, .285)):
            index = 2*(i+2)+j
            color = colors[index]
            panel("steel", u, 0, 1.014, .518, .61, .066)
            panel(color, u, 0, 1.048, .468, .56, .021)
            panel("slate", u, -.525, 1.045, .27, .031, .134)
            s.text(labels[index], "white", *point(u, -.545), 1.046, .045, a=a)
            for k in range(42):
                px, py = point(u + .067*(k%7-3) + rng.uniform(-.012,.012),
                               .085*(k//7-2.5) + rng.uniform(-.018,.018))
                r=rng.uniform(.023,.045)
                leafy=index in (0,3,5,9)
                s.oval(color if k%7 else colors[(index+1)%10],px,py,1.068+rng.random()*.032,
                       r*1.52 if leafy else r, r*.84, .013 if leafy else r*.78, rng.random()*pi)
            s.beam("chrome", (*point(u, -.10), 1.08), (*point(u+.08, -.43), 1.19), .013)
        if abs(i) == 2:
            dishes(s, *point(0, -.47), .986)

    # Suspended timber drum, with a continuous luminous reveal inside
    # the battens. The wayfinding blade reads across the whole entry.
    for z, r, h, mat in ((3.03, 2.49, .12, "walnut"), (3.13, 2.45, .09, "light"),
                         (3.66, 2.4, .99, CHERRY), (4.18, 2.49, .09, "walnut")):
        s.cyl(mat, 0, 12.12, z, r, h)
    for i in range(48):
        a = i*pi/24
        x, y = 2.415*sin(a), 12.12-2.415*cos(a)
        s.box("oak", x, y, 3.66, .085, .105, .98, a=a)
        if i % 8 == 0:
            s.beam("steel", (x, y, 4.2), (x, y, 5.17), .027)
    s.box("red", 0, 9.64, 3.65, 4.47, .24, .86)
    s.text("GREENS & GRAINS", "light", 0, 9.50, 3.65, .39)
    for x in (-1.65, 0, 1.65):
        s.beam("chrome", (x, 10.71, 2.98), (x, 10.71, 2.63), .022)
        s.cyl("light", x, 10.71, 2.61, .27, .065)
    for x in (-4.03, 4.03):
        tray_cart(s, x)


def counter(s, x, y, w, finish):
    s.box("black", x, y, .088, w-.14, 1.04, .16)
    s.box(finish, x, y, .53, w, 1.22, .75, solid=True)
    s.box("stone", x, y, .94, w+.12, 1.34, .08)
    s.box("chrome", x, y-.618, .2, w-.02, .026, .036)
    for k in range(1, 7):
        s.box("walnut", x + w*(k/7-.5), y-.614, .546, .025, .018, .64)
    s.box("steel", x, y-.751, .846, w-.12, .046, .046)
    for dx in (-.43*w, 0, .43*w):
        s.box("steel", x+dx, y-.68, .846, .042, .15, .034)


def desserts(s):
    counter(s, 0, 16.8, 6.7, CHERRY)
    for x in (-2.77, -2, 2, 2.77):
        s.box("steel", x, 16.97, 1.6, .71, .84, 1.24)
        s.box("black", x, 16.54, 1.64, .64, .06, .93)
        s.box("red", x, 16.485, 1.99, .56, .06, .16)
        s.text("SOFT SERVE", "white", x, 16.444, 1.99, .063)
        s.box("chrome", x, 16.38, 1.19, .59, .31, .05)
        for j in (-1, 0, 1):
            u = x+j*.17
            s.cyl("chrome", u, 16.39, 1.56, .038, .15)
            s.box("white", u, 16.44, 1.66, .083, .21, .11)
            s.beam("black", (u, 16.38, 1.67), (u, 16.27, 1.835), .028)
    # Tiered pastry case, visible from both aisles.
    for x in (-1.39, 1.39):
        s.box("glass", x, 16.79, 1.32, .019, .94, .68)
        for dy in (-.46, .46):
            s.cyl("chrome", x, 16.79+dy, 1.32, .021, .68)
    s.box("glass", 0, 16.33, 1.32, 2.76, .019, .68)
    s.box("glass", 0, 16.79, 1.66, 2.84, .99, .02)
    for row in range(2):
        z = 1.01 + .31*row
        s.box("white", 0, 16.79, z, 2.76, .85, .045)
        for k in range(13):
            x = .196*(k-6)
            s.cyl(COCOA if k%2 else CRUST, x, 16.60, z+.069, .065, .08)
            s.cyl(CREAM if row else "#f9a9aa", x, 16.60, z+.128, .073, .049)
            s.cyl(TOMATO if k%2 else COCOA, x, 16.60, z+.162, .027, .025)
            s.cyl(CRUST, x, 16.93, z+.046, .088, .03)
    for x in (-2.7, -1.42, 1.42, 2.7):
        pendant(s, x, 16.49, 2.72, "red", .35)
    s.box("walnut", 0, 16.58, 3.43, 3.58, .22, .67)
    for dx in (-1.18, 1.18):
        s.beam("steel", (dx, 16.58, 3.7), (dx, 16.58, 5.18), .019)
    for side in (-1, 1):
        s.text("DESSERTS", "light", 0, 16.58+side*.125, 3.43, .36, a=pi if side > 0 else 0)


def burger(s, x, y, z):
    for mat, r, h in ((CRUST, .085, .036), (LETTUCE, .094, .012),
                      (COCOA, .086, .031), (CHEDDAR, .091, .012),
                      (TOMATO, .082, .014), (CRUST, .084, .047)):
        s.cyl(mat, x, y, z+h/2, r, h)
        z += h-.001


def specialty(s, x, y, food):
    if food == "carvery":
        s.box("oak", x, y, 1.09, .558, .58, .063)
        s.cyl(COCOA, x-.067, y+.052, 1.247, .131, .341, axis="x")
        s.cyl("#ce8267", x+.105, y+.052, 1.247, .112, .01, axis="x")
        for j in range(5):
            s.cyl("#ce8267", x+.169, y-.15+.044*j, 1.132+.01*j, .092, .015)
        s.box("chrome", x-.109, y-.19, 1.132, .214, .057, .009)
        s.box("black", x+.05, y-.19, 1.136, .117, .031, .022)
    elif food == "waffles":
        for dy in (-.128, .128):
            for j in range(4):
                s.cyl(CRUST, x, y+dy, 1.08+j*.031, .123, .03)
            for j in range(-2, 3):
                s.box("gold", x+.032*j, y+dy, 1.19, .009, .207, .015)
                s.box("gold", x, y+dy+.032*j, 1.191, .206, .009, .015)
    elif food == "yogurt":
        for j in range(9):
            u, v = x+.178*(j%3-1), y+.178*(j//3-1)
            s.cyl("white", u, v, 1.12, .071, .113)
            s.cyl("#f9a9aa", u, v, 1.176, .062, .014)
            s.cyl(TOMATO, u+.023, v, 1.193, .018, .024)
    elif food == "fries":
        s.box(CRUST, x, y, 1.082, .56, .56, .039)
        for j in range(24):
            s.box("gold" if j%3 else CHEDDAR, x+.173*cos(j), y+.19*sin(j*4),
                  1.111+.017*(j%4), .204, .036, .044, a=j*.96)


def kitchen(s, x, y, name, finish, foods):
    counter(s, x, y, 6.24, finish)
    for dx in (-2.2, 0, 2.2):
        s.cyl("chrome", x+dx, y+.35, 1.315, .027, .68)
        s.box("chrome", x+dx, y+.055, 1.63, .044, .63, .044)
    s.box("glass", x, y-.26, 1.524, 4.47, .02, .262)
    s.box("glass", x, y+.06, 1.667, 4.48, .68, .033)
    s.box("light", x, y-.11, 1.64, 4.22, .055, .028)
    dishes(s, x-2.69, y-.23, .98)
    dishes(s, x+2.69, y-.23, .98)
    for i, food in enumerate(foods):
        u = x + (i-2.5)*.704
        s.box("steel", u, y, 1.016, .645, .648, .082)
        s.box("black", u, y, 1.054, .592, .591, .019)
        if food == "burger":
            for dx in (-.133, .133):
                for dy in (-.13, .13):
                    burger(s, u+dx, y+dy, 1.064)
        elif food == "toast":
            for j in range(3):
                for layer, mat in enumerate((CRUST, CHEDDAR, CRUST)):
                    s.box(mat, u+.15*(j-1), y-.06, 1.08+.03*layer, .145, .167, .029, a=-.17)
        elif food == "soup":
            s.cyl("chrome", u, y, 1.144, .24, .164)
            s.cyl(TOMATO if i == 0 else CREAM, u, y, 1.222, .218, .018)
            s.beam("chrome", (u+.04, y, 1.20), (u+.14, y-.32, 1.39), .015)
        elif food in ("fries", "carvery", "yogurt", "waffles"):
            specialty(s, u, y, food)
        else:
            s.box(food, u, y, 1.074, .56, .56, .033)
            for j in range(5):
                s.box(food, u+.213*sin(4*j), y+.161*cos(4*j), 1.1, .143, .087,
                      .045+.019*sin(j+i), a=.4*j)
        s.box("slate", u, y-.47, 1.043, .211, .032, .128)
        if food.startswith("#") or food == "green":
            s.box("white", u, y-.49, 1.057, .153, .012, .017)
        else:
            s.text(food.upper(), "white", u, y-.492, 1.048, .035)

    # Open pass: suspended hood and menu, with ovens and a lit worktop
    # behind the line instead of a backdrop wall.
    v = y+2.49
    s.box("steel", x, v, .472, 5.95, 1.08, .93, solid=True)
    s.box("chrome", x, v, .961, 6.02, 1.14, .065)
    s.box("steel", x, v, 3.934, 3.36, .99, 2.5)
    s.box("steel", x, v, 2.69, 6.09, 1.44, .36)
    s.box("light", x, v-.31, 2.49, 5.76, .12, .05)
    s.box(CHARCOAL, x, y+.3, 3.07, 5.71, .17, .78)
    s.box(finish, x, y+.20, 2.737, 5.72, .06, .099)
    s.text(name, "light", x, y+.197, 3.1, .314)
    for dx in (-2.34, 2.34):
        s.beam("black", (x+dx, y+.3, 3.43), (x+dx, y+.3, 5.18), .018)
        s.box("steel", x+dx, v, 1.592, 1.04, .95, 1.21)
        s.box("black", x+dx, v-.482, 1.597, .82, .032, .94)
        s.box("chrome", x+dx+.377, v-.525, 1.59, .055, .089, .82)
        for k in range(3):
            s.box("steel", x+dx-.04, v-.503, 1.32+k*.25, .638, .02, .02)
    s.box("black", x, v, 1.07, 3.18, .93, .16)
    for j in range(6):
        u = x+.505*(j-2.5)
        s.cyl("chrome", u, v-.48, 1.072, .042, .061, axis="y")
        if name == "LOCAL GRILL":
            s.box("steel", u, v, 1.17, .024, .87, .047)
        elif name == "ENDLESS BREAKFAST":
            s.cyl("steel", u, v, 1.208, .198, .12)
            s.cyl(CHEDDAR, u, v, 1.271, .16, .02)
            s.beam("black", (u, v-.15, 1.24), (u+.10, v-.47, 1.31), .023)
        elif j % 2 == 0:
            s.cyl("chrome", u, v, 1.35, .262, .406)
            s.cyl("black", u, v, 1.577, .06, .063)


def service(s):
    kitchen(s, 9.25, 10.34, "ENDLESS BREAKFAST", CHERRY,
            (CHEDDAR, "waffles", COCOA, "toast", CHEDDAR, CREAM))
    kitchen(s, -9.25, 18, "BUFFET", CHERRY,
            (CREAM, LETTUCE, "carvery", CRUST, CHEDDAR, TOMATO))
    kitchen(s, 9.25, 18, "FRUIT + SALADS", "green",
            (TOMATO, CHEDDAR, LETTUCE, "green", "yogurt", "#7b4874"))
    kitchen(s, -9.25, 24.3, "SOUP + GRILLED CHEESE", "red",
            ("soup", "soup", "toast", "toast", "soup", "toast"))
    kitchen(s, 9.25, 24.3, "SOLUTIONS", "green",
            (LETTUCE, COCOA, "green", CHEDDAR, TOMATO, CREAM))
    kitchen(s, 0, 27.96, "LOCAL GRILL", "red",
            ("fries", "burger", CHEDDAR, COCOA, "burger", LETTUCE))

    s.box("walnut", -9.25, 30.94, 1.65, 6.21, 1.12, 3.28, solid=True)
    s.box("black", -9.25, 30.36, 1.48, 5.62, .09, 1.13)
    s.text("DISH RETURN", "light", -9.25, 30.35, 2.58, .34)
    s.box("steel", -9.25, 30.07, .925, 5.78, .74, .13, solid=True)
    for k in range(26):
        s.cyl("chrome", -11.9+k*.212, 30.01, 1, .05, .58, axis="y")
    counter(s, 9.25, 30.71, 6.32, "walnut")
    s.box("walnut", 9.25, 31.67, 2.77, 6.25, .34, .78)
    s.text("BEVERAGES", "light", 9.25, 31.48, 2.79, .363)
    for x in (7.37, 9.25, 11.13):
        s.box("steel", x, 30.87, 1.595, 1.45, .74, 1.24)
        s.box("black", x, 30.45, 1.654, 1.32, .14, .98)
        s.box("chrome", x, 30.31, 1.153, 1.36, .37, .065)
        for j, mat in enumerate(("red", "green", "gold", "denim", "white")):
            u = x+(j-2)*.24
            s.box(mat, u, 30.35, 1.93, .207, .099, .282)
            s.cyl("chrome", u, 30.316, 1.707, .046, .206)


def tray(s, x, y, z):
    s.box("red", x, y, z+.015, .51, .344, .029)
    s.box("walnut", x, y, z+.029, .477, .315, .008)
    s.cyl("white", x-.074, y, z+.043, .143, .023)
    burger(s, x-.074, y, z+.055)
    s.cyl("denim", x+.16, y+.06, z+.117, .055, .17)
    s.cyl("white", x+.16, y+.06, z+.205, .059, .015)
    s.beam("white", (x+.16, y+.06, z+.208), (x+.185, y+.06, z+.307), .006)


def table(s, x, y, w):
    s.box("oak", x, y, .746, w, .916, .066, solid=True)
    for u in ([x] if w < 1.5 else [x-w*.31, x+w*.31]):
        s.cyl("black", u, y, .04, .298, .067)
        s.cyl("steel", u, y, .39, .066, .675)


def seating(s):
    for side in (-1, 1):
        # Side banquettes, square two-tops and long tables near glazing.
        x = side*21.43
        s.box("walnut", side*23.77, 16, .663, .138, 30.88, 1.31, solid=True)
        s.box("oak", side*23.705, 16, 1.345, .202, 30.92, .08)
        for i in range(8):
            y = 3 + 3.64*i
            s.box(CHARCOAL, side*23.77, y, 2.65, .143, 3.45, 2.36)
            for j in range(-4, 5):
                s.box(CHERRY if j%3 else "walnut", side*23.675, y+j*.378, 2.64,
                      .092, .357, 2.3-.31*cos(i+j))
            s.box("light", side*23.61, y, 2.64, .068, .091, 1.53)
            table(s, x, y, 2.69)
            for d in (-1, 1):
                s.box("walnut", x, y+d*.825, .214, 2.76, .568, .412, solid=True)
                s.box("slate", x, y+d*.825, .445, 2.81, .599, .106)
                s.box("red" if i%3 == 0 else CHERRY, x, y+d*1.07, .792, 2.8, .157, .716)
                s.box("oak", x, y+d*1.07, 1.161, 2.85, .175, .04)
            pendant(s, x, y, 2.23, "walnut", .38)
            if i%3 == 0:
                tray(s, x+side*.59, y, .78)
        for i in range(8):
            y = 2.74 + 3.72*i
            x = side*16.17
            table(s, x, y, .93)
            for d in (-1, 1):
                s.box("oak", x, y+d*.707, .464, .475, .454, .053, solid=True)
                s.box("red" if i%2 else "walnut", x, y+d*.913, .708, .46, .055, .463)
                for dx in (-.19, .19):
                    s.beam("steel", (x+dx, y+d*.475, .024), (x+dx, y+d*.901, .662), .023)
                    s.beam("steel", (x+dx, y+d*.936, .024), (x+dx, y+d*.542, .452), .023)
            if i%3 == 1:
                tray(s, x, y, .78)
            else:
                s.box("chrome", x+side*.33, y, .879, .153, .172, .205)
                s.box("black", x+side*.33, y, .985, .097, .028, .012)
                s.box("white", x+side*.33, y, 1.027, .089, .01, .082)
        for y in (6.4, 15.6, 24.8):
            x = side*13.84
            s.box("concrete", x, y, 2.596, .6, .6, 5.18, solid=True)
            s.box("steel", x, y, .159, .642, .642, .303)
            s.box("walnut", x, y, 4.62, .69, .69, .51)
        for j in range(8):
            x = side*(14.3+j*1.19)
            s.box("oak", x, 16, 4.882, .127, 30.82, .479)
            if j%2 == 0:
                s.box("light", x, 16, 4.64, .091, 29.9, .027)
    for x, y in ((-10.18, 3.03), (10.18, 3.03), (0, 22.51)):
        table(s, x, y, 4.76)
        for dx in (-1.56, 0, 1.56):
            pendant(s, x+dx, y, 2.38)
        for d in (-1, 1):
            for i in range(6):
                u = x + .77*(i-2.5)
                v = y+d*.742
                s.cyl("walnut", u, v, .468, .209, .08, solid=True)
                s.cyl("steel", u, v, .237, .045, .412)
                s.cyl("black", u, v, .033, .191, .053)
        tray(s, x-.79, y+.16, .78)


def build(s):
    checkpoint(s)
    stairs(s)
    greens(s)
    desserts(s)
    service(s)
    seating(s)
