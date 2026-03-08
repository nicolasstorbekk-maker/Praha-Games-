# app.py
# Lillatur Bingo – Tihlde Pythons Praha-tur 🍺
# Kjør med: streamlit run app.py

import streamlit as st

from bingo_logic import new_board, check_bingo, count_marked
from styles import CSS

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Praha Bingo 🍺",
    page_icon="🍺",
    layout="centered",
)

st.markdown(CSS, unsafe_allow_html=True)


# ── Session state helpers ─────────────────────────────────────────────────────
def init_state() -> None:
    """Set up (or reset) a fresh bingo game."""
    st.session_state.board = new_board()
    st.session_state.marked = [False] * 25
    st.session_state.bingo = False


if "board" not in st.session_state:
    init_state()


# ── Header ────────────────────────────────────────────────────────────────────
st.markdown('<h1 class="bingo-main-title">🍺 PRAHA GAMES</h1>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Merk av hendelsene etter hvert som de skjer på turen 🇨🇿</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">All hendelser skal filmes for å bli godkjent', unsafe_allow_html=True)


# Progress
done = count_marked(st.session_state.marked)
st.markdown(f'<p class="score-bar">✅ {done} / 25 hendelser fullført — fullfør 20 for å vinne!</p>', unsafe_allow_html=True)
st.progress(done / 25)

st.markdown("<br>", unsafe_allow_html=True)

# ── BINGO letter header row ───────────────────────────────────────────────────
header_cols = st.columns(5)
for col, letter in zip(header_cols, list("BINGO")):
    col.markdown(f'<div class="header-col">{letter}</div>', unsafe_allow_html=True)

# ── 5×5 grid ─────────────────────────────────────────────────────────────────
for row in range(5):
    cols = st.columns(5)
    for col_idx, col in enumerate(cols):
        idx = row * 5 + col_idx
        event = st.session_state.board[idx]
        is_marked = st.session_state.marked[idx]

        label = f"✅ {event}" if is_marked else event

        if is_marked:
            col.markdown(
                f"""
                <style>
                div[data-testid="stHorizontalBlock"]:nth-of-type({row + 3})
                div[data-testid="column"]:nth-child({col_idx + 1}) button {{
                    background-color: rgba(76, 175, 80, 0.2) !important;
                    border-color: #4caf50 !important;
                    color: #7dff7d !important;
                }}
                </style>
                """,
                unsafe_allow_html=True,
            )

        if col.button(label, key=f"cell_{idx}"):
            st.session_state.marked[idx] = not st.session_state.marked[idx]
            st.session_state.bingo = check_bingo(st.session_state.marked)
            st.rerun()

# ── Bingo banner ──────────────────────────────────────────────────────────────
if st.session_state.bingo:
    st.markdown(
        """
        <div class="bingo-banner">
            <h2>🎉 20/25 🍺</h2>
            <p>GRATULERER DU VANT!!!!!!!</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.balloons()

# ── Reset button ──────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
_, col_mid, _ = st.columns([1, 2, 1])
with col_mid:
    if st.button("🔄 Reset bingo", type="secondary", use_container_width=True):
        init_state()
        st.rerun()