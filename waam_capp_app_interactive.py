import io
import joblib
import matplotlib.patches as patches
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
import qrcode

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="WAAM | Machining Allowance & Material Wastage Predictor",
    layout="wide",
    initial_sidebar_state="expanded",
)
# --- Sidebar: Section 2. Material & Cost Setup ---
wire_cost_inr = st.sidebar.number_input(
    "Filler Wire Cost (₹/kg)",
    min_value=100.0,
    value=4700.33,
    step=50.0,
    format="%.2f",
)
fx_inr_per_usd = st.sidebar.number_input(
    "Exchange Rate (₹ per USD)",
    min_value=1.0,
    value=92.86,
    step=0.50,
    format="%.2f",
    help="Editable conversion rate for dual INR/USD cost display.",
)

wire_cost_usd = wire_cost_inr / fx_inr_per_usd
st.sidebar.caption(f"≈ ${wire_cost_usd:,.2f} / kg  (1 USD = ₹{fx_inr_per_usd:.2f})")

# --- Cost Calculations ---
# total_mass_g and waste_mass_g already computed from predicted areas, L, and rho
total_cost_inr = (total_mass_g / 1000.0) * wire_cost_inr
scrap_cost_inr = (waste_mass_g / 1000.0) * wire_cost_inr
total_cost_usd = total_cost_inr / fx_inr_per_usd
scrap_cost_usd = scrap_cost_inr / fx_inr_per_usd
# --- Sidebar QR Code ---
st.sidebar.markdown("---")
app_url = "https://waam-predictor.streamlit.app"
qr = qrcode.QRCode(version=1, box_size=6, border=2)
qr.add_data(app_url)
qr.make(fit=True)
qr_img = qr.make_image(fill_color="#1F3864", back_color="white")
# Primary metric line:
f"₹{scrap_cost_inr:.2f} <span style='font-size:0.7em; color:#6b7280;'>(${scrap_cost_usd:.2f})</span>"

