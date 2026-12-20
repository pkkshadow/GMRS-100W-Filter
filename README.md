# GMRS 100 W TX/RX Filter

A one-board filter for GMRS (462–468 MHz) that handles **transmit power up to 100 W** and also cleans up receive for an SDR.
It's a 5th-order high-pass section followed by a 7th-order low-pass section with two harmonic notches. The board is 2-layer FR4, 92 × 30 mm, with edge-launch SMA connectors on each end.

![Simulated response](docs/GMRS_BPF_response.png)

![PCB top](docs/GMRS_BPF_pcb_top.png)

J1 goes to the antenna and J2 goes to the radio, amp or SDR. The filter is symmetric, so either direction works.

## Simulated performance
Assumes 16 AWG air coils (Q ≈ 250) and high-Q 1111 RF caps.

| Band | Result |
|---|---|
| GMRS 462.55–467.725 MHz | **~0.22 dB loss**, return loss better than 40 dB |
| Passband (< 1 dB) | ~380–600 MHz |
| FM broadcast 88–108 MHz | −73 to −82 dB |
| VHF 136–175 MHz | −52 to −64 dB |
| 700 / 850 MHz | about −19 / −47 dB |
| 2nd harmonic 925–935 MHz | −67 dB or better (notch ~925 MHz) |
| 3rd harmonic 1390–1405 MHz | about −67 dB (notch ~1.47 GHz) |
| Heat at 100 W | ~5 W total; hottest coil ~1 W |

These are simulated numbers. On a real board, coupling between the coils will likely limit the deep stopband to about −50 to −60 dB.
It does **not** block 70 cm ham (420–450) or UHF TV (470+). Blocking those at 100 W would take a cavity filter.

## Schematic

```
J1 ─┬─ C1 ──┬── C2 ──┬── C3 ── L3 ──┬── L4 ──┬── L5 ──┬── J2
    │       L1       L2             C4   ║C5  C6   ║C7  C8
   GND      ┴        ┴              ┴         ┴         ┴
          (high-pass)             (low-pass, C5/C7 across L4/L5 = notches)
```

| Ref | Value | Part |
|---|---|---|
| C1 | 4.0 pF ±0.1 pF | Murata GQM22M5C2H4R0BB01L |
| C2 | 2.0 pF ±0.1 pF | Murata GQM22M5C2H2R0BB01L |
| C3 | 4.7 pF ±0.25 pF | Murata GQM22M5C2H4R7CB01L |
| C4 | 15 pF 5% | Murata GQM22M5C2H150JB01L |
| C5 | 1.1 pF ±0.1 pF | Murata GQM22M5C2H1R1BB01L (sits under L4) |
| C6 | 16 pF 5% | Murata GQM22M5C2H160JB01L |
| C7 | 3.4 pF ±0.25 pF | Murata GQM22M5C2H3R4CB01L (sits under L5) |
| C8 | 6.5 pF ±0.25 pF | Murata GQM22M5C2H6R5CB01L |
| J1, J2 | SMA end launch, 0.062" | Amphenol RF 132289 (Mouser 523-132289) |
| L1–L5 | air coils | 16 AWG solid copper, see the coil table |

All caps are 1111-size (2.8 × 2.8 mm), 500 V, C0G high-Q RF parts. ATC 100B / KYOCERA AVX 100B are drop-in upgrades that cost about 4× more.
**Don't use ordinary 0603/0805 caps.** At 100 W the filter sees about 230 V peak, more with a bad SWR.
See `BOM_Mouser.csv` for a list you can upload to Mouser's BOM tool.

## Coils
Use 16 AWG (1.29 mm) solid copper. Bare, tinned or enameled all work; scrape enamel off the ends. Space the turns about one wire diameter apart. Mount each coil 2–3 mm above the board.

| Ref | Target | Starting point | Hole spacing |
|---|---|---|---|
| L1 | 26 nH | 2.5 turns on a 3/16" (4.76 mm) drill shank | 7.62 mm |
| L2 | 20.6 nH | 2 turns on 3/16" | 7.62 mm |
| L3 | 6.9 nH | 1.5 turns on 1/8" (3.18 mm), slightly stretched | 5.08 mm |
| L4 | 10.1 nH | 1.5 turns on 3/16", spread | 7.62 mm |
| L5 | 8.8 nH | 1.5 turns on 1/8" | 7.62 mm |

Squeezing turns together raises inductance and lowers frequency. Spreading them lowers inductance and raises frequency.

