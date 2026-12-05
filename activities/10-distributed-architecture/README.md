# Activity 10: Distributed Microservices & Fail-Open Resilience Demo

**Duration:** ~20 mins (End of Day 1 or Day 2 Architecture Tie-in)  
**Syllabus Link:** Module 3 (`CO3`) — Microservices, Message/Event-Driven & Publish/Subscribe; Module 5 (`CO5`) — DevOps vs Software Architecture

---

## Architecture Shown in This Activity
- **Service A (`coin_toss.web` on `:8000`):** Player-facing Coin Toss Web UI & API. Publishes `TossCompleted` JSON events over HTTP to Service B.
- **Service B (`coin_toss.audit_service` on `:8001`):** Standalone Audit & Distributed Leaderboard Microservice (`POST /api/events`, `GET /api/leaderboard`, `GET /health`).

---

## Step-by-Step Live Demo

### 1. Start Both Services Together
```bash
./activities/10-distributed-architecture/run_distributed_demo.sh
```
Open [http://127.0.0.1:8000](http://127.0.0.1:8000) and play 2–3 flips as `team-alpha`, then change the Player / Team box to `team-beta` and play 2–3 flips!
*(Notice `[Audit: recorded]` appears next to the result message!)*

### 2. Inspect Distributed Aggregation on Service B
In a second terminal (or browser), open [http://127.0.0.1:8001/api/leaderboard](http://127.0.0.1:8001/api/leaderboard):
```bash
curl -s http://127.0.0.1:8001/api/leaderboard | python3 -m json.tool
```
Show students how Service B ranks `team-alpha` and `team-beta` independently of Service A!

### 3. Simulate a Microservice Outage (Fail-Open Resilience!)
1. Kill Service B (`pkill -f coin_toss.audit_service` or `Ctrl+C` if running in its own terminal).
2. Flip the coin again on [http://127.0.0.1:8000](http://127.0.0.1:8000)!
3. Point out **`[Audit: offline]`** — Service A keeps serving players gracefully instead of crashing!

### 4. Run the Automated Two-Service Integration Test
```bash
.venv/bin/pytest tests/test_distributed_e2e.py
```
