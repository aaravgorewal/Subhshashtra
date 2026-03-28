# Postman Testing Suite - Complete Setup

**Created:** January 25, 2026
**Purpose:** Test /chat, /phq9, /drift, /memory/query endpoints & verify Qdrant inserts
**Status:** ✅ **READY FOR TESTING**

---

## 📦 What's Included

### 1. Postman Collection File
**File:** `POSTMAN_COLLECTION.json` (450+ lines)
**Content:**
- ✅ 16 pre-built test requests
- ✅ Organized in 5 sections
- ✅ Auto-validation tests (Tests tab)
- ✅ Environment variables setup
- ✅ Request examples with test data

**Sections:**
```
1. Chat Endpoint (3 tests)
   ├─ 1.1 Basic Message
   ├─ 1.2 Chat with History
   └─ 1.3 Negative Sentiment

2. PHQ-9 Endpoint (3 tests)
   ├─ 2.1 Mild Depression
   ├─ 2.2 Moderate Depression
   └─ 2.3 Severe Depression

3. Drift Detection (3 tests)
   ├─ 3.1 Overall Analysis
   ├─ 3.2 Chat-Only Drift
   └─ 3.3 PHQ-9-Only Drift

4. Memory Query (4 tests)
   ├─ 4.1 Hybrid Search
   ├─ 4.2 Chat-Only Search
   ├─ 4.3 Assessment-Only Search
   └─ 4.4 High Similarity Threshold

5. Qdrant Verification (3 tests)
   ├─ 5.1 Chat Memory Collection
   ├─ 5.2 PHQ-9 Collection
   └─ 5.3 List All Collections
```

### 2. Documentation Files

#### **POSTMAN_TESTING_GUIDE.md** (500+ lines)
Complete testing guide with:
- ✅ Prerequisites & setup
- ✅ Detailed test descriptions
- ✅ Expected responses for each test
- ✅ PHQ-9 severity reference table
- ✅ Drift status & alert level definitions
- ✅ Test execution sequence
- ✅ Troubleshooting guide
- ✅ Success criteria & performance targets
- ✅ Monitoring instructions

#### **POSTMAN_QUICK_REF.md** (200+ lines)
Quick reference card with:
- ✅ Quick start (3 steps to begin)
- ✅ Test checklist (5 sections)
- ✅ Expected responses (JSON examples)
- ✅ Quick Qdrant verification methods
- ✅ Common fixes table
- ✅ Timing estimates
- ✅ Success indicators
- ✅ Pro tips & test report template

---

## 🎯 How to Use

### Phase 1: Setup (5 minutes)

**Step 1: Start Backend**
```powershell
cd "a:\Hachathon\New folder\mindset-x--main\mindset-x--main\backend copy"
python main.py
# Expected output: "Uvicorn running on http://0.0.0.0:8000"
```

**Step 2: Verify Qdrant**
```bash
curl http://localhost:6333/collections
# Should return: list of collections
```

**Step 3: Import to Postman**
1. Open Postman
2. File → Import
3. Select: `POSTMAN_COLLECTION.json`
4. Click Import

### Phase 2: Execute Tests (20 minutes)

**Option A: Run All at Once**
```
Postman → Collections
Right-click: "MindSet X - Aura Clinical Backend"
Click: "Run"
Select all requests
Click: "Run MindSet X"
```

**Option B: Run by Section**
1. Section 1: Chat (3 tests) → 5 min
2. Section 2: PHQ-9 (3 tests) → 5 min
3. **Wait 10 seconds**
4. Section 3: Drift (3 tests) → 5 min
5. Section 4: Memory (4 tests) → 5 min
6. Section 5: Qdrant Verify (3 tests) → 5 min

**Option C: Run Individual Tests**
- Click request
- Click "Send"
- Check response

---

## ✅ What Each Test Verifies

### Chat Endpoint Tests
| Test | Verifies | Success Criteria |
|------|----------|------------------|
| 1.1 Basic | Message embedding stored | sentiment -1 to 1, message_id returned |
| 1.2 History | Multi-turn conversation | reply populated, session_id consistent |
| 1.3 Negative | Sentiment analysis | sentiment < 0 for negative text |

### PHQ-9 Endpoint Tests
| Test | Verifies | Success Criteria |
|------|----------|------------------|
| 2.1 Mild | Mild depression scoring | totalScore=7, severity="mild" |
| 2.2 Moderate | Moderate depression | totalScore=15, severity="moderate" |
| 2.3 Severe | Severe depression alert | totalScore=26, severity="severe" |

### Drift Detection Tests
| Test | Verifies | Success Criteria |
|------|----------|------------------|
| 3.1 Overall | Combined analysis | alert_level in [green, yellow, red] |
| 3.2 Chat | Chat patterns only | uses chat embeddings, ignores PHQ-9 |
| 3.3 PHQ-9 | Assessment patterns | uses PHQ-9 scores, ignores chat |

