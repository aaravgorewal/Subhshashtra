# Drift Detection API Reference

## Overview
The drift detection system monitors mental health changes by comparing current embeddings with historical data stored in Qdrant. It provides real-time alerts and recommendations based on detected patterns.

## Endpoints

### 1. Overall Drift Analysis
**POST** `/drift`

Analyzes overall mental health drift across both chat and PHQ-9 data.

**Request Body:**
```json
{
  "student_id": "optional_student_id",
  "include_chat": true,
  "include_phq9": true,
  "limit_history": 10
}
```

**Response:**
```json
{
  "timestamp": "2024-01-15T10:30:00Z",
  "overall_drift_score": 0.642,
  "overall_status": "critical_drift",
  "alert_level": "red",
  "chat_drift": {
    "drift_score": 0.414,
    "drift_status": "critical_drift",
    "message_count": 5,
    "similarity_stats": {
      "average": 0.414,
      "std_deviation": 0.112,
      "min": 0.201,
      "max": 0.687
    }
  },
  "phq9_drift": {
    "drift_score": 0.794,
    "drift_status": "drifting",
    "assessment_count": 4,
    "latest_assessment": {
      "score": 6,
      "severity": "Mild",
      "score_trend": "worsening",
      "score_change": 4
    }
  },
  "recommendations": [
    "🔴 URGENT: Significant changes detected in your mental health.",
    "Please reach out to a counselor or call the crisis helpline: 14416",
    "Your recent PHQ-9 scores show worsening depression - immediate support is important.",
    "Consider visiting the Resource Hub for emergency contacts and support services."
  ]
}
```

**Status Levels:**
- `stable` (green): drift_score > 0.85 - Mental health pattern is consistent
- `drifting` (yellow): 0.70 ≤ drift_score ≤ 0.85 - Noticeable changes detected
- `critical_drift` (red): drift_score < 0.70 - Significant mental health concerns

---

### 2. Chat Drift Detail
**GET** `/drift/chat/{student_id}`

Analyzes drift specifically in conversation patterns.

**Parameters:**
- `student_id` (path): Student identifier
- `limit_history` (query, optional): Number of past messages to analyze (default: 10)

**Response:**
```json
{
  "chat_drift": {
    "drift_score": 0.414,
    "drift_status": "critical_drift",
    "description": "Significant negative shift in conversation tone and emotional expression",
    "similarity_stats": {
      "average": 0.414,
      "std_deviation": 0.112,
      "min": 0.201,
      "max": 0.687
    }
  },
  "message_count": 5,
  "time_span": "2 days",
  "recent_messages": [
    {
      "id": "msg_123",
      "content": "Another bad day, everything feels hopeless",
      "emotional_state": "critical",
      "timestamp": "2024-01-15T10:00:00Z"
    }
  ]
}
```

---

### 3. PHQ-9 Drift Detail
**GET** `/drift/phq9/{student_id}`

Analyzes drift in depression scores and severity progression.

**Parameters:**
- `student_id` (path): Student identifier
- `limit_history` (query, optional): Number of past assessments to analyze (default: 5)

**Response:**
```json
{
  "phq9_drift": {
    "drift_score": 0.794,
    "drift_status": "drifting",
    "description": "Moderate concern - scores are worsening over time"
  },
  "assessment_count": 4,
  "latest_assessment": {
    "score": 6,
    "severity": "Mild",
    "score_trend": "worsening",
    "score_change": 4,
    "assessment_date": "2024-01-15T09:00:00Z"
  },
  "historical_scores": [
    {
      "score": 2,
      "severity": "Minimal or None",
      "date": "2024-01-13T09:00:00Z"
    },
    {
      "score": 6,
      "severity": "Mild",
      "date": "2024-01-14T09:00:00Z"
    }
  ],
  "trend_analysis": {
    "direction": "worsening",
    "velocity": 2.0,
    "acceleration": 0.5,
    "estimated_severity_change": "Mild → Moderate in 2-3 weeks if trend continues"
  }
}
```

---

## Drift Score Interpretation

### Score Range: 0.0 - 1.0

| Score Range | Status | Alert | Action |
|-------------|--------|-------|--------|
| > 0.85 | **Stable** | 🟢 Green | Continue wellness routine |
| 0.70 - 0.85 | **Drifting** | 🟡 Yellow | Seek counselor or schedule check-in |
| < 0.70 | **Critical Drift** | 🔴 Red | Call crisis helpline: 14416 |

### Similarity Statistics

- **Average**: Mean cosine similarity across all historical comparisons
- **Std Deviation**: Consistency of mental state (higher = more variable)
- **Min/Max**: Range of similarity scores showing volatility

---

## Algorithm Details

### Drift Calculation

1. **Current State Vector**: Latest chat message or PHQ-9 assessment embedding (384-dim)
2. **Historical Vectors**: Past embeddings from Qdrant collections
3. **Similarity Scores**: Cosine similarity between current and each historical vector
4. **Aggregation**:
   - Mean similarity = average of all similarities
   - Status determined by threshold comparison

