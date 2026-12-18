"""North Recreation Center: walkable training floor, two scenic galleries."""

from math import ceil


def _guard(s, x, y, length, z, along_y=False):
    """Glass balustrade, continuous shoe, spigots and wood cap."""
    def member(mat, h, width, depth):
        w, d = (depth, length) if along_y else (length, depth)
        s.box(mat, x, y, z+h, w, d, width)

    member('steel', .07, .14, .11)
    member('glass', .61, .96, .025)
    member('oak', 1.12, .065, .09)
    bays = ceil(length/1.65)
    for i in range(bays+1):
        t = length*(i/bays-.5)
        s.box('chrome', x if along_y else x+t, y+t if along_y else y,
              z+.61, .046, .046, .98)


def _galleries(s):
    # Underside at 5.80 m; second return leaves an unobstructed central void.
    for z, end in ((6.12, 6), (10.2, -3.1)):
        s.box('concrete', 0, 20.5, z-.16, 39.4, 6.4, .32)
        s.box('oak', 0, 17.275, z-.155, 23.6, .05, .295)
        for side in (-1, 1):
            x = side*15.75
            s.box('concrete', x, 9.55, z-.16, 7.9, 15.5, .32)
            s.box('oak', x, 1.77, z-.16, 7.9, .06, .3)
            _guard(s, x, 1.86, 7.75, z)
            stop = (12 if end > 0 else 14.75) if side*end > 0 else 17.3
            mid = (stop+1.8)/2
            s.box('oak', side*11.77, mid, z-.16, .06, stop-1.8, .3)
            _guard(s, side*11.86, mid, stop-1.8, z, True)
            for y in (3.1, 7.9, 12.7, 16.5):
                s.box('steel', x, y, z-.425, 7.85, .18, .21)
                s.box('light', x, y, z-.55, 6.85, .09, .04)
        for x in (-16, -8, 0, 8, 16):
            s.box('light', x, 20.25, z-.355, 6.7, .11, .07)

        side = 1 if end > 0 else -1
        x = (side*11.8+end)/2
        depth = 5.3 if end > 0 else 2.55
        s.box('concrete', x, 17.3-depth/2, z-.16, 11.8-abs(end), depth, .32)
        _guard(s, x, 17.35-depth, 11.8-abs(end), z)
        _guard(s, -side*5.9+end/2, 17.36, 11.8+abs(end), z)
        s.box('red', x, 17.26-depth, z-.16, 11.8-abs(end), .08, .315)
        s.text('02   CARDIO' if end > 0 else '03   FITNESS', 'white',
               x, 17.21-depth, z-.155, .22)

    for x in (-12.18, 12.18):
        for y in (2.25, 9.25, 17.8):
            s.cyl('plaster', x, y, 6.85, .255, 13.7, solid=True)
            s.cyl('steel', x, y, .18, .27, .36)
            s.cyl('red', x, y, 2.58, .26, .105)
    for y in (4.5, 10.4, 16.3, 22.2):
        s.box('steel', 0, y, 13.64, 39.5, .19, .54)
        s.box('slate', 0, y, 13.35, 39.55, .42, .055)
        for x in (-15.5, -7.75, 0, 7.75, 15.5):
            s.box('light', x, y, 13.28, 6.9, .115, .09)
    for x in (-8, 8):
        s.cyl('chrome', x, 12, 13.08, .255, 23, axis='y')
        for y in (4, 9, 14, 19):
            s.cyl('steel', x, y, 13.08, .27, .075, axis='y')


