import streamlit as st

from graph.builder import workflow


from voice.voice_engine import (
    listen,
    speak
)

# ---------------------------------------------------
# PAGE CONFIG
# ---------------------------------------------------

st.set_page_config(
    page_title="Math Solver",
    layout="wide"
)

st.title(" AI Math Solver")

# ---------------------------------------------------
# SESSION STATE
# ---------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

# ---------------------------------------------------
# HELPER FUNCTION
# ---------------------------------------------------

def solve_query(query, thread_id):
    if not query:
        st.warning("Please enter a problem.")
        return None

    initial_state = {
        "user_input": query
    }

    config = {
        "configurable": {
            "thread_id": thread_id
        }
    }

    try:
        result = workflow.invoke(
            initial_state,
            config=config
        )
        return result

    except Exception as e:
        st.error(f"Error: {str(e)}")
        return None

# ---------------------------------------------------
# SIDEBAR
# ---------------------------------------------------

with st.sidebar:
    st.header("Features")
    st.write("✅ Algebra (Quadratic)")
    st.write("✅ Calculus (Derivative, Integral, Limit)")
    st.write("✅ Matrices (Determinant, Inverse, Transpose, Eigenvalues, Multiplication)")
    st.write("✅ Statistics (Mean, Median, Mode, Variance, Std Dev)")
    st.write("✅ Voice AI")

    st.subheader("Examples")
    st.code("2x^2 + 3x - 5 = 0")
    st.code("differentiate x**2 + 3x")
    st.code("integrate sin(x)")
    st.code("determinant [[1,2],[3,4]]")
    st.code("mean 10 20 30 40")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# ---------------------------------------------------
# TABS
# ---------------------------------------------------

tab1, tab2 = st.tabs(
    ["Solver", "History"]
)

# ---------------------------------------------------
# SOLVER TAB
# ---------------------------------------------------

with tab1:
    user_input = st.text_input("Enter your math problem")

    col1, col2 = st.columns(2)

    # -----------------------------------------
    # TEXT SOLVE
    # -----------------------------------------
    with col1:
        if st.button("Solve"):
            with st.spinner("Solving..."):
                result = solve_query(user_input, "streamlit_user")

            if result:
                if "error" in result and result["error"]:
                    st.error(result["error"])
                else:
                    answer = result.get("result", "No result available.")
                    st.subheader("Result")
                    st.success(answer)

                    if result.get("steps"):
                        st.subheader("Steps")
                        for step in result["steps"]:
                            st.write(f"• {step}")

                    st.session_state.messages.append(
                        {
                            "user": user_input,
                            "ai": answer
                        }
                    )

    # -----------------------------------------
    # VOICE SOLVE
    # -----------------------------------------
    with col2:
        if st.button(" Voice Input"):
            st.info("Listening...")
            query = listen()

            if not query or query in ("No speech detected", "Could not understand audio"):
                st.error("Could not detect valid speech.")
            else:
                st.write(f"User said: {query}")
                with st.spinner("Solving..."):
                    result = solve_query(query, "voice_user")

                if result:
                    if "error" in result and result["error"]:
                        st.error(result["error"])
                    else:
                        answer = result.get("result", "No result available.")
                        st.success(answer)
                        try:
                            speak(answer)
                        except Exception:
                            pass

                        st.session_state.messages.append(
                            {
                                "user": query,
                                "ai": answer
                            }
                        )


# ---------------------------------------------------
# HISTORY TAB
# ---------------------------------------------------
with tab2:
    st.subheader("Conversation History")
    if not st.session_state.messages:
        st.info("No conversations yet.")
    else:
        for msg in reversed(st.session_state.messages):
            st.write(f" User: {msg['user']}")
            st.write(f"AI: {msg['ai']}")
            st.divider()