# Postman Testing Guide - MindSet X Backend

**Date:** January 25, 2026
**Objective:** Test /chat, /phq9, /drift, and /memory/query endpoints + verify Qdrant inserts

---

## 📋 Quick Start

### 1. Prerequisites
- ✅ Backend running on `http://localhost:8000`
- ✅ Qdrant running on `http://localhost:6333`
- ✅ Postman installed
- ✅ Collections initialized (chat_memory, phq9_vectors)

### 2. Import Collection
1. Open Postman
2. Click **Import** (top-left)
3. Select **POSTMAN_COLLECTION.json** from this folder
4. Collection loads with all 15+ test requests

### 3. Set Environment
```
Base URL: http://localhost:8000
Qdrant URL: http://localhost:6333
```

---

## 🧪 Test Scenarios

### Section 1: Chat Endpoint Tests (3 requests)

#### Test 1.1: Basic Chat Message
**Purpose:** Test chat embedding and storage in Qdrant

**Request:**
```json
{
  "message": "I've been feeling overwhelmed with schoolwork and not sleeping well lately.",
  "session_id": "{{$randomUUID}}",
  "useSearch": false,
  "useMaps": false
}
```

**Expected Response (200 OK):**
```json
{
  "reply": "I understand you said: I've been feeling overwhelmed...",
  "sentiment": -0.2,
  "urls": null,
  "message_id": "abc123def456"
}
```

**Verification:**
- ✅ Status: 200
- ✅ `reply` field populated
- ✅ `sentiment` between -1 and 1
- ✅ `message_id` returned

**Qdrant Check:**
- Vector stored in `chat_memory` collection
- Payload includes: session_id, role, content
- Embedding dimension: 384

---

#### Test 1.2: Chat with History
**Purpose:** Test multi-turn conversation tracking

**Request:**
```json
{
  "message": "What strategies would help me manage my stress better?",
  "session_id": "{{last_session_id}}",
  "chat_history": [
    {"role": "user", "text": "I've been feeling overwhelmed..."},
    {"role": "model", "text": "I understand you're experiencing stress..."}
  ],
  "useSearch": false,
  "useMaps": false
}
```

**Expected Response (200 OK):**
```json
{
  "reply": "I understand you said: What strategies...",
  "sentiment": 0.15,
  "urls": null,
  "message_id": "xyz789uvw..."
}
```

**Verification:**
- ✅ Conversation context maintained
- ✅ Session ID consistent
- ✅ New message embedded and stored

---

#### Test 1.3: Negative Sentiment Detection
**Purpose:** Test sentiment analysis for negative messages

**Request:**
```json
{
  "message": "I feel terrible and everything seems hopeless right now. Nothing is working out.",
  "session_id": "{{$randomUUID}}",
  "useSearch": false,
  "useMaps": false
}
```

**Expected Response:**
```json
{
  "sentiment": -0.85
}
```

**Verification:**
- ✅ Negative sentiment detected (< 0)
- ✅ Strong negative signal captured
- ✅ Message stored for drift analysis

---

### Section 2: PHQ-9 Assessment Tests (3 requests)

#### Test 2.1: Mild Depression
**Purpose:** Test PHQ-9 scoring and severity classification

**Request:**
```json
{
  "scores": [1, 1, 0, 1, 2, 0, 1, 0, 1],
  "student_id": "STU{{$randomInt}}",
  "timestamp": "{{$isoTimestamp}}"
}
```

**Scoring:**
- Question totals: 1+1+0+1+2+0+1+0+1 = **7 (Mild)**

**Expected Response (200 OK):**
```json
{
  "totalScore": 7,
  "severity": "mild",
  "driftState": "stable",
  "recommendation": "Regular monitoring recommended...",
  "vector_id": "phq9_vec_123"
}
```

**Verification:**
- ✅ Score calculated correctly (0-27 range)
- ✅ Severity: "mild" (5-9 range)
- ✅ Vector ID returned
- ✅ Stored in Qdrant

