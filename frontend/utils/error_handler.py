import traceback
import streamlit as st


class AppErrorHandler:

    ERROR_MAP = {

        "quota": (
            "Gemini API quota exhausted.",
            "Please check API billing or "
            "wait for quota reset."
        ),

        "429": (
            "Rate limit exceeded.",
            "Too many requests sent to API."
        ),

        "api key": (
            "Invalid API key.",
            "Verify your environment variables."
        ),

        "json": (
            "Malformed AI response.",
            "LLM returned invalid JSON."
        ),

        "timeout": (
            "Request timeout.",
            "The AI service took too long."
        ),
    }

    @staticmethod
    def handle_error(
        error: Exception,
        show_trace: bool = True
    ):

        raw_message = str(error)

        title = "Unexpected Error"

        message = raw_message

        for key, value in (
            AppErrorHandler.ERROR_MAP
            .items()
        ):

            if key.lower() in (
                raw_message.lower()
            ):

                title = value[0]

                message = value[1]

                break

        st.markdown(
            f"""
            <div class="error-card">
                <div class="error-title">
                    ❌ {title}
                </div>

                <div class="error-message">
                    {message}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        if show_trace:

            with st.expander(
                "Technical Details"
            ):

                st.code(
                    traceback.format_exc()
                )