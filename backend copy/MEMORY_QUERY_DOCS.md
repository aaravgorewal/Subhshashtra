# Memory Query Endpoint - Hybrid Semantic Search

## Overview

The `/memory/query` endpoint enables hybrid semantic search through Qdrant to retrieve similar past sessions based on text similarity. This allows students and counselors to find contextually relevant past interactions for support, learning, or pattern identification.

---

## Endpoint Specification

### POST /memory/query

**Purpose**: Query similar past sessions using hybrid semantic search across chat and assessment collections.

**URL**: `http://localhost:8000/memory/query`

**Method**: POST

**Content-Type**: application/json

---

## Request Format

```json
{
  "query": "I'm struggling with anxiety and panic attacks",
  "student_id": "student_123",
  "limit": 5,
  "score_threshold": 0.3,
  "time_window_days": 90,
  "search_type": "hybrid",
  "include_metadata": true
}
```

### Request Fields

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `query` | string | Yes | - | Search query text (min 5 characters) |
| `student_id` | string | No | None | Filter results by student ID |
| `limit` | integer | No | 5 | Max results to return (1-20) |
| `score_threshold` | float | No | 0.3 | Min similarity score (0.0-1.0) |
| `time_window_days` | integer | No | 90 | Search last N days |
| `search_type` | string | No | "hybrid" | "chat" \| "assessment" \| "hybrid" |
| `include_metadata` | boolean | No | true | Include full metadata in results |

---

## Response Format

```json
{
  "status": "success",
  "total_found": 3,
  "results": [
    {
      "vector_id": "uuid-1234",
      "similarity_score": 0.892,
      "content": "I've been struggling with anxiety attacks...",
      "session_id": "session_001",
      "student_id": "student_123",
      "timestamp": "2024-01-15T10:30:00Z",
      "metadata": {
        "role": "user",
        "mood": "negative"
      }
    },
    {
      "vector_id": "uuid-5678",
      "similarity_score": 0.756,
      "content": "Panic attacks happening mostly in mornings...",
      "session_id": "session_002",
      "student_id": "student_123",
      "timestamp": "2024-01-14T14:00:00Z",
      "metadata": {
        "role": "user",
        "mood": "negative"
      }
    }
  ],
  "query_embedding_dim": 384,
  "search_params": {
    "query": "I'm struggling with anxiety and panic attacks",
    "student_filter": "student_123",
    "limit": 5,
    "score_threshold": 0.3,
    "time_window_days": 90,
    "search_type": "hybrid"
  },
  "timestamp": "2024-01-15T11:00:00Z"
}
```

### Response Fields

| Field | Type | Description |
|-------|------|-------------|
| `status` | string | "success" or "error" |
| `total_found` | integer | Number of similar sessions found |
| `results` | array | List of MemoryResult objects |
| `query_embedding_dim` | integer | Embedding dimensions (384) |
| `search_params` | object | Parameters used for search |
| `timestamp` | string | Response timestamp (ISO 8601) |

### MemoryResult Object

| Field | Type | Description |
|-------|------|-------------|
| `vector_id` | string | Unique ID in Qdrant |
| `similarity_score` | float | Cosine similarity (0.0-1.0, higher=more similar) |
| `content` | string | Session message or assessment text |
| `session_id` | string | Session identifier |
| `student_id` | string | Student who created session |
| `timestamp` | string | When session was created |
| `metadata` | object | Additional context (mood, role, etc.) |

---

## Search Types

### 1. Chat Search (`search_type: "chat"`)
Searches only in chat_memory collection for similar messages and conversations.

**Use Cases**:
- Find previous conversations about similar topics
- Identify patterns in emotional expression
- Retrieve past advice or solutions
- Compare current mood with history

**Example**:
```bash
curl -X POST http://localhost:8000/memory/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "having trouble sleeping",
    "search_type": "chat",
    "limit": 5
  }'
```

### 2. Assessment Search (`search_type: "assessment"`)
Searches only in phq9_vectors collection for similar PHQ-9 assessments.

**Use Cases**:
- Find assessments with similar depression patterns
- Track severity progression
- Compare current to historical scores
- Identify worsening/improving trends

**Example**:
```bash
curl -X POST http://localhost:8000/memory/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "severe depression and hopelessness",
    "search_type": "assessment",
    "limit": 3
  }'
```

