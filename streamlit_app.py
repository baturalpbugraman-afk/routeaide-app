import streamlit as st
import time

# Sayfa Ayarları
st.set_page_config(page_title="RouteAide - AI Travel Planner", layout="wide")

# Uygulama Başlığı ve Stil
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #007BFF;
        color: white;
    }
    .hotel-card {
        padding: 20px;
        border-radius: 10px;
        background-color: white;
        box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }
    </style>
    """, unsafe_allow_html=True)

st.title("🌐 RouteAide: Akıllı Seyahat Asistanı")
st.subheader("Hayalindeki tatili planlamaya sadece bir cümleyle başla.")

# --- 1. AŞAMA: AI CHAT / ARAMA ÇUBUĞU ---
user_input = st.text_input("Nereye gitmek istersin?", placeholder="Örn: Haftaya Roma'ya gitmek istiyorum...")

if user_input:
    st.info(f"🔍 '{user_input}' için en iyi seçenekler hazırlanıyor...")
    
    # --- 2. AŞAMA: FİLTRELEME SORULARI ---
    col1, col2, col3 = st.columns(3)
    with col1:
        budget = st.selectbox("Bütçeniz nedir?", ["Ekonomik", "Orta Segment", "Lüks"])
    with col2:
        days = st.number_input("Kaç gün kalacaksınız?", min_value=1, max_value=30, value=3)
    with col3:
        hobbies = st.multiselect("Hobileriniz neler?", ["Basketbol", "Kahve", "Müzeler", "Gece Hayatı", "Doğa"])

    # --- 3. AŞAMA: OTEL VE PLAN SUNUMU ---
    st.divider()
    st.header("Sizin İçin Seçtiğimiz Oteller ve Özel Planlar")
    
    # Örnek Otel Verisi (Normalde bu veritabanından gelir)
    hotels = [
        {
            "ad": "Grand Hotel Roma",
            "fiyat": "150€ / gece",
            "hobi_uyum": "Basketbol & Kahve",
            "plan": "Sabah: Otelin arkasındaki halk sahasında basketbol. Öğle: 2 dk yürüme mesafesindeki antik kahveci.",
            "img": "https://via.placeholder.com/300x150?text=Grand+Hotel+Roma"
        },
        {
            "ad": "Trastevere Art House",
            "fiyat": "90€ / gece",
            "hobi_uyum": "Sanat & Gece Hayatı",
            "plan": "Sabah: Trastevere sokaklarında sanat turu. Akşam: Bölgedeki en iyi jazz kulübüne öncelikli giriş.",
            "img": "https://via.placeholder.com/300x150?text=Trastevere+Art+House"
        }
    ]

    for hotel in hotels:
        with st.container():
            st.markdown(f"""
            <div class="hotel-card">
                <h3>🏨 {hotel['ad']}</h3>
                <p>💰 <b>Fiyat:</b> {hotel['fiyat']} | ⭐ <b>Uyum:</b> {hotel['hobi_uyum']}</p>
                <hr>
                <h4>🗺️ AI Tur Rehberi Planı:</h4>
                <p>{hotel['plan']}</p>
            </div>
            """, unsafe_allow_html=True)
            
            # --- 4. AŞAMA: SEPET SİSTEMİ ---
            if st.button(f"{hotel['ad']} Otelini Sepete Ekle"):
                st.success(f"✅ {hotel['ad']} sepete eklendi! Bu seçenek 20 dakika boyunca sizin için ayrıldı.")
                
                # Sayaç simülasyonu
                with st.empty():
                    for mins in range(20, 0, -1):
                        st.warning(f"⏳ Kalan Süre: {mins} dakika")
                        time.sleep(1) # Gerçek uygulamada bu arka planda çalışır

# --- YAN PANEL: SEPETİM ---
with st.sidebar:
    st.header("🛒 Sepetim")
    st.write("Henüz bir otel seçmediniz.")
    st.divider()
    st.write("⚠️ Ödeme işlemlerinizi harici platformlar üzerinden yapacaksınız.")
