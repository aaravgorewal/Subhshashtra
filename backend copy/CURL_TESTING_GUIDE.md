# Postman Alternative: cURL Commands

**Purpose:** Test endpoints directly from command line (Windows PowerShell)
**Note:** Use these if you prefer CLI over Postman GUI

---

## 🚀 Quick Start with PowerShell

### Test 1: Chat Endpoint
```powershell
# Test 1.1: Basic Chat Message
$response = Invoke-WebRequest -Uri "http://localhost:8000/chat" `
  -Method POST `
  -ContentType "application/json" `
  -Body @{
    message = "I've been feeling overwhelmed with schoolwork and not sleeping well lately."
    session_id = [guid]::NewGuid().ToString()
    useSearch = $false
    useMaps = $false
  } | ConvertTo-Json | ConvertFrom-Json

Write-Output "Chat Response:"
$response | ConvertTo-Json | Write-Output

# Verify: Should see sentiment and message_id
```

### Test 2: PHQ-9 Endpoint
```powershell
# Test 2.1: PHQ-9 Mild Depression (Score = 7)
$response = Invoke-WebRequest -Uri "http://localhost:8000/phq9" `
  -Method POST `
  -ContentType "application/json" `
  -Body @{
    scores = @(1, 1, 0, 1, 2, 0, 1, 0, 1)
    student_id = "STU12345"
    timestamp = [datetime]::UtcNow.ToString("o")
  } | ConvertTo-Json | ConvertFrom-Json

Write-Output "PHQ-9 Response:"
$response | ConvertTo-Json | Write-Output

# Verify: Should see severity = "mild"
```

### Test 3: Drift Detection
```powershell
# Test 3.1: Overall Drift Analysis
$response = Invoke-WebRequest -Uri "http://localhost:8000/drift" `
  -Method POST `
  -ContentType "application/json" `
  -Body @{
    student_id = "STU12345"
    include_chat = $true
    include_phq9 = $true
    limit_history = 10
  } | ConvertTo-Json | ConvertFrom-Json

Write-Output "Drift Response:"
$response | ConvertTo-Json | Write-Output

# Verify: Should see alert_level in [green, yellow, red]
```

### Test 4: Memory Query
```powershell
# Test 4.1: Hybrid Memory Search
$response = Invoke-WebRequest -Uri "http://localhost:8000/memory/query" `
  -Method POST `
  -ContentType "application/json" `
  -Body @{
    query = "stress and anxiety management techniques"
    student_id = "STU12345"
    limit = 5
    score_threshold = 0.3
    time_window_days = 90
    search_type = "hybrid"
    include_metadata = $true
  } | ConvertTo-Json | ConvertFrom-Json

Write-Output "Memory Query Response:"
$response | ConvertTo-Json | Write-Output

# Verify: Should see results array with similarity scores
```

---

## 🔗 Complete cURL Examples

### Chat Tests

#### 1.1 Basic Chat
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d "{
    \"message\": \"I've been feeling overwhelmed with schoolwork and not sleeping well lately.\",
    \"session_id\": \"12345678-1234-1234-1234-123456789012\",
    \"useSearch\": false,
    \"useMaps\": false
  }"
```

#### 1.2 Chat with History
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d "{
    \"message\": \"What strategies would help me manage my stress better?\",
    \"session_id\": \"12345678-1234-1234-1234-123456789012\",
    \"chat_history\": [
      {
        \"role\": \"user\",
        \"text\": \"I've been feeling overwhelmed with schoolwork and not sleeping well lately.\"
      },
      {
        \"role\": \"model\",
        \"text\": \"I understand you're experiencing stress from schoolwork and sleep difficulties.\"
      }
    ],
    \"useSearch\": false,
    \"useMaps\": false
  }"
```

#### 1.3 Negative Sentiment
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d "{
    \"message\": \"I feel terrible and everything seems hopeless right now.\",
    \"session_id\": \"12345678-1234-1234-1234-123456789013\",
    \"useSearch\": false,
    \"useMaps\": false
  }"
