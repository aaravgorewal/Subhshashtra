# 📋 POSTMAN TESTING SUITE - INDEX

**Complete Postman Testing Package for MindSet X Backend**
**Date:** January 25, 2026 | **Status:** ✅ Ready for Testing

---

## 🎯 START HERE

**Goal:** Test /chat, /phq9, /drift, and /memory/query endpoints + verify Qdrant inserts

**Time:** ~30 minutes total

**Method:** Choose one:
- ✅ **Postman GUI** (Easiest - visual, no coding)
- ✅ **cURL Commands** (CLI, scriptable)
- ✅ **PowerShell** (Windows automation)

---

## 📁 Files In This Package

### 1️⃣ **POSTMAN_QUICK_REF.md** ⭐ READ FIRST
- **What:** Quick start guide (5 min read)
- **Content:**
  - 3 steps to get started
  - Visual test checklist (5 sections)
  - Expected JSON responses
  - Common fixes
  - Pro tips
- **Time:** 5 minutes
- **For:** Quick testing without deep reading

### 2️⃣ **POSTMAN_COLLECTION.json** ⭐ IMPORT THIS
- **What:** 16 pre-built Postman requests
- **Content:**
  - Section 1: Chat endpoint (3 tests)
  - Section 2: PHQ-9 endpoint (3 tests)
  - Section 3: Drift detection (3 tests)
  - Section 4: Memory query (4 tests)
  - Section 5: Qdrant verification (3 tests)
- **Features:**
  - Auto-validation tests
  - Environment variables
  - Auto-generated UUIDs
  - Sample test data
- **How to Use:**
  1. Open Postman
  2. File → Import
  3. Select this file
  4. Click "Run collection"

### 3️⃣ **POSTMAN_TESTING_GUIDE.md** 📖 DETAILED REFERENCE
- **What:** Complete testing documentation (500+ lines)
- **Content:**
  - Detailed test descriptions
  - Expected responses with JSON
  - PHQ-9 severity reference
  - Drift status definitions
  - Test execution sequence
  - Troubleshooting guide (15+ issues)
  - Performance expectations
  - Monitoring instructions
- **Time:** 30-60 minutes
- **For:** Deep understanding, troubleshooting

### 4️⃣ **CURL_TESTING_GUIDE.md** 🔧 ALTERNATIVE METHODS
- **What:** cURL + PowerShell testing guide (400+ lines)
- **Content:**
  - Complete cURL commands
  - PowerShell examples
  - PowerShell test script
  - Performance comparisons
  - Command reference
- **When to Use:**
  - Prefer command line
  - Need scriptable tests
  - CI/CD integration
  - Windows automation

### 5️⃣ **POSTMAN_COLLECTION_SETUP.md** 📋 OVERVIEW
- **What:** Setup summary and file map
- **Content:**
  - Collection contents
  - Test organization
  - Prerequisites
  - Expected results
  - Success criteria
  - File locations

### 6️⃣ **POSTMAN_TESTING_COMPLETE.md** ✅ FINAL SUMMARY
- **What:** Comprehensive delivery summary
- **Content:**
  - What gets tested
  - Testing methods
  - Execution plan
  - Expected results
  - Next steps

---

## 🚀 THREE WAYS TO TEST

### Method 1: Postman GUI (Easiest) ⭐
```
✅ No coding required
✅ Visual interface
✅ Auto-validation
✅ Test reports
✅ Team-friendly

Steps:
1. Open Postman
2. File → Import → POSTMAN_COLLECTION.json
3. Collections tab → Run
4. View results
```

### Method 2: cURL (Command Line)
```
✅ Scriptable
✅ CI/CD friendly
✅ No GUI needed

Steps:
1. See: CURL_TESTING_GUIDE.md
2. Copy cURL commands
3. Run in terminal
4. Parse JSON responses
```

### Method 3: PowerShell (Windows)
```
✅ Windows native
✅ Batch testing
✅ Automation-ready

Steps:
1. Save PowerShell script from CURL_TESTING_GUIDE.md
2. Run: ./run_tests.ps1
3. Review test output
4. Check pass/fail counts
```

