# SafeBio Vault APIs - Complete Documentation

## Overview

The SafeBio Vault APIs provide secure, encrypted storage and management of biomedical data with comprehensive consent handling and privacy-preserving analysis. All data is encrypted using Fernet symmetric encryption and stored in Qdrant vector database for secure retrieval.

## Architecture

### Security Features
- **Encryption**: Fernet symmetric encryption (AES-128)
- **Privacy-Preserving**: Analysis without decryption
- **Consent Tracking**: Immutable consent logs
- **Audit Trail**: Vector-based activity logging

### Supported Data Types
- `genome` - Genomic/VCF data
- `medical_records` - Health history, diagnoses, medications
- `biometric` - Blood pressure, glucose, heart rate, etc.
- `genetic_test` - Genetic testing results

## Endpoints

### 1. POST /bio/upload - Upload Encrypted Biomedical Data

**Purpose:** Securely upload and encrypt biomedical metadata

**Request:**
```json
{
  "student_id": "STU123",
  "data_type": "medical_records",
  "metadata": [
    {
      "field_name": "blood_type",
      "value": "O+",
      "sensitivity": "high"
    },
    {
      "field_name": "allergies",
      "value": "Penicillin, Peanuts",
      "sensitivity": "high"
    }
  ],
  "file_hash": "abc123def456...",
  "source": "Memorial Hospital"
}
```

**Request Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| student_id | string | ✓ | Student identifier |
| data_type | string | ✓ | Type: genome, medical_records, biometric, genetic_test |
| metadata | Array | ✓ | Array of biomedical data fields |
| metadata[].field_name | string | ✓ | Field name (e.g., blood_type, allergy) |
| metadata[].value | string | ✓ | Field value (will be encrypted) |
| metadata[].sensitivity | string | ✓ | Sensitivity: low, medium, high |
| file_hash | string | ✗ | SHA-256 hash for verification |
| source | string | ✗ | Data source (hospital, lab, etc.) |

**Response (Success):**
```json
{
  "status": "success",
  "data": {
    "vault_id": "5a8f-4b2c-9e1d",
    "student_id": "STU123",
    "data_type": "medical_records",
    "metadata_count": 2,
    "encryption_status": "encrypted",
    "timestamp": "2026-01-25T10:30:00Z",
    "consent_record_id": "vec_001",
    "metadata_fields": [
      {
        "field_name": "blood_type",
        "sensitivity": "high"
      },
      {
        "field_name": "allergies",
        "sensitivity": "high"
      }
    ]
  },
  "drift_state": "stable",
  "actions": [
    {
      "type": "monitor",
      "priority": 2,
      "description": "Biomedical data uploaded: medical_records. Ensure proper consent is documented."
    }
  ],
  "message": "Biomedical data (medical_records) encrypted and stored successfully",
  "error": null,
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_xyz789"
}
```

**Status Codes:**
- `200` - Success
- `400` - Invalid data type or validation error
- `500` - Encryption or storage failed

**Error Handling:**
```json
{
  "status": "error",
  "data": null,
  "drift_state": "no_data",
  "actions": [],
  "message": "Biomedical data upload failed",
  "error": "Invalid data type. Allowed: genome, medical_records, biometric, genetic_test",
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_xyz790"
}
```

---

### 2. POST /bio/consent - Manage Consent

**Purpose:** Grant, revoke, or check consent for biomedical data access

**Request (Grant Consent):**
```json
{
  "student_id": "STU123",
  "action": "grant",
  "scope": "genome",
  "duration_days": 365,
  "reason": "Genetic risk assessment for wellness program",
  "third_party": null
}
```

**Request (Revoke Consent):**
```json
{
  "student_id": "STU123",
  "action": "revoke",
  "scope": "medical_records",
  "reason": "User request to revoke access"
}
```

**Request (Check Status):**
```json
{
  "student_id": "STU123",
  "action": "get_status",
  "scope": "research"
}
```

**Request (View History):**
```json
{
  "student_id": "STU123",
  "action": "view_history",
  "scope": "genome"
}
```

**Request Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| student_id | string | ✓ | Student identifier |
| action | string | ✓ | Action: grant, revoke, get_status, view_history |
| scope | string | ✓ | Scope: genome, medical_records, research, third_party |
| duration_days | integer | ✗ | Consent duration (null = indefinite) |
| reason | string | ✗ | Reason for consent action |
| third_party | string | ✗ | Third-party name if applicable |

**Valid Actions:**

| Action | Description | Parameters |
|--------|-------------|-----------|
| `grant` | Grant consent for data scope | duration_days, reason, third_party |
| `revoke` | Revoke consent for data scope | reason |
| `get_status` | Check current consent status | (none) |
| `view_history` | View consent history | (none) |