```

---

### PHQ-9 Tests

#### 2.1 Mild Depression
```bash
curl -X POST http://localhost:8000/phq9 \
  -H "Content-Type: application/json" \
  -d "{
    \"scores\": [1, 1, 0, 1, 2, 0, 1, 0, 1],
    \"student_id\": \"STU12345\",
    \"timestamp\": \"2026-01-25T14:30:00Z\"
  }"
```

#### 2.2 Moderate Depression
```bash
curl -X POST http://localhost:8000/phq9 \
  -H "Content-Type: application/json" \
  -d "{
    \"scores\": [2, 2, 1, 2, 2, 2, 2, 1, 1],
    \"student_id\": \"STU12346\",
    \"timestamp\": \"2026-01-25T14:30:00Z\"
  }"
```

#### 2.3 Severe Depression
```bash
curl -X POST http://localhost:8000/phq9 \
  -H "Content-Type: application/json" \
  -d "{
    \"scores\": [3, 3, 3, 3, 3, 3, 3, 2, 3],
    \"student_id\": \"STU12347\",
    \"timestamp\": \"2026-01-25T14:30:00Z\"
  }"
```

---

### Drift Tests

#### 3.1 Overall Drift
```bash
curl -X POST http://localhost:8000/drift \
  -H "Content-Type: application/json" \
  -d "{
    \"student_id\": \"STU12345\",
    \"include_chat\": true,
    \"include_phq9\": true,
    \"limit_history\": 10
  }"
```

#### 3.2 Chat-Only Drift
```bash
curl -X POST http://localhost:8000/drift \
  -H "Content-Type: application/json" \
  -d "{
    \"student_id\": \"STU12345\",
    \"include_chat\": true,
    \"include_phq9\": false,
    \"limit_history\": 10
  }"
```

#### 3.3 PHQ-9-Only Drift
```bash
curl -X POST http://localhost:8000/drift \
  -H "Content-Type: application/json" \
  -d "{
    \"student_id\": \"STU12345\",
    \"include_chat\": false,
    \"include_phq9\": true,
    \"limit_history\": 10
  }"
```

---

### Memory Query Tests

#### 4.1 Hybrid Search
```bash
curl -X POST http://localhost:8000/memory/query \
  -H "Content-Type: application/json" \
  -d "{
    \"query\": \"stress and anxiety management techniques\",
    \"student_id\": \"STU12345\",
    \"limit\": 5,
    \"score_threshold\": 0.3,
    \"time_window_days\": 90,
    \"search_type\": \"hybrid\",
    \"include_metadata\": true
  }"
```

#### 4.2 Chat-Only Search
```bash
curl -X POST http://localhost:8000/memory/query \
  -H "Content-Type: application/json" \
  -d "{
    \"query\": \"sleep problems and insomnia\",
    \"student_id\": \"STU12345\",
    \"limit\": 5,
    \"score_threshold\": 0.3,
    \"time_window_days\": 90,
    \"search_type\": \"chat\",
    \"include_metadata\": true
  }"
```

#### 4.3 Assessment-Only Search
```bash
curl -X POST http://localhost:8000/memory/query \
  -H "Content-Type: application/json" \
  -d "{
    \"query\": \"depression assessment scores mental health\",
    \"student_id\": \"STU12345\",
    \"limit\": 5,
    \"score_threshold\": 0.3,
    \"time_window_days\": 90,
    \"search_type\": \"assessment\",
    \"include_metadata\": true
  }"
```

#### 4.4 High Similarity Threshold
```bash
curl -X POST http://localhost:8000/memory/query \
  -H "Content-Type: application/json" \
  -d "{
    \"query\": \"suicidal thoughts and self-harm warning signs\",
    \"limit\": 10,
    \"score_threshold\": 0.7,
    \"time_window_days\": 30,
    \"search_type\": \"hybrid\",
    \"include_metadata\": true
  }"