## Coil winding forms (3D printed)
`print/` has two winding forms. Each has a spiral groove that sets the turn spacing for 16 AWG wire (2.58 mm pitch, one wire-width gap).

| File | Coil inside diameter | Use for |
|---|---|---|
| `CoilForm_3-16in_L1_L2_L4.stl` | 4.76 mm (3/16") | L1, L2, L4 |
| `CoilForm_1-8in_L3_L5.stl` | 3.18 mm (1/8") | L3, L5 |

**Printing:** stand the form up with the hex end on the bed. Use PETG or PLA at 0.12–0.16 mm layers, 100% infill, and a brim.
The holes and the groove are drawn 0.3 mm oversize, to make up for FDM printing holes undersized. The bores are 2.3 mm and 1.9 mm, the anchor hole is 1.9 mm, and the groove is 1.75 mm wide. If your printer already prints holes to size, scale those back.
**Stiffener:** slide a steel pin through the center hole. A 5/64" drill bit fits the 3/16" form and a 1/16" bit fits the 1/8" form. Otherwise the plastic can twist while you wind.

**Winding:**
1. Clamp the hex end in a vise or drill chuck.
2. Bend about 3 mm of the wire end 90° and push it into the small hole in the flange.
3. Wind along the groove for the number of turns in the coil table.
4. Unscrew the coil off the tip and clip the anchored end.
5. Bend the leads down to match the PCB hole spacing.

## Build
1. Solder C5 and C7 first, because they sit between the L4/L5 holes under the coils.
2. Solder the rest of the caps.
3. Solder the SMA connectors, with prongs soldered on both sides of the board.
4. Wind and fit the coils. L1/L2 are shunt coils with their axis across the RF line; L3–L5 are series coils with their axis along it.

## Tuning (VNA, e.g. a NanoVNA)
| Adjust | To move |
|---|---|
| L1, L2 | the low edge (~380 MHz) |
| L3 | the high edge (~600 MHz) |
| L5 | the 2nd-harmonic notch (~925 MHz) |
| L4 | the upper notch (~1.47 GHz) |

The goal is S11 better than −20 dB across 462–468 MHz.
For the power test, start at about 5 W and step up. Check coil temperature after a 3-minute key-down at each step.

## PCB
- Board: 2-layer FR4, **1.6 mm** (needed for the edge SMAs). 2 oz copper is preferred.
- Layout: the RF line is 3 mm wide on top, both layers are poured ground, and stitching vias sit on a 4 mm grid.
- Clearance: there's at least 1 mm from the RF line to ground (`GMRS_BPF.kicad_dru`).
- Checks (KiCad 10): DRC 0 errors, ERC 0, schematic-to-board parity 0. 4 silkscreen warnings are expected, from the L4/L5 outlines sitting over C5/C7.

## Ordering PCBs (no KiCad needed)
Download [`fab/GMRS_BPF_gerbers_rev_A.zip`](fab/GMRS_BPF_gerbers_rev_A.zip) and upload it as-is to JLCPCB, PCBWay, OSH Park, etc.
The zip holds the Gerbers plus the Excellon drill file.

| Setting | Value |
|---|---|
| Layers | 2 |
| Size | 92 × 30 mm |
| Thickness | **1.6 mm** (required for the edge-launch SMAs) |
| Copper | 1 oz works; 2 oz preferred |
| Min trace / space | 3 mm / 1 mm (any fab can do this) |
| Holes | 0.4 mm vias, 1.5 mm coil holes |
| Finish | HASL or ENIG |

## Legal note
For GMRS mobile/base stations, transmitter output is limited to 50 W (47 CFR 95.1767). The 100 W rating is design margin.

## Files
- `GMRS_BPF.kicad_pro / .kicad_sch / .kicad_pcb`: the KiCad 10 project
- `GMRS_BPF.pretty/`: custom footprints (1111 cap, air coils)
- `GMRS_BPF.kicad_dru`: custom design rules
- `BOM_Mouser.csv`: parts list for Mouser
- `fab/GMRS_BPF_gerbers_rev_A.zip`: Gerbers and drill file, ready to order
- `print/`: 3D-printable coil winding forms (STL)
- `sim/gmrs_filter_sim.py`: circuit simulation (response, plus voltage, current and heat per part at 100 W)

The design was optimized in Python (ABCD-matrix ladder sim with finite component Q), with values snapped to parts in stock at Mouser in Dec 2026.

## License

The original filter design, simulation code and documentation are licensed under [MITNC-1.0](LICENSE). Third-party library assets retain their own licenses.
