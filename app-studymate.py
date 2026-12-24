import os
import requests
import gradio as gr

API_KEY = os.environ.get("OPENROUTER_API_KEY", "").strip()
MODEL = os.environ.get("OPENROUTER_MODEL", "openrouter/free")
SESSION = requests.Session()

def ask_ai(question, system_prompt):
    if not str(question or "").strip():
        return "⚠️ Please enter some information first."
    if not API_KEY:
        return "⚠️ OpenRouter API key is not configured. Add OPENROUTER_API_KEY in your hosting provider's Environment/Secrets settings."
    try:
        response = SESSION.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": f"Bearer {API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://studymate-ai.onrender.com",
                "X-Title": "StudyMate AI",
            },
            json={
                "model": MODEL,
                "messages": [
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": str(question)},
                ],
                "temperature": 0.7,
            },
            timeout=90,
        )
        if response.status_code != 200:
            try:
                message = response.json().get("error", {}).get("message", "")
            except Exception:
                message = response.text[:500]
            return f"⚠️ AI service error ({response.status_code}): {message or 'Please try again.'}"
        return response.json()["choices"][0]["message"]["content"]
    except requests.exceptions.Timeout:
        return "⏳ The AI is taking too long to respond. Please try again."
    except requests.exceptions.RequestException as exc:
        return f"⚠️ Connection problem: {exc}"
    except (KeyError, IndexError, TypeError):
        return "⚠️ The AI returned an unexpected response. Please try again."

def study_assistant(question):
    return ask_ai(question, """
You are StudyMate AI, a friendly study assistant for college students.
Explain concepts in simple English with headings, bullet points, steps,
examples, and exam-focused points when useful. Be supportive and beginner-friendly.
""")

def study_planner(subject, days, hours, exam_date):
    if not str(subject or "").strip():
        return "⚠️ Please enter your subject."
    if days is None or hours is None:
        return "⚠️ Please enter preparation days and daily study hours."
    question = f"""Create a realistic personalised study timetable.
Subject: {subject}
Preparation days: {days}
Daily study hours: {hours}
Exam date: {exam_date or "Not provided"}
Include a day-wise plan, topics, revision, practice questions, breaks,
and final revision strategy. Use a clear table if helpful."""
    return ask_ai(question, "You are an expert academic planner. Create practical, realistic study plans for college students.")

def resume_builder(name, education, skills, experience, career):
    if not str(name or "").strip():
        return "⚠️ Please enter your full name."
    if not str(education or "").strip():
        return "⚠️ Please enter your education details."
    question = f"""Create a professional, ATS-friendly beginner resume using only these details.
Full Name: {name}
Education: {education}
Skills: {skills or "Not provided"}
Experience / Projects: {experience or "Not provided"}
Target Career: {career or "Not provided"}
Include a summary, education, skills and projects/experience.
Do not invent qualifications, dates, achievements, employers or skills.
Use placeholders where information is missing. Format in Markdown."""
    return ask_ai(question, "You are a professional resume writer. Create honest, clear, ATS-friendly resumes for beginners and freshers.")

def career_guide(education, interests, skills, goal):
    if not str(education or "").strip():
        return "⚠️ Please enter your education details."
    if not str(interests or "").strip():
        return "⚠️ Please describe your interests."
    question = f"""Suggest suitable career paths and a beginner roadmap.
Education: {education}
Interests: {interests}
Current skills: {skills or "Not provided"}
Career goal: {goal or "Not provided"}
Include options and why they may fit, required skills, a learning roadmap,
portfolio projects, internships to explore, and practical next steps.
Do not guarantee jobs or salaries."""
    return ask_ai(question, "You are a practical career guidance expert for college students. Use simple language and actionable advice.")

