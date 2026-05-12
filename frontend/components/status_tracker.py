import streamlit as st


class StatusTracker:

    def __init__(self):

        self.container = st.empty()

    def update(
        self,
        title: str,
        status: str = "running"
    ):

        icons = {
            "running": "⏳",
            "success": "✅",
            "error": "❌"
        }

        colors = {
            "running": "#6366F1",
            "success": "#22C55E",
            "error": "#EF4444"
        }

        self.container.markdown(
            f"""
            <div class="status-card"
                 style="
                    border-left:
                    4px solid
                    {colors[status]};
                 ">

                <span>
                    {icons.get(status)}
                </span>

                <span>
                    {title}
                </span>

            </div>
            """,
            unsafe_allow_html=True
        )