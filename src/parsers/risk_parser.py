import re
from typing import Dict, List, Any
from src.data_models.analysis_models import RiskAssessment
from src.parsers.analysis_parser import extract_list_items # Re-use list extraction

def extract_section_items(text: str, current_pattern: str, all_patterns: Dict[str, str]) -> List[str]:
    """
    Extracts content for a specific section from a larger text block.
    It identifies the start of the current section and the start of the next section
    (by looking for other defined patterns) to delineate the content.
    """
    # Find the start of the current section using its pattern
    match = re.search(current_pattern, text, flags=re.IGNORECASE | re.MULTILINE)
    if not match:
        return [] # Return empty list if the section header is not found

    section_start = match.end() # Content starts after the header match

    section_end = len(text) # Assume section goes to the end of the text initially

    # Find the start of the next section to determine the end of the current section's content
    for other_pattern in all_patterns.values():
        if other_pattern == current_pattern:
            continue # Skip the current section's pattern

        # Search for other patterns *after* the current section's start
        other_match = re.search(other_pattern, text[section_start:], flags=re.IGNORECASE | re.MULTILINE)
        if other_match:
            # If another section header is found, update section_end to its start
            section_end = min(section_end, section_start + other_match.start())

    # Extract the content for the current section
    section_content = text[section_start:section_end].strip()

    # Use the shared extract_list_items function to parse the section content
    return extract_list_items(section_content)

def parse_risk_assessment(response: str) -> RiskAssessment:
    """
    Parses the AI agent's response for risk assessment into a structured RiskAssessment object.
    Extracts risk score, category, and various list-based sections.
    """
    assessment = RiskAssessment() # Initialize a new RiskAssessment object

    try:
        response_lower = response.lower() # Convert response to lowercase for case-insensitive matching

        # Extract risk score using regex and validate its range
        risk_score_match = re.search(r'risk[_\s]*score[:\s]*(\d+)', response_lower)
        if risk_score_match:
            score = int(risk_score_match.group(1))
            assessment.risk_score = max(1, min(score, 10)) # Ensure score is between 1 and 10

        # Extract risk category using regex
        category_match = re.search(r'risk[_\s]*category[:\s]*(low|medium|high|critical)', response_lower)
        if category_match:
            assessment.risk_category = category_match.group(1).title() # Capitalize first letter

        # Define patterns for all list-based sections in the risk assessment
        sections = {
            'critical_risks': r'CRITICAL[_\s]*RISKS?[:\s]*',
            'red_flags': r'RED[_\s]*FLAGS?[:\s]*',
            'mitigation_strategies': r'MITIGATION[:\s]*',
            'negotiation_points': r'NEGOTIATION[_\s]*POINTS?[:\s]*',
            'recommendations': r'RECOMMENDATIONS?[:\s]*'
        }

        # Iterate through defined sections and extract their content
        for attr, pattern in sections.items():
            items = extract_section_items(response, pattern, sections)
            setattr(assessment, attr, items[:8]) # Assign extracted items to the corresponding attribute, limit to 8

        # Determine if legal review is needed based on the response
        legal_match = re.search(r'legal[_\s]*review[_\s]*needed[:\s]*([^.\n]+)', response_lower)
        if legal_match:
            assessment.legal_review_needed = legal_match.group(1).strip().title()

    except Exception as e:
        # Log parsing warnings without interrupting the main flow
        print(f"Risk assessment parsing warning: {str(e)}")

    return assessment