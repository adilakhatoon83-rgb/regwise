# RegWise — Agentic Regulatory Compliance Platform
### SuRaksha Hackathon · Canara Bank · Theme: Agentic Regulatory Intelligence & Compliance

---

## What It Does
RegWise is a **multi-agent AI system** that autonomously monitors regulatory changes from RBI/SEBI,
parses them into concrete Measurable Action Points (MAPs), assigns each MAP to the correct bank
department, and validates completion using AI — replacing a manual, error-prone compliance process.

## 4-Agent Architecture

```
┌──────────────────────────────────────────────────────────────────┐
│  MonitorAgent  →  ParserAgent  →  RouterAgent  →  ValidatorAgent │
│   (Detect)        (Extract)       (Assign)         (Verify)      │
└──────────────────────────────────────────────────────────────────┘
```

| Agent | Role | Tech |
|---|---|---|
| **MonitorAgent** | Watches RBI/SEBI for new circulars | Web scraping / RSS (mock in demo) |
| **ParserAgent** | Reads regulation → generates MAPs | Claude Sonnet 4.6 (LLM) |
| **RouterAgent** | Routes each MAP to correct department | NLP keyword scoring |
| **ValidatorAgent** | Checks if completion evidence is genuine | Claude Sonnet 4.6 (LLM) |

---

## Quick Start

### Prerequisites
- Python 3.11+
- Node.js 18+
- Anthropic API key (get one at console.anthropic.com)

### Backend
```bash
cd regwise/backend
pip install -r requirements.txt
set ANTHROPIC_API_KEY=your_key_here          # Windows
# export ANTHROPIC_API_KEY=your_key_here    # Mac/Linux
python main.py
# Server starts at http://localhost:8000
```

### Frontend
```bash
cd regwise/frontend
npm install
npm run dev
# Opens at http://localhost:5173
```

---

## Demo Walkthrough (5 minutes)

1. **Open** http://localhost:5173 → Dashboard shows 5 pending RBI/SEBI regulations
2. **Go to Regulations tab** → Click **"Run Agent Pipeline"** on any regulation
3. **Watch** the agent log: MonitorAgent → ParserAgent (Claude parses regulation) → RouterAgent (assigns to departments)
4. **Go to Action Points tab** → See auto-generated MAPs in Kanban board with department assignments and deadlines
5. **Start a MAP** → Click "Start" to move to In Progress
6. **Validate completion** → Click "Submit Evidence" → ValidatorAgent (Claude) checks if evidence is genuine
7. **Dashboard** → See compliance score and department heatmap update in real-time

---

## Key Features
- **Real AI parsing** — Claude reads actual RBI circular language and extracts specific action items
- **Smart routing** — NLP keyword scoring maps each compliance task to the correct department
- **AI validation** — Claude assesses whether completion evidence genuinely proves compliance
- **Kanban board** — Track MAPs through Pending → In Progress → Completed
- **Compliance scoring** — Real-time score per department with deadline penalties
- **Full audit trail** — Every agent action is logged with timestamps
- **Auto-refresh** — Dashboard polls every 4 seconds for live updates

---

## Tech Stack
- **Backend**: Python 3.11 · FastAPI · SQLAlchemy · SQLite · Anthropic SDK
- **AI Model**: Claude Sonnet 4.6 (claude-sonnet-4-6)
- **Frontend**: React 18 · Vite · Tailwind CSS · Recharts
- **Architecture**: Multi-agent pipeline with async background processing

---

## API Endpoints
```
GET  /api/regulations              — List all regulatory circulars
POST /api/regulations/{id}/process — Trigger 4-agent pipeline
GET  /api/maps                     — List all MAPs (filterable)
PATCH /api/maps/{id}/status        — Update MAP status
POST /api/maps/{id}/validate       — AI validation of completion
GET  /api/dashboard                — Full dashboard metrics + audit log
```

---

## Judging Criteria Alignment

| Criterion | How RegWise addresses it |
|---|---|
| **Problem Understanding** | Directly solves Canara Bank's real pain: thousands of regulatory updates per year, manual compliance tracking, risk of non-compliance fines |
| **Originality** | Multi-agent pipeline where AI agents collaborate — not a simple rule engine or static dashboard |
| **Technical Implementation** | Real Claude API integration, async agent pipeline, validated REST API, responsive React UI |
| **Real-World Applicability** | Uses actual RBI/SEBI circular language; deployable at scale; audit trail ready for regulatory inspection |
