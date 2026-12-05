"""Density bases and volumetric uptake.

rho_env = rho_s (1 - eps_p)      envelope from skeletal
rho_bed = rho_env (1 - eps_b)    packed bed
rho_c   = rho_env (1 - eps_ch)   contactor with channels
q_vol   = q_grav * rho           any basis; state which one.
"""
V_STP_L_PER_MOL = 22.414  # L mol-1 at 0 °C, 1 atm
M_CO2 = 44.01             # g mol-1


def qvol_from_qgrav(q_mmol_g, rho_g_cm3):
    """Volumetric uptake (mmol cm-3) on the basis of the density given (g cm-3)."""
    return q_mmol_g * rho_g_cm3


def mmol_from_cm3stp(v_cm3stp):
    """Convert cm3(STP) to mmol."""
    return v_cm3stp / V_STP_L_PER_MOL


def porosity_particle(rho_env, rho_s):
    """Intraparticle porosity eps_p = 1 - rho_env / rho_s."""
    return 1.0 - rho_env / rho_s


def porosity_bed(rho_bed, rho_env):
    """Interparticle (bed) voidage eps_b = 1 - rho_bed / rho_env."""
    return 1.0 - rho_bed / rho_env
