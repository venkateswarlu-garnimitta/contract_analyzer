import re
from typing import Dict, List, Any

def clean_section_text(text: str) -> str:
    """
    Enhanced text cleaning function to remove common headers and excessive whitespace.
    This helps in getting clean content for parsing.
    """
    # Remove common section headers (e.g., "## SUMMARY") and normalize whitespace
    text = re.sub(r'#+\s*(SUMMARY|POSITIVES|NEGATIVES|RISKS)[:\s]*', '', text, flags=re.IGNORECASE)
    text = re.sub(r'\s+', ' ', text).strip() # Replace multiple spaces with one and trim
    return text

def extract_list_items(text: str) -> List[str]:
    """
    Improved list extraction with quality filtering.
    It tries various common bullet/numbered list patterns and falls back to line-based
    extraction if patterns don't match, then filters for quality.
    """
    items = []

    # Enhanced patterns for different list formats (bullets, numbered, unicode symbols)
    patterns = [
        r'^[-•*]\s*(.+)',              # Common bullets: -, •, *
        r'^\d+\.\s*(.+)',              # Numbered lists: 1., 2.
        r'^[▪▫■□]\s*(.+)',             # Unicode square bullets
        r'^[→•·]\s*(.+)',              # Alternative unicode bullets
    ]

    for pattern in patterns:
        # Find all matches for the current pattern in the text
        matches = re.findall(pattern, text, flags=re.MULTILINE)
        # Extend the items list with stripped matches, filtering for a minimum length
        items.extend([match.strip() for match in matches if len(match.strip()) > 15])

    # Fallback to line-based extraction if no specific list patterns were found.
    # This is useful for less structured lists where each item is on a new line.
    if not items:
        lines = [line.strip() for line in text.split('\n') if line.strip()]
        # Filter lines for meaningful content and exclude potential headers
        items = [line for line in lines if len(line) > 15 and
                not re.match(r'^(SUMMARY|POSITIVES|NEGATIVES|RISKS)[:\s]*$', line, re.IGNORECASE)]

    # Quality filtering and deduplication for all extracted items
    quality_items = []
    seen = set() # Use a set to track seen items for deduplication

    for item in items:
        # Clean the item: remove leading bullets/numbers that might remain from regex capture
        item = re.sub(r'^[-•*\d\.\)\s]+', '', item).strip()

        # Apply quality checks:
        # 1. Length within a reasonable range (e.g., 20 to 300 characters)
        # 2. Item not already seen (deduplication)
        # 3. Item does not start with common negative/empty indicators (e.g., "None", "N/A")
        if (len(item) > 20 and len(item) < 300 and
            item not in seen and
            not item.lower().startswith(('none', 'n/a', 'not applicable'))):
            quality_items.append(item)
            seen.add(item) # Add to seen set

    # Limit the number of items returned to avoid overwhelming the display
    return quality_items[:10]

def parse_contract_analysis(response: str) -> Dict[str, Any]:
    """
    Parses the AI agent's response for contract analysis into a structured dictionary.
    Handles different sections like SUMMARY, POSITIVES, NEGATIVES, and RISKS.
    """
    result = {'summary': '', 'positives': [], 'negatives': [], 'risks': []}

    try:
        # Split the response into sections based on defined headers (case-insensitive)
        sections = re.split(r'^##?\s*(SUMMARY|POSITIVES|NEGATIVES|RISKS)[:\s]*$',
                          response, flags=re.MULTILINE | re.IGNORECASE)

        section_map = {}
        # Iterate through the split parts to map headers to their content
        for i in range(1, len(sections), 2):
            if i + 1 < len(sections):
                header = sections[i].upper().strip() # Get the header (e.g., "SUMMARY")
                content = sections[i + 1].strip()     # Get the content following the header
                section_map[header] = content

        # Extract summary with validation
        if 'SUMMARY' in section_map:
            summary = clean_section_text(section_map['SUMMARY'])
            if len(summary) > 20: # Ensure summary is substantial
                result['summary'] = summary

        # Extract list items for POSITIVES, NEGATIVES, and RISKS sections
        for section in ['POSITIVES', 'NEGATIVES', 'RISKS']:
            if section in section_map:
                # Use extract_list_items to get a clean list for each section
                items = extract_list_items(section_map[section])
                result[section.lower()] = items # Store in lowercase key (e.g., 'positives')

    except Exception as e:
        # In a real application, you might log this warning
        # For Streamlit, using st.warning directly here would pollute output,
        # so it's handled at a higher level or omitted if not critical.
        print(f"Parser warning in parse_contract_analysis: {str(e)}")

    return result