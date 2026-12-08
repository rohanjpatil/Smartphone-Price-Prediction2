import altair as alt
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Smartphone Price Predictor", page_icon="📱", layout="wide")

# ---------- Styling (translucent colours, so it works in light and dark mode) ----------
st.markdown("""
<style>
.block-container {padding-top: 2rem; max-width: 1100px;}
.hero {background: linear-gradient(135deg, #2F5BFF 0%, #7C4DFF 100%);
       border-radius: 22px; padding: 28px 32px; color: #fff; margin-bottom: 18px;}
.hero-label {font-size: 14px; letter-spacing: .08em; text-transform: uppercase; opacity: .85;}
.hero-price {font-size: clamp(44px, 8vw, 76px); font-weight: 800; line-height: 1.05; margin: 6px 0 10px;}
.tier {display: inline-block; background: rgba(255,255,255,.22); border-radius: 999px;
       padding: 4px 14px; font-weight: 700; font-size: 14px;}
.gauge {height: 10px; background: rgba(255,255,255,.25); border-radius: 6px; margin-top: 22px; overflow: hidden;}
.gauge-fill {height: 100%; background: #fff; border-radius: 6px;}
.gauge-labels {display: flex; justify-content: space-between; font-size: 12px; opacity: .85; margin-top: 6px;}
.chips {display: flex; flex-wrap: wrap; gap: 8px; margin: 6px 0 18px;}
.chip {background: rgba(128,128,128,.12); color: inherit;
       border: 1px solid rgba(128,128,128,.25); border-radius: 12px; padding: 6px 12px; font-size: 14px;}
.chip b {color: #4C6FFF;}
.empty {border: 2px dashed rgba(128,128,128,.4); border-radius: 22px; padding: 56px 24px;
        text-align: center; color: inherit;}
.empty .big {font-size: 54px;}
</style>
""", unsafe_allow_html=True)

st.title("📱 Smartphone Price Predictor")
st.caption("Build a phone on the left. A multiple linear regression model predicts its price.")


# ---------- Load the model saved from the notebook ----------
@st.cache_resource
def load_model():
    model = joblib.load("model.joblib")
    columns = list(model.feature_names_in_)
    return model, columns


model, columns = load_model()
brand_cols = [c for c in columns if c.startswith("brand_")]
BRANDS = ["Apple"] + [c.replace("brand_", "") for c in brand_cols]

LABELS = {"ram_gb": "RAM", "storage_gb": "Storage", "battery_mah": "Battery", "screen_inches": "Screen size",
          "refresh_rate_hz": "Refresh rate", "rear_camera_mp": "Main camera", "front_camera_mp": "Selfie camera",
          "antutu_score_k": "Benchmark score", "has_5g": "5G", "brand": "Brand"}


def inr(n):
    """Format a number the Indian way, for example 1,07,771."""
    s = str(int(round(abs(n))))
    if len(s) > 3:
        head, tail, groups = s[:-3], s[-3:], []
        while len(head) > 2:
            groups.insert(0, head[-2:])
            head = head[:-2]
        if head:
            groups.insert(0, head)
        s = ",".join(groups + [tail])
    return ("-" if n < 0 else "") + "₹" + s


def tier(p):
    if p < 15000:
        return "Budget"
    if p < 30000:
        return "Mid-range"
    if p < 60000:
        return "Premium"
    return "Flagship"


def to_features(specs):
    row = {c: specs[c] for c in columns if not c.startswith("brand_")}
    for c in brand_cols:
        row[c] = int(specs["brand"] == c.replace("brand_", ""))
    return pd.DataFrame([row])[columns]


def diverging_chart(series):
    d = series.rename_axis("feature").reset_index(name="rupees")
    d["feature"] = d["feature"].map(lambda f: LABELS.get(f, f.replace("brand_", "Brand: ")))
    d["rupees"] = d["rupees"].round(0)
    return (alt.Chart(d).mark_bar(cornerRadiusEnd=4)
            .encode(x=alt.X("rupees:Q", title="Rupees"),
                    y=alt.Y("feature:N", sort=alt.EncodingSortField("rupees", order="descending"), title=None),
                    color=alt.condition(alt.datum.rupees > 0, alt.value("#0E8F7E"), alt.value("#D6403F")),
                    tooltip=["feature", "rupees"])
            .properties(height=max(220, 32 * len(d))))


