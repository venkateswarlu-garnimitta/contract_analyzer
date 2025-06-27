import streamlit as st
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from strands import Agent
from typing import Dict, List, Any, Tuple

# Import data models and parsers
from src.data_models.analysis_models import ContractAnalysis, RiskAssessment
from src.document_processing.chunker import optimized_text_chunking
from src.parsers.analysis_parser import parse_contract_analysis
from src.parsers.risk_parser import parse_risk_assessment

def analyze_contract_optimized(contract_text: str, status_placeholder) -> Dict[str, Any]:
    """
    Optimized contract analysis engine with parallel processing and refined prompts.
    Orchestrates chunking, parallel AI analysis, and final risk assessment.
    """

    # Initialize AI agents (assuming `strands.Agent` is configured globally or handles its own setup)
    analyzer_agent = Agent()
    risk_agent = Agent()

    # Initialize data structure to aggregate analysis results
    contract_analysis = ContractAnalysis()

    try:
        # Step 1: Optimized text chunking
        status_placeholder.info(f"📄 Processing document ({len(contract_text):,} characters)...")
        chunks = optimized_text_chunking(contract_text, chunk_size=4000, chunk_overlap=400)
        status_placeholder.info(f"📝 Document optimally divided into {len(chunks)} chunks")
        time.sleep(2) # Display message for 2 seconds

        # Step 2: Parallel chunk analysis
        # Create a progress bar to show the status of chunk processing
        progress_bar = st.progress(0)

        def analyze_chunk(chunk_data):
            """Helper function to analyze a single chunk using the AI agent."""
            chunk, i = chunk_data

            # Refined prompt for the chunk analysis agent to ensure structured output
            prompt = f"""As a contract analysis expert, analyze this contract section and provide structured output.

CONTRACT SECTION ({i+1}/{len(chunks)}):
{chunk}

Provide analysis in this EXACT format:

## SUMMARY
[One clear paragraph summarizing the key legal and business points of this section]

## POSITIVES
- [Specific beneficial terms, protections, or favorable conditions]
- [Each point should be actionable and specific]

## NEGATIVES
- [Concerning terms, limitations, or unfavorable conditions]
- [Focus on material disadvantages or restrictions]

## RISKS
- [Specific legal, financial, or operational risks]
- [Include potential liabilities or compliance issues]

Keep each point concise but comprehensive. Focus on material issues that impact decision-making."""

            try:
                # Call the AI agent and parse its response
                response = analyzer_agent(prompt)
                return parse_contract_analysis(str(response))
            except Exception as e:
                # Log or handle errors for individual chunk processing without stopping the whole analysis
                print(f"Error analyzing chunk {i+1}: {str(e)}")
                return {'summary': '', 'positives': [], 'negatives': [], 'risks': []}

        # Prepare chunk data for parallel processing
        chunk_data_for_executor = [(chunk, i) for i, chunk in enumerate(chunks)]

        # Use ThreadPoolExecutor for parallel processing of chunks
        with ThreadPoolExecutor(max_workers=3) as executor: # Limit to 3 concurrent workers to avoid API rate limits
            futures = [executor.submit(analyze_chunk, cd) for cd in chunk_data_for_executor]

            # Iterate as futures complete and update progress
            for i, future in enumerate(as_completed(futures)):
                try:
                    result = future.result()
                    # Aggregate results from each chunk analysis
                    contract_analysis.add_chunk_analysis(
                        result['summary'],
                        result['positives'],
                        result['negatives'],
                        result['risks']
                    )
                    # Update Streamlit progress bar
                    progress_bar.progress((i + 1) / len(chunks))
                except Exception as e:
                    # Display warning for specific chunk processing errors
                    st.warning(f"Chunk processing error: {str(e)}")
        progress_bar.empty() # Remove the progress bar after all chunks are processed

        # Step 3: Comprehensive risk assessment using combined analysis
        status_placeholder.info("⚖️ Conducting comprehensive risk assessment...")
        time.sleep(2) # Display message for 2 seconds

        combined_summary = contract_analysis.get_combined_summary()
        all_positives, all_negatives, all_risks = contract_analysis.get_lists()

        # Prepare the prompt for the risk assessment agent using aggregated data
        risk_prompt = f"""As a senior legal and business risk analyst, provide a comprehensive risk assessment of this contract.

CONTRACT OVERVIEW:
{combined_summary[:2000]}...

IDENTIFIED POSITIVES ({len(all_positives)}):
{chr(10).join([f"- {pos[:100]}..." for pos in list(all_positives)[:10]])}

IDENTIFIED NEGATIVES ({len(all_negatives)}):
{chr(10).join([f"- {neg[:100]}..." for neg in list(all_negatives)[:10]])}

IDENTIFIED RISKS ({len(all_risks)}):
{chr(10).join([f"- {risk[:100]}..." for risk in list(all_risks)[:10]])}

Provide your assessment in this EXACT format:

RISK_SCORE: [1-10 where 1=minimal risk, 10=extreme risk]

RISK_CATEGORY: [Low/Medium/High/Critical]

## CRITICAL_RISKS
- [Top 3-5 most severe risks requiring immediate attention]
- [Focus on deal-breakers or major liabilities]

## RED_FLAGS
- [Specific clauses or terms that are highly problematic]
- [Issues that might require contract rejection without changes]

## MITIGATION
- [Specific strategies to address identified risks]
- [Actionable steps to reduce exposure]

## NEGOTIATION_POINTS
- [Key terms that should be renegotiated]
- [Specific changes needed to improve the contract]

## RECOMMENDATIONS
- [Concrete next steps and action items]
- [Professional advice for decision-making]

LEGAL_REVIEW_NEEDED: [Yes/No with brief reasoning]

Be specific, actionable, and prioritize the most material issues."""

        try:
            risk_response = risk_agent(risk_prompt)
            risk_assessment = parse_risk_assessment(str(risk_response))
        except Exception as e:
            st.error(f"Risk assessment failed: {str(e)}")
            # If risk assessment fails, return a default empty RiskAssessment
            risk_assessment = RiskAssessment()

        # Compile all results into a single dictionary to be returned
        return {
            'contract_summary': combined_summary,
            'positive_aspects': list(all_positives)[:15], # Limit lists for display
            'negative_aspects': list(all_negatives)[:15],
            'risk_factors': list(all_risks)[:15],
            'risk_score': risk_assessment.risk_score,
            'risk_category': risk_assessment.risk_category,
            'critical_risks': risk_assessment.critical_risks,
            'red_flags': risk_assessment.red_flags,
            'mitigation_strategies': risk_assessment.mitigation_strategies,
            'negotiation_points': risk_assessment.negotiation_points,
            'legal_review_needed': risk_assessment.legal_review_needed,
            'recommendations': risk_assessment.recommendations,
            'num_characters': len(contract_text), # Add original document metrics
            'num_chunks': len(chunks)
        }

    except Exception as e:
        # Re-raise major errors to be caught by the main application's error handling
        st.error(f"Overall analysis process failed: {str(e)}")
        raise