### Memory Query Tests
| Test | Verifies | Success Criteria |
|------|----------|------------------|
| 4.1 Hybrid | Both collections | results array with similarity scores |
| 4.2 Chat | Chat search only | only chat_memory collection searched |
| 4.3 Assessment | Assessment search | only phq9_vectors collection searched |
| 4.4 Threshold | Similarity filtering | all results score >= 0.7 |

### Qdrant Verification Tests
| Test | Verifies | Success Criteria |
|------|----------|------------------|
| 5.1 Chat Collection | Data insertion | points_count > 0, status="green" |
| 5.2 PHQ-9 Collection | Data insertion | points_count > 0, status="green" |
| 5.3 All Collections | Collection setup | 3+ collections listed |

---

## 📊 Expected Results

### Before Tests
```
Qdrant Collections:
- chat_memory: 0 points
- phq9_vectors: 0 points
```

### After Chat Tests (1.1-1.3)
```
Qdrant Collections:
- chat_memory: 3 points ✅
- phq9_vectors: 0 points
```

### After PHQ-9 Tests (2.1-2.3)
```
Qdrant Collections:
- chat_memory: 3 points
- phq9_vectors: 3 points ✅
```

### After Drift Tests (3.1-3.3)
```
Drift Responses:
- overall_drift_score: 0.0-1.0 ✅
- alert_level: green | yellow | red ✅
- recommendations: ["...", "..."] ✅
```

### After Memory Tests (4.1-4.4)
```
Memory Responses:
- total_found: 0-7 ✅
- results: [{similarity_score: 0.0-1.0, ...}] ✅
```

### Final Verification (5.1-5.3)
```
Qdrant Collections:
- chat_memory: 3 points ✅
- phq9_vectors: 3 points ✅
- student_wellness: 0 points ✅
```

---

## 🔍 Verification Checklist

### ✅ Pre-Test Verification
- [ ] Backend running on http://localhost:8000
- [ ] Qdrant running on http://localhost:6333
- [ ] POSTMAN_COLLECTION.json exists in folder
- [ ] Postman installed and open
- [ ] Environment variables empty/reset

### ✅ During Tests
- [ ] No 500 errors in responses
- [ ] All status codes are 200
- [ ] Response times < 2 seconds
- [ ] No validation errors (422)
- [ ] Backend logs show "✓ Analysis complete"

### ✅ Post-Test Verification
- [ ] All 16 tests passed
- [ ] Qdrant points_count increased
- [ ] Collection status = "green"
- [ ] No error messages in responses
- [ ] Test report generated

---

## 📈 Performance Expectations

| Operation | Expected Time | Target |
|-----------|----------------|--------|
| Chat endpoint | 200-500 ms | < 1 sec ✅ |
| PHQ-9 endpoint | 200-500 ms | < 1 sec ✅ |
| Drift endpoint (24h history) | 1000-2000 ms | < 2 sec ✅ |
| Memory query (hybrid) | 500-1500 ms | < 2 sec ✅ |
| Qdrant collection info | 50-100 ms | < 500 ms ✅ |

---

## 🚨 Troubleshooting Quick Guide

### Issue: "Connection refused"
```
❌ Backend not running
✅ Fix: python main.py
```

### Issue: "422 Validation Error"
```
❌ Invalid request body
✅ Fix: Check PHQ-9 has 9 scores (0-3 each)
```

### Issue: "500 Internal Server Error"
```
❌ Backend exception
✅ Fix: Check backend logs, verify embedding_service
```

### Issue: "Qdrant collections empty"
```
❌ No data inserted
✅ Fix: Run chat tests first, then check
```

### Issue: "Memory query returns empty"
```
❌ No matching results
✅ Fix: Run chat/phq9 tests first, wait 10 sec
```

---

## 🎯 Test Scenarios

### Scenario 1: Basic Flow
1. Run chat test → Message stored
2. Run PHQ-9 test → Assessment stored
3. Check Qdrant → Both collections have data

### Scenario 2: Drift Detection
1. Insert multiple chat messages (different sentiments)
2. Insert multiple PHQ-9 assessments (different scores)
3. Run drift tests → Should detect patterns

### Scenario 3: Memory Search
1. Insert test data via chat tests
2. Query memory with relevant keywords
3. Verify similar sessions returned

---

## 📋 Documentation Map

```
Testing Resources:
├── POSTMAN_COLLECTION.json
│   └── 16 pre-built requests with auto-tests
│
├── POSTMAN_TESTING_GUIDE.md
│   └── Detailed guide (500+ lines)
│       ├── Prerequisites
│       ├── Test descriptions
│       ├── Expected responses
│       ├── Troubleshooting
│       └── Success criteria
│
├── POSTMAN_QUICK_REF.md
│   └── Quick reference (200+ lines)
│       ├── Start here (3 steps)
│       ├── Checklist (5 sections)
│       ├── Quick fixes
│       └── Pro tips
│
└── POSTMAN_COLLECTION_SETUP.md
    └── This file (setup summary)
```

---

## 🔐 Security Notes

### Current Setup (Development)
- ✅ No authentication on endpoints
- ✅ CORS enabled for localhost
- ✅ Can run locally without keys

