import streamlit as st

def setup_page_config():
    """Configure Streamlit page with professional styling and layout settings."""
    st.set_page_config(
        page_title="Contract Analyzer Pro",  # Title displayed in the browser tab
        page_icon="📋",                     # Icon displayed in the browser tab
        layout="wide",                      # Use wide layout for more screen real estate
        initial_sidebar_state="expanded"    # Keep sidebar expanded by default
    )

    # Custom CSS for a professional and modern look and feel
    st.markdown("""
    <style>
    /* Main Header Styling */
    .main-header {
        text-align: center;
        padding: 1rem 0;
        background: linear-gradient(90deg, #1e3c72 0%, #2a5298 100%); /* Blue gradient */
        color: white;
        margin: -1rem -1rem 1rem -1rem; /* Adjust margins to cover page width */
        border-radius: 0 0 10px 10px; /* Rounded bottom corners */
    }
    .main-header h2 {
        font-size: 2.2rem;
        margin-bottom: 0.5rem;
    }
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.9;
    }

    /* Metric Card Styling (used in display.py but related to layout) */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 10px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        border-left: 4px solid #2a5298; /* Default accent color */
        margin: 1rem 0;
        height: 140px; /* Fixed height for uniformity */
        display: flex;
        flex-direction: column;
        justify-content: center;
        text-align: center;
    }
    .metric-card h3 {
        margin: 0 0 0.5rem 0;
        font-size: 1rem;
        color: #2a5298 !important; /* Consistent header color */
        font-weight: 600;
    }
    .metric-card h2 {
        margin: 0;
        font-size: 1.8rem;
        font-weight: bold;
    }
    .metric-card p {
        margin: 0;
        font-size: 1.2rem;
        font-weight: bold;
    }

    /* Specific border colors for risk categories */
    .risk-high { border-left-color: #dc3545 !important; } /* Red */
    .risk-medium { border-left-color: #ffc107 !important; } /* Orange */
    .risk-low { border-left-color: #28a745 !important; } /* Green */

    /* Enhanced Tab Content Styling */
    .tab-content-card {
        background: #ffffff;
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border: 1px solid #e9ecef;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        display: flex;
        flex-direction: column;
    }
    
    .section-header {
        margin: 0 0 1.5rem 0;
        padding: 0.75rem 1rem;
        background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
        border-radius: 8px;
        border-left: 4px solid #2a5298;
        font-size: 1.1rem;
        font-weight: 600;
    }
    
    /* Updated list styling within tabs (non-card look) */
    .content-list {
        list-style: none;
        padding: 0;
        margin: 0;
    }
    
    .content-item {
        margin: 0.5rem 0;
        padding: 0.5rem 1.2rem;
        transition: all 0.2s ease;
        line-height: 1.6;
        font-size: 0.95rem;
        color: #333;
    }
    
    /* Grid layout for recommendation-like sections */
    .recommendations-grid {
        display: grid;
        grid-template-columns: 1fr; /* Default to single column for small screens */
        gap: 1.5rem;
    }
    @media (min-width: 768px) {
        .recommendations-grid {
            grid-template-columns: 1fr 1fr; /* Two columns for larger screens */
        }
    }

    .recommendation-section {
        background: #f8f9fa;
        padding: 1.5rem;
        border-radius: 10px;
        border: 1px solid #e9ecef;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
        display: flex;
        flex-direction: column;
    }

    .recommendation-section h4 {
        color: #2a5298;
        margin-top: 0;
        margin-bottom: 1rem;
        font-size: 1.1rem;
        border-bottom: 1px solid #e0e0e0;
        padding-bottom: 0.5rem;
    }

    .recommendation-section ul {
        list-style: none;
        padding: 0;
        margin: 0;
        flex-grow: 1;
    }

    .recommendation-section li {
        margin-bottom: 0.6rem;
        padding-left: 1.5rem;
        position: relative;
        font-size: 0.92rem;
        line-height: 1.5;
    }

    .recommendation-section li::before {
        content: '\\2022'; /* Bullet symbol */
        font-weight: bold;
        display: inline-block;
        width: 1em;
        margin-left: -1.5em;
        position: absolute;
    }
    /* Specific bullet colors for different recommendation sections */
    .recommendation-section.mitigation li::before { color: #28a745; }
    .recommendation-section.negotiation li::before { color: #17a2b8; }
    .recommendation-section.general_rec li::before { color: #2a5298; }
    .recommendation-section.positive-aspects-section li::before { color: #28a745; }
    .recommendation-section.negative-aspects-section li::before { color: #dc3545; }
    .recommendation-section.general-risks-section li::before { color: #ffc107; }
    .recommendation-section.critical-risks-section li::before { color: #dc3545; }
    .recommendation-section.red-flags-section li::before { color: #dc3545; }


    /* Two Column Layout (General) for initial info blocks */
    .two-column-container {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 2rem;
        margin-top: 1rem;
    }
    @media (max-width: 768px) {
        .two-column-container {
            grid-template-columns: 1fr;
            gap: 1rem;
        }
    }
    
    .column-section {
        background: #ffffff;
        padding: 1.5rem;
        border-radius: 10px;
        border: 1px solid #e9ecef;
        box-shadow: 0 2px 8px rgba(0,0,0,0.05);
    }

    /* Upload Section Styling */
    .upload-section {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); /* Purple gradient */
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 2rem 0;
    }
    
    /* Metadata Card Styling */
    .metadata-card {
        background: #e6f7ff; /* Light blue background */
        padding: 1rem 1.5rem;
        border-radius: 8px;
        border: 1px solid #91d5ff;
        color: #1f77b4; /* Darker blue text */
        font-size: 0.9em;
        margin-top: 1rem;
        text-align: center;
        box-shadow: 0 2px 5px rgba(0,0,0,0.05);
    }

    /* Executive Summary Styling */
    .summary-card {
        background: linear-gradient(135deg, #f8f9fa 0%, #ffffff 100%);
        padding: 2rem;
        border-radius: 12px;
        border: 1px solid #dee2e6;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        margin: 1.5rem 0;
        max-width: 100%;
    }
    
    .summary-text {
        font-size: 1.05rem;
        line-height: 1.7;
        color: #343a40;
        text-align: justify;
        margin: 0;
    }
    
    /* Empty State Styling for sections with no data */
    .empty-state {
        text-align: center;
        padding: 3rem 1rem;
        color: #6c757d;
        background: #f8f9fa;
        border-radius: 10px;
        border: 2px dashed #dee2e6;
    }
    
    .empty-state h4 {
        margin-bottom: 0.5rem;
        color: #6c757d;
    }
    </style>
    """, unsafe_allow_html=True) # Allow Streamlit to render HTML/CSS

