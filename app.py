import streamlit as st
import os
import zipfile
import io
from graph import run_pipeline

# Page config
st.set_page_config(
    page_title="Multi-Agent Coding Assistant",
    page_icon="🤖",
    layout="wide"
)

# Title
st.title("🤖 Multi-Agent Coding Assistant")
st.markdown("*Powered by LangGraph + Groq + Qwen3*")
st.divider()

# Input Section
st.subheader("📝 Describe Your Project")
user_request = st.text_area(
    label="What do you want to build?",
    placeholder="e.g. Build a calculator web app with add, subtract, multiply and divide buttons.",
    height=120
)

# Generate Button
if st.button("🚀 Generate Project", type="primary", use_container_width=True):
    if not user_request.strip():
        st.warning("⚠️ Please describe your project first!")
    else:
        # Run the pipeline
        with st.spinner("🧠 Agents are working on your project..."):

            # Progress tracking
            progress = st.progress(0, text="Starting pipeline...")

            try:
                progress.progress(10, text="🧠 Planner Agent is analyzing your request...")
                result = run_pipeline(user_request)
                progress.progress(100, text="✅ Done!")

                # Store result in session state
                st.session_state["result"] = result
                st.success("✅ Project generated successfully!")

            except Exception as e:
                st.error(f"❌ Something went wrong: {str(e)}")
                st.stop()

# Display Results
if "result" in st.session_state:
    result = st.session_state["result"]

    # Three columns for the three agents output
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📋 Project Plan")
        st.text_area(
            label="Planner Output",
            value=result.get("project_plan", ""),
            height=300,
            key="plan_output"
        )

    with col2:
        st.subheader("🏗️ Architecture")
        st.text_area(
            label="Architect Output",
            value=result.get("architecture", ""),
            height=300,
            key="arch_output"
        )

    st.divider()

    # Generated Files Section
    st.subheader("💻 Generated Code Files")

    generated_files = result.get("generated_files", {})

    if not generated_files:
        st.warning("⚠️ No files were generated. Try a more specific project description.")
    else:
        # Show each file in a tab
        file_names = list(generated_files.keys())
        tabs = st.tabs(file_names)

        for i, tab in enumerate(tabs):
            with tab:
                file_name = file_names[i]
                code = generated_files[file_name]
                st.code(code, language="python" if file_name.endswith(".py") else "html")

        st.divider()

        # Download as ZIP
        st.subheader("📦 Download Your Project")

        zip_buffer = io.BytesIO()
        with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
            for file_name, code in generated_files.items():
                zip_file.writestr(file_name, code)
        zip_buffer.seek(0)

        st.download_button(
            label="⬇️ Download Project as ZIP",
            data=zip_buffer,
            file_name="generated_project.zip",
            mime="application/zip",
            type="primary",
            use_container_width=True
        )

# Sidebar
with st.sidebar:
    st.header("ℹ️ How It Works")
    st.markdown("""
    **3 AI Agents work together:**
    
    1. 🧠 **Planner Agent**  
       Reads your request and creates a project plan
       
    2. 🏗️ **Architect Agent**  
       Breaks the plan into file-by-file tasks
       
    3. 💻 **Coder Agent**  
       Writes the actual code for each file
    """)

    st.divider()

    st.header("💡 Example Prompts")
    st.markdown("""
    - *Build a calculator web app*
    - *Create a todo list app with Flask*
    - *Build a REST API for a bookstore*
    - *Create a weather dashboard with Python*
    """)

    st.divider()
    st.caption("Built with LangGraph + Groq + Streamlit")