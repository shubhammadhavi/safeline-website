# id, name, category, selection, choices, technical details, sales unit
categories = [
    ("Industrial Lighting", "Street lighting and high-mast installation", "high-mast-lighting"),
    ("Flameproof Equipment", "Industrial electrical maintenance", "amc-electrical-contractors-navi-mumbai"),
    ("Cable Systems & Accessories", "HT jointing and termination", "ht-joint-kit"),
    (
        "Earthing & Lightning Protection",
        "Earthing system installation",
        "earthing-system-installation-navi-mumbai",
    ),
    ("Transformers", "Transformer installation and testing", "transformer-installation-navi-mumbai"),
    ("Panels & Switchgear", "LT panel installation", "lt-panels-supplying-navi-mumbai"),
    ("Industrial Cables", "HT and LT cable laying", "ht-lt-cable-upto-33kv"),
    (
        "Substations & HT Infrastructure",
        "Substation installation and commissioning",
        "electrical-substation-installation-navi-mumbai",
    ),
    ("Backup Power & EV Charging", "DG set installation and commissioning", "dg-set"),
]
products = []
# Minimum enquiry quantities for bulk project materials.
minimums = {
    1: 12,
    2: 12,
    3: 12,
    5: 10,
    9: 3,
    14: 6,
    16: 6,
    18: 20,
    19: 300,
    20: 10,
    22: 12,
    33: 100,
    34: 250,
    35: 500,
    45: 150,
}
services = {
    3: ("Street light installation", "street-light-pole-light-installation-navi-mumbai"),
    39: ("Ring main unit installation", "22-11-kv-rmu"),
    41: ("EV charging infrastructure", "ev-charger-installation-navi-mumbai"),
    43: ("HT metering kiosk installation", "kiosk"),
    44: ("Overhead line works", "overhead-line-works"),
    45: ("Cable tray installation", "cable-tray-laying-installation-in-navi-mumbai"),
}


def item(id, name, c, option, choices, details, unit="pcs", photo=None):
    products.append(
        dict(
            id=id,
            name=name,
            c=c,
            option=option,
            choices=choices.split("|"),
            specs=dict(pair.split(":", 1) for pair in details.split("|")),
            unit=unit,
            photo=photo,
            heavy=23 <= id <= 29 or 37 <= id <= 44,
            minimum=minimums.get(id, 1),
            service=services.get(id, categories[c][1:]),
            siteImage=id in (44, 45),
        )
    )


