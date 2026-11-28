import os
import streamlit as st
from calculation import calculate_materials, get_block_dimensions

st.set_page_config(page_title="Block Calculator", layout="centered")
st.title("🧱 Concrete Block Material Calculator")

block_types = [
    "Splitface Block", "Bullnose Block", "Partition Block", "Fly Ash Block",
    "Aerated Autoclaved Block", "Paving Block", "Cellular Lightweight Block",
    "Expanded Block", "Solid Concrete Block", "Hollow Concrete Block",
    "Stretcher Block", "Pillar Block", "Lintel Block", "Jamb Block",
    "Column Block", "Corner Block",
]

block_type = st.selectbox("Select Block Type", block_types)

default_length, default_width, default_height = get_block_dimensions(block_type)

image_path = os.path.join(
    "assets", f"{block_type.replace(' ', '_').lower()}.png"
)
if os.path.exists(image_path):
    st.image(image_path, caption=block_type, width=200)
else:
    st.caption(f"No illustration found for {block_type}.")

st.subheader("Block Dimensions (in mm)")
length = st.number_input("Length", min_value=1, value=int(default_length), step=1)
width = st.number_input("Width", min_value=1, value=int(default_width), step=1)
height = st.number_input("Height", min_value=1, value=int(default_height), step=1)

st.subheader("Concrete Strength")
strength = st.selectbox(
    "Select Concrete Grade",
    options=[20, 25, 30, 35, 40],
    index=0,
    format_func=lambda grade: f"M{grade}",
)

formwork_thickness = st.number_input(
    "Formwork Thickness (mm)", min_value=0, value=10, step=1
)

if st.button("Calculate Materials", type="primary"):
    try:
        results = calculate_materials(
            block_type,
            length,
            width,
            height,
            strength,
            formwork_thickness,
        )

        st.subheader("Calculation Report")
        st.write(f"**Block Type:** {block_type}")
        st.write(f"**Dimensions (L × W × H):** {length} × {width} × {height} mm")
        st.write(f"**Concrete Strength:** M{strength} ({strength} MPa)")
        st.write(f"**Formwork Thickness:** {formwork_thickness} mm")

        col1, col2 = st.columns(2)
        col1.metric("Net Volume", f"{results['Volume (m³)']:.6f} m³")
        col2.metric("Gross Volume", f"{results['Gross Volume (m³)']:.6f} m³")

        st.markdown("### Materials Required")
        material_col1, material_col2 = st.columns(2)
        material_col1.metric("Cement", f"{results['Cement (kg)']} kg")
        material_col1.metric("Aggregate", f"{results['Aggregate (kg)']} kg")
        material_col2.metric("Sand", f"{results['Sand (kg)']} kg")
        material_col2.metric("Water", f"{results['Water (kg)']} kg")

        st.markdown("### Recommended Formwork Dimensions")
        st.write(
            f"{results['Formwork Length (mm)']} × "
            f"{results['Formwork Width (mm)']} × "
            f"{results['Formwork Height (mm)']} mm"
        )

        st.info(
            "These are estimates based on the mix ratios and volume factors "
            "defined in calculation.py. Verify the mix design and block "
            "manufacturing requirements before construction or production."
        )

    except (ValueError, TypeError) as error:
        st.error(f"Calculation error: {error}")
