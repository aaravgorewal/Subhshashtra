# Unified Response Schema Refactoring - Complete

## Overview

All 18 backend endpoints have been successfully refactored to use a standardized JSON response schema. This ensures consistency across the API, improves frontend integration, and provides better error handling and state tracking.

## New Response Schema

### Core Structure

Every endpoint now returns a `UnifiedResponse` with the following structure:

```json
{
  "status": "success|partial|error|pending",
  "data": {
    // Endpoint-specific data
  },
  "drift_state": "stable|drifting|critical|no_data",
  "actions": [
    {
      "type": "none|monitor|intervene|refer|emergency",
      "priority": 0-10,
      "description": "Human-readable action description",
      "target": "optional target entity",
      "details": {}
    }
  ],
  "message": "Human-readable status message",
  "error": "Error message if applicable",
  "timestamp": "ISO 8601 timestamp",
  "request_id": "Unique request identifier",
  "version": "1.0.0"
}
```

### Key Fields

| Field | Type | Description |
|-------|------|-------------|
| `status` | Enum | Response status (success, partial, error, pending) |
| `data` | Dict | Primary response payload with endpoint-specific data |
| `drift_state` | Enum | Mental health drift state (stable, drifting, critical, no_data) |
| `actions` | List[Dict] | Recommended actions for the user/system |
| `message` | String | Human-readable status message |
| `error` | String | Error details if status is error |
| `timestamp` | String | ISO 8601 timestamp of response |
| `request_id` | String | Unique identifier for tracking |
| `version` | String | API version |

## Refactored Endpoints (18 Total)

### 1. Health Check
- **Endpoint:** `GET /`
- **Response:** Service status and API information
- **Status Field:** `success` with service metadata in `data`
- **Drift State:** `no_data` (informational endpoint)

### 2. Chat
- **Endpoint:** `POST /chat`
- **Request:** `ChatRequest` (message, session_id, chat_history, etc.)
- **Response Data:**
  - `message`: User's input message
  - `reply`: AI response
  - `sentiment`: Float (-1 to 1)
  - `message_id`: Vector ID in Qdrant
  - `session_id`: Conversation session ID
- **Status:** `success` or `error`
- **Drift State:** Based on sentiment analysis (negative sentiment → drifting)
- **Actions:** Monitor/interventions based on sentiment

### 3. PHQ-9 Assessment
- **Endpoint:** `POST /phq9`
- **Request:** `PHQ9Request` (scores: List[9 integers 0-3])
- **Response Data:**
  - `total_score`: PHQ-9 total (0-27)
  - `severity`: Severity level (Minimal/Mild/Moderate/Moderately Severe/Severe)
  - `individual_scores`: Array of 9 question scores
  - `vector_id`: Vector ID in Qdrant
  - `recommendations`: List of personalized recommendations
- **Status:** `success` or `error`
- **Drift State:** Based on PHQ-9 score
  - Score ≤4: `stable`
  - Score 5-14: `stable`/`drifting`
  - Score 15-19: `drifting`
  - Score ≥20: `critical`
- **Actions:** Emergency/intervention/monitoring based on severity

### 4. Drift Analysis (POST)
- **Endpoint:** `POST /drift`
- **Request:** `DriftRequest` (optional student_id, include_chat, include_phq9, limit_history)
- **Response Data:**
  - `overall_drift_score`: Float 0-1
  - `chat_drift_score`: Optional float
  - `phq9_drift_score`: Optional float
  - `analysis_timestamp`: When analysis was performed
  - `records_analyzed`: Number of records analyzed
- **Status:** `success` or `error`
- **Drift State:** Based on drift score
- **Actions:** Emergency/intervention/monitoring based on alert level

### 5. Chat Drift Detail
- **Endpoint:** `GET /drift/chat/{student_id}`
- **Query Params:** `limit_history` (default: 10)
- **Response Data:** Detailed chat drift analysis
- **Status:** `success` or `error`
- **Drift State:** Calculated from drift score

### 6. PHQ-9 Drift Detail
- **Endpoint:** `GET /drift/phq9/{student_id}`
- **Query Params:** `limit_history` (default: 5)
- **Response Data:** Detailed PHQ-9 drift analysis
- **Status:** `success` or `error`
- **Drift State:** Calculated from drift score

### 7. Memory Query
- **Endpoint:** `POST /memory/query`
- **Request:** `MemoryQueryRequest` (query text, optional student_id, limit, search_type)
- **Response Data:**
  - `query`: Search query used
  - `total_results`: Number of results found
  - `results`: Array of similar sessions
  - `search_time_ms`: Query execution time
  - `search_type`: Type of search performed
- **Status:** `success` or `error`
- **Drift State:** `stable` (informational endpoint)

