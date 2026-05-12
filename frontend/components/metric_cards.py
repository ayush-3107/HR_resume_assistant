import streamlit as st


def render_metrics(df):

    top1, top2, top3 = st.columns(3)

    with top1:

        st.metric(
            "Candidates",
            len(df)
        )

    with top2:

        st.metric(
            "Top Match",
            f"{df.iloc[0]['final_score']}%"
        )

    with top3:

        st.metric(
            "Average Score",
            f"{round(df['final_score'].mean(), 1)}%"
        )