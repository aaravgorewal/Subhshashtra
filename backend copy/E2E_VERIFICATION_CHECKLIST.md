# ✅ END-TO-END TEST VERIFICATION CHECKLIST

**System:** MindSet X Complete Stack
**Date:** January 25, 2026
**Components:** React Frontend + FastAPI Backend + Qdrant

---

## 🚀 STARTUP SEQUENCE

### Step 1: Verify Prerequisites (5 min)

```powershell
# Check Python
python --version
# Expected: Python 3.9 or higher ✅

# Check Node
node --version
# Expected: v18 or higher ✅

# Check npm
npm --version
# Expected: 9 or higher ✅

# Check Qdrant
curl http://localhost:6333
# Expected: JSON response with Qdrant info ✅
```

**Checklist:**
- [ ] Python 3.9+
- [ ] Node.js 18+
- [ ] npm 9+
- [ ] Qdrant accessible

---

### Step 2: Terminal Setup (5 min)

**Terminal 1: Qdrant**
```powershell
# If using Docker:
docker run -p 6333:6333 qdrant/qdrant

# Or local server:
qdrant-server

# Verify: http://localhost:6333
```

**Terminal 2: Backend**
```powershell
cd "a:\Hachathon\New folder\mindset-x--main\mindset-x--main\backend copy"
.\venv\Scripts\Activate.ps1
python main.py

# Expected output:
# INFO:     Uvicorn running on http://0.0.0.0:8000
# INFO:     Application startup complete
```

**Terminal 3: Frontend**
```powershell
cd "a:\Hachathon\New folder\mindset-x--main\mindset-x--main\mindset-safebio-vault-main"
npm install  # (first time only)
npm run dev

# Expected output:
# ➜  Local:   http://localhost:5173/
# ➜  Press q to quit
```

**Terminal 4: Testing/Monitoring**
```powershell
# Use this terminal for:
# - Running test commands
# - Checking Qdrant
# - Monitoring logs
# - Running curl requests
```

**Checklist:**
- [ ] Terminal 1: Qdrant running
- [ ] Terminal 2: Backend running
- [ ] Terminal 3: Frontend running
- [ ] Terminal 4: Ready for testing

---

## 🧪 TEST PHASE 1: Frontend Connection (5 min)

### Test 1.1: Load Frontend

**Action:**
```
1. Open browser: http://localhost:5173
2. Check page loads
3. Check console (F12) for errors
```

**Expected Results:**
- ✅ Page loads within 3 seconds
- ✅ No console errors
- ✅ UI visible and responsive
- ✅ Navigation menu works
- ✅ All components render

**Verification:**
```
Browser shows:
✓ MindSet X / Aura app title
✓ Login/Home screen
✓ Navigation tabs visible
✓ No red error messages
✓ No network errors
```

**Checklist:**
- [ ] Page loads without errors
- [ ] Console clear (F12)
- [ ] Navigation responsive
- [ ] UI renders correctly
- [ ] Ready for chat test

---

## 💬 TEST PHASE 2: Chat End-to-End (10 min)

### Test 2.1: Send Single Message

**Action:**
```
1. Click: Chat tab in frontend
2. Type: "Hello, I'm feeling overwhelmed with work"
3. Click: Send button
4. Observe: AI response appears
```

**Expected Response:**
```
User: "Hello, I'm feeling overwhelmed with work"
↓
AI: "I understand you're feeling overwhelmed. Let's work through this..."
```

**Backend Processing (Watch Terminal 2):**
```
✓ POST /chat request received
✓ Message: "Hello, I'm feeling overwhelmed..."
✓ Session ID: [uuid]
✓ Embedding created (384 dimensions)
✓ Stored in chat_memory
✓ Sentiment analyzed: -0.2 (negative)
✓ Response generated
✓ Embedding stored
✓ Returning response...
```

**Qdrant Update (Test Terminal 4):**
```powershell
curl http://localhost:6333/collections/chat_memory
# Should show:
# "points_count": 1 (increased from 0)
```

**Checklist:**
- [ ] Message sent successfully
- [ ] Response received within 2 sec
- [ ] No 500 errors
- [ ] Response appears in chat window
- [ ] Backend logs show processing
- [ ] Qdrant point count increased

### Test 2.2: Multi-Turn Conversation

**Action:**
```
1. Type: "What are some ways to manage stress?"
2. Send
3. Observe: Response references context
4. Type: "Can you give me a specific technique?"
5. Send
6. Observe: Response builds on previous conversation
```

**Expected:**
- ✅ Conversation flows naturally
- ✅ Context is maintained
- ✅ Multiple messages stored
- ✅ Response times consistent

**Qdrant Verification:**
```powershell
curl http://localhost:6333/collections/chat_memory
# Should show:
# "points_count": 4 (2 user + 2 AI messages)
```

**Checklist:**
- [ ] Multi-turn conversation works
- [ ] Context maintained
- [ ] Response times < 500ms
- [ ] Qdrant storing all messages
- [ ] No errors in logs

### Test 2.3: Sentiment Analysis