def _flight(s, x, y, z, n, rise, direction):
    run = direction*.3
    end, top = x+n*run, z+n*rise
    for i in range(n):
        h = z+(i+1)*rise
        s.box('oak', x+(i+.5)*run, y, h-.055, .295, 2.5, .11)
        s.box('steel', x+(i+.06)*run, y, h-.006, .032, 2.48, .015)
    for side in (-1, 1):
        edge = y+side*1.21
        beam_y = y+side*.89
        s.beam('steel', (x if z else x+.42, beam_y, z-.14 if z else .12),
               (end, beam_y, top-.14), .115)
        for i in range(0, n, 3):
            s.cyl('chrome', x+(i+.5)*run, edge, z+(i+1)*rise+.5, .025, 1)
        for h in (.35, .57, .79, 1.08):
            cap = h > 1
            s.beam('walnut' if cap else 'chrome', (x, edge, z+h),
                   (end, edge, top+h), .043 if cap else .014)


def _stairs(s):
    for x, y, z, n, rise, dx in ((-6.1, 13.32, 0, 17, .18, 1),
                                 (6, 16, 6.12, 12, .17, -1)):
        _flight(s, x, y, z, n, rise, dx)
        mid, h = x+n*.3*dx+.95*dx, z+n*rise
        s.box('concrete', mid, y, h-.13, 1.9, 2.5, .26)
        for side in (-1, 1):
            _guard(s, mid, y+side*1.21, 1.9, h)
        _flight(s, mid+.95*dx, y, h, n, rise, dx)
    for x, y, top in ((-.05, 13.32, 2.8), (6.52, 12.5, 5.8), (-3.7, 15.2, 9.88)):
        s.cyl('plaster', x, y, top/2, .22, top, solid=True)

    # Waist-high glass returns enclose the low headroom under the first run.
    # The mid-landing and the high end remain walkable underneath.
    for y in (11.98, 14.66):
        s.box('glass', -3.65, y, .525, 5.3, .045, 1.05, solid=True)
        s.box('chrome', -3.65, y, 1.06, 5.31, .06, .035)
    s.box('glass', -1, 13.32, .525, .045, 2.64, 1.05, solid=True)
    s.box('chrome', -1, 13.32, 1.065, .06, 2.63, .03)
    for y in (12.05, 14.59):
        s.cyl('black', -6.3, y, .51, .043, 1.02)
        s.cyl('steel', -6.3, y, .035, .16, .07)
    s.box('red', -6.3, 13.32, .94, .055, 2.55, .095, solid=True)


def _reception(s):
    for x, width, h in ((-5.85, 4.6, 1.08), (-2.89, 1.26, .79)):
        s.box('walnut', x, 4.8, h/2, width, .89, h, solid=True)
        s.box('stone', x, 4.8, h+.033, width+.045, 1.04, .066)
        for i in range(int(width/.115)):
            s.box('oak', x-width/2+.06+.115*i, 4.34, h/2+.05, .087, .065, h-.13)
        s.box('light', x, 4.317, h-.025, width-.02, .024, .026)
    s.box('red', -5.85, 4.28, .65, 3.28, .065, .55)
    s.text('REC SPORTS', 'white', -5.85, 4.235, .65, .365)
    s.box('walnut', -7.76, 6.43, .53, .78, 2.3, 1.06, solid=True)
    s.box('stone', -7.76, 6.43, 1.094, .87, 2.29, .068)
    for x in (-6.86, -4.52):
        s.box('black', x, 4.95, 1.17, .27, .21, .045)
        s.cyl('steel', x, 4.95, 1.29, .032, .24)
        s.box('black', x, 4.95, 1.49, .57, .07, .34)
        s.box('steel', x, 4.909, 1.49, .13, .024, .05)
        s.box('black', x-.38, 4.53, 1.196, .17, .23, .1)
        s.box('green', x-.38, 4.5, 1.25, .1, .044, .01)
    for x in (-7.6, -2.8):
        s.cyl('steel', x, 4.5, 8.7, .022, 9.25)
    s.box('slate', -5.2, 4.5, 3.68, 5.91, .21, .82)
    s.text('NORTH RECREATION CENTER', 'white', -5.2, 4.38, 3.7, .344)
    s.box('light', -5.2, 4.5, 3.248, 5.8, .17, .044)
    s.box('red', -5.2, 4.385, 3.33, 5.89, .025, .081)


