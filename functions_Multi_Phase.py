import math


def multi_dc_output(secondary_voltage_multi_phases, phases):
    """
    Average (DC) output voltage of a p-phase rectifier.
    Vdc = Vm * (p / π) * sin(π / p)

    FIX: Original had ambiguous parenthesisation:
         Vm * (sin(π/p) / π * p)
    Due to left-to-right evaluation this computed (sin(π/p)/π)*p which is
    numerically identical, but the explicit form below is clearer and correct.
    """
    v_dc = secondary_voltage_multi_phases * (phases / math.pi) * math.sin(math.pi / phases)
    return v_dc


def multi_load_output(secondary_voltage_multi_phases, phases):
    """
    RMS output voltage of a p-phase rectifier.
    Vrms = Vm * √[ ½ * (1 + sin(2π/p) / (2π/p)) ]
    """
    v_load = secondary_voltage_multi_phases * math.sqrt(
        0.5 * (1 + (math.sin(2 * math.pi / phases) / (2 * math.pi / phases)))
    )
    return v_load
