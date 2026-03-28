# Frontend Integration Guide - Unified Response Schema

## Overview

This guide helps frontend developers integrate with the new unified response schema used by all 18 backend endpoints.

## Key Changes from Old API

### Old Response (Before)
Each endpoint had its own response structure:

```javascript
// /chat endpoint
{ reply, sentiment, urls, message_id }

// /phq9 endpoint  
{ totalScore, severity, driftState, recommendation, vector_id }

// /drift endpoint
{ timestamp, overall_drift_score, overall_status, alert_level, recommendations }
```

### New Response (After)
All endpoints return the same wrapper:

```javascript
{
  status: "success|partial|error|pending",
  data: { /* endpoint-specific data */ },
  drift_state: "stable|drifting|critical|no_data",
  actions: [ /* action recommendations */ ],
  message: "Human-readable message",
  error: null,
  timestamp: "ISO 8601",
  request_id: "unique ID",
  version: "1.0.0"
}
```

## Data Access Patterns

### Old Way
```javascript
const chat = await fetch('/api/chat', { method: 'POST', body: ... });
const { reply, sentiment } = await chat.json();
// Access data directly from response
console.log(reply, sentiment);
```

### New Way
```javascript
const chat = await fetch('/api/chat', { method: 'POST', body: ... });
const response = await chat.json();

// Check status first
if (response.status === 'error') {
  console.error('Error:', response.error);
} else {
  // Access data from response.data
  console.log(response.data.reply, response.data.sentiment);
  console.log('Drift state:', response.drift_state);
  console.log('Actions:', response.actions);
}
```

## API Service Implementation

### TypeScript Service Class

```typescript
import axios, { AxiosInstance } from 'axios';

interface UnifiedResponse<T = any> {
  status: 'success' | 'partial' | 'error' | 'pending';
  data: T | null;
  drift_state: 'stable' | 'drifting' | 'critical' | 'no_data';
  actions: Action[];
  message: string;
  error: string | null;
  timestamp: string;
  request_id: string;
  version: string;
}

interface Action {
  type: 'none' | 'monitor' | 'intervene' | 'refer' | 'emergency';
  priority: number;
  description: string;
  target?: string;
  details?: Record<string, any>;
}

class ApiService {
  private client: AxiosInstance;

  constructor(baseURL: string = 'http://localhost:8000') {
    this.client = axios.create({
      baseURL,
      headers: {
        'Content-Type': 'application/json'
      }
    });
  }

  // Chat endpoint
  async chat(message: string, sessionId?: string): Promise<UnifiedResponse> {
    try {
      const response = await this.client.post('/chat', {
        message,
        session_id: sessionId
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // PHQ-9 endpoint
  async submitPHQ9(scores: number[], studentId?: string): Promise<UnifiedResponse> {
    try {
      const response = await this.client.post('/phq9', {
        scores,
        student_id: studentId
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Drift analysis
  async analyzeDrift(studentId?: string): Promise<UnifiedResponse> {
    try {
      const response = await this.client.post('/drift', {
        student_id: studentId
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Memory query
  async queryMemory(query: string, limit: number = 5): Promise<UnifiedResponse> {
    try {
      const response = await this.client.post('/memory/query', {
        query,
        limit
      });
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  // Studio feed
  async getStudioFeed(mood?: string): Promise<UnifiedResponse> {
    try {
      const response = await this.client.post('/studio', { mood });
      return response.data;
    } catch (error) {
      throw this.handleError(error);
    }
  }

  private handleError(error: any) {
    if (error.response?.data?.error) {
      return new Error(error.response.data.error);
    }
    return error;
  }

  // Helper: Check if critical
  isCritical(response: UnifiedResponse): boolean {
    return response.drift_state === 'critical';
  }

  // Helper: Get all emergency actions
  getEmergencyActions(response: UnifiedResponse): Action[] {
    return response.actions.filter(a => a.type === 'emergency');
  }
}

export default ApiService;
```

