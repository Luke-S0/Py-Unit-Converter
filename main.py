length = {
    # METRIC UNITS
    "mm": 0.001,
    "cm": 0.01,
    "dm": 0.1,
    "m": 1, # BASE UNIT
    "km": 1000,
    
    # IMPERIAL UNITS
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mile": 1609.34,
}

area = {
    # METRIC UNITS
    "cm2": 0.0001,
    "dm2": 0.01,
    "m2": 1, # BASE UNIT
    "km2": 1000000,
    
    
    # IMPERIAL UNITS
}

data = {
    "b": 0.125,
    "nibble": 0.5,
    "B": 1, # BASE UNIT
    "KB": 1000,
    "MB": 1000 ** 2,
    "GB": 1000 ** 3,
    "TB": 1000 ** 4,
    "PB": 1000 ** 5,
    "EB": 1000 ** 6,
    "ZB": 1000 ** 7,
}

print(10 * area["km2"] / area["dm2"])