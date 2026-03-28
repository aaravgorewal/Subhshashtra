# SafeBio Vault - Frontend Integration Guide

## Overview

This guide explains how to integrate SafeBio Vault APIs into the MindSet X frontend for:
- Uploading encrypted biomedical data
- Managing consent for data access
- Displaying privacy-preserving health insights

## Architecture

```
Frontend (React/TypeScript)
        ↓
SafeBio Service Layer (geminiService.ts style)
        ↓
Backend APIs (/bio/upload, /bio/consent, /bio/analyze)
        ↓
Encryption & Storage (Fernet + Qdrant)
```

## Step 1: Create SafeBio Service

Create `services/safebioService.ts`:

```typescript
import axios, { AxiosError } from 'axios';

// Types
export interface BioMetadata {
  field_name: string;
  value: string;
  sensitivity: 'low' | 'medium' | 'high';
}

export interface BioUploadRequest {
  student_id: string;
  data_type: 'genome' | 'medical_records' | 'biometric' | 'genetic_test';
  metadata: BioMetadata[];
  file_hash?: string;
  source?: string;
}

export interface BioConsentRequest {
  student_id: string;
  action: 'grant' | 'revoke' | 'get_status' | 'view_history';
  scope: 'genome' | 'medical_records' | 'research' | 'third_party';
  duration_days?: number;
  reason?: string;
  third_party?: string;
}

export interface BioAnalyzeRequest {
  student_id: string;
  analysis_type: 'risk_assessment' | 'drug_interactions' | 'wellness_insights';
  data_types: string[];
  include_recommendations?: boolean;
  privacy_preserving?: boolean;
}

export interface UnifiedResponse<T> {
  status: 'success' | 'error';
  data: T | null;
  drift_state: string;
  actions: any[];
  message: string;
  error: string | null;
  timestamp: string;
  request_id: string;
}

// API Client
const API_BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000';

const client = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Error handler
const handleError = (error: AxiosError) => {
  console.error('SafeBio API Error:', error.response?.data || error.message);
  throw error;
};

// Safe BioVault Service
export const safebioService = {
  // Upload biomedical data
  async uploadBioData(request: BioUploadRequest): Promise<UnifiedResponse<any>> {
    try {
      const response = await client.post('/bio/upload', request);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },

  // Manage consent
  async manageConsent(request: BioConsentRequest): Promise<UnifiedResponse<any>> {
    try {
      const response = await client.post('/bio/consent', request);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },

  // Analyze biomedical data
  async analyzeBioData(request: BioAnalyzeRequest): Promise<UnifiedResponse<any>> {
    try {
      const response = await client.post('/bio/analyze', request);
      return response.data;
    } catch (error) {
      handleError(error as AxiosError);
      throw error;
    }
  },

  // Helper: Grant consent
  async grantConsent(studentId: string, scope: string, days: number = 365): Promise<UnifiedResponse<any>> {
    return this.manageConsent({
      student_id: studentId,
      action: 'grant',
      scope: scope as 'genome' | 'medical_records' | 'research' | 'third_party',
      duration_days: days,
      reason: 'Wellness program enrollment',
    });
  },

  // Helper: Revoke consent
  async revokeConsent(studentId: string, scope: string, reason: string): Promise<UnifiedResponse<any>> {
    return this.manageConsent({
      student_id: studentId,
      action: 'revoke',
      scope: scope as 'genome' | 'medical_records' | 'research' | 'third_party',
      reason,
    });
  },

  // Helper: Check consent status
  async checkConsentStatus(studentId: string, scope: string): Promise<UnifiedResponse<any>> {
    return this.manageConsent({
      student_id: studentId,
      action: 'get_status',
      scope: scope as 'genome' | 'medical_records' | 'research' | 'third_party',
    });
  },

  // Helper: Get wellness insights
  async getWellnessInsights(studentId: string): Promise<UnifiedResponse<any>> {
    return this.analyzeBioData({
      student_id: studentId,
      analysis_type: 'wellness_insights',
      data_types: ['biometric', 'genome'],
      include_recommendations: true,
      privacy_preserving: true,
    });
  },

  // Helper: Get health risks
  async getHealthRisks(studentId: string): Promise<UnifiedResponse<any>> {
    return this.analyzeBioData({
      student_id: studentId,
      analysis_type: 'risk_assessment',
      data_types: ['genome', 'medical_records', 'biometric'],
      include_recommendations: true,
      privacy_preserving: true,
    });
  },
};

export default safebioService;
```

