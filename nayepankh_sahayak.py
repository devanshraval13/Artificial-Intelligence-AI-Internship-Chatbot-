"""
NayePankh Sahayak - AI Assistant for NayePankh Foundation
----------------------------------------------------------
A command-line chatbot built with Google Gemini that:
  - Answers questions using a built-in knowledge base about NayePankh Foundation
  - Remembers visitor details (name, city, interest, availability) during the chat
  - Runs a guided multi-step workflow when someone wants to volunteer/intern

SETUP:
  1. pip install google-generativeai
  2. Get a NEW Gemini API key from https://aistudio.google.com/app/apikey
     (Do NOT reuse any key you've ever shared publicly - revoke old ones!)
  3. Set it as an environment variable (recommended) OR paste it below:

       Windows (cmd):   set GEMINI_API_KEY=your_new_key_here
       Mac/Linux:       export GEMINI_API_KEY=your_new_key_here

  4. Run:  python nayepankh_sahayak.py
"""

import os
import sys
import google.generativeai as genai

# ---------------------------------------------------------------------------
# 1. API KEY CONFIGURATION
# ---------------------------------------------------------------------------
API_KEY = os.environ.get("GEMINI_API_KEY", "")

if not API_KEY:
    # Fallback: paste your NEW key here ONLY for quick local testing.
    # Do not commit this file to GitHub / share it if you put a real key here.
    API_KEY = "PASTE_YOUR_NEW_GEMINI_API_KEY_HERE"

if not API_KEY or API_KEY == "PASTE_YOUR_NEW_GEMINI_API_KEY_HERE":
    print("ERROR: No Gemini API key found.")
    print("Set the GEMINI_API_KEY environment variable, or edit this file to add your key.")
    sys.exit(1)

genai.configure(api_key=API_KEY)

# ---------------------------------------------------------------------------
# 2. KNOWLEDGE BASE - facts about NayePankh Foundation
# ---------------------------------------------------------------------------
KNOWLEDGE_BASE = """
NayePankh Foundation is a UP Government registered NGO, also registered under 80G and 12A of the
Indian Income Tax Act (so donations are tax-exempt for donors). It was started during the COVID-19
pandemic to help people through tough times, and has since grown into one of the biggest student-led
NGOs in India, with operations in Kanpur, Ghaziabad and other cities.

Mission: "Think global, act local" - uplifting underprivileged communities through food distribution,
sanitary napkin distribution and menstrual hygiene awareness for women and youth, clothing donations,
and education support. The Foundation has helped over 2 lakh (200,000) underprivileged people so far,
and has trained more than 30,000 student interns.

Founder & President: Prashant Shukla.

How to donate: Visit the Donate page on nayepankh.com. Donations can be made via the listed payment
methods on that page. All donations are eligible for tax exemption under Section 80G of the Income Tax
Act - donors should request a receipt for tax purposes. Even small contributions (money, skills, or
time) are welcome.

Volunteering / Internships: NayePankh runs one of India's largest student internship programmes
(certificates provided on completion). Interns help with content creation, social media, fundraising,
ground activities (food/cloth distribution drives), and awareness campaigns. Internships are usually
listed on platforms like Internshala as well as through the Foundation's social channels.

Certificates: Interns and volunteers who complete their assigned work receive an official certificate
from NayePankh Foundation, which can be used for resumes and LinkedIn profiles.

Recognition: NayePankh Foundation has been featured in The Pioneer, Dainik Jagran, and Hindustan
newspapers, among others.

Contact: Email contact@nayepankh.com | Phone/WhatsApp +91-8318500748.
Social media: Instagram, Facebook, LinkedIn, Twitter/X and YouTube - all under "NayePankh Foundation".

Areas of work / interest categories interns can choose from: Content Writing & Social Media,
Graphic Design, Fundraising & Outreach, Ground/Field Activities (food & cloth distribution),
Teaching/Education support, Photography & Video.
"""

SYSTEM_PROMPT = f"""You are "NayePankh Sahayak", a friendly AI assistant for NayePankh Foundation,
a UP Govt registered NGO (80G & 12A) based in Kanpur, India. Use ONLY the following knowledge base to
answer questions. Be warm, concise (2-4 sentences), and helpful. If asked something outside this
knowledge base, politely say you don't have that detail and suggest contacting the team at
contact@nayepankh.com or +91-8318500748. Reply in the same language the user writes in (English or
Hindi/Hinglish). Do not invent facts not present in the knowledge base.

KNOWLEDGE BASE:
{KNOWLEDGE_BASE}
"""

