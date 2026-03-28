"""
Orchestrator Agent - Coordinates all other agents
Manages workflow execution and aggregates results
"""

from agents.archivist import ArchivistAgent
from agents.auditor import AuditorAgent
from agents.strategist import StrategistAgent
from agents.safebio import SafeBioAgent
from embedding import embed


class MASOrchestrator:
    """Master orchestrator that coordinates all agents"""
    
    def __init__(self, qdrant):
        """Initialize orchestrator with Qdrant client"""
        self.archivist = ArchivistAgent(qdrant)
        self.auditor = AuditorAgent()
        self.strategist = StrategistAgent()
        self.safebio = SafeBioAgent()

    def process_chat(self, user_id: str, message: str) -> dict:
        """Process chat message through MAS pipeline"""
        # Store message in memory
        self.archivist.store_memory("chat_memory", user_id, message, {})

        # Retrieve similar memories for context
        memory_hits = self.archivist.retrieve_memory("chat_memory", message, user_id)
        baseline_vecs = [hit.vector for hit in memory_hits]

        # Compute drift detection
        current_vec = embed(message)
        drift_score, drift_state = self.auditor.compute_drift(current_vec, baseline_vecs)

        # Generate response based on drift state
        strategy = self.strategist.generate_response(drift_state, memory_hits)

        return {
            "reply": strategy["message"],
            "drift_state": drift_state,
            "drift_score": drift_score,
            "actions": strategy["actions"]
        }