## Step 2: Create SafeBio Components

### Upload Component

`components/SafeBioUpload.tsx`:

```typescript
import React, { useState } from 'react';
import safebioService, { BioMetadata } from '../services/safebioService';

export const SafeBioUpload: React.FC<{ studentId: string }> = ({ studentId }) => {
  const [dataType, setDataType] = useState<'genome' | 'medical_records' | 'biometric' | 'genetic_test'>('medical_records');
  const [fields, setFields] = useState<BioMetadata[]>([]);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');

  const handleAddField = () => {
    setFields([
      ...fields,
      { field_name: '', value: '', sensitivity: 'high' },
    ]);
  };

  const handleFieldChange = (index: number, key: keyof BioMetadata, value: string) => {
    const updated = [...fields];
    updated[index] = { ...updated[index], [key]: value };
    setFields(updated);
  };

  const handleUpload = async () => {
    setLoading(true);
    try {
      const response = await safebioService.uploadBioData({
        student_id: studentId,
        data_type: dataType,
        metadata: fields,
        source: 'MindSet X App',
      });

      if (response.status === 'success') {
        setMessage(`✅ ${response.message}`);
        setFields([]);
      } else {
        setMessage(`❌ ${response.error}`);
      }
    } catch (error) {
      setMessage('❌ Upload failed');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="safebio-upload">
      <h3>Upload Biomedical Data</h3>

      <div className="form-group">
        <label>Data Type:</label>
        <select value={dataType} onChange={(e) => setDataType(e.target.value as any)}>
          <option value="medical_records">Medical Records</option>
          <option value="genome">Genome</option>
          <option value="biometric">Biometric</option>
          <option value="genetic_test">Genetic Test</option>
        </select>
      </div>

      <div className="metadata-fields">
        <h4>Metadata Fields</h4>
        {fields.map((field, idx) => (
          <div key={idx} className="field-row">
            <input
              type="text"
              placeholder="Field name"
              value={field.field_name}
              onChange={(e) => handleFieldChange(idx, 'field_name', e.target.value)}
            />
            <input
              type="text"
              placeholder="Value (will be encrypted)"
              value={field.value}
              onChange={(e) => handleFieldChange(idx, 'value', e.target.value)}
            />
            <select
              value={field.sensitivity}
              onChange={(e) => handleFieldChange(idx, 'sensitivity', e.target.value)}
            >
              <option value="low">Low</option>
              <option value="medium">Medium</option>
              <option value="high">High</option>
            </select>
          </div>
        ))}
      </div>

      <button onClick={handleAddField} disabled={loading}>
        + Add Field
      </button>

      <button onClick={handleUpload} disabled={loading || fields.length === 0}>
        {loading ? 'Uploading...' : 'Upload'}
      </button>

      {message && <p className="message">{message}</p>}
    </div>
  );
};
```

### Consent Component

`components/SafeBioConsent.tsx`:

