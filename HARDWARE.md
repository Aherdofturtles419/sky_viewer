# Hardware Inventory

Gear I own and use for astrophotography and the sky viewer project.
Items marked **TBD** still need filling in.

Observing site: Ohio, about 40.7° N, 81.7° W.

---

## Cameras

### ZWO ASI183MC Pro (main deep-sky camera)
| Spec | Value |
|---|---|
| Type | Cooled, one-shot color (Bayer RGGB) CMOS |
| Sensor | Sony IMX183, 1" format, 13.2 × 8.8 mm |
| Resolution | 5496 × 3672 (20 MP) |
| Pixel size | 2.4 µm |
| Image scale on the refractor | 1.375″/px |
| Field of view on the refractor | about 2.10° × 1.40° |
| Capture software | NINA |

### Nikon Z5 (wide-field / all-sky survey camera)
| Spec | Value |
|---|---|
| Type | Full-frame mirrorless |
| Sensor | 35.9 × 23.9 mm |
| Resolution | 6016 × 4016 (24 MP) |
| Pixel size | 5.95 µm |
| Astro-modified (filter replaced)? | **TBD.** The stock filter blocks much of H-alpha. |
| Triggers reliably from capture software? | **TBD** |

---

## Optics

### Refractor (main imaging scope)
| Spec | Value |
|---|---|
| Make / model | **TBD** |
| Focal length | about 360 mm |
| Aperture / focal ratio | **TBD** |
| Field flattener / reducer | **TBD** |

### Camera lenses for the survey
None chosen yet. Candidates, both stopped down to about f/2.8:

| Lens | Scale on Z5 | Field of view on Z5 | Panels for Dec ≥ -30° (15% overlap) |
|---|---|---|---|
| Nikkor 85 mm f/1.8 | about 14.4″/px | about 23.8° × 16.0° | about 150 |
| Samyang 135 mm f/2 | about 9.1″/px | about 15.2° × 10.1° | about 350 |

---

## Mount

### ZWO AM3
| Spec | Value |
|---|---|
| Type | Harmonic (strain-wave) equatorial/alt-az GoTo mount |
| Payload | about 8 kg without counterweight, about 13 kg with one (per ZWO) |
| Guiding setup (guide scope / camera) | **TBD** |

---

## Filters
| Filter | Size | Notes |
|---|---|---|
| **TBD** | | I've shot both broadband and narrowband, so list any dual-band or narrowband filters here. |

---

## Computer and software
| Item | Value |
|---|---|
| Capture | NINA |
| Plate solving | **TBD** (ASTAP / PixInsight / astrometry.net) |
| Processing | PixInsight (my existing masters are XISF files with OBSGEO site keywords) |
| Panorama stitching (horizon) | Hugin (planned) |
| Capture computer (mini PC / laptop) | **TBD** |

---

## Accessories
| Item | Notes |
|---|---|
| Focuser motor (EAF) | **TBD** |
| Dew heaters | **TBD** |
| Power supply | **TBD** |
| Filter wheel / drawer | **TBD** |

---

## How the derived numbers are worked out

**Image scale** is how much sky one pixel covers:

    scale (arcsec/px) = 206.265 × pixel size (µm) / focal length (mm)

For example, ASI183 on the 360 mm refractor: 206.265 × 2.4 / 360 ≈ 1.375″/px.

**Field of view** along one side of the sensor:

    FOV = 2 × atan(sensor side (mm) / (2 × focal length (mm)))

For example, Z5 with an 85 mm lens, long side: 2 × atan(35.9 / 170) ≈ 23.8°.

---

## Planned / not yet owned
- **DIY GoTo 8" f/6 Dobsonian** (parked side project): stepper motors (NEMA 17/23) with TMC2209/5160 drivers, OnStep controller, a mini PC on the scope, AS5600 absolute encoders, and normally-closed limit switches. A dedicated planetary camera is still to be chosen. Estimated cost is about $1,000 to $1,900.