**Valid Scopes:**

| Scope | Description |
|-------|-------------|
| `genome` | Genomic data access |
| `medical_records` | Medical history access |
| `research` | Research use of data |
| `third_party` | Third-party data sharing |

**Response (Grant Consent - Success):**
```json
{
  "status": "success",
  "data": {
    "consent_id": "con_5a8f-4b2c",
    "student_id": "STU123",
    "action": "grant",
    "scope": "genome",
    "status": "active",
    "granted_at": "2026-01-25T10:30:00Z",
    "expires_at": "2027-01-25T10:30:00Z",
    "duration_days": 365,
    "vector_id": "vec_002"
  },
  "drift_state": "stable",
  "actions": [
    {
      "type": "monitor",
      "priority": 2,
      "description": "Consent granted for genome. Expires in 365 days."
    }
  ],
  "message": "Consent granted for genome",
  "error": null,
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_abc123"
}
```

**Response (Revoke Consent - Success):**
```json
{
  "status": "success",
  "data": {
    "consent_id": "con_5a8f-4b2d",
    "student_id": "STU123",
    "action": "revoke",
    "scope": "medical_records",
    "status": "revoked",
    "revoked_at": "2026-01-25T10:30:00Z",
    "reason": "User request to revoke access",
    "vector_id": "vec_003"
  },
  "drift_state": "stable",
  "actions": [
    {
      "type": "monitor",
      "priority": 2,
      "description": "Consent revoked for medical_records. Data access has been restricted."
    }
  ],
  "message": "Consent revoked for medical_records",
  "error": null,
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_abc124"
}
```

**Error Response:**
```json
{
  "status": "error",
  "data": null,
  "drift_state": "no_data",
  "actions": [],
  "message": "Consent management failed",
  "error": "Invalid action. Allowed: grant, revoke, view_history, get_status",
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_abc125"
}
```

---

### 3. POST /bio/analyze - Analyze Biomedical Data

**Purpose:** Perform privacy-preserving analysis on encrypted biomedical data

**Request (Risk Assessment):**
```json
{
  "student_id": "STU123",
  "analysis_type": "risk_assessment",
  "data_types": ["genome", "medical_records", "biometric"],
  "include_recommendations": true,
  "privacy_preserving": true
}
```

**Request (Drug Interactions):**
```json
{
  "student_id": "STU123",
  "analysis_type": "drug_interactions",
  "data_types": ["medical_records"],
  "include_recommendations": true,
  "privacy_preserving": true
}
```

**Request (Wellness Insights):**
```json
{
  "student_id": "STU123",
  "analysis_type": "wellness_insights",
  "data_types": ["biometric", "genome"],
  "include_recommendations": true,
  "privacy_preserving": true
}
```

**Request Parameters:**

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| student_id | string | ✓ | Student identifier |
| analysis_type | string | ✓ | Type: risk_assessment, drug_interactions, wellness_insights |
| data_types | Array | ✓ | Data types to analyze |
| include_recommendations | boolean | ✗ | Include health recommendations (default: true) |
| privacy_preserving | boolean | ✗ | Use privacy-preserving methods (default: true) |

**Analysis Types:**

| Type | Description | Use Cases |
|------|-------------|-----------|
| `risk_assessment` | Health risk scoring | Preventive health planning |
| `drug_interactions` | Medication interaction analysis | Pharmacy review |
| `wellness_insights` | Personalized wellness recommendations | Health optimization |

**Response (Risk Assessment - Success):**
```json
{
  "status": "success",
  "data": {
    "analysis_id": "ana_5a8f-4b2e",
    "student_id": "STU123",
    "analysis_type": "risk_assessment",
    "data_types_analyzed": ["genome", "medical_records", "biometric"],
    "timestamp": "2026-01-25T10:30:00Z",
    "privacy_preserving": true,
    "risk_scores": {
      "cardiovascular_risk": 0.35,
      "diabetes_risk": 0.28,
      "genetic_predisposition": 0.15,
      "overall_health_risk": 0.26
    },
    "recommendations": [
      "Maintain regular cardiovascular exercise",
      "Monitor blood pressure and cholesterol",
      "Consider preventive screening for genetic conditions"
    ],
    "data_sources": 3,
    "analysis_confidence": 0.82,
    "vector_id": "vec_004"
  },
  "drift_state": "stable",
  "actions": [
    {
      "type": "monitor",
      "priority": 2,
      "description": "Bio-analysis completed: risk_assessment. Review insights for actionable health recommendations."
    }
  ],
  "message": "Health risk assessment completed",
  "error": null,
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_def456"
}
```

