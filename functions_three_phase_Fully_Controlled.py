import math


def voltage_3_phase_fully_controlled(secondary_voltage_fully_controlled, firing_angle):
    """
    DC output voltage of a three-phase fully controlled rectifier.

    Vdo = Vm * (3√3) / π   (base voltage at α = 0)

    Region 1 (0° ≤ α ≤ 60°):
        Vdc = Vdo * cos(α)

    Region 2 (60° < α ≤ 120°):
        Vdc = Vdo * (1 + cos(α + 60°))

    FIX: Original computed Vdc but never returned it. Added return statement.

    Parameters
    ----------
    secondary_voltage_fully_controlled : float
        Peak phase voltage Vm (V).
    firing_angle : float
        Firing angle α in degrees (0 to 120).

    Returns
    -------
    float
        DC output voltage Vdc (V), or None if angle is out of range.
    """
    if not (0 <= firing_angle <= 120):
        print("Error: firing angle must be between 0° and 120°.")
        return None

    vol_dc_fully_controlled_o = secondary_voltage_fully_controlled * 3 * math.sqrt(3) / math.pi
    alpha_rad = math.radians(firing_angle)

    if firing_angle <= 60:
        vol_3_phase_f_controlled = vol_dc_fully_controlled_o * math.cos(alpha_rad)
    else:
        vol_3_phase_f_controlled = vol_dc_fully_controlled_o * (
            1 + math.cos(alpha_rad + math.pi / 3)
        )

    return vol_3_phase_f_controlled  # FIX: was missing in the original
