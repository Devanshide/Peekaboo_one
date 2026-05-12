import os
from pathlib import Path

import streamlit as st

_APP_DIR = Path(__file__).resolve().parent


def _falling_stars_markup(count: int = 45) -> str:
    parts = []
    for i in range(count):
        left = (i * 19 + 13) % 86 + 5
        dur = 12.0 + (i % 9) * 2.0
        delay = (i * 0.35) % 8.0
        height = 14 + (i % 6) * 10
        parts.append(
            f'<span class="falling-star-particle" style="left:{left}%;'
            f"animation-duration:{dur}s;animation-delay:{delay}s;height:{height}px;\"></span>"
        )
    return f'<div class="falling-stars-layer">{"".join(parts)}</div>'


def _falling_hearts_markup(count: int = 22) -> str:
    sym = "\u2665"  # ♥
    parts = []
    for i in range(count):
        left = (i * 23 + 17) % 82 + 8
        dur = 14.0 + (i % 7) * 2.4
        delay = (i * 0.43) % 9.5
        fz = 14 + (i % 6) * 5
        parts.append(
            f'<span class="falling-heart" style="left:{left}%;'
            f'animation-duration:{dur}s;animation-delay:{delay}s;font-size:{fz}px;">{sym}</span>'
        )
    return f'<div class="falling-hearts-layer">{"".join(parts)}</div>'


st.set_page_config(
    page_title="Happy One Month ❤️",
    page_icon="💖",
    layout="wide"
)

_bgm_path = _APP_DIR / "songs" / "bgmusic.mp3"
if _bgm_path.is_file():
    with open(_bgm_path, "rb") as audio_file:
        audio_bytes = audio_file.read()
    st.audio(audio_bytes, format="audio/mp3")

# ---------------- CSS ---------------- #

