# QIDI X-Max 4 — Complete Creality Filament JSON Guide (0.2 mm, 0.4 mm, 0.6 mm & 0.8 mm Nozzles)

This complete reference covers **all 14 Creality filament lines** across **0.2 mm (safe unfilled materials only), 0.4 mm, 0.6 mm, and 0.8 mm nozzles** (**52 total JSON profiles**, PEEK excluded) for **QIDI Studio** on the **QIDI X-Max 4**.

## 0.2 mm Nozzle Safety Matrix (Included vs. Excluded Creality Filaments)
To prevent severe nozzle clogs, extruder buckling, and rapid bore wear on a **0.2 mm nozzle**:
- **Safe & Included for 0.2 mm (10 Models — 40 Profiles):** Ender-PLA / Ender-PLA+ / CR-PLA, Hyper PLA / Ender Fast PLA / HP Ultra PLA, CR-PLA Matte / Ender Matte PLA, CR-Silk / Hyper Rainbow / Fluorescent PLA, CR-PETG / EN-PETG, Hyper PETG, CR-ABS, Hyper ABS, HP-ASA, and Hyper PC.
- **Excluded from 0.2 mm for Printer Safety (4 Models — 12 Profiles):** CR-TPU / HP-TPU 95A (high backpressure causes extruder buckling), CR-Wood / Luminous Glow PLA (wood fibers and strontium aluminate glow pigments clog and abrade 0.2 mm tips), Hyper PLA-CF / CR-PLA Carbon (chopped carbon fibers bridge and jam 0.2 mm orifices), and Hyper PA6-CF / CR-PA Carbon / PPA-CF (carbon fibers jam and erode 0.2 mm nozzles).
- **Excluded Completely:** Creality PEEK (omitted per request).

## How to Import in QIDI Studio
1. Copy any JSON block below and save it using its listed `.json` filename.
2. Open **QIDI Studio** and go to **File > Import > Import Configs...**.
3. Select one or multiple `.json` files to batch-import them.

---

## 1. Creality Ender-PLA / Ender-PLA+ / CR-PLA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Leave top lid vented on long prints.

### 0.2 mm Nozzle (`Creality_Ender_PLA_Plus_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality Ender-PLA / Ender-PLA+ / CR-PLA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.4 mm Nozzle (`Creality_Ender_PLA_Plus_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality Ender-PLA / Ender-PLA+ / CR-PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.6 mm Nozzle (`Creality_Ender_PLA_Plus_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality Ender-PLA / Ender-PLA+ / CR-PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.8 mm Nozzle (`Creality_Ender_PLA_Plus_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality Ender-PLA / Ender-PLA+ / CR-PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

## 2. Creality Hyper PLA / Ender Fast PLA / HP Ultra PLA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. High-flow formulation tuned up to 26–34 mm³/s.

### 0.2 mm Nozzle (`Creality_Hyper_PLA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PLA / Ender Fast PLA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.4 mm Nozzle (`Creality_Hyper_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PLA / Ender Fast PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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
        "26"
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

### 0.6 mm Nozzle (`Creality_Hyper_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PLA / Ender Fast PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.8 mm Nozzle (`Creality_Hyper_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PLA / Ender Fast PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

## 3. Creality CR-PLA Matte / Ender Matte PLA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Keep nozzle temperature moderate for a flat, non-glossy finish.

### 0.2 mm Nozzle (`Creality_CR_PLA_Matte_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-PLA Matte @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA Matte @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.4 mm Nozzle (`Creality_CR_PLA_Matte_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-PLA Matte @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA Matte @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.6 mm Nozzle (`Creality_CR_PLA_Matte_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-PLA Matte @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA Matte @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.8 mm Nozzle (`Creality_CR_PLA_Matte_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-PLA Matte @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA Matte @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

## 4. Creality CR-Silk / Hyper Rainbow / Fluorescent PLA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Capped volumetric flow keeps outer walls glossy.

### 0.2 mm Nozzle (`Creality_CR_Silk_PLA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-Silk / Hyper Rainbow PLA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PLA Silk @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.4 mm Nozzle (`Creality_CR_Silk_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-Silk / Hyper Rainbow PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA Silk @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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
        "14"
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

### 0.6 mm Nozzle (`Creality_CR_Silk_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-Silk / Hyper Rainbow PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA Silk @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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
        "18"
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

### 0.8 mm Nozzle (`Creality_CR_Silk_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-Silk / Hyper Rainbow PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA Silk @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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
        "22"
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

## 5. Creality CR-PETG / EN-PETG
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Cap temperature <=260°C on 0.8 mm to avoid stringing/degradation.

