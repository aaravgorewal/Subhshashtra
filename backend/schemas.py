"""
Data schemas for MAS backend
Defines request/response structures
"""

from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field
from datetime import datetime
from enum import Enum


class AgentType(str, Enum):
    """Supported agent types"""
    STRATEGIST = "strategist"
    ARCHIVIST = "archivist"
    AUDITOR = "auditor"
    SAFEBIO = "safebio"
    ORCHESTRATOR = "orchestrator"


class VectorConfig(BaseModel):
    """Vector configuration"""
    size: int = Field(default=384, description="Vector dimension size")
    distance: str = Field(default="Cosine", description="Distance metric")
    model: str = Field(default="all-MiniLM-L6-v2", description="Embedding model")


class CollectionInfo(BaseModel):
    """Collection information"""
    name: str
    vector_size: int
    points_count: int
    distance: str


class EmbeddingRequest(BaseModel):
    """Request to embed text"""
    text: str = Field(..., description="Text to embed")
    model: Optional[str] = Field(default="all-MiniLM-L6-v2", description="Embedding model")


class EmbeddingResponse(BaseModel):
    """Embedding response"""
    text: str
    vector: List[float]
    model: str
    dimension: int


class QueryRequest(BaseModel):
    """Request to query vectors"""
    collection: str = Field(..., description="Collection name")
    query_vector: List[float] = Field(..., description="Query vector")
    limit: int = Field(default=10, description="Number of results")
    threshold: Optional[float] = Field(default=None, description="Similarity threshold")


class QueryResult(BaseModel):
    """Single query result"""
    id: int
    score: float
    payload: Optional[Dict[str, Any]] = None


class QueryResponse(BaseModel):
    """Query response"""
    collection: str
    query_count: int
    results: List[QueryResult]
    search_time_ms: float


class UpsertRequest(BaseModel):
    """Request to insert/update vectors"""
    collection: str = Field(..., description="Collection name")
    points: List[Dict[str, Any]] = Field(..., description="Points to insert")


class UpsertResponse(BaseModel):
    """Upsert response"""
    collection: str
    points_inserted: int
    status: str


class AgentMessage(BaseModel):
    """Message from/to agent"""
    agent_type: AgentType
    action: str = Field(..., description="Action to perform")
    payload: Dict[str, Any] = Field(default_factory=dict, description="Action payload")
    timestamp: datetime = Field(default_factory=datetime.utcnow)


class MASRequest(BaseModel):
    """Request to MAS orchestrator"""
    user_id: str
    session_id: str
    query: str
    context: Optional[Dict[str, Any]] = None
    agents: Optional[List[AgentType]] = None


class MASResponse(BaseModel):
    """Response from MAS orchestrator"""
    session_id: str
    status: str
    results: Dict[str, Any]
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    processing_time_ms: float


class HealthStatus(BaseModel):
    """Health check status"""
    status: str
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    qdrant_connected: bool
    collections_available: int


class ErrorResponse(BaseModel):
    """Error response"""
    error: str
    code: str
    details: Optional[Dict[str, Any]] = None
    timestamp: datetime = Field(default_factory=datetime.utcnow)
