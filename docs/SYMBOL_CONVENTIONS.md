# Symbol descriptions and keywords

Use these conventions for every new or updated library symbol. All field text
is English. The description summarizes the physical component; simulation
provenance and limitations belong in [MODEL_SOURCES.md](../MODEL_SOURCES.md).

## Description

Use one short line in this order:

```text
Type/function key values, package (optional pinout note)
```

Use the compact style of the original library: capitalize descriptive words,
keep informative terms such as NPN, JFET-Input, and LED, and
separate the package with a comma. Do not repeat the part number from `Value`.
Omit generic family names such as `Diode` and `Transistor` when the library
already identifies the family. Keep those terms in `ki_keywords` for searches.

| Family | Content and example |
|---|---|
| BJT | Polarity, function, voltage, current and gain range: `NPN General Purpose 40V 200mA hFE 100–300, TO-92` |
| BJT gain selection | Add the range for A/B/C variants: `NPN General Purpose 45V 100mA hFE 200–450, SOT-23` |
| JFET | Channel, mode, voltage rating, maximum drain current if specified, IDSS and cutoff voltage: `N-Channel Depletion VDG 35V IDSS 2mA min VGS(off) -0.5 to -3V, TO-92` |
| MOSFET | Channel, operating mode, voltage and current: `N-Channel Enhancement 60V 200mA, TO-92` |
| Rectifier | Voltage and current: `Rectifier 1000V 1A, DO-41` |
| Schottky rectifier | Voltage and current: `Schottky Rectifier 40V 1A, DO-41` |
| Schottky signal diode | Voltage and current: `Schottky 30V 200mA, SOT-23` |
| Switching diode | Voltage and current: `Fast Switching 100V 150mA, DO-35` |
| Zener | Voltage, test current and power: `Zener 12V at 21mA 1.3W, DO-41` |
| LED | Color, forward voltage and test current: `Generic Red LED 2.0V at 20mA, 5mm` |
| Operational amplifier | Channels, function and bandwidth: `Dual Low-Power 700kHz, PDIP-8` |
| Timer | Technology, function and recommended supply range: `Bipolar Precision Timer 4.5–16V, PDIP-8` |
| Adjustable shunt | Function, nominal reference to maximum cathode voltage, maximum recommended cathode current and initial tolerance: `Adjustable Shunt Regulator 2.495–36V 100mA 1%, TO-92` |
| Potentiometer | Taper and mounting: `Linear Potentiometer, Horizontal THT` |

### Multi-diode packages

Start with `Dual`, `Triple` or `Quad`, then give the diode type, internal connection,
per-diode voltage and current, and package. Use `Common Anode`, `Common Cathode`,
`Series`, `Independent` or `Two Series Pairs` for the connection. A single diode needs no count
or connection label. These examples illustrate the format for new symbols.

| Example | Description |
|---|---|
| BAT54A | `Dual Schottky Common Anode 30V 200mA, SOT-23` |
| BAT54C | `Dual Schottky Common Cathode 30V 200mA, SOT-23` |
| BAT54S | `Dual Schottky Series 30V 200mA, SOT-23` |
| BAT54VV | `Triple Schottky Independent 30V 200mA, SOT666` |
| BAS16VV | `Triple Fast Switching Independent 100V 200mA, SOT666` |
| BAV99S | `Quad Fast Switching Two Series Pairs 100V 200mA, SOT363-3` |
| BAV199 | `Dual Low-Leakage Series 85V 160mA, SOT-23` |

