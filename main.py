metricUnits = {
    "milli": 0.001,
    "centi": 0.01,
    "deci": 0.1,
    "base": 1,
    "kilo": 1000,
}

length = {
    # METRIC UNITS
    "mm": metricUnits["milli"],
    "cm": metricUnits["centi"],
    "dm": metricUnits["deci"],
    "m": metricUnits["base"], # BASE UNIT
    "km": metricUnits["kilo"],
    
    # IMPERIAL UNITS
    "in": 0.0254,
    "ft": 0.3048,
    "yd": 0.9144,
    "mile": 1609.34,
}

area = {
    # METRIC UNITS
    "mm2": metricUnits["milli"] ** 2,
    "cm2": metricUnits["centi"] ** 2,
    "dm2": metricUnits["deci"] ** 2,
    "m2": metricUnits["base"] ** 2, # BASE UNIT
    "km2": metricUnits["kilo"] ** 2,
    
    
    # IMPERIAL UNITS
    "in2":length["in"] **2,
    "ft2":length["ft"]**2,
    "yd2":length["yd"]**2,
    "acre":4046.86,
    "mile2":length["mile"]**2,
}

volume = {
    # METRIC UNITS
    "mm3": metricUnits["milli"] ** 3,
    "cm3": metricUnits["centi"] ** 3,
    "dm3": metricUnits["deci"] ** 3,
    "m3": metricUnits["base"] ** 3, # BASE UNIT
    "km3": metricUnits["kilo"] ** 3,
    
    # IMPERIAL UNITS
    "floz": 0.0000284130625,
    "pt": 0.000568261,
    "gal": 0.00454609,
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

print(1500 * area["mile2"] / area["m2"])