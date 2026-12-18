# Arduino CNC Drawing Machine

A 3D-printed, Arduino-controlled pen plotter that turns a digital design into a real drawing.
**EE312 – Electronics Project, Qassim University (Semester 481)**

![Arduino CNC Drawing Machine](images/IMG_7975.jpeg)

## How It Works

1. **Design** – Draw or import an image in Inkscape and convert it to G-code.
2. **Upload** – Universal Gcode Sender (UGS) sends the G-code over USB to the Arduino running GRBL.
3. **Draw** – Two stepper motors move the pen on the X and Y axes, and a servo lifts and lowers it.

## Electronics

| Component | Function |
|---|---|
| Arduino Uno + GRBL | Reads G-code and generates STEP/DIR and PWM signals |
| CNC Shield V3 | Connects drivers, motors and switches to the Arduino |
| TMC2208 drivers (×2) | Drive the stepper motors (1/4 microstepping) |
| NEMA 17 steppers, 0.9° (×2) | Move the X and Y axes with GT2 belts |
| SG90 micro servo | Pen up / pen down (PWM on pin D11) |
| Limit switches (×2) | Homing on X and Y |
| 12 V supply + 5 V fan | Motor power and driver cooling |

**Resolution:** 400 steps × 4 microsteps ÷ (2 mm × 20 teeth) = **40 steps/mm → 0.025 mm per step**

**Drawing area:** about 25 × 30 cm

📄 Full explanation of the circuit: [CNC Electrical Explanation.pdf](docs/CNC%20Electrical%20Explanation.pdf)

📊 Presentation: [Arduino CNC Drawing Machine (PDF)](docs/Arduino%20CNC%20Drawing%20Machine%28ppt%29.pdf)

## Photos

![Carriage and electronics](images/IMG_7977.jpeg)

**Project poster**

![Poster](images/IMG_7972.jpeg)

## Software Setup

1. Upload the **grbl-mi** firmware to the Arduino Uno using the Arduino IDE.
2. Enter the GRBL settings, the main ones being: `$100=40`, `$101=40`, `$22=1` (homing on), `$130=250`, `$131=300`.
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

