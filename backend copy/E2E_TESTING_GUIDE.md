# 🧪 END-TO-END INTEGRATION TEST GUIDE

**Date:** January 25, 2026
**Objective:** Run entire system locally and verify all features work together
**Components:** Frontend (React) + Backend (FastAPI) + Qdrant

---

## 🎯 Test Scope

### What Gets Tested
✅ **Frontend** - React app loads on localhost:5173
✅ **Backend** - FastAPI server runs on localhost:8000
✅ **Chat** - Message sent from frontend, response received
✅ **PHQ-9** - Assessment submitted, scores calculated
✅ **Drift** - Pattern detection working
✅ **Qdrant** - Data stored and retrieved
✅ **API Communication** - Frontend-Backend connection
✅ **Real-time Updates** - WebSocket/API integration

---

## ⚙️ Prerequisites

### Required Software
```
✅ Python 3.9+
✅ Node.js 18+
✅ npm or yarn
✅ Qdrant (running)
✅ All Python dependencies installed
✅ All Node dependencies installed
```

### Check Installation
```powershell
# Python
python --version      # Should show 3.9+

# Node
node --version        # Should show 18+
npm --version         # Should show 9+

# Qdrant
curl http://localhost:6333  # Should return JSON
```

---

## 🚀 START HERE - 4 Terminal Setup

### Terminal 1: Start Qdrant (if not running)
```powershell
# Option A: Using Docker
docker run -p 6333:6333 qdrant/qdrant

# Option B: Using local Qdrant server
# If already running, skip this
qdrant-server
```

### Terminal 2: Start Backend
```powershell
cd "a:\Hachathon\New folder\mindset-x--main\mindset-x--main\backend copy"

# Activate virtual environment (if using venv)
.\venv\Scripts\Activate.ps1

# Start FastAPI server
python main.py

# Expected output:
# Uvicorn running on http://0.0.0.0:8000
# Application startup complete
```

### Terminal 3: Start Frontend
```powershell
cd "a:\Hachathon\New folder\mindset-x--main\mindset-x--main\mindset-safebio-vault-main"

# Install dependencies (if first time)
npm install

# Start development server
npm run dev

# Expected output:
# Local: http://localhost:5173/
# Press 'q' to quit
```

### Terminal 4: Monitor/Test
```powershell
# Keep this for running tests or checking status
# You can run Postman, curl commands, or validation scripts here
```

---

## ✅ Verification Checklist

### System Health (5 min)

- [ ] **Qdrant Running**
  ```powershell
  curl http://localhost:6333/health
  # Should return: {"ok": true}
  ```

- [ ] **Backend Running**
  ```powershell
  curl http://localhost:8000
  # Should return: FastAPI welcome message
  ```

- [ ] **Frontend Running**
  ```powershell
  curl http://localhost:5173
  # Should return: HTML content
  ```

- [ ] **Collections Initialized**
  ```powershell
  curl http://localhost:6333/collections
  # Should show: chat_memory, phq9_vectors
  ```

---

## 🧪 TEST SEQUENCE (30 minutes)

### Phase 1: Frontend Connection (5 min)

**Test 1.1: Frontend Loads**
```
1. Open browser: http://localhost:5173
2. Check: App loads without errors
3. Expected: Home screen visible
4. Console: Check for errors (F12)
```

**Verification:**
- ✅ Page loads
- ✅ No console errors
- ✅ UI responsive
- ✅ Navigation works

---

### Phase 2: Chat End-to-End (10 min)

**Test 2.1: Send Chat Message**
```
1. Click: Chat tab
2. Type: "I'm feeling stressed about exams"
3. Submit: Press Enter or Send button
4. Observe: AI response appears
```

**What happens behind scenes:**
```
Frontend → Backend (/chat endpoint)
↓
Message embedded (384 dims)
↓
Stored in chat_memory (Qdrant)
↓
Response generated
↓
Sentiment calculated: -0.3 (stressed)
↓
Response sent to Frontend
↓
Frontend displays reply
```

**Verification:**
- ✅ Message sent successfully
- ✅ Response received within 2 seconds
- ✅ No 500 errors
- ✅ Message appears in chat history
- ✅ Sentiment displayed (if shown)

**Check Backend Logs:**
```
Should see:
✓ POST /chat request received
✓ Message embedding created
✓ Vector stored in Qdrant
✓ Sentiment analysis: -0.3
✓ Response returned
```

**Check Qdrant:**
```powershell
curl http://localhost:6333/collections/chat_memory
# Should show: points_count > 0
```

---

