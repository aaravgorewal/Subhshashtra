"""
Qdrant Cloud client wrapper
Handles connection and operations with Qdrant vector database
"""

import os
import logging
from typing import List, Optional, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct, Distance, VectorParams
from datetime import datetime

logger = logging.getLogger(__name__)


class QdrantCloudClient:
    """Wrapper for Qdrant Cloud operations"""
    
    def __init__(self):
        """Initialize Qdrant Cloud client"""
        self.url = os.getenv(
            "QDRANT_URL",
            "https://eae25781-9692-48dd-a657-10bc8c0874db.us-east4-0.gcp.cloud.qdrant.io:6333"
        )
        self.api_key = os.getenv(
            "QDRANT_API_KEY",
            "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.YaMCJ4-ePHYX7jCmxuEFrRqP0jMGoBN5HY_gV9JmkY0"
        )
        self.client = None
        self._connect()
    
    def _connect(self):
        """Establish connection to Qdrant Cloud"""
        try:
            self.client = QdrantClient(
                url=os.getenv("QDRANT_URL", "https://eae25781-9692-48dd-a657-10bc8c0874db.us-east4-0.gcp.cloud.qdrant.io:6333"),
                api_key=os.getenv("QDRANT_API_KEY", "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJhY2Nlc3MiOiJtIn0.YaMCJ4-ePHYX7jCmxuEFrRqP0jMGoBN5HY_gV9JmkY0")
            )
            logger.info(f"🌥️ Connected to Qdrant Cloud: {self.url}")
        except Exception as e:
            logger.error(f"❌ Failed to connect to Qdrant Cloud: {e}")
            raise
    
    def health_check(self) -> bool:
        """Check if Qdrant Cloud is accessible"""
        try:
            self.client.get_collections()
            logger.info("✅ Qdrant Cloud health check passed")
            return True
        except Exception as e:
            logger.error(f"❌ Qdrant Cloud health check failed: {e}")
            return False
    
    def create_collection(
        self,
        collection_name: str,
        vector_size: int = 384,
        distance: str = "Cosine"
    ) -> bool:
        """Create a new collection"""
        try:
            self.client.recreate_collection(
                collection_name=collection_name,
                vectors_config=VectorParams(
                    size=vector_size,
                    distance=Distance[distance.upper()]
                )
            )
            logger.info(f"✅ Created collection: {collection_name}")
            return True
        except Exception as e:
            logger.warning(f"⚠️ Collection {collection_name} may already exist: {e}")
            return False
    
    def collection_exists(self, collection_name: str) -> bool:
        """Check if collection exists"""
        try:
            collections = self.client.get_collections()
            return any(c.name == collection_name for c in collections.collections)
        except Exception as e:
            logger.error(f"❌ Error checking collection: {e}")
            return False
    
    def get_collections(self) -> List[Dict[str, Any]]:
        """Get all collections"""
        try:
            collections = self.client.get_collections()
            result = []
            for col in collections.collections:
                info = self.client.get_collection(col.name)
                result.append({
                    "name": col.name,
                    "vector_size": info.config.params.vectors.size if hasattr(info.config.params, 'vectors') else 384,
                    "points_count": info.points_count,
                    "distance": str(info.config.params.distance) if hasattr(info.config.params, 'distance') else "Unknown"
                })
            logger.info(f"📦 Retrieved {len(result)} collections")
            return result
        except Exception as e:
            logger.error(f"❌ Error getting collections: {e}")
            return []
    
    def upsert_points(
        self,
        collection_name: str,
        points: List[Dict[str, Any]]
    ) -> bool:
        """Insert or update points in collection"""
        try:
            qdrant_points = [
                PointStruct(
                    id=p.get("id", i),
                    vector=p["vector"],
                    payload=p.get("payload", {})
                )
                for i, p in enumerate(points)
            ]
            self.client.upsert(
                collection_name=collection_name,
                points=qdrant_points
            )
            logger.info(f"✅ Upserted {len(points)} points to {collection_name}")
            return True
        except Exception as e:
            logger.error(f"❌ Error upserting points: {e}")
            return False
    
    def search(
        self,
        collection_name: str,
        query_vector: List[float],
        limit: int = 10,
        threshold: Optional[float] = None
    ) -> List[Dict[str, Any]]:
        """Search for similar vectors"""
        try:
            results = self.client.search(
                collection_name=collection_name,
                query_vector=query_vector,
                limit=limit,
                score_threshold=threshold
            )
            response = [
                {
                    "id": r.id,
                    "score": r.score,
                    "payload": r.payload
                }
                for r in results
            ]
            logger.info(f"🔍 Search found {len(response)} results in {collection_name}")
            return response
        except Exception as e:
            logger.error(f"❌ Error searching: {e}")
            return []
    
    def delete_points(
        self,
        collection_name: str,
        point_ids: List[int]
    ) -> bool:
        """Delete points from collection"""
        try:
            self.client.delete(
                collection_name=collection_name,
                points_selector=point_ids
            )
            logger.info(f"🗑️ Deleted {len(point_ids)} points from {collection_name}")
            return True
        except Exception as e:
            logger.error(f"❌ Error deleting points: {e}")
            return False
    
    def get_point(self, collection_name: str, point_id: int) -> Optional[Dict[str, Any]]:
        """Get a specific point"""
        try:
            points = self.client.retrieve(
                collection_name=collection_name,
                ids=[point_id]
            )
            if points:
                p = points[0]
                return {
                    "id": p.id,
                    "vector": p.vector,
                    "payload": p.payload
                }
            return None
        except Exception as e:
            logger.error(f"❌ Error getting point: {e}")
            return None
    
    def scroll_collection(
        self,
        collection_name: str,
        limit: int = 100
    ) -> List[Dict[str, Any]]:
        """Scroll through collection points"""
        try:
            points, _ = self.client.scroll(
                collection_name=collection_name,
                limit=limit
            )
            response = [
                {
                    "id": p.id,
                    "vector": p.vector,
                    "payload": p.payload
                }
                for p in points
            ]
            logger.info(f"📜 Scrolled {len(response)} points from {collection_name}")
            return response
        except Exception as e:
            logger.error(f"❌ Error scrolling collection: {e}")
            return []


# Global client instance
_qdrant_client = None


def get_qdrant_client() -> QdrantCloudClient:
    """Get or create Qdrant Cloud client"""
    global _qdrant_client
    if _qdrant_client is None:
        _qdrant_client = QdrantCloudClient()
    return _qdrant_client
