import streamlit as st
from interview_engine import InterviewEngine
from feedback_engine import overall_report, feedback_for_answer
from utils import load_role_path
import os
import openai
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if OPENAI_API_KEY:
    openai.api_key = OPENAI_API_KEY

st.set_page_config(page_title="Interview Practice Partner", layout="centered")

st.title("Interview Practice Partner — (Python + Streamlit)")
st.markdown("Built for the Eightfold.ai assignment. Choose a role and start a mock interview. Feedback includes clarity scores and suggestions.")

# Sidebar: choose role
st.sidebar.header("Setup")
role_choice = st.sidebar.selectbox("Select role", ["Software Engineer", "ML Intern", "Sales"])
level_choice = st.sidebar.selectbox("Experience level", ["entry", "mid", "senior"])

role_path = load_role_path(role_choice)
if 'engine' not in st.session_state:
    st.session_state.engine = InterviewEngine(role_path)
    st.session_state.engine.start_session()
    st.session_state.current_question = None
    st.session_state.history = []

if st.sidebar.button("Reset Session"):
    st.session_state.engine = InterviewEngine(role_path)
    st.session_state.engine.start_session()
    st.session_state.current_question = None
    st.session_state.history = []
    st.experimental_rerun()

st.subheader(f"Role: {role_choice} — Level: {level_choice}")

col1, col2 = st.columns([3,1])

with col1:
    if st.button("Get Next Question"):
        q = st.session_state.engine.next_question(difficulty_preference=None)
        if q:
            st.session_state.current_question = q
        else:
            st.info("No more questions. You can finish and request a final report.")

    if st.session_state.current_question:
        q = st.session_state.current_question
        st.markdown(f"**Question:** {q['text']}")
        if q.get('followups'):
            st.markdown("**Possible follow-ups:** " + " • ".join(q['followups']))

        user_answer = st.text_area("Your answer (type or paste)", height=200, key="answer_box")
        if st.button("Submit Answer"):
            if not user_answer.strip():
                st.warning("Please write an answer before submitting.")
            else:
                st.session_state.engine.register_answer(q['id'], user_answer)
                st.session_state.history = st.session_state.engine.get_history()
                # local feedback
                fb = feedback_for_answer(user_answer, q['text'])
                st.success("Answer recorded. Feedback:")
                st.write(f"- Clarity score: **{fb['clarity_score']}**")
                for s in fb['suggestions']:
                    st.write(f"- {s}")
                # Optionally use OpenAI to expand feedback if API key present
                if OPENAI_API_KEY:
                    with st.spinner("Generating detailed feedback using GPT..."):
                        prompt = (
                            "You are a helpful technical interview coach. Provide concise, structured feedback "
                            f"for this question: \"{q['text']}\" and this answer: \"{user_answer}\". "
                            "Give strengths, weaknesses, and 2-3 concrete suggestions to improve. "
                            "Be short and actionable."
                        )
                        try:
                            r = openai.ChatCompletion.create(
                                model="gpt-4o-mini",
                                messages=[{"role":"system","content":"You are a helpful coach."},
                                          {"role":"user","content":prompt}],
                                max_tokens=400,
                                temperature=0.3
                            )
                            advice = r['choices'][0]['message']['content']
                            st.markdown("**GPT Feedback (optional):**")
                            st.write(advice)
                        except Exception as e:
                            st.warning("OpenAI API call failed or not configured: " + str(e))

    else:
        st.info("Click 'Get Next Question' to begin a question.")

with col2:
    st.markdown("### Session controls")
    if st.button("Finish Interview & Get Report"):
        hist = st.session_state.engine.get_history()
        report = overall_report(hist)
        st.markdown("## Final Report")
        st.write(f"Average Clarity Score: **{report['avg_clarity']:.2f}**")
        for item in report['items']:
            st.markdown(f"**Q:** {item['question']}")
            st.markdown(f"**Answer:** {item.get('answer_snippet')}")
            st.markdown(f"**Clarity score:** {item['clarity_score']}")
            st.markdown("**Suggestions:**")
            for s in item['suggestions']:
                st.write(f"- {s}")
            st.write("---")

# show brief history
st.sidebar.header("History")
for i, h in enumerate(st.session_state.engine.get_history()):
    st.sidebar.write(f"{i+1}. {h['question']['text'][:40]}...")

st.markdown("---")
st.markdown("**Notes:** To run a voice-enabled version, you can integrate `streamlit-webrtc` and the OpenAI Realtime API (advanced). This app focuses on conversation quality and feedback.")
st.markdown(f"**Assignment reference (uploaded):** `/mnt/data/AI Agent Building Assignment - Eightfold.pdf`")