CUSTOM_CSS = """
.gradio-container{background:linear-gradient(135deg,#080811,#101027 55%,#090914)!important;color:#fff!important;font-family:'Segoe UI',sans-serif!important}
.gradio-container p,.gradio-container li,.gradio-container strong,.gradio-container em,.gradio-container label,.gradio-container span{color:#fff!important}
.gradio-container h1,.gradio-container h2,.gradio-container h3,.gradio-container h4{color:#fff!important;font-weight:800!important;text-shadow:0 0 12px rgba(168,85,247,.35)}
#hero{text-align:center;padding:38px 15px;border:2px solid #9333ea;border-radius:22px;background:linear-gradient(135deg,#17132e,#101b3a);margin-bottom:22px;box-shadow:0 0 28px rgba(147,51,234,.25)}
#hero h1{color:#fff!important;-webkit-text-fill-color:#fff!important;font-size:42px;font-weight:900}
#hero p{color:#fff!important;font-size:17px}
.feature-card{background:#15152a!important;border:2px solid #7141a5!important;border-radius:16px;padding:18px;text-align:center;margin:6px}
.feature-card h3,.feature-card p{color:#fff!important}
.gradio-container .prose,.gradio-container .markdown{color:#fff!important}
.gradio-container .prose p,.gradio-container .prose li,.gradio-container .markdown p,.gradio-container .markdown li{color:#fff!important;line-height:1.7!important}
.gradio-container [role=tab]{color:#fff!important;font-weight:700!important;background:#15152a!important}
.gradio-container [role=tab][aria-selected=true]{background:#292044!important;border-bottom:3px solid #a855f7!important}
.gradio-container label{color:#fff!important;font-weight:700!important}
.gradio-container input,.gradio-container textarea,.gradio-container [role=textbox]{background:#15152a!important;color:#fff!important;border:2px solid #7141a5!important;border-radius:10px!important}
.gradio-container input::placeholder,.gradio-container textarea::placeholder{color:#c4b5fd!important;opacity:1!important}
.gradio-container .info,.gradio-container small{color:#e9d5ff!important}
.ai-output{background:#111827!important;border:2px solid #7141a5!important;border-radius:15px!important;padding:20px!important;line-height:1.8!important;color:#fff!important}
.ai-output *{color:#fff!important}
.ai-output h1,.ai-output h2,.ai-output h3{color:#d8b4fe!important}
.ai-output a{color:#d8b4fe!important}
button.primary{background:linear-gradient(90deg,#7c3aed,#a855f7)!important;color:#fff!important;border:1px solid #c084fc!important;border-radius:12px!important;font-weight:800!important}
.gradio-container hr{border-color:#7141a5!important}
footer{display:none!important}
"""