### 0.2 mm Nozzle (`Creality_CR_PETG_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-PETG / EN-PETG @Qidi X-Max 4 0.2 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.4 mm Nozzle (`Creality_CR_PETG_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-PETG / EN-PETG @Qidi X-Max 4 0.4 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Creality"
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
        "15"
    ],
    "filament_retraction_length": [
        "0.5"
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

### 0.6 mm Nozzle (`Creality_CR_PETG_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-PETG / EN-PETG @Qidi X-Max 4 0.6 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Creality"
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
        "20"
    ],
    "filament_retraction_length": [
        "0.6"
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

### 0.8 mm Nozzle (`Creality_CR_PETG_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-PETG / EN-PETG @Qidi X-Max 4 0.8 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Creality"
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
        "24"
    ],
    "filament_retraction_length": [
        "0.8"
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

## 6. Creality Hyper PETG
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Dry 65°C 6h if spool has been left unsealed.

### 0.2 mm Nozzle (`Creality_Hyper_PETG_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PETG @Qidi X-Max 4 0.2 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Creality"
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
        "4.5"
    ],
    "filament_retraction_length": [
        "0.4"
    ],
    "filament_retraction_speed": [
        "30"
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
        "Qidi X-Max 4 0.2 nozzle"
    ]
}
```

### 0.4 mm Nozzle (`Creality_Hyper_PETG_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PETG @Qidi X-Max 4 0.4 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Creality"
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
        "22"
    ],
    "filament_retraction_length": [
        "0.5"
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
        "Qidi X-Max 4 0.4 nozzle"
    ]
}
```

### 0.6 mm Nozzle (`Creality_Hyper_PETG_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PETG @Qidi X-Max 4 0.6 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Creality"
    ],
    "nozzle_temperature": [
        "260"
    ],
    "nozzle_temperature_initial_layer": [
        "265"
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
        "0.6"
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
        "Qidi X-Max 4 0.6 nozzle"
    ]
}
```

### 0.8 mm Nozzle (`Creality_Hyper_PETG_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PETG @Qidi X-Max 4 0.8 nozzle",
    "inherits": "QIDI PETG Basic @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PETG"
    ],
    "filament_vendor": [
        "Creality"
    ],
    "nozzle_temperature": [
        "260"
    ],
    "nozzle_temperature_initial_layer": [
        "265"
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
        "28"
    ],
    "filament_retraction_length": [
        "0.8"
    ],
    "filament_retraction_speed": [
        "35"
    ],
    "fan_min_speed": [
        "40"
    ],
    "fan_max_speed": [
        "70"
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

## 7. Creality CR-ABS
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Keep chamber closed at 55°C and let parts cool slowly.

### 0.2 mm Nozzle (`Creality_CR_ABS_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-ABS @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.4 mm Nozzle (`Creality_CR_ABS_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-ABS @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.6 mm Nozzle (`Creality_CR_ABS_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-ABS @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.8 mm Nozzle (`Creality_CR_ABS_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-ABS @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "Creality"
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

## 8. Creality Hyper ABS
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Low-warp high-flow ABS blend.

### 0.2 mm Nozzle (`Creality_Hyper_ABS_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper ABS @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "Creality"
    ],
    "nozzle_temperature": [
        "250"
    ],
    "nozzle_temperature_initial_layer": [
        "255"
    ],
    "hot_plate_temp": [
        "95"
    ],
    "hot_plate_temp_initial_layer": [
        "100"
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
        "4.5"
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

### 0.4 mm Nozzle (`Creality_Hyper_ABS_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper ABS @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.6 mm Nozzle (`Creality_Hyper_ABS_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper ABS @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "Creality"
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
        "55"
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

### 0.8 mm Nozzle (`Creality_Hyper_ABS_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper ABS @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic ABS @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ABS"
    ],
    "filament_vendor": [
        "Creality"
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
        "30"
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

## 9. Creality HP-ASA
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles. Preheat chamber 10-15 min for large UV-resistant parts.

### 0.2 mm Nozzle (`Creality_HP_ASA_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality HP-ASA @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.4 mm Nozzle (`Creality_HP_ASA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality HP-ASA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "Creality"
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
        "18"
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

### 0.6 mm Nozzle (`Creality_HP_ASA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality HP-ASA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "Creality"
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
        "23"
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

### 0.8 mm Nozzle (`Creality_HP_ASA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality HP-ASA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic ASA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "ASA"
    ],
    "filament_vendor": [
        "Creality"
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
        "27"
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

## 10. Creality Hyper PC
> Safe for 0.2, 0.4, 0.6, and 0.8 mm nozzles (unfilled). Dry 75°C 6h; apply PVA glue stick/Magigoo PC as release agent.

### 0.2 mm Nozzle (`Creality_Hyper_PC_Max4_0.2.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PC @Qidi X-Max 4 0.2 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.2 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.4 mm Nozzle (`Creality_Hyper_PC_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PC @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.6 mm Nozzle (`Creality_Hyper_PC_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PC @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC"
    ],
    "filament_vendor": [
        "Creality"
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
        "19"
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

### 0.8 mm Nozzle (`Creality_Hyper_PC_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PC @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PC @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PC"
    ],
    "filament_vendor": [
        "Creality"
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
        "23"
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

## 11. Creality CR-TPU / HP-TPU (95A)
> 0.2 mm EXCLUDED (high backpressure buckles flexible TPU in the extruder). Feed from external spool holder.

### 0.4 mm Nozzle (`Creality_CR_TPU_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-TPU / HP-TPU 95A @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "Creality"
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
        "6"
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

### 0.6 mm Nozzle (`Creality_CR_TPU_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-TPU / HP-TPU 95A @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "Creality"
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
        "9"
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

### 0.8 mm Nozzle (`Creality_CR_TPU_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-TPU / HP-TPU 95A @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic TPU @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "TPU"
    ],
    "filament_vendor": [
        "Creality"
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
        "12"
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

## 12. Creality CR-Wood / Luminous (Glow) PLA
> 0.2 mm EXCLUDED (wood fibers & strontium aluminate glow particles jam and erode 0.2 mm tips). External spool holder.

### 0.4 mm Nozzle (`Creality_CR_Wood_Glow_PLA_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-Wood / Luminous PLA @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.6 mm Nozzle (`Creality_CR_Wood_Glow_PLA_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-Wood / Luminous PLA @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.8 mm Nozzle (`Creality_CR_Wood_Glow_PLA_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality CR-Wood / Luminous PLA @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA"
    ],
    "filament_vendor": [
        "Creality"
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

---

## 13. Creality Hyper PLA-CF / CR-PLA Carbon
> 0.2 mm EXCLUDED (chopped carbon fibers bridge and clog 0.2 mm orifices). Feed from external spool holder.

### 0.4 mm Nozzle (`Creality_Hyper_PLA_CF_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PLA-CF / CR-PLA Carbon @Qidi X-Max 4 0.4 nozzle",
    "inherits": "Generic PLA-CF @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA-CF"
    ],
    "filament_vendor": [
        "Creality"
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
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "14"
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

### 0.6 mm Nozzle (`Creality_Hyper_PLA_CF_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PLA-CF / CR-PLA Carbon @Qidi X-Max 4 0.6 nozzle",
    "inherits": "Generic PLA-CF @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA-CF"
    ],
    "filament_vendor": [
        "Creality"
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
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "19"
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

### 0.8 mm Nozzle (`Creality_Hyper_PLA_CF_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PLA-CF / CR-PLA Carbon @Qidi X-Max 4 0.8 nozzle",
    "inherits": "Generic PLA-CF @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PLA-CF"
    ],
    "filament_vendor": [
        "Creality"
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
        "0.96"
    ],
    "filament_max_volumetric_speed": [
        "23"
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

## 14. Creality Hyper PA6-CF / CR-PA Carbon / PPA-CF
> 0.2 mm EXCLUDED (carbon fibers jam and abrade 0.2 mm nozzles). Dry 85-100°C 8h; feed from external spool holder.

### 0.4 mm Nozzle (`Creality_Hyper_PA_CF_Max4_0.4.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PA6-CF / PPA-CF @Qidi X-Max 4 0.4 nozzle",
    "inherits": "QIDI PA12-CF @Qidi X-Max 4 0.4 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA-CF"
    ],
    "filament_vendor": [
        "Creality"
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

### 0.6 mm Nozzle (`Creality_Hyper_PA_CF_Max4_0.6.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PA6-CF / PPA-CF @Qidi X-Max 4 0.6 nozzle",
    "inherits": "QIDI PA12-CF @Qidi X-Max 4 0.6 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA-CF"
    ],
    "filament_vendor": [
        "Creality"
    ],
    "nozzle_temperature": [
        "290"
    ],
    "nozzle_temperature_initial_layer": [
        "295"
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

### 0.8 mm Nozzle (`Creality_Hyper_PA_CF_Max4_0.8.json`)
```json
{
    "type": "filament",
    "name": "Creality Hyper PA6-CF / PPA-CF @Qidi X-Max 4 0.8 nozzle",
    "inherits": "QIDI PA12-CF @Qidi X-Max 4 0.8 nozzle",
    "from": "User",
    "instantiation": "true",
    "filament_type": [
        "PA-CF"
    ],
    "filament_vendor": [
        "Creality"
    ],
    "nozzle_temperature": [
        "295"
    ],
    "nozzle_temperature_initial_layer": [
        "300"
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
