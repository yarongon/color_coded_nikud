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
            font-size: 3.5rem;
            line-height: 2.5;
            direction: rtl;
            text-align: right;
            padding: 2rem;
            background-color: #fdfaf5;
            color: #1a1a1a;
            border-radius: 8px;
            margin-top: 1rem;
            border: 1px solid #e0d8cc;
            white-space: pre-wrap;
        }
        .nikud-word {
            position: relative;
            display: inline-block;
        }
        .nikud-layer {
            position: absolute;
            top: 0;
            right: 0;
            white-space: nowrap;
        }
        </style>
    """, unsafe_allow_html=True)

    text_input = st.text_area("Enter plain Hebrew text or text with Nikud:", height=150)

    col1, col2 = st.columns(2)
    
    if col1.button("✨ Generate Nikud (Dicta API)"):
        if text_input.strip():
            with st.spinner("Fetching nikud..."):
                vocalized = get_nikud_from_dicta(text_input)
                st.session_state["vocalized_text"] = vocalized
                st.rerun()

    # if col2.button("🛠️ Process Manual Input"):
    #     if text_input.strip():
    #         st.session_state["vocalized_text"] = text_input
    #         st.rerun()

    if "vocalized_text" in st.session_state:
        st.subheader("Edit & Review Nikud")
        
        with st.form("edit_form"):
            edited_text = st.text_area(
                "Refine the generated nikud:", 
                value=st.session_state["vocalized_text"],
                height=150
            )
            submit_edits = st.form_submit_button("Render Colors")
            
        if submit_edits:
            st.session_state["vocalized_text"] = edited_text
            
        st.subheader("Final Color-Coded Output")
        rendered_html = render_text(st.session_state["vocalized_text"], base_text_color="#1a1a1a")
        st.markdown(f'<div class="hebrew-container">{rendered_html}</div>', unsafe_allow_html=True)
        
        st.markdown("### Export")
        st.code(st.session_state["vocalized_text"], language="text")

if __name__ == "__main__":
    main()