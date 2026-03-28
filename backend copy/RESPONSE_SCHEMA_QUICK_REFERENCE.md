# Unified Response Schema - Quick Reference

## Standard Response Template

```json
{
  "status": "success|partial|error|pending",
  "data": {
    "field1": "value1",
    "field2": "value2"
  },
  "drift_state": "stable|drifting|critical|no_data",
  "actions": [
    {
      "type": "none|monitor|intervene|refer|emergency",
      "priority": 0,
      "description": "...",
      "target": "...",
      "details": {}
    }
  ],
  "message": "...",
  "error": null,
  "timestamp": "2026-01-25T10:30:00Z",
  "request_id": "req_abc123",
  "version": "1.0.0"
}
```

## Field Reference

| Field | Type | Always Present | Description |
|-------|------|---|---|
| status | String | ✓ | Response status code |
| data | Object | ✓* | Response payload (*null if error) |
| drift_state | String | ✓ | Mental health state |
| actions | Array | ✓ | Recommended actions (can be empty) |
| message | String | ✓ | Human-readable message |
| error | String/Null | ✓ | Error details if applicable |
| timestamp | String | ✓ | ISO 8601 timestamp |
| request_id | String | ✓ | Unique request identifier |
| version | String | ✓ | API version |

## Status Values

| Status | Meaning | HTTP Code | Notes |
|--------|---------|-----------|-------|
| `success` | Operation completed successfully | 200 | All data available |
| `partial` | Operation partially completed | 206 | Some data + error info |
| `error` | Operation failed | 4xx/5xx | No data available |
| `pending` | Operation in progress | 202 | For async operations |

## Drift State Values

| State | Meaning | Action Required | Examples |
|-------|---------|----------------|-|
| `stable` | Good mental health | Continue monitoring | PHQ-9 score 0-9, positive sentiment |
| `drifting` | Declining mental health | Monitor closely | PHQ-9 score 10-19, negative sentiment |
| `critical` | Crisis situation | Immediate intervention | PHQ-9 score 20+, self-harm indication |
| `no_data` | Not applicable | N/A | Information endpoints, admin dashboards |

## Action Types

| Type | Priority | Trigger Condition | Notes |
|------|----------|-------------------|-------|
| `none` | 0 | Normal state | No action needed |
| `monitor` | 1-3 | Mild concern | Encourage self-monitoring |
| `intervene` | 5-7 | Moderate concern | Counselor follow-up |
| `refer` | 8-9 | Significant concern | Professional referral |
| `emergency` | 10 | Critical state | Immediate crisis intervention |

## Endpoint Response Examples

### /chat - Successful Response
```json
{
  "status": "success",
  "data": {
    "message": "I'm feeling anxious today",
    "reply": "I understand you're feeling anxious. Let's work through this...",
    "sentiment": -0.4,
    "message_id": "vec_123",
    "session_id": "sess_456"
  },
  "drift_state": "drifting",
  "actions": [
    {
      "type": "monitor",
      "priority": 3,
      "description": "Track sentiment trends in conversations"
    }
  ],
  "message": "Chat processed successfully",
  "error": null,
  "timestamp": "2026-01-25T10:30:00Z",
  "request_id": "req_789",
  "version": "1.0.0"
}
```

### /phq9 - Critical Response
```json
{
  "status": "success",
  "data": {
    "total_score": 22,
    "severity": "Severe",
    "individual_scores": [3, 3, 2, 3, 2, 3, 1, 2, 3],
    "vector_id": "phq9_001",
    "recommendations": ["Immediate help recommended. Please use the SOS button or call the helpline now."]
  },
  "drift_state": "critical",
  "actions": [
    {
      "type": "emergency",
      "priority": 10,
      "description": "Critical PHQ-9 score detected. Immediate intervention needed.",
      "target": "crisis_team"
    }
  ],
  "message": "PHQ-9 assessment processed (Score: 22)",
  "error": null,
  "timestamp": "2026-01-25T10:35:00Z",
  "request_id": "req_abc",
  "version": "1.0.0"
}
```

### /drift - Analysis Response
```json
{
  "status": "success",
  "data": {
    "overall_drift_score": 0.65,
    "chat_drift_score": 0.58,
    "phq9_drift_score": 0.72,
    "analysis_timestamp": "2026-01-25T10:40:00Z",
    "records_analyzed": 24
  },
  "drift_state": "critical",
  "actions": [
    {
      "type": "emergency",
      "priority": 10,
      "description": "Critical drift detected. Immediate intervention required."
    }
  ],
  "message": "Drift analysis complete (Alert: red)",
  "error": null,
  "timestamp": "2026-01-25T10:40:01Z",
  "request_id": "req_def",
  "version": "1.0.0"
}
```

