# SafeBio Vault APIs - Quick Reference

## Endpoint Summary

```
POST /bio/upload      - Encrypt and store biomedical data
POST /bio/consent     - Manage consent (grant/revoke/check/history)
POST /bio/analyze     - Perform privacy-preserving analysis
```

## Quick Start

### 1. Upload Biomedical Data
```bash
curl -X POST http://localhost:8000/bio/upload \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": "STU123",
    "data_type": "medical_records",
    "metadata": [
      {"field_name": "blood_type", "value": "O+", "sensitivity": "high"},
      {"field_name": "allergies", "value": "Penicillin", "sensitivity": "high"}
    ],
    "source": "Hospital"
  }'
```

### 2. Grant Consent (1-year)
```bash
curl -X POST http://localhost:8000/bio/consent \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": "STU123",
    "action": "grant",
    "scope": "medical_records",
    "duration_days": 365,
    "reason": "Wellness program"
  }'
```

### 3. Analyze Wellness Insights
```bash
curl -X POST http://localhost:8000/bio/analyze \
  -H "Content-Type: application/json" \
  -d '{
    "student_id": "STU123",
    "analysis_type": "wellness_insights",
    "data_types": ["biometric", "genome"],
    "include_recommendations": true,
    "privacy_preserving": true
  }'
```

## Data Type Reference

| Type | Fields | Use Case |
|------|--------|----------|
| `genome` | VCF data, genetic markers | Genetic risk assessment |
| `medical_records` | Diagnoses, medications, allergies | Medical history |
| `biometric` | Heart rate, BP, glucose, temp | Real-time health |
| `genetic_test` | Test results, interpretations | Clinical genetics |

## Consent Scopes

| Scope | Purpose |
|-------|---------|
| `genome` | Genetic data access |
| `medical_records` | Medical history access |
| `research` | Research use |
| `third_party` | Third-party sharing |

## Analysis Types

| Type | Output |
|------|--------|
| `risk_assessment` | Health risk scores (0.0-1.0) |
| `drug_interactions` | Medication interactions & warnings |
| `wellness_insights` | Health scores & personalized recommendations |

## Response Structure

```json
{
  "status": "success|error",
  "data": { /* specific to endpoint */ },
  "drift_state": "stable|drifting|critical|no_data",
  "actions": [ /* recommended actions */ ],
  "message": "Human readable message",
  "error": null,
  "timestamp": "ISO 8601",
  "request_id": "unique-id"
}
```

## Status Codes

- `200` - Success
- `400` - Invalid request
- `500` - Server error

## Field Sensitivity Levels

- `low` - Non-sensitive (name, age)
- `medium` - Semi-sensitive (location, phone)
- `high` - Sensitive (medical, genetic, financial)

## Common Actions Returned

### Monitor Action
```json
{
  "type": "monitor",
  "priority": 1-3,
  "description": "Action description"
}
```

Priority levels:
- 1: Critical
- 2: High
- 3: Normal

## Error Handling

```bash
# Invalid data type
{ "status": "error", "error": "Invalid data_type. Allowed: genome, medical_records, biometric, genetic_test" }

# Invalid action
{ "status": "error", "error": "Invalid action. Allowed: grant, revoke, get_status, view_history" }

# Missing field
{ "status": "error", "error": "Missing required field: student_id" }
```

## Integration Checklist

- [ ] Configure API endpoint URL
- [ ] Add authorization headers (if needed)
- [ ] Validate all required fields before sending
- [ ] Check response.status before processing
- [ ] Handle error responses gracefully
- [ ] Log request_id for debugging
- [ ] Implement retry logic for network errors
- [ ] Test with test_student_id first

## Testing Data

```typescript
const testStudent = "STU_TEST_001";

const testMetadata = [
  { field_name: "blood_type", value: "A+", sensitivity: "high" },
  { field_name: "allergies", value: "None", sensitivity: "high" },
  { field_name: "conditions", value: "Hypertension", sensitivity: "high" }
];

const testConsent = {
  student_id: testStudent,
  action: "grant",
  scope: "medical_records",
  duration_days: 90
};

const testAnalysis = {
  student_id: testStudent,
  analysis_type: "wellness_insights",
  data_types: ["biometric"],
  include_recommendations: true
};
```

## Performance Tips

1. **Batch Operations**: Upload multiple records in sequence
2. **Cache Analysis Results**: Results valid for 24 hours
3. **Monitor Rate Limits**: No explicit limits, but recommend <100 req/min
4. **Use Privacy Mode**: Privacy-preserving analysis is faster
5. **Optimize Data Size**: Keep metadata payloads <10KB per request

## Security Reminders

✅ Use HTTPS for production  
✅ Never log sensitive data  
✅ Always use privacy_preserving: true  
✅ Validate consent before processing  
✅ Store encryption keys securely  
✅ Rotate keys periodically  
✅ Audit all consent changes  

## Troubleshooting

| Issue | Cause | Solution |
|-------|-------|----------|
| 400 Error | Invalid data_type | Check allowed types |
| Encryption fails | Key not initialized | Restart backend |
| No analysis results | No consent records | Grant consent first |
| High response time | Large dataset | Reduce data_types array |
| Storage error | Qdrant unavailable | Check vector DB connection |

## Environment Variables

```bash
VAULT_KEY=your-encryption-key        # 32-char base64 encoded
QDRANT_URL=http://localhost:6333     # Qdrant server URL
QDRANT_API_KEY=your-api-key          # Qdrant API key (if required)
```

## Response Time Expectations

- `/bio/upload`: 100-500ms
- `/bio/consent`: 50-200ms
- `/bio/analyze`: 500-2000ms (depends on data size)

## Rate Limits

Currently no hard rate limits, but recommended:
- Per student: <100 requests/minute
- Per endpoint: <1000 requests/minute
- Per upload: <50MB payload

## Next Steps

1. ✅ Review this quick reference
2. ✅ Test endpoints with curl
3. ✅ Implement in frontend
4. ✅ Add error handling
5. ✅ Configure logging
6. ✅ Deploy to production