with gr.Blocks(
    theme=gr.themes.Base(primary_hue="purple", secondary_hue="indigo", neutral_hue="slate"),
    css=CUSTOM_CSS,
    title="StudyMate AI",
) as demo:
    gr.HTML("""
    <div id="hero">
      <h1>✦ StudyMate AI</h1>
      <p>Your AI-powered study and career companion.</p>
      <p>Learn smarter • Plan better • Build your future</p>
    </div>
    """)
    gr.Markdown("""
## 👋 Welcome to Your Learning Space!

StudyMate AI helps college students with learning, exam preparation,
resume creation and career planning.

**Choose a feature below and get started.**
""")
    with gr.Row():
        gr.HTML('<div class="feature-card"><h3>📚 Study Assistant</h3><p>Understand difficult topics with AI explanations.</p></div>')
        gr.HTML('<div class="feature-card"><h3>📅 Study Planner</h3><p>Create a personalised study timetable.</p></div>')
    with gr.Row():
        gr.HTML('<div class="feature-card"><h3>📄 Resume Builder</h3><p>Build a professional beginner-friendly resume.</p></div>')
        gr.HTML('<div class="feature-card"><h3>🚀 Career Guide</h3><p>Explore careers and create a learning roadmap.</p></div>')

    with gr.Tabs():
        with gr.Tab("📚 Study Assistant"):
            gr.Markdown("### 📚 AI Study Assistant\nAsk questions about your subjects, difficult concepts and exam preparation.")
            q = gr.Textbox(label="Your Question", placeholder="Example: Explain Artificial Intelligence in simple words...", info="Type any question about your studies, subjects or exam preparation.", lines=4)
            b = gr.Button("✨ Ask StudyMate AI", variant="primary")
            o = gr.Markdown(elem_classes=["ai-output"])
            b.click(study_assistant, q, o)

        with gr.Tab("📅 Study Planner"):
            gr.Markdown("### 📅 Smart Study Planner\nCreate a personalised timetable based on your subjects and available time.")
            s = gr.Textbox(label="1. Subject", placeholder="Example: Software Engineering", info="Enter the subject for which you need a study timetable.")
            with gr.Row():
                d = gr.Number(label="2. Preparation Days", value=7, minimum=1, precision=0, info="How many days do you have to prepare?")
                h = gr.Number(label="3. Daily Study Hours", value=3, minimum=1, info="How many hours can you study every day?")
            ed = gr.Textbox(label="4. Exam Date (Optional)", placeholder="Example: 15 January 2027", info="Enter your exam date if you know it.")
            pb = gr.Button("📅 Generate My Study Plan", variant="primary")
            po = gr.Markdown(elem_classes=["ai-output"])
            pb.click(study_planner, [s,d,h,ed], po)

        with gr.Tab("📄 Resume Builder"):
            gr.Markdown("### 📄 AI Resume Builder\nCreate your professional and ATS-friendly resume. Don't worry if you're a fresher!")
            n = gr.Textbox(label="1. Full Name", placeholder="Example: Your full name", info="Enter your complete name.")
            e = gr.Textbox(label="2. Education", placeholder="Example: BCA Final Year, College Name", info="Enter your degree, college name and current year.")
            sk = gr.Textbox(label="3. Skills", placeholder="Example: Python, Excel, Canva, Communication", info="Mention your technical and soft skills.", lines=3)
            ex = gr.Textbox(label="4. Experience / Projects", placeholder="Example: Projects, internships, or Fresher", info="Mention internships, projects or work experience. If none, write Fresher.", lines=4)
            c = gr.Textbox(label="5. Target Career", placeholder="Example: AI Product Manager, Business Analyst", info="Which job role or career are you preparing for?")
            rb = gr.Button("📄 Generate My Professional Resume", variant="primary")
            ro = gr.Markdown(elem_classes=["ai-output"])
            rb.click(resume_builder, [n,e,sk,ex,c], ro)

        with gr.Tab("🚀 Career Guide"):
            gr.Markdown("### 🚀 AI Career Guide\nDiscover career opportunities based on your education, interests and skills.")
            ce = gr.Textbox(label="1. Your Education", placeholder="Example: BCA Final Year", info="Enter your degree, course and education level.")
            i = gr.Textbox(label="2. Your Interests", placeholder="Example: AI, management, design, technology", info="Mention the subjects, industries or activities you like.", lines=2)
            cs = gr.Textbox(label="3. Your Current Skills", placeholder="Example: Basic Python, Excel, Canva", info="Mention the skills you already know.")
            g = gr.Textbox(label="4. Your Career Goal", placeholder="Example: I want a good-paying job in the AI industry", info="Describe the career or job you want to pursue.", lines=2)
            cb = gr.Button("🚀 Explore My Career Options", variant="primary")
            co = gr.Markdown(elem_classes=["ai-output"])
            cb.click(career_guide, [ce,i,cs,g], co)

        with gr.Tab("ℹ️ About"):
            gr.Markdown("""
# ✦ About StudyMate AI

**StudyMate AI** is an AI-powered academic and career assistance platform designed especially for college students.

### 🎯 Our Mission
To make learning, exam preparation and career planning easier and more accessible through Artificial Intelligence.

### ✨ What StudyMate AI Offers
- 📚 AI-powered study assistance
- 📅 Personalised study planning
- 📄 Beginner-friendly resume creation
- 🚀 AI-powered career guidance

### 👩‍💻 Technology Used
- Python
- Gradio
- OpenRouter API
- Artificial Intelligence

### 👥 Target Audience
College students, especially final-year students preparing for examinations, internships and their first jobs.

### 🌟 Project Vision
To help students move from confusion to confidence in their academic and professional journeys.
""")
    gr.HTML("""
    <div style="text-align:center;padding:25px;margin-top:20px;border-top:1px solid #7141A5">
      <h3 style="color:#FFFFFF!important">✦ StudyMate AI</h3>
      <p style="color:#FFFFFF!important">Learn smarter. Grow faster. Build your future.</p>
      <p style="color:#D8B4FE!important;font-size:12px">Powered by Artificial Intelligence</p>
    </div>
    """)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", "10000"))
    demo.queue()
    demo.launch(server_name="0.0.0.0", server_port=port, share=False, show_error=True)