**Severity Reference:**
```
0-4    = minimal
5-9    = mild
10-14  = moderate
15-19  = moderately_severe
20-27  = severe
```

---

#### Test 2.2: Moderate Depression
**Purpose:** Test mid-range severity classification

**Request:**
```json
{
  "scores": [2, 2, 1, 2, 2, 2, 2, 1, 1],
  "student_id": "STU{{$randomInt}}",
  "timestamp": "{{$isoTimestamp}}"
}
```

**Scoring:** 2+2+1+2+2+2+2+1+1 = **15 (Moderately Severe)**

**Expected Response:**
```json
{
  "totalScore": 15,
  "severity": "moderately_severe",
  "recommendation": "Seek professional help..."
}
```

**Verification:**
- ✅ Severity: "moderately_severe" (15-19 range)
- ✅ Recommendation includes professional guidance

---

#### Test 2.3: Severe Depression
**Purpose:** Test high-risk severity detection

**Request:**
```json
{
  "scores": [3, 3, 3, 3, 3, 3, 3, 2, 3],
  "student_id": "STU{{$randomInt}}",
  "timestamp": "{{$isoTimestamp}}"
}
```

**Scoring:** 3+3+3+3+3+3+3+2+3 = **26 (Severe)**

**Expected Response:**
```json
{
  "totalScore": 26,
  "severity": "severe",
  "recommendation": "Immediate professional intervention recommended...",
  "driftState": "critical_drift"
}
```

**Verification:**
- ✅ Severity: "severe" (20+ range)
- ✅ Critical alert in response
- ✅ Vector stored with high severity flag

---

### Section 3: Drift Detection Tests (3 requests)

#### Test 3.1: Overall Drift Analysis
**Purpose:** Test comprehensive drift detection across chat + PHQ-9

**Request:**
```json
{
  "student_id": "STU12345",
  "include_chat": true,
  "include_phq9": true,
  "limit_history": 10
}
```

**Expected Response (200 OK):**
```json
{
  "timestamp": "2026-01-25T14:30:00Z",
  "overall_drift_score": 0.45,
  "overall_status": "drifting",
  "alert_level": "yellow",
  "recommendations": [
    "Consider scheduling a counseling session",
    "Practice stress management techniques",
    "Maintain regular sleep schedule"
  ]
}
```

**Verification:**
- ✅ Drift score: 0.0-1.0 range
- ✅ Status: "stable" | "drifting" | "critical_drift"
- ✅ Alert level: "green" | "yellow" | "red"
- ✅ Recommendations array populated

**Status Reference:**
```
0.0 - 0.2 = stable (green)
0.2 - 0.6 = drifting (yellow)
0.6 - 1.0 = critical_drift (red)
```

---

#### Test 3.2: Chat-Only Drift
**Purpose:** Test drift detection from conversation patterns only

**Request:**
```json
{
  "student_id": "STU12345",
  "include_chat": true,
  "include_phq9": false,
  "limit_history": 10
}
```

**Expected Response:**
```json
{
  "overall_status": "drifting",
  "alert_level": "yellow"
}
```

**Verification:**
- ✅ Uses only chat message embeddings
- ✅ Compares sentiment trends
- ✅ Ignores PHQ-9 assessments

---

#### Test 3.3: PHQ-9-Only Drift
**Purpose:** Test drift detection from assessment scores only

**Request:**
```json
{
  "student_id": "STU12345",
  "include_chat": false,
  "include_phq9": true,
  "limit_history": 10
}
```

**Expected Response:**
```json
{
  "overall_status": "stable",
  "alert_level": "green"
}
```

**Verification:**
- ✅ Uses only PHQ-9 score embeddings
- ✅ Compares depression severity trends
- ✅ Ignores chat messages

---

### Section 4: Memory Query Tests (4 requests)

#### Test 4.1: Hybrid Search
**Purpose:** Test semantic search across both chat + assessments