### 8. Process Assessment
- **Endpoint:** `POST /process`
- **Request:** `Assessment` (student_id, responses[9], chat_text)
- **Response Data:**
  - `distress_index`: Calculated DI (0-1)
  - `nudge`: Personalized nudge message
  - `phq_score`: Total PHQ score
  - `sentiment`: Sentiment analysis result
  - `point_id`: Optional Qdrant vector ID
- **Status:** `success`, `partial`, or `error`
- **Drift State:** Based on distress index
  - DI > 0.6: `critical`
  - DI > 0.4: `drifting`
  - Otherwise: `stable`
- **Actions:** Emergency/intervention/monitoring based on DI

### 9. Analytics - Similar Cases
- **Endpoint:** `GET /analytics/similar/{student_id}`
- **Response Data:**
  - `query_student`: Student ID queried
  - `matches`: Array of similar cases
  - `total_matches`: Count of matches
- **Status:** `success` or `error`
- **Drift State:** `stable`

### 10. Studio Feed
- **Endpoint:** `POST /studio`
- **Request:** `StudioFeedRequest` (student_id, mood, query, limit, categories, difficulty)
- **Response Data:**
  - `student_id`: Student identifier
  - `mood`: Mood searched
  - `query_used`: Query text used
  - `total_items`: Number of items returned
  - `filter_applied`: Applied filters
  - `content_items`: Array of wellness content
- **Status:** `success` or `error`
- **Drift State:** `stable` (wellness recommendation)

### 11. Studio Categories
- **Endpoint:** `GET /studio/categories`
- **Response Data:**
  - `categories`: List of wellness categories
  - `total_categories`: Count of categories
- **Status:** `success` or `error`
- **Drift State:** `no_data`

### 12. Studio Category Feed
- **Endpoint:** `POST /studio/category`
- **Request:** `CategoryFeedRequest` (category, limit, difficulty)
- **Response Data:**
  - `category`: Category name
  - `total_items`: Number of items
  - `content_items`: Array of wellness content
- **Status:** `success` or `error`
- **Drift State:** `stable`

### 13. Studio Trending
- **Endpoint:** `POST /studio/trending`
- **Request:** `TrendingFeedRequest` (limit, days)
- **Response Data:**
  - `total_items`: Number of items
  - `content_items`: Array of wellness content
  - `trend_window_days`: Time window used
- **Status:** `success` or `error`
- **Drift State:** `stable`

### 14. Bio-Vault Storage
- **Endpoint:** `POST /vault/store`
- **Query Params:** `student_id`, `vcf_data`
- **Response Data:**
  - `vault_id`: Unique vault identifier
  - `student_id`: Student ID
  - `encryption_status`: "encrypted"
  - `key_preview`: First 10 chars of encryption key
- **Status:** `success` or `error`
- **Drift State:** `no_data`

### 15. Admin Heatmap
- **Endpoint:** `POST /admin/heatmap`
- **Request:** `HeatmapRequest` (hours_back, resolution, collection)
- **Response Data:** Heatmap statistics and grid data
- **Status:** `success` or `error`
- **Drift State:** `no_data` (admin analytics)

### 16. Admin Trends
- **Endpoint:** `POST /admin/trends`
- **Request:** `TrendAnalysisRequest` (time_windows, resolution)
- **Response Data:** Trend analysis across multiple time windows
- **Status:** `success` or `error`
- **Drift State:** `no_data`

### 17. Admin PHQ-9 Distribution
- **Endpoint:** `POST /admin/phq9-distribution`
- **Request:** `PHQ9DistributionRequest` (hours_back)
- **Response Data:** Distribution statistics by severity level
- **Status:** `success` or `error`
- **Drift State:** `no_data`

### 18. Admin Engagement Metrics
- **Endpoint:** `POST /admin/engagement`
- **Request:** `EngagementMetricsRequest` (hours_back)
- **Response Data:** Engagement metrics (active students, interactions, etc.)
- **Status:** `success` or `error`
- **Drift State:** `no_data`

## Changes Made

### 1. New Files Created
- **`unified_response.py`**: Core unified response schema with:
  - `UnifiedResponse` base model
  - `ResponseStatus`, `DriftState`, `AlertLevel`, `ActionType` enums
  - Endpoint-specific data models
  - Helper functions: `create_success_response()`, `create_error_response()`, `create_partial_response()`
  - Action factory functions: `create_monitor_action()`, `create_intervene_action()`, `create_refer_action()`, `create_emergency_action()`

### 2. Main.py Updates
- **Imports:** Added unified response schema imports and logging setup
- **Error Handler:** Updated global exception handler to return unified response
- **All 18 Endpoints:** Refactored to return `UnifiedResponse` with:
  - Consistent status field
  - Wrapped endpoint-specific data in `data` field
  - Standardized drift_state tracking
  - Action recommendations
  - Proper timestamp and request_id handling
  - Enhanced error handling with partial response support

