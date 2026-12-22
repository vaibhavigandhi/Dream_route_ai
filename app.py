
import os
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types

# Load API key from .env
load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL_NAME = os.getenv("GEMINI_MODEL", "gemini-3.1-flash-lite")

# PAGE CONFIGURATION
st.set_page_config(
    page_title="Dream Route AI",
    page_icon="🎓",
    layout="centered"
)

# CAREER DATABASE
CAREER_AREAS = {
    "Technology & Computing": {
        "interests": ["computers", "technology", "coding",
                      "problem solving", "gaming"],
        "subjects": ["Computer Science", "Mathematics", "Physics"],
        "careers": ["Software Developer", "Data Analyst",
                    "AI Engineer", "Cybersecurity Analyst"]
    },

    "Engineering": {
        "interests": ["machines", "building", "designing",
                      "electronics", "experiments"],
        "subjects": ["Physics", "Mathematics", "Chemistry"],
        "careers": ["Mechanical Engineer", "Civil Engineer",
                    "Electrical Engineer", "Robotics Engineer"]
    },

    "Medicine & Life Sciences": {
        "interests": ["biology", "helping people", "health",
                      "nature", "research"],
        "subjects": ["Biology", "Chemistry", "Physics"],
        "careers": ["Doctor", "Physiotherapist",
                    "Biotechnologist", "Microbiologist"]
    },

    "Business & Finance": {
        "interests": ["business", "money", "leadership",
                      "planning", "marketing"],
        "subjects": ["Accountancy", "Business Studies",
                     "Economics", "Mathematics"],
        "careers": ["Chartered Accountant", "Business Analyst",
                    "Entrepreneur", "Financial Analyst"]
    },

    "Arts, Media & Design": {
        "interests": ["art", "drawing", "writing",
                      "photography", "creativity"],
        "subjects": ["English", "Fine Arts", "Psychology"],
        "careers": ["Graphic Designer", "Animator",
                    "Content Writer", "Journalist"]
    },

    "Social Sciences & Education": {
        "interests": ["teaching", "society", "people",
                      "history", "communication"],
        "subjects": ["History", "Political Science",
                     "Psychology", "Sociology"],
        "careers": ["Teacher", "Psychologist",
                    "Social Worker", "Lawyer"]
    }
}


# MATCHING FUNCTION
def find_matching_areas(interests, subjects, strengths):

    scored = []

    for area, details in CAREER_AREAS.items():

        score = 0

        for interest in interests:
            if interest in details["interests"]:
                score += 2

        for subject in subjects:
            if subject in details["subjects"]:
                score += 2

        if "Logical thinking" in strengths:
            if area in ["Technology & Computing", "Engineering"]:
                score += 1

        if "Creativity" in strengths:
            if area == "Arts, Media & Design":
                score += 1

        if "Communication" in strengths:
            if area == "Social Sciences & Education":
                score += 1

        scored.append((area, score, details))

    return sorted(scored, key=lambda x: x[1], reverse=True)


# GEMINI PROMPT
def build_prompt(name, age, stream, subjects, interests,
                 strengths, work_style, location, budget, matches):

    career_text = ""

    for area, score, details in matches[:3]:
        career_text += (
            f"\n{area}: {', '.join(details['careers'])}"
        )

    prompt = f"""
You are an educational career guidance assistant
for Class 12 students in India.

Prepare a detailed and easy-to-understand career report.

STUDENT PROFILE:

Name: {name or 'Not provided'}
Age: {age}
Stream: {stream}
Subjects: {subjects}
Interests: {interests}
Strengths: {strengths}
Work style: {work_style}

Preferred institution location: {location}
Annual study budget: {budget}

Initial career matches:
{career_text}

Generate a report with these headings:

1. Introduction
2. Top 3 suitable career fields with reasons
3. Five possible career options
4. Courses and degree programmes
5. Entrance examinations in India
6. Institutions and college-search guidance
7. Budget-friendly course options
8. Scholarships and government institution options
9. Skills required
10. Three practical activities to explore careers
11. A 30-day career exploration plan
12. Final suggestions

IMPORTANT:
- Mention that this is guidance, not a guaranteed prediction.
- Do not invent college fees or admission cut-offs.
- Explain that eligibility varies by institution.
- Recommend checking official college websites.
- Keep the language simple and student-friendly.
- Consider the student's budget and preferred location.
"""

    return prompt


# APPLICATION UI
st.title("🎓 Dream Route AI")

st.subheader("BY SHARDA VIDYA MANDIR")

st.write(
    "Discover possible career opportunities based on "
    "your interests, subjects, strengths and budget."
)

