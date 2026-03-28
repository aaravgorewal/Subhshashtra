# 🤖 MindSet-X MAS Backend

Multi-Agent System (MAS) backend for wellness and mental health management.

## 📁 Directory Structure

```
backend/
├── agents/
│   ├── __init__.py           # Agents package
│   ├── orchestrator.py        # Master orchestrator agent
│   ├── strategist.py          # Strategy development agent
│   ├── archivist.py           # Knowledge management agent
│   ├── auditor.py             # Quality & compliance agent
│   └── safebio.py             # Biometric data protection agent
├── qdrant_client.py           # Qdrant Cloud vector DB client
├── embedding.py               # Text embedding service
├── schemas.py                 # Data models (Pydantic)
├── main.py                    # FastAPI application
└── README.md                  # This file
```

## 🎯 Features

### 5 Specialized Agents

1. **🎯 Orchestrator** - Coordinates all agents and manages workflow
2. **🧠 Strategist** - Develops strategies and recommendations
3. **📚 Archivist** - Manages knowledge and historical data
4. **🔍 Auditor** - Monitors quality and compliance
5. **🔐 SafeBio** - Protects biometric data and consent

### Cloud Integration

- ✅ **Qdrant Cloud** - Vector database (GCP us-east4-0)
- ✅ **Embeddings** - Sentence transformers (384 dimensions)
- ✅ **FastAPI** - Modern async web framework
- ✅ **CORS** - Cross-origin resource sharing

### Features

- 🔄 Multi-agent orchestration
- 📊 Vector similarity search
- 🔐 Biometric data protection
- ✅ Quality auditing
- 📝 Knowledge management
- 🛡️ Compliance tracking

## 🚀 Quick Start

### Installation

```bash
# Navigate to backend directory
cd backend

# Install dependencies
pip install fastapi uvicorn qdrant-client sentence-transformers pydantic
```

### Running the Server

```bash
# Start the backend
python main.py

# Or with uvicorn
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

The API will be available at: **http://localhost:8000**

### API Documentation

Access interactive API docs at: **http://localhost:8000/docs**

## 📡 API Endpoints

### Health & Status

```
GET  /health              - Health check
GET  /status              - Detailed system status
```

### Embedding Service

```
POST /embed               - Convert text to vector
```

**Request:**
```json
{
  "text": "Your text here",
  "model": "all-MiniLM-L6-v2"
}
```

### Vector Store Operations

```
POST /collections         - List all collections
POST /search              - Search similar vectors
POST /upsert              - Insert/update vectors
```

### MAS Orchestration

```
POST /mas/execute         - Execute full MAS workflow
```

**Request:**
```json
{
  "user_id": "user123",
  "session_id": "session456",
  "query": "Help me manage stress",
  "context": {},
  "agents": ["strategist", "archivist", "auditor"]
}
```

### Individual Agent Endpoints

```
POST /strategist/analyze  - Run strategist agent
POST /archivist/retrieve  - Run archivist agent
POST /auditor/audit       - Run auditor agent
POST /safebio/verify      - Run SafeBio agent
```

## 🏗️ Agent Architecture

### Orchestrator Agent

Coordinates all other agents and manages execution flow.

```python
from agents.orchestrator import OrchestratorAgent

orchestrator = OrchestratorAgent()
response = await orchestrator.execute(request)
```

### Strategist Agent

Develops strategies and recommendations.

```python
from agents.strategist import StrategistAgent

strategist = StrategistAgent()
result = await strategist.analyze(query, context)
```

### Archivist Agent

Manages knowledge and retrieves historical information.

```python
from agents.archivist import ArchivistAgent

archivist = ArchivistAgent()
knowledge = await archivist.retrieve(query, context)
```

### Auditor Agent

Monitors quality and ensures compliance.

```python
from agents.auditor import AuditorAgent

auditor = AuditorAgent()
audit_result = await auditor.audit(data)
```

### SafeBio Agent

Protects biometric data and manages consent.

```python
from agents.safebio import SafeBioAgent

safebio = SafeBioAgent()
consent = await safebio.verify_consent(user_id)
```

## 🔗 Data Flow

```
FastAPI Request
    ↓
Orchestrator Agent
    ├─→ Strategist (develop strategy)
    ├─→ Archivist (retrieve knowledge)
    ├─→ Auditor (verify quality)
    └─→ SafeBio (check consent)
    ↓
Qdrant Cloud (vector database)
    ├─ Strategies collection
    ├─ Knowledge archive
    ├─ Audit logs
    └─ Biometric data
    ↓
