import streamlit as st

from number_guessing_game import (
    HINTS, MAX_ATTEMPTS, MAX_NUMBER, MIN_NUMBER,
    check_guess, generate_secret_number, is_valid_guess,
)

st.set_page_config(page_title="Number Guessing Game", page_icon="🎯", layout="wide")


def reset_game():
    st.session_state.update(
        secret=generate_secret_number(), history=[], low=MIN_NUMBER, high=MAX_NUMBER,
        game_over=False, feedback=None, balloons=False,
    )


if "secret" not in st.session_state:
    reset_game()
    st.session_state.best = None
    st.session_state.dark = False
    st.session_state.popup = True


def submit_guess():
    s = st.session_state
    guess = s.guess
    if s.game_over:
        return
    if guess is None or not is_valid_guess(guess):
        s.feedback = ("hint", "✏️", "Enter a number", f"Type a number from {MIN_NUMBER} to {MAX_NUMBER}.")
        return
    used = len(s.history) + 1
    result = check_guess(guess, s.secret)
    if result == "correct":
        s.history.append((guess, "Correct!", "ok"))
        s.best = used if s.best is None else min(s.best, used)
        s.game_over = s.balloons = True
        s.feedback = ("win", "🎉", "You Won!", f"Secret number: {s.secret} | Attempts: {used}")
        return
    if result == "high":
        s.history.append((guess, "Too High", "high"))
        s.high = min(s.high, guess - 1)
        advice = "Try a smaller number."
    else:
        s.history.append((guess, "Too Low", "low"))
        s.low = max(s.low, guess + 1)
        advice = "Try a larger number."
    s.feedback = ("hint", "💡", HINTS[result].title(), f"Hint: {guess} is too {result}! {advice}")
    if used >= MAX_ATTEMPTS:
        s.game_over = True
        s.feedback = ("over", "❌", "Game Over!", f"The correct number was {s.secret}.")


def steps_html():
    steps = [f"Computer picks a number between <b>{MIN_NUMBER} and {MAX_NUMBER}</b>.", "Enter your guess.",
             "Follow Higher / Lower hints.", f"Guess within <b>{MAX_ATTEMPTS} tries</b> to win!"]
    return "".join(f'<div class="step"><i>{n}</i><div>{t}</div></div>' for n, t in enumerate(steps, 1))


def set_popup(show):
    st.session_state.popup = show


def toggle_theme():
    st.session_state.dark = not st.session_state.dark


# ---------- Theme ----------
if st.session_state.dark:
    tokens = "--bg:#0f1020;--card:#191a30;--line:#30325a;--text:#f1f0ff;--muted:#a5a6c9;--soft:#27284a;--accent:#c4b5fd;--blob:#1d1b42;"
else:
    tokens = "--bg:#f6f5fe;--card:#ffffff;--line:#e4e1f7;--text:#1b1854;--muted:#4b4a75;--soft:#ebe7fd;--accent:#4317c9;--blob:#e3defd;"