### Phase 3: PHQ-9 Assessment (8 min)

**Test 3.1: Submit PHQ-9**
```
1. Click: PHQ-9 Assessment tab
2. Fill: All 9 questions with scores
   - Q1 (Little interest): 1
   - Q2 (Feeling down): 1
   - Q3 (Sleep problems): 2
   - Q4 (Tired/fatigue): 1
   - Q5 (Appetite change): 0
   - Q6 (Self-worthless): 1
   - Q7 (Concentration): 1
   - Q8 (Restless/slow): 0
   - Q9 (Harm thoughts): 0
3. Submit: Click "Submit Assessment"
4. Observe: Result displayed
```

**Expected Result:**
```
Total Score: 7
Severity: Mild
Status: No immediate intervention needed
Recommendation: Continue monitoring
```

**What happens behind scenes:**
```
Frontend → Backend (/phq9 endpoint)
↓
Scores validated (0-3 each)
↓
Total calculated: 0-27
↓
Severity classified: minimal/mild/moderate/severe
↓
Text embedded and stored in phq9_vectors
↓
Drift analysis triggered
↓
Response with recommendations
↓
Frontend displays results
```

**Verification:**
- ✅ All questions submittable
- ✅ Total score calculated
- ✅ Severity correctly displayed
- ✅ Results persist (reload page - data should remain)
- ✅ No validation errors

**Check Backend Logs:**
```
Should see:
✓ POST /phq9 request received
✓ PHQ-9 scores validated
✓ Total score: 7
✓ Severity: mild
✓ Vector stored in phq9_vectors
✓ Response returned
```

**Check Qdrant:**
```powershell
curl http://localhost:6333/collections/phq9_vectors
# Should show: points_count > 0
```

---

### Phase 4: Drift Detection (7 min)

**Test 4.1: Trigger Drift Analysis**
```
1. First: Submit multiple chat messages
   - Message 1 (positive): "I'm feeling great today!"
   - Message 2 (neutral): "How are you?"
   - Message 3 (negative): "Everything feels overwhelming"

2. Then: Submit PHQ-9 assessment

3. Then: Check Drift endpoint
   POST /drift with student_id
```

**Expected Response:**
```json
{
  "overall_drift_score": 0.45,
  "overall_status": "drifting",
  "alert_level": "yellow",
  "recommendations": [
    "Consider reaching out to support",
    "Practice stress management",
    "Monitor mood changes"
  ]
}
```

**Drift Interpretation:**
```
Drift Score:
0.0 - 0.2 = Stable (green)
0.2 - 0.6 = Drifting (yellow) ← Current
0.6 - 1.0 = Critical drift (red)
```

**What happens behind scenes:**
```
Frontend → Backend (/drift endpoint)
↓
Retrieves chat embeddings from Qdrant
↓
Retrieves PHQ-9 embeddings from Qdrant
↓
Analyzes sentiment trends
↓
Compares assessment scores
↓
Calculates drift score
↓
Generates recommendations
↓
Returns alert level & status
```

**Verification:**
- ✅ Drift endpoint responds
- ✅ Drift score 0-1 range
- ✅ Alert level valid (green/yellow/red)
- ✅ Recommendations provided
- ✅ Status matches score

**Check Backend Logs:**
```
Should see:
✓ POST /drift request received
✓ Retrieving chat vectors
✓ Retrieving PHQ-9 vectors
✓ Analyzing patterns
✓ Drift analysis complete: Score 0.45
✓ Response returned
```

---

## 📊 Real-Time Verification Commands

### Monitor Backend Logs
```powershell
# In Terminal 2, watch output for:
# ✓ Chat analysis complete
# ✓ PHQ-9 assessment stored
# ✓ Drift analysis complete
```

### Check Qdrant Collections
```powershell
# Terminal 4 - Check collection sizes
curl http://localhost:6333/collections/chat_memory
curl http://localhost:6333/collections/phq9_vectors

# Watch points_count increase:
# Before: 0
# After chat test: 1-3
# After PHQ-9 test: 1-3
```

### Check API Responses
```powershell
# Terminal 4 - Test individual endpoints

# Chat test
curl -X POST http://localhost:8000/chat `
  -H "Content-Type: application/json" `
  -d '{
    "message": "I need help",
    "session_id": "test-123"
  }'

# PHQ-9 test
curl -X POST http://localhost:8000/phq9 `
  -H "Content-Type: application/json" `
  -d '{
    "scores": [1,1,2,1,0,1,1,0,0],
    "student_id": "STU123"
  }'

# Drift test
curl -X POST http://localhost:8000/drift `
  -H "Content-Type: application/json" `
  -d '{
    "student_id": "STU123",
    "include_chat": true,
    "include_phq9": true
  }'
```