---

## 📊 Test Structure

### 16 Total Tests Organized in 5 Sections

```
SECTION 1: Chat Endpoint (3 tests)
├─ Test 1.1: Basic chat message
├─ Test 1.2: Chat with history
└─ Test 1.3: Negative sentiment detection
⏱ Time: ~5 min

SECTION 2: PHQ-9 Assessment (3 tests)
├─ Test 2.1: Mild depression (score=7)
├─ Test 2.2: Moderate depression (score=15)
└─ Test 2.3: Severe depression (score=26)
⏱ Time: ~5 min

[WAIT 10 SECONDS]

SECTION 3: Drift Detection (3 tests)
├─ Test 3.1: Overall drift analysis
├─ Test 3.2: Chat-only drift
└─ Test 3.3: PHQ-9-only drift
⏱ Time: ~5 min

SECTION 4: Memory Query (4 tests)
├─ Test 4.1: Hybrid semantic search
├─ Test 4.2: Chat-only search
├─ Test 4.3: Assessment-only search
└─ Test 4.4: High similarity threshold
⏱ Time: ~5 min

SECTION 5: Qdrant Verification (3 tests)
├─ Test 5.1: Chat collection check
├─ Test 5.2: PHQ-9 collection check
└─ Test 5.3: All collections list
⏱ Time: ~5 min

TOTAL TIME: ~30 minutes
```

---

## ✅ What Each Section Tests

| Section | Endpoint | Tests | Verifies |
|---------|----------|-------|----------|
| 1 | /chat | 3 | Message embedding, sentiment, storage |
| 2 | /phq9 | 3 | Score calculation, severity, vector ID |
| 3 | /drift | 3 | Pattern detection, alerts, recommendations |
| 4 | /memory/query | 4 | Semantic search, similarity, filtering |
| 5 | Qdrant | 3 | Collections, point counts, health |

---

## 🎯 Quick Start (5 minutes)

### Step 1: Prepare Backend (1 min)
```bash
# Terminal 1: Start backend
cd "a:\Hachathon\New folder\mindset-x--main\mindset-x--main\backend copy"
python main.py
# Should show: "Uvicorn running on http://0.0.0.0:8000"
```

### Step 2: Import Collection (2 min)
```
1. Open Postman
2. Click: File → Import
3. Select: POSTMAN_COLLECTION.json
4. Click: Import
```

### Step 3: Run Tests (2 min)
```
1. Go to: Collections tab
2. Select: "MindSet X - Aura Clinical Backend"
3. Click: "Run" (play icon)
4. Watch tests execute
```

---

## 🔍 What You'll See

### Before Testing
```
Qdrant Collections Status:
chat_memory:       0 vectors
phq9_vectors:      0 vectors
```

### During Testing
```
✅ Test 1.1 passed (sentiment: -0.2)
✅ Test 1.2 passed (reply: "I understand...")
✅ Test 1.3 passed (negative sentiment detected)
✅ Test 2.1 passed (severity: mild)
... [more tests]
```

### After Testing
```
Results Summary:
✅ 16/16 tests passed

Qdrant Collections Status:
chat_memory:       3 vectors ✅
phq9_vectors:      3 vectors ✅
All healthy:       ✅ YES
```

---

## 📖 How to Use Each File

### First Time Testing?
```
1. Read: POSTMAN_QUICK_REF.md (5 min)
   └─ Understand what you'll test
   
2. Import: POSTMAN_COLLECTION.json (2 min)
   └─ Get the 16 pre-built tests
   
3. Run: Tests in Postman (20 min)
   └─ Watch them execute
   
4. Check: Qdrant verification (5 min)
   └─ See data was stored
```

### Need to Understand Details?
```
1. Read: POSTMAN_TESTING_GUIDE.md
   └─ Detailed explanation of each test
   └─ Expected responses with JSON
   └─ Troubleshooting guide
```

### Prefer Command Line?
```
1. Read: CURL_TESTING_GUIDE.md
   └─ All cURL commands
   └─ PowerShell examples
   └─ Ready to copy/paste
```