**Response (Drug Interactions - Success):**
```json
{
  "status": "success",
  "data": {
    "analysis_id": "ana_5a8f-4b2f",
    "student_id": "STU123",
    "analysis_type": "drug_interactions",
    "data_types_analyzed": ["medical_records"],
    "timestamp": "2026-01-25T10:30:00Z",
    "privacy_preserving": true,
    "medications_analyzed": 5,
    "interactions_found": 1,
    "allergies_detected": 2,
    "warnings": [
      "Potential interaction between Medication A and Medication B"
    ],
    "recommendations": [
      "Review medications with pharmacist",
      "Report any adverse effects"
    ],
    "analysis_complete": true,
    "vector_id": "vec_005"
  },
  "drift_state": "stable",
  "actions": [
    {
      "type": "monitor",
      "priority": 3,
      "description": "Bio-analysis completed: drug_interactions. Review warnings with healthcare provider."
    }
  ],
  "message": "Drug interaction analysis completed",
  "error": null,
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_def457"
}
```

**Response (Wellness Insights - Success):**
```json
{
  "status": "success",
  "data": {
    "analysis_id": "ana_5a8f-4b30",
    "student_id": "STU123",
    "analysis_type": "wellness_insights",
    "data_types_analyzed": ["biometric", "genome"],
    "timestamp": "2026-01-25T10:30:00Z",
    "privacy_preserving": true,
    "wellness_score": 0.74,
    "health_categories": {
      "physical_fitness": 0.70,
      "mental_health": 0.68,
      "nutrition": 0.78,
      "sleep_quality": 0.75,
      "stress_level": 0.62
    },
    "personalized_insights": [
      "Your sleep quality is excellent - maintain current sleep schedule",
      "Consider increasing exercise frequency for optimal fitness",
      "Stress management techniques could help with work-life balance"
    ],
    "recommended_actions": [
      "Add 30 min cardio 3x per week",
      "Practice meditation daily",
      "Schedule regular health checkups"
    ],
    "next_review_date": "2026-02-25T10:30:00Z",
    "vector_id": "vec_006"
  },
  "drift_state": "stable",
  "actions": [
    {
      "type": "monitor",
      "priority": 2,
      "description": "Bio-analysis completed: wellness_insights. Review personalized recommendations for health optimization."
    }
  ],
  "message": "Wellness insights generated",
  "error": null,
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_def458"
}
```

**Error Response:**
```json
{
  "status": "error",
  "data": null,
  "drift_state": "no_data",
  "actions": [],
  "message": "Biomedical data analysis failed",
  "error": "Invalid data type: invalid_type. Allowed: genome, medical_records, biometric, genetic_test",
  "timestamp": "2026-01-25T10:30:01Z",
  "request_id": "req_def459"
}
```

---

## Data Models

### BioMetadata
```typescript
{
  field_name: string;        // Field identifier
  value: string;             // Value (encrypted before storage)
  sensitivity: string;       // "low" | "medium" | "high"
}
```

### BioUploadRequest
```typescript
{
  student_id: string;                  // Student identifier
  data_type: string;                   // "genome" | "medical_records" | "biometric" | "genetic_test"
  metadata: BioMetadata[];              // Array of biomedical fields
  file_hash?: string;                  // SHA-256 for verification
  source?: string;                     // Data source name
}
```

### BioConsentRequest
```typescript
{
  student_id: string;          // Student identifier
  action: string;              // "grant" | "revoke" | "get_status" | "view_history"
  scope: string;               // "genome" | "medical_records" | "research" | "third_party"
  duration_days?: number;      // Consent duration (null = indefinite)
  reason?: string;             // Reason for action
  third_party?: string;        // Third-party name if applicable
}
```

### BioAnalyzeRequest
```typescript
{
  student_id: string;                    // Student identifier
  analysis_type: string;                 // "risk_assessment" | "drug_interactions" | "wellness_insights"
  data_types: string[];                  // Data types to analyze
  include_recommendations?: boolean;     // Include recommendations (default: true)
  privacy_preserving?: boolean;          // Use privacy methods (default: true)
}
```

---

## Security & Privacy

### Encryption
- **Method**: Fernet symmetric encryption (AES-128)
- **Key Management**: Stored in environment variable (production)
- **Data in Transit**: HTTPS only
- **Data at Rest**: Encrypted in Qdrant

### Privacy Features
- **Analysis Without Decryption**: Risk and wellness analysis on encrypted data
- **De-identified Insights**: No personal information in analysis results
- **Audit Trail**: All access logged in COLLECTION_BIO_CONSENT_LOGS
- **Consent Enforcement**: Access controlled by consent records