```

---

### Qdrant Verification Tests

#### 5.1 Chat Memory Collection
```bash
curl http://localhost:6333/collections/chat_memory
```

Expected output:
```json
{
  "result": {
    "name": "chat_memory",
    "status": "green",
    "vectors_count": 3,
    "points_count": 3
  }
}
```

#### 5.2 PHQ-9 Collection
```bash
curl http://localhost:6333/collections/phq9_vectors
```

Expected output:
```json
{
  "result": {
    "name": "phq9_vectors",
    "status": "green",
    "vectors_count": 3,
    "points_count": 3
  }
}
```

#### 5.3 List All Collections
```bash
curl http://localhost:6333/collections
```

Expected output:
```json
{
  "result": {
    "collections": [
      {"name": "chat_memory", "vectors_count": 3},
      {"name": "phq9_vectors", "vectors_count": 3},
      {"name": "student_wellness", "vectors_count": 0}
    ]
  }
}
```

---

## 🧪 PowerShell Test Script

Save as `run_tests.ps1`:

```powershell
# Aura Backend Testing Script
# Usage: ./run_tests.ps1

Write-Output "===== AURA BACKEND TEST SUITE ====="
Write-Output "Starting tests at $(Get-Date)"
Write-Output ""

# Configuration
$baseUrl = "http://localhost:8000"
$qdrantUrl = "http://localhost:6333"
$passCount = 0
$failCount = 0