---

## 🔍 Expected Data Flow

### Chat Message Flow
```
User types in Frontend
  ↓
[Click Send]
  ↓
Frontend sends: POST /chat
  ├─ message: "I'm stressed"
  ├─ session_id: "uuid-123"
  └─ useSearch: false
  ↓
Backend receives request
  ├─ Embeds text (384 dimensions)
  ├─ Stores in chat_memory (Qdrant)
  ├─ Analyzes sentiment: -0.3
  ├─ Generates response
  └─ Stores response embedding
  ↓
Backend returns response
  ├─ reply: "I understand..."
  ├─ sentiment: -0.3
  └─ message_id: "msg-456"
  ↓
Frontend displays:
  ├─ AI reply in chat window
  ├─ Sentiment indicator (if visible)
  └─ Message ID (for tracking)
  ↓
✅ MESSAGE COMPLETE
```

### PHQ-9 Flow
```
User fills 9 questions
  ↓
[Submit Assessment]
  ↓
Frontend sends: POST /phq9
  ├─ scores: [1,1,2,1,0,1,1,0,0]
  ├─ student_id: "STU123"
  └─ timestamp: "2026-01-25T..."
  ↓
Backend validates:
  ├─ Checks 9 items
  ├─ Checks 0-3 range
  └─ Calculates total: 7
  ↓
Backend analyzes:
  ├─ Embeds text
  ├─ Stores in phq9_vectors
  ├─ Classifies severity: "mild"
  └─ Generates recommendations
  ↓
Backend returns response
  ├─ totalScore: 7
  ├─ severity: "mild"
  ├─ driftState: "stable"
  └─ vector_id: "phq9-123"
  ↓
Frontend displays:
  ├─ Score: 7/27
  ├─ Severity badge: "Mild"
  ├─ Status color: Green
  └─ Recommendations
  ↓
✅ ASSESSMENT COMPLETE
```

### Drift Flow
```
Data accumulated:
  ├─ Chat messages (3+ vectors)
  └─ PHQ-9 assessments (1+ vectors)
  ↓
Frontend/Admin requests: POST /drift
  ├─ student_id: "STU123"
  ├─ include_chat: true
  └─ include_phq9: true
  ↓
Backend analyzes patterns:
  ├─ Retrieves chat embeddings
  ├─ Retrieves assessment embeddings
  ├─ Calculates sentiment trend
  ├─ Calculates score trend
  ├─ Combines analysis
  └─ Determines drift level
  ↓
Backend returns analysis
  ├─ overall_drift_score: 0.45
  ├─ overall_status: "drifting"
  ├─ alert_level: "yellow"
  ├─ recommendations: [...]
  └─ timestamp: "..."
  ↓
Frontend displays:
  ├─ Alert badge: Yellow
  ├─ Drift score chart
  ├─ Recommendations list
  └─ Action buttons
  ↓
✅ DRIFT ANALYSIS COMPLETE
```

---

## ⚠️ Troubleshooting

### Issue: Frontend Won't Connect to Backend

**Symptom:** Errors about API calls failing

**Causes:**
1. Backend not running
2. CORS misconfigured
3. Wrong API URL

**Fixes:**
```powershell
# Check backend running
curl http://localhost:8000

# Check main.py CORS settings
Get-Content main.py | Select-String "CORS"

# Check API URL in frontend (App.tsx or services)
# Should be: http://localhost:8000
```

---

### Issue: Chat Works But No Response

**Symptom:** Message sent but no AI reply

**Causes:**
1. Embedding service not working
2. Qdrant not accessible
3. Backend error

**Fixes:**
```powershell
# Check Qdrant running
curl http://localhost:6333/collections

# Check embedding service
python -c "from embedding_service import embed_text; print('OK')"

# Check backend logs for errors
# Look for error messages in Terminal 2
```

---

### Issue: PHQ-9 Validation Error

**Symptom:** "422 Unprocessable Entity"

**Causes:**
1. Wrong number of scores
2. Scores outside 0-3 range
3. Timestamp format wrong

**Fixes:**
```
✅ Must have exactly 9 scores
✅ Each score must be 0, 1, 2, or 3
✅ Valid timestamp format: "2026-01-25T14:30:00Z"
```

---

### Issue: Qdrant Collections Empty

**Symptom:** No data in collections after tests

**Causes:**
1. Qdrant not running
2. Collections not initialized
3. Requests failed silently

