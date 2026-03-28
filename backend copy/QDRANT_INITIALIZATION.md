# 🚀 Qdrant Collection Initialization Guide

**Status:** ✅ Complete  
**Last Updated:** January 25, 2026  
**Collections:** 6 (chat_memory, phq9_vectors, wellness_content, bio_consent_logs, student_wellness, chat_history)

---

## 📋 Overview

The Qdrant collection initialization system automatically creates and manages all required vector storage collections when the MindSet X backend starts up.

### Collections Managed

| Collection | Purpose | Vector Size | Distance Metric |
|------------|---------|-------------|-----------------|
| **chat_memory** | Chat messages & interactions | 384-dim | COSINE |
| **phq9_vectors** | PHQ-9 assessments & scores | 384-dim | COSINE |
| **wellness_content** | Wellness resources & recommendations | 384-dim | COSINE |
| **bio_consent_logs** | HIPAA/FERPA compliance tracking | 384-dim | COSINE |
| **student_wellness** | Aggregated wellness data | 384-dim | COSINE |
| **chat_history** | Conversation history archive | 384-dim | COSINE |

---

## 🎯 How It Works

### Automatic Initialization (Default)

When FastAPI starts, the `@app.on_event("startup")` hook:

1. ✅ Calls `initialize_collections()`
2. ✅ Connects to Qdrant (local or cloud)
3. ✅ Checks existing collections
4. ✅ Creates missing collections
5. ✅ Logs status of each collection

### Startup Flow

```
FastAPI starts
    ↓
@app.on_event("startup") triggered
    ↓
init_db() function runs
    ↓
initialize_collections() called
    ↓
Get Qdrant client
    ↓
Check existing collections
    ↓
For each required collection:
    ├─ If exists → Verify & log ✓
    └─ If missing → Create & log ✓
    ↓
Print summary
    ↓
Backend ready ✅
```

---

## 📂 Files Involved

### Core Files

**`vector_store.py`** (Updated)
```python
# Collection constants
COLLECTION_CHAT_MEMORY = "chat_memory"
COLLECTION_PHQ9_VECTORS = "phq9_vectors"
COLLECTION_WELLNESS_CONTENT = "wellness_content"
COLLECTION_BIO_CONSENT_LOGS = "bio_consent_logs"

def initialize_collections() -> None:
    """Initialize all required collections at startup"""
    # Creates collections if they don't exist
```

**`qdrant_init.py`** (New)
```python
# Comprehensive initialization & verification script
# Can be used standalone or imported

def startup_sequence() -> bool:
    """Complete startup sequence with detailed logging"""
    
def initialize_qdrant_collections() -> Dict[str, bool]:
    """Initialize collections with status tracking"""
    
def verify_qdrant_health() -> bool:
    """Check Qdrant is healthy"""
    
def get_collection_stats() -> Dict:
    """Get statistics for all collections"""
```

**`main.py`** (Updated)
```python
@app.on_event("startup")
def init_db():
    """Enhanced startup with better logging"""
    initialize_collections()
```

---

## 🔧 Configuration

### Environment Variables

```bash
# Local mode (default)
QDRANT_PATH=./qdrant_data

# Cloud mode
QDRANT_HOST=cloud.qdrant.io
QDRANT_PORT=6333
QDRANT_API_KEY=your-api-key
```

### Collection Settings

Each collection is configured with:
- **Vector Size:** 384 dimensions (TextBlob + embedding_service standard)
- **Distance Metric:** COSINE (best for text embeddings)
- **Optimization:** Auto-configured by Qdrant

---

## 🚀 Usage

### Option 1: Automatic (Default)

Simply start FastAPI:

```bash
cd backend\ copy
python main.py
```