### Weighting Strategy (Overall Drift)

```
overall_drift_score = (phq9_drift * 0.60) + (chat_drift * 0.40)
```

**Rationale:**
- PHQ-9 scores are validated clinical assessments (60% weight)
- Chat messages provide real-time behavioral signals (40% weight)

### Trend Analysis

- **Trend**: Compares latest to historical average
  - `improving`: Latest score lower than average
  - `worsening`: Latest score higher than average
  - `stable`: Consistent scores
- **Velocity**: Rate of change per time period
- **Acceleration**: Change in rate of change

---

## Response Recommendations

Recommendations are dynamically generated based on:

1. **Overall Status**: stable/drifting/critical_drift
2. **Latest PHQ-9 Severity**: Minimal/Mild/Moderate/Moderately Severe/Severe
3. **Trend Direction**: improving/stable/worsening
4. **Score Change**: Magnitude of recent change

### Example Recommendation Logic

```
IF overall_status == "critical_drift" AND severity == "Severe":
  → "🔴 URGENT: Significant changes detected..."
  → "Call crisis helpline: 14416"
  
IF overall_status == "drifting" AND trend == "worsening":
  → "🟡 Notable: Your mental health indicators show..."
  → "Please seek professional counseling"
  
IF overall_status == "stable" AND severity == "Minimal":
  → "🟢 Good: Continue your wellness routine..."
```

---

## Integration Example

### Python / FastAPI Client

```python
import httpx

async with httpx.AsyncClient() as client:
    # Overall drift analysis
    response = await client.post(
        "http://localhost:8000/drift",
        json={
            "student_id": "USER_123",
            "include_chat": True,
            "include_phq9": True,
            "limit_history": 10
        }
    )
    drift_data = response.json()
    
    if drift_data["alert_level"] == "red":
        # Trigger urgent notification
        notify_counselor(drift_data["recommendations"])
```

### React / JavaScript Client

```typescript
import { apiService } from '../services/apiService';

const analyzeDrift = async (studentId: string) => {
  try {
    const response = await apiService.post('/drift', {
      student_id: studentId,
      include_chat: true,
      include_phq9: true,
      limit_history: 10
    });
    
    const { alert_level, recommendations } = response;
    
    if (alert_level === 'red') {
      showUrgentAlert(recommendations);
    } else if (alert_level === 'yellow') {
      showWarning(recommendations);
    }
  } catch (error) {
    console.error('Drift analysis failed:', error);
  }
};
```

---

## Performance Considerations

- **Chat Drift Analysis**: ~200-300ms (searches 10+ messages)
- **PHQ-9 Drift Analysis**: ~100-150ms (searches 5 assessments)
- **Overall Drift**: ~350-450ms combined
- **Caching**: Recommendations cached for 1 hour per student

---

## Error Handling

### Common Errors

| Code | Status | Description | Action |
|------|--------|-------------|--------|
| 200 | OK | Analysis successful | Use returned data |
| 400 | Bad Request | Invalid student_id format | Check ID format |
| 404 | Not Found | No data for student | Wait for first chat/assessment |
| 500 | Internal Error | Vector DB issue | Check Qdrant connectivity |

---

## Database Schema

### Collections Used

1. **chat_memory** (384-dim)
   - Stores chat message embeddings
   - Metadata: session_id, student_id, role, content, timestamp

2. **phq9_vectors** (384-dim)
   - Stores PHQ-9 assessment embeddings
   - Metadata: student_id, scores, total_score, severity, date

---

## Advanced Configuration

### Environment Variables

```bash
# Drift thresholds
DRIFT_STABLE_THRESHOLD=0.85        # > this = stable
DRIFT_CRITICAL_THRESHOLD=0.70      # < this = critical

# Weighting
DRIFT_PHQ9_WEIGHT=0.6              # PHQ-9 importance
DRIFT_CHAT_WEIGHT=0.4              # Chat importance

# Analysis limits
DRIFT_MAX_CHAT_HISTORY=20
DRIFT_MAX_PHQ9_HISTORY=10
DRIFT_CACHE_TTL=3600               # seconds
```

---

## Monitoring & Metrics

Track these KPIs for system health:

- **Average Drift Score**: Should trend up (improving) or stay stable
- **Alert Distribution**: 
  - Green: 70-80% of students
  - Yellow: 15-25% of students
  - Red: <5% of students (emergency cases)
- **Response Time**: < 500ms for all endpoints
- **Vector Store Health**: Monitor Qdrant collection sizes

---

## Next Steps

1. **Dashboard Integration**: Display drift score in student dashboard
2. **Real-time Alerts**: WebSocket for immediate notifications
3. **Cohort Analysis**: Find similar patterns in peer group
4. **Predictive Models**: Forecast severity changes
5. **Intervention Triggers**: Automated counselor notifications
