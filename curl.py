"""Curl Market, public ground floor. Local metres; see SPEC.md and curl.md."""

from math import cos, pi, sin


CHARCOAL = "#31363a"
GRAY = "#797d80"
CREAM = "#fff0cc"
AMBER = "#f4a632"
PAPRIKA = "#ce4933"
TEAL = "#13777a"
LEAF = "#80ab4a"
KRAFT = "#bf8b55"


def _mural(s):
    """Original layered relief: a clock at sunset over the tree canopy."""
    b = s.box
    b("#68babc", 0, 11.47, 3.31, 6, .024, 1.58)
    s.cyl("#ffcf52", -1.46, 11.445, 3.49, .503, .02, axis="y")
    for x, z, w in ((-2.46, 3.78, .76), (-2.2, 3.71, .52), (.32, 3.89, .94),
                    (2.31, 3.64, .9), (1.99, 3.57, .57)):
        b(CREAM, x, 11.423, z, w, .016, .04)

    for i, h in enumerate((.32, .54, .43, .34, .63, .52, .72, .43, .56, .45, .31, .61)):
        x = (i - 5.5) * .495
        b((PAPRIKA, "#a33040", "#f1863d")[i % 3], x, 11.4, 2.575 + h / 2, .49, .022, h)
        for dx in (-.14, 0, .14):
            b(CREAM, x + dx, 11.38, 2.575 + h - .103, .064, .016, .103)
    b("#812c39", .94, 11.356, 3.31, .309, .022, 1.27)
    b(CREAM, .94, 11.335, 3.37, .16, .018, .56)
    b(PAPRIKA, .94, 11.315, 3.76, .39, .016, .438)
    b(CHARCOAL, .94, 11.298, 4.005, .463, .014, .055)
    s.cyl(CREAM, .94, 11.29, 3.78, .162, .022, axis="y")
    for x, z in ((.87, 3.83), (1.025, 3.86)):
        s.beam(CHARCOAL, (.94, 11.267, 3.78), (x, 11.267, z), .012)
    for i, x in enumerate((-2.68, -2.22, -1.74, -1.19, -.69, -.14, .35, 1.43, 1.94, 2.57)):
        z = 2.9 + .075 * (i % 4)
        y = 11.326 - .033 * (i % 2)
        s.cyl((TEAL, LEAF, "#26645c")[i % 3], x, y, z, .231 + .026 * (i % 3), .02, axis="y")
        s.beam(CHARCOAL, (x, 11.269, 2.69), (x, 11.269, z + .06), .016)
        s.beam(CHARCOAL, (x, 11.269, z - .07), (x + .109, 11.269, z + .036), .014)
    b("#144b50", 0, 11.24, 2.637, 5.99, .018, .226)
    for x, z in ((-.68, 3.62), (-.39, 3.76), (1.53, 3.81)):
        for side in (-1, 1):
            s.beam(CHARCOAL, (x, 11.37, z), (x + side * .09, 11.37, z + .057), .014)


