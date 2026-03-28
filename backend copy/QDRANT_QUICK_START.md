# 🚀 Qdrant Collections - Quick Start

**Status:** ✅ Ready to Use  
**Collections:** 6 (all initialized)  
**Test Status:** Verified ✓

---

## ⚡ FASTEST START (2 Steps)

### Step 1: Start Backend
```bash
cd backend\ copy
python main.py
```

**Expected Output:**
```
============================================================
🚀 INITIALIZING QDRANT COLLECTIONS
============================================================
✓ Collection: chat_memory
✓ Collection: phq9_vectors
✓ Collection: wellness_content
✓ Collection: bio_consent_logs
✓ Collection: student_wellness
✓ Collection: chat_history
✅ Qdrant collections initialized successfully
============================================================

INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Verify Collections
```bash
curl http://localhost:6333/collections
```

**Done! ✅ Collections initialized and running**

---

## 📊 What's Running

| Collection | Purpose | Status |
|------------|---------|--------|
| chat_memory | Chat messages | ✅ Active |
| phq9_vectors | Assessments | ✅ Active |
| wellness_content | Resources | ✅ Active |
| bio_consent_logs | Compliance | ✅ Active |
| student_wellness | Aggregation | ✅ Active |
| chat_history | Archives | ✅ Active |

---

## 🎯 What Each Collection Does

### chat_memory
Stores every chat message with:
- User message text
- AI response text
- Sentiment analysis
- Vector embeddings (384-dim)
- Timestamp & student_id

Used for: Conversation history, semantic search

### phq9_vectors
Stores every PHQ-9 assessment:
- 9 individual question scores (0-3 each)
- Total score (0-27)
- Severity level (mild/moderate/severe)
- Vector representation
- Timestamp

Used for: Drift detection, trend analysis

### wellness_content
Stores wellness resources:
- Articles & tips
- Meditation guides
- Coping strategies
- Recommendations
- Educational materials

Used for: Content search, personalized recommendations

### bio_consent_logs
HIPAA/FERPA compliance tracking:
- Consent records
- Data access logs
- Privacy audit trails
- Compliance metadata

Used for: Audit tracking, compliance verification

### student_wellness
Aggregated student data:
- Overall wellness profile
- Historical aggregations
- Wellness trends
- Summary statistics

Used for: Analytics, reporting

### chat_history
Archive of old conversations:
- Complete chat archives
- Backup data
- Historical reference

Used for: Data backup, long-term retrieval

---

## 🔧 HOW TO USE

### In Python Code
```python
from vector_store import (
    get_qdrant_client,
    upsert_vector,
    search_vectors,
    COLLECTION_CHAT_MEMORY,
    COLLECTION_PHQ9_VECTORS,
    COLLECTION_WELLNESS_CONTENT,
    COLLECTION_BIO_CONSENT_LOGS
)

# Get client
client = get_qdrant_client()

# Store data
vector = [0.1, 0.2, 0.3, ...]  # 384-dimensional
payload = {
    "student_id": "12345",
    "timestamp": "2026-01-25T10:30:00",
    "content": "User's chat message"
}

upsert_vector(
    collection_name=COLLECTION_CHAT_MEMORY,
    vector=vector,
    payload=payload
)

# Search similar
results = search_vectors(
    collection_name=COLLECTION_CHAT_MEMORY,
    query_vector=vector,
    limit=5
)
```

### Via REST API
```bash
# Query Qdrant directly
curl http://localhost:6333/collections/chat_memory
```

---

## ✅ VERIFICATION CHECKLIST

- [ ] Backend starts without errors
- [ ] Collections initialization shows all 6 created/verified
- [ ] `curl localhost:6333/collections` returns all 6
- [ ] Each collection shows `"status": "green"`
- [ ] No error messages in logs

---

## 🆘 QUICK FIXES

| Issue | Fix |
|-------|-----|
| Qdrant not running | `docker run -p 6333:6333 qdrant/qdrant` |
| Collections not visible | Restart backend: `python main.py` |
| Vector size error | Check embedding_service.py (should be 384) |
| Permission denied | Create ./qdrant_data directory |

---

## 📖 FULL DOCUMENTATION

For details, see:
- `QDRANT_INITIALIZATION.md` - Complete guide
- `QDRANT_INIT_COMPLETE.md` - Verification results
- `vector_store.py` - Source code

---

## 🎉 YOU'RE READY!

**All 6 collections are initialized and ready to use.**

→ Start backend: `python main.py`  
→ Collections auto-initialize on startup  
→ Use via endpoints: `/chat`, `/phq9`, `/drift`  
→ Query directly: `http://localhost:6333`

**Status: ✅ OPERATIONAL**