**Request:**
```json
{
  "query": "stress and anxiety management techniques",
  "student_id": "STU12345",
  "limit": 5,
  "score_threshold": 0.3,
  "time_window_days": 90,
  "search_type": "hybrid",
  "include_metadata": true
}
```

**Expected Response (200 OK):**
```json
{
  "status": "success",
  "total_found": 3,
  "results": [
    {
      "vector_id": "vec_123",
      "similarity_score": 0.87,
      "content": "I find deep breathing helps with my anxiety...",
      "session_id": "sess_456",
      "student_id": "STU12345",
      "timestamp": "2026-01-24T10:30:00Z",
      "metadata": {
        "role": "user",
        "sentiment": -0.2
      }
    },
    {
      "vector_id": "vec_124",
      "similarity_score": 0.76,
      "content": "Try mindfulness meditation for stress relief...",
      "session_id": "sess_457",
      "student_id": "STU12345",
      "timestamp": "2026-01-23T15:45:00Z",
      "metadata": {
        "role": "model"
      }
    }
  ],
  "query_embedding_dim": 384,
  "search_params": {
    "search_type": "hybrid",
    "threshold": 0.3,
    "limit": 5,
    "time_window": 90
  },
  "timestamp": "2026-01-25T14:30:00Z"
}
```

**Verification:**
- ✅ Searches both collections
- ✅ Results ranked by similarity (0.0-1.0)
- ✅ Respects score_threshold
- ✅ Respects time_window_days
- ✅ Returns metadata

---

#### Test 4.2: Chat-Only Search
**Purpose:** Test semantic search in chat messages only

**Request:**
```json
{
  "query": "sleep problems and insomnia",
  "student_id": "STU12345",
  "limit": 5,
  "score_threshold": 0.3,
  "time_window_days": 90,
  "search_type": "chat",
  "include_metadata": true
}
```

**Expected Response:**
```json
{
  "status": "success",
  "total_found": 2,
  "results": [
    {
      "similarity_score": 0.92,
      "content": "I haven't been sleeping well at all...",
      "metadata": {"role": "user", "sentiment": -0.3}
    }
  ]
}
```

**Verification:**
- ✅ Searches only chat_memory collection
- ✅ Results relevant to sleep/insomnia
- ✅ Filters by student_id

---

#### Test 4.3: Assessment-Only Search
**Purpose:** Test semantic search in PHQ-9 assessments only

**Request:**
```json
{
  "query": "depression assessment scores mental health",
  "student_id": "STU12345",
  "limit": 5,
  "score_threshold": 0.3,
  "time_window_days": 90,
  "search_type": "assessment",
  "include_metadata": true
}
```

**Expected Response:**
```json
{
  "status": "success",
  "total_found": 1,
  "results": [
    {
      "similarity_score": 0.85,
      "content": "[PHQ-9 Assessment] Total Score: 15...",
      "metadata": {"score": 15, "severity": "moderate"}
    }
  ]
}
```

**Verification:**
- ✅ Searches only phq9_vectors collection
- ✅ Results include assessment data
- ✅ Excludes chat messages

---

#### Test 4.4: High Similarity Threshold
**Purpose:** Test strict filtering with high threshold

**Request:**
```json
{
  "query": "suicidal thoughts and self-harm warning signs",
  "limit": 10,
  "score_threshold": 0.7,
  "time_window_days": 30,
  "search_type": "hybrid",
  "include_metadata": true
}
```

**Expected Response:**
```json
{
  "status": "success",
  "total_found": 0,
  "results": []
}
```

**Verification:**
- ✅ Returns only high-confidence matches (≥0.7)
- ✅ May return empty if no exact matches
- ✅ Safe for critical keyword searches

---

### Section 5: Qdrant Verification (3 requests)

#### Test 5.1: Check Chat Memory Collection
**Purpose:** Verify chat embeddings stored in Qdrant

**Request:**
```
GET http://localhost:6333/collections/chat_memory
```

