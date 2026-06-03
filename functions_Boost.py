def max_duty_cycle(input_max_voltage, output_voltage, n=90):
    """
    Calculate the maximum duty cycle for a boost converter.
    D = 1 - (Vin_max * η) / Vout
    FIX: functions_Boost.py was completely empty. Implemented from first principles.
    Note: for a boost converter Vin < Vout, so D is always positive.
    """
    efficiency = n / 100
    max_d = 1 - (input_max_voltage * efficiency) / output_voltage
    return max_d


def inductor_selection(input_max_voltage, output_voltage, switching_frequency, i_out_max):
    """
    Select inductor value targeting 30% peak-to-peak ripple ratio.
    L = Vin_max * D / (0.3 * Iout_max * fs)
    where D is calculated at the given operating point.
    """
    D = 1 - input_max_voltage / output_voltage  # approximate, without efficiency
    inductor_value = input_max_voltage * D / (0.3 * i_out_max * switching_frequency)
    return inductor_value


def inductor_ripple_current(input_max_voltage, output_voltage, max_duty,
                             switching_frequency, inductor_value):
    """
    Calculate the inductor ripple current for a boost converter.
    ΔiL = Vin_max * D / (fs * L)
    """
    del_inductor_ripple_current = (input_max_voltage * max_duty) / (switching_frequency * inductor_value)
    return del_inductor_ripple_current


def output_Capacitor_Selection(del_inductor_ripple_current, switching_frequency,
                                eSR, output_voltage, i_out_max, max_duty):
    """
    Select output capacitor for boost converter.
    Cout = Iout * D / (fs * ΔVout)
    ΔVout_esr = ESR * ΔiL

    Uses 1% of output voltage as the target ripple.
    Best practice: use low-ESR ceramic capacitors with X5R dielectric or better.
    """
    delta_vout = 0.01 * output_voltage
    c_out = i_out_max * max_duty / (switching_frequency * delta_vout)
    del_v_out_esr = eSR * del_inductor_ripple_current
    return c_out, del_v_out_esr
