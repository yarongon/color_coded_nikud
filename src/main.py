import streamlit as st
from api import get_nikud_from_dicta
from render import render_text

def main():
    st.set_page_config(
        page_title="Color Coded Nikud",
        page_icon="🎨",
        layout="wide"
    )

    st.title("🎨 Color Coded Nikud ✍️")
    st.markdown("Interactive platform for Hebrew text vocalization and semantic color coding.")

    # CSS attributes mapping to layered HTML outputs    
    st.markdown("""
        <style>
    textarea {
        direction: RTL;
        text-align: right;
    }        
        .hebrew-container {
            font-family: 'Frank Ruhl Libre', 'David Libre', 'Times New Roman', serif;
            font-size: 5rem;
            line-height: 2.5;
            direction: rtl;
            text-align: right;
            padding: 2rem;
            background-color: white;
            color: #1a1a1a;
            border-radius: 8px;
            margin-top: 1rem;
            border: 1px solid #e0d8cc;
            white-space: pre-wrap;
        }
        .nikud-word {
            position: relative;
            display: inline-block;
            # font-weight: bold;
        }
        .nikud-layer {
            position: absolute;
            top: 0;
            right: 0;
            white-space: nowrap;
        }
        </style>
    """, unsafe_allow_html=True)

    # Embed Nakdan iframe
    st.subheader("📝 Use Nakdan Vocalization Tool, or enter text with nikud bellow.")
    st.markdown(
        """
        <iframe src="https://nakdan.dicta.org.il/" width="100%" height="550" style="border: 1px solid #e0d8cc; border-radius: 8px;"></iframe>
        """,
        unsafe_allow_html=True
    )
    
    st.markdown("**Copy the text from above and paste it below, or paste text from other site/document:**")
    text_input = st.text_area("Paste text from Nakdan:", height=150, key="text_input")

    if st.button("✨ Render Vocalized Text"):
        if text_input.strip():
            st.session_state["vocalized_text"] = text_input

    if "vocalized_text" in st.session_state:
        st.subheader("Final Color-Coded Output")
        rendered_html = render_text(st.session_state["vocalized_text"], base_text_color="#1a1a1a")
        st.markdown(f'<div class="hebrew-container">{rendered_html}</div>', unsafe_allow_html=True)
        
if __name__ == "__main__":
    main()