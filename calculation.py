# Concrete Block Material Calculator
# Material quantities are estimated using the mix ratios and volume factors below.

# Default block dimensions (mm)
def get_block_dimensions(block_type):
    defaults = {
        "Splitface Block": (400, 200, 200),
        "Bullnose Block": (390, 190, 190),
        "Partition Block": (400, 150, 200),
        "Fly Ash Block": (400, 200, 200),
        "Aerated Autoclaved Block": (600, 200, 250),
        "Paving Block": (200, 100, 80),
        "Cellular Lightweight Block": (600, 200, 200),
        "Expanded Block": (400, 200, 200),
        "Solid Concrete Block": (400, 200, 200),
        "Hollow Concrete Block": (400, 200, 200),
        "Stretcher Block": (390, 190, 190),
        "Pillar Block": (390, 190, 190),
        "Lintel Block": (400, 200, 150),
        "Jamb Block": (400, 200, 200),
        "Column Block": (400, 200, 200),
        "Corner Block": (400, 200, 200),
    }
    return defaults.get(block_type, (400, 200, 200))


BLOCK_VOLUME_FACTORS = {
    "Splitface Block": 0.85,
    "Bullnose Block": 0.85,
    "Partition Block": 0.75,
    "Fly Ash Block": 0.95,
    "Aerated Autoclaved Block": 0.70,
    "Paving Block": 0.90,
    "Cellular Lightweight Block": 0.65,
    "Expanded Block": 0.70,
    "Solid Concrete Block": 1.00,
    "Hollow Concrete Block": 0.60,
    "Stretcher Block": 0.65,
    "Pillar Block": 0.90,
    "Lintel Block": 0.80,
    "Jamb Block": 0.75,
    "Column Block": 0.60,
    "Corner Block": 0.80,
}

# (cement parts, sand parts, aggregate parts, cement content kg/m3)
MIX_RATIOS = {
    10: (1, 3, 6, 250),
    15: (1, 2, 4, 280),
    20: (1, 1.5, 3, 320),
    25: (1, 1, 2, 360),
    30: (1, 0.75, 1.5, 380),
    35: (1, 0.5, 1, 400),
}


def get_mix_ratio(strength_m):
    if strength_m not in MIX_RATIOS:
        raise ValueError(f"Concrete grade M{strength_m} is not defined.")

    return MIX_RATIOS[strength_m]


def calculate_formwork(length_mm, width_mm, height_mm, formwork_thickness):
    """Return formwork dimensions, adding the allowance to each dimension."""
    return (
        length_mm + formwork_thickness,
        width_mm + formwork_thickness,
        height_mm + formwork_thickness,
    )


def calculate_materials(
    block_type,
    length_mm,
    width_mm,
    height_mm,
    strength_m,
    formwork_thickness=10,
):
    """Calculate estimated materials and formwork dimensions for one block."""
    if min(length_mm, width_mm, height_mm) <= 0:
        raise ValueError("Block dimensions must be greater than zero.")
    if formwork_thickness < 0:
        raise ValueError("Formwork thickness cannot be negative.")

    length = length_mm / 1000.0
    width = width_mm / 1000.0
    height = height_mm / 1000.0
    gross_volume = length * width * height

    volume_factor = BLOCK_VOLUME_FACTORS.get(block_type, 1.0)
    net_volume = gross_volume * volume_factor

    cement_parts, sand_parts, aggregate_parts, cement_per_m3 = get_mix_ratio(strength_m)
    total_parts = cement_parts + sand_parts + aggregate_parts

    # The supplied mix table's kg/m3 value is used as the total dry-material
    # quantity, matching the original calculation approach.
    cement = round((cement_parts / total_parts) * cement_per_m3 * net_volume, 2)
    sand = round((sand_parts / total_parts) * cement_per_m3 * net_volume, 2)
    aggregate = round((aggregate_parts / total_parts) * cement_per_m3 * net_volume, 2)
    water = round(0.5 * cement, 2)

    formwork_length, formwork_width, formwork_height = calculate_formwork(
        length_mm, width_mm, height_mm, formwork_thickness
    )

    return {
        "Volume (m³)": round(net_volume, 6),
        "Gross Volume (m³)": round(gross_volume, 6),
        "Cement (kg)": cement,
        "Sand (kg)": sand,
        "Aggregate (kg)": aggregate,
        "Water (kg)": water,
        "Formwork Length (mm)": formwork_length,
        "Formwork Width (mm)": formwork_width,
        "Formwork Height (mm)": formwork_height,
    }


def generate_report(
    block_type,
    length,
    width,
    height,
    strength_m,
    formwork_thickness=10,
):
    """Generate a simple HTML report using the same calculation function."""
    results = calculate_materials(
        block_type, length, width, height, strength_m, formwork_thickness
    )

    return f"""
    <b>Block Type:</b> {block_type}<br>
    <b>Block Dimensions:</b> {length} mm x {width} mm x {height} mm<br>
    <b>Strength Grade:</b> M{strength_m}<br>
    <b>Formwork Thickness:</b> {formwork_thickness} mm<br><br>
    <b>Net Concrete Volume:</b> {results['Volume (m³)']} m³<br><br>
    <b>Materials Required:</b><br>
    - Cement: {results['Cement (kg)']} kg<br>
    - Sand: {results['Sand (kg)']} kg<br>
    - Aggregate: {results['Aggregate (kg)']} kg<br>
    - Water: {results['Water (kg)']} kg<br><br>
    <b>Recommended Formwork Dimensions:</b><br>
    {results['Formwork Length (mm)']} mm x
    {results['Formwork Width (mm)']} mm x
    {results['Formwork Height (mm)']} mm
    """
