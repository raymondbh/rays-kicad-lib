# Component catalog

The library contains 83 symbols across ten KiCad libraries. Search for a symbol
by its exact name in KiCad. THT means through-hole mounting and SMD means
surface mounting.

| Component family | Symbols |
|---|---:|
| [Through-hole bipolar transistors](#through-hole-bipolar-transistors) | 8 |
| [Surface-mount bipolar transistors](#surface-mount-bipolar-transistors) | 22 |
| [Diodes and LEDs](#diodes-and-leds) | 41 |
| [Field-effect transistors](#field-effect-transistors) | 5 |
| [Operational amplifiers](#operational-amplifiers) | 3 |
| [Potentiometer](#potentiometer) | 1 |
| [Shunt references](#shunt-references) | 2 |
| [Timer](#timer) | 1 |

The tables summarize the physical parts using the KiCad symbol descriptions.
Each symbol includes an ngspice model. See [model sources](../MODEL_SOURCES.md)
for the operating points and behavior each model approximates.

## Through-hole bipolar transistors

`rayslib-bjt-tht` includes general-purpose and medium-power devices. The TO-92
footprints use spread leads. The BD139 and BD140 mount vertically, while the
BD175 and BD176 mount horizontally with the tab down.

| Symbol | Description | Package |
|---|---|---|
| `2N3904` | NPN General Purpose 40 V 200 mA hFE 100–300 | TO-92 |
| `2N3906` | PNP General Purpose 40 V 200 mA hFE 100–300 | TO-92 |
| `2N5551` | NPN General Purpose 160 V 600 mA hFE 80–250 | TO-92 |
| `2N5401` | PNP General Purpose 150 V 600 mA hFE 60–240 | TO-92 |
| `BD139` | NPN Medium Power 80 V 1.5 A hFE 40–250 | TO-126 |
| `BD140` | PNP Medium Power 80 V 1.5 A hFE 40–250 | TO-126 |
| `BD175` | NPN Medium Power 45 V 3 A hFE 40–250 | TO-126 |
| `BD176` | PNP Medium Power 45 V 3 A hFE 40–250 | TO-126 |

## Surface-mount bipolar transistors

`rayslib-bjt-smd` includes single transistors, pairs, and a quad. The hFE ranges
describe DC current gain under the manufacturer's test conditions. See
[SMD BJT usage and pinouts](BJT_ARRAYS.md) for those conditions and the pin
assignments of each package.

### Single transistors

The A, B, and C suffixes distinguish gain groups within the BC847 and BC857
families.

| Symbol | Description | Package |
|---|---|---|
| `BC847A` | NPN General Purpose 45 V 100 mA hFE 110–220 | SOT-23 |
| `BC847B` | NPN General Purpose 45 V 100 mA hFE 200–450 | SOT-23 |
| `BC847C` | NPN General Purpose 45 V 100 mA hFE 420–800 | SOT-23 |
| `BC857A` | PNP General Purpose 45 V 100 mA hFE 125–250 | SOT-23 |
| `BC857B` | PNP General Purpose 45 V 100 mA hFE 220–475 | SOT-23 |
| `BC857C` | PNP General Purpose 45 V 100 mA hFE 420–800 | SOT-23 |
| `MMBT3904` | NPN General Purpose 40 V 200 mA hFE 100–300 | SOT-23 |
| `MMBT3906` | PNP General Purpose 40 V 200 mA hFE 100–300 | SOT-23 |

### Pairs and quad

Place units A and B (also C and D for the MMPQ6700) with the same reference
to share one footprint, BOM entry, and SPICE instance. Matched pairs carry a
manufacturer matching specification. The models use independent nominal
transistors and omit thermal coupling and production mismatch.

| Symbol | Description | Package |
|---|---|---|
| `BCM847DS` | NPN/NPN Matched Pair 45 V 100 mA hFE 200–450 | SOT457 |
| `BCM857DS` | PNP/PNP Matched Pair 45 V 100 mA hFE 200–450 | SOT457 |
| `DMMT3904W` | NPN/NPN Matched Pair 40 V 200 mA hFE 100–300 | SOT363 |
| `DMMT3906W` | PNP/PNP Matched Pair 40 V 200 mA hFE 100–300 | SOT363 |
| `DMMT5551` | NPN/NPN Matched Pair 160 V 200 mA hFE 80–250 | SOT26 |
| `DMMT5401` | PNP/PNP Matched Pair 150 V 200 mA hFE 60–240 | SOT26 |
| `MMDT3904` | NPN/NPN Dual General Purpose 40 V 200 mA hFE 100–300 | SOT363 |
| `MMDT3906` | PNP/PNP Dual General Purpose 40 V 200 mA hFE 100–300 | SOT363 |
| `MMDT5551` | NPN/NPN Dual General Purpose 160 V 200 mA hFE 80–250 | SOT363 |
| `MMDT5401` | PNP/PNP Dual General Purpose 150 V 200 mA hFE 60–240 | SOT363 |
| `BC817DPN` | NPN/PNP Complementary 45 V 500 mA hFE 160–400 | SOT457 |
| `BC847BPN` | NPN/PNP Complementary 45 V 100 mA hFE 200–450 | SOT363 |
| `MMDT5501` | NPN/PNP Complementary 160 V 600 mA hFE 120–270 | SOT363 |
| `MMPQ6700` | 2 NPN + 2 PNP Complementary 40 V 200 mA hFE 70 min | SOIC-16 |

## Diodes and LEDs

`rayslib-diode-smd` contains the sixteen packages below and the PDZ12B Zener.
The remaining devices are in `rayslib-diode-tht`.

### SMD signal diodes and rectifiers

Each arrow gives the physical anode → cathode pin numbers. Follow the symbol
links for the selected data sheets and loading conditions. Signal diode
currents are per junction. Check the package limits before loading several
junctions at once.

| Symbol | Description | Package | Pins |
|---|---|---|---|
| [`BAT54`](https://assets.nexperia.com/documents/data-sheet/BAT54.pdf) | Schottky 30 V 200 mA | SOT-23 | 1 → 3 |
| [`BAT54A`](https://assets.nexperia.com/documents/data-sheet/BAT54A.pdf) | Dual Schottky Common Anode 30 V 200 mA | SOT-23 | 3 → 1, 3 → 2 |
| [`BAT54C`](https://assets.nexperia.com/documents/data-sheet/BAT54C.pdf) | Dual Schottky Common Cathode 30 V 200 mA | SOT-23 | 1 → 3, 2 → 3 |
| [`BAT54S`](https://assets.nexperia.com/documents/data-sheet/BAT54S.pdf) | Dual Schottky Series 30 V 200 mA | SOT-23 | 1 → 3, 3 → 2 |
| [`BAT54VV`](https://assets.nexperia.com/documents/data-sheet/BAT54VV.pdf) | Triple Schottky Independent 30 V 200 mA | SOT666 | 1 → 6, 2 → 5, 3 → 4 |
| [`BAS16VV`](https://assets.nexperia.com/documents/data-sheet/BAS16VV.pdf) | Triple Fast Switching Independent 100 V 200 mA | SOT666 | 1 → 6, 2 → 5, 3 → 4 |
| [`BAV99`](https://assets.nexperia.com/documents/data-sheet/BAV99_SER.pdf) | Dual Fast Switching Series 100 V 215 mA | SOT-23 | 1 → 3, 3 → 2 |
| [`BAS16`](https://assets.nexperia.com/documents/data-sheet/BAS16.pdf) | Fast Switching 100 V 215 mA | SOT-23 | 1 → 3 |
| [`BAS16W`](https://assets.nexperia.com/documents/data-sheet/BAS16W.pdf) | Fast Switching 100 V 175 mA | SOT323 | 1 → 3 |
| [`BAS16J`](https://assets.nexperia.com/documents/data-sheet/BAS16J.pdf) | Fast Switching 100 V 250 mA | SOD323F | 2 → 1 |
| [`BAS16VY`](https://assets.nexperia.com/documents/data-sheet/BAS16VY.pdf) | Triple Fast Switching Independent 100 V 200 mA | SOT363-3 | 1 → 6, 2 → 5, 3 → 4 |
| [`BAV99S`](https://assets.nexperia.com/documents/data-sheet/BAV99S.pdf) | Quad Fast Switching Two Series Pairs 100 V 200 mA | SOT363-3 | 1 → 6, 6 → 2, 4 → 3, 3 → 5 |
| [`BAV199`](https://assets.nexperia.com/documents/data-sheet/BAV199.pdf) | Dual Low-Leakage Series 85 V 160 mA | SOT-23 | 1 → 3, 3 → 2 |
| [`SS14`](https://www.vishay.com/docs/88746/ss12.pdf) | Schottky Rectifier 40 V 1 A | SMA | 2 → 1 |
| [`SS34`](https://www.vishay.com/docs/88751/ss32.pdf) | Schottky Rectifier 40 V 3 A | SMC | 2 → 1 |
| [`SS54`](https://www.trrsemicon.com/Content/upload/pdf/202337086/SS54.pdf?rnd=876) | Schottky Rectifier 40 V 5 A | SMC | 2 → 1 |

Pin 2 is internally unconnected on BAT54, BAS16 and BAS16W. Each dual
has one symbol with a shared terminal on pin 3. BAV199 allows 85 V repetitive
peak reverse voltage and 75 V continuous reverse voltage. Its current limit
is 160 mA with one junction loaded or 140 mA per junction with both loaded.

BAT54VV, BAS16VV and BAS16VY have three independent units A, B and C.
BAV99S has two independent series pairs A and B with midpoints on pins 6
and 3 respectively. The 200 mA rating for BAS16VY and BAV99S applies with
one junction loaded. Use the same reference for units in one package
(for example D1A and D1B) to share one footprint, BOM entry and SPICE instance.
For simulation, give unused junctions a defined bias to avoid floating nodes.

SS14 uses the Vishay SMA footprint size, and SS34 uses Vishay's SMC size.
SS54 uses the SMC option in the linked data sheet. Check the ordered package
before assembly because SS54 is also available in SMB.

### Through-hole switching diode and rectifiers

The 1N4148 is intended for fast signal switching. The 1N400x and Schottky
1N581x families offer a choice of reverse-voltage ratings at 1 A.

| Symbol | Description | Package |
|---|---|---|
| `1N4148` | Fast Switching 100 V 150 mA | DO-35 |
| `1N4001` | Rectifier 50 V 1 A | DO-41 |
| `1N4002` | Rectifier 100 V 1 A | DO-41 |
| `1N4003` | Rectifier 200 V 1 A | DO-41 |
| `1N4004` | Rectifier 400 V 1 A | DO-41 |
| `1N4005` | Rectifier 600 V 1 A | DO-41 |
| `1N4006` | Rectifier 800 V 1 A | DO-41 |
| `1N4007` | Rectifier 1000 V 1 A | DO-41 |
| `1N5817` | Schottky Rectifier 20 V 1 A | DO-41 |
| `1N5818` | Schottky Rectifier 30 V 1 A | DO-41 |
| `1N5819` | Schottky Rectifier 40 V 1 A | DO-41 |

### Zener diodes

Each row gives the nominal breakdown voltage at the specified test current
and the device power rating.

| Symbol | Description | Package |
|---|---|---|
| `BZX55C2V7` | Zener 2.7 V at 5 mA 500 mW | DO-35 |
| `BZX55C3V6` | Zener 3.6 V at 5 mA 500 mW | DO-35 |
| `BZX55C5V1` | Zener 5.1 V at 5 mA 500 mW | DO-35 |
| `BZX55C6V2` | Zener 6.2 V at 5 mA 500 mW | DO-35 |
| `BZX55C10` | Zener 10 V at 5 mA 500 mW | DO-35 |
| `PDZ12B` | Zener 12 V at 5 mA 400 mW | SOD-323 |
| `1N4742A` | Zener 12 V at 21 mA 1.3 W | DO-41 |
| `BZX55C18` | Zener 18 V at 5 mA 500 mW | DO-35 |
| `BZX55C30` | Zener 30 V at 5 mA 500 mW | DO-35 |
| `BZX55C68` | Zener 68 V at 2.5 mA 500 mW | DO-35 |

### LEDs

These generic models use the listed forward voltages at 20 mA.

| Symbol | Description | Package |
|---|---|---|
| `LED_RED` | Generic Red LED 2.0 V at 20 mA | 5 mm |
| `LED_GREEN` | Generic Green LED 2.2 V at 20 mA | 5 mm |
| `LED_BLUE` | Generic Blue LED 3.1 V at 20 mA | 5 mm |
| `LED_WHITE` | Generic White LED 3.2 V at 20 mA | 5 mm |

## Field-effect transistors

`rayslib-jfet-tht` contains four N-channel depletion-mode JFETs for biasing
and switching exercises. The 2N7000 in `rayslib-mosfet-tht` is an enhancement-mode
MOSFET. The TO-92 pin assignments follow onsemi data sheets. Check the pinout
when substituting another manufacturer's part, especially the 2N3819.

| Symbol | Type | Key characteristics | Pins 1 / 2 / 3 |
|---|---|---|---|
| `2N3819` | JFET | IDSS 2–20 mA, VGS(off) −8 V max | S / G / D |
| `J111` | JFET | IDSS 20 mA min, VGS(off) −3 to −10 V | D / S / G |
| `J112` | JFET | IDSS 5 mA min, VGS(off) −1 to −5 V | D / S / G |
| `J113` | JFET | IDSS 2 mA min, VGS(off) −0.5 to −3 V | D / S / G |
| `2N7000` | MOSFET | N-Channel Enhancement 60 V 200 mA | S / G / D |

## Operational amplifiers

`rayslib-opamp-tht` contains three PDIP-8 devices. The frequencies are typical
gain-bandwidth products. The historical TL072CP model predates the 5.25 MHz
specification for the P package.

| Symbol | Description | Package |
|---|---|---|
| `LM358P` | Dual Low-Power 700 kHz | PDIP-8 |
| `TL072CP` | Dual Low-Noise JFET-Input 5.25 MHz | PDIP-8 |
| `UA741CP` | Single General Purpose 1 MHz | PDIP-8 |

## Potentiometer

`rayslib-passive-tht` provides `R_Potentiometer`, a linear potentiometer with a
horizontal ACP CA9 footprint. The `POTLIN` model exposes total resistance
(`R`), wiper position (`POS`), and contact resistance (`RW`). The symbol
defaults to 10 kΩ with the wiper at the midpoint. Pin 2 is the wiper.

## Shunt references

| Symbol | Library | Description | Package | KiCad pads 1 / 2 / 3 |
|---|---|---|---|---|
| [`TL431ACLP`](https://www.ti.com/product/TL431/part-details/TL431ACLP) | `rayslib-analog-tht` | Adjustable Shunt Regulator 2.495–36 V 100 mA 1% | TO-92 | REF / A / K |
| [`TL431ACDBZR`](https://www.ti.com/product/TL431/part-details/TL431ACDBZR) | `rayslib-analog-smd` | Adjustable Shunt Regulator 2.495–36 V 100 mA 1% | SOT-23 | K / REF / A |

K is the cathode, A the anode and REF the feedback input. The 1% grade
describes initial reference tolerance at 25 °C. The recommended cathode
current range is 1–100 mA, subject to package power limits.

**TO-92 orientation matters.** With the flat face toward you and leads down,
the LP leads read REF, A, K from left to right. TI drawing LP0003A numbers
them 3, 2, 1. KiCad's straight-lead `Package_TO_SOT_THT:TO-92_Inline`
numbers those same positions 1, 2, 3 at 1.27 mm pitch. The symbol uses
KiCad pad numbers. See [TI SLVS543S](https://www.ti.com/lit/ds/symlink/tl431.pdf),
Table 5-1 and the LP package outline. The SOT-23 symbol uses TI DBZ numbers.

For a nominal 5 V shunt, connect A to ground, feed K from 12 V through
680 Ω and use two 10 kΩ resistors from K to REF and REF to A. Take the
output at K. For a 2.495 V reference, remove the divider, keep the feed
resistor and connect REF directly to K. See the
[model notes](../MODEL_SOURCES.md#spicereferenceslib) for simulation limits.

## Timer

`rayslib-analog-tht` provides `NE555P`, a TI bipolar timer in PDIP-8 with a
recommended supply range of 4.5–16 V. Its behavioral model supports astable
oscillators and monostable pulse generators. Start transient simulations with
a supply ramp or a brief low pulse on RESET. The [timer guide](TIMERS.md)
includes a 138 Hz oscillator example, pin mapping, and model limitations.
