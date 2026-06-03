import math


def dc_voltage(secondary_voltage):
    """
    Average (DC) output voltage of a half-wave rectifier.
    Vdc = Vm / π
    """
    dc_voltage_out = secondary_voltage / math.pi
    return dc_voltage_out


def voltage_across_load_hw(secondary_voltage):
    """
    RMS voltage across the load for a half-wave rectifier.
    Vrms = Vm / 2
    This is correct: the RMS of a half-sine wave = Vm / 2.
    """
    voltage_across_load = secondary_voltage / 2
    return voltage_across_load


def voltage_across_load_fw(secondary_voltage):
    """
    RMS voltage across the load for a full-wave rectifier.
    Vrms = Vm / √2
    """
    voltage_across_load = secondary_voltage / math.sqrt(2)
    return voltage_across_load


def dc_current(secondary_voltage, load_resistance):
    """
    DC current and RMS current for a half-wave rectifier.
    Idc  = Vdc / RL  = Vm / (RL * π)
    Irms = Vrms / RL = Vm / (RL * 2)
    """
    idc = secondary_voltage / (load_resistance * math.pi)
    i_rms = secondary_voltage / (load_resistance * 2)
    return idc, i_rms
