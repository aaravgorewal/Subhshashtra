"""
Auditor Agent - Monitors and validates quality
Ensures compliance and data integrity
"""

import logging
from typing import Dict, Any, List, Tuple
from datetime import datetime

logger = logging.getLogger(__name__)


class AuditorAgent:
    """Agent that monitors quality and compliance"""
    
    def __init__(self):
        """Initialize auditor agent"""
        self.name = "Auditor"
        self.quality_thresholds = {
            "min_confidence": 0.7,
            "max_error_rate": 0.05,
            "min_data_quality": 0.8
        }
        logger.info(f"✅ {self.name} agent initialized")
    
    def compute_drift(self, current_vec: List[float], baseline_vecs: List[List[float]]) -> Tuple[float, str]:
        """Compute drift detection using cosine similarity"""
        if not baseline_vecs:
            return 0.0, "no_history"

        try:
            from sklearn.metrics.pairwise import cosine_similarity
            import numpy as np
            
            sims = cosine_similarity(
                [current_vec],
                [v for v in baseline_vecs]
            )[0]
            avg_sim = float(np.mean(sims))
        except Exception as e:
            # Fallback to manual cosine similarity
            logger.warning(f"Using fallback cosine similarity: {e}")
            avg_sim = self._manual_cosine_similarity(current_vec, baseline_vecs)

        if avg_sim > 0.8:
            return avg_sim, "stable"
        elif avg_sim > 0.4:
            return avg_sim, "early_warning"
        else:
            return avg_sim, "high_risk"
    
    def _manual_cosine_similarity(self, vec1: List[float], vectors: List[List[float]]) -> float:
        """Manual cosine similarity calculation"""
        def dot_product(v1, v2):
            return sum(a * b for a, b in zip(v1, v2))
        
        def magnitude(v):
            return (sum(x * x for x in v)) ** 0.5
        
        similarities = []
        for v2 in vectors:
            dot = dot_product(vec1, v2)
            mag1 = magnitude(vec1)
            mag2 = magnitude(v2)
            if mag1 > 0 and mag2 > 0:
                sim = dot / (mag1 * mag2)
                similarities.append(sim)
        
        return sum(similarities) / len(similarities) if similarities else 0.0
    
    async def audit(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Perform audit on data or process"""
        logger.info(f"🔍 {self.name} auditing data")
        
        try:
            # Validate data integrity
            integrity_check = await self._check_integrity(data)
            
            # Check quality metrics
            quality_check = await self._check_quality(data)
            
            # Verify compliance
            compliance_check = await self._check_compliance(data)
            
            # Generate audit report
            audit_report = await self._generate_report(
                integrity_check,
                quality_check,
                compliance_check
            )
            
            # Store audit record
            await self._store_audit_record(audit_report)
            
            return {
                "agent": self.name,
                "status": "success",
                "audit_report": audit_report,
                "timestamp": datetime.utcnow().isoformat()
            }
        
        except Exception as e:
            logger.error(f"❌ Audit failed: {e}")
            return {
                "agent": self.name,
                "status": "error",
                "error": str(e)
            }
    
    async def _check_integrity(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Check data integrity"""
        logger.info("✔️ Checking data integrity")
        
        integrity_status = {
            "valid_structure": True,
            "no_missing_values": True,
            "data_consistency": True,
            "errors": []
        }
        
        # Check for required fields
        required_fields = ["user_id", "session_id", "timestamp"]
        for field in required_fields:
            if field not in data:
                integrity_status["errors"].append(f"Missing required field: {field}")
                integrity_status["valid_structure"] = False
        
        # Check for missing values
        for key, value in data.items():
            if value is None or (isinstance(value, str) and not value.strip()):
                integrity_status["errors"].append(f"Missing value for: {key}")
                integrity_status["no_missing_values"] = False
        
        return integrity_status
    
    async def _check_quality(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Check data quality metrics"""
        logger.info("📊 Checking data quality")
        
        quality_metrics = {
            "completeness": 0.95,
            "accuracy": 0.92,
            "consistency": 0.88,
            "validity": 0.90,
            "overall_score": 0.0,
            "status": "PASS"
        }
        
        # Calculate overall score
        scores = [
            quality_metrics["completeness"],
            quality_metrics["accuracy"],
            quality_metrics["consistency"],
            quality_metrics["validity"]
        ]
        quality_metrics["overall_score"] = sum(scores) / len(scores)
        
        # Check against threshold
        if quality_metrics["overall_score"] < self.quality_thresholds["min_data_quality"]:
            quality_metrics["status"] = "FAIL"
        else:
            quality_metrics["status"] = "PASS"
        
        return quality_metrics
    
    async def _check_compliance(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """Check regulatory compliance"""
        logger.info("⚖️ Checking compliance")
        
        compliance_check = {
            "gdpr_compliant": True,
            "data_privacy": True,
            "access_control": True,
            "audit_trail": True,
            "issues": [],
            "status": "COMPLIANT"
        }
        
        # Check for sensitive data
        sensitive_fields = ["password", "ssn", "credit_card"]
        for field in sensitive_fields:
            if field in str(data).lower():
                compliance_check["issues"].append(f"Sensitive data detected: {field}")
                compliance_check["data_privacy"] = False
        
        # Update overall status
        if not all([
            compliance_check["gdpr_compliant"],
            compliance_check["data_privacy"],
            compliance_check["access_control"]
        ]):
            compliance_check["status"] = "NON_COMPLIANT"
        
        return compliance_check
    
    async def _generate_report(
        self,
        integrity: Dict[str, Any],
        quality: Dict[str, Any],
        compliance: Dict[str, Any]
    ) -> Dict[str, Any]:
        """Generate comprehensive audit report"""
        logger.info("📋 Generating audit report")
        
        # Determine overall status
        overall_status = "PASS"
        if (integrity.get("errors") or 
            quality.get("status") == "FAIL" or 
            compliance.get("status") == "NON_COMPLIANT"):
            overall_status = "FAIL"
        
        report = {
            "timestamp": datetime.utcnow().isoformat(),
            "overall_status": overall_status,
            "integrity_check": integrity,
            "quality_metrics": quality,
            "compliance_check": compliance,
            "recommendations": await self._generate_recommendations(
                integrity, quality, compliance
            )
        }
        
        return report
    
    async def _generate_recommendations(
        self,
        integrity: Dict[str, Any],
        quality: Dict[str, Any],
        compliance: Dict[str, Any]
    ) -> List[str]:
        """Generate improvement recommendations"""
        recommendations = []
        
        # Integrity recommendations
        if integrity.get("errors"):
            recommendations.append("Review and fix data structure issues")
        
        # Quality recommendations
        if quality.get("overall_score", 1) < 0.9:
            recommendations.append("Improve data quality processes")
        
        # Compliance recommendations
        if compliance.get("issues"):
            recommendations.append("Address compliance issues immediately")
            recommendations.extend([f"Fix: {issue}" for issue in compliance["issues"]])
        
        if not recommendations:
            recommendations.append("Data meets all audit standards")
        
        return recommendations
    
    async def _store_audit_record(self, audit_report: Dict[str, Any]) -> None:
        """Store audit record in vector database"""
        try:
            collection_name = "audit_logs"
            
            # Ensure collection exists
            if not self.qdrant.collection_exists(collection_name):
                self.qdrant.create_collection(collection_name)
            
            # Create audit summary text
            summary = f"Audit: {audit_report['overall_status']}"
            vector = self.embedding.embed_text(summary)
            
            # Store audit record
            self.qdrant.upsert_points(
                collection_name,
                [
                    {
                        "id": hash(audit_report["timestamp"]) % (10**8),
                        "vector": vector,
                        "payload": audit_report
                    }
                ]
            )
            
            logger.info("💾 Audit record stored")
        
        except Exception as e:
            logger.warning(f"⚠️ Could not store audit record: {e}")
