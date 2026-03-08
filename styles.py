# styles.py
# All custom CSS for Praha Bingo

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Nunito:wght@400;700;900&display=swap');

html, body, [class*="css"] {
    font-family: 'Nunito', sans-serif;
    background-color: #111111;
    color: #1a1a1a;
}

/* ── Header ── */
h1.bingo-main-title, .bingo-main-title {
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 4.5rem !important;
    letter-spacing: 10px;
    color: #f5c518 !important;
    text-align: center;
    text-shadow: 4px 4px 0px #b8860b, 6px 6px 0px rgba(0,0,0,0.4);
    margin-bottom: 0 !important;
    padding-bottom: 0 !important;
}

.subtitle {
    text-align: center;
    font-size: 0.9rem;
    color: #888;
    margin-bottom: 1.2rem;
}

/* ── Score bar ── */
.score-bar {
    text-align: center;
    font-size: 1rem;
    color: #888;
    margin-bottom: 0.5rem;
}

/* ── BINGO letter headers ── */
.header-col {
    background: #f5c518;
    color: #111111;
    font-family: 'Bebas Neue', sans-serif;
    font-size: 1.6rem;
    letter-spacing: 4px;
    text-align: center;
    border-radius: 8px;
    padding: 6px 0;
    margin-bottom: 6px;
    font-weight: 900;
}

/* ── Bingo cell buttons ── */
div[data-testid="column"] > div > div > div > button {
    width: 100% !important;
    height: 120px !important;
    min-height: 120px !important;
    max-height: 120px !important;
    font-family: 'Nunito', sans-serif !important;
    font-size: 0.74rem !important;
    font-weight: 700 !important;
    border-radius: 10px !important;
    border: 2px solid #333 !important;
    background-color: #1e1e1e !important;
    color: #f0f0f0 !important;
    white-space: normal !important;
    line-height: 1.3 !important;
    padding: 8px 6px !important;
    text-align: center !important;
    transition: all 0.15s ease !important;
    overflow: hidden !important;
    display: flex !important;
    align-items: center !important;
    justify-content: center !important;
    box-sizing: border-box !important;
}

/* Lock all wrapper divs inside each column to the same fixed height */
div[data-testid="column"] > div,
div[data-testid="column"] > div > div,
div[data-testid="column"] > div > div > div {
    height: 120px !important;
    min-height: 120px !important;
    max-height: 120px !important;
    width: 100% !important;
    display: flex !important;
    align-items: stretch !important;
}

/* Force all columns to equal width */
div[data-testid="column"] {
    flex: 1 1 0 !important;
    min-width: 0 !important;
}

div[data-testid="column"] > div > div > div > button:hover {
    border-color: #f5c518 !important;
    background-color: #2a2a2a !important;
    color: #f5c518 !important;
    transform: scale(1.03) !important;
}

/* ── Bingo banner ── */
.bingo-banner {
    background: linear-gradient(135deg, #f5c518, #ff6b35);
    border-radius: 16px;
    padding: 28px;
    text-align: center;
    margin: 1.5rem 0;
    box-shadow: 0 0 50px rgba(245, 197, 24, 0.4);
}

.bingo-banner h2 {
    font-family: 'Bebas Neue', sans-serif !important;
    font-size: 3rem !important;
    color: #111 !important;
    letter-spacing: 4px;
    margin: 0 !important;
}

.bingo-banner p {
    font-size: 1.2rem;
    font-weight: 900;
    color: #111;
    margin: 6px 0 0 0;
}

/* ── Progress bar ── */
.stProgress > div > div > div > div {
    background-color: #f5c518;
}

/* ── Reset button ── */
.stButton > button[kind="secondary"] {
    background-color: transparent !important;
    border: 2px solid #444 !important;
    color: #888 !important;
    font-family: 'Nunito', sans-serif !important;
    font-weight: 700 !important;
    border-radius: 8px !important;
    padding: 8px 20px !important;
}

.stButton > button[kind="secondary"]:hover {
    border-color: #f5c518 !important;
    color: #f5c518 !important;
}

/* ── Hide Streamlit default chrome ── */
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
"""