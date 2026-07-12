import streamlit as st

st.title("JAEIS2026")

if st.button("押してみて"):
    st.write("ボタンを押しましt。")
import random
import streamlit as st

st.set_page_config(
    page_title="じゃんけんゲーム",
    page_icon="✊",
    layout="centered",
)

# -------------------------
# 初期設定
# -------------------------
CHOICES = {
    "グー": "✊",
    "チョキ": "✌️",
    "パー": "✋",
}

if "player_score" not in st.session_state:
    st.session_state.player_score = 0

if "computer_score" not in st.session_state:
    st.session_state.computer_score = 0

if "draw_count" not in st.session_state:
    st.session_state.draw_count = 0

if "message" not in st.session_state:
    st.session_state.message = "手を選んで勝負してください。"

if "player_choice" not in st.session_state:
    st.session_state.player_choice = None

if "computer_choice" not in st.session_state:
    st.session_state.computer_choice = None


# -------------------------
# 勝敗判定
# -------------------------
def judge(player: str, computer: str) -> str:
    """プレイヤーとコンピュータの手から勝敗を判定する。"""
    if player == computer:
        return "draw"

    winning_patterns = {
        ("グー", "チョキ"),
        ("チョキ", "パー"),
        ("パー", "グー"),
    }

    if (player, computer) in winning_patterns:
        return "win"

    return "lose"


def play(player_choice: str) -> None:
    """じゃんけんを1回実行する。"""
    computer_choice = random.choice(list(CHOICES.keys()))
    result = judge(player_choice, computer_choice)

    st.session_state.player_choice = player_choice
    st.session_state.computer_choice = computer_choice

    if result == "win":
        st.session_state.player_score += 1
        st.session_state.message = "🎉 あなたの勝ちです！"
    elif result == "lose":
        st.session_state.computer_score += 1
        st.session_state.message = "😢 コンピュータの勝ちです。"
    else:
        st.session_state.draw_count += 1
        st.session_state.message = "🤝 あいこです。"


def reset_game() -> None:
    """得点と表示を初期化する。"""
    st.session_state.player_score = 0
    st.session_state.computer_score = 0
    st.session_state.draw_count = 0
    st.session_state.message = "手を選んで勝負してください。"
    st.session_state.player_choice = None
    st.session_state.computer_choice = None


# -------------------------
# 画面表示
# -------------------------
st.title("✊ じゃんけんゲーム")
st.write("グー・チョキ・パーの中から、自分の手を選んでください。")

st.divider()

# 得点表示
score_col1, score_col2, score_col3 = st.columns(3)

with score_col1:
    st.metric("あなた", st.session_state.player_score)

with score_col2:
    st.metric("あいこ", st.session_state.draw_count)

with score_col3:
    st.metric("コンピュータ", st.session_state.computer_score)

st.divider()

st.subheader("あなたの手")

button_col1, button_col2, button_col3 = st.columns(3)

with button_col1:
    if st.button("✊ グー", use_container_width=True):
        play("グー")

with button_col2:
    if st.button("✌️ チョキ", use_container_width=True):
        play("チョキ")

with button_col3:
    if st.button("✋ パー", use_container_width=True):
        play("パー")

st.divider()

# 選択結果
result_col1, result_col2 = st.columns(2)

with result_col1:
    st.subheader("あなた")
    if st.session_state.player_choice:
        st.markdown(
            f"<div style='font-size:80px;text-align:center;'>"
            f"{CHOICES[st.session_state.player_choice]}</div>",
            unsafe_allow_html=True,
        )
        st.write(f"**{st.session_state.player_choice}**")
    else:
        st.markdown(
            "<div style='font-size:80px;text-align:center;'>❓</div>",
            unsafe_allow_html=True,
        )

with result_col2:
    st.subheader("コンピュータ")
    if st.session_state.computer_choice:
        st.markdown(
            f"<div style='font-size:80px;text-align:center;'>"
            f"{CHOICES[st.session_state.computer_choice]}</div>",
            unsafe_allow_html=True,
        )
        st.write(f"**{st.session_state.computer_choice}**")
    else:
        st.markdown(
            "<div style='font-size:80px;text-align:center;'>❓</div>",
            unsafe_allow_html=True,
        )

st.info(st.session_state.message)

st.divider()

if st.button("ゲームをリセット", type="secondary", use_container_width=True):
    reset_game()
    st.rerun()
