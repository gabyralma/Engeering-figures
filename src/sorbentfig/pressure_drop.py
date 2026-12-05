"""Pressure-drop correlations for packed beds and channelled contactors.

All functions return dP/L in Pa m-1 for a superficial velocity u (m s-1).

References
----------
Ergun, S. Fluid flow through packed columns. Chem. Eng. Prog. 1952, 48 (2), 89-94 (no DOI).
Shah, R. K.; London, A. L. Laminar Flow Forced Convection in Ducts. Academic Press, 1978.
    doi:10.1016/C2013-0-06152-X  (fully developed laminar fRe: 14.23 square duct, 24 parallel plates)
"""
from dataclasses import dataclass
import numpy as np


@dataclass(frozen=True)
class Gas:
    mu: float   # Pa s
    rho: float  # kg m-3


AIR_25C = Gas(mu=1.85e-5, rho=1.18)

F_RE_SQUARE = 14.23
F_RE_PLATES = 24.0


def ergun(u, d_p, eps=0.37, gas=AIR_25C):
    """Packed bed of spheres of diameter d_p (m) and voidage eps."""
    u = np.asarray(u, float)
    return (150 * gas.mu * (1 - eps) ** 2 / (eps ** 3 * d_p ** 2) * u
            + 1.75 * gas.rho * (1 - eps) / (eps ** 3 * d_p) * u ** 2)


def square_channel_geometry(pitch, wall):
    """Hydraulic diameter (m) and open frontal area of a square-cell honeycomb."""
    d_h = pitch - wall
    return d_h, (d_h / pitch) ** 2


def cpsi_to_pitch(cpsi):
    """Cell pitch (m) from cells per square inch."""
    return 0.0254 / np.sqrt(cpsi)


def square_channel(u, pitch, wall, gas=AIR_25C):
    """Honeycomb with square channels, fully developed laminar flow (entrance effects neglected)."""
    d_h, ofa = square_channel_geometry(pitch, wall)
    u_ch = np.asarray(u, float) / ofa
    return 2 * F_RE_SQUARE * gas.mu * u_ch / d_h ** 2


def parallel_plates(u, gap, sheet, gas=AIR_25C):
    """Laminate of sheets of thickness `sheet` separated by `gap` (both m)."""
    ofa = gap / (gap + sheet)
    u_ch = np.asarray(u, float) / ofa
    return 12 * gas.mu * u_ch / gap ** 2  # = 2 fRe mu u / d_h^2 with d_h = 2 gap, fRe = 24


def reynolds_channel(u, pitch, wall, gas=AIR_25C):
    """Channel Reynolds number, to check that flow is laminar."""
    d_h, ofa = square_channel_geometry(pitch, wall)
    return gas.rho * (np.asarray(u, float) / ofa) * d_h / gas.mu
