"""
Strategist Agent - Develops strategies and plans
Analyzes situations and recommends approaches
"""

from typing import Dict, Any


class StrategistAgent:
    """Agent that develops strategies and plans"""
    
    def __init__(self):
        """Initialize strategist agent"""
        self.name = "Strategist"
    
    def generate_response(self, drift_state: str, memory_hits: list = None) -> Dict[str, Any]:
        """Generate response based on drift state"""
        if drift_state == "stable":
            return {
                "message": "You're doing well. Here are some light wellness tips.",
                "actions": ["mindfulness_nudge", "studio_recommendation"]
            }

        if drift_state == "early_warning":
            return {
                "message": "It looks like stress is increasing. Try these steps.",
                "actions": ["journaling_prompt", "sleep_hygiene", "soft_counselor_prompt"]
            }

        if drift_state == "high_risk":
            return {
                "message": "You're not alone. Immediate help is available.",
                "actions": ["tele_manas", "urgent_counselor", "human_alert"]
            }

        return {
            "message": "Welcome. Let's start with a mental health check.",
            "actions": ["phq9_prompt"]
        }
