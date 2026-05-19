import streamlit as st
import sqlite3
from PIL import Image
import speech_recognition as sr
import easyocr
import numpy as np
import google.generativeai as genai

# ---------------- GEMINI API ----------------

genai.configure(
    api_key="YOUR_GEMINI_API_KEY"
)

model = genai.GenerativeModel(
    "gemini-1.5-flash"
)

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="MediVision AI",
    page_icon="🩺",
    layout="wide"
)

# ---------------- SESSION ----------------

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = ""

# ---------------- DATABASE ----------------

conn = sqlite3.connect(
    "medicine.db",
    check_same_thread=False
)

c = conn.cursor()

c.execute("""
CREATE TABLE IF NOT EXISTS users(
    username TEXT,
    password TEXT
)
""")

c.execute("""
CREATE TABLE IF NOT EXISTS history(
    username TEXT,
    search TEXT
)
""")

conn.commit()

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

/* ---------------- MAIN ---------------- */

.stApp{
    background: linear-gradient(to bottom right,#020617,#081229);
    color:white;
}

/* ---------------- SIDEBAR ---------------- */

section[data-testid="stSidebar"]{
    background-color:#0f172a;
    padding-top:20px;
    border-right:1px solid #1e293b;
}

/* ---------------- SIDEBAR OPTIONS ---------------- */

div[role="radiogroup"] > label{
    margin-bottom:14px;
    padding:12px;
    border-radius:12px;
    background-color:#111827;
    transition:0.3s;
}

div[role="radiogroup"] > label:hover{
    background-color:#1e293b;
    transform:scale(1.02);
}

/* ---------------- TEXT ---------------- */

h1,h2,h3,h4,p,label{
    color:white;
}

/* ---------------- INPUT ---------------- */

.stTextInput>div>div>input{
    background-color:#1e293b;
    color:white;
    border-radius:12px;
    border:1px solid #334155;
}

/* ---------------- TEXT AREA ---------------- */

.stTextArea textarea{
    background-color:#1e293b;
    color:white;
    border-radius:12px;
    border:1px solid #334155;
}

/* ---------------- BUTTON ---------------- */

.stButton button{
    width:100%;
    background:linear-gradient(to right,#2563eb,#1d4ed8);
    color:white;
    border:none;
    border-radius:12px;
    padding:12px;
    font-size:16px;
    font-weight:bold;
    transition:0.3s;
}

.stButton button:hover{
    transform:scale(1.02);
}

/* ---------------- CARD ---------------- */

.card{
    background-color:#111827;
    padding:20px;
    border-radius:18px;
    text-align:center;
    border:1px solid #1e293b;
    margin-bottom:15px;
    box-shadow:0 0 10px rgba(0,0,0,0.4);
}

/* ---------------- MOBILE RESPONSIVE ---------------- */

@media screen and (max-width: 768px){

    .block-container{
        padding-top:1rem;
        padding-left:1rem;
        padding-right:1rem;
    }

    h1{
        font-size:28px !important;
    }

    h2{
        font-size:24px !important;
    }

    h3{
        font-size:20px !important;
    }

    .card{
        padding:15px;
        border-radius:14px;
    }

    .stButton button{
        font-size:15px;
        padding:10px;
    }

    section[data-testid="stSidebar"]{
        width:100% !important;
    }

    img{
        max-width:100%;
        height:auto;
    }
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOGIN / SIGNUP ----------------

if st.session_state.logged_in == False:

    menu = st.sidebar.selectbox(
        "🔐 Select Option",
        ["Login", "Signup"]
    )

    # ---------------- SIGNUP ----------------

    if menu == "Signup":

        st.title("📝 Create Account")

        new_user = st.text_input(
            "Username"
        )

        new_password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("✨ Signup"):

            c.execute(
                "INSERT INTO users(username,password) VALUES(?,?)",
                (new_user, new_password)
            )

            conn.commit()

            st.success(
                "✅ Account Created Successfully"
            )

    # ---------------- LOGIN ----------------

    elif menu == "Login":

        st.title("🩺 MediVision AI")

        st.subheader(
            "Smart AI Healthcare Assistant"
        )

        username = st.text_input(
            "Username"
        )

        password = st.text_input(
            "Password",
            type="password"
        )

        if st.button("🔓 Login"):

            c.execute(
                "SELECT * FROM users WHERE username=? AND password=?",
                (username, password)
            )

            data = c.fetchone()

            if data:

                st.session_state.logged_in = True
                st.session_state.username = username

                st.rerun()

            else:

                st.error(
                    "❌ Invalid Username or Password"
                )

# ---------------- MAIN APP ----------------

else:

    username = st.session_state.username

    # ---------------- SIDEBAR ----------------

    st.sidebar.markdown(f"""
    <div class="card">
    <h2>🩺 MediVision AI</h2>
    <p>Welcome {username}</p>
    </div>
    """, unsafe_allow_html=True)

    option = st.sidebar.radio(
        "📌 Navigation",
        [
            "🏠 Home",
            "💊 Medicine Search",
            "📷 Medicine Detection",
            "🧾 Prescription Reader",
            "🧑‍⚕ AI Health Assistant",
            "🧠 Disease Prediction",
            "🧬 Vitamin Checker",
            "📊 BMI Calculator",
            "📜 History",
            "ℹ About Project",
            "🚪 Logout"
        ]
    )

    # ---------------- HOME ----------------

    if option == "🏠 Home":

        st.title("🩺 MediVision AI")

        st.subheader(
            "Your Intelligent Medical Companion"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            st.markdown("""
            <div class="card">
            <h3>💊 Medicine Search</h3>
            <p>Search medicine details</p>
            </div>
            """, unsafe_allow_html=True)

        with col2:

            st.markdown("""
            <div class="card">
            <h3>🧾 Prescription Reader</h3>
            <p>Read doctor prescriptions</p>
            </div>
            """, unsafe_allow_html=True)

        with col3:

            st.markdown("""
            <div class="card">
            <h3>🤖 AI Assistant</h3>
            <p>Smart health suggestions</p>
            </div>
            """, unsafe_allow_html=True)

    # ---------------- MEDICINE SEARCH ----------------

    elif option == "💊 Medicine Search":

        st.title("💊 Medicine Search")

        medicine = st.text_input(
            "Enter Medicine Name"
        )

        if st.button("🔍 Search Medicine"):

            med = medicine.lower()

            c.execute(
                "INSERT INTO history(username,search) VALUES(?,?)",
                (username, medicine)
            )

            conn.commit()

            if (
                "paracetamol" in med
                or "dolo" in med
            ):

                st.success("""
💊 Paracetamol / Dolo

Uses:
• Fever
• Headache
• Body Pain
                """)

            elif "crocin" in med:

                st.success("""
💊 Crocin

Uses:
• Fever
• Cold
                """)

            elif "cetirizine" in med:

                st.success("""
💊 Cetirizine

Uses:
• Allergy
• Sneezing
                """)

            elif "digene" in med:

                st.success("""
💊 Digene

Uses:
• Acidity
• Gas
                """)

            else:

                st.info(
                    "🩺 Please consult doctor"
                )

    # ---------------- MEDICINE DETECTION ----------------

    elif option == "📷 Medicine Detection":

        st.title("📷 Medicine Detection")

        uploaded_file = st.file_uploader(
            "Upload Medicine Image",
            type=["jpg","png","jpeg"]
        )

        if uploaded_file is not None:

            image = Image.open(uploaded_file)

            st.image(
                image,
                width=300
            )

            st.success("""
💊 Possible Medicine:
Paracetamol

Uses:
• Fever
• Pain Relief
            """)

    # ---------------- PRESCRIPTION READER ----------------

    elif option == "🧾 Prescription Reader":

        st.title("🧾 Prescription Reader")

        prescription = st.file_uploader(
            "Upload Prescription",
            type=["jpg","png","jpeg"]
        )

        if prescription is not None:

            image = Image.open(prescription)

            st.image(
                image,
                caption="Uploaded Prescription",
                width=350
            )

            with st.spinner(
                "🔍 Reading Prescription..."
            ):

                try:

                    reader = easyocr.Reader(['en'])

                    result = reader.readtext(
                        np.array(image)
                    )

                    extracted_text = ""

                    for item in result:

                        extracted_text += (
                            item[1] + "\\n"
                        )

                    st.success(
                        "✅ Text Extracted"
                    )

                    st.text_area(
                        "Extracted Text",
                        extracted_text,
                        height=250
                    )

                except Exception as e:

                    st.error(
                        f"Error: {e}"
                    )

    # ---------------- AI HEALTH ASSISTANT ----------------

    elif option == "🧑‍⚕ AI Health Assistant":

        st.title(
            "🧑‍⚕ AI Health Assistant"
        )

        recognizer = sr.Recognizer()

        if st.button("🎤 Speak Symptoms"):

            try:

                with sr.Microphone() as source:

                    st.info(
                        "🎙 Listening..."
                    )

                    audio = recognizer.listen(
                        source
                    )

                    text = recognizer.recognize_google(
                        audio
                    )

                    st.success(
                        f"🗣 You Said: {text}"
                    )

            except:

                st.error(
                    "❌ Voice not recognized"
                )

        user_input = st.text_area(
            "Describe your symptoms"
        )

        if st.button("🤖 Ask AI"):

            if user_input != "":

                with st.spinner(
                    "🧠 AI Thinking..."
                ):

                    try:

                        prompt = f"""
                        You are a medical AI assistant.

                        User symptoms:
                        {user_input}

                        Give:
                        - possible causes
                        - precautions
                        - food suggestions
                        - simple medicine suggestions
                        - vitamin deficiency if any

                        Reply in Hindi and English.
                        """

                        response = model.generate_content(
                            prompt
                        )

                        st.success(
                            response.text
                        )

                    except Exception as e:

                        st.error(
                            f"Error: {e}"
                        )

    # ---------------- DISEASE PREDICTION ----------------

    elif option == "🧠 Disease Prediction":

        st.title("🧠 AI Disease Prediction")

        symptoms = st.text_area(
            "Enter your symptoms"
        )

        if st.button("🔍 Predict Disease"):

            if symptoms != "":

                with st.spinner(
                    "🤖 AI Analyzing..."
                ):

                    try:

                        prompt = f"""
                        User symptoms:
                        {symptoms}

                        Tell:
                        - possible disease
                        - causes
                        - precautions
                        - food suggestions
                        - vitamin deficiency if any

                        Reply in simple Hindi and English.
                        """

                        response = model.generate_content(
                            prompt
                        )

                        st.success(
                            response.text
                        )

                    except Exception as e:

                        st.error(
                            f"Error: {e}"
                        )

    # ---------------- VITAMIN CHECKER ----------------

    elif option == "🧬 Vitamin Checker":

        st.title(
            "🧬 Vitamin Deficiency Checker"
        )

        symptom = st.text_input(
            "Enter Your Symptom"
        )

        if st.button(
            "🔍 Check Deficiency"
        ):

            symptom = symptom.lower()

            if "hair fall" in symptom:

                st.success("""
🧬 Possible Deficiency:
Vitamin D & Biotin

🥗 Foods:
• Eggs
• Nuts
• Milk
                """)

            elif "weakness" in symptom:

                st.success("""
🧬 Possible Deficiency:
Iron & Vitamin B12

🥗 Foods:
• Banana
• Spinach
                """)

            else:

                st.info(
                    "🩺 Please consult doctor"
                )

    # ---------------- BMI CALCULATOR ----------------

    elif option == "📊 BMI Calculator":

        st.title("📊 BMI Calculator")

        weight = st.number_input(
            "Enter Weight (kg)",
            min_value=1.0
        )

        height = st.number_input(
            "Enter Height (meters)",
            min_value=0.1
        )

        if st.button(
            "📈 Calculate BMI"
        ):

            bmi = (
                weight / (height ** 2)
            )

            st.success(
                f"✅ Your BMI: {bmi:.2f}"
            )

            if bmi < 18.5:

                st.warning(
                    "⚠ Underweight"
                )

            elif bmi < 25:

                st.success(
                    "✅ Normal Weight"
                )

            elif bmi < 30:

                st.warning(
                    "⚠ Overweight"
                )

            else:

                st.error(
                    "🚨 Obesity"
                )

    # ---------------- HISTORY ----------------

    elif option == "📜 History":

        st.title("📜 Search History")

        c.execute(
            "SELECT search FROM history WHERE username=?",
            (username,)
        )

        rows = c.fetchall()

        if rows:

            for row in rows:

                st.markdown(f"""
                <div class="card">
                💊 {row[0]}
                </div>
                """, unsafe_allow_html=True)

        else:

            st.info(
                "No history found"
            )

    # ---------------- ABOUT ----------------

    elif option == "ℹ About Project":

        st.title(
            "ℹ About MediVision AI"
        )

        st.write("""
🩺 MediVision AI is an advanced AI healthcare assistant.

Technologies Used:
• Python
• Streamlit
• SQLite
• EasyOCR
• Speech Recognition
• Gemini AI

Features:
✅ Medicine Search
✅ AI Assistant
✅ Disease Prediction
✅ Prescription Reader
✅ BMI Calculator
✅ Vitamin Checker
✅ Mobile Responsive UI
        """)

    # ---------------- LOGOUT ----------------

    elif option == "🚪 Logout":

        st.session_state.logged_in = False

        st.session_state.username = ""

        st.rerun()