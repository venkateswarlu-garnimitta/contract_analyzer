import streamlit as st
from typing import Dict, Any

def render_metadata_card(num_characters: int, num_chunks: int, time_taken: float):
    """
    Renders a permanent metadata card displaying document processing information.
    This card remains visible after analysis completes.
    """
    st.markdown(f"""
    <div class="metadata-card">
        <strong>Analysis Metadata:</strong><br>
        Extracted {num_characters:,} characters<br>
        Document optimally divided into {num_chunks} chunks<br>
        Analysis completed in {time_taken:.1f} seconds
    </div>
    """, unsafe_allow_html=True)

def render_metrics(results: Dict[str, Any]):
    """
    Render key contract analysis metrics (Risk Score, Risk Level, Legal Review, Critical Issues)
    using a professional card-based layout.
    """
    # Create four columns for the metrics cards
    col1, col2, col3, col4 = st.columns(4)

    # Determine CSS class for risk level styling based on risk score
    risk_class = "risk-low" if results['risk_score'] <= 3 else "risk-medium" if results['risk_score'] <= 7 else "risk-high"

    with col1:
        st.markdown(f"""
        <div class="metric-card {risk_class}">
            <h3>Risk Score</h3>
            <h2>{results['risk_score']}/10</h2>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown(f"""
        <div class="metric-card {risk_class}">
            <h3>Risk Level</h3>
            <h2>{results['risk_category']}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown(f"""
        <div class="metric-card">
            <h3>Legal Review</h3>
            <h2>{results['legal_review_needed'].split(' ')[0]}</h2>
        </div>
        """, unsafe_allow_html=True)

    with col4:
        # Calculate total critical issues
        total_issues = len(results.get('critical_risks', [])) + len(results.get('red_flags', []))
        st.markdown(f"""
        <div class="metric-card">
            <h3>Critical Issues</h3>
            <h2>{total_issues}</h2>
        </div>
        """, unsafe_allow_html=True)

def render_analysis_results(results: Dict[str, Any]):
    """
    Render the detailed analysis results, including executive summary and
    tabbed sections for strengths, concerns, critical issues, and recommendations.
    """

    # --- Executive Summary ---
    if results.get('contract_summary'):
        st.markdown("### 📋 Executive Summary")
        # Truncate summary if too long for initial display
        summary_text = results['contract_summary'][:800] + "..." if len(results['contract_summary']) > 800 else results['contract_summary']
        st.markdown(f"""
        <div class="summary-card">
            <p class="summary-text">{summary_text}</p>
        </div>
        """, unsafe_allow_html=True)

    # --- Main Analysis Tabs ---
    # Define tabs for different categories of analysis
    tab1, tab2, tab3, tab4 = st.tabs(["✅ Strengths", "⚠️ Concerns", "🚨 Critical Issues", "💡 Recommendations"])

    with tab1: # Strengths Tab (Positive Aspects)
        html_content_tab1 = '<div class="tab-content-card">'
        html_content_tab1 += '<div class="recommendation-section positive-aspects-section">'
        html_content_tab1 += '<h4>Positive Aspects:</h4>'
        positive_items = results.get('positive_aspects', [])[:10] # Limit items for display
        if positive_items:
            html_content_tab1 += "<ul>"
            for item in positive_items:
                display_text = item if len(item) <= 200 else item[:197] + "..." # Truncate long items
                html_content_tab1 += f'<li class="content-item positive">{display_text}</li>'
            html_content_tab1 += "</ul>"
        else:
            # Display empty state if no positive aspects are identified
            html_content_tab1 += '''
            <div class="empty-state" style="padding: 1rem; border: none; background: none;">
                <p>No specific positive aspects identified.</p>
            </div>
            '''
        html_content_tab1 += '</div>' # Close recommendation-section
        html_content_tab1 += '</div>' # Close tab-content-card
        st.markdown(html_content_tab1, unsafe_allow_html=True)

    with tab2: # Concerns Tab (Negative Aspects & General Risks)
        html_content_tab2 = '<div class="tab-content-card">'
        html_content_tab2 += '<div class="recommendations-grid">' # Use grid for two columns

        # Section for Negative Aspects
        html_content_tab2 += '<div class="recommendation-section negative-aspects-section">'
        html_content_tab2 += '<h4>Negative Aspects:</h4>'
        negative_items = results.get('negative_aspects', [])[:8]
        if negative_items:
            html_content_tab2 += "<ul>"
            for item in negative_items:
                display_text = item if len(item) <= 200 else item[:197] + "..."
                html_content_tab2 += f'<li class="content-item negative">{display_text}</li>'
            html_content_tab2 += "</ul>"
        else:
            html_content_tab2 += '''
            <div class="empty-state" style="padding: 1rem; border: none; background: none;">
                <p>No specific negative aspects identified.</p>
            </div>
            '''
        html_content_tab2 += '</div>' # Close recommendation-section

        # Section for General Risk Factors
        html_content_tab2 += '<div class="recommendation-section general-risks-section">'
        html_content_tab2 += '<h4>General Risk Factors:</h4>'
        risk_factors = results.get('risk_factors', [])[:8]
        if risk_factors:
            html_content_tab2 += "<ul>"
            for item in risk_factors:
                display_text = item if len(item) <= 200 else item[:197] + "..."
                html_content_tab2 += f'<li class="content-item risk">{display_text}</li>'
            html_content_tab2 += "</ul>"
        else:
            html_content_tab2 += '''
            <div class="empty-state" style="padding: 1rem; border: none; background: none;">
                <p>No general risk factors identified.</p>
            </div>
            '''
        html_content_tab2 += '</div>' # Close recommendation-section

        html_content_tab2 += '</div>' # Close recommendations-grid
        html_content_tab2 += '</div>' # Close tab-content-card
        st.markdown(html_content_tab2, unsafe_allow_html=True)


    with tab3: # Critical Issues Tab (Critical Risks & Red Flags)
        html_content_tab3 = '<div class="tab-content-card">'
        html_content_tab3 += '<div class="recommendations-grid">'

        # Section for Critical Risks
        html_content_tab3 += '<div class="recommendation-section critical-risks-section">'
        html_content_tab3 += '<h4>Critical Risks:</h4>'
        critical_risks = results.get('critical_risks', [])[:8]
        if critical_risks:
            html_content_tab3 += "<ul>"
            for item in critical_risks:
                display_text = item if len(item) <= 200 else item[:197] + "..."
                html_content_tab3 += f'<li class="content-item risk">{display_text}</li>'
            html_content_tab3 += "</ul>"
        else:
            html_content_tab3 += '''
            <div class="empty-state" style="padding: 1rem; border: none; background: none;">
                <p>No critical risks identified.</p>
            </div>
            '''
        html_content_tab3 += '</div>' # Close recommendation-section

        # Section for Red Flags
        html_content_tab3 += '<div class="recommendation-section red-flags-section">'
        html_content_tab3 += '<h4>Red Flags:</h4>'
        red_flags = results.get('red_flags', [])[:8]
        if red_flags:
            html_content_tab3 += "<ul>"
            for item in red_flags:
                display_text = item if len(item) <= 200 else item[:197] + "..."
                html_content_tab3 += f'<li class="content-item negative">{display_text}</li>'
            html_content_tab3 += "</ul>"
        else:
            html_content_tab3 += '''
            <div class="empty-state" style="padding: 1rem; border: none; background: none;">
                <p>No red flags identified.</p>
            </div>
            '''
        html_content_tab3 += '</div>' # Close recommendation-section

        html_content_tab3 += '</div>' # Close recommendations-grid
        html_content_tab3 += '</div>' # Close tab-content-card
        st.markdown(html_content_tab3, unsafe_allow_html=True)

    
    with tab4: # Recommendations Tab (Mitigation, Negotiation, General Recommendations)
        html_content = '''
<div class="tab-content-card">
    <div class="recommendations-grid">
        <div class="recommendation-section mitigation">
            <h4>Mitigation Strategies:</h4>
'''
        if results.get('mitigation_strategies'):
            html_content += "<ul>"
            for strategy in results['mitigation_strategies']:
                html_content += f"<li>{strategy}</li>"
            html_content += "</ul>"
        else:
            html_content += '''
            <div class="empty-state" style="padding: 1rem; border: none; background: none;">
                <p>No specific mitigation strategies suggested.</p>
            </div>
        '''

        html_content += '''
            </div>
            <div class="recommendation-section negotiation">
                <h4>Negotiation Points:</h4>
        '''
        if results.get('negotiation_points'):
            html_content += "<ul>"
            for point in results['negotiation_points']:
                html_content += f"<li>{point}</li>"
            html_content += "</ul>"
        else:
            html_content += '''
            <div class="empty-state" style="padding: 1rem; border: none; background: none;">
                <p>No specific negotiation points suggested.</p>
            </div>
        '''

        html_content += '''
            </div>
        </div>
        <div class="recommendation-section general_rec" style="margin-top: 1.5rem;">
            <h4>Next Steps & General Recommendations:</h4>
        '''
        if results.get('recommendations'):
            html_content += "<ul>"
            for rec in results['recommendations']:
                html_content += f"<li>{rec}</li>"
            html_content += "</ul>"
        else:
            html_content += '''
            <div class="empty-state" style="padding: 1rem; border: none; background: none;">
                <p>No general recommendations provided.</p>
            </div>
        '''
        html_content += '''
        </div>
    </div>
''' # Closing tags for tab-content-card and other divs
        st.markdown(html_content, unsafe_allow_html=True)