**Output:**
```
============================================================
🚀 INITIALIZING QDRANT COLLECTIONS
============================================================
✓ Collection: chat_memory
   Status: Already exists
   Points: 0

✓ Collection: phq9_vectors
   Status: Already exists
   Points: 0

✓ Collection: wellness_content
   Status: Creating...
   ✅ Successfully created

✓ Collection: bio_consent_logs
   Status: Creating...
   ✅ Successfully created

✓ Collection: student_wellness
   Status: Already exists
   Points: 5

✓ Collection: chat_history
   Status: Already exists
   Points: 12

============================================================
✅ Qdrant collections initialized successfully
✅ Database initialization completed successfully
============================================================
```

### Option 2: Manual Verification Script

Run the standalone script:

```bash
python qdrant_init.py
```

With custom settings:

```bash
# Local
python qdrant_init.py --path ./qdrant_data

# Cloud
python qdrant_init.py --host cloud.qdrant.io --port 6333
```

### Option 3: Import in Custom Scripts

```python
from qdrant_init import startup_sequence, initialize_qdrant_collections

# Run full startup
success = startup_sequence(
    qdrant_host=None,          # Local mode
    qdrant_port=6333,
    qdrant_path="./qdrant_data"
)

# Or just initialize collections
from vector_store import get_qdrant_client
client = get_qdrant_client()
initialize_qdrant_collections(client)
```

---

## ✅ Verification

### Check Status

```bash
# Option 1: Via FastAPI logs
# Watch for:
# ✓ Collection 'chat_memory' created/already exists
# ✓ Collection 'phq9_vectors' created/already exists
# ... etc
```

### Check Qdrant Directly

```bash
# Get all collections
curl http://localhost:6333/collections

# Response:
{
  "result": {
    "collections": [
      {
        "name": "chat_memory",
        "vectors_count": 10
      },
      {
        "name": "phq9_vectors",
        "vectors_count": 5
      },
      ...
    ]
  }
}
```

### Check via Python

```python
from vector_store import get_qdrant_client

client = get_qdrant_client()
collections = client.get_collections()

for collection in collections.collections:
    print(f"{collection.name}: {collection.points_count} points")
```

---

## 🔍 Collection Details

### chat_memory
```
Purpose: Store chat messages and user interactions
Contents:
├─ User messages with sentiment analysis
├─ AI responses
├─ Embeddings (384-dim vectors)
└─ Metadata (timestamp, student_id, sentiment)

Usage: Semantic search, conversation history
```

### phq9_vectors
```
Purpose: Store PHQ-9 assessment data
Contents:
├─ Assessment scores (0-27 total)
├─ Individual question responses (0-3 each)
├─ Severity classification (mild/moderate/severe)
├─ Embeddings of assessment descriptions
└─ Metadata (timestamp, student_id, severity)

Usage: Drift detection, trend analysis
```

### wellness_content
```
Purpose: Store wellness resources and recommendations
Contents:
├─ Wellness articles
├─ Meditation/mindfulness resources
├─ Coping strategies
├─ Educational materials
└─ Embeddings for semantic search

Usage: Content recommendation, search
```

### bio_consent_logs
```
Purpose: Track HIPAA/FERPA compliance
Contents:
├─ Consent records
├─ Data access logs
├─ Privacy audit trails
├─ Compliance metadata
└─ Embeddings for compliance search

Usage: Audit tracking, compliance verification
```

### student_wellness
```
Purpose: Aggregate wellness data
Contents:
├─ Overall student wellness profiles
├─ Historical data aggregations
├─ Wellness trends
└─ Summary embeddings

Usage: Analytics, aggregated reporting
```

### chat_history
```
Purpose: Archive of chat conversations
Contents:
├─ Complete conversation archives
├─ Historical chat data
├─ Backup embeddings
└─ Conversation metadata

Usage: History retrieval, backup/restore
```

---

## 🆘 Troubleshooting

### Qdrant Won't Connect

**Error:** `Cannot connect to Qdrant`

**Solution:**
```bash
# Verify Qdrant is running
curl http://localhost:6333

# Start Qdrant (if using Docker)
docker run -p 6333:6333 qdrant/qdrant

# Check port
netstat -ano | findstr :6333
```

### Collections Not Created

**Error:** `Collection 'chat_memory' not found after creation`

