import streamlit as st
import json

st.set_page_config(page_title="어휘 확장 학습 앱", page_icon="🌱")

st.title("🌱 어휘 확장 학습 앱 (사전 기반)")
st.write("단어를 입력하면 사전 기반으로 어휘를 확장해 보여줘요!")

# JSON 불러오기
with open("vocab.json", "r", encoding="utf-8") as f:
    vocab = json.load(f)

# 형태 변환 함수
def normalize(word):
    if word.endswith("파"):
        return word.replace("파", "픔")
    if word.endswith("러"):
        return word + "움"
    if word.endswith("해"):
        return word.replace("해", "함")
    return word

word_input = st.text_input("단어를 입력하세요")
word = normalize(word_input)

if word:
    if word in vocab:
        st.subheader(f"'{word}' 어휘 확장")

        st.write("👉 유의어:", ", ".join(vocab[word]["유의어"]))
        st.write("👉 반의어:", ", ".join(vocab[word]["반의어"]))
        st.write("👉 관련어:", ", ".join(vocab[word]["관련어"]))
        st.write("👉 예문:", vocab[word]["예문"])

        st.divider()

        st.subheader("🎯 퀴즈")
        correct_answer = vocab[word]["반의어"][0]
        options = vocab[word]["유의어"] + [correct_answer]

        answer = st.radio(f"'{word}'의 반의어는?", options)

        if answer:
            if answer == correct_answer:
                st.success("정답입니다! 👏")
            else:
                st.error("틀렸어요 😢")

    else:
        st.warning("사전에 없는 단어예요 😢")

        # 유사 단어 추천
        st.write("👉 혹시 이런 단어인가요?")
        for key in vocab:
            if key.startswith(word[:2]):
                st.write("-", key)
