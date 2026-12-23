# QIDI X-Max 4 — Complete Sovol Filament JSON Guide (0.2 mm, 0.4 mm, 0.6 mm & 0.8 mm Nozzles)

Covers all 8 Sovol filament lines (excluding PEEK) across 0.4 mm, 0.6 mm, and 0.8 mm nozzles, plus dedicated 0.2 mm profiles strictly for the 6 unfilled/non-abrasive Sovol materials safe to print without clogging or damaging a 0.2 mm nozzle (30 total profiles).

## 0.2 mm Nozzle Safety Matrix (Included vs. Excluded Sovol Filaments)
To prevent severe nozzle clogs, extruder buckling, and rapid bore wear on a **0.2 mm nozzle**:
- **Safe & Included for 0.2 mm:** Basic PLA / PLA+, High-Speed PLA (HS PLA), Matte PLA, Silk PLA / Dual & Tri-Color Silk, PETG / High-Speed PETG, and ABS / ASA (6 Models — 24 Profiles).
- **Excluded from 0.2 mm for Printer Safety:** TPU 95A (high backpressure causes extruder buckling) and Marble / Glow-in-the-Dark / Glitter PLA (stone particulates, glow pigments & glitter flakes jam and erode 0.2 mm tips) (2 Models — 6 Profiles).
- **Excluded Completely:** Sovol PEEK (omitted per request).

## How to Import in QIDI Studio
1. Copy any JSON block below and save it using its listed `.json` filename.
2. Open **QIDI Studio** and go to **File > Import > Import Configs...**.
3. Select one or multiple `.json` files to batch-import them.

---

## 1. Sovol Basic PLA / PLA+
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Leave top lid vented on long prints.

