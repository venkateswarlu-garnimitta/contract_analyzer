from typing import Dict, List, Any, Tuple

class ContractAnalysis:
    """Stores aggregated analysis with deduplication for contract summaries, positives, negatives, and risks."""
    def __init__(self):
        self.summaries: List[str] = []      
        self.positives: set = set()        
        self.negatives: set = set()         
        self.risks: set = set()             

    def add_chunk_analysis(self, summary: str, positives: List[str], negatives: List[str], risks: List[str]):
        """Adds analysis from a single chunk, deduplicating lists and filtering by length."""
        if summary and len(summary.strip()) > 20:
            self.summaries.append(summary.strip())

  
        self.positives.update([p.strip() for p in positives if len(p.strip()) > 15])
        self.negatives.update([n.strip() for n in negatives if len(n.strip()) > 15])
        self.risks.update([r.strip() for r in risks if len(r.strip()) > 15])

    def get_combined_summary(self) -> str:
        """Combines all individual chunk summaries into a single string."""
        return " ".join(self.summaries)

    def get_lists(self) -> Tuple[List[str], List[str], List[str]]:
        """Returns the aggregated positive, negative, and risk items as lists."""
     
        return list(self.positives), list(self.negatives), list(self.risks)

class RiskAssessment:
    """Enhanced data structure to store detailed risk assessment results."""
    def __init__(self):
        self.risk_score: int = 5
        self.risk_category: str = "Medium"
        self.critical_risks: List[str] = []
        self.red_flags: List[str] = []
        self.mitigation_strategies: List[str] = []
        self.negotiation_points: List[str] = []
        self.legal_review_needed: str = "Recommended"
        self.recommendations: List[str] = []
        self.confidence_level: str = "High"
