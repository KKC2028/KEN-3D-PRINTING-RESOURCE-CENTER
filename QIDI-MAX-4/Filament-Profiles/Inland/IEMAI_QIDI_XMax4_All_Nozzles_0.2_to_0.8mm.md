# QIDI X-Max 4 — Complete IEMAI Filament JSON Guide (0.2 mm, 0.4 mm, 0.6 mm & 0.8 mm Nozzles)

Covers all 15 IEMAI filament lines (excluding PEEK/PEKK) across 0.4 mm, 0.6 mm, and 0.8 mm nozzles, plus dedicated 0.2 mm profiles strictly for the 8 unfilled/non-abrasive IEMAI materials safe to print without clogging or damaging a 0.2 mm nozzle (53 total profiles).

## 0.2 mm Nozzle Safety Matrix (Included vs. Excluded IEMAI Filaments)
To prevent severe nozzle clogs, extruder buckling, and rapid bore wear on a **0.2 mm nozzle**:
- **Safe & Included for 0.2 mm:** PLA / Rainbow PLA, PETG / Clear & Gradient High-Speed PETG, ABS / ESD-ABS, ASA, PC, PA12 Nylon, PP, and PEI 1010 / PEI 9085 / PPSU (8 Models — 32 Profiles).
- **Excluded from 0.2 mm for Printer Safety:** TPU 95A (high backpressure causes extruder buckling), Glow / Glitter PETG (particulates jam and erode 0.2 mm tips), CF-PLA, CF-PETG / GF-PETG, CF-ABS / CF-ASA, CF-PC / CF-PPS, and CF-PA12 / GF-PA12 / CF-PA6 (20% carbon/glass fibers bridge, clog, and abrade 0.2 mm orifices) (7 Models — 21 Profiles).
- **Excluded Completely:** IEMAI PEEK / PEKK (omitted per request).

## How to Import in QIDI Studio
1. Copy any JSON block below and save it using its listed `.json` filename.
2. Open **QIDI Studio** and go to **File > Import > Import Configs...**.
3. Select one or multiple `.json` files to batch-import them.

---

## 1. IEMAI PLA / Rainbow PLA (High-Speed)
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Leave top lid vented on long prints.

### 0.2 mm Nozzle (`IEMAI_PLA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PLA / Rainbow PLA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "IEMAI"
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

### 0.4 mm Nozzle (`IEMAI_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PLA / Rainbow PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "22"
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

### 0.6 mm Nozzle (`IEMAI_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PLA / Rainbow PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "28"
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

### 0.8 mm Nozzle (`IEMAI_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PLA / Rainbow PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "32"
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

## 2. IEMAI PETG / Clear & Gradient High-Speed PETG
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Cap temperature <=260°C on 0.8 mm to avoid degradation.

### 0.2 mm Nozzle (`IEMAI_PETG_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PETG / Clear PETG @Qidi X-Max 4 0.2 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "IEMAI"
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

### 0.4 mm Nozzle (`IEMAI_PETG_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PETG / Clear PETG @Qidi X-Max 4 0.4 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "18"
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

### 0.6 mm Nozzle (`IEMAI_PETG_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PETG / Clear PETG @Qidi X-Max 4 0.6 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "23"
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

### 0.8 mm Nozzle (`IEMAI_PETG_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PETG / Clear PETG @Qidi X-Max 4 0.8 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "26"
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

## 3. IEMAI ABS / ESD-ABS
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Keep chamber closed at 55–60°C and allow slow cooldown.

