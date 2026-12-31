# AM8 toolhead: Ender 3 24 V hotend and CR Touch

Printed parts for an AM8 frame (Anet A8 parts) with a Creality Ender 3 24 V hotend (CY3016) and a CR Touch (ALt04).

## Credits

The carriage and tensioner are from **[Integrated Modular Carriage for AM8 or Anet A8 and V6/BLTouch](https://www.printables.com/model/189311-integrated-modular-carriage-for-am8-or-anet-a8-and)** by **salfter** (Printables; also [Thingiverse 4215897](https://www.thingiverse.com/thing:4215897)), licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

The original design credits:

- LM8UU bearing housing: aeropic (2017).
- GT2 belt tooth profile: modelled after [Thingiverse 2849925](https://www.thingiverse.com/thing:2849925).

Download the original package from Printables for the OpenSCAD sources and the parts not stored here.

## Files

| File | Origin | Changes |
| --- | --- | --- |
| `carriage_plate.stl` | salfter, unmodified | none |
| `tensioner.stl` | salfter, unmodified | none |
| `carriage_plate_crtouch.stl` | modified from `carriage_plate.stl` | CR Touch socket slot, 3.4 mm probe screw holes, gussets under the probe ears, 15.6 mm teardrop bearing bores with a thicker roof |
| `tensioner_fitted.stl` | modified from `tensioner.stl` | narrower dovetail groove so that it stays on the rail |
| `bore_test.stl` | slice of `carriage_plate_crtouch.stl` | test piece for the bearing fit |
| `front_plate.stl` | new, fits salfter's carriage | replaces the V6 hotend plate and clamp |

## Status

- `carriage_plate_crtouch.stl` (PETG): bearings fit. The CR Touch has not been fitted yet.
- `tensioner_fitted.stl` (PLA): fits.
- `front_plate.stl`: hole alignment checked on a PLA print. The hotend has not been mounted yet.

## Hardware

- Front plate to carriage: 4 x M3x8 and nuts.
- Heatsink to front plate: 2 x M3x20 (heatsink 12.13 mm thick).
- Tensioner: M3x35 and nut.
- X rods: 46 mm centre to centre.

## Rebuilding

The scripts need `numpy` and `manifold3d`.

```sh
python3 modify_carriage.py carriage_plate.stl carriage_plate_crtouch.stl
python3 fit_tensioner.py tensioner.stl tensioner_fitted.stl
python3 front_plate.py front_plate.stl
python3 bore_test.py carriage_plate_crtouch.stl bore_test.stl
```

## Other printed models (not stored here)

- [Spool holder for AM8 and other 2040 frames](https://www.thingiverse.com/thing:2799078) by Tijnv, Creative Commons Attribution.
- [MEAN WELL LRS-350-24 PSU mount](https://www.printables.com/model/123413-mean-well-lrs-350-24-psu-mount) by trajesus, CC BY-NC 4.0.

## Licence

The files in this directory are licensed [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).
