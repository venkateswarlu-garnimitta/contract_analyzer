import streamlit as st
import tempfile
import os
import time

# Import functions from newly created modules
from src.document_processing.extractor import extract_text_from_file
from src.agents.analysis_engine import analyze_contract_optimized
from src.ui.layout import setup_page_config, render_header, render_sidebar_upload_and_analyze
from src.ui.display import render_metadata_card, render_metrics, render_analysis_results

def process_contract(uploaded_file):
    """Process the uploaded contract file."""
    file_extension = uploaded_file.name.split('.')[-1].lower()

    # Create a temporary file to save the uploaded content
    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{file_extension}") as tmp_file:
        tmp_file.write(uploaded_file.read())
        file_path = tmp_file.name

    # Create a single placeholder for all temporary status messages
    status_placeholder = st.empty()

    try:
        # Extract text from the temporary file
        with st.spinner("📄 Extracting text from document..."):
            file_type = "pdf" if file_extension == "pdf" else "docx"
            contract_text = extract_text_from_file(file_path, file_type)

        # Validate extracted text length
        if len(contract_text) < 500:
            status_placeholder.error("⚠️ Document appears too short for meaningful analysis. Please upload a comprehensive contract.")
            time.sleep(5)
            status_placeholder.empty()
            return

        # Analyze the contract using the optimized engine
        with st.spinner("🤖 AI analysis in progress... This may take a few moments."):
            start_time = time.time()
            # Pass the placeholder to the analysis function for real-time updates
            results = analyze_contract_optimized(contract_text, status_placeholder)
            end_time = time.time()

        time_taken = end_time - start_time
        status_placeholder.empty() # Clear all temporary messages once analysis is done

        # Display analysis results in the UI
        st.markdown("---")
        st.markdown("## 📊 Analysis Results")

        # Display metadata card permanently
        render_metadata_card(results['num_characters'], results['num_chunks'], time_taken)

        # Render main metrics and detailed analysis tabs
        render_metrics(results)
        render_analysis_results(results)

    except Exception as e:
        # Catch and display any errors during the process
        status_placeholder.error(f"❌ Analysis failed: {str(e)}") # Use the placeholder for errors too
        time.sleep(5) # Display error for a few seconds
        status_placeholder.empty()
    finally:
        # Ensure the temporary file is deleted
        if os.path.exists(file_path):
            os.unlink(file_path)

def main():
    """Main function to run the Streamlit application."""
    setup_page_config()  # Configure Streamlit page settings
    render_header()      # Render the application header

    # Handle file upload and analysis trigger from the sidebar
    uploaded_file, analyze_clicked = render_sidebar_upload_and_analyze()

    if analyze_clicked and uploaded_file:
        # If a file is uploaded and analyze button is clicked, process the contract
        process_contract(uploaded_file)
    elif uploaded_file:
        # If a file is uploaded but analyze button not yet clicked
        st.info("Click '🚀 Analyze Contract' in the sidebar to start the analysis.")
    else:
        # Default display for the initial state when no file is uploaded
        st.markdown("---")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            ### 🔍 What We Analyze
            - Contract terms & conditions
            - Risk factors & liabilities
            - Favorable & unfavorable clauses
            - Legal compliance issues
            """)

        with col2:
            st.markdown("""
            ### ⚡ Key Features
            - AI-powered analysis
            - Risk scoring (1-10)
            - Actionable recommendations
            - Professional reports
            """)

        with col3:
            st.markdown("""
            ### 🛡️ Security
            - Secure file processing
            - No data retention
            - Privacy protected
            - Enterprise-grade security
            """)

if __name__ == "__main__":
    main()