### /memory/query - Success Response
```json
{
  "status": "success",
  "data": {
    "query": "feeling depressed",
    "total_results": 3,
    "results": [
      {
        "vector_id": "vec_100",
        "similarity_score": 0.92,
        "content": "I've been feeling quite depressed lately",
        "session_id": "sess_20",
        "timestamp": "2026-01-20T14:30:00Z"
      }
    ],
    "search_time_ms": 145.3,
    "search_type": "hybrid"
  },
  "drift_state": "stable",
  "actions": [],
  "message": "Found 3 similar sessions",
  "error": null,
  "timestamp": "2026-01-25T10:45:00Z",
  "request_id": "req_ghi",
  "version": "1.0.0"
}
```

### /admin/heatmap - Admin Response
```json
{
  "status": "success",
  "data": {
    "heatmap": [[...], [...], ...],
    "statistics": {
      "total_records": 150,
      "mean_stress": 0.42,
      "median_stress": 0.38,
      "stdev_stress": 0.15
    },
    "distribution": {
      "minimal": 45,
      "mild": 62,
      "moderate": 32,
      "severe": 11
    }
  },
  "drift_state": "no_data",
  "actions": [],
  "message": "Heatmap generated successfully",
  "error": null,
  "timestamp": "2026-01-25T11:00:00Z",
  "request_id": "req_jkl",
  "version": "1.0.0"
}
```

### Error Response Example
```json
{
  "status": "error",
  "data": null,
  "drift_state": "no_data",
  "actions": [],
  "message": "Failed to process assessment data",
  "error": "Invalid PHQ-9 scores: expected 9 scores, got 8",
  "timestamp": "2026-01-25T11:05:00Z",
  "request_id": "req_mno",
  "version": "1.0.0"
}
```

### Partial Response Example
```json
{
  "status": "partial",
  "data": {
    "distress_index": 0.55,
    "nudge": "Your brain needs support",
    "phq_score": 15,
    "sentiment": -0.3
  },
  "drift_state": "drifting",
  "actions": [],
  "message": "Assessment processed (partial - vector storage failed)",
  "error": "Could not store vector in Qdrant: connection timeout",
  "timestamp": "2026-01-25T11:10:00Z",
  "request_id": "req_pqr",
  "version": "1.0.0"
}
```

## Frontend Integration Patterns

### Basic Request/Response
```typescript
try {
  const response = await fetch('/api/chat', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ message: 'Hello' })
  });
  const result = await response.json();
  
  if (result.status === 'success') {
    console.log('Reply:', result.data.reply);
  } else if (result.status === 'error') {
    console.error('Error:', result.error);
  }
} catch (err) {
  console.error('Request failed:', err);
}
```

### Drift State Handling
```typescript
if (result.drift_state === 'critical') {
  // Show crisis intervention UI
  showCrisisAlert(result.actions);
} else if (result.drift_state === 'drifting') {
  // Show warning
  showDriftWarning(result.data);
} else if (result.drift_state === 'stable') {
  // Show positive feedback
  showPositiveFeedback(result.data);
}
```

### Action Handling
```typescript
result.actions.forEach(action => {
  switch(action.type) {
    case 'emergency':
      showCrisisProtocol(action);
      break;
    case 'refer':
      showReferralOptions(action);
      break;
    case 'intervene':
      showCounselorOptions(action);
      break;
    case 'monitor':
      logForMonitoring(action);
      break;
  }
});
```

### Request Tracking
```typescript
// Log request for debugging
console.log(`Request: ${result.request_id}`);
console.log(`Timestamp: ${result.timestamp}`);

// Send to analytics
analytics.track('api_request', {
  request_id: result.request_id,
  status: result.status,
  drift_state: result.drift_state,
  timestamp: result.timestamp
});
```

## API Versioning

The `version` field tracks API compatibility:
- Current version: `1.0.0`
- Format: `MAJOR.MINOR.PATCH`
- Breaking changes increment MAJOR
- New features increment MINOR
- Bug fixes increment PATCH

## Summary

The unified response schema provides:
✓ Consistency across all 18 endpoints
✓ Mental health state tracking (drift_state)
✓ Action recommendations system
✓ Better error handling
✓ Request tracking and logging
✓ Clear frontend integration patterns
✓ Future extensibility