with st.expander("📘 About this Project"):

    st.write("""
    Dream Route AI is a Class 12 Artificial Intelligence project.

    It uses Python for career matching, Streamlit for the
    user interface and Google's Gemini API for AI-generated
    career guidance.

    It provides career exploration suggestions, not
    guaranteed predictions.
    """)


# INPUT FORM
with st.form("career_form"):

    st.header("1. Student Information")

    name = st.text_input("Student Name")

    age = st.slider("Age", 15, 19, 17)

    stream = st.selectbox(
        "Select your stream",
        [
            "Science PCM",
            "Science PCB",
            "Science PCMB",
            "Commerce",
            "Humanities / Arts",
            "Other"
        ]
    )

    subjects = st.multiselect(
        "Select your subjects",
        [
            "Physics", "Chemistry", "Mathematics",
            "Biology", "Computer Science", "English",
            "Accountancy", "Business Studies",
            "Economics", "History", "Political Science",
            "Psychology", "Sociology", "Fine Arts"
        ]
    )

    st.header("2. Interests")

    interests = st.multiselect(
        "What do you enjoy?",
        [
            "computers", "technology", "coding",
            "problem solving", "gaming", "machines",
            "building", "designing", "electronics",
            "experiments", "biology", "helping people",
            "health", "nature", "research", "business",
            "money", "leadership", "planning", "marketing",
            "art", "drawing", "writing", "photography",
            "creativity", "teaching", "society", "people",
            "history", "communication"
        ]
    )

    strengths = st.multiselect(
        "Select your strengths",
        [
            "Logical thinking",
            "Analytical thinking",
            "Problem solving",
            "Creativity",
            "Communication",
            "Teamwork",
            "Leadership",
            "Observation",
            "Patience",
            "Organisation"
        ]
    )

    work_style = st.selectbox(
        "Preferred working style",
        [
            "Technology and computers",
            "Helping people",
            "Research and experiments",
            "Creative work and designing",
            "Business and management",
            "Environment and outdoors",
            "Not sure yet"
        ]
    )

    st.header("3. Budget and Location")

    budget = st.selectbox(
        "Your affordable annual study budget",
        [
            "Below ₹25,000",
            "₹25,000 - ₹50,000",
            "₹50,000 - ₹1,00,000",
            "₹1,00,000 - ₹2,00,000",
            "Above ₹2,00,000",
            "Not decided yet"
        ]
    )

    location = st.text_input(
        "Preferred institution location",
        placeholder="Example: Indore, Madhya Pradesh"
    )

    submitted = st.form_submit_button(
        "✨ Predict My Career Paths",
        use_container_width=True
    )


# GENERATE RESULTS
if submitted:

    if not subjects:
        st.warning("Please select at least one subject.")

    elif not interests:
        st.warning("Please select at least one interest.")

    else:

        matches = find_matching_areas(
            interests,
            subjects,
            strengths
        )

        st.header("🎯 Your Career Matches")

        for i, (area, score, details) in enumerate(matches[:3], 1):

            st.markdown(f"### {i}. {area}")

            st.write(
                "Possible careers: "
                + ", ".join(details["careers"])
            )

        st.caption(
            "These are rule-based matching scores, "
            "not probabilities or aptitude-test results."
        )

        if not API_KEY or API_KEY == "PASTE_YOUR_NEW_API_KEY_HERE":

            st.error(
                "Gemini API key not found. Please configure "
                "your .env file."
            )

        else:

            prompt = build_prompt(
                name,
                age,
                stream,
                subjects,
                interests,
                strengths,
                work_style,
                location,
                budget,
                matches
            )

            try:

                with st.spinner(
                    "AI is preparing your career report..."
                ):

                    client = genai.Client(api_key=API_KEY)

                    response = client.models.generate_content(
                        model=MODEL_NAME,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=0.5,
                            max_output_tokens=2500
                        )
                    )

                    report = response.text

                if not report:
                    st.error("AI returned an empty response.")

                else:

                    st.header("🤖 AI Career Report")

                    st.markdown(report)

                    st.download_button(
                        "⬇️ Download Career Report",
                        data=report,
                        file_name="Dream_Route_AI_Report.txt",
                        mime="text/plain"
                    )

            except Exception:
                st.error(
                    "Gemini request failed. Check your API key, "
                    "model availability, internet connection "
                    "and API quota."
                )

st.divider()

st.caption(
    "Dream Route AI | Class 12 Artificial Intelligence Project by AREEBA, ADIBA, VANSHIKA,VAIBHAVI,BHUMIKA"
)
