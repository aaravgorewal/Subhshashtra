# Postman Testing - Quick Reference Card

## 🚀 START HERE

### Step 1: Ensure Backend is Running
```powershell
cd "a:\Hachathon\New folder\mindset-x--main\mindset-x--main\backend copy"
python main.py
# Should show: Uvicorn running on http://0.0.0.0:8000
```

### Step 2: Import Postman Collection
1. Open Postman
2. **File** → **Import**
3. Select: `POSTMAN_COLLECTION.json`
4. Click **Import**

### Step 3: Run All Tests
**Option A: Run Complete Collection**
```
Postman → Collections → MindSet X Backend
Click: "Run" (play icon)
Select: All requests
Click: "Run MindSet X"
```

**Option B: Run Individual Tests**
- Click each request individually
- Click **Send**
- Check response

---

## 📋 Test Checklist

### Section 1: Chat Tests (5 min)
- [ ] 1.1 Basic Message → Check sentiment returned
- [ ] 1.2 With History → Check reply populated
- [ ] 1.3 Negative Text → Check sentiment < 0
- [ ] Verify: chat_memory collection has 3+ entries

### Section 2: PHQ-9 Tests (5 min)
- [ ] 2.1 Mild (score=7) → Should return "mild"
- [ ] 2.2 Moderate (score=15) → Should return "moderate"
- [ ] 2.3 Severe (score=26) → Should return "severe"
- [ ] Verify: phq9_vectors collection has 3+ entries

### Section 3: Drift Tests (5 min)
- [ ] 3.1 Overall → Check alert_level in [green,yellow,red]
- [ ] 3.2 Chat Only → Check chat drift logic
- [ ] 3.3 PHQ-9 Only → Check assessment drift logic
- [ ] Verify: Drift scores 0-1 range

### Section 4: Memory Tests (5 min)
- [ ] 4.1 Hybrid Search → Check results array populated
- [ ] 4.2 Chat Search → Check only chat results
- [ ] 4.3 Assessment Search → Check only assessment results
- [ ] 4.4 High Threshold → Check results match threshold

### Section 5: Qdrant Verification (5 min)
- [ ] 5.1 Chat Collection → Check points_count > 0
- [ ] 5.2 PHQ-9 Collection → Check points_count > 0
- [ ] 5.3 All Collections → Check 3+ collections listed

---

## 🎯 Expected Responses

### Chat Endpoint
```json
{
  "reply": "I understand you said: ...",
  "sentiment": 0.15,
  "message_id": "abc123"
}
```
✅ Status: 200
✅ Sentiment: -1 to 1

### PHQ-9 Endpoint
```json
{
  "totalScore": 7,
  "severity": "mild",
  "vector_id": "phq9_123"
}
```
✅ Status: 200
✅ Severity: mild|moderate|severe
✅ Score: 0-27

### Drift Endpoint
```json
{
  "overall_drift_score": 0.45,
  "overall_status": "drifting",
  "alert_level": "yellow",
  "recommendations": ["..."]
}
```
✅ Status: 200
✅ Alert Level: green|yellow|red
✅ Score: 0-1

### Memory Query
```json
{
  "status": "success",
  "total_found": 3,
  "results": [
    {
      "similarity_score": 0.87,
      "content": "...",
      "vector_id": "vec_123"
    }
  ]
}
```
✅ Status: 200
✅ Results: Array of matches
✅ Similarity: 0-1

---

## 🔍 Verify Qdrant Inserts

### Method 1: Direct Qdrant Check
```bash
# In PowerShell or curl
curl http://localhost:6333/collections/chat_memory
curl http://localhost:6333/collections/phq9_vectors
```

**Expected:**
```json
{
  "result": {
    "points_count": 3,
    "vectors_count": 3,
    "status": "green"
  }
}
```

### Method 2: Postman Collection Verification
Run: **Section 5 → List All Collections**

Should show:
- ✅ chat_memory (points_count > 0)
- ✅ phq9_vectors (points_count > 0)
- ✅ student_wellness

### Method 3: Backend Console
Check logs in terminal running `python main.py`:
```
✓ Chat analysis complete: Sentiment -0.2
✓ PHQ-9 assessment stored: Score 7
✓ Drift analysis complete: Score 0.45
```

