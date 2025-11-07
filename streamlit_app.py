import random
import streamlit as st


def make_problems(n=3, min_val=0, max_val=20):
    problems = []
    for _ in range(n):
        op = random.choice(["+", "-"])
        if op == "+":
            a = random.randint(min_val, max_val)
            b = random.randint(min_val, max_val)
            ans = a + b
        else:
            # make subtraction non-negative for simplicity
            a = random.randint(min_val, max_val)
            b = random.randint(min_val, a)
            ans = a - b
        problems.append({"a": a, "b": b, "op": op, "answer": ans})
    return problems


st.set_page_config(page_title="덧셈/뺄셈 연습", page_icon="🎯")
st.title("🎯 간단한 덧셈·뺄셈 연습")

st.write("3문제를 연속으로 풀고, 몇 문제를 맞췄는지 알려줍니다. 정수로 답을 입력하세요.")

# 초기화
if "problems" not in st.session_state:
    st.session_state.problems = make_problems(3)
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.answered = [False] * len(st.session_state.problems)
    st.session_state.feedback = [None] * len(st.session_state.problems)

problems = st.session_state.problems
idx = st.session_state.index

def restart():
    st.session_state.problems = make_problems(3)
    st.session_state.index = 0
    st.session_state.score = 0
    st.session_state.answered = [False] * len(st.session_state.problems)
    st.session_state.feedback = [None] * len(st.session_state.problems)


if idx >= len(problems):
    st.header("결과")
    st.write(f"총 {len(problems)}문제 중 {st.session_state.score}문제 맞추셨습니다.")
    st.write("문제 목록:")
    for i, p in enumerate(problems):
        st.write(f"{i+1}. {p['a']} {p['op']} {p['b']} = {p['answer']} — 답: {st.session_state.feedback[i]}")
    if st.button("다시 풀기"):
        restart()
    st.stop()

# 현재 문제 표시
cur = problems[idx]
st.subheader(f"문제 {idx+1}")
st.write(f"{cur['a']} {cur['op']} {cur['b']} = ?")

# 입력 (키를 문제별로 나눠서 상태 유지)
ans_key = f"answer_{idx}"
if ans_key not in st.session_state:
    st.session_state[ans_key] = ""

user_input = st.text_input("정수로 답을 입력하세요", key=ans_key)

submit_key = f"submit_{idx}"
if st.button("제출", key=submit_key):
    # 기본 검증
    try:
        user_ans = int(user_input.strip())
    except Exception:
        st.warning("정수를 입력해 주세요.")
    else:
        correct = user_ans == cur["answer"]
        if correct:
            st.session_state.score += 1
            st.success("정답입니다! 🎉")
            st.session_state.feedback[idx] = f"맞음 (입력: {user_ans})"
        else:
            st.error(f"틀렸습니다. 정답은 {cur['answer']} 입니다. (입력: {user_ans})")
            st.session_state.feedback[idx] = f"틀림 (입력: {user_ans})"
        st.session_state.answered[idx] = True

# 다음 버튼 또는 결과로 이동
if st.session_state.answered[idx]:
    if idx < len(problems) - 1:
        if st.button("다음 문제"):
            st.session_state.index += 1
            st.experimental_rerun()
    else:
        if st.button("결과 보기"):
            st.session_state.index += 1
            st.experimental_rerun()

st.sidebar.write(f"진행: {idx}/{len(problems)}")
st.sidebar.write(f"현재 점수: {st.session_state.score}")
st.sidebar.button("다시 시작", on_click=restart)