# Subtext line:
f"Total wire: ₹{total_cost_inr:.2f} (${total_cost_usd:.2f})"
buf = io.BytesIO()
qr_img.save(buf, format="PNG")
st.sidebar.image(buf.getvalue(), width=140, caption="Scan to open live WAAM Predictor")
# ==========================================
# VIBRANT GEN-Z THEME & CONTRASTING FONTS
# ==========================================
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap');

    /* Hide top-right Streamlit toolbar for a clean standalone look */
    [data-testid="stToolbar"] { visibility: hidden; }

    /* Global Output Canvas */
    .stApp {
        background: linear-gradient(135deg, #F8FAFF 0%, #FDF2F8 50%, #F0FDF4 100%);
        font-family: 'Plus Jakarta Sans', sans-serif;
        color: #0F172A;
    }

    /* Vibrant Hero Banner */
    .hero-banner {
        background: linear-gradient(120deg, #4F46E5 0%, #9333EA 45%, #EC4899 100%);
        padding: 1.5rem 2rem;
        border-radius: 18px;
        color: #FFFFFF;
        margin-bottom: 1.4rem;
        box-shadow: 0 12px 28px rgba(79, 70, 229, 0.25);
        text-align: center;
    }
    .hero-banner h1 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.85rem;
        font-weight: 700;
        line-height: 1.25;
        margin: 0 0 0.45rem 0;
        letter-spacing: -0.02em;
        color: #FFFFFF;
    }
    .hero-banner p {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.0rem;
        margin: 0;
        color: #F3E8FF;
        font-weight: 600;
    }

    /* Distinct Dark-Neon Sidebar for Inputs (protects Material Icons!) */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0F172A 0%, #1E1B4B 60%, #311042 100%);
        border-right: 2px solid #4F46E5;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        font-family: 'Space Grotesk', sans-serif !important;
        color: #38BDF8 !important;
        letter-spacing: -0.01em;
    }
    section[data-testid="stSidebar"] label,
    section[data-testid="stSidebar"] p {
        color: #F1F5F9 !important;
        font-family: 'Plus Jakarta Sans', sans-serif !important;
    }
    section[data-testid="stSidebar"] [data-testid="stMetricValue"] {
        font-family: 'JetBrains Mono', monospace !important;
        color: #34D399 !important;
        font-size: 1.75rem !important;
    }
    section[data-testid="stSidebar"] [data-testid="stIconMaterial"] {
        color: #E2E8F0 !important;
    }
    .ipm-badge {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.80rem;
        color: #38BDF8;
        background: rgba(56, 189, 248, 0.12);
        border: 1px solid rgba(56, 189, 248, 0.30);
        border-radius: 8px;
        padding: 0.25rem 0.6rem;
        margin-top: -0.55rem;
        margin-bottom: 0.85rem;
        display: inline-block;
    }

    /* Coming Soon / Out-of-Range Card */
    .coming-soon-card {
        background: linear-gradient(135deg, #1E1B4B 0%, #4C1D95 55%, #9D174D 100%);
        border-radius: 20px;
        padding: 2.5rem 2.2rem;
        color: #FFFFFF;
        text-align: center;
        box-shadow: 0 16px 36px rgba(76, 29, 149, 0.28);
        border: 2px solid rgba(56, 189, 248, 0.45);
        margin: 1.2rem 0;
    }
    .coming-soon-badge {
        display: inline-block;
        background: linear-gradient(90deg, #06B6D4, #34D399);
        color: #0F172A;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 0.85rem;
        padding: 0.35rem 1.1rem;
        border-radius: 999px;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        margin-bottom: 1rem;
    }
    .coming-soon-card h2 {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.85rem;
        margin: 0 0 0.6rem 0;
        color: #FFFFFF;
    }
    .coming-soon-card p {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 1.0rem;
        color: #E2E8F0;
        max-width: 680px;
        margin: 0 auto 1.2rem auto;
        line-height: 1.6;
    }
    .range-box {
        display: inline-block;
        background: rgba(15, 23, 42, 0.55);
        border: 1px solid rgba(148, 163, 184, 0.35);
        border-radius: 12px;
        padding: 0.85rem 1.4rem;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.90rem;
        color: #38BDF8;
        margin-top: 0.4rem;
    }

    /* Section Headings */
    .section-pill-allowance {
        display: inline-block;
        background: linear-gradient(90deg, #4F46E5, #06B6D4);
        color: #FFFFFF;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 0.95rem;
        padding: 0.35rem 1rem;
        border-radius: 999px;
        margin: 0.25rem 0 0.75rem 0;
        letter-spacing: 0.02em;
    }
    .section-pill-wastage {
        display: inline-block;
        background: linear-gradient(90deg, #EC4899, #F97316);
        color: #FFFFFF;
        font-family: 'Space Grotesk', sans-serif;
        font-weight: 700;
        font-size: 0.95rem;
        padding: 0.35rem 1rem;
        border-radius: 999px;
        margin: 1.0rem 0 0.75rem 0;
        letter-spacing: 0.02em;
    }

    /* Vibrant Output Metric Cards */
    .kpi-card {
        background: #FFFFFF;
        border-radius: 14px;
        padding: 1rem 1.1rem;
        box-shadow: 0 6px 18px rgba(15, 23, 42, 0.07);
        border-left: 5px solid #4F46E5;
        margin-bottom: 0.5rem;
    }
    .kpi-card.cyan { border-left-color: #06B6D4; background: linear-gradient(180deg, #FFFFFF 0%, #ECFEFF 100%); }
    .kpi-card.violet { border-left-color: #7C3AED; background: linear-gradient(180deg, #FFFFFF 0%, #F5F3FF 100%); }
    .kpi-card.pink { border-left-color: #EC4899; background: linear-gradient(180deg, #FFFFFF 0%, #FDF2F8 100%); }
    .kpi-card.orange { border-left-color: #F97316; background: linear-gradient(180deg, #FFFFFF 0%, #FFF7ED 100%); }
    .kpi-card.emerald { border-left-color: #10B981; background: linear-gradient(180deg, #FFFFFF 0%, #ECFDF5 100%); }

    .kpi-label {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.80rem;
        font-weight: 600;
        color: #475569;
        text-transform: uppercase;
        letter-spacing: 0.04em;
        margin-bottom: 0.25rem;
    }
    .kpi-value {
        font-family: 'JetBrains Mono', monospace;
        font-size: 1.55rem;
        font-weight: 700;
        color: #0F172A;
        line-height: 1.2;
    }
    .kpi-sub {
        font-family: 'Plus Jakarta Sans', sans-serif;
        font-size: 0.78rem;
        font-weight: 600;
        color: #6366F1;
        margin-top: 0.25rem;
    }
    .kpi-sub.warn { color: #E11D48; }
    .kpi-sub.good { color: #059669; }
    </style>
    """,
    unsafe_allow_html=True,
)

MODEL_PATH = "waam_m2_champion_models.joblib"
MM_S_TO_IPM = 60.0 / 25.4  # 1 mm/s = 2.3622 IPM
IPM_TO_MM_S = 25.4 / 60.0  # 1 IPM = 0.4233 mm/s

# Validated experimental bounds (mm/s)
WS_MIN_MMS, WS_MAX_MMS = 4.23, 13.12
WFS_MIN_MMS, WFS_MAX_MMS = 38.10, 52.92

# Material library: (density in g/cm3, default wire cost in INR/kg)
MATERIAL_PRESETS = {
    "Inconel 82 (ERNiCr-3)": {"density": 8.19, "cost_inr": 4700.33},
    "Inconel 625 (ERNiCrMo-3)": {"density": 8.44, "cost_inr": 5500.00},
    "Stainless Steel 316L (ER316L)": {"density": 8.00, "cost_inr": 550.00},
    "Mild Steel (ER70S-6)": {"density": 7.85, "cost_inr": 160.00},
    "Titanium (Ti-6Al-4V)": {"density": 4.43, "cost_inr": 12000.00},
    "Aluminum (ER5356)": {"density": 2.64, "cost_inr": 650.00},
    "Custom Alloy": {"density": 8.19, "cost_inr": 4000.00},
}


@st.cache_resource
def load_bundle(path: str):
    return joblib.load(path)


def render_kpi(col, label, value, sub="", color_class="violet", sub_class=""):
    col.markdown(
        f"""
        <div class="kpi-card {color_class}">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub {sub_class}">{sub}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ==========================================
# HERO HEADER (CENTERED TWO-LINE TITLE + NEW TAGLINE)
# ==========================================
st.markdown(
    """
    <div class="hero-banner">
        <h1>Wire Arc Additive Manufacturing (WAAM)<br>Machining Allowance and Material Wastage Predictor</h1>
        <p>Predict WAAM machining allowances, wastage &amp; cost — in seconds.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

try:
    bundle = load_bundle(MODEL_PATH)
except FileNotFoundError:
    st.error(
        f"Model bundle `{MODEL_PATH}` not found in the current directory. "
        "Place `waam_m2_champion_models.joblib` alongside this app."
    )
    st.stop()

features = bundle["features"]
area_models = bundle["area_models"]
cam_models = bundle["cam_models"]

# ==========================================
# SIDEBAR: FREE INTERACTIVE INPUTS (mm/s OR IPM)
# ==========================================
st.sidebar.header("1. WAAM Process Inputs")
unit_mode = st.sidebar.radio(
    "Input Speed Units",
    options=["mm/s", "IPM"],
    horizontal=True,
)

if unit_mode == "mm/s":
    ws = st.sidebar.number_input(
        "Weld Speed, WS (mm/s)",
        min_value=0.10,
        max_value=50.00,
        value=6.35,
        step=0.10,
        help=f"Validated range: {WS_MIN_MMS:.2f} – {WS_MAX_MMS:.2f} mm/s",
    )
    ws_ipm = ws * MM_S_TO_IPM
    st.sidebar.markdown(f'<div class="ipm-badge">WS = {ws_ipm:.2f} IPM</div>', unsafe_allow_html=True)

    wfs = st.sidebar.number_input(
        "Wire Feed Speed, WFS (mm/s)",
        min_value=1.00,
        max_value=150.00,
        value=44.45,
        step=0.50,
        help=f"Validated range: {WFS_MIN_MMS:.2f} – {WFS_MAX_MMS:.2f} mm/s",
    )
    wfs_ipm = wfs * MM_S_TO_IPM
    st.sidebar.markdown(f'<div class="ipm-badge">WFS = {wfs_ipm:.2f} IPM</div>', unsafe_allow_html=True)
else:
    ws_ipm = st.sidebar.number_input(
        "Weld Speed, WS (IPM)",
        min_value=0.50,
        max_value=120.00,
        value=15.00,
        step=0.50,
        help=f"Validated range: {WS_MIN_MMS * MM_S_TO_IPM:.1f} – {WS_MAX_MMS * MM_S_TO_IPM:.1f} IPM",
    )
    ws = ws_ipm * IPM_TO_MM_S
    st.sidebar.markdown(f'<div class="ipm-badge">WS = {ws:.2f} mm/s</div>', unsafe_allow_html=True)

    wfs_ipm = st.sidebar.number_input(
        "Wire Feed Speed, WFS (IPM)",
        min_value=5.00,
        max_value=350.00,
        value=105.00,
        step=1.00,
        help=f"Validated range: {WFS_MIN_MMS * MM_S_TO_IPM:.1f} – {WFS_MAX_MMS * MM_S_TO_IPM:.1f} IPM",
    )
    wfs = wfs_ipm * IPM_TO_MM_S
    st.sidebar.markdown(f'<div class="ipm-badge">WFS = {wfs:.2f} mm/s</div>', unsafe_allow_html=True)

wfs_ws_ratio = wfs / ws
st.sidebar.metric("WFS / WS Ratio", f"{wfs_ws_ratio:.2f}")

st.sidebar.divider()
st.sidebar.header("2. Material & Cost Setup")
selected_material = st.sidebar.selectbox(
    "Filler Wire Alloy",
    options=list(MATERIAL_PRESETS.keys()),
    index=0,
    help="Select a preset alloy or choose Custom Alloy to enter your own density and ₹/kg cost.",
)

preset = MATERIAL_PRESETS[selected_material]
bead_length_mm = st.sidebar.number_input(
    "Bead Length, L (mm)", min_value=10.0, max_value=1000.0, value=50.0, step=10.0
)
density_g_cm3 = st.sidebar.number_input(
    "Alloy Density (g/cm³)",
    min_value=1.0,
    max_value=25.0,
    value=float(preset["density"]),
    step=0.01,
    key=f"density_{selected_material}",
)
wire_cost_inr_kg = st.sidebar.number_input(
    "Filler Wire Cost (₹/kg)",
    min_value=0.0,
    max_value=100000.0,
    value=float(preset["cost_inr"]),
    step=50.0,
    key=f"cost_{selected_material}",
)

st.sidebar.divider()
st.sidebar.header("3. CNC Milling Pass Setup")
ap_face = st.sidebar.number_input(
    "Face Mill Axial Depth per Pass, ap (mm)", min_value=0.10, max_value=5.00, value=0.50, step=0.05
)
ae_side = st.sidebar.number_input(
    "End Mill Radial Stepover per Pass, ae (mm)", min_value=0.10, max_value=5.00, value=0.50, step=0.05
)

# ==========================================
# DOMAIN GUARD: CATCHY "COMING SOON" FOR OUT-OF-RANGE COMBINATIONS
# ==========================================
ws_in_range = (WS_MIN_MMS - 0.02) <= ws <= (WS_MAX_MMS + 0.02)
wfs_in_range = (WFS_MIN_MMS - 0.05) <= wfs <= (WFS_MAX_MMS + 0.05)

if not (ws_in_range and wfs_in_range):
    out_items = []
    if not ws_in_range:
        out_items.append(f"Weld Speed ({ws:.2f} mm/s / {ws_ipm:.1f} IPM)")
    if not wfs_in_range:
        out_items.append(f"Wire Feed Speed ({wfs:.2f} mm/s / {wfs_ipm:.1f} IPM)")
    out_str = " & ".join(out_items)

    st.markdown(
        f"""
        <div class="coming-soon-card">
            <div class="coming-soon-badge">🚀 Coming Soon — Expanding Process Window</div>
            <h2>Uncharted WAAM Regime Detected!</h2>
            <p>
                Your entered <strong>{out_str}</strong> falls outside our currently validated experimental envelope.
                To keep every machining allowance safe and scientifically reliable, we don't guess outside tested limits —
                experimental calibration for extended speed regimes is <strong>coming soon</strong>!
            </p>
            <div class="range-box">
                Validated WS: {WS_MIN_MMS:.2f} – {WS_MAX_MMS:.2f} mm/s ({WS_MIN_MMS * MM_S_TO_IPM:.1f} – {WS_MAX_MMS * MM_S_TO_IPM:.1f} IPM)<br>
                Validated WFS: {WFS_MIN_MMS:.2f} – {WFS_MAX_MMS:.2f} mm/s ({WFS_MIN_MMS * MM_S_TO_IPM:.1f} – {WFS_MAX_MMS * MM_S_TO_IPM:.1f} IPM)
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.stop()

# ==========================================
# INFERENCE (BACKEND ONLY — METHOD HIDDEN)
# ==========================================
X_in = pd.DataFrame([[ws, wfs, wfs_ws_ratio]], columns=features)

pred_bead_area = float(area_models["Bead_Area_mm2"].predict(X_in)[0])
pred_mir_area = float(area_models["MIR_Area_mm2"].predict(X_in)[0])
pred_mir_area = min(pred_mir_area, pred_bead_area)
pred_waste_area = max(pred_bead_area - pred_mir_area, 0.0)

wastage_pct = (pred_waste_area / pred_bead_area) * 100.0 if pred_bead_area > 0 else 0.0
utilization_pct = 100.0 - wastage_pct

density_g_mm3 = density_g_cm3 / 1000.0
total_mass_g = pred_bead_area * bead_length_mm * density_g_mm3
waste_mass_g = pred_waste_area * bead_length_mm * density_g_mm3
waste_cost_inr = (waste_mass_g / 1000.0) * wire_cost_inr_kg
total_cost_inr = (total_mass_g / 1000.0) * wire_cost_inr_kg

dh_top = max(float(cam_models["dH_Top_mm"]["model"].predict(X_in)[0] + cam_models["dH_Top_mm"]["q_hat"]), 0.05)
dw_left = max(float(cam_models["dW_Left_mm_mean"]["model"].predict(X_in)[0] + cam_models["dW_Left_mm_mean"]["q_hat"]), 0.05)
dw_right = max(float(cam_models["dW_Right_mm_mean"]["model"].predict(X_in)[0] + cam_models["dW_Right_mm_mean"]["q_hat"]), 0.05)
dw_total = dw_left + dw_right

face_passes = int(np.ceil(dh_top / ap_face))
left_passes = int(np.ceil(dw_left / ae_side))
right_passes = int(np.ceil(dw_right / ae_side))

# ==========================================
# UNIFIED OUTPUTS: ALLOWANCES FIRST, THEN WASTAGE
# ==========================================
st.markdown('<div class="section-pill-allowance">MACHINING ALLOWANCES (SAFE CNC ENVELOPE)</div>', unsafe_allow_html=True)
k1, k2, k3, k4 = st.columns(4)
render_kpi(k1, "Top Face-Mill (dH_Top)", f"{dh_top:.2f} mm", f"{face_passes} Z-pass(es) @ ap={ap_face:.2f}", "violet")
render_kpi(k2, "Left Side-Mill (dW_Left)", f"{dw_left:.2f} mm", f"{left_passes} Y-pass(es) @ ae={ae_side:.2f}", "cyan")
render_kpi(k3, "Right Side-Mill (dW_Right)", f"{dw_right:.2f} mm", f"{right_passes} Y-pass(es) @ ae={ae_side:.2f}", "cyan")
render_kpi(k4, "Total Lateral Stock (L + R)", f"{dw_total:.2f} mm", "Covers asymmetrical beads", "violet")

st.markdown(f'<div class="section-pill-wastage">MATERIAL WASTAGE & ECONOMICS — {selected_material.upper()}</div>', unsafe_allow_html=True)
c1, c2, c3, c4, c5 = st.columns(5)
render_kpi(c1, "Predicted Bead Area", f"{pred_bead_area:.2f} mm²", "Total deposited cross-section", "violet")
render_kpi(c2, "Usable MIR Area", f"{pred_mir_area:.2f} mm²", f"{utilization_pct:.2f}% material yield", "emerald", "good")
render_kpi(c3, "Machined Wastage Area", f"{pred_waste_area:.2f} mm²", f"{wastage_pct:.2f}% material loss", "pink", "warn")
render_kpi(c4, f"Waste Mass ({bead_length_mm:.0f} mm)", f"{waste_mass_g:.2f} g", f"Total mass: {total_mass_g:.2f} g", "orange")
render_kpi(c5, "Est. Scrap Wire Cost", f"₹{waste_cost_inr:.2f}", f"Total wire: ₹{total_cost_inr:.2f}", "pink", "warn")

st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# DYNAMIC 2D CROSS-SECTION (MIR STRICTLY INSCRIBED INSIDE BEAD)
# ==========================================
col_plot, col_table = st.columns([1.35, 1.0])

with col_plot:
    st.markdown("#### Predicted Cross-Section & Machining Envelope")
    mir_w = max(np.sqrt(pred_mir_area * 1.8), 1.5)
    mir_h = pred_mir_area / mir_w
    total_h = mir_h + dh_top
    x_peak = mir_w / 2.0

    ratio_h = np.clip(dh_top / total_h, 0.02, 0.98)
    ratio_x_left = np.clip(x_peak / (x_peak + dw_left), 0.05, 0.95)
    ratio_x_right = np.clip((mir_w - x_peak) / ((mir_w - x_peak) + dw_right), 0.05, 0.95)

    p_left = np.log(ratio_h) / np.log(ratio_x_left)
    p_right = np.log(ratio_h) / np.log(ratio_x_right)

    xs_left = np.linspace(-dw_left, x_peak, 150)
    ys_left = total_h * (1.0 - np.power(np.clip((x_peak - xs_left) / (x_peak + dw_left), 0.0, 1.0), p_left))

    xs_right = np.linspace(x_peak, mir_w + dw_right, 150)
    ys_right = total_h * (1.0 - np.power(np.clip((xs_right - x_peak) / ((mir_w - x_peak) + dw_right), 0.0, 1.0), p_right))

    xs = np.concatenate([xs_left, xs_right])
    ys = np.concatenate([ys_left, ys_right])

    fig, ax = plt.subplots(figsize=(6.8, 4.1), dpi=150)
    fig.patch.set_facecolor("#FFFFFF")
    ax.set_facecolor("#FAF5FF")

    pad_x = 1.4
    ax.axhline(0, color="#1E1B4B", linewidth=2.2)
    ax.fill_between([-dw_left - pad_x, mir_w + dw_right + pad_x], -0.75, 0, color="#CBD5E1", hatch="///", edgecolor="#64748B")

    ax.fill_between(xs, 0, ys, color="#FB7185", alpha=0.38, label="Machined Wastage Stock")
    ax.plot(xs, ys, color="#BE123C", linewidth=2.4, label="As-Deposited Bead Envelope")

    mir_rect = patches.Rectangle(
        (0, 0), mir_w, mir_h, linewidth=2.2, edgecolor="#047857", facecolor="#10B981", alpha=0.78, label="Usable MIR Core"
    )
    ax.add_patch(mir_rect)
    ax.text(
        mir_w / 2.0, mir_h / 2.0,
        f"MIR\n{pred_mir_area:.2f} mm²",
        ha="center", va="center", fontsize=10.5, fontweight="bold", color="#FFFFFF"
    )

    ax.annotate(
        "", xy=(x_peak, total_h), xytext=(x_peak, mir_h),
        arrowprops=dict(arrowstyle="<->", color="#4338CA", lw=1.8)
    )
    ax.text(
        x_peak + 0.16, mir_h + dh_top / 2.0,
        f"dH_Top = {dh_top:.2f} mm",
        va="center", fontsize=9, fontweight="bold", color="#312E81"
    )

    y_arrow = mir_h * 0.35
    ax.annotate("", xy=(-dw_left, y_arrow), xytext=(0, y_arrow), arrowprops=dict(arrowstyle="<->", color="#9F1239", lw=1.6))
    ax.text(-dw_left / 2.0, y_arrow + 0.20, f"dW_L\n{dw_left:.2f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#9F1239")

    ax.annotate("", xy=(mir_w, y_arrow), xytext=(mir_w + dw_right, y_arrow), arrowprops=dict(arrowstyle="<->", color="#9F1239", lw=1.6))
    ax.text(mir_w + dw_right / 2.0, y_arrow + 0.20, f"dW_R\n{dw_right:.2f}", ha="center", va="bottom", fontsize=8.5, fontweight="bold", color="#9F1239")

    ax.set_xlim(-dw_left - pad_x, mir_w + dw_right + pad_x)
    ax.set_ylim(-0.7, total_h + 1.0)
    ax.set_xlabel("Transverse Width, Y (mm)", fontweight="bold", color="#1E293B")
    ax.set_ylabel("Build Height, Z (mm)", fontweight="bold", color="#1E293B")
    ax.set_title(
        f"{selected_material} | WS = {ws:.2f} mm/s ({ws_ipm:.1f} IPM) | WFS = {wfs:.2f} mm/s ({wfs_ipm:.1f} IPM)",
        fontsize=9.8, fontweight="bold", color="#1E1B4B"
    )
    ax.legend(loc="upper right", fontsize=8.5, frameon=True, facecolor="#FFFFFF", edgecolor="#E2E8F0")
    ax.grid(True, linestyle="--", alpha=0.35, color="#94A3B8")
    st.pyplot(fig)

with col_table:
    st.markdown("#### Process Plan Summary Sheet")
    summary_df = pd.DataFrame([
        {"Parameter": "Selected Alloy", "Value": selected_material, "Unit": "-"},
        {"Parameter": "Alloy Density", "Value": f"{density_g_cm3:.2f}", "Unit": "g/cm³"},
        {"Parameter": "Filler Wire Cost", "Value": f"₹{wire_cost_inr_kg:.2f}", "Unit": "INR/kg"},
        {"Parameter": "Weld Speed (WS)", "Value": f"{ws:.2f} ({ws_ipm:.2f} IPM)", "Unit": "mm/s"},
        {"Parameter": "Wire Feed Speed (WFS)", "Value": f"{wfs:.2f} ({wfs_ipm:.2f} IPM)", "Unit": "mm/s"},
        {"Parameter": "WFS / WS Ratio", "Value": f"{wfs_ws_ratio:.2f}", "Unit": "-"},
        {"Parameter": "Top Face-Mill Allowance (dH_Top)", "Value": f"{dh_top:.2f}", "Unit": "mm"},
        {"Parameter": "Left Side-Mill Allowance (dW_Left)", "Value": f"{dw_left:.2f}", "Unit": "mm"},
        {"Parameter": "Right Side-Mill Allowance (dW_Right)", "Value": f"{dw_right:.2f}", "Unit": "mm"},
        {"Parameter": "Recommended CNC Passes (Top / L / R)", "Value": f"{face_passes} / {left_passes} / {right_passes}", "Unit": "passes"},
        {"Parameter": "Predicted Bead Area", "Value": f"{pred_bead_area:.2f}", "Unit": "mm²"},
        {"Parameter": "Usable MIR Area", "Value": f"{pred_mir_area:.2f}", "Unit": "mm²"},
        {"Parameter": "Machined Wastage Area", "Value": f"{pred_waste_area:.2f}", "Unit": "mm²"},
        {"Parameter": "Material Utilization", "Value": f"{utilization_pct:.2f}", "Unit": "%"},
        {"Parameter": f"Machined Waste Mass (L={bead_length_mm:.0f} mm)", "Value": f"{waste_mass_g:.2f}", "Unit": "g"},
        {"Parameter": f"Est. Scrap Wire Cost (L={bead_length_mm:.0f} mm)", "Value": f"₹{waste_cost_inr:.2f}", "Unit": "INR"},
    ])
    st.dataframe(summary_df, use_container_width=True, hide_index=True)

    csv_buf = io.StringIO()
    summary_df.to_csv(csv_buf, index=False)
    st.download_button(
        label="Download Process Plan Sheet (CSV)",
        data=csv_buf.getvalue(),
        file_name=f"WAAM_Plan_WS{ws:.2f}_WFS{wfs:.2f}.csv",
        mime="text/csv",
        use_container_width=True,
    )