# ---------- Sidebar: inputs and the Predict button ----------
with st.sidebar:
    st.header("Build a Phone")
    with st.form("phone_form"):
        specs = {
            "brand": st.selectbox("Brand", BRANDS, index=BRANDS.index("Xiaomi") if "Xiaomi" in BRANDS else 0),
            "ram_gb": st.select_slider("RAM (GB)", [4, 6, 8, 10, 12, 14, 16], value=8),
            "storage_gb": st.select_slider("Storage (GB)", [64, 128, 256, 512], value=256),
            "battery_mah": st.slider("Battery (mAh)", 3000, 6000, 5000, 50),
            "screen_inches": st.slider("Screen Size (inches)", 6.0, 7.0, 6.5, 0.1),
            "refresh_rate_hz": st.select_slider("Refresh Rate (Hz)", [60, 90, 120, 144], value=120),
            "rear_camera_mp": st.select_slider("Main Camera (MP)", [12, 13, 48, 50, 64, 108, 200], value=108),
            "front_camera_mp": st.select_slider("Selfie Camera (MP)", [5, 8, 12, 13, 16, 32], value=16),
            "antutu_score_k": st.slider("Antutu Score (thousands)", 20, 2100, 700, 10),
            "has_5g": int(st.toggle("5G Support", value=True)),
        }
        submitted = st.form_submit_button("Predict price", type="primary", width="stretch")

if submitted:
    st.session_state.specs = specs

tab1, tab2 = st.tabs(["Prediction", "How the model thinks"])

with tab1:
    if "specs" not in st.session_state:
        st.markdown('<div class="empty"><div class="big">📱</div><h3>Ready when you are</h3>'
                    'Choose the specs on the left, then press <b>Predict price</b>.</div>', unsafe_allow_html=True)
        st.stop()

    s = st.session_state.specs
    X = to_features(s)
    raw = float(model.predict(X)[0])
    price = max(raw, 5000)
    pos = min(max((price - 5000) / (150000 - 5000), 0), 1) * 100

    st.markdown(f'<div class="hero"><div class="hero-label">Predicted price</div>'
                f'<div class="hero-price">{inr(price)}</div><span class="tier">{tier(price)}</span>'
                f'<div class="gauge"><div class="gauge-fill" style="width:{pos:.0f}%"></div></div>'
                f'<div class="gauge-labels"><span>₹5,000</span><span>₹1,50,000</span></div></div>',
                unsafe_allow_html=True)
    if raw < 5000:
        st.caption("These specs fall below what the model was trained on, so the price is shown at a floor of ₹5,000.")

    chips = [("Brand", s["brand"]), ("RAM", f"{s['ram_gb']} GB"), ("Storage", f"{s['storage_gb']} GB"),
             ("Battery", f"{s['battery_mah']} mAh"), ("Screen", f"{s['screen_inches']} in"),
             ("Refresh", f"{s['refresh_rate_hz']} Hz"), ("Main cam", f"{s['rear_camera_mp']} MP"),
             ("Selfie cam", f"{s['front_camera_mp']} MP"), ("Benchmark", f"{s['antutu_score_k']}k"),
             ("5G", "Yes" if s["has_5g"] else "No")]
    st.markdown('<div class="chips">' + "".join(f'<span class="chip">{k} <b>{v}</b></span>' for k, v in chips)
                + "</div>", unsafe_allow_html=True)

    st.subheader("Price breakdown")
    contrib = pd.Series(model.coef_ * X.iloc[0].values, index=columns)
    brand_total = contrib[brand_cols].sum()
    contrib = contrib.drop(brand_cols)
    contrib["brand"] = brand_total
    st.altair_chart(diverging_chart(contrib), width="stretch")
    st.caption(f"Green bars raise the price and red bars lower it. Start from the intercept ({inr(model.intercept_)}), "
               "add every bar, and you get the predicted price.")

with tab2:
    st.subheader("What each feature is worth")
    st.write("Each bar is the price change in rupees for one extra unit of that feature, with everything else held "
             "constant. Brand bars are compared with Apple, the baseline brand.")
    st.altair_chart(diverging_chart(pd.Series(model.coef_, index=columns)), width="stretch")