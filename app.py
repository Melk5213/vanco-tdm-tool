import streamlit as st

st.set_page_config(page_title="Vanco TDM", page_icon="🧪", layout="centered")

st.title("🧪 Vancomycin TDM Tool")
st.markdown("**Hospital Pharmacist Edition**")

col1, col2 = st.columns(2)

with col1:
    age = st.number_input("Age (years)", min_value=18, max_value=120, value=65)
    weight = st.number_input("Actual Body Weight (kg)", min_value=40.0, max_value=200.0, value=70.0)
    height = st.number_input("Height (cm)", min_value=140, max_value=220, value=170)
    sex = st.selectbox("Sex", ["Male", "Female"])

with col2:
    scr = st.number_input("Serum Creatinine (mg/dL)", min_value=0.3, max_value=10.0, value=1.2, step=0.1)
    indication = st.text_input("Indication", "MRSA pneumonia")

if st.button("Calculate Recommendation", type="primary"):
    # CrCl Calculation
    factor = 1.0 if sex == "Male" else 0.85
    ibw = 50 + 0.91 * (height - 152.4) if sex == "Male" else 45.5 + 0.91 * (height - 152.4)
    adj_weight = ibw + 0.4 * (weight - ibw) if weight > 1.3 * ibw else weight
    
    crcl = ((140 - age) * adj_weight * factor) / (72 * scr)
    crcl = max(crcl, 10)
    
    st.success(f"**Creatinine Clearance: {crcl:.1f} mL/min**")
    
    # Dosing
    loading = int(15 * weight)
    st.info(f"**Loading Dose:** {loading} mg IV")
    
    if crcl >= 60:
        maint = int(15 * weight)
        interval = "8-12 hours"
    elif crcl >= 30:
        maint = int(10 * weight)
        interval = "12-24 hours"
    else:
        maint = int(10 * weight)
        interval = "24-48 hours or levels"
    
    st.info(f"**Maintenance Dose:** {maint} mg every {interval}")
    
    # Trough
    trough = st.number_input("Enter measured Trough level (mg/L)", min_value=0.0, max_value=50.0, value=0.0, step=0.1)
    
    if trough > 0:
        if trough < 10:
            st.error("🔴 Trough LOW → Increase dose or decrease interval")
        elif trough > 20:
            st.error("🔴 Trough HIGH → Reduce dose (nephrotoxicity risk)")
        else:
            st.success("🟢 Trough in target range (10-20 mg/L)")

st.caption("For educational & clinical support • Always use clinical judgment")