### Before Production
- ⚠️ Add API key authentication
- ⚠️ Add JWT token validation
- ⚠️ Restrict CORS origins
- ⚠️ Enable HTTPS
- ⚠️ Add rate limiting

---

## 📊 Test Report Template

```
═══════════════════════════════════════════
POSTMAN TEST EXECUTION REPORT
═══════════════════════════════════════════

Date: _______________
Time: _______________
Tester: _______________

─── RESULTS ───
Chat Tests:             ✅ 3/3 passed
PHQ-9 Tests:            ✅ 3/3 passed
Drift Tests:            ✅ 3/3 passed
Memory Tests:           ✅ 4/4 passed
Qdrant Verification:    ✅ 3/3 passed
                        ─────────────
TOTAL:                  ✅ 16/16 passed

─── QDRANT STATUS ───
chat_memory:            3 points ✅
phq9_vectors:           3 points ✅
Total collections:      3 ✅
Status:                 green ✅

─── PERFORMANCE ───
Avg response time:      ____ ms
Slowest request:        ____ ms
Fastest request:        ____ ms
All under 2s target:    ✅ YES

─── DATA INTEGRITY ───
All responses valid:    ✅ YES
No validation errors:   ✅ YES
All IDs generated:      ✅ YES
Sentiment scores valid: ✅ YES
Drift scores valid:     ✅ YES

─── CONCLUSION ───
Overall Status:         ✅ PASS
Ready for Frontend:     ✅ YES
Ready for Production:   ❌ NO (need auth)

NOTES:
_________________________________
_________________________________

Signed: _________________ Date: _____
```

---

## 🚀 Next Steps

### Immediate (Today)
1. ✅ Run all 16 tests
2. ✅ Verify Qdrant inserts
3. ✅ Generate test report
4. ✅ Confirm all passing

### Short-term (This Week)
1. Review test results
2. Optimize slow endpoints
3. Add error monitoring
4. Create frontend integration plan

### Medium-term (Next Week)
1. Connect React frontend
2. Add authentication
3. Implement rate limiting
4. Deploy to staging

---

## 📞 Support Resources

| Issue | Solution |
|-------|----------|
| Backend won't start | Check Python version, dependencies |
| Qdrant not running | Start: `qdrant-server` |
| Test failures | Review troubleshooting guide |
| Response too slow | Check system resources |
| Data not persisting | Check Qdrant logs |

---

## ✨ Collection Features

### Auto-Test Validation
Each request has built-in tests:
- ✅ Status code check (200)
- ✅ Response schema validation
- ✅ Data type verification
- ✅ Range/value validation
- ✅ Environment variable capture

### Smart Request Bodies
- ✅ Random UUIDs auto-generated
- ✅ ISO timestamps auto-inserted
- ✅ Previous response data reused
- ✅ Session IDs tracked

### Test Organization
- ✅ Logical grouping by feature
- ✅ Sequential testing order
- ✅ Dependencies handled
- ✅ Independent test groups

---

## 🎓 Learning Path

1. **Read:** POSTMAN_QUICK_REF.md (5 min)
2. **Setup:** Backend + Qdrant (5 min)
3. **Import:** POSTMAN_COLLECTION.json (2 min)
4. **Run:** All tests (20 min)
5. **Verify:** Qdrant data (5 min)
6. **Report:** Document results (5 min)

**Total time:** ~40 minutes

---

## ✅ Success Indicators

You know testing is successful when:
1. ✅ 16/16 tests pass (green checkmarks)
2. ✅ No 500 errors anywhere
3. ✅ Qdrant collection size increases
4. ✅ All responses match schemas
5. ✅ Backend logs show success
6. ✅ Performance under targets
7. ✅ Can generate test report

---

## 🎯 Files Summary

| File | Size | Purpose | Status |
|------|------|---------|--------|
| POSTMAN_COLLECTION.json | 450 lines | Test requests | ✅ Ready |
| POSTMAN_TESTING_GUIDE.md | 500 lines | Detailed guide | ✅ Ready |
| POSTMAN_QUICK_REF.md | 200 lines | Quick reference | ✅ Ready |
| POSTMAN_COLLECTION_SETUP.md | This file | Setup summary | ✅ Ready |

---

## 🏁 Ready to Test!

### Start Here:
1. **Quick Start:** Read POSTMAN_QUICK_REF.md (5 min)
2. **Detailed Info:** Read POSTMAN_TESTING_GUIDE.md as needed
3. **Run Tests:** Import and run POSTMAN_COLLECTION.json
4. **Verify:** Check Qdrant collections for inserts

### Files Location:
```
a:\Hachathon\New folder\mindset-x--main\mindset-x--main\backend copy\
├── POSTMAN_COLLECTION.json ← Import this in Postman
├── POSTMAN_TESTING_GUIDE.md ← Full documentation
├── POSTMAN_QUICK_REF.md ← Quick start
└── main.py ← Backend API
```

---

**Status: ✅ TESTING SUITE READY - IMPORT COLLECTION IN POSTMAN AND START! 🚀**

*All 16 tests pre-configured with auto-validation and environment variables*
*Qdrant verification endpoints included to confirm data insertion*
*Complete documentation for every test scenario*

