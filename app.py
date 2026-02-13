import streamlit as st
from datetime import date
import time
import base64
import streamlit as st

# ==============================
# BACKGROUND VIDEO
# ==============================
def add_bg_video(video_file):
    with open(video_file, "rb") as video:
        video_bytes = video.read()
    video_base64 = base64.b64encode(video_bytes).decode()

    st.markdown(
        f"""
        <style>
        .stApp {{
            background: none;
        }}

        #bg-video {{
            position: fixed;
            right: 0;
            bottom: 0;
            min-width: 100%;
            min-height: 100%;
            z-index: -2;
        }}

        /* Pastikan semua konten di depan */
        .block-container {{
            position: relative;
            z-index: 10;
        }}
        </style>

        <video autoplay muted loop id="bg-video">
            <source src="data:video/mp4;base64,{video_base64}" type="video/mp4">
        </video>
        """,
        unsafe_allow_html=True
    )


# ==============================
# STICKER ATAS (LEBIH BESAR)
# ==============================
with open("depositphotos_660660194-stock-illustration-repeat-seamless-pattern-cute-bear.jpg", "rb") as f:
    img_data = f.read()
img_base64 = base64.b64encode(img_data).decode()

st.markdown(f"""
<style>
.love-box {{
    background-image: url("data:image/jpg;base64,{img_base64}");
    background-size: cover;
    background-position: center;
    padding: 40px;
    border-radius: 20px;
    text-align: center;
    color: white;
    box-shadow: 0px 10px 40px rgba(0,0,0,0.5);
    margin-bottom: 30px;
}}

.love-box h1 {{
    color: #ff4b4b;
    text-shadow: 0px 0px 10px white;
}}

.love-box p {{
    font-size: 20px;
    text-shadow: 0px 0px 8px black;
}}
</style>

<div class="love-box">
    <h1>Selamat Valentine ❤️</h1>
    <p><b>EBUS</b></p>
    <p><b>Mariana Sulastri Johan</b></p>
    <p>Genap { (date.today() - date(2025,2,14)).days } hari ❤️</p>
</div>
""", unsafe_allow_html=True)

# ==============================
# BACKGROUND MUSIC
# ==============================
def add_bg_music(music_file):
    with open(music_file, "rb") as f:
        data = f.read()
    b64 = base64.b64encode(data).decode()

    audio_html = f"""
        <audio autoplay loop>
            <source src="data:audio/mp3;base64,{b64}" type="audio/mp3">
        </audio>
    """

    st.markdown(audio_html, unsafe_allow_html=True)
    # Inisialisasi state
if "no_click" not in st.session_state:
    st.session_state.no_click = 0

if "yes_click" not in st.session_state:
    st.session_state.yes_click = 0

if "show_media" not in st.session_state:
    st.session_state.show_media = False





# ==============================
# PERTANYAAN
# ==============================
st.markdown("<h2 style='text-align:center;'>Enu sayang saya? </h2>", unsafe_allow_html=True)


# Hitung skala
no_scale = max(0.3, 1 - (st.session_state.no_click * 0.1))
yes_scale = 1 + (st.session_state.no_click * 0.5)  # semakin besar drastis

# CSS dinamis
st.markdown(f"""
<style>
.yes-btn button {{
    transform: scale({yes_scale});
    transition: 0.3s ease-in-out;
}}

.no-btn button {{
    transform: scale({no_scale});
    transition: 0.3s ease-in-out;
}}
.center-buttons {{
    display: flex;
    justify-content: center;
    gap: 50px;
    margin-top: 20px;
}}
</style>
""", unsafe_allow_html=True)

# Layout tengah berdampingan
st.markdown('<div class="center-buttons">', unsafe_allow_html=True)

col1, col2 = st.columns([1,1])

with col1:
    st.markdown('<div class="yes-btn">', unsafe_allow_html=True)
    if st.button("💘 IYA"):
        st.session_state.show_media = True
    st.markdown('</div>', unsafe_allow_html=True)

with col2:
    st.markdown('<div class="no-btn">', unsafe_allow_html=True)
    if st.button("😝 TIDAK"):
        if st.session_state.no_click < 10:
            st.session_state.no_click += 1
    st.markdown('</div>', unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)


# ==============================
# TAMPILKAN FOTO + VIDEO
# ==============================
if st.session_state.show_media:
    st.markdown("<h2 style='text-align:center;color:red;'>SIPPPPPPPPP</h2>", unsafe_allow_html=True)
    
    st.image("WhatsApp Image 2026-02-14 at 00.00.35.jpeg", use_container_width=True)

    st.markdown("### 🎥 Video Kenangan")

    video_cols = st.columns(3)
    
    with video_cols[0]:
        st.video("1.mp4")
    with video_cols[1]:
        st.video("2.mp4")
    with video_cols[2]:
        st.video("3.mp4")



# ==============================
# PAGE CONFIG
# ==============================
st.set_page_config(page_title="Untuk Ebus ❤️", page_icon="💖")

add_bg_video("1.mp4")
add_bg_music("delosound-cartoon-funny-462261.mp3")



# ==============================
# STYLE TAMBAHAN
# ==============================
st.markdown("""
    <style>
    .title {
        text-align: center;
        font-size: 42px;
        color: #ff4b4b;
        font-weight: bold;
        text-shadow: 0px 0px 10px rgba(255,255,255,0.8);
    }

    .love {
        text-align: center;
        font-size: 20px;
        color: white;
        text-shadow: 0px 0px 8px black;
    }

    .stButton>button {
        display: block;
        margin: auto;
        background-color: #ff4b4b;
        color: white;
        border-radius: 10px;
        padding: 10px 20px;
    }
    </style>
""", unsafe_allow_html=True)


# ==============================
# CONTENT
# ==============================

if st.button("Coba tekan saya"):
    st.balloons()
    time.sleep(1)
    st.markdown("""

    
    Hallo enu, sebelumnya maaf untuk apa yang saya kasih kayaknya kurang sekali.  
    Karena yaahhh enu tau saya juga tidak bisa seromantis itu.  
    Tidak bisa seperti orang lain yang hidupnya sudah mapan.  
    Tidak bisa jadi yang terbaiklah intinya.  

    Tapi terima kasih banyak enu sudah sabar dengan saya.  
    Terima kasih sudah mau dengar semua cerita saya walaupun enu enek.  
    Terima kasih juga sudah tahan satu tahun ini dengan saya.  

    Untuk hadiahnya saya pastikan menyusul setelah program ini   
    Selamat hari Valentine dan selamat satu tahun kita.  

    Semoga lancar semuanya — KKN-nya enu, skripsinya saya.  
    Semoga cepat ketemu lagi.  

    Love you 
    """)

st.caption("Dibuat dengan pusing ulu wkwkwk ")
