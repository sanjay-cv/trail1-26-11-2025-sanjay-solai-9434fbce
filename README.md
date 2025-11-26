# SalesIQ

SalesIQ is a next-generation sales automation platform for B2B teams, orchestrating AI agents and human-in-the-loop workflows over a knowledge graph. It automates lead qualification, opportunity management, proposal generation, ROI modeling, and compliance, while ensuring auditability and seamless escalation.

## Features
- Agentic lead qualification, scheduling, FAQ, proposal, follow-up, ROI, and compliance agents
- Human-in-the-loop guardrails and escalation
- Neo4j-based ontology-driven knowledge graph
- FastAPI backend with RBAC, OAuth2, and audit logging
- Next.js frontend with role-based UI, agent/human action visibility, and accessibility
- Integration-ready with CRM, pricing, and product catalog APIs
- SOC2/ISO-ready security, kill switch, and consent controls

## Getting Started

### Backend
1. Create a Python virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables (see `.env.example`).
4. Start the API:
   ```bash
   uvicorn src.main:app --reload
   ```

### Frontend
1. Install Node.js dependencies:
   ```bash
   cd frontend
   npm install
   ```
2. Start the Next.js app:
   ```bash
   npm run dev
   ```

### Database
- Ensure Neo4j is running and accessible (see `src/db/neo4j.py` for config).
- Run Cypher schema scripts in `db/schema.cypher` to initialize constraints and sample data.

### Testing
- Backend: `pytest tests/`
- Frontend: `npm run test`

## Folder Structure
- `src/` - FastAPI backend
- `frontend/` - Next.js frontend
- `tests/` - Backend pytest cases
- `db/` - Cypher schema and sample data

## Environment Variables
See `.env.example` for required variables (Neo4j, OAuth, etc).

## License
MIT