```typescript
import React, { useState } from 'react';
import safebioService from '../services/safebioService';

export const SafeBioConsent: React.FC<{ studentId: string }> = ({ studentId }) => {
  const [scope, setScope] = useState<'genome' | 'medical_records' | 'research' | 'third_party'>('medical_records');
  const [action, setAction] = useState<'grant' | 'revoke'>('grant');
  const [duration, setDuration] = useState(365);
  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState('');
  const [status, setStatus] = useState<any>(null);

  const handleAction = async () => {
    setLoading(true);
    try {
      let response;
      if (action === 'grant') {
        response = await safebioService.grantConsent(studentId, scope, duration);
      } else {
        response = await safebioService.revokeConsent(studentId, scope, 'User request');
      }

      if (response.status === 'success') {
        setMessage(`✅ ${response.message}`);
        setStatus(response.data);
      } else {
        setMessage(`❌ ${response.error}`);
      }
    } catch (error) {
      setMessage('❌ Consent operation failed');
      console.error(error);
    } finally {
      setLoading(false);
    }
  };

  const handleCheckStatus = async () => {
    setLoading(true);
    try {
      const response = await safebioService.checkConsentStatus(studentId, scope);
      if (response.status === 'success') {
        setStatus(response.data);
        setMessage('✅ Consent status retrieved');
      } else {
        setMessage(`❌ ${response.error}`);
      }
    } catch (error) {
      setMessage('❌ Failed to check status');
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="safebio-consent">
      <h3>Manage Consent</h3>

      <div className="form-group">
        <label>Scope:</label>
        <select value={scope} onChange={(e) => setScope(e.target.value as any)}>
          <option value="genome">Genome</option>
          <option value="medical_records">Medical Records</option>
          <option value="research">Research</option>
          <option value="third_party">Third Party</option>
        </select>
      </div>

      <div className="form-group">
        <label>Action:</label>
        <select value={action} onChange={(e) => setAction(e.target.value as any)}>
          <option value="grant">Grant</option>
          <option value="revoke">Revoke</option>
        </select>
      </div>

      {action === 'grant' && (
        <div className="form-group">
          <label>Duration (days):</label>
          <input
            type="number"
            value={duration}
            onChange={(e) => setDuration(parseInt(e.target.value))}
            min="1"
            max="3650"
          />
        </div>
      )}

      <button onClick={handleAction} disabled={loading}>
        {loading ? 'Processing...' : 'Confirm'}
      </button>

      <button onClick={handleCheckStatus} disabled={loading}>
        Check Status
      </button>

      {message && <p className="message">{message}</p>}

      {status && (
        <div className="status-display">
          <pre>{JSON.stringify(status, null, 2)}</pre>
        </div>
      )}
    </div>
  );
};
```

### Wellness Insights Component

`components/SafeBioInsights.tsx`:

```typescript
import React, { useState, useEffect } from 'react';
import safebioService from '../services/safebioService';

export const SafeBioInsights: React.FC<{ studentId: string }> = ({ studentId }) => {
  const [insights, setInsights] = useState<any>(null);
  const [risks, setRisks] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    loadInsights();
  }, [studentId]);

  const loadInsights = async () => {
    setLoading(true);
    try {
      // Get wellness insights
      const insightsResponse = await safebioService.getWellnessInsights(studentId);
      if (insightsResponse.status === 'success') {
        setInsights(insightsResponse.data);
      }

      // Get health risks
      const risksResponse = await safebioService.getHealthRisks(studentId);
      if (risksResponse.status === 'success') {
        setRisks(risksResponse.data);
      }
    } catch (err) {
      setError('Failed to load insights');
      console.error(err);
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <div>Loading insights...</div>;
  if (error) return <div className="error">{error}</div>;

  return (
    <div className="safebio-insights">
      <h3>Health Insights</h3>

      {insights && (
        <div className="wellness-section">
          <h4>Wellness Score: {(insights.wellness_score * 100).toFixed(1)}%</h4>
          <div className="health-categories">
            {Object.entries(insights.health_categories || {}).map(([category, score]: any) => (
              <div key={category} className="category">
                <span>{category}</span>
                <div className="progress-bar">
                  <div style={{ width: `${score * 100}%` }} className="progress" />
                </div>
                <span>{(score * 100).toFixed(0)}%</span>
              </div>
            ))}
          </div>
          <div className="recommendations">
            <h5>Personalized Insights:</h5>
            <ul>
              {(insights.personalized_insights || []).map((insight: string, idx: number) => (
                <li key={idx}>{insight}</li>
              ))}
            </ul>
          </div>
        </div>
      )}

      {risks && (
        <div className="risk-section">
          <h4>Health Risks</h4>
          <div className="risk-scores">
            {risks.risk_scores && Object.entries(risks.risk_scores).map(([risk, score]: any) => (
              <div key={risk} className={`risk ${score > 0.5 ? 'high' : 'normal'}`}>
                <span>{risk}</span>
                <span className="score">{(score * 100).toFixed(0)}%</span>
              </div>
            ))}
          </div>
        </div>
      )}

      <button onClick={loadInsights} disabled={loading}>
        Refresh
      </button>
    </div>
  );
};
```

