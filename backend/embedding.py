"""
Embedding service for text-to-vector conversion
Uses sentence transformers for generating embeddings
"""

import logging
from typing import List, Optional

logger = logging.getLogger(__name__)

# Global model - lazy loaded
_model = None

def _get_model():
    """Lazy load embedding model"""
    global _model
    if _model is None:
        try:
            from sentence_transformers import SentenceTransformer
            _model = SentenceTransformer("all-MiniLM-L6-v2")
            logger.info("✅ Loaded embedding model: all-MiniLM-L6-v2")
        except Exception as e:
            logger.error(f"❌ Failed to load embedding model: {e}")
            raise
    return _model

def embed(text: str) -> List[float]:
    """Quick embed function - convert text to vector"""
    model = _get_model()
    return model.encode(text).tolist()


class EmbeddingService:
    """Service for generating text embeddings"""
    
    def __init__(self, model_name: str = "all-MiniLM-L6-v2"):
        """Initialize embedding service"""
        self.model_name = model_name
        self.model = None
        self.dimension = 384  # Default for all-MiniLM-L6-v2
        self._load_model()
    
    def _load_model(self):
        """Load embedding model"""
        try:
            # Try to import and load sentence transformers
            from sentence_transformers import SentenceTransformer
            self.model = SentenceTransformer(self.model_name)
            self.dimension = self.model.get_sentence_embedding_dimension()
            logger.info(f"✅ Loaded embedding model: {self.model_name} (dim: {self.dimension})")
        except ImportError:
            logger.warning("⚠️ sentence-transformers not installed")
            logger.warning("  Install with: pip install sentence-transformers")
            self.model = None
            self.dimension = 384
        except Exception as e:
            logger.error(f"❌ Error loading embedding model: {e}")
            self.model = None
    
    def embed_text(self, text: str) -> List[float]:
        """Convert text to embedding vector"""
        if not text:
            logger.warning("⚠️ Empty text provided for embedding")
            return self._get_zero_vector()
        
        if self.model is None:
            logger.warning("⚠️ Model not loaded, returning zero vector")
            return self._get_zero_vector()
        
        try:
            embedding = self.model.encode(text, convert_to_numpy=True)
            # Normalize to ensure it's a list of floats
            return embedding.tolist() if hasattr(embedding, 'tolist') else embedding
        except Exception as e:
            logger.error(f"❌ Error embedding text: {e}")
            return self._get_zero_vector()
    
    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        """Convert multiple texts to embeddings"""
        if not texts:
            logger.warning("⚠️ Empty text list provided")
            return []
        
        if self.model is None:
            logger.warning("⚠️ Model not loaded")
            return [self._get_zero_vector() for _ in texts]
        
        try:
            embeddings = self.model.encode(texts, convert_to_numpy=True)
            return embeddings.tolist() if hasattr(embeddings, 'tolist') else embeddings
        except Exception as e:
            logger.error(f"❌ Error embedding texts: {e}")
            return [self._get_zero_vector() for _ in texts]
    
    def similarity(self, vec1: List[float], vec2: List[float]) -> float:
        """Calculate cosine similarity between two vectors"""
        try:
            v1 = np.array(vec1)
            v2 = np.array(vec2)
            
            # Normalize vectors
            v1_norm = v1 / np.linalg.norm(v1)
            v2_norm = v2 / np.linalg.norm(v2)
            
            # Calculate cosine similarity
            similarity = np.dot(v1_norm, v2_norm)
            return float(similarity)
        except Exception as e:
            logger.error(f"❌ Error calculating similarity: {e}")
            return 0.0
    
    def _get_zero_vector(self) -> List[float]:
        """Get zero vector of appropriate dimension"""
        return [0.0] * self.dimension
    
    def get_dimension(self) -> int:
        """Get embedding dimension"""
        return self.dimension


# Global embedding service instance
_embedding_service = None


def get_embedding_service(model_name: str = "all-MiniLM-L6-v2") -> EmbeddingService:
    """Get or create embedding service"""
    global _embedding_service
    if _embedding_service is None:
        _embedding_service = EmbeddingService(model_name)
    return _embedding_service


def embed_text(text: str) -> List[float]:
    """Convenience function to embed text"""
    service = get_embedding_service()
    return service.embed_text(text)


def embed_texts(texts: List[str]) -> List[List[float]]:
    """Convenience function to embed multiple texts"""
    service = get_embedding_service()
    return service.embed_texts(texts)
