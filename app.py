
import streamlit as st
from main import get_response, MODEL


# Configure the web page
st.set_page_config(
    page_title="Python AI Tutor",
    page_icon="🐍",
    layout="wide"
)


# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Remember the most recent exercise
if "last_exercise" not in st.session_state:
    st.session_state.last_exercise = ""


# Display performance metrics
def display_metrics(metrics):

    with st.expander("Performance Metrics"):

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Input Tokens",
            metrics["input_tokens"]
        )

        col2.metric(
            "Output Tokens",
            metrics["output_tokens"]
        )

        col3.metric(
            "Total Tokens",
            metrics["total_tokens"]
        )

        col4, col5 = st.columns(2)

        col4.metric(
            "Response Time",
            f'{metrics["response_time"]} seconds'
        )

        col5.metric(
            "API Cost",
            f'${metrics["api_cost"]:.2f}'
        )

        st.caption(
            "The model runs locally through Ollama "
            "with no per-token API charges."
        )


# Sidebar
with st.sidebar:
    st.title("Python AI Tutor")

    st.write("Choose a tutoring mode below.")

    mode = st.selectbox(
        "Tutoring Mode",
        [
            "Automatic",
            "Concept Explainer",
            "Code Example Generator",
            "Error Debugger",
            "Exercise Creator",
            "Feedback Provider"
        ]
    )

    st.divider()

    st.subheader("Model Information")
    st.write("Model: Llama 3.2 (3B)")
    st.write("Provider: Ollama")
    st.write("Running locally")

    st.divider()

    st.subheader("Topics")
    st.write("• Variables and Data Types")
    st.write("• Conditional Statements")
    st.write("• Loops")
    st.write("• Functions")
    st.write("• Lists and Dictionaries")
    st.write("• Debugging")

    st.divider()

    # Calculate total session usage
    st.subheader("Session Statistics")

    total_tokens = sum(
        message["metrics"]["total_tokens"]
        for message in st.session_state.messages
        if "metrics" in message
    )

    total_questions = sum(
        1 for message in st.session_state.messages
        if message["role"] == "user"
    )

    st.metric("Questions Asked", total_questions)
    st.metric("Total Tokens Used", total_tokens)
    st.metric("Total API Cost", "$0.00")

    st.divider()

    # Clear conversation history
    if st.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_exercise = ""
        st.rerun()


# Main page
st.title("🐍 Python AI Tutor")

st.caption(
    "Learn Python through explanations, examples, "
    "practice exercises, and feedback."
)

st.divider()


# Display welcome message
if not st.session_state.messages:
    with st.chat_message("assistant"):
        st.markdown(
            "Welcome to Python AI Tutor! "
            "What would you like to learn today?"
        )

    st.info(
        "Ask a Python question or select a tutoring "
        "mode from the sidebar."
    )


# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if "mode" in message:
            st.caption("Mode: " + message["mode"])

        if "metrics" in message:
            display_metrics(message["metrics"])


# Receive student input
user_input = st.chat_input("Ask a Python question...")


if user_input and user_input.strip():

    # Save the student's message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display the student's message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate the tutor response
    with st.chat_message("assistant"):

        with st.spinner("Tutor is thinking..."):

            try:
                response, last_exercise, selected_mode, metrics = get_response(
                    user_input,
                    mode,
                    st.session_state.last_exercise
                )

                # Remember the most recent exercise
                st.session_state.last_exercise = last_exercise

                # Save response and performance information
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": response,
                    "mode": selected_mode,
                    "metrics": metrics
                })

                # Refresh the interface and session statistics
                st.rerun()

            except Exception as error:
                st.error(
                    "Unable to generate a response. "
                    "Make sure Ollama is running."
                )
                st.caption(str(error))
