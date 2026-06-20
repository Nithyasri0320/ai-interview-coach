"""
AI Interview Coach CLI
Powered by Groq AI - Practice Technical & HR interviews with real-time feedback
"""

import os
import sys
from groq import Groq


# ─────────────────────────────────────────────
#  Color helpers
# ─────────────────────────────────────────────
class Color:
    HEADER  = "\033[95m"
    BLUE    = "\033[94m"
    CYAN    = "\033[96m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    RED     = "\033[91m"
    BOLD    = "\033[1m"
    RESET   = "\033[0m"

def c(text, color):
    return f"{color}{text}{Color.RESET}"

def divider(char="─", length=55):
    print(c(char * length, Color.CYAN))


# ─────────────────────────────────────────────
#  Groq setup
# ─────────────────────────────────────────────
api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    print(c("\n  ❌ GROQ_API_KEY not set!", Color.RED))
    print(c('  Run: $env:GROQ_API_KEY="your_key_here"', Color.YELLOW))
    sys.exit(1)

client = Groq(api_key=api_key)

def ask_groq(prompt: str) -> str:
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=512
    )
    return response.choices[0].message.content.strip()


# ─────────────────────────────────────────────
#  Question Generator
# ─────────────────────────────────────────────
def get_question(interview_type: str, asked_questions: list) -> str:
    already_asked = "\n".join(asked_questions) if asked_questions else "None"
    prompt = f"""You are an expert interview coach.
Generate ONE clear {interview_type} interview question.
Previously asked (do NOT repeat): {already_asked}
Return ONLY the question, nothing else."""
    return ask_groq(prompt)


# ─────────────────────────────────────────────
#  Feedback Generator
# ─────────────────────────────────────────────
def get_feedback(question: str, answer: str) -> str:
    prompt = f"""You are a supportive interview coach.
Question: {question}
Candidate's Answer: {answer}

Give feedback in this format:
✅ Strengths: (1-2 points)
⚠️  Improvements: (1-2 points)
💡 Tip: (one actionable advice)

Keep it concise and encouraging. Max 5 sentences."""
    return ask_groq(prompt)


# ─────────────────────────────────────────────
#  Interview Session
# ─────────────────────────────────────────────
def choose_interview_type() -> str:
    print()
    print(c("  Select Interview Type:", Color.BOLD))
    print(c("  1", Color.YELLOW) + " → Technical (Python, DSA, Problem-Solving)")
    print(c("  2", Color.YELLOW) + " → HR & Behavioral")
    print(c("  3", Color.YELLOW) + " → Both (Mixed)")
    print()
    while True:
        choice = input(c("  Your choice (1/2/3): ", Color.CYAN)).strip()
        if choice == "1":
            return "Technical Python and Data Structures"
        elif choice == "2":
            return "HR and Behavioral"
        elif choice == "3":
            return "mixed Technical and HR Behavioral"
        else:
            print(c("  ❌ Please enter 1, 2, or 3", Color.RED))


def choose_num_questions() -> int:
    while True:
        try:
            n = int(input(c("  How many questions? (1–10): ", Color.CYAN)).strip())
            if 1 <= n <= 10:
                return n
            print(c("  ❌ Enter a number between 1 and 10", Color.RED))
        except ValueError:
            print(c("  ❌ Please enter a valid number", Color.RED))


def run_session():
    print()
    divider("═")
    print(c("   🎯  AI INTERVIEW COACH CLI", Color.BOLD + Color.HEADER))
    print(c("   Powered by Groq AI ⚡", Color.CYAN))
    divider("═")

    interview_type = choose_interview_type()
    total_questions = choose_num_questions()

    print()
    print(c(f"  🚀 Starting {interview_type} interview — {total_questions} question(s)", Color.GREEN))
    print(c("  Type your answer and press Enter. Type 'skip' to skip.", Color.YELLOW))
    divider()

    asked_questions = []
    answered = 0

    for q_num in range(1, total_questions + 1):
        print()
        print(c(f"  ⏳ Generating question {q_num}/{total_questions}...", Color.BLUE))

        question = get_question(interview_type, asked_questions)
        asked_questions.append(question)

        print()
        divider("·")
        print(c(f"  Q{q_num}: ", Color.BOLD + Color.YELLOW) + question)
        divider("·")
        print()

        answer = input(c("  Your Answer: ", Color.GREEN)).strip()

        if answer.lower() == "skip" or not answer:
            print(c("  ⏭️  Skipped.\n", Color.YELLOW))
            continue

        print()
        print(c("  🤔 Analyzing your answer...", Color.BLUE))
        feedback = get_feedback(question, answer)

        print()
        divider()
        print(c("  📋 FEEDBACK:", Color.BOLD + Color.CYAN))
        print()
        for line in feedback.split("\n"):
            print(f"  {line}")
        divider()
        answered += 1

        if q_num < total_questions:
            input(c("\n  Press Enter for next question...", Color.YELLOW))

    print()
    divider("═")
    print(c("  🏁  SESSION COMPLETE!", Color.BOLD + Color.GREEN))
    print(c(f"  You answered {answered} / {total_questions} questions.", Color.CYAN))
    divider("═")

    again = input(c("\n  Start another session? (y/n): ", Color.YELLOW)).strip().lower()
    if again == "y":
        run_session()
    else:
        print()
        print(c("  👏 Great practice! Keep going — you've got this! 💪", Color.GREEN))
        print()


# ─────────────────────────────────────────────
#  Entry point
# ─────────────────────────────────────────────
if __name__ == "__main__":
    try:
        run_session()
    except KeyboardInterrupt:
        print(c("\n\n  👋 Interview session ended. Bye!\n", Color.YELLOW))
        sys.exit(0)
