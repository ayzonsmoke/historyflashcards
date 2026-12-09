import streamlit as st
import os

st.set_page_config(
    page_title="The State of the Economy, 1906–1914 — Flashcards",
    layout="wide",
    page_icon="📚",
)

# Render the full HTML flashcard app inside an iframe so it works
# exactly as it does as a standalone file.
HERE = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(HERE, "flashcards.html"), "r", encoding="utf-8") as f:
    html_content = f.read()

st.title("📚 A-Level History Flashcards")
st.caption("The State of the Economy, 1906–1914 · AQA A-Level · Chapter 2")
st.markdown(
    """
    Click any card to reveal the answer. Use **✓ Known** or **↻ Review** to track
    your progress (stored in your browser, not shared with others).
    """,
)

# Give the frame enough height; the page scrolls internally.
st.components.v1.html(html_content, height=1100, scrolling=True)

st.markdown(
    """
    <div style="margin-top:12px;color:#6b6455;font-size:13px;text-align:center">
      Made for AQA A-Level History · Source: Chapter 2, Section 1 — The Liberal Crisis, 1906–1914
    </div>
    """,
    unsafe_allow_html=True,
)