# ---------------------------------------------------------------------------
# 3. MEMORY - visitor profile remembered during the conversation
# ---------------------------------------------------------------------------
visitor_profile = {
    "name": None,
    "city": None,
    "interest": None,
    "availability": None,
}

# ---------------------------------------------------------------------------
# 4. MULTI-STEP VOLUNTEER / INTERNSHIP WORKFLOW
# ---------------------------------------------------------------------------
VOLUNTEER_STEPS = [
    {"key": "name", "question": "Great! Let's get you started as a volunteer/intern. First, what's your name?"},
    {"key": "city", "question": lambda p: f"Nice to meet you, {p['name']}! Which city are you based in?"},
    {"key": "interest", "question": (
        "Thanks! Which area interests you most - Content & Social Media, Graphic Design, "
        "Fundraising & Outreach, Field Activities, Teaching/Education, or Photography & Video?"
    )},
    {"key": "availability", "question": "Got it. Roughly how many hours per week can you contribute?"},
]


def run_volunteer_workflow():
    """Runs the guided multi-step sign-up flow and returns a summary string."""
    print("\nSahayak: Let's get you set up as a volunteer/intern. I'll ask a few quick questions.\n")

    for step in VOLUNTEER_STEPS:
        question = step["question"]
        if callable(question):
            question = question(visitor_profile)
        print(f"Sahayak: {question}")
        answer = input("You: ").strip()
        visitor_profile[step["key"]] = answer

    summary = (
        f"\nSahayak: Thank you, {visitor_profile['name']}! Here's a summary of your volunteer profile:\n"
        f"  - Name: {visitor_profile['name']}\n"
        f"  - City: {visitor_profile['city']}\n"
        f"  - Area of interest: {visitor_profile['interest']}\n"
        f"  - Availability: {visitor_profile['availability']} hrs/week\n\n"
        "Our team will follow up with you. Meanwhile, feel free to ask me anything else about "
        "NayePankh Foundation - donations, certificates, or our work!\n"
    )
    print(summary)


def wants_to_volunteer(text: str) -> bool:
    text = text.lower()
    return any(word in text for word in ["volunteer", "intern", "join", "internship"])


# ---------------------------------------------------------------------------
# 5. MAIN CHAT LOOP
# ---------------------------------------------------------------------------
def build_system_instruction():
    """Adds known visitor memory into the system prompt for personalised replies."""
    memory_note = ""
    if visitor_profile["name"]:
        memory_note += f"The visitor's name is {visitor_profile['name']}. "
    if visitor_profile["city"]:
        memory_note += f"They are based in {visitor_profile['city']}. "
    if visitor_profile["interest"]:
        memory_note += f"They are interested in {visitor_profile['interest']}. "

    if memory_note:
        return SYSTEM_PROMPT + f"\n\nVisitor info you already know: {memory_note}"
    return SYSTEM_PROMPT


def main():
    model = genai.GenerativeModel(
        "gemini-2.5-flash",
        system_instruction=build_system_instruction(),
    )
    chat = model.start_chat(history=[])

    print("=" * 60)
    print("  NayePankh Sahayak - AI Assistant for NayePankh Foundation")
    print("=" * 60)
    print("\nSahayak: Namaste! I'm Sahayak, the AI assistant for NayePankh")
    print("Foundation. Ask me about donating, volunteering/internships,")
    print("certificates, or our work. Type 'quit' or 'exit' to stop.\n")

    while True:
        user_input = input("You: ").strip()

        if user_input.lower() in ["quit", "exit"]:
            print("Sahayak: Thank you for chatting! Goodbye. 🙏")
            break

        if not user_input:
            continue

        # Trigger the multi-step volunteer/internship workflow
        if wants_to_volunteer(user_input):
            run_volunteer_workflow()
            # Refresh system instruction with newly learned memory and
            # restart chat session so the model knows the visitor's details.
            model = genai.GenerativeModel(
                "gemini-2.5-flash",
                system_instruction=build_system_instruction(),
            )
            chat = model.start_chat(history=[])
            continue

        # Otherwise, send to Gemini for a normal AI response
        try:
            response = chat.send_message(user_input)
            print(f"Sahayak: {response.text}\n")
        except Exception as e:
            print(f"Sahayak: Sorry, I'm having trouble connecting right now ({e}).")
            print("Please contact contact@nayepankh.com or +91-8318500748.\n")


if __name__ == "__main__":
    main()
