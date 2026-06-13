# AI Internship Submission – Devansh Raval
## NayePankh Foundation – "NayePankh Sahayak" AI Assistant

This submission covers **both** options of the AI Internship task.

---

## 📁 Contents

| File | Purpose |
|------|---------|
| `NayePankh_AI_Internship_Report.docx` | **Option 1** – Full written report: how AI can help NayePankh Foundation, tasks that can be automated, AI for awareness/volunteer/education/content, recommended AI project, how it works, and a website analysis with AI-integration suggestions. |
| `nayepankh_sahayak_chatbot.html` | **Option 2** – Browser-based prototype of the "NayePankh Sahayak" chatbot (HTML/JS, calls Gemini API). |
| `nayepankh_sahayak.py` | **Option 2** – Command-line version of the same chatbot (Python, Gemini SDK). |
| `README.md` | This file. |

---

## 🤖 About "NayePankh Sahayak"

An AI assistant for NayePankh Foundation that:

- Answers FAQs about **donations, volunteering/internships, certificates, and the NGO's work** using a built-in knowledge base.
- Runs a **multi-step guided workflow** for volunteer/internship sign-up (collects name → city → area of interest → availability → gives a summary).
- **Remembers** visitor details (name, city, interest) during the conversation for personalised replies.
- Falls back to the Foundation's contact details (`contact@nayepankh.com`, +91-8318500748) if it can't answer something.

---

## ▶️ How to Run

### Option A – Web Chatbot (`nayepankh_sahayak_chatbot.html`)
1. Open the HTML file in any text editor.
2. Find this line near the bottom of the `<script>` section:
   ```js
   const GEMINI_API_KEY = "PASTE_YOUR_NEW_GEMINI_API_KEY_HERE";
   ```
3. Replace it with a valid Gemini API key from https://aistudio.google.com/app/apikey
4. Save and open the HTML file in any browser (double-click it). No server needed.

### Option B – Command-line Chatbot (`nayepankh_sahayak.py`)
1. Install the dependency:
   ```bash
   pip install google-generativeai
   ```
2. Set your Gemini API key as an environment variable:
   ```bash
   # Windows (cmd)
   set GEMINI_API_KEY=your_key_here

   # Mac/Linux
   export GEMINI_API_KEY=your_key_here
   ```
3. Run:
   ```bash
   python nayepankh_sahayak.py
   ```
4. Try messages like:
   - `How can I donate?`
   - `I want to volunteer` (starts the multi-step workflow)
   - `Do you give certificates?`
   - `quit` to exit

---

## ⚠️ Security Note

This prototype uses a client-side / local API key for demo purposes. In a real production
deployment on the NayePankh website, the API key should be kept on a backend server
(e.g., a small serverless function) rather than embedded in frontend code, so it isn't
visible to website visitors.

---

## 🧭 Possible Next Steps (mentioned in the report)

- Add a multilingual (Hindi/English) toggle.
- Connect the chatbot's volunteer-sign-up summaries to an email/Google Sheet for the team.
- Embed the chatbot widget directly on nayepankh.com as a floating button.
- Extend the knowledge base as the Foundation's FAQs grow.