st.markdown("<style>:root{" + tokens + "}</style>", unsafe_allow_html=True)
st.markdown("""<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800&display=swap');
header[data-testid="stHeader"], #MainMenu, footer, [data-testid="InputInstructions"],
[data-testid="stHeaderActionElements"] {display:none !important;}
.stApp {background:radial-gradient(circle at 0 0,var(--blob) 0 130px,transparent 131px),
  radial-gradient(circle at 100% 8%,var(--blob) 0 100px,transparent 101px),
  radial-gradient(circle at 100% 100%,var(--blob) 0 150px,transparent 151px),var(--bg);}
.stApp, .stApp p, .stApp div, .stApp button, .stApp input {font-family:'Inter',sans-serif;}
.stApp {color:var(--text);}
.block-container {max-width:1000px !important; padding:1rem 1rem 2rem !important;}

/* Header */
.st-key-header {position:relative; text-align:center; margin-bottom:.5rem;}
.title {display:flex; justify-content:center; align-items:center; gap:14px;
  font-size:2.6rem; font-weight:800; color:var(--text);}
.title em {font-style:normal; color:#6d45e8;}
.title .sep {display:none;}
.subtitle {color:var(--muted); font-size:1.05rem; margin-top:.3rem;}
.subtitle b {background:#6d45e8; color:#fff; border-radius:6px; padding:1px 8px;}
.st-key-info {display:none;}

/* Cards */
.st-key-game, .st-key-howto {background:var(--card); border:1px solid var(--line);
  border-radius:20px; padding:1.25rem; box-shadow:0 10px 28px rgba(76,45,190,.09);}
.stats {display:flex; align-items:center; background:var(--bg); border-radius:14px; padding:.7rem;}
.attempts {display:flex; align-items:center; gap:12px; padding-right:1.2rem;
  border-right:2px solid var(--line);}
.trophy {width:54px; height:54px; border-radius:13px; background:#5b36d6;
  display:flex; align-items:center; justify-content:center; font-size:1.6rem;}
.attempts small {display:block; font-weight:600; color:var(--muted);}
.attempts strong {font-size:1.6rem; color:var(--text);}
.hearts {flex:1; text-align:center; color:var(--muted); font-size:.85rem;}
.hearts div {display:flex; justify-content:center; gap:6px; font-size:1.7rem; line-height:1.2;}
.hearts span {color:#f4224e;}
.hearts span.used {color:#cfccdd;}
.ask {font-size:1.15rem; font-weight:700; margin-top:.3rem;}

/* Form */
.st-key-game [data-testid="stForm"] {border:0; padding:0;}
.st-key-game [data-testid="stNumberInputContainer"] {height:54px; background:var(--card);
  border:2px solid var(--line); border-radius:13px;}
.st-key-game [data-testid="stNumberInput"] input,
.st-key-game [data-testid="stNumberInput"] button {background:var(--card); color:var(--text);}
.st-key-game input::placeholder {color:var(--muted); opacity:.6;}
[data-testid="stFormSubmitButton"], [data-testid="stFormSubmitButton"] button {width:100% !important;}
[data-testid="stFormSubmitButton"] button {min-height:58px; border:0; border-radius:13px; color:#fff;
  background:linear-gradient(180deg,#6d45e0,#4c2bc4); box-shadow:0 5px 14px rgba(76,43,196,.3);}
[data-testid="stFormSubmitButton"] button p {font-size:1.1rem; font-weight:700;}

/* Hint, safe zone, history */
.hint {display:flex; align-items:center; gap:16px; background:var(--soft); border:1.5px solid var(--line);
  border-radius:14px; padding:.8rem 1rem;}
.hint .ico {font-size:2rem;}
.hint strong {display:block; font-size:1.15rem; color:var(--accent);}
.hint.win {background:#dcfce7; color:#14532d;} .hint.win strong {color:#14532d;}
.hint.over {background:#fee2e2; color:#7f1d1d;} .hint.over strong {color:#7f1d1d;}
.extras {display:flex; flex-direction:column; gap:.7rem; margin-top:.8rem;}
.zone {order:1; display:flex; align-items:center; gap:10px; font-weight:700;}
.zone span {background:var(--soft); color:var(--accent); border-radius:20px; padding:4px 22px;}
.hist {order:2;}
.hist-head {font-weight:700; margin-bottom:.4rem;}
.badges {display:flex; flex-wrap:wrap; gap:6px;}
.badge {background:var(--soft); border-radius:20px; padding:4px 14px; font-weight:700;}
.high {color:#e8123c;} .low {color:#2563eb;} .ok {color:#16a34a;}
.best {display:none;}

/* How to play */
.howhead {background:#5232cc; color:#fff; border-radius:14px; padding:1.2rem;
  font-size:1.3rem; font-weight:700; margin-bottom:.5rem;}
.step {display:flex; gap:12px; margin-bottom:.9rem; color:inherit;}
.step i {font-style:normal; font-weight:800; min-width:36px; height:36px; border-radius:50%;
  background:var(--soft); color:var(--accent); display:flex; align-items:center; justify-content:center;}

/* Restart */
.st-key-restart_desk button, .st-key-restart_mob button {width:100%; min-height:54px;
  border-radius:999px; background:var(--soft); color:var(--accent); border:2px solid var(--line);}
.st-key-restart_desk button p, .st-key-restart_mob button p {font-weight:700;}
.st-key-restart_desk, .st-key-restart_mob, .st-key-restart_desk div, .st-key-restart_mob div {width:100% !important;}
.st-key-restart_mob {display:none;}

.st-key-theme {position:absolute; top:4px; right:0; z-index:5; width:auto !important;}
.st-key-theme button {border-radius:999px; background:var(--card); color:var(--text); border:1px solid var(--line);}
.st-key-popup {display:none;}

/* ===== Mobile ===== */
@media (max-width:768px) {
  .block-container {padding:.5rem .6rem 2rem !important;}
  .st-key-header [data-testid="stMarkdownContainer"] {margin:0;}
  .title {justify-content:flex-start; gap:10px; background:linear-gradient(90deg,#5232cc,#5b3af0);
    border-radius:16px; padding:.9rem 5.6rem .9rem .8rem; font-size:clamp(.85rem,3.8vw,1.2rem); color:#fff;}
  .title em {color:#fff;}
  .title .sep {display:block; width:2px; height:32px; background:rgba(255,255,255,.6);}
  .st-key-info {display:block; position:absolute; top:12px; right:10px; width:auto !important; z-index:5;}
  .st-key-info button, .st-key-theme button {background:transparent; border:0; color:#fff; padding:.2rem; min-height:32px;}
  .st-key-theme {top:12px; right:46px;}
  .st-key-popup {display:flex; position:fixed; inset:0; z-index:999999; justify-content:center;
    align-items:center; padding:1rem; background:rgba(12,10,35,.75);}
  .st-key-popcard {position:relative; flex:0 0 auto !important; width:100% !important; max-width:350px;
    max-height:90vh; overflow-y:auto; background:var(--card); border-radius:20px; padding:1rem;}
  .st-key-close {position:absolute; top:1.7rem; right:1.6rem; width:auto !important; z-index:2;}
  .st-key-close button {background:rgba(255,255,255,.2); color:#fff; border:0; border-radius:50%;
    min-height:36px; width:36px; padding:0;}
  .subtitle {background:var(--soft); border-radius:14px; padding:.7rem 1.5rem; margin-top:.7rem;
    font-weight:700; color:var(--text);}
  .subtitle b {background:#c4b5fd; color:#3510a8;}
  .st-key-main [data-testid="stColumn"]:has(.st-key-howto) {display:none;}
  .st-key-game {padding:.9rem;}
  .stats {background:transparent; padding:0 0 .6rem; border-bottom:2px solid var(--line); border-radius:0;}
  .attempts {gap:8px; padding-right:.6rem;}
  .attempts small {font-size:.75rem; max-width:80px; line-height:1.2;}
  .attempts strong {font-size:1.35rem;}
  .trophy {width:44px; height:44px; font-size:1.3rem;}
  .hearts div {gap:1px; font-size:clamp(.85rem,4vw,1.3rem);}
  .ask {font-size:1rem;}
  .hist {order:1; border:1.5px solid var(--line); border-radius:14px; overflow:hidden;}
  .hist-head {background:#5232cc; color:#fff; padding:.7rem 1rem; margin:0;}
  .badges {padding:.6rem .8rem;}
  .zone {order:2;}
  .best {order:3; display:flex; justify-content:space-around; background:var(--soft);
    border-radius:14px; padding:.8rem; font-weight:700; color:var(--accent);}
  .st-key-restart_mob {display:block;}
  .st-key-restart_mob button {background:transparent; border-color:#5232cc; border-radius:16px;}
}
</style>""", unsafe_allow_html=True)