def _coolers(s):
    b = s.box
    b(GRAY, 0, 11.74, 2.299, 6.65, .48, 4.598, solid=True)
    _mural(s)
    b(CHARCOAL, 0, 11.1, .127, 6.3, .798, .254, solid=True)
    b("black", 0, 11.452, 1.19, 6.28, .08, 1.87)
    b("steel", 0, 11.063, 2.229, 6.32, .85, .247)
    b("black", 0, 10.626, 2.227, 6.27, .02, .218)
    s.text("C U R L    M A R K E T", "light", 0, 10.607, 2.23, .162)
    for side in (-1, 1):
        b("steel", side * 3.11, 11.095, 1.18, .069, .788, 1.849)
        for z in (2.17, 2.22, 2.27):
            b(GRAY, side * 2.37, 10.61, z, 1.18, .01, .015)

    for i in range(7):
        x = (i - 3) * 1.021
        b("light", x, 10.81, 1.175, .024, .036, 1.828)
        b(CHARCOAL, x, 10.703, 1.18, .047, .071, 1.84)
    for i in range(6):
        x = (i - 2.5) * 1.021
        b("glass", x, 10.711, 1.18, .968, .015, 1.838)
        hx = x + (.424 if i % 2 == 0 else -.424)
        b("chrome", hx, 10.609, 1.17, .032, .035, .671)
        for z in (.862, 1.48):
            b("chrome", hx, 10.658, z, .027, .084, .03)
    for row in range(5):
        z = .297 + .354 * row
        b("steel", 0, 11.113, z, 6.13, .588, .039)
        b("white", 0, 10.813, z, 6.118, .01, .024)
        for bay in range(6):
            x = (bay - 2.5) * 1.021
            b("gold", x, 10.803, z, .18, .008, .042)
            drink, label = (("#48231b", "red"), ("#98cad3", "denim"), (AMBER, "green"),
                            ("#55263c", PAPRIKA), (TEAL, CREAM), ("#9dc35a", "white"))[(bay + row // 2) % 6]
            for n in range(5):
                if (bay * 7 + row * 3 + n) % 19 == 3:
                    continue
                xx = x + (n - 2) * .17
                if row == 0:
                    b(drink, xx, 10.942, z + .132, .147, .19, .223)
                    b(label, xx, 10.843, z + .145, .132, .007, .101)
                else:
                    s.cyl(drink, xx, 10.932, z + .133, .064, .224)
                    s.cyl(label, xx, 10.932, z + .124, .065, .091)
                    s.cyl(label, xx, 10.932, z + .262, .032, .034)

    # The reverse of the central wall is a customer condiment counter.
    b("walnut", 0, 12.31, .464, 6.33, .642, .928, solid=True)
    b("stone", 0, 12.33, .966, 6.421, .699, .076)
    s.text("CURL  MARKET", "white", 0, 12.003, 3.35, .48, a=pi)
    s.text("NAPKINS   /   UTENSILS   /   SAUCES", CREAM, 0, 12.004, 2.46, .18, a=pi)
    for i, label in enumerate(("LANDFILL", "RECYCLE", "COMPOST", "COMPOST", "RECYCLE", "LANDFILL")):
        xx = (i - 2.5) * 1.041
        b("steel", xx, 12.648, .484, .987, .031, .834)
        b("black", xx, 12.669, .652, .732, .014, .273)
        b(("slate", "denim", "green")[min(i, 5 - i)], xx, 12.669, .324, .737, .017, .191)
        s.text(label, "white", xx, 12.689, .324, .114, a=pi)
    for x in (-2.43, -.9, .9, 2.43):
        b("steel", x, 12.32, 1.143, .34, .238, .277)
        b("black", x, 12.444, 1.166, .205, .009, .072)
        b("white", x, 12.465, 1.143, .174, .035, .085)
        for j, color in enumerate(("red", AMBER, TEAL)):
            xx = x - .47 + j * .108
            s.cyl(color, xx, 12.38, 1.115, .046, .22)
            s.cyl("white", xx, 12.38, 1.25, .019, .05)
        for j in (-1, 1):
            xx = x + .478 + j * .109
            s.cyl("chrome", xx, 12.343, 1.121, .092, .232)
            for i in range(5):
                s.beam("white", (xx, 12.343, 1.207),
                       (xx + .035 * (i - 2), 12.3 + .078 * (i % 2), 1.364 + .012 * (i % 3)), .012)


def _pickup(s, x, section, orders):
    b = s.box
    y = 6.12
    b(CHARCOAL, x, y, .355, 3.63, .878, .71, solid=True)
    b("oak", x, y - .45, .401, 3.59, .021, .586)
    b("red", x, y - .463, .4, .488, .017, .531)
    s.text(section, "white", x, y - .48, .406, .372)
    b("slate", x, y + .407, 1.27, 3.59, .048, 1.101)
    for dx in (-1.785, -.595, .595, 1.785):
        b("steel", x + dx, y, 1.267, .052, .86, 1.101)
    for z in (.742, 1.283, 1.841):
        b("oak", x, y, z, 3.672, .91, .063)
        b("light", x, y - .46, z - .016, 3.564, .022, .012)
    for j, order in enumerate(orders):
        xx = x + ((j % 9) // 3 - 1) * 1.19 + (j % 3 - 1) * .331
        yy = y - .192 + .041 * (j % 4)
        z = (.774, 1.315)[j // 9]
        if not order:
            continue
        h = .295 + .033 * (j % 3)
        b(KRAFT, xx, yy, z + h / 2, .253, .179, h)
        b("#91653e", xx, yy, z + h + .016, .255, .099, .032)
        b("white", xx, yy - .093, z + h - .061, .105, .006, .154)
        s.text(str(order), CHARCOAL, xx, yy - .1, z + h - .047, .044)
    for dx in (-1.47, 1.47):
        s.cyl("steel", x + dx, y, 3.231, .021, 2.728)
    b(CHARCOAL, x, y, 2.66, 3.671, .167, .586)
    b("red", x - 1.51, y - .096, 2.66, .609, .022, .55)
    s.text(section, "white", x - 1.51, y - .116, 2.66, .392)
    s.text("ORDER PICKUP", "light", x + .3, y - .096, 2.66, .285)
    s.text("PICKUP   /   " + section, "white", x, y + .097, 2.66, .288, a=pi)


def _counter(s, x, y, width, color):
    b = s.box
    b(CHARCOAL, x, y, .476, width, 1.12, .952, solid=True)
    b("stone", x, y, .992, width + .115, 1.233, .08)
    b(color, x, y - .57, .503, width - .06, .019, .757)
    count = round(width / .29)
    for j in range(count):
        xx = x + (j - (count - 1) / 2) * (width - .17) / count
        b("oak", xx, y - .594, .502, .046, .029, .754)
    b("light", x, y - .588, .914, width - .05, .026, .037)
    for dx in (-width * .363, 0, width * .363):
        s.cyl("chrome", x + dx, y - .318, 1.331, .019, .595)
    b("glass", x, y - .353, 1.412, width * .729, .014, .363)
    b("glass", x, y - .125, 1.635, width * .745, .531, .012)
    b("steel", x, y - .39, 1.616, width * .751, .031, .049)
    b("light", x, y - .342, 1.616, width * .738, .034, .022)


def _hot_line(s):
    b = s.box
    stations = (
        ("BURRITOS", "RICE   /   BEANS   /   SALSA", PAPRIKA, (CREAM, "#693d30", LEAF, PAPRIKA)),
        ("TOASTED SUBS", "TURKEY   /   VEGGIE   /   ITALIAN", "#97643d", (LEAF, "red", CREAM, KRAFT)),
        ("PASTA", "PENNE   /   MARINARA   /   PESTO", TEAL, ("gold", PAPRIKA, "green", CREAM)),
        ("CHOOLAAH", "INDIAN BBQ   /   BOWLS   /   NAAN", "#ad4820", (AMBER, CREAM, LEAF, PAPRIKA)),
    )
    b("tile", 0, 20.44, 2.268, 30.51, .207, 4.536, solid=True)
    b("steel", 0, 19.82, .478, 29.79, .98, .956, solid=True)
    b("chrome", 0, 19.81, .992, 29.81, 1.028, .068)
    b(CHARCOAL, 0, 17.19, 3.407, 30.42, 1.74, .697)
    for side in (-1, 1):
        b(GRAY, side * 15.12, 18.526, 2.264, .41, 3.618, 4.528, solid=True)
    for i, (name, menu, color, fillings) in enumerate(stations):
        x = (i - 1.5) * 7.45
        _counter(s, x, 17.11, 7.305, color)
        b(color, x, 16.294, 3.412, 7.389, .042, .645)
        s.text(name, "light", x, 16.258, 3.429, .415)
        for dx in (-2.87, 2.87):
            b("steel", x + dx, 17.24, 4.127, .079, .079, .743)
            b("light", x + dx, 16.258, 3.418, .46, .024, .035)
        b("black", x, 17.464, 2.664, 4.59, .105, .71)
        for dx in (-1.79, 1.79):
            b("steel", x + dx, 17.464, 3.04, .05, .05, .052)
        s.text(menu, CREAM, x, 17.397, 2.67, .197)
        b("steel", x, 19.707, 3.812, 4.376, 1.012, 1.38)
        b("chrome", x, 19.471, 2.918, 5.914, 1.57, .434)
        b("light", x, 18.854, 2.689, 5.363, .059, .02)
        for j in range(9):
            xx = x + (j - 4) * .52
            b("steel", xx, 17.069, 1.071, .485, .447, .076)
            food = fillings[j % 4]
            b(food, xx, 17.064, 1.112, .426, .39, .022)
            for k in range(3):
                s.cyl(food, xx + (k - 1) * .122, 17.018 + .091 * (k % 2), 1.132, .053, .039)
            s.beam("chrome", (xx + .065, 17.147, 1.125), (xx + .156, 17.318, 1.281), .011)
        for j in range(5):
            xx = x + (j - 2) * 1.31
            b("chrome", xx, 19.311, .511, 1.27, .031, .819)
            b(CHARCOAL, xx, 19.283, .808, .446, .021, .047)
        # Equipment visible across the serving line, under the extraction hood.
        b("steel", x - 1.855, 19.837, 1.643, 1.312, .861, 1.232)
        for z in (1.337, 1.951):
            b(CHARCOAL, x - 1.94, 19.399, z, .956, .039, .436)
            b("chrome", x - 1.94, 19.335, z + .14, .853, .103, .035)
            s.cyl("black", x - 1.334, 19.386, z, .064, .063, axis="y")
        for xx in (x - .61, x + .138, x + .886):
            s.cyl(CHARCOAL, xx, 19.806, 1.07, .33, .087)
            s.cyl("steel", xx, 19.806, 1.314, .303, .401)
            s.cyl("chrome", xx, 19.806, 1.534, .317, .038)
            s.cyl("black", xx, 19.806, 1.58, .058, .054)
        for j in range(5):
            s.cyl("white", x + 2.997, 17.16, 1.122 + .039 * j, .142 + .003 * j, .173)
        b("black", x - 3.032, 17.021, 1.177, .082, .146, .289)
        b(CHARCOAL, x - 3.032, 16.936, 1.378, .539, .069, .373)
        b("denim", x - 3.032, 16.894, 1.378, .502, .012, .332)
        s.text("ORDER HERE", "white", x - 3.032, 16.88, 1.384, .059)


def _cold_bar(s, x, sushi):
    b = s.box
    y = 11.81
    color = TEAL if sushi else "#974559"
    name = "SUSHI" if sushi else "PARFAIT BAR"
    _counter(s, x, y, 5.61, color)
    b("walnut", x, y + .57, 1.331, 5.516, .091, .597)
    for dx in (-2.376, 2.376):
        s.cyl("steel", x + dx, y + .57, 3.111, .023, 2.966)
    b(color, x, y + .57, 2.859, 5.609, .241, .596)
    for side in (-1, 1):
        s.text(name, "light", x, y + .57 + side * .134, 2.86, .363, a=pi if side > 0 else 0)
    b("light", x, y + .57, 2.547, 5.41, .162, .024)
    for i in range(7):
        xx = x + (i - 3) * .554
        b(CHARCOAL, xx, y, 1.064, .531, .52, .063)
        topping = (PAPRIKA, LEAF, AMBER, "#a5354a")[i % 4]
        for dx in (-.119, .119):
            for dy in (-.119, .119):
                if sushi:
                    s.cyl("#202d26", xx + dx, y + dy, 1.151, .081, .111)
                    s.cyl("white", xx + dx, y + dy, 1.209, .071, .005)
                    s.cyl(topping, xx + dx, y + dy, 1.214, .035, .006)
                else:
                    s.cyl(CREAM, xx + dx, y + dy, 1.177, .076, .163)
                    s.cyl(topping, xx + dx, y + dy, 1.239, .077, .047)
                    s.cyl("glass", xx + dx, y + dy, 1.275, .083, .024)
    for dx in (-2.405, 2.405):
        b("steel", x + dx, y, 1.182, .287, .241, .299)
        for j in range(6):
            xx = x + dx + (j - 2.5) * .041
            s.beam(KRAFT, (xx, y, 1.311), (xx + .027, y - .04, 1.514 + .022 * (j % 3)), .014)


def _lunch(s, x, y):
    b = s.box
    b("red", x, y, .804, .546, .366, .043)
    b("white", x, y, .829, .507, .324, .006)
    b(KRAFT, x - .072, y, .857, .296, .127, .05)
    b(LEAF, x - .072, y, .89, .301, .139, .021)
    for dx in (-.099, 0, .099):
        s.cyl(PAPRIKA, x - .072 + dx, y, .908, .049, .017)
    s.cyl("gold", x - .072, y, .945, .06, .281, axis="x")
    s.cyl("white", x + .168, y, .927, .056, .19)
    s.cyl("red", x + .168, y, .951, .057, .062)
    s.cyl("white", x + .168, y, 1.03, .062, .016)
    s.beam("red", (x + .168, y, 1.032), (x + .209, y, 1.163), .006)


def _window_bar(s, side):
    b = s.box
    x = side * 16.394
    b("oak", x, 7.899, 1.049, .724, 13.59, .081, solid=True)
    b("walnut", x + side * .31, 7.899, .513, .08, 13.535, 1.024)
    b("light", x - side * .28, 7.899, .996, .04, 13.496, .024)
    for j in range(6):
        y = 1.482 + j * 2.568
        b("steel", x, y, .503, .606, .099, 1.006)
        b(CHARCOAL, x + side * .22, y, 1.109, .121, .236, .04)
        for dy in (-.056, .056):
            s.cyl("chrome", x + side * .22, y + dy, 1.132, .036, .008)
    for j in range(10):
        y = 2.101 + j * 1.279
        xx = x - side * .672
        s.cyl("steel", xx, y, .028, .257, .054)
        s.cyl("chrome", xx, y, .38, .041, .65)
        s.cyl("walnut" if j % 3 else "red", xx, y, .749, .219, .089, solid=True)
        s.cyl("black", xx, y, .302, .185, .024)


def _planter(s, x, y):
    s.cyl("concrete", x, y, .32, .375, .638, solid=True)
    s.cyl("walnut", x, y, .647, .347, .016)
    for i in range(13):
        angle = i * 2.4
        r = .454 - .093 * (i % 4)
        dx, dy = cos(angle) * r, sin(angle) * r
        z = 1.025 + .21 * (i % 4)
        knee = x + dx * .45, y + dy * .45, z - .09
        s.beam("green", (x + dx * .19, y + dy * .19, .64), knee, .022)
        s.beam((LEAF, "green", "#26645c")[i % 3], knee, (x + dx, y + dy, z), .061)


def _kiosk(s, x):
    b = s.box
    y = 2.56
    b("steel", x, y, .097, .882, .677, .192, solid=True)
    b(CHARCOAL, x, y, .632, .477, .291, .91)
    b("red", x, y - .158, .698, .429, .023, .711)
    b(CHARCOAL, x, y, 1.464, .812, .263, .984)
    b(CREAM, x, y - .137, 1.46, .743, .01, .923)
    b("red", x, y - .145, 1.817, .722, .005, .165)
    s.text("CURL MARKET", "white", x, y - .152, 1.819, .076)
    for j, (color, name) in enumerate(((PAPRIKA, "BURRITOS"), (TEAL, "SUSHI"), (AMBER, "PASTA"))):
        z = 1.599 - j * .169
        s.cyl(color, x - .238, y - .148, z, .069, .008, axis="y")
        s.text(name, CHARCOAL, x + .068, y - .151, z, .063)
    b("green", x, y - .146, 1.106, .644, .007, .113)
    s.text("START ORDER", "white", x, y - .154, 1.106, .055)
    b("black", x + .244, y - .219, .932, .172, .177, .159)
    b("denim", x + .244, y - .313, .954, .143, .01, .079)
    s.text("ORDER", "white", x, y + .148, 1.495, .147, a=pi)


def _seating(s):
    b = s.box
    for side in (-1, 1):
        _window_bar(s, side)
        _planter(s, side * 7.031, 1.429)
        _planter(s, side * 14.1, 9.289)
        _kiosk(s, side * 5.026)
        for x in (side * 9.235, side * 13.49):
            for y in (2.795, 6.974):
                b("oak", x, y, .746, 2.396, .932, .072, solid=True)
                for dx in (-.897, .897):
                    b("steel", x + dx, y, .356, .116, .602, .708)
                    b("black", x + dx, y, .042, .338, .711, .084)
                b("steel", x, y, .871, .244, .145, .176)
                b("white", x, y, .978, .194, .074, .037)
                for d in (-1, 1):
                    for j in (-1, 0, 1):
                        xx = x + j * .756
                        yy = y + d * .714
                        wood = "walnut" if j else "red"
                        b(wood, xx, yy, .465, .458, .48, .061, solid=True)
                        b(wood, xx, yy + d * .214, .683, .451, .051, .374)
                        for offset in (-.175, .175):
                            b("steel", xx + offset, yy, .222, .032, .379, .427)
                if (x < 0) == (y < 4):
                    _lunch(s, x + side * .755, y + .232)
                s.cyl(CHARCOAL, x, y, 3.592, .016, 2.008)
                s.cyl(CHARCOAL, x, y, 2.484, .311, .213)
                s.cyl("light", x, y, 2.368, .274, .018)


def _ceiling(s):
    b = s.box
    for side in (-1, 1):
        for offset in (4.28, 11.342):
            x = side * offset
            s.cyl("steel", x, 8.461, 4.136, .266, 15.556, axis="y")
            for i in range(7):
                y = 1.591 + i * 2.309
                s.cyl("chrome", x, y, 4.136, .281, .063, axis="y")
                b(CHARCOAL, x, y + .55, 3.871, .284, .647, .055)
                for dx in (-.075, 0, .075):
                    b("steel", x + dx, y + .55, 3.835, .018, .615, .018)
        for x in (side * 3.649, side * 7.596, side * 15.024):
            for y in (3.201, 8.347, 13.493):
                for dy in (-1.914, 1.914):
                    s.cyl("steel", x, y + dy, 4.14, .012, .916)
                b(CHARCOAL, x, y, 3.635, .189, 4.726, .119)
                b("light", x, y, 3.565, .127, 4.65, .02)
                b(AMBER, x + side * .089, y, 3.57, .017, 4.701, .017)
        for y in (4.74, 9.192, 14.17):
            x = side * 7.097
            b("concrete", x, y, 2.27, .498, .498, 4.54, solid=True)
            b("steel", x, y, .19, .524, .524, .378)
            b("red", x, y, 2.819, .516, .516, .126)
        for dx in (.0, .173):
            s.cyl("red" if dx else "chrome", side * (6.363 + dx), 8.436, 4.216, .057, 15.856, axis="y")
    for y in (4.74, 9.192, 14.17):
        b("steel", 0, y, 4.48, 33.425, .273, .121)


def build(s):
    _coolers(s)
    _pickup(s, -4.557, "A", (128, 130, 0, 136, 0, 139, 141, 0, 143, 0, 145, 147, 0, 151, 152))
    _pickup(s, 4.557, "B", (211, 214, 218, 0, 221, 224, 0, 228, 0, 230, 232, 0, 235, 0, 237))
    _hot_line(s)
    _cold_bar(s, -10.816, sushi=True)
    _cold_bar(s, 10.816, sushi=False)
    _seating(s)
    _ceiling(s)
