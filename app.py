from fastapi import FastAPI
from fastapi.responses import FileResponse

import functions_Boost as boost
import functions_Buck as buck
import functions_rectifier as rect
import functions_Multi_Phase as mp
import functions_three_phase_Fully_Controlled as tp

app = FastAPI()   # ← THIS MUST COME BEFORE @app.get()

@app.get("/")
def home():
    return FileResponse("templates/electro_app.html")

@app.get("/boost")
def calculate_boost(vin: float, vout: float, iout: float, fs: float, eff: float):
    D = boost.max_duty_cycle(vin, vout, eff)
    L = boost.inductor_selection(vin, vout, fs, iout)
    ripple = boost.inductor_ripple_current(vin, vout, D, fs, L)
    Cout, ripple_v = boost.output_Capacitor_Selection(ripple, fs, 0.01, vout, iout, D)
    return {"duty_cycle": D, "inductor": L, "ripple_current": ripple, "capacitor": Cout}

@app.get("/buck")
def calculate_buck(vin: float, vout: float, iout: float, fs: float, eff: float):
    D = buck.max_duty_cycle(vin, vout, eff)
    L = buck.inductor_selection(vin, vout, fs, iout)
    ripple = buck.inductor_ripple_current(vin, vout, D, fs, L)
    Cout, ripple_v = buck.output_Capacitor_Selection(ripple, fs, 0.01, vout)
    return {"duty_cycle": D, "inductor": L, "ripple_current": ripple, "capacitor": Cout}

@app.get("/rectifier")
def rectifier(vm: float, rl: float):
    Vdc = rect.dc_voltage(vm)
    Vrms = rect.voltage_across_load_fw(vm)
    Idc, Irms = rect.dc_current(vm, rl)
    return {"Vdc": Vdc, "Vrms": Vrms, "Idc": Idc, "Irms": Irms}

@app.get("/multiphase")
def multiphase(vm: float, phases: int):
    vdc = mp.multi_dc_output(vm, phases)
    vrms = mp.multi_load_output(vm, phases)
    return {"Vdc": vdc, "Vrms": vrms}

@app.get("/threephase")
def threephase(vm: float, alpha: float):
    vdc = tp.voltage_3_phase_fully_controlled(vm, alpha)
    return {"Vdc": vdc}