## Component Integration Examples

### Chat Component
```typescript
import { useState } from 'react';
import ApiService from './services/ApiService';

interface ChatComponentProps {
  onCriticalState: (actions: Action[]) => void;
}

export const ChatComponent = ({ onCriticalState }: ChatComponentProps) => {
  const [message, setMessage] = useState('');
  const api = new ApiService();

  const handleSendMessage = async () => {
    try {
      const response = await api.chat(message);

      if (response.status === 'error') {
        console.error('Chat error:', response.error);
        // Show error UI
        return;
      }

      // Display AI reply
      console.log('AI Reply:', response.data.reply);
      
      // Check drift state
      if (response.drift_state === 'critical') {
        onCriticalState(response.actions);
      }

      // Display sentiment indicator
      const sentimentEmoji = response.data.sentiment < -0.3 ? '😟' : '😊';
      console.log(`Sentiment: ${sentimentEmoji}`);

      // Log for tracking
      console.log(`Request ID: ${response.request_id}`);
    } catch (error) {
      console.error('Request failed:', error);
    }
  };

  return (
    <div>
      <input 
        value={message} 
        onChange={(e) => setMessage(e.target.value)} 
      />
      <button onClick={handleSendMessage}>Send</button>
    </div>
  );
};
```

### PHQ-9 Assessment Component
```typescript
import { useState } from 'react';
import ApiService from './services/ApiService';

export const PHQ9Component = () => {
  const [scores, setScores] = useState<number[]>(Array(9).fill(0));
  const api = new ApiService();

  const handleSubmit = async () => {
    try {
      const response = await api.submitPHQ9(scores);

      if (response.status === 'error') {
        alert(`Error: ${response.error}`);
        return;
      }

      // Display results
      console.log(`Total Score: ${response.data.total_score}`);
      console.log(`Severity: ${response.data.severity}`);

      // Handle recommendations
      response.data.recommendations.forEach(rec => {
        console.log(`Recommendation: ${rec}`);
      });

      // Check if critical
      if (response.drift_state === 'critical') {
        // Show crisis alert
        showCrisisAlert({
          message: response.message,
          actions: response.actions
        });
      }

      // Display drift state with UI
      displayDriftState(response.drift_state);

    } catch (error) {
      console.error('PHQ-9 submission failed:', error);
    }
  };

  return (
    <div>
      {/* PHQ-9 questions UI */}
      <button onClick={handleSubmit}>Submit Assessment</button>
    </div>
  );
};
```

### Drift Monitoring Dashboard
```typescript
import { useEffect, useState } from 'react';
import ApiService from './services/ApiService';

export const DriftDashboard = ({ studentId }: { studentId: string }) => {
  const [driftData, setDriftData] = useState(null);
  const [alerts, setAlerts] = useState<Action[]>([]);
  const api = new ApiService();

  useEffect(() => {
    const checkDrift = async () => {
      try {
        const response = await api.analyzeDrift(studentId);

        if (response.status === 'success') {
          setDriftData(response.data);
          setAlerts(response.actions);

          // Color code based on drift state
          const alertColor = 
            response.drift_state === 'critical' ? 'red' :
            response.drift_state === 'drifting' ? 'yellow' :
            'green';
          
          console.log(`Alert level: ${alertColor}`);
        }
      } catch (error) {
        console.error('Drift check failed:', error);
      }
    };

    const interval = setInterval(checkDrift, 300000); // Check every 5 minutes
    return () => clearInterval(interval);
  }, [studentId]);

  return (
    <div>
      <h2>Mental Health Status</h2>
      {driftData && (
        <div>
          <p>Drift Score: {driftData.overall_drift_score.toFixed(2)}</p>
          <div>
            {alerts.map((action, idx) => (
              <div key={idx} className={`alert alert-${action.type}`}>
                <strong>{action.type.toUpperCase()}</strong>
                <p>{action.description}</p>
              </div>
            ))}
          </div>
        </div>
      )}
    </div>
  );
};
```