## Step 3: Integrate into App

Update `App.tsx`:

```typescript
import { SafeBioUpload } from './components/SafeBioUpload';
import { SafeBioConsent } from './components/SafeBioConsent';
import { SafeBioInsights } from './components/SafeBioInsights';

export const App = () => {
  const studentId = 'STU123'; // From auth context

  return (
    <div className="app">
      <SafeBioInsights studentId={studentId} />
      <SafeBioConsent studentId={studentId} />
      <SafeBioUpload studentId={studentId} />
    </div>
  );
};
```

## Step 4: Add Styling

`styles/safebio.css`:

```css
.safebio-insights,
.safebio-consent,
.safebio-upload {
  padding: 20px;
  border: 1px solid #e0e0e0;
  border-radius: 8px;
  margin-bottom: 20px;
}

.health-categories {
  display: grid;
  gap: 15px;
  margin: 15px 0;
}

.category {
  display: flex;
  align-items: center;
  gap: 10px;
}

.progress-bar {
  flex: 1;
  height: 8px;
  background: #f0f0f0;
  border-radius: 4px;
  overflow: hidden;
}

.progress {
  height: 100%;
  background: linear-gradient(90deg, #4caf50, #2196f3);
  transition: width 0.3s;
}

.risk {
  padding: 10px;
  border-radius: 4px;
  margin-bottom: 10px;
  display: flex;
  justify-content: space-between;
}

.risk.high {
  background: #ffebee;
  color: #c62828;
}

.risk.normal {
  background: #f1f8e9;
  color: #558b2f;
}

.metadata-fields {
  margin: 15px 0;
}

.field-row {
  display: flex;
  gap: 10px;
  margin-bottom: 10px;
}

.field-row input,
.field-row select {
  flex: 1;
  padding: 8px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  font-weight: 500;
}

.message {
  margin-top: 10px;
  padding: 10px;
  border-radius: 4px;
}

.message:contains('✅') {
  background: #e8f5e9;
  color: #2e7d32;
}

button {
  padding: 10px 20px;
  background: #2196f3;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  margin-right: 10px;
}

button:disabled {
  background: #ccc;
  cursor: not-allowed;
}
```

## Step 5: Environment Configuration

Create `.env`:

```bash
REACT_APP_API_URL=http://localhost:8000
REACT_APP_STUDENT_ID=STU123
```

## Testing

```bash
# 1. Start backend
cd backend
python main.py

# 2. Start frontend
cd frontend
npm start

# 3. Test flow:
# - Upload biomedical data
# - Grant consent
# - View health insights
```

## Error Handling

All components should handle:
- Network errors
- Validation errors
- Encryption errors
- Storage errors

```typescript
const handleError = (response: UnifiedResponse<any>) => {
  if (response.status === 'error') {
    console.error(response.error);
    // Show error to user
  }
};
```

## Performance Optimization

- Cache analysis results (valid 24 hours)
- Lazy load wellness insights
- Batch metadata uploads
- Use React.memo for insight components

## Accessibility

- Add ARIA labels to forms
- Use semantic HTML
- Ensure color contrast for risk scores
- Keyboard navigation support

## Security Considerations

✅ Validate all inputs  
✅ Use HTTPS in production  
✅ Never log sensitive data  
✅ Always verify response.status  
✅ Implement request_id logging  

## Next Steps

1. Review this integration guide
2. Implement SafeBio service layer
3. Create UI components
4. Add error handling
5. Test with backend
6. Deploy to production
