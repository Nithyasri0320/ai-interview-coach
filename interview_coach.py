"""
AI Interview Coach CLI
Powered by Claude AI - Practice Technical & HR interviews with real-time feedback
"""

import anthropic
import time
import sys


# ─────────────────────────────────────────────
#  Color helpers (works on Windows too via ANSI)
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
#  Claude API helper
# ─────────────────────────────────────────────
client = anthropic.Anthropic()

def ask_claude(system_prompt: str, user_message: str) -> str:
    """Send a message to Claude and return the response."""
    message = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=system_prompt,
        messages=[{"role": "user", "content": user_message}]
    )
    return message.content[0].text.strip()


# ─────────────────────────────────────────────
#  Question Generator
# ─────────────────────────────────────────────
QUESTION_SYSTEM = """You are an expert technical and HR interview coach.
Generate ONE clear interview question based on the type requested.
Return ONLY the question itself — no numbering, no explanation, no preamble.
Make it realistic and challenging but fair."""

def get_question(interview_type: str, asked_questions: list[str]) -> str:
    already_asked = "\n".join(asked_questions) if asked_questions else "None"
    prompt = f"""Generate a {interview_type} interview question.
Previously asked questions (do NOT repeat these):
{already_asked}

Return only the question."""
    return ask_claude(QUESTION_SYSTEM, prompt)


# ─────────────────────────────────────────────
#  Feedback Generator
# ─────────────────────────────────────────────
FEEDBACK_SYSTEM = """You are a supportive but honest interview coach.
Evaluate the candidate's answer to the interview question.
Structure your feedback as:
✅ Strengths: what they did well (1-2 points)
⚠️  Improvements: what could be better (1-2 points)
💡 Tip: one actionable advice for next time

Keep it concise, friendly, and encouraging. Max 5 sentences total."""

def get_feedback(question: str, answer: str) -> str:
    prompt = f"""Interview Question: {question}

Candidate's Answer: {answer}

Provide structured feedback."""
    return ask_claude(FEEDBACK_SYSTEM, prompt)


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
    # ── Banner ──
    print()
    divider("═")
    print(c("   🎯  AI INTERVIEW COACH CLI", Color.BOLD + Color.HEADER))
    print(c("   Practice. Get Feedback. Improve.", Color.CYAN))
    divider("═")

    interview_type = choose_interview_type()
    total_questions = choose_num_questions()

    print()
    print(c(f"  🚀 Starting {interview_type} interview — {total_questions} question(s)", Color.GREEN))
    print(c("  Type your answer and press Enter. Type 'skip' to skip a question.", Color.YELLOW))
    divider()

    asked_questions = []
    session_log = []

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

        if answer.lower() == "skip":
            print(c("  ⏭️  Question skipped.\n", Color.YELLOW))
            session_log.append({"question": question, "answer": "[Skipped]", "feedback": "[Skipped]"})
            continue

        if not answer:
            print(c("  ⚠️  No answer given. Moving on.\n", Color.YELLOW))
            session_log.append({"question": question, "answer": "[No answer]", "feedback": "[No answer]"})
            continue

        print()
        print(c("  🤔 Analyzing your answer...", Color.BLUE))
        feedback = get_feedback(question, answer)

        print()
        divider()
        print(c("  📋 FEEDBACK:", Color.BOLD + Color.CYAN))
        print()
        # indent feedback lines
        for line in feedback.split("\n"):
            print(f"  {line}")
        divider()

        session_log.append({"question": question, "answer": answer, "feedback": feedback})

        if q_num < total_questions:
            input(c("\n  Press Enter for next question...", Color.YELLOW))

    # ── Session Summary ──
    print()
    divider("═")
    print(c("  🏁  SESSION COMPLETE!", Color.BOLD + Color.GREEN))
    print(c(f"  You answered {sum(1 for s in session_log if s['answer'] not in ['[Skipped]', '[No answer]'])} / {total_questions} questions.", Color.CYAN))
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