### Just Want Overview?
```
1. Skim: POSTMAN_COLLECTION_SETUP.md
   └─ Quick summary
   └─ File locations
   └─ Next steps
```

---

## 🧪 Test Checklist

### Pre-Test
- [ ] Backend running on localhost:8000
- [ ] Qdrant running on localhost:6333
- [ ] Postman installed
- [ ] POSTMAN_COLLECTION.json in backend folder

### Chat Tests
- [ ] Test 1.1 passes (sentiment returned)
- [ ] Test 1.2 passes (history preserved)
- [ ] Test 1.3 passes (negative sentiment < 0)

### PHQ-9 Tests
- [ ] Test 2.1 passes (severity = "mild")
- [ ] Test 2.2 passes (severity = "moderate")
- [ ] Test 2.3 passes (severity = "severe")

### Drift Tests
- [ ] Test 3.1 passes (alert_level valid)
- [ ] Test 3.2 passes (chat-only logic)
- [ ] Test 3.3 passes (PHQ-9-only logic)

### Memory Tests
- [ ] Test 4.1 passes (hybrid search)
- [ ] Test 4.2 passes (chat search)
- [ ] Test 4.3 passes (assessment search)
- [ ] Test 4.4 passes (threshold filter)

### Qdrant Tests
- [ ] Test 5.1 passes (chat collection)
- [ ] Test 5.2 passes (PHQ-9 collection)
- [ ] Test 5.3 passes (all collections)

### Final Check
- [ ] All 16 tests: ✅ PASS
- [ ] No 500 errors
- [ ] Qdrant data increased
- [ ] Test report generated

---

## 🎯 Success Criteria

✅ **All 16 Tests Pass**
- Green checkmarks in Postman
- 200 status codes
- No error messages

✅ **Qdrant Data Verified**
- chat_memory: 3+ points
- phq9_vectors: 3+ points
- Collections status: "green"

✅ **Performance Good**
- Chat: < 500 ms
- PHQ-9: < 500 ms
- Drift: < 2 sec
- Memory: < 2 sec

✅ **Response Validation**
- All schemas correct
- All data types valid
- All values in ranges

---

## 🐛 If Something Goes Wrong

### Issue: "Connection refused"
```
✅ Fix: Start backend with: python main.py
```

### Issue: "422 Validation Error"
```
✅ Fix: Check PHQ-9 has 9 scores (0-3 each)
```

### Issue: "500 Internal Error"
```
✅ Fix: Check backend logs, verify embedding_service
```

### Issue: Empty Qdrant Collections
```
✅ Fix: Run chat tests first, then check Qdrant
```

**More help:** See POSTMAN_TESTING_GUIDE.md "Troubleshooting" section

---

## 📊 File Reference Table

| File | Size | Read Time | Purpose | Use When |
|------|------|-----------|---------|----------|
| POSTMAN_QUICK_REF.md | 200 lines | 5 min | Quick start | First time testing |
| POSTMAN_COLLECTION.json | 450 lines | 2 min | Test requests | Import to Postman |
| POSTMAN_TESTING_GUIDE.md | 500 lines | 30 min | Detailed guide | Need details |
| CURL_TESTING_GUIDE.md | 400 lines | 20 min | CLI testing | Prefer command line |
| POSTMAN_COLLECTION_SETUP.md | 300 lines | 10 min | Overview | Want quick summary |
| POSTMAN_TESTING_COMPLETE.md | 400 lines | 15 min | Full summary | Final reference |

---

## 🎓 Learning Path

### Path 1: Quick Testing (30 min)
```
POSTMAN_QUICK_REF.md (5 min)
        ↓
Import & Run Tests (20 min)
        ↓
Verify Results (5 min)
```

### Path 2: Complete Understanding (90 min)
```
POSTMAN_QUICK_REF.md (5 min)
        ↓
POSTMAN_TESTING_GUIDE.md (30 min)
        ↓
Import & Run Tests (20 min)
        ↓
Review Failed Tests (15 min)
        ↓
Generate Report (20 min)
```

