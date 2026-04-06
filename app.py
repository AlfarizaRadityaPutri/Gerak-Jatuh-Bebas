

Copy code
import streamlit as st
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import time

# Config page
st.set_page_config(
    page_title="🪂 Simulasi Gerak Jatuh Bebas",
    page_icon="🪂",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
.reportview-container {background: linear-gradient(90deg, #667eea 0%, #764ba2 100%)}
.sidebar .sidebar-content {background: #f0f2f6}
h1 {color: #1f77b4; text-align: center}
.metric {background: white; padding: 1rem; border-radius: 10px}
</style>
""", unsafe_allow_html=True)

@st.cache_data
def hitung_gerak_jatuh(h0, v0=0, g=9.8, t_max=10):
    """Hitung posisi, kecepatan, percepatan"""
    t = np.linspace(0, t_max, 200)
    h = h0 + v0 * t - 0.5 * g * t**2
    v = v0 - g * t
    a = -g * np.ones_like(t)
    
    # Hitung waktu jatuh ke tanah (h=0)
    t_fall = (-v0 + np.sqrt(v0**2 + 2*g*h0))/g if h0 > 0 else 0
    
    return t, h, v, a, t_fall

def buat_plot(h0, v0=0, g=9.8, t_max=10):
    t, h, v, a, t_fall = hitung_gerak_jatuh(h0, v0, g, t_max)
    
    # Plot posisi vs waktu
    fig1 = go.Figure()
    fig1.add_trace(go.Scatter(x=t, y=h, mode='lines', 
                             name='Tinggi (m)', line=dict(color='#e74c3c', width=4)))
    fig1.add_vline(x=t_fall, line_dash="dash", line_color="green", 
                  annotation_text="Mendarat")
    fig1.update_layout(title="📈 Tinggi vs Waktu", 
                      xaxis_title="Waktu (s)", yaxis_title="Tinggi (m)")
    
    # Plot kecepatan
    fig2 = go.Figure()
    fig2.add_trace(go.Scatter(x=t, y=v, mode='lines', 
                             name='Kecepatan (m/s)', line=dict(color='#3498db', width=4)))
    fig2.update_layout(title="⚡ Kecepatan vs Waktu", 
                      xaxis_title="Waktu (s)", yaxis_title="Kecepatan (m/s)")
    
    return fig1, fig2

# Header
st.title("🪂 Simulasi Gerak Jatuh Bebas")
st.markdown("### *h = h₀ + v₀t - ½gt²* | *v = v₀ - gt*")

# Sidebar - Input Parameter
st.sidebar.header("⚙️ Pengaturan Simulasi")
h0 = st.sidebar.slider("Tinggi awal (m)", 0.0, 200.0, 50.0)
v0 = st.sidebar.slider("Kecepatan awal (m/s)", -20.0, 20.0, 0.0)
g = st.sidebar.slider("Percepatan gravitasi (m/s²)", 9.0, 10.0, 9.8)
t_max = st.sidebar.slider("Durasi simulasi (s)", 1.0, 20.0, 8.0)

# Main content - 2 kolom
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("📊 Visualisasi Gerak")
    
    # Tombol animasi
    if st.button("▶️ Mulai Simulasi", type="primary"):
        t, h, v, a, t_fall = hitung_gerak_jatuh(h0, v0, g, t_max)
        
        # Progress bar animasi
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i in range(100):
            # Update progress
            progress_bar.progress(i + 1)
            status_text.text(f'Simulasi {i+1}% selesai...')
            time.sleep(0.03)
        
        status_text.text('✅ Simulasi selesai!')
    
    # Plot
    fig1, fig2 = buat_plot(h0, v0, g, t_max)
    st.plotly_chart(fig1, use_container_width=True)
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("📋 Hasil Perhitungan")
    
    # Hitung hasil
    t, h, v, a, t_fall = hitung_gerak_jatuh(h0, v0, g, t_max)
    
    # Metrics
    colA, colB = st.columns(2)
    with colA:
        st.metric("⏱️ Waktu mendarat", f"{t_fall:.2f} s")
    with colB:
        st.metric("💨 Kecepatan mendarat", f"{abs(v[int(t_fall*20)]):.2f} m/s")
    
    # Tabel data
    df_data = pd.DataFrame({
        'Waktu (s)': np.round(t[::20], 1),
        'Tinggi (m)': np.round(h[::20], 1),
        'Kecepatan (m/s)': np.round(v[::20], 1)
    })
    st.dataframe(df_data, use_container_width=True)
    
    # Rumus
    st.code("h = {:.1f} + {:.1f}t - ½×{:.1f}t²".format(h0, v0, g))

# Kuis interaktif
st.markdown("---")
st.subheader("❓ Coba Tes Pemahamanmu!")

col1, col2 = st.columns(2)
with col1:
    soal = "Jika bola dilempar ke atas dari h=20m dengan v₀=15 m/s, berapa lama sampai kembali ke tangan?"
    jawaban = st.radio(soal, ["2 s", "3 s", "4 s", "5 s"], key="quiz1")

with col2:
    if jawaban == "3 s":
        st.success("✅ Benar! t = 2v₀/g ≈ 3s")
    else:
        st.error("❌ Salah. Coba lagi!")

# Footer
st.markdown("---")
st.markdown("*Simulasi Gerak Jatuh Bebas - Dibuat dengan Streamlit & Plotly*")