def _treadmill(s, x, y, z):
    s.box('slate', x, y, z+.13, .97, 2.12, .26)
    s.box('rubber', x, y+.13, z+.271, .69, 1.83, .024)
    s.box('black', x, y-.84, z+.32, .91, .4, .2)
    for dx in (-.429, .429):
        s.beam('chrome', (x+dx, y-.87, z+.22), (x+dx, y-.65, z+1.3), .056)
        s.beam('black', (x+dx, y-.65, z+1.22), (x+dx, y+.01, z+1.13), .042)
    s.box('steel', x, y-.65, z+1.29, .94, .18, .13)
    s.box('black', x, y-.66, z+1.53, .57, .12, .43)
    s.box('denim', x, y-.59, z+1.55, .49, .025, .31)
    s.box('red', x, y-.539, z+1.285, .12, .05, .057)


def _cycle(s, x, y, z):
    for d in (-.56, .56):
        s.cyl('black', x, y+d, z+.055, .055, .65, axis='x')
    s.box('steel', x, y, z+.11, .15, 1.22, .11)
    s.cyl('chrome', x, y-.38, z+.416, .295, .11, axis='x')
    s.cyl('red', x, y-.38, z+.416, .207, .125, axis='x')
    s.beam('steel', (x, y-.38, z+.15), (x, y-.27, z+1.16), .054)
    s.beam('steel', (x, y+.3, z+.87), (x, y-.33, z+.61), .054)
    s.beam('chrome', (x, y, z+.11), (x, y+.37, z+.99), .043)
    s.box('black', x, y+.34, z+.997, .22, .315, .092)
    s.cyl('black', x, y-.27, z+1.15, .041, .59, axis='x')
    s.cyl('black', x, y+.09, z+.335, .154, .19, axis='x')
    for side in (-1, 1):
        a = x+side*.11
        h = z+.335+side*.153
        s.beam('chrome', (a, y+.09, z+.335), (a, y+.09, h), .021)
        s.box('black', x+side*.155, y+.09, h, .139, .092, .04)
        s.cyl('rubber', x+side*.275, y-.395, z+1.15, .038, .33, axis='y')


def _elliptical(s, x, y):
    s.box('slate', x, y, .09, .81, 2.01, .15, solid=True)
    s.cyl('steel', x, y+.61, .435, .338, .33, axis='x')
    s.beam('steel', (x, y-.85, .17), (x, y-.49, 1.55), .082)
    s.box('black', x, y-.49, 1.57, .45, .14, .32)
    s.box('denim', x, y-.412, 1.59, .37, .022, .21)
    s.box('light', x, y-.399, 1.62, .15, .008, .022)
    for side in (-1, 1):
        a = x+side*.29
        h = .45+.126*side
        b = y-.67+.13*side
        s.cyl('red', x+side*.18, y+.61, .435, .237, .045, axis='x')
        s.cyl('chrome', x+side*.25, y+.61, h, .049, .15, axis='x')
        s.beam('chrome', (a, y+.61, h), (a, b, h-.11), .033)
        s.box('rubber', a, y+.045, h-.01, .19, .43, .072)
        s.beam('steel', (a, b, h-.11), (a, y-.56, 1.19), .036)
        s.beam('steel', (a, y-.56, 1.19), (a, y-.4-.24*side, 1.48), .033)
        s.beam('black', (a, y-.4-.24*side, 1.48), (a, y-.35-.24*side, 1.77), .039)
    s.cyl('black', x, y-.56, 1.19, .061, .67, axis='x')