### 3. Response Model Changes
- **Old Approach:** Each endpoint had its own response model (ChatResponse, PHQ9Response, DriftResponse, etc.)
- **New Approach:** Single unified response wrapper with nested data models
- **Benefit:** Frontend gets consistent response structure across all endpoints

## Benefits

### 1. Consistency
- All endpoints follow the same response pattern
- Frontend can handle responses uniformly
- Easier API documentation and integration

### 2. Better Error Handling
- Structured error responses with status field
- Error messages in both `error` and `message` fields
- Support for partial responses (some data returned despite errors)

### 3. Mental Health Tracking
- Standardized `drift_state` across all endpoints
- Consistent action recommendations
- Better mental health state monitoring

### 4. Request Tracking
- Unique `request_id` for each response
- Facilitates debugging and audit trails
- Enables request correlation in logs

### 5. Flexibility
- Support for `partial` status when some operations fail
- Support for `pending` status for async operations
- Room for future enhancements

## Implementation Notes

### Helper Functions
The `unified_response.py` module provides helper functions to create standardized responses:

```python
# Success response
create_success_response(data, drift_state, actions, message, request_id, timestamp)

# Error response
create_error_response(error, message, request_id, timestamp)

# Partial response (some data, some error)
create_partial_response(data, error, drift_state, actions, message, request_id, timestamp)

# Action recommendations
create_monitor_action(description, details)
create_intervene_action(description, target, priority, details)
create_refer_action(description, target, priority, details)
create_emergency_action(description, target, details)
```

### Status Mapping
- **`success`**: Operation completed successfully, all data available
- **`partial`**: Operation completed with some data, but some errors occurred
- **`error`**: Operation failed, no data returned
- **`pending`**: Operation is still processing (for async operations)

### Drift State Mapping
- **`stable`**: Student is in good mental health
- **`drifting`**: Mental health is declining, monitoring recommended
- **`critical`**: Critical situation, immediate intervention needed
- **`no_data`**: Not applicable for this endpoint

## Migration Guide for Frontend

### Old Response Format
```json
{
  "reply": "...",
  "sentiment": 0.5,
  "urls": [],
  "message_id": "123"
}
```

### New Response Format
```json
{
  "status": "success",
  "data": {
    "reply": "...",
    "sentiment": 0.5,
    "message_id": "123",
    "message": "User message",
    "session_id": "session-123"
  },
  "drift_state": "stable",
  "actions": [
    {
      "type": "monitor",
      "priority": 2,
      "description": "Continue monitoring sentiment trends"
    }
  ],
  "message": "Chat processed successfully",
  "timestamp": "2026-01-25T10:30:00Z",
  "request_id": "req_123456",
  "version": "1.0.0"
}
```

### Access Patterns
```typescript
// Old way
const reply = response.reply;
const sentiment = response.sentiment;

// New way
const reply = response.data.reply;
const sentiment = response.data.sentiment;
const status = response.status;
const driftState = response.drift_state;
const actions = response.actions;

// Error handling
if (response.status === 'error') {
  console.error(response.error);
  // Handle error
}

// Check if intervention needed
if (response.drift_state === 'critical') {
  // Trigger crisis protocol
}
```

## Testing Recommendations

1. **Test Success Responses**: Verify all endpoints return correct data structure
2. **Test Error Responses**: Ensure errors are properly formatted
3. **Test Partial Responses**: For endpoints that might partially fail
4. **Test Drift State Mapping**: Verify correct drift_state based on conditions
5. **Test Action Generation**: Verify actions are appropriate for conditions
6. **Test Request ID Uniqueness**: Ensure request_ids are unique
7. **Test Timestamp Format**: Verify ISO 8601 formatting
8. **Test Error Messages**: Ensure error messages are descriptive

## Backward Compatibility

**Important:** This refactoring is **NOT** backward compatible with the old response format. Frontend clients must be updated to handle the new unified response schema.

### Migration Steps for Frontend
1. Update API service to extract data from `response.data`
2. Update error handling to check `response.status` and `response.error`
3. Update UI to display `response.message` and `response.drift_state`
4. Handle action recommendations from `response.actions`
5. Update logging to include `response.request_id` for tracking

## File Structure

```
backend copy/
├── main.py                          (Updated with refactored endpoints)
├── unified_response.py              (New: Core response schema)
├── embedding_service.py             (Unchanged)
├── drift_service.py                 (Unchanged)
├── memory_service.py                (Unchanged)
├── studio_service.py                (Unchanged)
├── admin_dashboard.py               (Unchanged)
├── vector_store.py                  (Unchanged)
└── UNIFIED_RESPONSE_REFACTORING.md  (This file)
```

## Summary

All 18 endpoints have been successfully refactored to use a unified response schema. The new schema provides:
- Consistent response structure across all endpoints
- Better mental health state tracking via `drift_state`
- Action recommendations for system and user
- Improved error handling and request tracking
- Foundation for better frontend integration

The refactoring maintains all original functionality while significantly improving API consistency and usability.