---

## 🐛 Quick Fixes

| Error | Fix |
|-------|-----|
| **Connection refused** | Backend not running. Run: `python main.py` |
| **422 Validation** | PHQ-9 needs exactly 9 scores (0-3 each) |
| **500 Error** | Check embedding_service running |
| **No Qdrant results** | Collections may be empty. Run chat tests first |
| **Drift score = 0** | Need multiple data points. Insert more messages |

---

## ⏱️ Timing

Recommended test sequence:
1. Chat tests: 5 min
2. PHQ-9 tests: 5 min
3. **Wait 10 seconds** (let embeddings settle)
4. Drift tests: 5 min
5. Memory tests: 5 min
6. Qdrant verification: 5 min

**Total: ~25 minutes**

---

## 📊 Success Indicators

✅ All 16 tests pass
✅ No 500 errors
✅ Qdrant points_count increases
✅ Chat/PHQ-9 responses match schema
✅ Drift scores in valid ranges
✅ Memory query returns results

---

## 🎓 Understanding Test Results

### Chat Test
- **What it tests:** Message embedding & storage
- **What to check:** sentiment field, message_id
- **Qdrant verification:** 1 vector added to chat_memory

### PHQ-9 Test
- **What it tests:** Score calculation & severity
- **What to check:** totalScore (0-27), severity
- **Qdrant verification:** 1 vector added to phq9_vectors

### Drift Test
- **What it tests:** Pattern detection & recommendations
- **What to check:** alert_level (green/yellow/red)
- **Qdrant verification:** Uses existing vectors from collections

### Memory Test
- **What it tests:** Semantic search accuracy
- **What to check:** similarity_score (0-1), results
- **Qdrant verification:** Searches both collections

### Qdrant Verification
- **What it tests:** Data persistence
- **What to check:** points_count > 0, status="green"
- **Qdrant verification:** Direct collection query

---

## 💡 Pro Tips

1. **Save Test Results**
   - After running collection
   - Click "Save Results"
   - Useful for comparison later

2. **Check Individual Fields**
   - Right-click request
   - Select "View in new tab"
   - Inspect response JSON structure

3. **Use Environment Variables**
   - Auto-populated UUIDs
   - Captured message IDs
   - Reused in subsequent requests

4. **Monitor Backend Logs**
   - Keep terminal window visible
   - Watch for error messages
   - Note embedding dimensions

5. **Compare Before/After**
   - Note Qdrant point counts before tests
   - Run verification after tests
   - Confirm counts increased

---

## 📝 Test Report Template

```
TEST EXECUTION REPORT
Date: _____________
Time: _____________

RESULTS:
Chat Tests:        ✅ 3/3 passed
PHQ-9 Tests:       ✅ 3/3 passed
Drift Tests:       ✅ 3/3 passed
Memory Tests:      ✅ 4/4 passed
Qdrant Verify:     ✅ 3/3 passed

QDRANT STATUS:
chat_memory points: ___________
phq9_vectors points: __________
Total collections: 3+ ✅

PERFORMANCE:
Avg response time: ___________ ms
Slowest request: ___________ ms
Collections status: ✅ green

NOTES:
_________________________________
_________________________________

Overall: ✅ PASS / ❌ FAIL
```

---

## 🔗 File Locations

| File | Purpose |
|------|---------|
| POSTMAN_COLLECTION.json | Import this in Postman |
| POSTMAN_TESTING_GUIDE.md | Detailed testing guide |
| POSTMAN_QUICK_REF.md | This file (quick reference) |
| main.py | Backend API |
| vector_store.py | Qdrant integration |
| embedding_service.py | Text embeddings |

---

## 🎯 Next Steps After Testing

✅ **All Tests Pass?**

1. Review Qdrant collection sizes
2. Check backend logs for any warnings
3. Verify response times < 2 seconds
4. Create test report
5. Proceed to frontend integration

❌ **Tests Failed?**

1. Check error message type
2. Verify backend is running
3. Check Qdrant is running
4. Review troubleshooting guide
5. Check backend logs for details

---

**Collection ready for testing! Load POSTMAN_COLLECTION.json in Postman and start with Section 1. 🚀**