**Fixes:**
```powershell
# Check Qdrant
curl http://localhost:6333/collections

# Initialize collections (if needed)
python -c "from vector_store import initialize_collections; initialize_collections()"

# Check backend logs for errors
```

---

### Issue: Slow Response Times

**Symptom:** Chat/PHQ-9 takes > 5 seconds

**Causes:**
1. System overloaded
2. Embedding service slow
3. Qdrant performance

**Fixes:**
```powershell
# Check system resources
Get-Process | Sort-Object -Property WorkingSet | Select-Object -Last 10

# Check disk space
Get-Volume

# Restart services
# Stop backend (Ctrl+C in Terminal 2)
# Stop frontend (Ctrl+C in Terminal 3)
# Restart both
```

---

## 📋 Test Report Template

Save as `E2E_TEST_REPORT.md`:

```markdown
# End-to-End Test Report
Date: 2026-01-25
Time: 14:00 - 14:30
Tester: Your Name

## System Status
- [ ] Qdrant: ✅ Running
- [ ] Backend: ✅ Running
- [ ] Frontend: ✅ Running

## Test Results

### Phase 1: Frontend Connection
- [ ] Page loads: ✅ YES
- [ ] No console errors: ✅ YES
- [ ] UI responsive: ✅ YES

### Phase 2: Chat Test
- [ ] Message sent: ✅ YES
- [ ] Response received: ✅ YES
- [ ] Response time: 0.5 sec ✅
- [ ] Stored in Qdrant: ✅ YES
- [ ] Sentiment calculated: -0.2 ✅

### Phase 3: PHQ-9 Test
- [ ] Form submits: ✅ YES
- [ ] Score calculated: 7 ✅
- [ ] Severity classified: mild ✅
- [ ] Stored in Qdrant: ✅ YES
- [ ] Recommendations shown: ✅ YES

### Phase 4: Drift Test
- [ ] Drift endpoint responds: ✅ YES
- [ ] Drift score: 0.45 ✅
- [ ] Alert level: yellow ✅
- [ ] Recommendations: ✅ YES

## Overall Result: ✅ PASS

All systems operational. Ready for production deployment.
```

---

## ✅ Success Criteria

You'll know everything works when:

✅ **Frontend**
- Loads without console errors
- UI responsive and interactive
- Navigation works

✅ **Backend**
- Responds to all requests
- No 500 errors
- Returns valid JSON

✅ **Chat**
- Message sent and received
- Response time < 2 sec
- Stored in Qdrant

✅ **PHQ-9**
- Scores validated
- Total calculated correctly
- Severity classified
- Stored in Qdrant

✅ **Drift**
- Analyzes patterns
- Returns valid drift score
- Generates recommendations
- Status alerts functional

✅ **Integration**
- Frontend ↔ Backend communication works
- All APIs respond
- Data persists
- No connection errors

---

## 🎯 Quick Checklist

```
Before Starting:
- [ ] Qdrant running
- [ ] All dependencies installed
- [ ] Ports 5173, 8000, 6333 available

Terminal Setup:
- [ ] T1: Qdrant
- [ ] T2: Backend (python main.py)
- [ ] T3: Frontend (npm run dev)
- [ ] T4: Testing/monitoring

Testing:
- [ ] Frontend loads
- [ ] Chat works (message → response)
- [ ] PHQ-9 works (scores → severity)
- [ ] Drift works (analysis complete)
- [ ] Qdrant has data

Verification:
- [ ] 16 tests total
- [ ] All responses valid
- [ ] No 500 errors
- [ ] Data persists in Qdrant
- [ ] Response times < 2 sec

Success:
- [ ] All tests passed ✅
- [ ] Ready to deploy
- [ ] Document results
```

---

## 📊 Expected Performance

| Operation | Expected Time | Status |
|-----------|----------------|--------|
| Frontend load | < 3 sec | ✅ |
| Chat message | < 500 ms | ✅ |
| PHQ-9 submit | < 500 ms | ✅ |
| Drift analysis | < 2 sec | ✅ |
| Qdrant query | < 100 ms | ✅ |

---

## 🚀 Go Live Checklist

After successful E2E test:

- [ ] All features working
- [ ] No errors in logs
- [ ] Performance acceptable
- [ ] Data persisting
- [ ] Ready for deployment

**Next Steps:**
1. Deploy to staging
2. Run load tests
3. Get user feedback
4. Deploy to production

---

**Ready to run end-to-end test? Open Terminal 1 and start Qdrant! 🚀**
