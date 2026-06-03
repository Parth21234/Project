def max_duty_cycle(input_max_voltage, output_voltage, n=90):
    """
    Calculate the maximum duty cycle.
    D = Vout / (Vin_max * η)
    FIX: n is given as a percentage (e.g. 90), so divide by 100 before using.
    Original code used n directly (e.g. 90) instead of n/100, giving a result
    ~100x too small.
    """
    efficiency = n / 100
    max_d = output_voltage / (input_max_voltage * efficiency)
    return max_d


def inductor_ripple_current(input_max_voltage, output_voltage, max_duty,
                            switching_frequency, inductor_value):
    """
    Calculate the inductor ripple current.
    ΔiL = (Vin_max - Vout) * D / (fs * L)
    """
    deno = switching_frequency * inductor_value
    del_inductor_ripple_current = ((input_max_voltage - output_voltage) * max_duty) / deno
    return del_inductor_ripple_current


def inductor_selection(input_max_voltage, output_voltage, switching_frequency, i_out_max):
    """
    Select inductor value targeting 30% peak-to-peak ripple ratio.
    L = Vout * (Vin_max - Vout) / (0.3 * Iout_max * fs * Vin_max)
    """
    deno = i_out_max * 0.3 * switching_frequency * input_max_voltage
    inductor_value = output_voltage * (input_max_voltage - output_voltage) / deno
    return inductor_value


def rectifier_diode_selection(output_voltage, switching_frequency, i_out_max, max_duty):
    """
    Select rectifier diode based on forward current and power dissipation.
    Forward current = Iout_max * (1 - D)
    Power dissipation assumes 0.7 V forward drop (silicon diode).
    """
    forward_current = i_out_max * (1 - max_duty)
    power_of_dissipation = forward_current * 0.7
    return power_of_dissipation, forward_current


def output_Capacitor_Selection(del_inductor_ripple_current, switching_frequency,
                                eSR, output_voltage):
    """
    Select output capacitor.
    Cout = ΔiL / (8 * fs * ΔVout)
    ΔVout_esr = ESR * ΔiL

    Uses 1% of output voltage as the target output ripple (ΔVout = 0.01 * Vout).
    Best practice: use low-ESR ceramic capacitors with X5R dielectric or better.
    """
    delta_vout = 0.01 * output_voltage
    c_out = del_inductor_ripple_current / (8 * switching_frequency * delta_vout)
    del_v_out_esr = eSR * del_inductor_ripple_current
    return c_out, del_v_out_esr