### 0.2 mm Nozzle (`Sovol_PLA_Plus_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Sovol PLA / PLA+ @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "205"
    ],
    "nozzle_temperature_initial_layer": [
        "210"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "4.5"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "80"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`Sovol_PLA_Plus_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Sovol PLA / PLA+ @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "215"
    ],
    "nozzle_temperature_initial_layer": [
        "220"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "20"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "80"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Sovol_PLA_Plus_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Sovol PLA / PLA+ @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "220"
    ],
    "nozzle_temperature_initial_layer": [
        "225"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "26"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "85"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Sovol_PLA_Plus_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Sovol PLA / PLA+ @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "225"
    ],
    "nozzle_temperature_initial_layer": [
        "230"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "30"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "90"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 2. Sovol High-Speed PLA (HS PLA)
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. High-flow formula tuned for SV06 ACE / SV08 speeds up to 25–34 mm³/s.

### 0.2 mm Nozzle (`Sovol_HS_PLA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Sovol High-Speed PLA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "215"
    ],
    "nozzle_temperature_initial_layer": [
        "220"
    ],
    "hot_plate_temp": [
        "60"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "5.5"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "85"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`Sovol_HS_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Sovol High-Speed PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "225"
    ],
    "nozzle_temperature_initial_layer": [
        "230"
    ],
    "hot_plate_temp": [
        "60"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "25"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "85"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Sovol_HS_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Sovol High-Speed PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "230"
    ],
    "nozzle_temperature_initial_layer": [
        "235"
    ],
    "hot_plate_temp": [
        "60"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "30"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "90"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Sovol_HS_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Sovol High-Speed PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "235"
    ],
    "nozzle_temperature_initial_layer": [
        "240"
    ],
    "hot_plate_temp": [
        "60"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "34"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "90"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 3. Sovol Matte PLA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Moderate nozzle temperature keeps the finish flat and non-glossy.

### 0.2 mm Nozzle (`Sovol_Matte_PLA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Sovol Matte PLA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA Matte @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "205"
    ],
    "nozzle_temperature_initial_layer": [
        "210"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "3.5"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "85"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`Sovol_Matte_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Sovol Matte PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA Matte @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "215"
    ],
    "nozzle_temperature_initial_layer": [
        "220"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "16"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "85"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Sovol_Matte_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Sovol Matte PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA Matte @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "220"
    ],
    "nozzle_temperature_initial_layer": [
        "225"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "21"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "90"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Sovol_Matte_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Sovol Matte PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA Matte @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "225"
    ],
    "nozzle_temperature_initial_layer": [
        "230"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "25"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "90"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 4. Sovol Silk PLA / Dual & Tri-Color Silk PLA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Capped volumetric flow preserves mirror-like sheen.

### 0.2 mm Nozzle (`Sovol_Silk_PLA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Sovol Silk PLA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA Silk @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "210"
    ],
    "nozzle_temperature_initial_layer": [
        "215"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "3"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "80"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`Sovol_Silk_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Sovol Silk PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA Silk @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "220"
    ],
    "nozzle_temperature_initial_layer": [
        "225"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "13"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "80"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Sovol_Silk_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Sovol Silk PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA Silk @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "225"
    ],
    "nozzle_temperature_initial_layer": [
        "230"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "17"
    ],
    "filament_retraction_length": [
        "0.7"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "85"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Sovol_Silk_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Sovol Silk PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA Silk @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "230"
    ],
    "nozzle_temperature_initial_layer": [
        "235"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.98"
    ],
    "filament_max_volumetric_speed": [
        "21"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "90"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 5. Sovol PETG / High-Speed PETG
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Cap temperature <=260°C on 0.8 mm to avoid degradation.

### 0.2 mm Nozzle (`Sovol_PETG_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Sovol PETG / HS PETG @Qidi X-Max 4 0.2 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "240"
    ],
    "nozzle_temperature_initial_layer": [
        "245"
    ],
    "hot_plate_temp": [
        "75"
    ],
    "hot_plate_temp_initial_layer": [
        "80"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "3.5"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "20"
    ],
    "fan_max_speed": [
        "45"
    ],
    "close_fan_the_first_x_layers": [
        "3"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`Sovol_PETG_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Sovol PETG / HS PETG @Qidi X-Max 4 0.4 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "245"
    ],
    "nozzle_temperature_initial_layer": [
        "250"
    ],
    "hot_plate_temp": [
        "75"
    ],
    "hot_plate_temp_initial_layer": [
        "80"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "17"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "25"
    ],
    "fan_max_speed": [
        "55"
    ],
    "close_fan_the_first_x_layers": [
        "3"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Sovol_PETG_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Sovol PETG / HS PETG @Qidi X-Max 4 0.6 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "250"
    ],
    "nozzle_temperature_initial_layer": [
        "255"
    ],
    "hot_plate_temp": [
        "75"
    ],
    "hot_plate_temp_initial_layer": [
        "80"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "22"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "30"
    ],
    "fan_max_speed": [
        "60"
    ],
    "close_fan_the_first_x_layers": [
        "3"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Sovol_PETG_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Sovol PETG / HS PETG @Qidi X-Max 4 0.8 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "255"
    ],
    "nozzle_temperature_initial_layer": [
        "260"
    ],
    "hot_plate_temp": [
        "75"
    ],
    "hot_plate_temp_initial_layer": [
        "80"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "25"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "35"
    ],
    "fan_max_speed": [
        "65"
    ],
    "close_fan_the_first_x_layers": [
        "3"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 6. Sovol ABS / ASA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Keep chamber closed at 55–60°C and allow slow cooldown.

### 0.2 mm Nozzle (`Sovol_ABS_ASA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Sovol ABS / ASA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "250"
    ],
    "nozzle_temperature_initial_layer": [
        "255"
    ],
    "hot_plate_temp": [
        "100"
    ],
    "hot_plate_temp_initial_layer": [
        "105"
    ],
    "chamber_temperature": [
        "55"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "3.5"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "15"
    ],
    "close_fan_the_first_x_layers": [
        "4"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`Sovol_ABS_ASA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Sovol ABS / ASA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "260"
    ],
    "nozzle_temperature_initial_layer": [
        "265"
    ],
    "hot_plate_temp": [
        "100"
    ],
    "hot_plate_temp_initial_layer": [
        "105"
    ],
    "chamber_temperature": [
        "55"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "16"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "20"
    ],
    "close_fan_the_first_x_layers": [
        "4"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Sovol_ABS_ASA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Sovol ABS / ASA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "265"
    ],
    "nozzle_temperature_initial_layer": [
        "270"
    ],
    "hot_plate_temp": [
        "100"
    ],
    "hot_plate_temp_initial_layer": [
        "105"
    ],
    "chamber_temperature": [
        "60"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "21"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "20"
    ],
    "close_fan_the_first_x_layers": [
        "4"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Sovol_ABS_ASA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Sovol ABS / ASA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "270"
    ],
    "nozzle_temperature_initial_layer": [
        "275"
    ],
    "hot_plate_temp": [
        "100"
    ],
    "hot_plate_temp_initial_layer": [
        "105"
    ],
    "chamber_temperature": [
        "60"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "25"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "25"
    ],
    "close_fan_the_first_x_layers": [
        "4"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 7. Sovol TPU 95A
> 0.2 mm EXCLUDED (high orifice backpressure buckles flexible TPU in the extruder). Feed from external spool holder.

### 0.4 mm Nozzle (`Sovol_TPU_95A_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Sovol TPU 95A @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "225"
    ],
    "nozzle_temperature_initial_layer": [
        "230"
    ],
    "hot_plate_temp": [
        "50"
    ],
    "hot_plate_temp_initial_layer": [
        "50"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "1.0"
    ],
    "filament_max_volumetric_speed": [
        "5"
    ],
    "filament_retraction_length": [
        "0.9"
    ],
    "filament_retraction_speed": [
        "25"
    ],
    "fan_min_speed": [
        "50"
    ],
    "fan_max_speed": [
        "80"
    ],
    "close_fan_the_first_x_layers": [
        "2"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Sovol_TPU_95A_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Sovol TPU 95A @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "230"
    ],
    "nozzle_temperature_initial_layer": [
        "235"
    ],
    "hot_plate_temp": [
        "50"
    ],
    "hot_plate_temp_initial_layer": [
        "50"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "1.0"
    ],
    "filament_max_volumetric_speed": [
        "8"
    ],
    "filament_retraction_length": [
        "1.0"
    ],
    "filament_retraction_speed": [
        "25"
    ],
    "fan_min_speed": [
        "60"
    ],
    "fan_max_speed": [
        "90"
    ],
    "close_fan_the_first_x_layers": [
        "2"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Sovol_TPU_95A_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Sovol TPU 95A @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "235"
    ],
    "nozzle_temperature_initial_layer": [
        "240"
    ],
    "hot_plate_temp": [
        "50"
    ],
    "hot_plate_temp_initial_layer": [
        "50"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "1.0"
    ],
    "filament_max_volumetric_speed": [
        "11"
    ],
    "filament_retraction_length": [
        "1.2"
    ],
    "filament_retraction_speed": [
        "25"
    ],
    "fan_min_speed": [
        "65"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "2"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 8. Sovol Marble / Glow-in-the-Dark / Glitter PLA
> 0.2 mm EXCLUDED (stone particulates, glow pigments & glitter flakes jam and erode 0.2 mm tips). External spool holder.

### 0.4 mm Nozzle (`Sovol_Particulate_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Sovol Marble / Glow / Glitter PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "215"
    ],
    "nozzle_temperature_initial_layer": [
        "220"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "14"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "85"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Sovol_Particulate_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Sovol Marble / Glow / Glitter PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "220"
    ],
    "nozzle_temperature_initial_layer": [
        "225"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "19"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "85"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Sovol_Particulate_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Sovol Marble / Glow / Glitter PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Sovol"
    ],
    "nozzle_temperature": [
        "225"
    ],
    "nozzle_temperature_initial_layer": [
        "230"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "60"
    ],
    "chamber_temperature": [
        "0"
    ],
    "activate_chamber_temp_control": [
        "0"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "23"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "90"
    ],
    "fan_max_speed": [
        "100"
    ],
    "close_fan_the_first_x_layers": [
        "1"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```