### 3. Hybrid Search (`search_type: "hybrid"`)
Searches both collections and combines results ranked by relevance.

**Use Cases**:
- Get holistic view of similar situations
- Find conversations and assessments together
- Understand full context of past episodes
- Comprehensive pattern analysis

**Example**:
```bash
curl -X POST http://localhost:8000/memory/query \
  -H "Content-Type: application/json" \
  -d '{
    "query": "panic attacks affecting my work",
    "search_type": "hybrid",
    "limit": 10
  }'
```

---

## Similarity Scoring

### Score Interpretation

| Score | Meaning | Relevance |
|-------|---------|-----------|
| 0.9-1.0 | Highly Similar | Nearly identical meaning |
| 0.7-0.9 | Very Similar | Very close to current query |
| 0.5-0.7 | Moderately Similar | Related but some differences |
| 0.3-0.5 | Somewhat Similar | General relationship |
| 0.0-0.3 | Barely Similar | Minimal relevance |

### Default Threshold
```
score_threshold: 0.3 (return all moderate+ similarities)
```

### Adjusting Threshold
```json
// Only highly relevant results
{"score_threshold": 0.75}

// Only very close matches
{"score_threshold": 0.85}

// Include tangential results
{"score_threshold": 0.2}
```

---

## Filtering Options

### By Student ID
```json
{
  "query": "anxiety attacks",
  "student_id": "student_123"
}
```
Returns only results from that student.

### By Time Window
```json
{
  "query": "depression symptoms",
  "time_window_days": 30
}
```
Searches only the last 30 days (default: 90).

### By Similarity Score
```json
{
  "query": "panic",
  "score_threshold": 0.7
}
```
Returns only highly relevant results (>0.7 similarity).

### Limit Results
```json
{
  "query": "sleep issues",
  "limit": 10
}
```
Return up to 10 results (default: 5, max: 20).

---

## Use Cases & Examples

### Use Case 1: Finding Similar Symptom Discussions

**Student Query**: "I'm having bad anxiety today"

**Request**:
```json
{
  "query": "I'm having bad anxiety today",
  "search_type": "chat",
  "limit": 5
}
```

**Response Shows**:
- Previous conversations about anxiety
- Different times anxiety occurred
- What helped/what didn't
- Similar coping strategies mentioned

---

### Use Case 2: Tracking Depression Score Patterns

**Counselor Query**: "How has this student's depression progressed?"

**Request**:
```json
{
  "query": "severe depression with suicidal thoughts",
  "student_id": "student_456",
  "search_type": "assessment",
  "limit": 10
}
```

**Response Shows**:
- Historical PHQ-9 scores
- Severity progression
- Worsening/improving trends
- Timeline of assessment changes

---

### Use Case 3: Understanding Full Context

**Student/Counselor**: "What was happening when student had crisis?"

**Request**:
```json
{
  "query": "everything feels hopeless",
  "student_id": "student_789",
  "search_type": "hybrid",
  "time_window_days": 30
}
```

**Response Shows**:
- Chat messages expressing hopelessness
- Related PHQ-9 assessments
- Combined context of crisis period
- Timeline of events

---

## Python Integration Example

```python
import requests

def search_similar_sessions(
    query: str,
    student_id: str = None,
    search_type: str = "hybrid"
):
    """Search for similar past sessions"""
    response = requests.post(
        "http://localhost:8000/memory/query",
        json={
            "query": query,
            "student_id": student_id,
            "search_type": search_type,
            "limit": 5
        }
    )
    
    if response.status_code == 200:
        data = response.json()
        print(f"Found {data['total_found']} similar sessions")
        
        for i, result in enumerate(data['results'], 1):
            print(f"{i}. {result['content'][:50]}...")
            print(f"   Score: {result['similarity_score']:.3f}")
            print(f"   Date: {result['timestamp']}")
        
        return data
    else:
        print(f"Error: {response.status_code}")
        return None

# Usage
search_similar_sessions(
    "Having panic attacks",
    student_id="user_123",
    search_type="chat"
)
```

---

## React Integration Example

