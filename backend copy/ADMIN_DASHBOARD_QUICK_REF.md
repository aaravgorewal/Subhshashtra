# Admin Dashboard API - Quick Reference

## 📍 Endpoints Summary

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/admin/heatmap` | POST | Generate stress distribution heatmap |
| `/admin/trends` | POST | Analyze stress trends over time |
| `/admin/phq9-distribution` | POST | Get depression score distribution |
| `/admin/engagement` | POST | Get user engagement metrics |

---

## 🚀 Quick Start Examples

### 1. Generate Heatmap
```bash
curl -X POST http://localhost:8000/admin/heatmap \
  -H "Content-Type: application/json" \
  -d '{
    "hours_back": 24,
    "resolution": 10
  }'
```

**Response Includes:**
- `heatmap.grid` - 2D array of stress intensities (0-100)
- `statistics` - Mean, median, stdev of stress
- `distribution` - Count in each category (minimal/mild/moderate/severe)
- `hot_zones` - Grid coordinates with intensity > 75

---

### 2. Analyze Trends
```bash
curl -X POST http://localhost:8000/admin/trends \
  -H "Content-Type: application/json" \
  -d '{
    "time_windows": [1, 6, 24],
    "resolution": 10
  }'
```

**Returns:** Heatmaps for multiple time periods (1hr, 6hr, 24hr)

---

### 3. Get PHQ-9 Distribution
```bash
curl -X POST http://localhost:8000/admin/phq9-distribution \
  -H "Content-Type: application/json" \
  -d '{"hours_back": 24}'
```

**Response:**
```json
{
  "phq9_distribution": {
    "minimal": 120,
    "mild": 95,
    "moderate": 67,
    "moderately_severe": 42,
    "severe": 28
  },
  "total_assessments": 352,
  "mean_score": 8.5,
  "median_score": 7.0
}
```

---

### 4. Get Engagement Metrics
```bash
curl -X POST http://localhost:8000/admin/engagement \
  -H "Content-Type: application/json" \
  -d '{"hours_back": 24}'
```

**Response:**
```json
{
  "engagement": {
    "active_students": 156,
    "chat_interactions": 1247,
    "avg_interactions_per_student": 7.99
  }
}
```

---

## 📊 Heatmap Grid Visualization

### Color Mapping
```
0-25    → Green   (Minimal stress)
25-50   → Yellow  (Mild stress)
50-75   → Orange  (Moderate stress)
75-100  → Red     (Severe stress)
```

### Grid Example (10x10)
```
Row 0: [0,   0,   5,   10,  15,  20,  25,  30,  35,  40]
Row 1: [0,   5,   15,  25,  35,  45,  50,  55,  60,  65]
Row 2: [5,   15,  30,  40,  50,  60,  70,  75,  80,  85]
...
```

---

## 🔐 Anonymization

All student IDs are anonymized using **SHA256 hashing**:

```
Original ID: "STU12345"
Hash Result: "STU_a1b2c3d4" (first 8 chars, irreversible)
```

✅ HIPAA/FERPA Compliant
✅ No Personal Information Revealed
✅ Cannot Be Reversed

---

## 📋 Request/Response Patterns

### All Requests Follow Pattern:
```json
{
  "hours_back": 24,
  "resolution": 10,
  "collection": "optional_name"
}
```

### All Responses Include:
```json
{
  "status": "success",
  "timestamp": "2026-01-25T14:30:00.000Z",
  "data_window_hours": 24
}
```

---

## 🎯 Common Parameters

| Parameter | Type | Default | Range |
|-----------|------|---------|-------|
| `hours_back` | int | 24 | 1-8760 |
| `resolution` | int | 10 | 5-20 |
| `time_windows` | list | [1,6,24] | Any hours |
| `collection` | str | "student_wellness" | Valid names |

---

## 📈 Statistics Explained

### Heatmap Statistics
```json
{
  "total_records": 245,        // Number of data points
  "mean_stress": 45.3,         // Average stress level
  "median_stress": 42.0,       // Middle value
  "stdev_stress": 18.5,        // Standard deviation
  "min_stress": 0.0,           // Minimum observed
  "max_stress": 98.2           // Maximum observed
}
```

### Distribution Categories
```json
{
  "minimal": 45,       // Score 0-24 (no issues)
  "mild": 78,         // Score 25-49 (mild stress)
  "moderate": 89,     // Score 50-74 (moderate stress)
  "severe": 33        // Score 75+ (severe stress)
}
```

### Hot Zones
```json
{
  "row": 8,           // Grid row (0-9 for 10x10)
  "col": 7,           // Grid column
  "intensity": 92     // Stress level at this location
}
```

---

## 🔍 Interpreting Results

### High Mean Stress (> 60)
- Population experiencing elevated stress
- May indicate organizational issues
- Consider intervention programs

### High Stdev (> 25)
- Uneven stress distribution
- Some groups severely affected
- Targeted support needed

### Hot Zones Detected
- Specific stress clusters identified
- May correlate with specific events
- Investigate causes

### Low Engagement (< 50 active)
- Limited platform adoption
- May need awareness campaign
- Check feature usability

---

## 💻 Integration Examples

### Python
```python
import requests