### Path 3: Command Line Testing (40 min)
```
CURL_TESTING_GUIDE.md (15 min)
        ↓
Copy Commands (5 min)
        ↓
Run Tests (15 min)
        ↓
Parse Results (5 min)
```

---

## 🚀 Next Steps After Testing

### Immediate ✅
1. ✅ Run all 16 tests
2. ✅ Verify Qdrant inserts
3. ✅ Generate test report
4. ✅ Document results

### This Week
1. Fix any failing tests
2. Optimize slow endpoints
3. Review backend logs
4. Plan frontend integration

### Next Week
1. Connect React frontend
2. Add authentication
3. Implement rate limiting
4. Deploy to staging

---

## 📞 Quick Help

| Question | Answer | File |
|----------|--------|------|
| How do I start? | Read POSTMAN_QUICK_REF.md | ← here |
| How do I run tests? | Import POSTMAN_COLLECTION.json | ← JSON file |
| What if it fails? | Check POSTMAN_TESTING_GUIDE.md | ← Troubleshooting |
| Can I use CLI? | Yes, see CURL_TESTING_GUIDE.md | ← cURL commands |
| Full details? | Read POSTMAN_TESTING_GUIDE.md | ← 500 lines |

---

## ✨ What You Get

✅ **16 Pre-built Tests**
- No configuration needed
- Ready to run
- Auto-validated
- Professional quality

✅ **Complete Documentation**
- 1850+ lines
- Multiple formats
- Multiple perspectives
- Troubleshooting included

✅ **Multiple Testing Methods**
- Postman GUI
- cURL commands
- PowerShell scripts
- Python direct

✅ **Qdrant Verification**
- Collection health checks
- Point count verification
- Before/after comparison
- Data integrity validation

---

## 🏁 You're Ready!

### Everything is prepared:
✅ 16 tests pre-configured
✅ All documentation written
✅ Qdrant verification included
✅ Multiple testing methods
✅ Troubleshooting guide included
✅ No setup required

### Next action:
1. Pick a testing method (Postman recommended)
2. Read the quick reference (5 min)
3. Run the tests (20 min)
4. Verify results (5 min)

**Total time: ~30 minutes**

---

## 📂 File Locations

All files in:
```
a:\Hachathon\New folder\mindset-x--main\mindset-x--main\backend copy\
```

Files:
- ✅ POSTMAN_COLLECTION.json
- ✅ POSTMAN_QUICK_REF.md
- ✅ POSTMAN_TESTING_GUIDE.md
- ✅ POSTMAN_COLLECTION_SETUP.md
- ✅ CURL_TESTING_GUIDE.md
- ✅ POSTMAN_TESTING_COMPLETE.md
- ✅ POSTMAN_TESTING_INDEX.md (this file)

---

## 🎯 Recommended Reading Order

**For Postman GUI Users:**
1. This file (index)
2. POSTMAN_QUICK_REF.md
3. Import POSTMAN_COLLECTION.json
4. Run tests
5. Check POSTMAN_TESTING_GUIDE.md if issues

**For CLI Users:**
1. This file (index)
2. CURL_TESTING_GUIDE.md
3. Copy commands
4. Run tests
5. Parse results

**For Complete Understanding:**
1. This file (index)
2. POSTMAN_QUICK_REF.md
3. POSTMAN_TESTING_GUIDE.md
4. POSTMAN_TESTING_COMPLETE.md
5. Run tests

---

## ✅ Status: READY TO TEST

**All files created and documented.**
**Zero configuration required.**
**Ready to import and run immediately.**

**Pick your method and start testing! 🚀**

- 🖥️ **Postman GUI?** → Import POSTMAN_COLLECTION.json
- 🔧 **cURL/CLI?** → Read CURL_TESTING_GUIDE.md
- 📖 **Need help?** → See POSTMAN_TESTING_GUIDE.md

---

*Complete Postman Testing Suite*
*Test /chat, /phq9, /drift, /memory/query endpoints*
*Includes Qdrant verification*
*Ready to deploy - no setup needed*