**Action:**
```
1. Type: "I feel terrible and hopeless"
2. Send
3. Observe: Negative sentiment detected
```

**Expected:**
- ✅ Message sent
- ✅ High negative sentiment (-0.8 to -1.0)
- ✅ Appropriate response tone
- ✅ Stored in Qdrant

**Verification:**
```powershell
# Check backend logs:
# ✓ Sentiment analyzed: -0.9
# ✓ Stored in chat_memory
```

**Checklist:**
- [ ] Negative sentiment detected
- [ ] Response is empathetic
- [ ] Sentiment score calculated
- [ ] Data persisted

---

## 📋 TEST PHASE 3: PHQ-9 Assessment (8 min)

### Test 3.1: PHQ-9 Submission

**Action:**
```
1. Click: Assessment tab
2. Answer all 9 questions:
   Q1 (Interest):       Select: 1 (Several days)
   Q2 (Down):           Select: 1 (Several days)
   Q3 (Sleep):          Select: 2 (More than half)
   Q4 (Tired):          Select: 1 (Several days)
   Q5 (Appetite):       Select: 0 (Not at all)
   Q6 (Worthless):      Select: 1 (Several days)
   Q7 (Concentration):  Select: 1 (Several days)
   Q8 (Restless/Slow):  Select: 0 (Not at all)
   Q9 (Harm thoughts):  Select: 0 (Not at all)
3. Click: Submit Assessment
4. Observe: Results displayed
```

**Calculation (Backend):**
```
Sum: 1+1+2+1+0+1+1+0+0 = 7
Severity: Mild (5-9 range)
Status: No immediate intervention
```

**Expected Response:**
```json
{
  "totalScore": 7,
  "severity": "mild",
  "driftState": "stable",
  "recommendation": "Continue monitoring, consider wellness activities",
  "vector_id": "phq9_vec_123"
}
```

**Frontend Display:**
```
Total Score: 7/27
Severity: Mild ⚠️ (yellow badge)
Status: Stable
Recommendations:
├─ Practice stress management
├─ Maintain sleep schedule
└─ Consider social connection
```

**Backend Logs (Terminal 2):**
```
✓ POST /phq9 request received
✓ Scores: [1,1,2,1,0,1,1,0,0]
✓ Student ID: [auto-generated]
✓ Total score: 7
✓ Severity: mild
✓ Text: "PHQ-9 Score: 7 (mild)..."
✓ Embedding created
✓ Stored in phq9_vectors
✓ Returning response...
```

**Qdrant Verification:**
```powershell
curl http://localhost:6333/collections/phq9_vectors
# Should show:
# "points_count": 1 (first assessment)
```

**Checklist:**
- [ ] All 9 questions can be answered
- [ ] Total score calculated: 7
- [ ] Severity displayed: "Mild"
- [ ] Response time < 500ms
- [ ] Results show in UI
- [ ] Backend logs show processing
- [ ] Data stored in Qdrant

### Test 3.2: Different Severity Level

**Action:**
```
1. Submit another PHQ-9 with higher scores
   (All answers: 3 or 2)
2. Observe: Different severity level
3. Check: Recommendations change
```

**Expected:**
```
Total Score: 20-25
Severity: Severe 🔴 (red badge)
Status: Critical
Recommendations include professional help
```

**Checklist:**
- [ ] Different severity recognized
- [ ] Alert level changes
- [ ] Recommendations update
- [ ] Both assessments stored

---

## 📊 TEST PHASE 4: Drift Detection (7 min)

### Test 4.1: Trigger Drift Analysis

**Action:**
```
1. Accumulate data:
   - Chat: 3+ messages (varying sentiment)
   - PHQ-9: 2 assessments
2. Request drift analysis
```

**Manual Drift Check (Terminal 4):**
```powershell
$body = @{
    student_id = "default"
    include_chat = $true
    include_phq9 = $true
    limit_history = 10
} | ConvertTo-Json

curl -X POST http://localhost:8000/drift `
  -H "Content-Type: application/json" `
  -d $body
```

**Expected Response:**
```json
{
  "overall_drift_score": 0.35,
  "overall_status": "drifting",
  "alert_level": "yellow",
  "recommendations": [
    "Consider scheduling counseling session",
    "Practice mindfulness exercises",
    "Reach out to support network"
  ],
  "timestamp": "2026-01-25T14:30:00Z"
}
```

**Interpretation:**
```
Drift Score: 0.35 = Drifting
Alert Level: Yellow = Caution
Status: Monitor
Recommendations: Provided ✅
```

**Backend Logs (Terminal 2):**
```
✓ POST /drift request received
✓ Retrieving chat embeddings
✓ Retrieving PHQ-9 embeddings
✓ Analyzing sentiment trends
✓ Comparing assessment scores
✓ Calculating drift: 0.35
✓ Alert level: yellow
✓ Generating recommendations...
✓ Returning response...
```

**Checklist:**
- [ ] Drift endpoint responds
- [ ] Drift score: 0.0-1.0 range
- [ ] Alert level: green|yellow|red
- [ ] Recommendations provided
- [ ] Response time < 2 sec
- [ ] Status matches score