# Function to test endpoint
function Test-Endpoint {
    param(
        [string]$name,
        [string]$method,
        [string]$endpoint,
        [object]$body
    )
    
    Write-Output "Testing: $name..."
    try {
        $uri = "$baseUrl$endpoint"
        if ($method -eq "POST") {
            $response = Invoke-WebRequest -Uri $uri `
              -Method POST `
              -ContentType "application/json" `
              -Body ($body | ConvertTo-Json)
        } else {
            $response = Invoke-WebRequest -Uri $uri -Method GET
        }
        
        Write-Output "✅ PASS: $name (Status: $($response.StatusCode))"
        $script:passCount++
    } catch {
        Write-Output "❌ FAIL: $name - $($_.Exception.Message)"
        $script:failCount++
    }
    Write-Output ""
}

# Run tests
Write-Output "--- CHAT TESTS ---"
Test-Endpoint "Chat Basic" "POST" "/chat" @{
    message = "I'm feeling stressed"
    session_id = [guid]::NewGuid().ToString()
    useSearch = $false
    useMaps = $false
}

Write-Output "--- PHQ-9 TESTS ---"
Test-Endpoint "PHQ-9 Mild" "POST" "/phq9" @{
    scores = @(1, 1, 0, 1, 2, 0, 1, 0, 1)
    student_id = "STU12345"
    timestamp = [datetime]::UtcNow.ToString("o")
}

Write-Output "--- DRIFT TESTS ---"
Test-Endpoint "Drift Overall" "POST" "/drift" @{
    student_id = "STU12345"
    include_chat = $true
    include_phq9 = $true
    limit_history = 10
}

Write-Output "--- MEMORY TESTS ---"
Test-Endpoint "Memory Query" "POST" "/memory/query" @{
    query = "stress management"
    student_id = "STU12345"
    limit = 5
    score_threshold = 0.3
    time_window_days = 90
    search_type = "hybrid"
    include_metadata = $true
}

Write-Output "--- QDRANT VERIFICATION ---"
Test-Endpoint "Chat Collection" "GET" "" ""

Write-Output ""
Write-Output "===== TEST SUMMARY ====="
Write-Output "Passed: $passCount"
Write-Output "Failed: $failCount"
Write-Output "Total:  $($passCount + $failCount)"
Write-Output ""

if ($failCount -eq 0) {
    Write-Output "✅ ALL TESTS PASSED!"
} else {
    Write-Output "❌ SOME TESTS FAILED - Review errors above"
}

Write-Output "Completed at $(Get-Date)"
```

Run it:
```powershell
cd "a:\Hachathon\New folder\mindset-x--main\mindset-x--main\backend copy"
./run_tests.ps1
```

---

## 🎯 Testing Comparison

| Method | Pros | Cons | Best For |
|--------|------|------|----------|
| **Postman GUI** | Visual, auto-tests, easy | Requires app | Quick testing, team use |
| **cURL Commands** | Simple, scripted | Manual validation | Automation, CI/CD |
| **PowerShell** | Windows native, fast | Less visual | Server testing, scripts |
| **Postman Collection** | Pre-configured | Import required | Professional testing |

---

## 📊 Test Execution Checklist

### Before Running Tests
- [ ] Backend running: `python main.py`
- [ ] Qdrant running: `qdrant-server` (or Docker)
- [ ] Terminal in backend folder
- [ ] All files in same directory

### Chat Tests
- [ ] Test 1.1: Message response received ✅
- [ ] Test 1.2: History preserved ✅
- [ ] Test 1.3: Sentiment negative ✅

### PHQ-9 Tests
- [ ] Test 2.1: Score=7, severity="mild" ✅
- [ ] Test 2.2: Score=15, severity="moderate" ✅
- [ ] Test 2.3: Score=26, severity="severe" ✅

### Drift Tests
- [ ] Test 3.1: Overall analysis complete ✅
- [ ] Test 3.2: Chat-only logic works ✅
- [ ] Test 3.3: PHQ-9-only logic works ✅

### Memory Tests
- [ ] Test 4.1: Hybrid search returns results ✅
- [ ] Test 4.2: Chat search works ✅
- [ ] Test 4.3: Assessment search works ✅
- [ ] Test 4.4: Threshold filtering works ✅

### Qdrant Verification
- [ ] Chat collection count > 0 ✅
- [ ] PHQ-9 collection count > 0 ✅
- [ ] All collections accessible ✅

---

## 🔄 Complete Test Run

### Sequence
```
1. Start backend
2. Start Qdrant
3. Run 3 chat tests (5 min)
4. Run 3 PHQ-9 tests (5 min)
5. Wait 10 seconds
6. Run 3 drift tests (5 min)
7. Run 4 memory tests (5 min)
8. Run 3 Qdrant verification (5 min)
Total: ~25 min
```

### Expected Results
```
✅ 16 responses (no errors)
✅ All status codes: 200
✅ Qdrant points increasing
✅ No validation failures
✅ All timestamps valid
✅ Similarity scores 0-1 range
```

---

## 📝 Output Template

```
TEST RESULTS - cURL/PowerShell
==============================

Date: ___________
Time: ___________

Results:
  Chat Tests:        ✅ 3/3 passed
  PHQ-9 Tests:       ✅ 3/3 passed
  Drift Tests:       ✅ 3/3 passed
  Memory Tests:      ✅ 4/4 passed
  Qdrant Tests:      ✅ 3/3 passed
  ────────────────────────────
  TOTAL:             ✅ 16/16 passed

Qdrant Status:
  chat_memory:       ✅ 3 points
  phq9_vectors:      ✅ 3 points
  student_wellness:  ✅ 0 points

Performance:
  Fastest: _____ ms
  Slowest: _____ ms
  Average: _____ ms

Notes:
_________________________________

Verified: ________________
```

---

## 🚀 Quick Command Reference

| Action | Command |
|--------|---------|
| Test chat | `curl -X POST http://localhost:8000/chat ...` |
| Test PHQ-9 | `curl -X POST http://localhost:8000/phq9 ...` |
| Test drift | `curl -X POST http://localhost:8000/drift ...` |
| Query memory | `curl -X POST http://localhost:8000/memory/query ...` |
| Check collections | `curl http://localhost:6333/collections` |
| Run all tests | `./run_tests.ps1` |

---

## ✅ Verification Commands

```powershell
# Check if backend is responding
curl http://localhost:8000

# Check if Qdrant is running
curl http://localhost:6333/collections

# Get collection info
curl http://localhost:6333/collections/chat_memory

# View points in collection
curl http://localhost:6333/collections/chat_memory/points?limit=10
```

---

**Choose your testing method and start validating the API! 🚀**

*Postman for GUI testing* | *cURL for scripts* | *PowerShell for Windows automation*
