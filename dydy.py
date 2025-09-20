import streamlit as st
import requests
import difflib
import random

st.set_page_config(page_title="Joking Joker - Hilarious Jokes For U", page_icon="🤡")
st.title("🤡 Joking Joker")
st.divider()

total_jokes = st.number_input("How many jokes do you wanna enjoy?", min_value=1, value=5, step=1)
st.divider()

if 'picked_jokes' not in st.session_state:
    st.session_state.picked_jokes = []

if 'current_joke' not in st.session_state:
    st.session_state.current_joke = None

if 'answered' not in st.session_state:
    st.session_state.answered = False

if 'show_answer' not in st.session_state:
    st.session_state.show_answer = False

if 'hint_shown' not in st.session_state:
    st.session_state.hint_shown = False

if 'correct_count' not in st.session_state:
    st.session_state.correct_count = 0

def get_random_joke():
    url = "https://official-joke-api.appspot.com/random_joke"
    response = requests.get(url)
    return response.json()

def show_hint(answer):
    hint_length = max(1, len(answer) // 3)
    return answer[:hint_length] + "..."

col1, col2 = st.columns(2)

with col1:
    if st.session_state.current_joke is None:
        start_button = st.button("👀 Show Joke!", key='start_button')
    else:
        start_button = False

with col2:
    if start_button:
        if len(st.session_state.picked_jokes) < total_jokes:
            st.session_state.current_joke = get_random_joke()
            st.session_state.answered = False
            st.session_state.show_answer = False
            st.session_state.hint_shown = False
        else:
            st.warning("All jokes have been served! No more punchlines left! 🤡")

if st.session_state.current_joke and not st.session_state.answered:
    setup = st.session_state.current_joke['setup']
    correct_answer = st.session_state.current_joke['punchline']

    st.subheader("🧐 Can you guess the punchline?")
    st.markdown(f"**Q:** {setup}")

    user_answer = st.text_input("💬 Your punchline guess:", key="answer_input")

    answer_col1, answer_col2, answer_col3 = st.columns(3)

    with answer_col1:
        if st.button("✅ Submit Answer"):
            user = user_answer.strip().lower()
            correct = correct_answer.strip().lower()
            similarity = difflib.SequenceMatcher(None, user, correct).ratio()

            if user == correct:
                st.success("You got it! Haha, that cracked me up! 😂")
                st.session_state.correct_count += 1
                st.balloons()
                st.session_state.picked_jokes.append(f"{setup} {correct_answer}")
                st.session_state.answered = True
            elif similarity > 0.6:
                st.info("Hmm... close enough! You're on fire! 🤏")
                st.info(f"💡 **Answer:** {correct_answer}")
                st.session_state.picked_jokes.append(f"{setup} {correct_answer}")
                st.session_state.answered = True
            else:
                st.error("Oops! That's not it. Try again, funny bone! 👀")
                st.session_state.show_answer = True

    if not st.session_state.show_answer:
        with answer_col2:
            if st.button("🙈 Show Answer"):
                st.session_state.show_answer = True

    if st.session_state.show_answer:
        st.info(f"💡 **Answer:** {correct_answer}")
        if f"{setup} {correct_answer}" not in st.session_state.picked_jokes:
            st.session_state.picked_jokes.append(f"{setup} {correct_answer}")
        st.session_state.answered = True

    if not st.session_state.answered and not st.session_state.hint_shown:
        with answer_col3:
            if st.button("🧠 Hint"):
                hint = show_hint(correct_answer)
                st.info(f"Hint: `{hint}`")
                st.session_state.hint_shown = True

if st.session_state.answered:
    if st.button("⏭️ Next Joke"):
        if len(st.session_state.picked_jokes) < total_jokes:
            st.session_state.current_joke = get_random_joke()
            st.session_state.answered = False
            st.session_state.show_answer = False
            st.session_state.hint_shown = False
        else:
            st.warning("No more jokes left! You crushed it! 😎")

# --- Final message after all jokes done ---
if len(st.session_state.picked_jokes) >= total_jokes and total_jokes > 0:
    placeholder = st.empty()

    correct = st.session_state.correct_count
    total = total_jokes
    joker_lines = [
        f"🎩 Hey hey, you nailed {correct} outta {total}! Not bad for a jester like you! 🤡",
        f"🎩 Hehehe, {correct} correct! You're almost as funny as me! Let's keep this circus going! 🤡",
        f"🎩 Ha! {correct}/{total} — you got jokes, friend! Wanna go another round? 🤡",
        f"🎩 Oh snap! {correct} hits! Even the Joker's impressed! Keep those laughs coming! 🤡"
    ]
    final_msg = random.choice(joker_lines)

    placeholder.empty()

    placeholder.markdown(f"""
    <div style="
        display:flex; 
        justify-content:center; 
        align-items:center; 
        height:70vh; 
        text-align:center; 
        padding:20px;
        animation: pulse 2s infinite;
    ">
        <h1 style="
            font-size:4rem; 
            color:#FF69B4;  /* 핑크 */
            font-weight:bold; 
            font-family: 'Comic Sans MS', cursive, sans-serif;
        ">
            {final_msg}
        </h1>
    </div>

    <style>
    @keyframes pulse {{
        0% {{ transform: scale(1); }}
        50% {{ transform: scale(1.1); }}
        100% {{ transform: scale(1); }}
    }}
    </style>
    """, unsafe_allow_html=True)

    st.balloons()
    st.stop()

st.divider()
st.subheader("📜 **Your Jokes So Far**")
for idx, joke in enumerate(st.session_state.picked_jokes, 1):
    st.write(f"{idx}. {joke}")

reset_button = st.button("⚠️ Reset All Jokes", key="reset_button")
if reset_button:
    st.session_state.picked_jokes = []
    st.session_state.current_joke = None
    st.session_state.answered = False
    st.session_state.show_answer = False
    st.session_state.hint_shown = False
    st.session_state.correct_count = 0
    st.success("Alright! History wiped clean — ready for another laugh riot? 🤡")