def render_header():
    """Render the main professional header for the application."""
    st.markdown("""
    <div class="main-header">
        <h2>📋 Contract Analyzer Pro</h2>
        <p>Advanced AI-Powered Contract Analysis & Risk Assessment</p>
    </div>
    """, unsafe_allow_html=True)

def render_sidebar_upload_and_analyze():
    """Render the file upload and analyze button section in the Streamlit sidebar."""
    st.sidebar.markdown("### 📁 Upload Your Contract")
    st.sidebar.markdown("Supports PDF and DOCX formats.")

    # File uploader widget in the sidebar
    uploaded_file = st.sidebar.file_uploader(
        "Choose your contract file",
        type=["pdf", "docx"],
        help="Upload PDF or DOCX contract documents up to 200MB" # Help text for the uploader
    )

    analyze_clicked = False # Flag to track if the analyze button was clicked

    if uploaded_file:
        # Show success message if a file is uploaded
        st.sidebar.success(f"✅ File uploaded: **{uploaded_file.name}**")
        # Display the analyze button, primary style, full width
        if st.sidebar.button("🚀 Analyze Contract", type="primary", use_container_width=True):
            analyze_clicked = True
    else:
        # If no file is uploaded or file is removed, clear any previous success messages
        st.sidebar.empty()

    return uploaded_file, analyze_clicked