### 0.2 mm Nozzle (`IEMAI_ABS_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "IEMAI ABS / ESD-ABS @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "245"
    ],
    "nozzle_temperature_initial_layer": [
        "250"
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

### 0.4 mm Nozzle (`IEMAI_ABS_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI ABS / ESD-ABS @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "255"
    ],
    "nozzle_temperature_initial_layer": [
        "260"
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

### 0.6 mm Nozzle (`IEMAI_ABS_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI ABS / ESD-ABS @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "22"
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

### 0.8 mm Nozzle (`IEMAI_ABS_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI ABS / ESD-ABS @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "26"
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

## 4. IEMAI ASA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Preheat chamber 10–15 min for large outdoor parts.

### 0.2 mm Nozzle (`IEMAI_ASA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "IEMAI ASA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "255"
    ],
    "nozzle_temperature_initial_layer": [
        "260"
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

### 0.4 mm Nozzle (`IEMAI_ASA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI ASA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "17"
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

### 0.6 mm Nozzle (`IEMAI_ASA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI ASA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "22"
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

### 0.8 mm Nozzle (`IEMAI_ASA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI ASA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "275"
    ],
    "nozzle_temperature_initial_layer": [
        "280"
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
        "26"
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

## 5. IEMAI PC (Polycarbonate)
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles (unfilled). Dry 75°C 6h; apply PVA glue stick/Magigoo PC as release agent.

### 0.2 mm Nozzle (`IEMAI_PC_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PC @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "265"
    ],
    "nozzle_temperature_initial_layer": [
        "270"
    ],
    "hot_plate_temp": [
        "105"
    ],
    "hot_plate_temp_initial_layer": [
        "110"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "3"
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
        "10"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`IEMAI_PC_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PC @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "275"
    ],
    "nozzle_temperature_initial_layer": [
        "280"
    ],
    "hot_plate_temp": [
        "105"
    ],
    "hot_plate_temp_initial_layer": [
        "110"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.96"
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
        "0"
    ],
    "fan_max_speed": [
        "15"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`IEMAI_PC_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PC @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "280"
    ],
    "nozzle_temperature_initial_layer": [
        "285"
    ],
    "hot_plate_temp": [
        "105"
    ],
    "hot_plate_temp_initial_layer": [
        "110"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "18"
    ],
    "filament_retraction_length": [
        "0.6"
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
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`IEMAI_PC_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PC @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "285"
    ],
    "nozzle_temperature_initial_layer": [
        "290"
    ],
    "hot_plate_temp": [
        "105"
    ],
    "hot_plate_temp_initial_layer": [
        "110"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "22"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "20"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 6. IEMAI PA12 (Unfilled Nylon)
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles (unfilled). Dry 80°C 8h; use PVA glue stick/Magigoo PA.

### 0.2 mm Nozzle (`IEMAI_PA12_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PA12 Nylon @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "260"
    ],
    "nozzle_temperature_initial_layer": [
        "265"
    ],
    "hot_plate_temp": [
        "85"
    ],
    "hot_plate_temp_initial_layer": [
        "90"
    ],
    "chamber_temperature": [
        "55"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "2.5"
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
        "10"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`IEMAI_PA12_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PA12 Nylon @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "275"
    ],
    "nozzle_temperature_initial_layer": [
        "280"
    ],
    "hot_plate_temp": [
        "85"
    ],
    "hot_plate_temp_initial_layer": [
        "90"
    ],
    "chamber_temperature": [
        "55"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "10"
    ],
    "filament_retraction_length": [
        "0.5"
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
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`IEMAI_PA12_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PA12 Nylon @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "280"
    ],
    "nozzle_temperature_initial_layer": [
        "285"
    ],
    "hot_plate_temp": [
        "85"
    ],
    "hot_plate_temp_initial_layer": [
        "90"
    ],
    "chamber_temperature": [
        "55"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "14"
    ],
    "filament_retraction_length": [
        "0.6"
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
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`IEMAI_PA12_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PA12 Nylon @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "285"
    ],
    "nozzle_temperature_initial_layer": [
        "290"
    ],
    "hot_plate_temp": [
        "85"
    ],
    "hot_plate_temp_initial_layer": [
        "90"
    ],
    "chamber_temperature": [
        "55"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "18"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "20"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 7. IEMAI PP (Polypropylene)
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles (unfilled). Use PP packing tape or Magigoo PP on build plate.

### 0.2 mm Nozzle (`IEMAI_PP_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PP @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PP"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "230"
    ],
    "nozzle_temperature_initial_layer": [
        "235"
    ],
    "hot_plate_temp": [
        "70"
    ],
    "hot_plate_temp_initial_layer": [
        "75"
    ],
    "chamber_temperature": [
        "45"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.97"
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
        "20"
    ],
    "fan_max_speed": [
        "50"
    ],
    "close_fan_the_first_x_layers": [
        "3"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`IEMAI_PP_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PP @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PP"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "240"
    ],
    "nozzle_temperature_initial_layer": [
        "245"
    ],
    "hot_plate_temp": [
        "70"
    ],
    "hot_plate_temp_initial_layer": [
        "75"
    ],
    "chamber_temperature": [
        "45"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "12"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "20"
    ],
    "fan_max_speed": [
        "50"
    ],
    "close_fan_the_first_x_layers": [
        "3"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`IEMAI_PP_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PP @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PP"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "245"
    ],
    "nozzle_temperature_initial_layer": [
        "250"
    ],
    "hot_plate_temp": [
        "70"
    ],
    "hot_plate_temp_initial_layer": [
        "75"
    ],
    "chamber_temperature": [
        "45"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "16"
    ],
    "filament_retraction_length": [
        "0.7"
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
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`IEMAI_PP_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PP @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PP"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "250"
    ],
    "nozzle_temperature_initial_layer": [
        "255"
    ],
    "hot_plate_temp": [
        "70"
    ],
    "hot_plate_temp_initial_layer": [
        "75"
    ],
    "chamber_temperature": [
        "45"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.97"
    ],
    "filament_max_volumetric_speed": [
        "20"
    ],
    "filament_retraction_length": [
        "0.9"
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
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 8. IEMAI PEI 1010 / PEI 9085 / PPSU (High-Temp Engineering)
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles (unfilled). Capped at 365°C for Max 4 370°C hotend; dry 110°C 6h.

### 0.2 mm Nozzle (`IEMAI_PEI_PPSU_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PEI 1010 / PEI 9085 / PPSU @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PEI"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "350"
    ],
    "nozzle_temperature_initial_layer": [
        "355"
    ],
    "hot_plate_temp": [
        "110"
    ],
    "hot_plate_temp_initial_layer": [
        "110"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "2"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "25"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "10"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`IEMAI_PEI_PPSU_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PEI 1010 / PEI 9085 / PPSU @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PEI"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "360"
    ],
    "nozzle_temperature_initial_layer": [
        "365"
    ],
    "hot_plate_temp": [
        "110"
    ],
    "hot_plate_temp_initial_layer": [
        "110"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "6"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "25"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "10"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`IEMAI_PEI_PPSU_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PEI 1010 / PEI 9085 / PPSU @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PEI"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "365"
    ],
    "nozzle_temperature_initial_layer": [
        "365"
    ],
    "hot_plate_temp": [
        "110"
    ],
    "hot_plate_temp_initial_layer": [
        "110"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "9"
    ],
    "filament_retraction_length": [
        "0.6"
    ],
    "filament_retraction_speed": [
        "25"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "15"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`IEMAI_PEI_PPSU_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI PEI 1010 / PEI 9085 / PPSU @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PEI"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "365"
    ],
    "nozzle_temperature_initial_layer": [
        "365"
    ],
    "hot_plate_temp": [
        "110"
    ],
    "hot_plate_temp_initial_layer": [
        "110"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "12"
    ],
    "filament_retraction_length": [
        "0.7"
    ],
    "filament_retraction_speed": [
        "25"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "15"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 9. IEMAI TPU (95A)
> 0.2 mm EXCLUDED (high orifice backpressure buckles flexible TPU in the extruder). Feed from external spool holder.

### 0.4 mm Nozzle (`IEMAI_TPU_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI TPU 95A @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "55"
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

### 0.6 mm Nozzle (`IEMAI_TPU_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI TPU 95A @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "55"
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

### 0.8 mm Nozzle (`IEMAI_TPU_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI TPU 95A @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "235"
    ],
    "nozzle_temperature_initial_layer": [
        "240"
    ],
    "hot_plate_temp": [
        "55"
    ],
    "hot_plate_temp_initial_layer": [
        "55"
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

## 10. IEMAI Glow / Glitter PETG (Particulate)
> 0.2 mm EXCLUDED (glitter flakes & strontium aluminate glow particles jam and erode 0.2 mm tips). External spool holder.

### 0.4 mm Nozzle (`IEMAI_Glow_Glitter_PETG_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI Glow / Glitter PETG @Qidi X-Max 4 0.4 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "245"
    ],
    "nozzle_temperature_initial_layer": [
        "250"
    ],
    "hot_plate_temp": [
        "70"
    ],
    "hot_plate_temp_initial_layer": [
        "75"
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
        "14"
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

### 0.6 mm Nozzle (`IEMAI_Glow_Glitter_PETG_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI Glow / Glitter PETG @Qidi X-Max 4 0.6 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "250"
    ],
    "nozzle_temperature_initial_layer": [
        "255"
    ],
    "hot_plate_temp": [
        "70"
    ],
    "hot_plate_temp_initial_layer": [
        "75"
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
        "19"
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

### 0.8 mm Nozzle (`IEMAI_Glow_Glitter_PETG_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI Glow / Glitter PETG @Qidi X-Max 4 0.8 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "255"
    ],
    "nozzle_temperature_initial_layer": [
        "260"
    ],
    "hot_plate_temp": [
        "70"
    ],
    "hot_plate_temp_initial_layer": [
        "75"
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
        "23"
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

## 11. IEMAI CF-PLA (Carbon Fiber PLA)
> 0.2 mm EXCLUDED (chopped carbon fibers bridge and clog 0.2 mm orifices). Feed from external spool holder.

### 0.4 mm Nozzle (`IEMAI_CF_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA-CF @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "13"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "70"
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

### 0.6 mm Nozzle (`IEMAI_CF_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA-CF @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "18"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "75"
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

### 0.8 mm Nozzle (`IEMAI_CF_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA-CF @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "22"
    ],
    "filament_retraction_length": [
        "0.7"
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
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 12. IEMAI CF-PETG / GF-PETG (20% Reinforced)
> 0.2 mm EXCLUDED (20% carbon/glass fibers jam 0.2 mm tips; IEMAI recommends >=0.6 mm). Dry 70°C 8h; external spool holder.

### 0.4 mm Nozzle (`IEMAI_CF_GF_PETG_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PETG / GF-PETG @Qidi X-Max 4 0.4 nozzle",
    "inherits": "QIDI PETG-CF @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG-CF"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "11"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "15"
    ],
    "fan_max_speed": [
        "40"
    ],
    "close_fan_the_first_x_layers": [
        "3"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`IEMAI_CF_GF_PETG_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PETG / GF-PETG @Qidi X-Max 4 0.6 nozzle",
    "inherits": "QIDI PETG-CF @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG-CF"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "16"
    ],
    "filament_retraction_length": [
        "0.5"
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
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`IEMAI_CF_GF_PETG_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PETG / GF-PETG @Qidi X-Max 4 0.8 nozzle",
    "inherits": "QIDI PETG-CF @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG-CF"
    ],
    "filament_vendor": [
        "IEMAI"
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
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "20"
    ],
    "filament_retraction_length": [
        "0.7"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "25"
    ],
    "fan_max_speed": [
        "50"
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

## 13. IEMAI CF-ABS / CF-ASA (20% Carbon Fiber)
> 0.2 mm EXCLUDED (20% chopped carbon fibers clog and erode 0.2 mm nozzles). Feed from external spool holder.

### 0.4 mm Nozzle (`IEMAI_CF_ABS_ASA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-ABS / CF-ASA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "260"
    ],
    "nozzle_temperature_initial_layer": [
        "265"
    ],
    "hot_plate_temp": [
        "95"
    ],
    "hot_plate_temp_initial_layer": [
        "100"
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
        "12"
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
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`IEMAI_CF_ABS_ASA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-ABS / CF-ASA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "265"
    ],
    "nozzle_temperature_initial_layer": [
        "270"
    ],
    "hot_plate_temp": [
        "95"
    ],
    "hot_plate_temp_initial_layer": [
        "100"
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
        "17"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "30"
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

### 0.8 mm Nozzle (`IEMAI_CF_ABS_ASA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-ABS / CF-ASA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "270"
    ],
    "nozzle_temperature_initial_layer": [
        "275"
    ],
    "hot_plate_temp": [
        "95"
    ],
    "hot_plate_temp_initial_layer": [
        "100"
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
        "0.7"
    ],
    "filament_retraction_speed": [
        "30"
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

## 14. IEMAI CF-PC / CF-PPS (High-Temp Carbon Fiber)
> 0.2 mm EXCLUDED (chopped carbon fibers clog 0.2 mm tips). For CF-PPS raise nozzle to 325°C; external spool holder.

### 0.4 mm Nozzle (`IEMAI_CF_PC_PPS_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PC / CF-PPS @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "275"
    ],
    "nozzle_temperature_initial_layer": [
        "280"
    ],
    "hot_plate_temp": [
        "100"
    ],
    "hot_plate_temp_initial_layer": [
        "105"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "10"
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
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`IEMAI_CF_PC_PPS_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PC / CF-PPS @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "280"
    ],
    "nozzle_temperature_initial_layer": [
        "285"
    ],
    "hot_plate_temp": [
        "100"
    ],
    "hot_plate_temp_initial_layer": [
        "105"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "15"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "20"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`IEMAI_CF_PC_PPS_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PC / CF-PPS @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "285"
    ],
    "nozzle_temperature_initial_layer": [
        "290"
    ],
    "hot_plate_temp": [
        "100"
    ],
    "hot_plate_temp_initial_layer": [
        "105"
    ],
    "chamber_temperature": [
        "65"
    ],
    "activate_chamber_temp_control": [
        "1"
    ],
    "filament_flow_ratio": [
        "0.95"
    ],
    "filament_max_volumetric_speed": [
        "19"
    ],
    "filament_retraction_length": [
        "0.7"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "25"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```

---

## 15. IEMAI CF-PA12 / GF-PA12 / CF-PA6
> 0.2 mm EXCLUDED (carbon/glass fibers jam and abrade 0.2 mm nozzles). Dry 85–100°C 8h; external spool holder.

### 0.4 mm Nozzle (`IEMAI_CF_GF_PA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PA12 / GF-PA12 / CF-PA6 @Qidi X-Max 4 0.4 nozzle",
    "inherits": "QIDI PA12-CF @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "280"
    ],
    "nozzle_temperature_initial_layer": [
        "285"
    ],
    "hot_plate_temp": [
        "90"
    ],
    "hot_plate_temp_initial_layer": [
        "95"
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
        "10"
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
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`IEMAI_CF_GF_PA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PA12 / GF-PA12 / CF-PA6 @Qidi X-Max 4 0.6 nozzle",
    "inherits": "QIDI PA12-CF @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "285"
    ],
    "nozzle_temperature_initial_layer": [
        "290"
    ],
    "hot_plate_temp": [
        "90"
    ],
    "hot_plate_temp_initial_layer": [
        "95"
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
        "15"
    ],
    "filament_retraction_length": [
        "0.5"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "20"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`IEMAI_CF_GF_PA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "IEMAI CF-PA12 / GF-PA12 / CF-PA6 @Qidi X-Max 4 0.8 nozzle",
    "inherits": "QIDI PA12-CF @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA-CF"
    ],
    "filament_vendor": [
        "IEMAI"
    ],
    "nozzle_temperature": [
        "290"
    ],
    "nozzle_temperature_initial_layer": [
        "295"
    ],
    "hot_plate_temp": [
        "90"
    ],
    "hot_plate_temp_initial_layer": [
        "95"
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
        "19"
    ],
    "filament_retraction_length": [
        "0.7"
    ],
    "filament_retraction_speed": [
        "30"
    ],
    "fan_min_speed": [
        "0"
    ],
    "fan_max_speed": [
        "25"
    ],
    "close_fan_the_first_x_layers": [
        "5"
    ],
    "compatible_printers": [
        "Qidi X-Max 4 0.8 nozzle"
    ]
}
```
