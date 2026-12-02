from enum import Enum


class Unit(str, Enum):
    M3 = "m3"
    US_GALLON = "us_gallon"
    CCF = "ccf"
    CBM = "cbm"