### Test 4.2: Analyze Different Scenarios

**Scenario A: Stable (No Change)**
```
All positive messages, low PHQ-9 scores
Expected: drift_score: 0.1, alert: green
```

**Scenario B: Drifting (Gradual Decline)**
```
Mixed messages, increasing PHQ-9 scores
Expected: drift_score: 0.5, alert: yellow
```

**Scenario C: Critical Drift (Rapid Change)**
```
Negative messages, high PHQ-9 scores, mentions of harm
Expected: drift_score: 0.8+, alert: red
```

**Checklist:**
- [ ] Green alerts for stable
- [ ] Yellow alerts for concerning
- [ ] Red alerts for critical
- [ ] Recommendations appropriate

---

## 🔄 TEST PHASE 5: Memory/Search (5 min)

### Test 5.1: Semantic Search

**Action (Terminal 4):**
```powershell
$body = @{
    query = "stress management and anxiety"
    limit = 5
    score_threshold = 0.3
    search_type = "hybrid"
} | ConvertTo-Json

curl -X POST http://localhost:8000/memory/query `
  -H "Content-Type: application/json" `
  -d $body
```

**Expected:**
```
Results: 2-4 matching messages
Similarity scores: 0.6-0.9
Includes chat messages about stress
```

**Checklist:**
- [ ] Search returns results
- [ ] Similarity scores valid (0-1)
- [ ] Results relevant to query
- [ ] Response time < 2 sec

---

## 📈 TEST PHASE 6: Data Persistence (5 min)

### Test 6.1: Reload and Verify

**Action:**
```
1. Complete all tests above
2. Refresh browser (F5)
3. Check: Data still visible
```

**Expected:**
- ✅ Chat history persists
- ✅ PHQ-9 scores remain
- ✅ Previous messages shown

### Test 6.2: Qdrant Verification

**Action (Terminal 4):**
```powershell
# Check all collections
curl http://localhost:6333/collections

# Should show:
# chat_memory: 4+ points (messages)
# phq9_vectors: 2+ points (assessments)
```

**Expected:**
```
chat_memory:
  - points_count: 4-6
  - status: "green"
  - vectors_count: 4-6

phq9_vectors:
  - points_count: 2
  - status: "green"
  - vectors_count: 2
```

**Checklist:**
- [ ] Collections have data
- [ ] Status: green (healthy)
- [ ] Points increased from start
- [ ] All collections accessible

---

## 🎯 FINAL VERIFICATION

### Performance Metrics

```
Operation          | Expected Time | Actual | Pass
─────────────────────────────────────────────────
Frontend load      | < 3 sec       | ___    | ☐
Chat message       | < 500 ms      | ___    | ☐
PHQ-9 submit       | < 500 ms      | ___    | ☐
Drift analysis     | < 2 sec       | ___    | ☐
Memory search      | < 500 ms      | ___    | ☐
Qdrant query       | < 100 ms      | ___    | ☐
```

### Error Tracking

```
Errors encountered:
├─ Console errors: __________
├─ Backend errors: __________
├─ Network errors: __________
├─ API errors: __________
└─ Total issues: __________
```

### Overall Results

```
☐ Frontend loads correctly
☐ Chat works end-to-end
☐ PHQ-9 submits correctly
☐ Drift detection functions
☐ Data persists in Qdrant
☐ No major errors
☐ Performance acceptable
☐ All features working
```

---

## ✅ SUCCESS CHECKLIST

### System Health
- [ ] All 3 services running
- [ ] No console errors
- [ ] All APIs responding
- [ ] Qdrant has data

### Chat Feature
- [ ] Message sent
- [ ] Response received
- [ ] Sentiment analyzed
- [ ] Data stored

### PHQ-9 Feature
- [ ] Form submittable
- [ ] Score calculated
- [ ] Severity correct
- [ ] Data persisted

### Drift Feature
- [ ] Analysis completes
- [ ] Score valid (0-1)
- [ ] Alert level correct
- [ ] Recommendations provided

### Integration
- [ ] Frontend ↔ Backend works
- [ ] All APIs connected
- [ ] Data flows correctly
- [ ] No connection errors

---

## 📋 Test Report

**Date:** ________________
**Time:** ________________
**Tester:** ________________

**Overall Status:** ☐ PASS  ☐ FAIL

**Summary:**
```
_____________________________________________
_____________________________________________
_____________________________________________
```

**Issues Found:**
```
1. _________________________________
2. _________________________________
3. _________________________________
```

**Recommendations:**
```
_____________________________________________
_____________________________________________
```

**Sign-off:** ________________ Date: ________

---

## 🚀 Next Steps

**If All Tests Pass:**
- ✅ System ready for deployment
- ✅ Code review complete
- ✅ Testing complete
- ✅ Ready for production

**If Issues Found:**
- [ ] Document each issue
- [ ] Identify root cause
- [ ] Fix in code
- [ ] Re-run tests
- [ ] Verify fix

---

**Ready to run end-to-end tests? Start with Terminal 1! 🚀**
