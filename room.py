import streamlit as st

QUESTIONS = [
    {
        "text": "잠금장치에 적힌 수열은 2, 4, 8, 16입니다. 다음 수는?",
        "answer": "32",
        "hint": "앞의 수에 2를 곱해 보세요.",
        "digit": "7",
    },
    {
        "text": "실험 기록에 H₂O라고 적혀 있습니다. 이 물질의 이름은?",
        "answer": "물",
        "hint": "마시면 생명을 유지하는 액체이며, 얼면 얼음이 됩니다.",
        "digit": "0",
    },
    {
        "text": "출입 카드 3장을 서랍 4개에 각각 넣었습니다. 카드는 모두 몇 장인가요?",
        "answer": "12",
        "hint": "서랍 하나에 카드 3장씩, 서랍은 4개입니다.",
        "digit": "4",
    },
]


def reset_game():
    st.session_state.game_started = True
    st.session_state.question_index = 0
    st.session_state.lives = 3
    st.session_state.digits = []
    st.session_state.hint_shown = False
    st.session_state.status = "playing"


def initialize_game():
    if "game_started" not in st.session_state:
        st.session_state.game_started = False
        st.session_state.status = "playing"


st.set_page_config(page_title="비밀 연구소 탈출", page_icon="🔐")
initialize_game()
st.title("🔐 비밀 연구소 탈출")
st.write("문제를 풀어 숫자를 모으고, 비밀번호를 입력해 탈출하세요.")

if not st.session_state.game_started:
    st.info("문제는 3개입니다. 오답을 입력하면 기회가 줄어듭니다. 힌트는 기회를 사용하지 않습니다.")
    if st.button("게임 시작", type="primary"):
        reset_game()
        st.rerun()
    st.stop()

lives = st.session_state.lives
st.metric("남은 기회", lives)
st.progress(max(0, (3 - lives) / 3))

if st.session_state.status == "playing":
    index = st.session_state.question_index
    if index < len(QUESTIONS):
        question = QUESTIONS[index]
        st.subheader(f"문제 {index + 1} / {len(QUESTIONS)}")
        st.write(question["text"])

        if st.session_state.hint_shown:
            st.info(f"힌트: {question['hint']}")

        with st.form(key=f"answer_form_{index}"):
            answer = st.text_input("답을 입력하세요")
            submitted = st.form_submit_button("정답 확인")

        if submitted:
            if answer.strip().lower() == "h":
                st.session_state.hint_shown = True
                st.rerun()
            elif answer.strip().casefold() == question["answer"].casefold():
                st.session_state.digits.append(question["digit"])
                st.session_state.question_index += 1
                st.session_state.hint_shown = False
                if st.session_state.question_index == len(QUESTIONS):
                    st.session_state.status = "password"
                st.success(f"정답입니다! 숫자 {question['digit']}을(를) 얻었습니다.")
                st.rerun()
            else:
                st.session_state.lives -= 1
                if st.session_state.lives <= 0:
                    st.session_state.lives = 0
                    st.session_state.status = "failed"
                st.error("오답입니다. 기회가 1회 줄었습니다.")
                st.rerun()
        st.caption("힌트를 보려면 답 입력란에 h를 입력하고 정답 확인을 누르세요.")
    else:
        st.session_state.status = "password"
        st.rerun()

if st.session_state.status == "password":
    password = "".join(st.session_state.digits)
    st.success("모든 문제를 풀었습니다. 비밀번호를 입력하세요.")
    st.caption(f"획득한 숫자: {' · '.join(st.session_state.digits)}")
    with st.form("password_form"):
        entered_password = st.text_input("최종 비밀번호")
        submitted = st.form_submit_button("문 열기", type="primary")
    if submitted:
        if entered_password.strip() == password:
            st.session_state.status = "won"
            st.rerun()
        else:
            st.session_state.lives -= 1
            if st.session_state.lives <= 0:
                st.session_state.lives = 0
                st.session_state.status = "failed"
            st.error("비밀번호가 틀렸습니다. 기회가 1회 줄었습니다.")
            st.rerun()

if st.session_state.status == "won":
    st.balloons()
    st.success("탈출 성공! 비밀 연구소의 문이 열렸습니다.")

if st.session_state.status == "failed":
    st.error("탈출 실패. 안전 기회를 모두 사용했습니다.")

if st.session_state.status in ("won", "failed"):
    if st.button("다시 시작", type="primary"):
        reset_game()
        st.rerun()