st.markdown("""
<style>

@import url('https://fonts.googleapis.com/css2?family=Dancing+Script:wght@700&family=Poppins:wght@300;400;500&display=swap');

.stApp {
    background: linear-gradient(to bottom, #0f1021, #1b1c3a, #2d1e40);
    overflow: hidden;
}

html, body, [class*="css"] {
    font-family: 'Poppins', sans-serif;
}

/* STARS */

.stApp::before {
    content: "";
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;

    background-image:
        radial-gradient(white 1px, transparent 1px),
        radial-gradient(white 1px, transparent 1px),
        radial-gradient(#ffd6e7 1px, transparent 1px);

    background-size: 120px 120px;
    background-position: 0 0, 60px 60px, 30px 90px;

    opacity: 0.6;
    animation: twinkle 6s infinite linear;

    z-index: -1;
}

/* TWINKLE ANIMATION */

@keyframes twinkle {
    0% {
        opacity: 0.4;
    }

    50% {
        opacity: 1;
    }

    100% {
        opacity: 0.4;
    }
}

/* Main title */

.main-title {
    font-family: 'Dancing Script', cursive;
    font-size: clamp(45px, 8vw, 85px);
    color: #ff4d88;
    text-align: center;
    margin-top: 80px;
    animation: fadeIn 2s ease-in;
}

/* Subtitle */

.subtitle {
    text-align: center;
    font-size: clamp(18px, 4vw, 24px);
    color: white;
    margin-bottom: 60px;
}

/* Cards */

.card {
    background: rgba(255,255,255,0.12);
    border-radius: 25px;
    padding: 30px;
    text-align: center;
    backdrop-filter: blur(12px);
    box-shadow: 0 8px 30px rgba(0,0,0,0.1);
    transition: 0.3s ease;
    margin: 15px;
}

.card:hover {
    transform: translateY(-10px) scale(1.03);
}

.option-title {
    font-size: clamp(22px, 5vw, 30px);
    color: #ff4d88;
    font-weight: bold;
}

.card p {
    color: black !important;
}                       

/* Footer quote */

.quote {
    text-align:center;
    font-size:26px;
    color:#ff4d88;
    margin-top:60px;
    font-family: 'Dancing Script', cursive;
}

/* Animation */

@keyframes fadeIn {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

/* GLOWING MOON */

.moon {
    position: fixed;
    top: 80px;
    right: 100px;
    width: 120px;
    height: 120px;
    background: #fff8dc;
    border-radius: 50%;
    box-shadow:
        0 0 30px #fff8dc,
        0 0 60px #fff8dc,
        0 0 90px rgba(255,255,255,0.8);

    z-index: -1;
}

/* CLOUDS */

.cloud {
    position: fixed;
    background: rgba(255,255,255,0.08);
    border-radius: 100px;
    width: 220px;
    height: 60px;
    animation: moveClouds 60s linear infinite;
    z-index: -1;
}

.cloud::before,
.cloud::after {
    content: "";
    position: absolute;
    background: rgba(255,255,255,0.08);
    border-radius: 50%;
}

.cloud::before {
    width: 100px;
    height: 100px;
    top: -40px;
    left: 20px;
}

.cloud::after {
    width: 80px;
    height: 80px;
    top: -30px;
    right: 20px;
}

.cloud1 {
    top: 120px;
    left: -300px;
}

.cloud2 {
    top: 250px;
    left: -500px;
    animation-delay: 20s;
}

@keyframes moveClouds {
    from {
        transform: translateX(0);
    }
    to {
        transform: translateX(1800px);
    }
}

/* SHOOTING STARS */

.shooting-star {
    position: fixed;
    top: -10%;
    left: -10%;
    width: 2px;
    height: 100px;
    background: linear-gradient(white, transparent);
    transform: rotate(-45deg);
    animation: shoot 6s linear infinite;
    z-index: -1;
}

@keyframes shoot {

    0% {
        transform: translate(0,0) rotate(-45deg);
        opacity: 1;
    }

    100% {
        transform: translate(1400px,700px) rotate(-45deg);
        opacity: 0;
    }
}

/* FALLING STARS (gentle rain on load & loop) */

.falling-stars-layer {
    position: fixed;
    inset: 0;
    pointer-events: none;
    overflow: hidden;
    z-index: -1;
}

.falling-star-particle {
    position: absolute;
    top: -8%;
    width: 2px;
    background: linear-gradient(
        180deg,
        rgba(255, 255, 255, 1),
        rgba(255, 240, 220, 0.5),
        transparent
    );
    border-radius: 40%;
    box-shadow: 0 0 6px rgba(255, 255, 255, 0.85);
    transform: rotate(18deg);
    animation-name: starFall;
    animation-timing-function: linear;
    animation-iteration-count: infinite;
    opacity: 0;
}

@keyframes starFall {
    0% {
        transform: translateY(0) translateX(0) rotate(18deg);
        opacity: 0;
    }
    5% {
        opacity: 1;
    }
    95% {
        opacity: 0.85;
    }
    100% {
        transform: translateY(115vh) translateX(18px) rotate(18deg);
        opacity: 0;
    }
}

/* FALLING WHITE HEARTS */

.falling-hearts-layer {
    position: fixed;
    inset: 0;
    pointer-events: none;
    overflow: hidden;
    z-index: -1;
}

.falling-heart {
    position: absolute;
    top: -12%;
    color: #ffffff;
    line-height: 1;
    text-shadow:
        0 0 8px rgba(255, 255, 255, 0.95),
        0 0 16px rgba(255, 210, 235, 0.5);
    animation-name: heartFall;
    animation-timing-function: ease-in-out;
    animation-iteration-count: infinite;
    opacity: 0;
    user-select: none;
}

@keyframes heartFall {
    0% {
        transform: translateY(0) translateX(0) rotate(-14deg) scale(1);
        opacity: 0;
    }
    7% {
        opacity: 0.98;
    }
    50% {
        transform: translateY(58vh) translateX(18px) rotate(8deg) scale(1.08);
    }
    93% {
        opacity: 0.92;
    }
    100% {
        transform: translateY(118vh) translateX(-14px) rotate(12deg) scale(1);
        opacity: 0;
    }
}

/* AURORA */

.stApp::after {
    content: "";
    position: fixed;
    width: 150%;
    height: 150%;
    background:
        radial-gradient(circle at 20% 20%, rgba(255,0,150,0.15), transparent 30%),
        radial-gradient(circle at 80% 30%, rgba(0,255,255,0.12), transparent 30%),
        radial-gradient(circle at 50% 80%, rgba(255,255,0,0.08), transparent 30%);

    animation: auroraMove 12s infinite alternate;
    z-index: -2;
}

@keyframes auroraMove {
    from {
        transform: translate(-5%, -5%);
    }

    to {
        transform: translate(5%, 5%);
    }
}

/* SURPRISE POPUP — after ~4s appears, stays ~30s, then fades away */

.surprise-popup-wrap {
    position: fixed;
    inset: 0;
    z-index: 9999;
    display: flex;
    align-items: center;
    justify-content: center;
    pointer-events: none;
    opacity: 0;
    animation: surpriseWrapLifecycle 39s ease-out forwards;
}

@keyframes surpriseWrapLifecycle {
    0%, 10.25% {
        opacity: 0;
    }
    14.2% {
        opacity: 1;
    }
    90.9% {
        opacity: 1;
    }
    100% {
        opacity: 0;
    }
}

.surprise-popup-card {
    background: rgba(255, 255, 255, 0.14);
    backdrop-filter: blur(18px);
    -webkit-backdrop-filter: blur(18px);
    border-radius: 32px;
    padding: 40px 52px;
    box-shadow:
        0 0 50px rgba(255, 77, 136, 0.5),
        0 16px 48px rgba(0, 0, 0, 0.4);
    border: 1px solid rgba(255, 255, 255, 0.35);
    transform: scale(0.45) rotate(-4deg);
    opacity: 0;
    animation: surpriseCardLifecycle 39s forwards;
}

@keyframes surpriseCardLifecycle {
    0%, 10.25% {
        opacity: 0;
        transform: scale(0.45) rotate(-4deg);
    }
    16% {
        opacity: 1;
        transform: scale(1) rotate(0deg);
    }
    88%, 90.9% {
        opacity: 1;
        transform: scale(1) rotate(0deg);
    }
    100% {
        opacity: 0;
        transform: scale(0.88) rotate(2deg);
    }
}

.surprise-popup-text {
    font-family: 'Dancing Script', cursive;
    font-size: clamp(40px, 11vw, 78px);
    color: #ffffff;
    text-align: center;
    font-weight: 700;
    letter-spacing: 0.05em;
    text-shadow:
        0 0 24px rgba(255, 77, 136, 1),
        0 0 48px rgba(255, 150, 200, 0.65),
        0 4px 12px rgba(0, 0, 0, 0.35);
}

/* MOBILE RESPONSIVE */

@media screen and (max-width: 768px) {

    .card {
        padding: 20px;
        margin: 10px 0;
    }

    .letter-text {
        font-size: 24px;
        line-height: 1.6;
    }

    .quote {
        font-size: 20px;
        padding: 0 15px;
    }

    button {
        width: 100% !important;
    }

    .surprise-popup-card {
        padding: 28px 24px;
        border-radius: 24px;
    }

}

</style>
""", unsafe_allow_html=True)

