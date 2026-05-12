import time
import streamlit as st


class PipelineLoader:

    def __init__(self):

        self.progress = st.progress(0)

        self.status = st.empty()

    def update(
        self,
        step: str,
        percent: int
    ):

        self.progress.progress(percent)

        self.status.markdown(
            f"""
            <div class="pipeline-loader">
                ⏳ {step}
            </div>
            """,
            unsafe_allow_html=True
        )

    def success(self):

        self.progress.progress(100)

        self.status.markdown(
            """
            <div class="pipeline-success">
                ✅ Pipeline completed successfully
            </div>
            """,
            unsafe_allow_html=True
        )