item(
    38,
    "Industrial Substation Package",
    7,
    "Incoming supply",
    "11 kV|22 kV",
    "Scope:Indoor or outdoor|Equipment:Transformer and HT/LT switchgear|Protection:To approved single-line diagram|Design inputs:Demand and site layout",
    "sets",
    "substation",
)
item(
    37,
    "Industrial Diesel Generator Set",
    8,
    "Generator capacity",
    "125 kVA|250 kVA|500 kVA|750 kVA|1000 kVA",
    "Output:415 V AC|Frequency:50 Hz|Enclosure:Acoustic canopy|Changeover:Manual or AMF by request",
    "units",
    "dg-set",
)
item(
    39,
    "Ring Main Unit (RMU)",
    7,
    "System voltage",
    "11 kV|22 kV",
    "Configuration:2 isolators + 1 breaker|Location:Indoor or outdoor|Arrangement:Extensible or non-extensible",
    "units",
    "switchgear",
)
item(
    42,
    "High Mast Lighting System",
    0,
    "Mast height",
    "16 m|20 m|25 m|30 m",
    "Structure:Tapered steel|Equipment:Winch and luminaire carriage|Controls:Feeder pillar|Civil scope:Foundation by site assessment",
    "sets",
    "high-mast",
)
item(
    40,
    "33 kV Distribution Transformer",
    4,
    "Capacity",
    "1000 kVA|1600 kVA|2500 kVA",
    "Primary:33 kV|Secondary:To approved design|Cooling:ONAN|Location:Outdoor",
    "units",
    "transformer",
)
item(
    41,
    "DC Charging Site Infrastructure",
    8,
    "Target charger rating",
    "30 kW|60 kW|90 kW|120 kW",
    "Scope:Site electrics|Equipment:Dedicated LT panel, cables and earthing|Design inputs:Charger data and sanctioned load|Charger hardware:Excluded unless separately agreed",
    "sites",
)
item(
    43,
    "22 kV HT Metering Kiosk",
    7,
    "CT secondary",
    "1 A|5 A",
    "Supply:22 kV|Equipment:Metering CT and PT|CT ratio:To utility requirements",
    "units",
)
item(
    44,
    "HT Overhead Line Package",
    7,
    "System voltage",
    "11 kV|22 kV|33 kV",
    "Structures:13 m RSJ poles|Conductor:ACSR|Accessories:Disc and pin insulators|Design inputs:Route length and pole schedule",
    "routes",
)
item(
    45,
    "Industrial Cable Tray System",
    2,
    "Tray width",
    "300 mm|450 mm|600 mm|900 mm",
    "Profile:Ladder or perforated|Material:Galvanised steel|Design inputs:Load, spans and supports",
    "m",
)
item(
    1,
    "LED High Bay Light",
    0,
    "Wattage",
    "100 W|150 W|200 W",
    "Protection:IP65|Supply:230 V AC|Mounting:Suspended|Colour:5000 K",
)
item(
    23,
    "Distribution Transformer",
    4,
    "Capacity",
    "100 kVA|250 kVA|500 kVA",
    "Ratio:11/0.433 kV|Cooling:ONAN|Phases:Three-phase|Vector group:Dyn11",
    "units",
    "transformer",
)
item(
    34,
    "LT Armoured Power Cable",
    6,
    "Core size",
    "4 × 50 mm²|4 × 95 mm²|4 × 150 mm²",
    "Voltage:1.1 kV|Conductor:Aluminium|Insulation:XLPE|Armour:Galvanised steel",
    "m",
)
item(
    5,
    "Flameproof LED Wellglass",
    1,
    "Wattage",
    "30 W|45 W|60 W",
    "Housing:Cast aluminium|Supply:230 V AC|Protection:IP66|Mounting:Pendant",
)
item(
    28,
    "APFC Panel",
    5,
    "Bank capacity",
    "100 kVAr|200 kVAr|300 kVAr",
    "Supply:415 V AC|Frequency:50 Hz|Control:Automatic stepped",
    "units",
    "control-panel",
)
item(
    19,
    "GI Earthing Strip",
    3,
    "Width × thickness",
    "40 × 6 mm|50 × 6 mm",
    "Finish:Hot-dip galvanised|Material:Steel|Profile:Flat",
    "m",
)
item(
    2,
    "LED Floodlight",
    0,
    "Wattage",
    "100 W|150 W|200 W",
    "Protection:IP66|Supply:230 V AC|Mounting:Adjustable bracket",
    "pcs",
    "high-mast",
)
item(
    3,
    "LED Streetlight",
    0,
    "Wattage",
    "90 W|120 W|180 W",
    "Protection:IP66|Supply:230 V AC|Mounting:Pole arm",
    "pcs",
    "light-pole",
)
item(
    9,
    "Flameproof Exhaust Fan",
    1,
    "Sweep",
    "450 mm|600 mm",
    "Supply:415 V AC|Mounting:Wall|Motor:Three-phase",
)
item(
    14,
    "HT Termination Kit",
    2,
    "Voltage",
    "11 kV|22 kV|33 kV",
    "Insulation:XLPE|Application:Outdoor|Cable:3 core",
    "kits",
)
item(
    16,
    "HT Cable Jointing Kit",
    2,
    "Voltage",
    "11 kV|22 kV|33 kV",
    "Type:Straight through|Insulation:XLPE|Method:Heat shrink",
    "kits",
)
item(
    18,
    "Copper-Bonded Earth Rod",
    3,
    "Diameter",
    "14 mm|17 mm|20 mm",
    "Length:3 m|Core:Steel|Finish:Copper bonded",
)
item(
    20,
    "Chemical Earthing Electrode",
    3,
    "Diameter",
    "50 mm|80 mm",
    "Length:3 m|Material:GI|Type:Pipe electrode",
)
item(
    22,
    "Lightning Arrester",
    3,
    "System voltage",
    "11 kV|22 kV|33 kV",
    "Housing:Polymer|Type:Metal oxide|Application:Outdoor substation",
)
item(
    24,
    "Dry-Type Transformer",
    4,
    "Capacity",
    "500 kVA|1000 kVA|1600 kVA",
    "Ratio:11/0.433 kV|Cooling:Air natural|Type:Cast resin",
    "units",
)
item(
    25,
    "Oil-Immersed Transformer",
    4,
    "Capacity",
    "1000 kVA|1600 kVA|2500 kVA",
    "Ratio:22/0.433 kV|Cooling:ONAN|Vector group:Dyn11",
    "units",
    "substation",
)
item(
    26,
    "HT Switchgear Panel",
    5,
    "System voltage",
    "11 kV|22 kV|33 kV",
    "Breaker:VCB|Busbar:1250 A|Construction:Metal clad",
    "units",
    "switchgear",
)
item(
    27,
    "LT Distribution Panel",
    5,
    "Incomer",
    "400 A|630 A|800 A",
    "Supply:415 V AC|Phases:Three-phase|Enclosure:Indoor",
    "units",
    "panel-testing",
)
item(
    29,
    "PCC / MCC Panel",
    5,
    "Function",
    "Power control centre|Motor control centre",
    "Supply:415 V AC|Busbar:Copper|Mounting:Floor",
    "units",
    "control-panel",
)
item(
    30,
    "Vacuum Circuit Breaker (VCB)",
    5,
    "Rated current",
    "630 A|1250 A|1600 A",
    "System:11 kV|Type:Withdrawable|Poles:3 pole",
    "units",
)
item(
    31,
    "Air Circuit Breaker (ACB)",
    5,
    "Rated current",
    "800 A|1600 A|2500 A",
    "Supply:415 V AC|Type:Drawout|Trip:Electronic",
    "units",
)
item(
    33,
    "HT Power Cable",
    6,
    "Voltage",
    "11 kV|22 kV|33 kV",
    "Conductor:Copper|Insulation:XLPE|Cable:Single core",
    "m",
)
item(
    35,
    "Control Cable",
    6,
    "Cores",
    "7 core|12 core|19 core",
    "Conductor:Copper|Size:1.5 mm²|Insulation:PVC",
    "m",
)
