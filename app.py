import streamlit as st
import requests
import time
from hashlib import md5

# -------- PAGE CONFIG --------
st.set_page_config(page_title="AI Career Analyzer", layout="centered")

# -------- STYLING --------
st.markdown("""
<style>
.top-banner {
    border-top: 4px solid #00C8FF;
    padding-top: 10px;
    margin-bottom: 20px;
}
.result-box {
    border: 1px solid #2A2F3A;
    border-radius: 12px;
    padding: 20px;
    background-color: #161B22;
}
.footer-box {
    text-align: center;
    margin-top: 40px;
    padding: 20px;
    border-top: 1px solid #2A2F3A;
    color: #9CA3AF;
}
</style>
""", unsafe_allow_html=True)

# -------- HEADER --------
st.markdown('<div class="top-banner">', unsafe_allow_html=True)
st.title("🚀 AI Career Analyzer")
st.subheader("Understand your positioning in the AI era")
st.markdown('</div>', unsafe_allow_html=True)

# -------- INFO --------
st.info("""
Optimized for IT, telecom, and technology professionals.

You can paste:
- LinkedIn profile (Don't put the profile URL , only paste the summary)
- Resume
- OR describe your skills, current role, work, and industry
""")

# -------- RATE LIMIT --------
if "last_run" not in st.session_state:
    st.session_state.last_run = 0

# -------- API FUNCTION --------
@st.cache_data(ttl=3600)
def get_analysis(prompt_hash, prompt):

    url = "https://api.groq.com/openai/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {st.secrets['GROQ_API_KEY']}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.4
    }

    for _ in range(3):
        try:
            response = requests.post(url, headers=headers, json=data, timeout=30)
            return response.json()["choices"][0]["message"]["content"]
        except:
            time.sleep(2)

    return "⚠️ Service temporarily unavailable. Please try again."

# -------- INPUT --------
profile = st.text_area("Enter your profile / skills / experience", height=200)

if st.button("Analyze"):

    if time.time() - st.session_state.last_run < 20:
        st.warning("Please wait 20 seconds before next request.")
        st.stop()

    st.session_state.last_run = time.time()

    if not profile.strip():
        st.warning("Please enter some details.")
        st.stop()

    with st.spinner("Analyzing your profile like a CTO..."):

        prompt = f"""
SYSTEM:
You are a CTO specializing in AI transformation.

FRAMEWORK:
Evaluate based on:
- Systems thinking
- Automation mindset
- AI exposure
- Cross-domain adaptability

TASK:
Analyze the profile and provide:

1. Strengths (mapped to AI relevance)
2. Gaps (specific and actionable)
3. Suitable AI-era roles
4. Practical action plan
5. AI Readiness Score (0–10 with reason)
6. AI Positioning Insight (1–2 lines summary)

Avoid generic advice.

PROFILE:
{profile}
"""

        prompt_hash = md5(prompt.encode()).hexdigest()
        result = get_analysis(prompt_hash, prompt)

        st.markdown('<div class="result-box">', unsafe_allow_html=True)
        st.subheader("📊 Your AI Career Analysis")
        st.write(result)
        st.markdown('</div>', unsafe_allow_html=True)

        # -------- BOOK --------
        st.markdown("---")
        st.subheader("📘 Build Long-Term Career Resilience")

        st.write("""
This analysis gives you a snapshot of where you stand in the AI era.

For a deeper, structured approach to navigating AI disruption, layoffs,
and evolving roles, explore:

**Career Resilience: Strategies to Grow in a Constantly Evolving Market**

→ Practical frameworks to stay relevant and grow in uncertain times.
""")

        st.link_button("View Book on Amazon", "https://amzn.in/d/07waN5z1")

# -------- FOOTER --------
st.markdown("""
<div class="footer-box">
If you found this useful, share it with your colleagues and friends navigating the AI era 🚀<br><br>
<span style="font-size:12px;">AI-generated insights for guidance only. Not a substitute for professional career advice.</span>
</div>
""", unsafe_allow_html=True)
