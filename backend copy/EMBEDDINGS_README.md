# Chat Embeddings & Vector Storage Integration

## Overview

The backend now embeds all chat messages using **SentenceTransformers** and stores them in Qdrant's `chat_memory` collection for semantic search and analysis capabilities.

## Architecture

### Components

1. **embedding_service.py** - Handles text embedding using SentenceTransformers
2. **vector_store.py** - Manages Qdrant collections and vector operations
3. **main.py** - FastAPI endpoints with `/chat` integration

### Models & Collections

- **Embedding Model**: `all-MiniLM-L6-v2` (384-dimensional vectors)
  - Lightweight and fast
  - Good for semantic similarity tasks
  - ~90MB model size

- **Collections**:
  - `student_wellness` - PHQ-9 scores and distress metrics
  - `chat_history` - Chat message history
  - `chat_memory` - **NEW** Embedded messages for semantic search

## Key Features

### 1. **Message Embedding**
Every message (user and model) is automatically converted to a 384-dimensional semantic vector:

```python
from embedding_service import embed_text

embedding = embed_text("I've been feeling stressed lately")
# Returns: [0.031, -0.099, 0.046, ...]  (384 values)
```

### 2. **Vector Storage**
Messages are stored in Qdrant with rich metadata:

```python
{
  "session_id": "user-session-123",
  "role": "user",           # or "model"
  "content": "Original text",
  "timestamp": "2026-01-25T10:30:00",
  "sentiment": 0.45,
  "word_count": 8
}
```

### 3. **Semantic Search**
Find similar messages across conversations:

```python
from embedding_service import embed_text
from vector_store import search_vectors

query = embed_text("depression")
results = search_vectors("chat_memory", query, limit=5)
# Returns similar messages ranked by relevance
```

### 4. **Sentiment Tracking**
Sentiment scores are calculated and stored with each message:

```python
from textblob import TextBlob

sentiment = TextBlob("I'm happy!").sentiment.polarity
# Returns: 1.0 (positive)
```

## API Endpoints

### POST /chat

Handles chat messages with automatic embedding storage.

**Request:**
```json
{
  "message": "I'm feeling anxious",
  "session_id": "user-123",
  "useSearch": false,
  "useMaps": false
}
```

**Response:**
```json
{
  "reply": "I understand you're feeling anxious...",
  "sentiment": -0.2,
  "message_id": "uuid-of-stored-message",
  "urls": null
}
```

**Flow:**
1. User message is embedded (384-dimensional vector)
2. Vector is stored in `chat_memory` collection
3. AI generates response
4. Response is embedded and stored
5. Sentiment is calculated and returned

## Environment Variables

```bash
# Qdrant Configuration
QDRANT_PATH=./qdrant_data           # Local storage (default)
QDRANT_HOST=localhost              # Remote server (cloud mode)
QDRANT_PORT=6333                   # Remote server port
QDRANT_API_KEY=your-api-key        # Cloud auth

# Frontend CORS
FRONTEND_URLS=http://localhost:3000,http://localhost:5173
```

## Performance

- **Embedding latency**: ~50-100ms per message
- **Storage overhead**: ~1.5KB per message (384 floats + metadata)
- **Search latency**: ~10-50ms for similarity queries

### Optimization Tips

1. **Batch Embeddings** - Use `embed_texts()` for multiple messages
2. **Score Threshold** - Filter low-relevance results: `search_vectors(..., score_threshold=0.7)`
3. **Pagination** - Use `limit` parameter to control result size

## Example Usage

### Store a Chat Exchange

```python
from embedding_service import embed_text, embed_message
from vector_store import upsert_vector, COLLECTION_CHAT_MEMORY
import uuid

session_id = "user-session-123"

# User message
user_data = embed_message(
    role="user",
    content="I've been struggling with work stress",
    session_id=session_id
)
upsert_vector(
    collection_name=COLLECTION_CHAT_MEMORY,
    vector=user_data["embedding"],
    payload=user_data
)

# AI response
ai_response = "Let's talk about what's causing the stress..."
ai_data = embed_message(
    role="model",
    content=ai_response,
    session_id=session_id
)
upsert_vector(
    collection_name=COLLECTION_CHAT_MEMORY,
    vector=ai_data["embedding"],
    payload=ai_data
)
```

### Search Similar Messages

```python
from embedding_service import embed_text, similarity_score
from vector_store import search_vectors, COLLECTION_CHAT_MEMORY

# Find messages similar to a query
query_embedding = embed_text("depression")
results = search_vectors(
    collection_name=COLLECTION_CHAT_MEMORY,
    query_vector=query_embedding,
    limit=10,
    score_threshold=0.5
)

for result in results:
    print(f"Score: {result['score']:.2f} - {result['payload']['content']}")
```

## Testing

Run the integration test:

```bash
cd backend\ copy
python test_embeddings.py
```

Expected output:
```
✓ Generated embedding of dimension: 384
✓ Stored: 'I'm struggling with depression' -> uuid
✓ Search for 'depression' returned 3 results
✓ All tests passed!
```

## Alternative Embedding Models

To use a different model, edit `embedding_service.py`:

```python
# Sentence-level embeddings (faster, smaller)
MODEL_NAME = "all-MiniLM-L6-v2"          # 384-dim (current)

# Paragraph-level embeddings (slower, more accurate)
MODEL_NAME = "all-mpnet-base-v2"         # 768-dim

# Paraphrase detection
MODEL_NAME = "paraphrase-MiniLM-L6-v2"   # 384-dim
```

**Note**: Changing model requires retraining/reindexing vectors.

## Troubleshooting

### Embeddings not storing
- Check Qdrant is running: `COLLECTION_CHAT_MEMORY` collection should exist
- Verify connection: Call `/docs` and check health endpoint

### Search returning wrong results
- Increase `score_threshold` parameter
- Ensure query and stored vectors use same model
- Check payload metadata is correct

### High latency
- Use `embed_texts()` for batch operations
- Reduce embedding dimension (advanced)
- Check Qdrant server performance

## Future Enhancements

- [ ] Semantic conversation clustering
- [ ] Emotion trajectory analysis
- [ ] Anomaly detection in chat patterns
- [ ] Multi-language support
- [ ] Real-time search suggestions
- [ ] Vector visualization dashboard

## References

- [SentenceTransformers Docs](https://www.sbert.net/)
- [Qdrant Documentation](https://qdrant.tech/documentation/)
- [Semantic Search Guide](https://www.sbert.net/examples/applications/semantic-search/)
