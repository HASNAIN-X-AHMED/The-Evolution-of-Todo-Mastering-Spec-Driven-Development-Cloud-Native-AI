---
id: '001'
title: Create global constitution
stage: constitution
date: '2026-01-01'
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: human
command: sp.constitution
labels: [governance, constitution, principles]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests: []
---

## Prompt

Create a single global constitution for the entire "Evolution of Todo" project
covering Phase I through Phase V.

This constitution must define:

1. Spec-Driven Development as mandatory
   - No agent may write code without approved specs and tasks
   - All work must follow: Constitution → Specs → Plan → Tasks → Implement

2. Agent Behavior Rules
   - No manual coding by humans
   - No feature invention
   - No deviation from approved specifications
   - Refinement must occur at spec level, not code level

3. Phase Governance
   - Each phase is strictly scoped by its specification
   - Future-phase features must never leak into earlier phases
   - Architecture may evolve only through updated specs and plans

4. Technology Constraints
   - Python for backend
   - Next.js for frontend (later phases)
   - FastAPI, SQLModel, Neon DB
   - OpenAI Agents SDK, MCP
   - Docker, Kubernetes, Kafka, Dapr (later phases)

5. Quality Principles
   - Clean architecture
   - Stateless services where required
   - Clear separation of concerns
   - Cloud-native readiness

This constitution must remain stable across all phases
and act as the supreme governing document for all agents.

## Response snapshot

Created the Evolution of Todo Constitution v1.0.0 with five core principles:
1. Spec-Driven Development (MANDATORY) - Mandating SDD workflow: Constitution → Specs → Plan → Tasks → Implement
2. Agent Behavior Rules - Clear constraints on agent actions (no manual coding, no feature invention, no deviation from specs)
3. Phase Governance - Five-phase execution model with strict scoping rules
4. Technology Constraints - Full technology stack documented (Python/FastAPI, Next.js, OpenAI Agents SDK, MCP, Docker/K8s/Kafka/Dapr)
5. Quality Principles - Clean architecture, stateless services, separation of concerns, cloud-native readiness

Additional sections cover Technology Stack details, Development Workflow, and Governance procedures.

## Outcome

- Impact: Established supreme governing document for entire project lifecycle
- Files: .specify/memory/constitution.md
- Next prompts: None - constitution ready for ratification
- Reflection: Constitution establishes clear boundaries between human intent and agent execution, prevents feature creep, ensures phase-scoped delivery