**Solution:**
```python
# Debug script
from vector_store import get_qdrant_client, initialize_collections

client = get_qdrant_client()
print("Attempting to initialize collections...")
try:
    initialize_collections()
    print("✓ Collections initialized")
except Exception as e:
    print(f"✗ Error: {e}")

# Check what exists
collections = client.get_collections()
for c in collections.collections:
    print(f"  - {c.name}")
```

### Permission Errors

**Error:** `Permission denied creating ./qdrant_data`

**Solution:**
```bash
# Create directory with permissions
mkdir -p ./qdrant_data
chmod 755 ./qdrant_data

# Or use environment variable
set QDRANT_PATH=C:\qdrant_data
```

### Vector Size Mismatch

**Error:** `Vector size mismatch: expected 384, got 768`

**Solution:**
```python
# Verify in embedding_service.py
from embedding_service import embed_text

text = "test"
embedding = embed_text(text)
print(f"Embedding size: {len(embedding)}")
# Should be 384
```

---

## 📊 Performance Considerations

### Default Settings
- **Vector Dimensions:** 384 (standard for TextBlob + embeddings)
- **Distance Metric:** COSINE (best for text)
- **Optimization:** Auto (Qdrant handles internally)

### Optimization Tips

For production, consider:

```python
# Add indexing for faster searches
from qdrant_client.models import PayloadIndexType

# Index certain fields for faster filtering
client.create_payload_index(
    collection_name="chat_memory",
    field_name="sentiment",
    field_schema=PayloadIndexType.FLOAT
)
```

---

## 🔐 Security

### HIPAA/FERPA Compliance

Collections support compliance tracking:

```python
# Store consent in bio_consent_logs
payload = {
    "student_id": "SHA256_HASHED",  # Anonymized
    "consent_type": "data_processing",
    "timestamp": "2026-01-25T...",
    "status": "approved"
}

from vector_store import upsert_vector
from embedding_service import embed_text

vector = embed_text(f"Consent: {payload['consent_type']}")
upsert_vector(
    collection_name="bio_consent_logs",
    vector=vector,
    payload=payload
)
```

---

## 📈 Monitoring

### Check Collection Health

```bash
# Script to monitor collections
curl http://localhost:6333/collections | python -m json.tool

# Look for:
# - "status": "green" (healthy)
# - "points_count": > 0 (has data)
# - "vectors_count": matches points_count
```

### Expected Behavior

- **Startup:** Collections created if missing, verified if exist
- **Runtime:** Data inserted into appropriate collections
- **Shutdown:** Data persisted (survives restart)
- **Scale:** Collections can handle thousands of points

---

## 🎯 Quick Reference

### Initialize Collections
```bash
python main.py
# or
python qdrant_init.py
```

### Verify All Collections
```bash
curl http://localhost:6333/collections
```

### Check Specific Collection
```bash
curl http://localhost:6333/collections/chat_memory
```

### Clear Collection (Caution!)
```python
from vector_store import get_qdrant_client

client = get_qdrant_client()
client.delete_collection(collection_name="chat_memory")
```

---

## ✨ Key Features

✅ **Automatic:** Initializes on FastAPI startup  
✅ **Safe:** Doesn't recreate existing collections  
✅ **Comprehensive:** Covers all 6 required collections  
✅ **Monitored:** Detailed logging of all operations  
✅ **Documented:** Collection purposes and configs clear  
✅ **Standalone:** Can be run independently  
✅ **Scalable:** Works with local or cloud Qdrant  
✅ **Compliant:** Supports HIPAA/FERPA tracking  

---

## 🚀 Next Steps

1. **Start Backend:** `python main.py`
2. **Verify Collections:** Check logs or curl Qdrant
3. **Use Collections:** Via `/chat`, `/phq9`, `/drift` endpoints
4. **Monitor Health:** Check collection stats regularly
5. **Archive Data:** Use `chat_history` for long-term storage

---

**Collections initialized and ready! 🎉**

For more details, see `vector_store.py` and `qdrant_init.py`.