Response to Client
```

## 📊 Collections

The following collections are managed automatically:

| Collection | Purpose | Size |
|-----------|---------|------|
| `strategies` | Developed strategies | 384 vectors |
| `knowledge_archive` | Historical knowledge | 384 vectors |
| `audit_logs` | Audit records | 384 vectors |
| `bio_consent` | Consent records | 384 vectors |
| `bio_protected_data` | Protected biometric data | 384 vectors |
| `bio_access_logs` | Data access logs | 384 vectors |
| `orchestration_events` | Orchestration records | 384 vectors |
| `mas_results` | MAS execution results | 384 vectors |

## 🔐 Security Features

### Biometric Data Protection

- ✅ Consent verification before access
- ✅ Data anonymization
- ✅ Access logging
- ✅ Compliance checking
- ✅ Privacy enforcement

### Audit Trail

- ✅ All operations logged
- ✅ Tamper detection
- ✅ Access tracking
- ✅ Compliance reporting

## 📈 Performance

### Expected Performance

| Operation | Latency |
|-----------|---------|
| Health check | <100ms |
| Text embedding | 100-200ms |
| Vector search | 50-200ms |
| MAS execution | 500-2000ms |

### Scaling

- ✅ Async/await for concurrency
- ✅ Connection pooling
- ✅ Batch operations
- ✅ Load balancing ready

## 🧪 Testing

### Manual Testing

```bash
# Test health
curl http://localhost:8000/health

# Test embedding
curl -X POST http://localhost:8000/embed \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello world"}'

# Test MAS execution
curl -X POST http://localhost:8000/mas/execute \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": "user1",
    "session_id": "sess1",
    "query": "Help me"
  }'
```

### Using FastAPI Docs

Visit: **http://localhost:8000/docs**

- Interactive API testing
- Request/response examples
- Parameter validation
- Error handling

## 🐛 Troubleshooting

### Connection Issues

**Problem:** `Connection refused to Qdrant Cloud`

**Solution:**
1. Check internet connection
2. Verify Qdrant Cloud credentials in `qdrant_client.py`
3. Ensure API key is valid

### Import Errors

**Problem:** `ModuleNotFoundError`

**Solution:**
```bash
# Install all dependencies
pip install -r requirements.txt
```

### Embedding Errors

**Problem:** `Model not loaded`

**Solution:**
```bash
# Install sentence transformers
pip install sentence-transformers
```

## 📚 Documentation

- **Qdrant Cloud Setup:** See `../backend\ copy/QDRANT_CLOUD_INTEGRATION.md`
- **API Reference:** Available at `/docs` endpoint
- **Agent Details:** See individual agent files
- **Data Schemas:** See `schemas.py`

## 🔄 Development

### Adding New Agents

1. Create `agents/mynewagent.py`
2. Inherit from agent base pattern
3. Implement required methods
4. Add to `main.py` initialization
5. Add endpoints for new agent

### Example Agent Template

```python
from typing import Dict, Any
from datetime import datetime
from ..schemas import AgentType
from ..qdrant_client import get_qdrant_client
from ..embedding import get_embedding_service

class MyAgent:
    def __init__(self):
        self.name = "MyAgent"
        self.qdrant = get_qdrant_client()
        self.embedding = get_embedding_service()
    
    async def execute(self, data: Dict[str, Any]) -> Dict[str, Any]:
        # Implementation here
        return {"status": "success"}
```

## 📦 Dependencies

```
fastapi==0.128.0
uvicorn==0.40.0
qdrant-client==1.16.2
sentence-transformers==2.2.2
pydantic==2.0.0
numpy==1.24.0
python-dotenv==1.2.1
```

Install all with:
```bash
pip install -r requirements.txt
```

## 🎯 Next Steps

1. ✅ Start the server: `python main.py`
2. ✅ Test endpoints: `http://localhost:8000/docs`
3. ✅ Execute MAS workflow: `POST /mas/execute`
4. ✅ Monitor logs for debug info
5. ✅ Integrate with frontend

## 📞 Support

- **API Docs:** http://localhost:8000/docs
- **Health Check:** http://localhost:8000/health
- **Logs:** Check console output for details
- **Qdrant:** https://qdrant.tech/documentation/

## 📄 License

MindSet-X Project

## 🎉 Ready to Build!

Your MAS backend is fully functional and cloud-connected. Start building amazing wellness solutions! 🚀

---

**Status:** ✅ Production Ready  
**Version:** 1.0.0  
**Last Updated:** January 25, 2026