**Expected Response:**
```json
{
  "result": {
    "name": "chat_memory",
    "status": "green",
    "config": {
      "params": {
        "vectors": {
          "size": 384,
          "distance": "Cosine"
        }
      }
    },
    "vectors_count": 6,
    "indexed_vectors_count": 6,
    "points_count": 6
  }
}
```

**Verification:**
- ✅ Collection exists
- ✅ Status: "green"
- ✅ Points count increased (>0)
- ✅ Vector size: 384
- ✅ All vectors indexed

---

#### Test 5.2: Check PHQ-9 Collection
**Purpose:** Verify PHQ-9 embeddings stored in Qdrant

**Request:**
```
GET http://localhost:6333/collections/phq9_vectors
```

**Expected Response:**
```json
{
  "result": {
    "name": "phq9_vectors",
    "status": "green",
    "vectors_count": 3,
    "indexed_vectors_count": 3,
    "points_count": 3
  }
}
```

**Verification:**
- ✅ Collection exists
- ✅ PHQ-9 assessments stored
- ✅ Points count reflects submissions
- ✅ Status healthy

---

#### Test 5.3: List All Collections
**Purpose:** Verify all collections initialized

**Request:**
```
GET http://localhost:6333/collections
```

**Expected Response:**
```json
{
  "result": {
    "collections": [
      {
        "name": "chat_memory",
        "vectors_count": 6
      },
      {
        "name": "phq9_vectors",
        "vectors_count": 3
      },
      {
        "name": "student_wellness",
        "vectors_count": 0
      }
    ]
  }
}
```

**Verification:**
- ✅ chat_memory collection present
- ✅ phq9_vectors collection present
- ✅ All collections have correct names
- ✅ Vector counts visible

---

## 🔄 Test Execution Sequence

### Recommended Test Order:

1. **Setup Phase**
   - Run: Qdrant Verification (5.3) - List all collections
   - Verify: Collections initialized

2. **Chat Tests**
   - Run: Test 1.1, 1.2, 1.3 (in order)
   - Pause: 5 seconds between requests
   - Verify: Message IDs returned

3. **PHQ-9 Tests**
   - Run: Test 2.1, 2.2, 2.3 (in order)
   - Pause: 5 seconds between requests
   - Verify: Vector IDs returned

4. **Drift Tests**
   - Wait: 10 seconds (let embeddings settle)
   - Run: Test 3.1, 3.2, 3.3
   - Verify: Drift scores reasonable

5. **Memory Tests**
   - Run: Test 4.1, 4.2, 4.3, 4.4
   - Verify: Results returned
   - Note: May be empty if no data exists yet

6. **Verification Phase**
   - Run: Test 5.1, 5.2, 5.3
   - Verify: Data counts increased
   - Compare: Before/after insertion counts

---

## ✅ Expected Results Summary

| Test | Expected | Status |
|------|----------|--------|
| 1.1 Chat Basic | sentiment -1 to 1 | ✅ |
| 1.2 Chat History | reply populated | ✅ |
| 1.3 Negative | sentiment < 0 | ✅ |
| 2.1 PHQ-9 Mild | severity="mild" | ✅ |
| 2.2 PHQ-9 Moderate | severity="moderate" | ✅ |
| 2.3 PHQ-9 Severe | severity="severe" | ✅ |
| 3.1 Overall Drift | alert_level in [green,yellow,red] | ✅ |
| 3.2 Chat Drift | only chat included | ✅ |
| 3.3 PHQ-9 Drift | only PHQ-9 included | ✅ |
| 4.1 Hybrid Search | results array | ✅ |
| 4.2 Chat Search | chat messages only | ✅ |
| 4.3 Assessment Search | assessments only | ✅ |
| 4.4 High Threshold | respects 0.7 threshold | ✅ |
| 5.1 Chat Collection | points_count > 0 | ✅ |
| 5.2 PHQ-9 Collection | points_count > 0 | ✅ |
| 5.3 All Collections | 3+ collections listed | ✅ |

---