st.markdown('<div class="moon"></div>', unsafe_allow_html=True)

st.markdown("""
<div class="cloud cloud1"></div>
<div class="cloud cloud2"></div>
""", unsafe_allow_html=True)

st.markdown('<div class="shooting-star"></div>', unsafe_allow_html=True)

st.markdown(_falling_stars_markup(), unsafe_allow_html=True)

st.markdown(_falling_hearts_markup(), unsafe_allow_html=True)

st.markdown(
    """
<div class="surprise-popup-wrap">
    <div class="surprise-popup-card">
        <div class="surprise-popup-text">I LOVE YOU ❤️</div>
    </div>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------- HERO SECTION ---------------- #

st.markdown("""
<div class="main-title">
    Happy One Month ❤️
</div>

<div class="subtitle">
    In a sky full of stars... I found you ✨
</div>
""", unsafe_allow_html=True)

# ---------------- MENU ---------------- #

col1, col2, col3 = st.columns(3)

# PHOTO BUTTON
# PHOTO BUTTON
with col1:

    st.markdown("""
    <div class="card">
        <div class="option-title">📸 Our Photos</div>
        <p>Our cutest memories together.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Open Photos 💖"):

        photos = os.listdir("photos")

        for photo in photos:
            st.image(f"photos/{photo}", use_container_width=True)
            
# SONG BUTTON
with col2:

    st.markdown("""
    <div class="card">
        <div class="option-title">🎶 Songs For You</div>
        <p>Every song reminds me of you.</p>
    </div>
    """, unsafe_allow_html=True)

    if st.button("Play Songs 🎵"):
        songs_dir = _APP_DIR / "songs"
        if not songs_dir.is_dir():
            st.warning(
                "Create a **songs** folder next to `app.py` and add your tracks there."
            )
        else:
            audio_ext = (
                ".mp3",
                ".mpeg",
                ".wav",
                ".ogg",
                ".m4a",
                ".flac",
                ".aac",
                ".webm",
            )
            tracks = sorted(
                f
                for f in os.listdir(songs_dir)
                if f.lower().endswith(audio_ext)
            )
            if not tracks:
                st.info(
                    "No audio files in **songs**. Use MP3, MPEG, WAV, OGG, M4A, or similar."
                )
            else:
                for track in tracks:
                    st.subheader(track)
                    st.audio(str(songs_dir / track))

# LOVE LETTER BUTTON
with col3:

    st.markdown("""
    <div class="card">
        <div class="option-title">💌 Love Letters</div>
        <p>Little pieces of my heart.</p>
    </div>
    """, unsafe_allow_html=True)

    open_letters = st.button("Read Letters 💌")

# ---------------- OUR JOURNEY ---------------- #

st.markdown(
    """
<style>
.timeline-title{
    text-align:center;
    font-family: 'Dancing Script', cursive;
    font-size:70px;
    color:white;
    margin-top:70px;
    margin-bottom:50px;
}
div.stButton > button {
    background: rgba(255,255,255,0.12);
    color: white;
    border-radius: 22px;
    border: 1px solid rgba(255,255,255,0.25);
    padding: 18px 30px;
    font-size: 28px;
    backdrop-filter: blur(12px);
    box-shadow: 0 0 25px rgba(255,105,180,0.35);
    transition: 0.3s ease;
    width: 100%;
    margin-bottom: 25px;
}
div.stButton > button:hover {
    transform: scale(1.03);
    box-shadow: 0 0 40px rgba(255,105,180,0.7);
}
.message-box{
    margin-top:20px;
    margin-bottom:40px;
    background: rgba(255,255,255,0.12);
    padding:40px;
    border-radius:30px;
    backdrop-filter: blur(14px);
    box-shadow:0 0 40px rgba(255,105,180,0.4);
}
.message-text{
    font-family: 'Dancing Script', cursive;
    font-size:45px;
    color:white;
    text-align:center;
    line-height:1.8;
}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="timeline-title">Our Journey 🌙</div>
""",
    unsafe_allow_html=True,
)

if "show_met" not in st.session_state:
    st.session_state.show_met = False

if "show_call" not in st.session_state:
    st.session_state.show_call = False

if "show_fight" not in st.session_state:
    st.session_state.show_fight = False

if "show_month" not in st.session_state:
    st.session_state.show_month = False

col1, col2, col3 = st.columns([1, 2, 1])

with col2:

    if st.button("Met You ❤️"):
        st.session_state.show_met = not st.session_state.show_met

    if st.session_state.show_met:
        st.markdown(
            """
<div class="message-box">
<div class="message-text">
The best part of my life was meeting you ❤️<br><br>
I am the luckiest girl in the world to have you ✨
</div>
</div>
""",
            unsafe_allow_html=True,
        )

    if st.button("First Call ☎️"):
        st.session_state.show_call = not st.session_state.show_call

    if st.session_state.show_call:
        st.markdown(
            """
<div class="message-box">
<div class="message-text">
Our first call is still my favorite memory 🌙<br><br>
I never wanted that conversation to end 💖
</div>
</div>
""",
            unsafe_allow_html=True,
        )

    if st.button("First Fight 😭"):
        st.session_state.show_fight = not st.session_state.show_fight

    if st.session_state.show_fight:
        st.markdown(
            """
<div class="message-box">
<div class="message-text">
Even our fights taught me how much I love you ❤️<br><br>
Because losing you was never an option for me ✨
</div>
</div>
""",
            unsafe_allow_html=True,
        )

    if st.button("One Month Together 💖"):
        st.session_state.show_month = not st.session_state.show_month

    if st.session_state.show_month:
        st.markdown(
            """
<div class="message-box">
<div class="message-text">
One month with you felt more beautiful than years 🌙<br><br>
Thank you for making my life magical 💖
</div>
</div>
""",
            unsafe_allow_html=True,
        )

# ---------------- LOVE LETTER PAGE ---------------- #

if open_letters:

    st.markdown("""
    <style>

    .letter-title{
        font-family: 'Dancing Script', cursive;
        font-size: clamp(40px, 8vw, 70px);
        text-align:center;
        color:#ff4d88;
        margin-top:30px;
    }

    .letter-box{
        background: rgba(255,255,255,0.55);
        padding:25px;
        border-radius:25px;
        margin-top:20px;
        box-shadow:0 8px 20px rgba(0,0,0,0.1);
    }

    .letter-text{
        font-family: 'Dancing Script', cursive;
        font-size:32px;
        color:#4a2c2a;
        line-height:1.8;
    }

    /* THIS MAKES OPEN LETTER TEXT BLACK */

    details summary {
        color: white !important;
        font-size: 24px !important;
        font-weight: bold;
    }

    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="letter-title">
        Letters For You 💌
    </div>
    """, unsafe_allow_html=True)

    letters = [

        "Every moment with you feels like a beautiful dream I never want to wake up from.",

        "You walked into my life and suddenly everything became softer, warmer, and happier.",

        "I still smile every time I see your notification pop up on my screen.",

        "You make ordinary days feel magical just by being part of them.",

        "If I had to choose again, I would still choose you in every lifetime.",

        "Sometimes I look at you and wonder how I got so lucky to love someone like you.",

        "Your voice has become my favorite sound in the whole world.",

        "You are not just my favorite person, you are my safest place.",

        "Even forever feels too short when it comes to loving you.",

        "I hope one day you realize how deeply and genuinely you are loved by me."

    ]

    for i, letter in enumerate(letters):

        with st.expander(f"💌 Open Letter {i+1}"):

            st.markdown(f"""
            <div class="letter-box">
                <div class="letter-text">
                    {letter}
                </div>
            </div>
            """, unsafe_allow_html=True)

# ---------------- LOVE QUOTE ---------------- #

st.markdown("""
<div class="quote">
    "You are my today and all of my tomorrows ❤️"
</div>
""", unsafe_allow_html=True)