def _bench(s, x, y):
    s.box('steel', x, y, .24, .45, 1.42, .13, solid=True)
    for d in (-.58, .58):
        s.box('black', x, y+d, .076, .58, .19, .118)
        s.box('chrome', x, y+d, .25, .1, .12, .29)
    s.box('red', x, y-.5, .44, .39, .39, .115)
    s.box('red', x, y+.22, .44, .365, .99, .115)
    s.cyl('black', x, y-.29, .36, .055, .44, axis='x')


def _dumbbells(s, x, y):
    s.box('steel', x, y, .115, 3.75, .8, .14, solid=True)
    for side in (-1, 1):
        s.beam('chrome', (x+side*1.67, y-.31, .17), (x+side*1.67, y+.2, 1.03), .065)
    for row in (0, 1):
        h, b = .485+.435*row, y-.17+.325*row
        s.box('black', x, b, h, 3.78, .36, .087)
        for i in range(9):
            a = x+(i-4)*.409
            r = .083+.013*(i//2)+.023*(1-row)
            s.cyl('chrome', a, b, h+.044+r, .021, .306, axis='x')
            for side in (-1, 1):
                s.cyl('rubber', a+side*.126, b, h+.044+r, r, .105, axis='x')


def _rack(s, x, y):
    s.box('rubber', x, y, .058, 2.65, 2.12, .08, solid=True)
    s.box('oak', x, y, .102, 1.16, 2.08, .01)
    for d in (-.52, .85):
        for side in (-1, 1):
            a = x+side*.58
            s.box('red', a, y+d, 1.28, .105, .115, 2.38)
            if d < 0:
                for i in range(11):
                    s.cyl('black', a, y+d-.058, .75+.113*i, .018, .009, axis='y')
                s.box('steel', a, y+d-.11, 1.39, .11, .185, .071)
        s.cyl('black', x, y+d, 2.39, .046, 1.17, axis='x')
    s.cyl('chrome', x, y-.645, 1.46, .024, 2.22, axis='x')
    for side in (-1, 1):
        a = x+side*.58
        for h in (.145, .81, 2.39):
            s.box('steel', a, y+.15, h, .088, 1.55, .078)
        for d, h in ((-.645, 1.46), (.85, .46), (.85, 1.18)):
            s.cyl('chrome', x+side*.82, y+d, h, .042, .42, axis='x')
            for i in range(3):
                s.cyl('rubber', x+side*(.718+.081*i), y+d, h,
                      .222 if h > .5 else .165, .073, axis='x')
            s.cyl('red', x+side*.925, y+d, h, .066, .02, axis='x')


def _cables(s, x, y):
    s.box('slate', x, y, .087, 2.67, 1.08, .125, solid=True)
    s.box('steel', x, y+.25, 2.35, 2.6, .35, .15)
    s.cyl('black', x, y+.04, 2.32, .039, 1.96, axis='x')
    for side in (-1, 1):
        a = x+side*1.025
        s.box('red', a, y+.37, 1.21, .512, .18, 2.2)
        for d in (-.195, .195):
            s.cyl('chrome', a+d, y+.09, 1.22, .032, 2.25)
        for i in range(13):
            s.box('black', a, y+.1, .19+i*.054, .46, .24, .048)
        s.box('gold', a, y-.051, .514, .055, .11, .035)
        s.cyl('steel', a, y-.14, 1.21, .037, 2.24)
        s.cyl('black', a, y-.14, 2.24, .105, .14, axis='x')
        s.cyl('black', a, y-.239, 1.84, .012, .8)
        for dx in (-.123, .123):
            s.beam('chrome', (a, y-.239, 1.44), (a+dx, y-.239, 1.23), .014)
        s.cyl('rubber', a, y-.239, 1.23, .032, .28, axis='x')


def _rig(s, x, y):
    """Functional training frame with overhead ladder and suspension handles."""
    s.box('rubber', x, y, .063, 4.18, 1.98, .115, solid=True)
    for d in (-.76, .76):
        s.box('red', x, y+d, 2.605, 3.86, .135, .2)
        for side in (-1, 1):
            a = x+side*1.82
            s.box('slate', a, y+d, 1.31, .145, .145, 2.4)
            s.box('steel', a, y+d, .148, .36, .36, .067)
            for i in range(10):
                s.cyl('black', a, y+d-.07, .68+.14*i, .021, .018, axis='y')
    for i in range(11):
        s.cyl('chrome', x+(i-5)*.35, y, 2.58, .034, 1.51, axis='y')
    for side in (-1, 1):
        for dz in (.42, .91, 1.4, 1.89, 2.38):
            s.cyl('steel', x+side*1.82, y, dz, .035, 1.5, axis='y')
        a = x+side*.88
        s.box('black', a, y-.76, 2.29, .064, .049, .56)
        for d in (-1, 1):
            b = a+d*.224
            s.beam('gold', (a, y-.76, 2.02), (b, y-.86, 1.31), .024)
            for offset in (-.104, .104):
                s.beam('black', (b, y-.86, 1.31), (b+offset, y-.86, 1.13), .014)
            s.cyl('black', b, y-.86, 1.13, .029, .231, axis='x')
    s.text('FUNCTIONAL TRAINING', 'white', x, y-.84, 2.605, .168)


def _back_wall(s):
    s.box('walnut', 0, 23.68, 6.9, 15.4, .22, 13.8, solid=True)
    for i in range(-39, 40):
        s.box('oak', .194*i, 23.535, 6.91, .139, .086, 13.78)
    s.box('red', 0, 23.455, 11.96, 14.9, .1, 1.79)
    s.text('NORTH RECREATION CENTER', 'white', 0, 23.39, 11.96, .839)
    s.box('slate', 0, 23.455, 3.71, 9.6, .1, 1.19)
    s.text('01   STRENGTH', 'white', 0, 23.39, 3.71, .67)
    # Public day storage and hydration station on the right.
    s.box('steel', 15, 23.27, 1.02, 7.16, .7, 2.02, solid=True)
    for i in range(16):
        x = 11.67+.444*i
        for row in (0, 1):
            z = .53+.98*row
            s.box('oak', x, 22.905, z, .43, .043, .962)
            s.box('black', x+.139, 22.864, z, .073, .052, .152)
    s.box('steel', 10.36, 23.19, .94, .85, .58, 1.86, solid=True)
    s.box('black', 10.36, 22.887, 1.34, .56, .042, .74)
    s.box('chrome', 10.36, 22.78, .99, .65, .32, .078)
    s.box('light', 10.36, 22.825, 1.64, .24, .13, .046)
    s.box('green', 10.36, 22.887, 1.78, .22, .045, .055)


def build(s):
    _galleries(s)
    _stairs(s)
    _back_wall(s)
    _reception(s)
    _rig(s, 6.4, 4.1)

    for side in (-1, 1):
        s.box('rubber', side*14.5, 9.2, .009, 9.8, 15, .016)
        s.box('red', side*9.68, 9.2, .019, .065, 14.94, .004)
        for i in range(4):
            _elliptical(s, side*(13.5+i*1.54), 3.8)
            _bench(s, side*(9.63+i*2.65), 7.58)
        for x in (9.4, 15.83):
            _dumbbells(s, side*x, 9.91)
        for z in (6.12, 10.2):
            for i in range(4):
                _treadmill(s, side*(13.4+i*1.52), 3.68, z)
            for i in range(5):
                _cycle(s, side*(1.24+i*1.8), 19.09, z)

    for x in (11.36, 16.14):
        _rack(s, x, 13.74)
    for x in (-16.39, -11.12):
        _cables(s, x, 13.7)
    s.box('rubber', -4.85, 20.27, .009, 28.5, 5.96, .016)
    for x in (-16.6, -10.34, -4.08, 2.18, 8.44):
        _cables(s, x, 21.21)
        _bench(s, x, 18.96)
