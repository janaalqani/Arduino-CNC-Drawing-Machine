# Arduino CNC Drawing Machine

A 3D-printed, Arduino-controlled pen plotter that turns a digital design into a real drawing.
**EE312 – Electronics Project, Qassim University (Semester 481)**

![Arduino CNC Drawing Machine](images/IMG_7975.jpeg)

## How It Works

1. **Design** – Draw or import an image in Inkscape and convert it to G-code.
2. **Upload** – Universal Gcode Sender (UGS) sends the G-code over USB to the Arduino running GRBL.
3. **Draw** – Two stepper motors move the pen on the X and Y axes, and a servo lifts and lowers it.

## Circuit

![Wiring diagram](circuit/wiring-diagram.png)

| Component | Function |
|---|---|
| Arduino Uno + GRBL | Reads G-code and generates STEP/DIR and PWM signals |
| CNC Shield V3 | Connects drivers, motors and switches to the Arduino |
| TMC2208 drivers (×2) | Drive the stepper motors (1/4 microstepping, Vref = 1.29 V) |
| NEMA 17 steppers, 0.9° (×2) | Move the X and Y axes with GT2 belts |
| SG90 micro servo | Pen up / pen down (PWM on pin D11) |
| Limit switches (×2) | Homing on X and Y |
| 12 V 4 A supply + 5 V fan | Motor power and driver cooling |

**Resolution:** 400 steps × 4 microsteps ÷ (2 mm × 20 teeth) = **40 steps/mm → 0.025 mm per step**

**Drawing area:** about 25 × 30 cm

## Bill of Materials

| Component | Qty | Cost (SAR) |
|---|---|---|
| NEMA 17 stepper motor, 0.9° | 2 | 86.18 |
| TMC2208 V3.0 driver | 2 | 23.92 |
| CNC Shield V3 | 1 | 8.01 |
| Arduino Uno (Elegoo) | 1 | 76.50 |
| SG90 micro servo (pack of 2) | 1 | 16.99 |
| 5 V fan, 30 mm | 1 | 11.73 |
| 12 V 4 A power adapter | 1 | 14.53 |
| DC barrel jack (pack of 5) | 1 | 9.82 |
| GT2 belt (2 m) with 20-tooth pulleys | 1 set | 26.23 |
| GT2 idler pulleys | 2 | 19.02 |
| Linear bearings LM8LUU and LM8UU | 4 | 28.34 |
| 8 mm steel rods | 3 | 62.63 |
| MGN12H linear rail, 300 mm | 1 | 37.26 |
| Limit switches (pack of 10) | 1 | 3.54 |
| 22 AWG wire, red and black | 2 | 28.23 |
| M3 screw and nut kit | 1 | 48.29 |
| 3D-printed parts | 1 set | 250.00 |
| Wooden box | 1 | 50.00 |
| **Total** | | **801.22** |

## Files

- 📄 [CNC Electrical Explanation.pdf](docs/CNC%20Electrical%20Explanation.pdf) – explanation of the circuit and calculations
- 📊 [Presentation (PDF)](docs/Arduino%20CNC%20Drawing%20Machine%28ppt%29.pdf)
- ⚙️ [GRBL settings](config/grbl-settings.txt)
- 🐍 [Python simulation](simulation/cnc_simulation.py) – coil currents, motion profile and servo PWM

## Photos

![Carriage and electronics](images/IMG_7977.jpeg)

**Project poster**

![Poster](images/IMG_7972.jpeg)

## Software Setup

1. Upload the **grbl-mi** firmware to the Arduino Uno using the Arduino IDE.
2. Enter the GRBL settings from [config/grbl-settings.txt](config/grbl-settings.txt).
3. Install the **MI GRBL Z-AXIS Servo** extension in Inkscape (version 0.92).
4. Convert your drawing to paths, export it as G-code and send it with UGS.

## Team

- Jana Alsuhaibani – [@janaabdulrhman5-cyber](https://github.com/janaabdulrhman5-cyber)
- Jana Algani – [@janaalqani](https://github.com/janaalqani)
- Medad Alhusayani – [@Medadalhusayani](https://github.com/Medadalhusayani)

**Instructor:** Prof. Sobia Baig

## Credits

Based on the open-source [CNC Drawing Machine by DIY Machines](https://github.com/DIY-Machines/CNC-DrawingMachine). 3D-printable parts are available on the [DIY Machines website](https://www.diymachines.co.uk/arduino-cnc-drawing-machine).

## Demo Video

https://github.com/user-attachments/assets/111cb66d-91c4-4fce-8f52-a7323c4ec978