## 🐛 Troubleshooting

### Issue: 500 Error on Chat Endpoint
**Cause:** Embedding service not running
**Fix:** 
```bash
# Check embedding service
python embedding_service.py

# Or verify imports in main.py
python -c "from embedding_service import embed_text; print('OK')"
```

### Issue: Qdrant Collections Empty
**Cause:** Collections not initialized
**Fix:**
```bash
# Run initialization
python vector_store.py

# Or in Python:
from vector_store import initialize_collections
initialize_collections()
```

### Issue: Memory Query Returns No Results
**Cause:** No data in collections yet
**Fix:**
- First run Chat tests (1.1-1.3)
- Then run PHQ-9 tests (2.1-2.3)
- Wait 10 seconds
- Then run Memory tests (4.1-4.4)

### Issue: Drift Score is 0
**Cause:** Only one data point (no history)
**Fix:**
- Insert multiple chat messages
- Submit multiple PHQ-9 assessments
- Wait for enough history to compare

### Issue: 422 Validation Error
**Cause:** Invalid request body
**Fix:**
- Check PHQ-9 scores are 0-3 (9 items)
- Check memory query has min 5 chars
- Check all required fields present

---

## 📊 Monitoring During Tests

### Check Backend Logs
```bash
# Terminal running main.py should show:
✓ Chat analysis complete: Sentiment -0.2
✓ PHQ-9 assessment stored: Score 15
✓ Drift analysis complete: Score 0.45
✓ Memory query: Found 3 results
```

### Check Qdrant Logs
```bash
# Monitor Qdrant insertion:
curl http://localhost:6333/collections/chat_memory
# Should show increasing vectors_count
```

### Test Report
```
Test Run: 2026-01-25 14:30 UTC
Backend: http://localhost:8000 ✅
Qdrant: http://localhost:6333 ✅
Chat Tests: 3/3 passed ✅
PHQ-9 Tests: 3/3 passed ✅
Drift Tests: 3/3 passed ✅
Memory Tests: 4/4 passed ✅
Qdrant Verify: 3/3 passed ✅
Total: 16/16 tests passed ✅
```

---

## 🎯 Success Criteria

### ✅ All Tests Pass When:
1. Chat messages store embeddings in Qdrant
2. PHQ-9 assessments calculate scores correctly
3. Drift detection identifies pattern changes
4. Memory search finds similar sessions
5. Qdrant collection counts increase
6. No 500 errors in responses
7. All response schemas match expected

### 📈 Performance Targets:
- Chat endpoint: < 500ms
- PHQ-9 endpoint: < 500ms
- Drift endpoint: < 2000ms
- Memory query: < 2000ms
- Qdrant collection size: growing

---

## 📝 Notes for Postman

**Use Pre-request Scripts:**
- Automatically generate UUIDs
- Capture message IDs for follow-up tests
- Set environment variables

**Use Tests:**
- Auto-validate responses
- Check status codes
- Verify data types
- Extract values for next requests

**Save Test Results:**
- Run → Run Collection
- Select all requests
- Export results as JSON

---

## 🚀 Next Steps

After all tests pass:

1. **Frontend Integration**
   - Connect React app to endpoints
   - Display chat responses
   - Show PHQ-9 results
   - Visualize drift trends

2. **Production Deployment**
   - Add authentication to endpoints
   - Implement rate limiting
   - Monitor performance
   - Add logging/alerting

3. **Data Analysis**
   - Export Qdrant data
   - Analyze trends
   - Generate reports
   - Identify patterns

---

## 📞 Support

- **Backend Issues:** Check main.py logs
- **Qdrant Issues:** Check vector_store.py logs
- **Postman Issues:** Try fresh import of collection
- **Performance Issues:** Check system resources

**Collection Location:**
`backend copy/POSTMAN_COLLECTION.json`

**Import in Postman:**
Menu → File → Import → Select collection JSON

---

*Test Guide Complete - Ready to verify all endpoints! ✅*