### Error Handling Utilities
```typescript
interface ResponseHandler {
  onSuccess(data: any): void;
  onError(error: string): void;
  onCritical(actions: Action[]): void;
}

export const handleUnifiedResponse = (
  response: UnifiedResponse,
  handlers: Partial<ResponseHandler>
) => {
  // Log for debugging
  console.debug(`Response ID: ${response.request_id}`, response.timestamp);

  // Status-based handling
  switch (response.status) {
    case 'error':
      handlers.onError?.(response.error || 'Unknown error');
      break;
    case 'partial':
      console.warn('Partial response:', response.error);
      handlers.onSuccess?.(response.data);
      break;
    case 'success':
    case 'pending':
      handlers.onSuccess?.(response.data);
      break;
  }

  // Drift-based handling
  if (response.drift_state === 'critical') {
    handlers.onCritical?.(response.actions);
  }
};
```

## Migration Checklist

- [ ] Update API service to use new response wrapper
- [ ] Update all component data access to use `response.data`
- [ ] Add status checking before accessing data
- [ ] Add drift_state UI indicators
- [ ] Implement action recommendation display
- [ ] Add crisis protocol for critical state
- [ ] Update error handling
- [ ] Add request ID to logging
- [ ] Test all endpoints with new schema
- [ ] Update error messages and user feedback
- [ ] Test offline handling and retries
- [ ] Update API documentation in component comments

## Common Patterns

### Pattern: Safe Data Access
```typescript
const response = await api.chat(message);
const reply = response.status === 'success' ? response.data?.reply : null;
```

### Pattern: Error Handling with Logging
```typescript
try {
  const response = await api.submitPHQ9(scores);
  if (response.status === 'error') {
    console.error(`[${response.request_id}] ${response.error}`);
  }
} catch (error) {
  console.error('Request failed', error);
}
```

### Pattern: Action-Based UI
```typescript
response.actions.forEach(action => {
  const uiComponent = {
    'emergency': <CrisisAlert action={action} />,
    'refer': <ReferralWidget action={action} />,
    'intervene': <CounselorChat action={action} />,
    'monitor': <SelfMonitoring action={action} />
  }[action.type];
  
  renderUIComponent(uiComponent);
});
```

### Pattern: Drift State UI
```typescript
const driftStyles = {
  'critical': { color: 'red', icon: '🚨', label: 'Crisis' },
  'drifting': { color: 'orange', icon: '⚠️', label: 'Warning' },
  'stable': { color: 'green', icon: '✓', label: 'Good' },
  'no_data': { color: 'gray', icon: '?', label: 'Unknown' }
};

const style = driftStyles[response.drift_state];
```

## Testing Integration

```typescript
// Mock response for testing
const mockSuccessResponse: UnifiedResponse = {
  status: 'success',
  data: { reply: 'Test reply', sentiment: 0.5 },
  drift_state: 'stable',
  actions: [],
  message: 'Success',
  error: null,
  timestamp: new Date().toISOString(),
  request_id: 'test_123',
  version: '1.0.0'
};

// Test component with mock
jest.mock('./services/ApiService', () => ({
  chat: jest.fn().mockResolvedValue(mockSuccessResponse)
}));
```

## Debugging Tips

1. **Enable logging**: Add console logs at API layer to see all requests/responses
2. **Check request ID**: Always include `response.request_id` in error reports
3. **Monitor drift state**: Watch for state changes in development tools
4. **Test error cases**: Deliberately send invalid data to test error handling
5. **Check timestamps**: Ensure response times are reasonable
6. **Validate action types**: Ensure action.type matches expected values

## Support & Documentation

- See `UNIFIED_RESPONSE_REFACTORING.md` for backend details
- See `RESPONSE_SCHEMA_QUICK_REFERENCE.md` for quick lookup
- Contact backend team for endpoint-specific questions
- Check Swagger/OpenAPI docs at `/docs`