response = requests.post(
    'http://localhost:8000/admin/heatmap',
    json={'hours_back': 24, 'resolution': 10}
)
data = response.json()
print(f"Mean stress: {data['statistics']['mean_stress']}")
```

### JavaScript
```javascript
const response = await fetch('/admin/heatmap', {
  method: 'POST',
  headers: {'Content-Type': 'application/json'},
  body: JSON.stringify({hours_back: 24, resolution: 10})
});
const data = await response.json();
console.log(`Mean stress: ${data.statistics.mean_stress}`);
```

### React Component
```jsx
import { useState, useEffect } from 'react';

export function AdminDashboard() {
  const [heatmap, setHeatmap] = useState(null);
  
  useEffect(() => {
    fetch('/admin/heatmap', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({hours_back: 24, resolution: 10})
    })
    .then(r => r.json())
    .then(data => setHeatmap(data));
  }, []);
  
  if (!heatmap) return <div>Loading...</div>;
  
  return (
    <div>
      <h2>Stress Heatmap</h2>
      <p>Mean: {heatmap.statistics.mean_stress.toFixed(1)}</p>
      <p>Records: {heatmap.statistics.total_records}</p>
    </div>
  );
}
```

---

## 🧪 Testing Checklist

- [ ] Heatmap generates without errors
- [ ] Grid size matches resolution parameter
- [ ] Statistics calculated correctly
- [ ] Hot zones identified (intensity > 75)
- [ ] Trends show multiple time windows
- [ ] PHQ9 distribution adds up to total
- [ ] Engagement shows active students
- [ ] All student IDs are anonymized
- [ ] Timestamps are accurate
- [ ] Response time < 2 seconds

---

## ⚠️ Known Limitations

1. **Max Records:** 1000 per request
   - Use smaller `hours_back` for large datasets
   - Consider aggregating on client side

2. **Resolution:** Grid size 5-20
   - Smaller = coarser but faster
   - Larger = finer but more memory

3. **Real-time:** Data is from Qdrant up to query time
   - Not streaming updates
   - Refresh interval needed for dashboard

---

## 🔧 Troubleshooting

### Empty Grid Response
```json
{
  "heatmap": {"grid": [[0,0,...],[0,0,...]], ...},
  "statistics": {"total_records": 0}
}
```
**Fix:** No data in time window. Check if students have submitted assessments.

### Slow Performance
- Reduce `hours_back` parameter
- Reduce `resolution` parameter
- Check Qdrant server health
- Monitor server CPU/memory

### Connection Error
```
"Failed to generate heatmap: Connection refused"
```
**Fix:** Verify Qdrant server is running on localhost:6333

---

## 📞 Quick Support

| Issue | Solution |
|-------|----------|
| No data | Check Qdrant has records |
| Slow response | Reduce hours_back |
| Wrong stats | Verify data in Qdrant |
| Can't connect | Check Qdrant running |

---

**Version:** 1.0.0
**Status:** ✅ Production Ready
**Last Updated:** January 2026

