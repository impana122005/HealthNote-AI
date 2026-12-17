import os
import io
import html
import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import types
from pypdf import PdfReader
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL", "gemini-3.5-flash")

st.set_page_config(
    page_title="HealthNote AI",
    page_icon="🩺",
    layout="wide"
)

# -------------------- DESIGN --------------------

st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: #f1f5f9;
}

[data-testid="stSidebar"] {
    background: #111827;
}

[data-testid="stSidebar"] * {
    color: #e2e8f0 !important;
}

.main-title {
    font-size: 32px;
    font-weight: 800;
    color: #67e8f9;
}

.subtitle {
    color: #94a3b8;
    font-size: 15px;
}

/* Chat message containers */
[data-testid="stChatMessage"] {
    background-color: #111827 !important;
    border: 1px solid #263449;
    border-radius: 16px;
    padding: 15px;
}

/* ALL AI response text */
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) [data-testid="stMarkdownContainer"],
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) [data-testid="stMarkdownContainer"] *,
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) [data-testid="stMarkdownContainer"] table,
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) [data-testid="stMarkdownContainer"] td,
[data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]) [data-testid="stMarkdownContainer"] th {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Chat input */
[data-testid="stChatInput"] {
    border: 1px solid #0891b2;
    border-radius: 15px;
}

/* Buttons */
div.stButton > button {
    background-color: #0891b2;
    color: white !important;
    border-radius: 10px;
    border: none;
    font-weight: 600;
}

div.stButton > button:hover {
    background-color: #0e7490;
    color: white !important;
}

/* General headings */
h1, h2, h3 {
    color: #f8fafc !important;
}

p, label {
    color: #e2e8f0;
}

/* Alerts */
[data-testid="stAlert"] {
    background-color: #f1f5f9 !important;
}

[data-testid="stAlert"] p,
[data-testid="stAlert"] div,
[data-testid="stAlert"] span {
    color: #111827 !important;
}

/* Download button */
[data-testid="stDownloadButton"] button {
    background-color: #0891b2 !important;
    color: #ffffff !important;
}

/* Text inputs */
textarea,
input {
    color: #111827 !important;
}

/* Upload box */
[data-testid="stFileUploader"] section {
    background-color: #1e293b !important;
    border: 2px dashed #67e8f9 !important;
    border-radius: 15px !important;
}

[data-testid="stFileUploader"] button {
    background-color: #67e8f9 !important;
    color: #0b1120 !important;
    border: none !important;
    border-radius: 8px !important;
}

/* Top toolbar */
[data-testid="stDeployButton"],
[data-testid="stToolbar"] button {
    color: #000000 !important;
}

[data-testid="stDeployButton"] *,
[data-testid="stToolbar"] button * {
    color: #000000 !important;
}

[data-testid="stDeployButton"]:hover,
[data-testid="stToolbar"] button:hover {
    background-color: #E5E7EB !important;
}

/* Language selector: white field with readable black selected value */
[data-testid="stSelectbox"] [data-baseweb="select"] > div {
    background-color: #ffffff !important;
}

[data-testid="stSelectbox"] [data-baseweb="select"] *,
[data-testid="stSelectbox"] input,
[data-testid="stSelectbox"] [role="combobox"],
[data-testid="stSelectbox"] [class*="singleValue"],
[data-testid="stSelectbox"] [class*="value"] {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Language options in the opened dropdown */
[data-baseweb="popover"] [role="option"] {
    color: #000000 !important;
    background-color: #ffffff !important;
}

/* Keep uploader drop area text white on its dark background */
[data-testid="stFileUploader"] section {
    background-color: #1e293b !important;
    border: 2px dashed #67e8f9 !important;
    border-radius: 15px !important;
}

[data-testid="stFileUploader"] section,
[data-testid="stFileUploader"] section * {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Make the selected file row and filename black */
[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"],
[data-testid="stFileUploader"] [data-testid="stFileUploaderFile"] *,
[data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"],
[data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"] * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Custom filename display below the uploader */
[data-testid="stSidebar"] .uploaded-file-name,
[data-testid="stSidebar"] .uploaded-file-name * {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Make the language dropdown arrow black */
[data-testid="stSelectbox"] [data-baseweb="select"] svg,
[data-testid="stSelectbox"] [data-baseweb="select"] svg path {
    color: #000000 !important;
    fill: #000000 !important;
    stroke: #000000 !important;
}

/* Dropdown arrow container */
[data-testid="stSelectbox"] [data-baseweb="select"] > div > div:last-child {
    color: #000000 !important;
}

/* Compare section uploaded file name */
[data-testid="stFileUploader"] section small,
[data-testid="stFileUploader"] section span,
[data-testid="stFileUploader"] [data-testid="stFileUploaderFileName"] {
    color: #000000 !important;
    -webkit-text-fill-color: #000000 !important;
}

/* Force AI chat response text to white */
div[data-testid="stChatMessage"] div[data-testid="stMarkdownContainer"],
div[data-testid="stChatMessage"] div[data-testid="stMarkdownContainer"] p,
div[data-testid="stChatMessage"] div[data-testid="stMarkdownContainer"] span,
div[data-testid="stChatMessage"] div[data-testid="stMarkdownContainer"] li,
div[data-testid="stChatMessage"] div[data-testid="stMarkdownContainer"] strong,
div[data-testid="stChatMessage"] div[data-testid="stMarkdownContainer"] em {
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)

# -------------------- SESSION --------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "notes" not in st.session_state:
    st.session_state.notes = ""

if "summary" not in st.session_state:
    st.session_state.summary = ""

if "filename" not in st.session_state:
    st.session_state.filename = ""

if "key_information" not in st.session_state:
    st.session_state.key_information = ""
if "translated_summary" not in st.session_state:
    st.session_state.translated_summary = ""
if "highlighted_notes" not in st.session_state:
    st.session_state.highlighted_notes = ""
if "comparison_result" not in st.session_state:
    st.session_state.comparison_result = ""



# -------------------- SAMPLE NOTES --------------------

sample_notes = """
Patient: 45-year-old male

Chief Complaint:
Fever, cough and shortness of breath for three days.

Vital Signs:
Temperature: 101°F
Oxygen saturation: 94%

Examination:
Crackles heard during chest examination.

Medical History:
Hypertension.

Assessment:
Respiratory infection.

Treatment Plan:
Antibiotics prescribed.
Adequate fluid intake advised.
Follow-up appointment recommended.
"""

# -------------------- SIDEBAR --------------------

with st.sidebar:

    st.markdown("## 🩺 HealthNote AI")

    st.caption("Your AI Clinical Notes Assistant")
    st.markdown("### 🌐 Choose Language")

    language = st.selectbox(
        "Response language",
        ["English", "Kannada", "Hindi", "Tamil", "Telugu"]
    )

    summary_length = st.selectbox(
        "Summary length",
        ["Short", "Medium", "Detailed"],
        index=1
    )

    st.markdown("---")

    st.markdown("### 📎 Upload Clinical Notes")

    uploaded_file = st.file_uploader(
        "Upload TXT or PDF",
        type=["txt", "pdf"]
    )
    
    if uploaded_file is not None:
        st.markdown(
            f"""
            <div class="uploaded-file-name" style="
                background-color: #E2E8F0;
                color: #000000;
                padding: 14px;
                border-radius: 10px;
                font-weight: 600;
            ">
                📄 {html.escape(uploaded_file.name)}
            </div>
            """,
            unsafe_allow_html=True
        )

    if uploaded_file:

        try:
            if uploaded_file.name.endswith(".pdf"):

                reader = PdfReader(uploaded_file)

                extracted = "\n".join(
                    page.extract_text() or ""
                    for page in reader.pages
                )

            else:

                extracted = uploaded_file.read().decode(
                    "utf-8",
                    errors="ignore"
                )
            if extracted.strip():

                st.session_state.notes = extracted
                st.session_state.filename = uploaded_file.name

                st.success("Clinical notes loaded!")

        except Exception as e:

            st.error(f"File reading error: {e}")

    st.markdown("---")

    if st.button("📝 Try Sample Case", use_container_width=True):

        st.session_state.notes = sample_notes
        st.session_state.filename = "Sample Clinical Case"
        st.session_state.messages = []
        st.session_state.summary = ""
        st.session_state.key_information = ""
        st.session_state.translated_summary = ""
        st.session_state.highlighted_notes = ""
        st.session_state.comparison_result = ""

        st.rerun()

    if st.session_state.notes:

        st.markdown("### 📄 Current Document")

        st.info(st.session_state.filename)

        with st.expander("View clinical notes"):

            st.text(st.session_state.notes)

    st.markdown("---")

    if st.button("🗑️ New Conversation", use_container_width=True):

        st.session_state.messages = []
        st.session_state.notes = ""
        st.session_state.summary = ""
        st.session_state.filename = ""
        st.session_state.key_information = ""
        st.session_state.translated_summary = ""
        st.session_state.highlighted_notes = ""
        st.session_state.comparison_result = ""

        st.rerun()

    st.markdown("---")

    st.caption(
        "Educational prototype only. "
        "Do not use for medical diagnosis or treatment decisions."
    )
    # -------------------- MAIN HEADER --------------------

st.markdown(
    '<div class="main-title">🩺 HealthNote AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Clinical Notes Summarization Chatbot</div>',
    unsafe_allow_html=True
)

st.markdown("---")


# -------------------- ADDITIONAL FEATURES --------------------

if st.session_state.notes:
    st.markdown("## ✨ Clinical Notes Tools")
    st.caption("Extract, translate, highlight, or compare clinical information.")

    c1, c2, c3 = st.columns(3)

    with c1:
        if st.button("📋 Extract Key Information", use_container_width=True):
            if not API_KEY:
                st.error("Gemini API key is missing. Check your .env file.")
            else:
                with st.spinner("Extracting key information..."):
                    try:
                        client = genai.Client(api_key=API_KEY)
                        p = f"""
Extract all important information from the clinical notes.

Organize the response using these headings:

1. PATIENT DETAILS
2. SYMPTOMS AND COMPLAINTS
3. MEDICAL HISTORY
4. MEDICATIONS AND TREATMENT
5. DIAGNOSIS OR ASSESSMENT
6. VITAL SIGNS AND CLINICAL VALUES
7. FOLLOW-UP INFORMATION

Instructions:
- Include all relevant details available in the notes.
- Do not skip important information.
- Use bullet points under each heading.
- If information is missing, write "Not mentioned".
- Do not invent information.
- Do not provide diagnosis or treatment recommendations.
- Write in {language}.

CLINICAL NOTES:
{st.session_state.notes}
"""
                        r = client.models.generate_content(
                            model=MODEL, contents=p,
                            config=types.GenerateContentConfig(temperature=0, max_output_tokens=2000)
                        )
                        st.session_state.key_information = r.text or "No information returned."
                    except Exception as e:
                        st.error(f"Could not extract information: {e}")

    with c2:
        if st.button("🖍️ Highlight Important Details", use_container_width=True):
            import re
            terms = [
                "symptoms", "fever", "cough", "pain", "shortness of breath",
                "allergy", "allergies", "medication", "medications",
                "temperature", "oxygen saturation", "blood pressure",
                "diagnosis", "assessment", "follow-up", "dosage",
                "mg", "ml", "mmhg", "spo2"
            ]
            safe = html.escape(st.session_state.notes)
            pattern = re.compile(
                r"(" + "|".join(re.escape(x) for x in sorted(terms, key=len, reverse=True)) + r")",
                re.IGNORECASE
            )
            st.session_state.highlighted_notes = pattern.sub(
                r'<mark style="background:#fde68a;color:#111827;padding:2px;border-radius:3px;">\1</mark>',
                safe
            )

    with c3:
        if st.button("🌐 Translate Summary", use_container_width=True):
            if not st.session_state.summary:
                st.warning("Generate a summary first by asking 'Summarize the clinical notes.'")
            elif not API_KEY:
                st.error("Gemini API key is missing. Check your .env file.")
            else:
                with st.spinner(f"Translating into {language}..."):
                    try:
                        client = genai.Client(api_key=API_KEY)
                        p = f"""Translate this clinical summary into {language}.
Preserve medication names, dosages, dates, and clinical values exactly.
Do not add information or change the meaning.

SUMMARY:
{st.session_state.summary}
"""
                        r = client.models.generate_content(
                            model=MODEL, contents=p,
                            config=types.GenerateContentConfig(temperature=0, max_output_tokens=2500)
                        )
                        st.session_state.translated_summary = r.text or "Translation unavailable."
                    except Exception as e:
                        st.error(f"Translation failed: {e}")

    if st.session_state.key_information:
        with st.expander("📋 Extracted Key Information", expanded=True):
            st.markdown(st.session_state.key_information)

    if st.session_state.highlighted_notes:
        with st.expander("🖍️ Important Details in Your Notes", expanded=True):
            st.markdown(st.session_state.highlighted_notes, unsafe_allow_html=True)

    if st.session_state.translated_summary:
        with st.expander(f"🌐 Translated Summary ({language})", expanded=True):
            st.markdown(st.session_state.translated_summary)

    with st.expander("📑 Compare Two Clinical Reports"):
        st.write("Upload a second TXT or PDF report to compare with the current report.")
        second_file = st.file_uploader(
            "Upload second clinical report", type=["txt", "pdf"],
            key="second_report_uploader"
        )
        if second_file is not None:
            st.markdown(
                f"""
                <div style="
                    background-color: #E2E8F0;
                    color: #000000;
                    -webkit-text-fill-color: #000000;
                    padding: 14px;
                    border-radius: 10px;
                    font-weight: 600;
                    margin-top: 8px;
                ">
                    📄 {html.escape(second_file.name)}
                </div>
                """,
                unsafe_allow_html=True
            )
        if st.button("Compare Reports", use_container_width=True):
            if second_file is None:
                st.warning("Please upload the second clinical report.")
            elif not API_KEY:
                st.error("Gemini API key is missing. Check your .env file.")
            else:
                try:
                    if second_file.name.lower().endswith(".pdf"):
                        reader2 = PdfReader(io.BytesIO(second_file.getvalue()))
                        second_notes = "\n".join(page.extract_text() or "" for page in reader2.pages)
                    else:
                        second_notes = second_file.getvalue().decode("utf-8", errors="ignore")

                    if not second_notes.strip():
                        st.warning("No readable text was found in the second report.")
                    else:
                        with st.spinner("Comparing reports..."):
                            client = genai.Client(api_key=API_KEY)
                            p = f"""
Compare both clinical reports carefully using only the information provided.

Write the complete comparison in {language}.

Use these exact sections:

1. INFORMATION PRESENT IN BOTH REPORTS
- Patient details
- Medical history
- Common symptoms
- Common medications

2. INFORMATION UNIQUE TO REPORT 1
- Details found only in the first report.

3. INFORMATION UNIQUE TO REPORT 2
- Details found only in the second report.

4. CHANGES IN CLINICAL VALUES
- Compare temperature, blood pressure, oxygen saturation,
  heart rate and other available values.
- Show the values from both reports.

5. OVERALL COMPARISON
- Summarize the documented differences.
- Do not assume improvement or deterioration.

IMPORTANT:
- Complete all five sections.
- Do not leave headings empty.
- Mention "Not mentioned" when information is unavailable.
- Do not invent information.
- Do not provide diagnosis or treatment advice.

REPORT 1:
{st.session_state.notes}

REPORT 2:
{second_notes}
"""
                            r = client.models.generate_content(
                                model=MODEL, contents=p,
                                config=types.GenerateContentConfig(temperature=0, max_output_tokens=5000)
                            )
                            st.session_state.comparison_result = r.text or "No comparison returned."
                except Exception as e:
                    st.error(f"Could not compare reports: {e}")

    if st.session_state.comparison_result:
        with st.expander("📊 Report Comparison Result", expanded=True):
            st.markdown(st.session_state.comparison_result)

    st.markdown("---")

# -------------------- WELCOME SCREEN --------------------

if len(st.session_state.messages) == 0:

    st.markdown(
        "<h2 style='text-align:center;'>"
        "Your clinical notes, simplified. 💙"
        "</h2>",
        unsafe_allow_html=True
    )

    st.markdown(
        "<p style='text-align:center;color:#94a3b8;'>"
        "Upload your clinical notes and ask questions. "
        "I'll help summarize the information."
        "</p>",
        unsafe_allow_html=True
    )

    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("### 📋 Summarize Notes")

        st.caption(
            "Generate a structured summary of symptoms, "
            "medical history and treatment."
        )
    with col2:

        st.markdown("### 💬 Ask Questions")

        st.caption(
            "Ask about symptoms, medications, diagnosis "
            "or investigation results."
        )

    st.write("")

    if not st.session_state.notes:

        st.warning(
            "👈 Upload clinical notes from the sidebar "
            "or try the sample clinical case to begin."
        )
# -------------------- CHAT HISTORY --------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# -------------------- CHAT INPUT --------------------

user_prompt = st.chat_input(
    "Ask about your clinical notes..."
)


# -------------------- AI RESPONSE --------------------

if user_prompt:

    st.session_state.messages.append({
        "role": "user",
        "content": user_prompt
    })

    with st.chat_message("user"):
        st.markdown(user_prompt)

    with st.chat_message("assistant"):

        if not API_KEY:

            answer = "Gemini API key is missing. Please check your .env file."
            st.error(answer)

        elif not st.session_state.notes:

            answer = (
                "Please upload clinical notes using the sidebar "
                "or click Try Sample Case first."
            )
            st.markdown(answer)

        else:

            try:
                with st.spinner("HealthNote AI is thinking..."):

                    client = genai.Client(api_key=API_KEY)

                    history = ""

                    for msg in st.session_state.messages[:-1]:
                        history += (
                            msg["role"].upper()
                            + ": "
                            + msg["content"]
                            + "\n"
                        )

                    prompt = f"""
You are HealthNote AI, a clinical notes summarization assistant.

Your tasks:
1. Summarize clinical notes.
2. Answer questions based only on the notes.
3. Explain medical terms in simple language.
4. Extract important clinical information.

SAFETY RULES:
- Do not invent information.
- Do not diagnose patients.
- Do not recommend treatments.
- If information is missing, say it is not mentioned.
- Mention that the response is AI-generated.
- Preserve medication names, dosages and clinical values.

CLINICAL NOTES:
{st.session_state.notes}

PREVIOUS CONVERSATION:
{history}

USER QUESTION:
{user_prompt}

RESPONSE LANGUAGE:
{language}

SUMMARY LENGTH:
{summary_length}

For summaries:
- Short: Include only the main points.
- Medium: Include important details.
- Detailed: Give a complete structured summary.

Use simple language and headings where necessary.
Answer only using the uploaded clinical notes.
"""

                    response = client.models.generate_content(
                        model=MODEL,
                        contents=prompt,
                        config=types.GenerateContentConfig(
                            temperature=0,
                            max_output_tokens=2500
                        )
                    )

                    answer = response.text or "No response was generated."

                st.markdown(answer)

                # Save generated summary for PDF download
                summary_request = any(
                    word in user_prompt.lower()
                    for word in [
                        "summarize",
                        "summary",
                        "overview",
                        "clinical summary"
                    ]
                )

                if summary_request:
                    st.session_state.summary = answer

            except Exception as e:

                answer = "The AI service could not respond."

                st.error(answer)
                st.code(str(e), language="text")

        # Save assistant response in chat history
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })



# -------------------- PDF DOWNLOAD --------------------

if st.session_state.summary:

    st.markdown("---")

    st.markdown("### 📥 Download Clinical Summary")

    def make_pdf(text):

        buffer = io.BytesIO()

        document = SimpleDocTemplate(
            buffer,
            pagesize=A4
        )

        styles = getSampleStyleSheet()

        story = [
            Paragraph(
                "HealthNote AI - Clinical Summary",
                styles["Title"]
            ),
            Spacer(1, 20)
        ]
        for line in text.split("\n"):

            if line.strip():

                safe_line = (
                    line.replace("&", "&amp;")
                    .replace("<", "&lt;")
                    .replace(">", "&gt;")
                )

                story.append(
                    Paragraph(
                        safe_line,
                        styles["Normal"]
                    )
                )

                story.append(Spacer(1, 8))

        story.append(Spacer(1, 20))

        story.append(
            Paragraph(
                "Educational purposes only. "
                "Clinical information must be verified "
                "by qualified healthcare professionals.",
                styles["Italic"]
            )
        )

        document.build(story)

        buffer.seek(0)

        return buffer

    pdf = make_pdf(st.session_state.summary)

    st.download_button(
        "📄 Download Summary PDF",
        data=pdf,
        file_name="HealthNote_AI_Summary.pdf",
        mime="application/pdf"
    )


# -------------------- FOOTER --------------------

st.markdown("---")

st.markdown(
    "<div style='text-align:center;color:#64748b;'>"
    "HealthNote AI • AI-powered clinical notes assistant"
    "</div>",
    unsafe_allow_html=True
)