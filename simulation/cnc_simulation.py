"""
EE312 project - Arduino CNC drawing machine
Behavioural simulation (Python 3, NumPy, Matplotlib).
Inputs are the real settings of our machine (GRBL $$ screenshot, driver Vref, motor data).
This is NOT a circuit-level SPICE model: it models (1) the stepper coil currents set by
the TMC2208 at 1/4 micro-stepping, (2) the GRBL trapezoidal motion profile for one A4-length move,
(3) the 50 Hz servo PWM used for pen up / pen down.
"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

os.makedirs("fig", exist_ok=True)  # output folder for the figures

# ---------------- parameters (from our build) ----------------
PITCH_MM = 2.0           # GT2 belt pitch
TEETH = 20               # pulley teeth
STEPS_REV = 400          # 0.9 deg motor -> 400 full steps / rev
STEPS_MM = 40.0          # GRBL $100 / $101
VMAX_MMMIN = 10000.0     # GRBL $110 / $111
ACC = 100.0              # GRBL $120 / $121 [mm/s^2]
VREF = 1.29              # V, set on TMC2208
I_RMS = VREF * 1.77 / 2.5  # A (TMC2208 datasheet relation, Rsense = 0.11 ohm)
I_PEAK = I_RMS * np.sqrt(2)
MOVE_MM = 297.0          # one A4 long edge

mm_per_rev = PITCH_MM * TEETH
micro = STEPS_MM * mm_per_rev / STEPS_REV
vmax = VMAX_MMMIN / 60.0
f_step_max = vmax * STEPS_MM
rpm_max = vmax / mm_per_rev * 60

# trapezoidal profile
t_acc = vmax / ACC
d_acc = 0.5 * ACC * t_acc**2
if 2 * d_acc < MOVE_MM:
    t_cruise = (MOVE_MM - 2 * d_acc) / vmax
    v_peak = vmax
else:
    t_cruise = 0.0
    v_peak = np.sqrt(ACC * MOVE_MM)
    t_acc = v_peak / ACC
T_total = 2 * t_acc + t_cruise

print(f"mm per motor revolution : {mm_per_rev:.1f} mm")
print(f"micro-stepping implied : 1/{micro:.0f}")
print(f"resolution : {1/STEPS_MM:.3f} mm/step")
print(f"max speed : {vmax:.1f} mm/s")
print(f"max step frequency : {f_step_max:.0f} steps/s")
print(f"max motor speed : {rpm_max:.0f} rpm")
print(f"Irms / Ipeak at Vref={VREF} V : {I_RMS:.2f} A / {I_PEAK:.2f} A")
print(f"time for {MOVE_MM:.0f} mm move : {T_total:.2f} s (accel {t_acc:.2f} s, cruise {t_cruise:.2f} s)")

# ---------------- Figure 5: model / set-up ----------------
fig, ax = plt.subplots(figsize=(8.2, 3.6)); ax.axis("off"); ax.set_xlim(0, 100); ax.set_ylim(0, 44)

def box(x, y, w, h, txt, fc="#EEF3FA"):
    ax.add_patch(plt.Rectangle((x, y), w, h, fc=fc, ec="#33415c", lw=1.2))
    ax.text(x + w/2, y + h/2, txt, ha="center", va="center", fontsize=8)

def arr(x1, y1, x2, y2):
    ax.annotate("", xy=(x2, y2), xytext=(x1, y1), arrowprops=dict(arrowstyle="->", color="#33415c", lw=1.2))

box(1, 28, 20, 12, "Input data\n(GRBL settings screen)\n40 steps/mm, 10000 mm/min,\n100 mm/s$^2$, Vref = 1.29 V")
box(28, 28, 22, 12, "Step / dir generator\n(GRBL trapezoidal\nvelocity planner)")
box(57, 28, 20, 12, "TMC2208 model\n1/4 micro-step,\nsine-cosine current")
box(83, 28, 16, 12, "Motor coils A, B\n$I_{rms}$ = 0.91 A")
box(28, 4, 22, 12, "Servo PWM model\n50 Hz, 1-2 ms pulse")
box(57, 4, 20, 12, "Pen state\nup / down")
arr(21, 34, 28, 34); arr(50, 34, 57, 34); arr(77, 34, 83, 34); arr(39, 28, 39, 16); arr(50, 10, 57, 10)
ax.text(50, 1, "Behavioural model implemented in Python (cnc_simulation.py)", ha="center", fontsize=8, style="italic")
fig.tight_layout(); fig.savefig("fig/fig_sim_setup.png", dpi=200); plt.close(fig)

# ---------------- Figure 6: results ----------------
fig, axs = plt.subplots(3, 1, figsize=(8.2, 8.6))

# (a) micro-stepping currents, one electrical cycle = 4 full steps = 16 microsteps at 1/4
k = np.arange(0, 17)
th = 2*np.pi*k/16
ia = I_PEAK*np.cos(th); ib = I_PEAK*np.sin(th)
tt = np.linspace(0, 2*np.pi, 400)
axs[0].plot(tt/(2*np.pi)*16, I_PEAK*np.cos(tt), color="#9bb7d4", lw=1)
axs[0].plot(tt/(2*np.pi)*16, I_PEAK*np.sin(tt), color="#d9a3a3", lw=1)
axs[0].step(k, ia, where="post", color="#1f4e79", lw=1.8, label="Phase A current $I_A$")
axs[0].step(k, ib, where="post", color="#a61c1c", lw=1.8, label="Phase B current $I_B$")
axs[0].axhline(0, color="k", lw=0.6)
axs[0].set_xlabel("Micro-step number (16 micro-steps = 4 full steps = 1 electrical cycle)")
axs[0].set_ylabel("Coil current (A)")
axs[0].set_title(f"(a) Coil currents at 1/4 micro-stepping, I$_{{peak}}$ = {I_PEAK:.2f} A (Vref = {VREF} V)", fontsize=9)
axs[0].legend(fontsize=8, loc="upper right"); axs[0].grid(alpha=0.3)

# (b) velocity profile
t = np.linspace(0, T_total, 1000)
v = np.where(t < t_acc, ACC*t, np.where(t < t_acc + t_cruise, v_peak, np.maximum(v_peak - ACC*(t - t_acc - t_cruise), 0)))
axs[1].plot(t, v, color="#1f4e79", lw=2)
axs[1].fill_between(t, v, alpha=0.15)
axs[1].set_xlabel("Time (s)"); axs[1].set_ylabel("Pen speed (mm/s)")
axs[1].set_title(f"(b) GRBL velocity profile for a {MOVE_MM:.0f} mm move (A4 long edge): T = {T_total:.2f} s", fontsize=9)
axs[1].annotate(f"v$_{{max}}$ = {vmax:.0f} mm/s\n= {f_step_max:.0f} steps/s", xy=(T_total/2, vmax), xytext=(T_total*0.55, vmax*0.55), fontsize=8,
                arrowprops=dict(arrowstyle="->"))
axs[1].grid(alpha=0.3)

# (c) servo PWM
T = 20e-3; fs = 200000
tm = np.arange(0, 3*T, 1/fs)
def pwm(pulse): return ((tm % T) < pulse).astype(float)*5.0
axs[2].plot(tm*1e3, pwm(2.0e-3) + 6.5, color="#a61c1c", lw=1.6)
axs[2].plot(tm*1e3, pwm(1.0e-3), color="#1f4e79", lw=1.6)
axs[2].set_yticks([0, 5, 6.5, 11.5]); axs[2].set_yticklabels(["0", "5", "0", "5"])
axs[2].text(61, 7.2, "Pulse 2.0 ms (10 % duty)", fontsize=8, ha="right", color="#a61c1c")
axs[2].text(61, 0.7, "Pulse 1.0 ms (5 % duty)", fontsize=8, ha="right", color="#1f4e79")
axs[2].set_xlabel("Time (ms)"); axs[2].set_ylabel("Servo signal (V)")
axs[2].set_title("(c) Servo PWM at 50 Hz (period 20 ms): two pen positions", fontsize=9)
axs[2].grid(alpha=0.3)
fig.tight_layout(); fig.savefig("fig/fig_sim_results.png", dpi=200); plt.close(fig)