Use the selected data sheet's package designation. Check loading conditions
before applying a per-diode rating to several conducting channels. For example,
the [BAS16VV data sheet](https://assets.nexperia.com/documents/data-sheet/BAS16VV.pdf)
specifies 200 mA with a single diode loaded. Keep the connection in the search
keywords too, for example `diode Schottky dual common-cathode SOT-23 SMD`.

### Values and notation

- In descriptions, join numbers and units: `40V`, `200mA`, `700kHz`, `5mm`.
  Use a decimal point and an en dash for gain ranges, such as `200–450`.
  Explanatory documentation may use spaces between values and units.
- Omit parameter labels such as `VCEO`, `IF(AV)`, `VZ`, and `GBW` from the
  short description. Their meaning follows the family conventions below.
- BJT voltage/current values summarize collector-emitter voltage and collector
  current ratings. MOSFET values summarize drain-source voltage and drain
  current ratings. Use positive magnitudes for PNP rating summaries.
- For rectifiers use repetitive peak reverse voltage and average forward
  current. For signal diodes use repetitive peak reverse voltage and average
  forward current where specified. If the data sheet gives only reverse
  voltage and continuous forward current, use those ratings. Exclude surge
  and repetitive peak forward currents.
- Keep the test current for every Zener: `Zener <voltage> at <current> <power>,
  <package>`. Use nominal voltage; leave tolerance and min/max limits in the
  data sheet. Power ratings depend on the stated thermal conditions.
- Include power primarily for Zener diodes. Omit it from BJT descriptions to
  keep them short and avoid mixing ambient- and case-temperature ratings.
- Include the data-sheet DC gain range as `hFE <min>–<max>` for both THT and
  SMD BJTs. Use limits from one specified test point and the exact gain grade,
  where applicable. If only a minimum is specified, use `hFE <value> min`.
  Do not substitute the model's BF value or small-signal gain for DC gain.
  Record the selected test conditions below rather than in the description.
- In MOSFET libraries, follow `N-Channel` or `P-Channel` with `Enhancement`
  or `Depletion`. Keep `MOSFET` in the search keywords.
- In operational amplifier libraries, omit `Op-Amp` from the description.
  Keep input technology such as `JFET-Input` and include `opamp` in the keywords.
- Op-amp bandwidth values are typical gain-bandwidth products. Generic LED
  voltages are nominal model targets at the stated current, not manufacturer
  guarantees. Keep `Generic` for LEDs that have no selected manufacturer.
- For JFETs, retain the labels `VDS` or `VDG`, `ID`, `IDSS`, and `VGS(off)`.
  IDSS is the drain current at VGS = 0, not the maximum drain-current rating.
  Include `ID <value> max` only when the data sheet specifies that rating.
  Use `min` for a one-sided IDSS limit and signed values for cutoff voltage;
  separate negative range endpoints with `to` for readability.
- Do not include simulation defaults as
  fixed hardware ratings for adjustable components such as potentiometers.

### BJT gain reference conditions

These ranges apply at the listed bias point, not over all currents and
temperatures. Current and voltage below are magnitudes, including for PNP
devices; consult the linked data sheets for temperature and pulse conditions.
Unsuffixed symbols use the standard range, not a narrower selected gain grade.

| Device and data sheet | hFE range | Collector current | Collector-emitter voltage |
|---|---|---|---|
| [2N3904](https://www.onsemi.com/download/data-sheet/pdf/2n3904-d.pdf) | 100–300 | 10 mA | 1 V |
| [2N3906](https://www.onsemi.com/download/data-sheet/pdf/2n3906-d.pdf) | 100–300 | 10 mA | 1 V |
| [2N5401](https://www.onsemi.com/download/data-sheet/pdf/2n5401-d.pdf) | 60–240 | 10 mA | 5 V |
| [2N5551](https://www.onsemi.com/pdf/datasheet/2n5551t-d.pdf) | 80–250 | 10 mA | 5 V |
| [BD175](https://www.onsemi.com/download/data-sheet/pdf/bd179-fcs-d.pdf) | 40–250 | 150 mA | 2 V |
| [BD176](https://www.onsemi.com/download/data-sheet/pdf/bd176-d.pdf) | 40–250 | 150 mA | 2 V |
| [BD139](https://www.onsemi.com/download/data-sheet/pdf/bd139-d.pdf) | 40–250 | 150 mA | 2 V |
| [BD140](https://www.onsemi.com/download/data-sheet/pdf/bd140-d.pdf) | 40–250 | 150 mA | 2 V |
| [BC847 A/B/C](https://assets.nexperia.com/documents/data-sheet/BC847X_SER.pdf) | A: 110–220; B: 200–450; C: 420–800 | 2 mA | 5 V |
| [BC857 A/B/C](https://assets.nexperia.com/documents/data-sheet/BC856_BC857_BC858.pdf) | A: 125–250; B: 220–475; C: 420–800 | 2 mA | 5 V |

### Multi-transistor packages

Use one symbol with separate units for each physical package. Keep the part
number as `Value`; do not add layout variants such as `_Pair` or `_Array`.
Units share their reference, footprint and package SPICE model. Optional visual
outlines belong in the schematic. Keep physical pin numbers and unit assignments
fixed, including when polarities differ.

Describe dual polarity as `NPN/NPN`, `PNP/PNP` or `NPN/PNP`. Use `Matched Pair`
only when matching is specified by the manufacturer, `Complementary` for mixed
polarities, and `Dual General Purpose` for ordinary same-polarity pairs. For
example: `NPN/NPN Matched Pair 45V 100mA hFE 200–450, SOT457`.
Document thermal-model limitations separately from the physical description.
See [SMD BJT reference conditions](BJT_ARRAYS.md) for the new package entries.

### JFET reference conditions

- [onsemi 2N3819](https://www.onsemi.com/download/data-sheet/pdf/2n3819-d.pdf)
  specifies VDS = 25 V and ID = 100 mA as maximum ratings. IDSS is 2–20 mA
  at VDS = 15 V, VGS = 0. VGS(off) is listed as -8 V in the maximum column,
  measured at VDS = 15 V and ID = 10 nA, with no minimum specified.
  The description's `-8V max` follows this data-sheet convention: it is the
  maximum required negative cutoff-voltage magnitude, not a typical value.
  Electrical characteristics apply at TA = 25 degrees C.
- [onsemi J111/J112/J113](https://www.onsemi.com/download/data-sheet/pdf/mmbfj113-d.pdf)
  specifies VDG = 35 V, with no separate maximum VDS or ID rating.
  Do not relabel VDG as VDS or use forward gate current as maximum drain current.
  IDSS minima are 20, 5 and 2 mA respectively, at VDS = 15 V and VGS = 0
  (pulse width at most 300 us, duty cycle at most 2%). VGS(off) ranges are
  -3 to -10 V, -1 to -5 V and -0.5 to -3 V respectively, measured at
  VDS = 5 V and ID = 1 uA. Electrical characteristics apply at TJ = 25 degrees C.

### Package and pinout

Use familiar package names such as `TO-92`, `TO-126`, `SOT-23`, `DO-35`, `DO-41`,
`SOD-323`, and `PDIP-8`. Describe size or mounting style for generic components
without a standard package code. The `Footprint` field holds the exact land pattern.

If a manufacturer pinout note is needed, append it after the package,
for example `TO-92 (onsemi S-G-D)` for 2N3819.
The terminal sequence denotes physical pin numbers 1, 2, and 3, respectively.
Full FET pin assignments remain in `MODEL_SOURCES.md` and `Sim.Pins`.
Do not change pin numbers, footprints, or simulation mappings during wording edits.

## Search keywords

Use space-separated terms in this order: family, technology or polarity,
function or useful selection, package, mounting style. Keep acronyms uppercase
and ordinary words lowercase. Examples:

```text
transistor BJT NPN general-purpose amplifier switch TO-92 THT
transistor JFET N-channel depletion analog-switch TO-92 THT
diode Zener voltage-regulator DO-35 THT
amplifier opamp dual low-power single-supply PDIP-8 THT
```

Include meaningful distinctions such as `gain-group-A` and LED color. Do not
copy the entire description, numeric ratings, or part number into the keywords.
`5mm` is a compact size keyword for the generic LED package.

## Data sheets and model documentation

Prefer a direct manufacturer data-sheet URL in `Datasheet`. A family data sheet
is appropriate when it covers the exact variant and package. Leave the field
empty for generic components without a selected manufacturer's data sheet.

Check numerical values against the selected variant, not another member of the
family. Record model origin, calibration points, and omissions in
`MODEL_SOURCES.md`; do not add `generic educational SPICE model` to individual
physical-device descriptions. A data-sheet link does not imply the bundled
model was supplied by that manufacturer or reproduces every rating.

The October 2026 metadata review used the linked manufacturer data sheets.
These details are important when maintaining the descriptions:

- [Vishay BZX55, Rev. 2.0](https://www.vishay.com/docs/85604/bzx55.pdf) gives
  explicit voltage ranges. BZX55C30 is specified at 5 mA and BZX55C68 at 2.5 mA;
  the previous descriptions listed 2 mA and 1 mA. Other included BZX55 parts
  use 5 mA. Power ratings require the stated lead-temperature conditions.
- [Nexperia PDZ-B, Rev. 5](https://assets.nexperia.com/documents/data-sheet/PDZ-B_SER.pdf)
  specifies PDZ12B as 11.74 to 12.24 V at 5 mA. The compact description uses
  its nominal 12V designation and retains the 5mA test current; it does not
  claim a symmetric tolerance.
- [Nexperia BC847](https://assets.nexperia.com/documents/data-sheet/BC847X_SER.pdf)
  and [BC857](https://assets.nexperia.com/documents/data-sheet/BC856_BC857_BC858.pdf)
  define the A/B/C gain ranges at 2 mA collector-current magnitude and 5 V
  collector-emitter-voltage magnitude. They are not the model's `BF` values.
- [TI TL07xx, Rev. W](https://www.ti.com/lit/ds/symlink/tl072.pdf), section 5.8,
  lists 5.25 MHz typical GBW for TL072C in the P package. Its 3 MHz row applies
  to NS/PS packages and TL07xM devices. The bundled historical model is unchanged.
- [TI LM358](https://www.ti.com/lit/ds/symlink/lm358.pdf) lists 700 kHz for the
  original LM358, distinct from LM358B variants.
  [TI UA741 product data](https://www.ti.com/product/UA741) lists 1 MHz typical GBW.

## Review an update

The validator checks the single-line format, spacing, package separator,
part-number repetition, simulation terminology, BJT gain notation, MOSFET
mode, redundant op-amp labels, and diode description patterns.
Review the actual values, package, and internal
connections against the data sheet by hand.

Compare description values with the linked data sheet and verify the package
matches the existing symbol. For metadata-only changes, check that the diff is
limited to `Description`, `ki_keywords`, and any intended `Datasheet` updates.
Run `python tools/validate_library.py` and `git diff --check`. Simulation tests
are needed when models or simulation mappings change, rather than for wording
alone. Do not update release versions or indexes during a metadata cleanup;
regenerate the package and indexes together when preparing the next release.