```typescript
import { apiService } from '../services/apiService';

interface MemoryQueryRequest {
  query: string;
  student_id?: string;
  limit?: number;
  score_threshold?: number;
  search_type?: 'chat' | 'assessment' | 'hybrid';
}

export async function querySimilarSessions(
  request: MemoryQueryRequest
) {
  return apiService.post('/memory/query', {
    query: request.query,
    student_id: request.student_id,
    limit: request.limit || 5,
    score_threshold: request.score_threshold || 0.3,
    search_type: request.search_type || 'hybrid'
  });
}

// Usage in component
import { querySimilarSessions } from '../services/memoryService';

function SimilarSessionsWidget() {
  const [results, setResults] = useState([]);
  
  const handleSearch = async (query: string) => {
    const response = await querySimilarSessions({
      query,
      limit: 5,
      search_type: 'hybrid'
    });
    
    if (response.status === 'success') {
      setResults(response.results);
    }
  };
  
  return (
    <div className="similar-sessions">
      {results.map((session, i) => (
        <div key={i} className="session-result">
          <h3>Match: {(session.similarity_score * 100).toFixed(0)}%</h3>
          <p>{session.content}</p>
          <small>{session.timestamp}</small>
        </div>
      ))}
    </div>
  );
}
```

---

## Performance Considerations

### Response Times
- **Chat search**: ~250-300ms
- **Assessment search**: ~150-200ms
- **Hybrid search**: ~400-500ms

### Optimization Tips
1. **Limit results**: Use `limit: 5` instead of 20
2. **Increase threshold**: Use `score_threshold: 0.6` to filter results
3. **Narrow time window**: Use `time_window_days: 30` for recent data
4. **Filter by student**: Always use `student_id` when possible

### Caching Strategy
```
Cache responses for:
- Same query + student_id: 1 hour
- New queries: Always fresh
- Threshold: Recompute if threshold changes
```

---

## Error Handling

### Common Errors

| Status | Error | Cause | Solution |
|--------|-------|-------|----------|
| 400 | Query too short | Query < 5 characters | Increase query length |
| 400 | Invalid search_type | Unknown type | Use: chat, assessment, or hybrid |
| 400 | Limit out of range | Limit > 20 | Use limit between 1-20 |
| 500 | Database error | Qdrant unreachable | Check Qdrant connection |
| 500 | Embedding error | Model failed | Check SentenceTransformers |

### Error Response

```json
{
  "status": "error",
  "total_found": 0,
  "results": [],
  "error": "Query is too short (minimum 5 characters)",
  "timestamp": "2024-01-15T11:00:00Z"
}
```

---

## Advanced Features

### Metadata Filtering

Include/exclude metadata in results:
```json
{
  "query": "anxiety",
  "include_metadata": true
}
```

Metadata fields vary by collection:
- **Chat**: role, mood, sentiment
- **Assessment**: severity, total_score, assessment_date

### Time Window Analysis

Search specific time periods:
```json
{
  "query": "depression",
  "time_window_days": 7    // Last week only
}
```

### Cross-Collection Insights

Hybrid search reveals connections:
- What chat messages led to high PHQ-9 scores
- Which assessments preceded mood changes
- Timeline of symptoms → interventions → improvement

---

## Best Practices

1. **For Student Self-Reflection**
   - Use `search_type: "chat"`
   - Recent 30-day window
   - Moderate threshold (0.5)

2. **For Counselor Analysis**
   - Use `search_type: "hybrid"`
   - Last 90 days
   - Include metadata
   - Higher limit (10-15)

3. **For Crisis Detection**
   - Use `search_type: "assessment"`
   - Search full history
   - Low threshold (0.2)
   - Flag severity matches

4. **For Pattern Research**
   - Use cross-student queries (no student_id)
   - Hybrid search
   - Medium-high threshold
   - Statistical analysis on results

---

## Related Endpoints

- **POST /drift** - Analyze overall mental health drift
- **POST /chat** - Send new message to chat
- **POST /phq9** - Submit PHQ-9 assessment
- **GET /drift/chat/{student_id}** - Chat pattern analysis

---

## Status Codes

| Code | Meaning |
|------|---------|
| 200 | Success - results returned |
| 400 | Bad request - check parameters |
| 500 | Server error - check logs |

---

## Version History

**v1.0.0** (2024-01-25)
- Initial release
- Hybrid semantic search
- Support for chat and assessment collections
- Student and time window filtering
- Configurable similarity thresholds

---

## Support

For issues or questions:
- Check the Examples section above
- Review Error Handling section
- Check main server logs
- Verify Qdrant connectivity