s = st.session_state

# ---------- Header ----------
with st.container(key="header"):
    st.markdown(
        '<div class="title"><span>🎯</span><span class="sep"></span>'
        '<span>Number <em>Guessing</em> Game</span></div>'
        f'<div class="subtitle">Can you find the secret number between <b>{MIN_NUMBER}</b> and <b>{MAX_NUMBER}</b>?</div>',
        unsafe_allow_html=True)
    st.button("", icon=":material/help:", key="info", help="How to play",
              on_click=set_popup, args=(True,))
    st.button("", icon=":material/light_mode:" if s.dark else ":material/dark_mode:",
              key="theme", help="Light / Dark mode", on_click=toggle_theme)

# ---------- Mobile rules popup (CSS hides it on laptop) ----------
if s.popup:
    with st.container(key="popup"):
        with st.container(key="popcard"):
            st.markdown('<div class="howhead">🎮 How to Play</div>' + steps_html(), unsafe_allow_html=True)
            st.button("", icon=":material/close:", key="close", on_click=set_popup, args=(False,))

# ---------- Main layout ----------
with st.container(key="main"):
    left, right = st.columns([2.5, 1], gap="medium")

with left:
    with st.container(key="game"):
        used = len(s.history)
        hearts = "<span>♥</span>" * (MAX_ATTEMPTS - used) + '<span class="used">♥</span>' * used
        st.markdown(
            '<div class="stats"><div class="attempts"><div class="trophy">🏆</div><div>'
            f'<small>Attempts Remaining</small><strong>{MAX_ATTEMPTS - used} / {MAX_ATTEMPTS}</strong></div></div>'
            f'<div class="hearts"><div>{hearts}</div>Your Guesses</div></div>',
            unsafe_allow_html=True)
        st.markdown(f'<div class="ask">⚡ Enter your guess ({MIN_NUMBER} to {MAX_NUMBER}):</div>', unsafe_allow_html=True)

        with st.form("guess_form", clear_on_submit=True, border=False):
            st.number_input("Your guess", min_value=MIN_NUMBER, max_value=MAX_NUMBER, value=None, step=1,
                            placeholder="e.g. 50", key="guess", label_visibility="collapsed")
            st.form_submit_button("Submit Guess", icon=":material/send:",
                                  on_click=submit_guess, disabled=s.game_over)

        if s.feedback:
            kind, icon, title, desc = s.feedback
            st.markdown(
                f'<div class="hint {kind}"><div class="ico">{icon}</div>'
                f'<div><strong>{title}</strong>{desc}</div></div>',
                unsafe_allow_html=True)

        badges = "".join(f'<span class="badge">{g} → <span class="{c}">{label}</span></span>'
                         for g, label, c in s.history) or '<span>No guesses yet</span>'
        best = f"{s.best} Attempts" if s.best else "—"
        st.markdown(
            f'<div class="extras"><div class="zone">✅ Current Safe Zone: <span>{s.low} – {s.high}</span></div>'
            f'<div class="hist"><div class="hist-head">🕒 Your Guess History ({used})</div>'
            f'<div class="badges">{badges}</div></div>'
            f'<div class="best"><div>🏆 Your Best Score</div><div>{best}</div></div></div>',
            unsafe_allow_html=True)

        st.button("Restart Game", icon=":material/refresh:", key="restart_mob", on_click=reset_game)

with right:
    with st.container(key="howto"):
        st.markdown('<div class="howhead">🎮 How to Play</div>' + steps_html(), unsafe_allow_html=True)
        st.button("Restart Game", icon=":material/refresh:", key="restart_desk", on_click=reset_game)

if s.balloons:
    st.balloons()
    s.balloons = False