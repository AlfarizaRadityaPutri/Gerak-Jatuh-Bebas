import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import time

st.set_page_config(
    page_title="🪂 Simulasi Gerak Jatuh Bebas",
    page_icon="🪂",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
.reportview-container {background: linear-gradient(90deg, #667eea 0%, #764ba2 100%)}
.sidebar .sidebar-content {background: #f0f2f6}
h1 {color: #ffffff; text-align: center; text-shadow: 2px 2px 4px rgba(0,0,0,0.3)}
.metric {background: white; padding: 1rem; border-radius: 10px; box-shadow: 0 4px 6px rgba(0,0,0,0.1)}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def hitung_gerak_jatuh(h0, v0=0, g=9.8, t_max=10):
    t = np.linspace(0, t_max, 200)
    h = h0 + v0 * t - 0.5 * g * t**2
    v = v0 - g * t
    a = -g * np.ones_like(t)
    t_fall = (-v0 + np.sqrt(v0**2 + 2*g*h0))/g if h0 > 0 else 0
    return t, h, v, a, t_fall

def buat_plot(h0, v0=0, g=9.8, t_max=10):
    t, h, v, a, t_fall = hitung_gerak_jatuh(h0, v0, g, t_max)
    
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=t, y=h, mode='lines', 
                             name='Tinggi (m)', line=dict(color='#e74c3c', width=4)))
    fig1.add_vline(x=t_fall, line_dash="dash", line_color="green", 
                  annotation_text="Mendarat")
    fig1.update_layout(title="📈 Tinggi vs Waktu", 
                      xaxis_title="Waktu (s)", yaxis_title="Tinggi (m)",
                      height=400)
    
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=t, y=v, mode='lines', 
                             name='Kecepatan (m/s)', line=dict(color='#3498db', width=4)))
    fig2.update_layout(title="⚡ Kecepatan vs Waktu", 
                      xaxis_title="Waktu (s)", yaxis_title="Kecepatan (m/s)",
                      height=400)
    
    return fig1, fig2

st.title("🪂 Simulasi Gerak Jatuh Bebas")
st.markdown("### *h = h₀ + v₀t - ½gt²* | *v = v₀ - gt*")

st.sidebar.header("⚙️ Pengaturan Simulasi")
h0 = st.sidebar.slider("Tinggi awal (m)", 0.0, 200.0, 50.0)
v0 = st.sidebar.slider("Kecepatan awal (m/s)", -20.0, 20.0, 0.0)
g = st.sidebar.slider("Percepatan gravitasi (m/s²)", 9.0, 10.0, 9.8)
t_max = st.sidebar.slider("Durasi simulasi (s)", 1.0, 20.0, 8.0)

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Visualisasi Gerak")
    
    if st.button("▶️ Mulai Simulasi", type="primary", use_container_width=True):
        t, h, v, a, t_fall = hitung_gerak_jatuh(h0, v0, g, t_max)
        
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i in range(100):
            progress_bar.progress(i + 1)
            status_text.text(f'Simulasi {i+1}% selesai...')
            time.sleep(0.02)
        
        status_text.text('✅ Simulasi selesai!')
    
    fig1, fig2 = buat_plot(h0, v0, g, t_max)
    st.plotly_chart(fig1, use_container_width=True)
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("📋 Hasil Perhitungan")
    
    t, h, v, a, t_fall = hitung_gerak_jatuh(h0, v0, g, t_max)
    
    colA, colB = st.columns(2)
    with colA:
        st.metric("⏱️ Waktu mendarat", f"{t_fall:.2f} s")
    with colB:
        st.metric("💨 Kecepatan mendarat", f"{abs(v[int(t_fall*20)]):.2f} m/s")
    
    df_data = pd.DataFrame({
        'Waktu (s)': np.round(t[::20], 1),
        'Tinggi (m)': np.round(h[::20], 1),
        'Kecepatan (m/s)': np.round(v[::20], 1)
    })
    st.dataframe(df_data, use_container_width=True)

st.markdown("---")
st.subheader("❓ Tes Pemahaman")

col1, col2 = st.columns(2)
with col1:
    soal = "Bola dari h=20m (v₀=0), berapa kecepatan saat mendarat?"
    jawaban = st.radio(soal, ["14 m/s", "20 m/s", "25 m/s", "30 m/s"], key="quiz1")

with col2:
    jawaban_benar = 20
    if jawaban == f"{jawaban_benar} m/s":
        st.success("✅ Benar! v = √(2gh)")
    else:
        st.info("💡 Petunjuk: v = √(2gh)")

st.markdown("---")
st.markdown("*Simulasi Fisika - Gerak Jatuh Bebas*")
