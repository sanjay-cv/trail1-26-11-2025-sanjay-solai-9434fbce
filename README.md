# SalesIQ

SalesIQ is an agentic sales automation platform for B2B teams, orchestrating AI agents and human-in-the-loop workflows over a knowledge graph. It automates lead qualification, proposal generation, ROI modeling, and follow-ups, with full audit, compliance, and escalation controls.

## Features
- Multi-agent orchestration (lead qualification, proposal, ROI, follow-up)
- Neo4j-based ontology-driven knowledge graph
- FastAPI backend with RBAC, OAuth2, audit, and kill switch
- Next.js frontend with role-based UI, agent/human action visibility, and audit log
- Integration-ready (CRM, pricing APIs, product catalogs)
- Test suite with pytest

## Getting Started

### Backend
1. `cd backend`
2. `python3 -m venv venv && source venv/bin/activate`
3. `pip install -r requirements.txt`
4. Set environment variables (see `.env.example`)
5. `uvicorn app.main:app --reload`

### Frontend
1. `cd frontend`
2. `npm install`
3. `npm run dev`

### Testing
- Backend: `pytest`
- Frontend: `npm run test`

## Folder Structure
- `backend/` — FastAPI app, agents, database, tests
- `frontend/` — Next.js UI, components, pages, API hooks

## Environment Variables
See `.env.example` in backend for required settings (Neo4j, OAuth, etc).

## License
MIT
