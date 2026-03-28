"""
Archivist Agent - Manages knowledge and memory
Stores and retrieves historical information
"""

import uuid
from datetime import datetime
from qdrant_client import models
from qdrant_client.http import models as rest
from qdrant_client import QdrantClient
from embedding import embed

class ArchivistAgent:
    """Agent that manages knowledge and memory"""
    
    def __init__(self, qdrant: QdrantClient):
        """Initialize archivist agent"""
        self.qdrant = qdrant

    def store_memory(self, collection: str, user_id: str, content: str, metadata: dict):
        """Store memory in vector database"""
        try:
            # Ensure collection exists
            collections = self.qdrant.get_collections()
            collection_names = [c.name for c in collections.collections]
            
            if collection not in collection_names:
                # Create collection if it doesn't exist
                self.qdrant.create_collection(
                    collection_name=collection,
                    vectors_config=models.VectorParams(size=384, distance=models.Distance.COSINE)
                )
            
            vector = embed(content)
            self.qdrant.upsert(
                collection_name=collection,
                points=[
                    models.PointStruct(
                        id=int(uuid.uuid4().int % (2**31)),  # Convert UUID to int for Qdrant
                        vector=vector,
                        payload={
                            "user_id": user_id,
                            "content": content,
                            "timestamp": datetime.utcnow().isoformat(),
                            **metadata
                        }
                    )
                ]
            )
        except Exception as e:
            print(f"Error storing memory: {e}")
            raise

    def retrieve_memory(self, collection: str, query: str, user_id: str, limit: int = 5):
        """Retrieve memories from vector database"""
        try:
            # Check if collection exists first
            collections = self.qdrant.get_collections()
            collection_names = [c.name for c in collections.collections]
            
            if collection not in collection_names:
                return []  # Return empty list if collection doesn't exist
            
            vector = embed(query)
            results = self.qdrant.search(
                collection_name=collection,
                query_vector=vector,
                limit=limit,
                with_payload=True,
                query_filter=rest.Filter(
                    must=[rest.FieldCondition(key="user_id", match=rest.MatchValue(value=user_id))]
                )
            )
            return results if results else []
        except Exception as e:
            print(f"Error retrieving memory: {e}")
            return []
