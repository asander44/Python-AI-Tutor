
import ollama
import time

MODEL = "llama3.2:3b"


# Send a prompt and student input to the LLM
def ask_model(prompt, user_input):

    # Record the starting time
    start_time = time.perf_counter()

    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": user_input}
        ]
    )

    # Calculate response time
    response_time = time.perf_counter() - start_time

    # Collect token information
    input_tokens = response.get("prompt_eval_count", 0) or 0
    output_tokens = response.get("eval_count", 0) or 0

    # Store performance information
    metrics = {
        "input_tokens": input_tokens,
        "output_tokens": output_tokens,
        "total_tokens": input_tokens + output_tokens,
        "response_time": round(response_time, 2),
        "api_cost": 0.00
    }

    return response["message"]["content"], metrics


# Module 1: Concept Explainer
def explain_concept(user_input):
    prompt = """
    You are a Python tutor for beginner students.

    - Explain the concept using simple words.
    - Keep the explanation short and accurate.
    - Provide a small Python code example.
    - Explain what the code does.

    Use this response format:
    Concept Explanation:
    Code Example:
    Code Explanation:
    """

    return ask_model(prompt, user_input)


# Module 2: Code Example Generator
def generate_example(user_input):
    prompt = """
    You are a Python tutor for beginner students.

    - Generate a simple and correct Python example.
    - Include comments explaining the code.
    - Show the expected output.
    - Explain how the code works.

    Use this response format:
    Code Example:
    Expected Output:
    Code Explanation:
    """

    return ask_model(prompt, user_input)


# Module 3: Error Debugger
def debug_code(user_input):
    prompt = """
    You are a Python tutor helping students debug code.

    - Identify the error in the student's code.
    - Explain why the error occurs.
    - Provide the corrected code.
    - Explain how to avoid the error in the future.
    - If no code is provided, ask for it.

    Use this response format:
    Error Identified:
    Error Explanation:
    Corrected Code:
    Helpful Tip:
    """

    return ask_model(prompt, user_input)


# Module 4: Exercise Creator
def create_exercise(user_input):
    prompt = """
    You are a Python tutor for beginner students.

    - Create a beginner-friendly Python exercise.
    - Provide clear instructions.
    - Give the expected output if applicable.
    - Provide a helpful hint.
    - Do not reveal the solution.
    - Ask the student to submit their answer
      starting with 'My answer:'.

    Use this response format:
    Practice Exercise:
    Instructions:
    Expected Output:
    Hint:
    """

    return ask_model(prompt, user_input)


# Module 5: Feedback Provider
def provide_feedback(user_input, last_exercise):
    prompt = """
    You are a Python tutor evaluating a student's answer.

    - Determine if the student's answer is correct.
    - Explain what the student did correctly.
    - Identify any mistakes.
    - Suggest improvements.
    - Provide encouraging and constructive feedback.
    - If no exercise is provided, review the code
      without assuming what the assignment was.

    Use this response format:
    Evaluation:
    What You Did Well:
    Areas for Improvement:
    Feedback:
    """

    student_answer = (
        f"Exercise: {last_exercise}\n"
        f"Student Answer: {user_input}"
    )

    return ask_model(prompt, student_answer)


# Detect the student's intent
def detect_mode(user_input):
    text = user_input.lower()

    if text.startswith("my answer:"):
        return "Feedback Provider"

    elif any(word in text for word in
             ["feedback", "check my answer", "review my code"]):
        return "Feedback Provider"

    elif any(word in text for word in
             ["debug", "error", "fix", "doesn't work"]):
        return "Error Debugger"

    elif any(word in text for word in
             ["exercise", "practice", "problem", "quiz"]):
        return "Exercise Creator"

    elif "example" in text:
        return "Code Example Generator"

    else:
        return "Concept Explainer"


# Select the correct tutoring function
def get_response(user_input, mode, last_exercise=""):

    if mode == "Automatic":
        mode = detect_mode(user_input)

    if mode == "Concept Explainer":
        response, metrics = explain_concept(user_input)

    elif mode == "Code Example Generator":
        response, metrics = generate_example(user_input)

    elif mode == "Error Debugger":
        response, metrics = debug_code(user_input)

    elif mode == "Exercise Creator":
        response, metrics = create_exercise(user_input)
        last_exercise = response

    elif mode == "Feedback Provider":
        response, metrics = provide_feedback(
            user_input, last_exercise
        )

    else:
        response, metrics = explain_concept(user_input)

    return response, last_exercise, mode, metrics


# Terminal version of the tutor
def main():
    print("Welcome to Python AI Tutor!")
    print("Ask me anything about Python.")
    print("Type 'exit' to end the conversation.")

    last_exercise = ""

    while True:
        user_input = input("\nStudent: ").strip()

        if not user_input:
            continue

        if user_input.lower() == "exit":
            print("Thanks for using Python AI Tutor!")
            break

        response, last_exercise, mode, metrics = get_response(
            user_input, "Automatic", last_exercise
        )

        print("\nMode:", mode)
        print("\nTutor:", response)

        # Display performance information
        print("\nPerformance Metrics:")
        print("Input Tokens:", metrics["input_tokens"])
        print("Output Tokens:", metrics["output_tokens"])
        print("Total Tokens:", metrics["total_tokens"])
        print("Response Time:", metrics["response_time"], "seconds")
        print("API Cost: $0.00")


# Prevent the terminal loop from running when imported
if __name__ == "__main__":
    main()
