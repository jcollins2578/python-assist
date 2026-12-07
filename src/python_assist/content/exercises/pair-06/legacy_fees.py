"""Permit fees: the code everybody relies on and nobody wants to touch. Leave it as it is."""


def calc(a, z, r=0):
    f = 0
    if z == "R-1" or z == "R-2":
        if a < 1:
            f = 150
        else:
            f = 150 + (a - 1) * 75
    elif z == "C-1":
        f = 400 + a * 120
    else:
        if a > 10:
            f = 200 + (a - 10) * 10
        else:
            f = 200
    if r:
        f = f * 1.5
    if f > 5000:
        f = 5000
    return round(f, 2)