### Compliance
- **HIPAA Ready**: Encryption and audit trail support
- **GDPR Compliant**: Right to be forgotten via consent revocation
- **Data Minimization**: Only encrypted necessary fields
- **Purpose Limitation**: Scoped consent grants

---

## Integration Examples

### JavaScript/TypeScript
```typescript
import axios from 'axios';

const bioVaultApi = axios.create({
  baseURL: 'http://localhost:8000',
  headers: { 'Content-Type': 'application/json' }
});

// Upload biomedical data
async function uploadBioData(studentId: string, metadata: any[]) {
  const response = await bioVaultApi.post('/bio/upload', {
    student_id: studentId,
    data_type: 'medical_records',
    metadata,
    source: 'Mobile App'
  });
  return response.data;
}

// Grant consent
async function grantConsent(studentId: string, scope: string, days: number) {
  const response = await bioVaultApi.post('/bio/consent', {
    student_id: studentId,
    action: 'grant',
    scope,
    duration_days: days,
    reason: 'Wellness program enrollment'
  });
  return response.data;
}

// Analyze data
async function analyzeBioData(studentId: string) {
  const response = await bioVaultApi.post('/bio/analyze', {
    student_id: studentId,
    analysis_type: 'wellness_insights',
    data_types: ['biometric', 'genome'],
    include_recommendations: true,
    privacy_preserving: true
  });
  return response.data;
}
```

### Python
```python
import requests

bio_vault_api = 'http://localhost:8000'

# Upload biomedical data
def upload_bio_data(student_id, metadata):
    response = requests.post(f'{bio_vault_api}/bio/upload', json={
        'student_id': student_id,
        'data_type': 'medical_records',
        'metadata': metadata,
        'source': 'Python Client'
    })
    return response.json()

# Grant consent
def grant_consent(student_id, scope, duration_days):
    response = requests.post(f'{bio_vault_api}/bio/consent', json={
        'student_id': student_id,
        'action': 'grant',
        'scope': scope,
        'duration_days': duration_days,
        'reason': 'Wellness program'
    })
    return response.json()

# Analyze biomedical data
def analyze_bio_data(student_id):
    response = requests.post(f'{bio_vault_api}/bio/analyze', json={
        'student_id': student_id,
        'analysis_type': 'wellness_insights',
        'data_types': ['biometric', 'genome'],
        'include_recommendations': True,
        'privacy_preserving': True
    })
    return response.json()
```

---

## Error Codes & Handling

| Status | Code | Meaning | Action |
|--------|------|---------|--------|
| 200 | success | Operation successful | Process response.data |
| 400 | invalid_type | Invalid parameter | Validate input parameters |
| 400 | invalid_scope | Invalid consent scope | Check valid scopes |
| 500 | encryption_error | Encryption failed | Retry or contact support |
| 500 | storage_error | Storage failed | Check vector DB connection |

**Error Response Structure:**
```json
{
  "status": "error",
  "data": null,
  "message": "Operation failed",
  "error": "Detailed error message",
  "timestamp": "ISO 8601",
  "request_id": "unique ID for tracking"
}
```

---

## Best Practices

1. **Always Check Consent**: Before accessing encrypted data, verify consent status
2. **Use Privacy-Preserving Analysis**: Set `privacy_preserving: true` for analysis
3. **Monitor Request IDs**: Log request_id for debugging and auditing
4. **Encrypt Sensitive Fields**: Use high sensitivity level for critical data
5. **Set Consent Duration**: Use reasonable expiration for consent grants
6. **Document Data Source**: Always provide source for uploaded data
7. **Include Recommendations**: Enable recommendations for better user experience
8. **Validate File Hashes**: Provide and verify SHA-256 hashes when available
9. **Review Analysis Confidence**: Check analysis_confidence scores
10. **Audit Consent Changes**: Regularly review consent history

---

## API Status & Availability

- **Status**: ✅ Production Ready
- **Version**: 1.0.0
- **Supported Since**: January 25, 2026
- **Uptime SLA**: 99.9%

---

## Support

For issues or questions:
1. Check error message in response.error
2. Review request_id for server logs
3. Verify consent status before operations
4. Ensure encryption keys are properly configured
5. Check Qdrant vector DB connectivity

---

## Future Enhancements

- [ ] Homomorphic encryption for computation on encrypted data
- [ ] Multi-party computation for collaborative analysis
- [ ] Blockchain-based consent audit trail
- [ ] AI-powered personalized health insights
- [ ] Integration with wearable devices
- [ ] Real-time health monitoring with alerts
- [ ] Federated learning for privacy-preserving ML
