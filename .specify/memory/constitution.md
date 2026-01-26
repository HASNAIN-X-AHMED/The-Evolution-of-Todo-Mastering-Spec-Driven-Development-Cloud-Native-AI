<!--
SYNC IMPACT REPORT
Version Change: 1.0.0 → 1.1.0
Bump Rationale: MINOR - Added new Phase II technology matrix section with phase-specific technology governance

Modified Sections:
- Phase Governance: Updated phase descriptions to match actual project structure
- Technology Constraints: Completely refactored into phase-specific matrix
- Technology Stack: Replaced with detailed phase-by-phase matrix

Added Sections:
- Phase-Specific Technology Governance matrix (comprehensive Phase I/II/III+ constraints)

Removed Sections:
- None (restructured, no content removed)

Template Validation Status:
✅ plan-template.md - Will verify alignment after this update
✅ spec-template.md - Will verify alignment after this update
✅ tasks-template.md - Will verify alignment after this update
⚠  commands/*.md - Will review for outdated references

Follow-up TODOs:
- None - all placeholders resolved
-->

# Evolution of Todo Constitution

This constitution serves as the supreme governing document for the "Evolution of Todo" (EOTD) project across all phases of development. All agents, automated systems, and contributors MUST adhere to these principles.

## Core Principles

### I. Spec-Driven Development (MANDATORY)

All feature work MUST follow the Spec-Driven Development (SDD) methodology. No agent may write production code without approved specifications and tasks. The mandatory workflow sequence is:

- **Constitution** → Establishes governance and principles
- **Specs** → Define feature requirements and acceptance criteria
- **Plan** → Documents architectural decisions and interfaces
- **Tasks** → Breaks work into testable, implementable units
- **Implement** → Red-Green-Refactor cycle with tests

**Rationale**: Spec-Driven Development ensures alignment between stakeholders, prevents scope creep, and creates auditable decision records. Deviations from this workflow risk architectural drift and technical debt.

### II. Agent Behavior Rules

Agents operating on this project MUST adhere to the following behavioral constraints:

- **No Manual Coding by Humans**: Humans specify intent; agents execute via approved tools. Direct code commits without SDD workflow are prohibited.
- **No Feature Invention**: Agents MUST NOT introduce features, behaviors, or capabilities not defined in approved specifications. Scope expansion requires specification amendment.
- **No Deviation from Specifications**: Implementation must match approved specs exactly. Edge cases and ambiguities must be clarified before implementation, not resolved ad-hoc.
- **Refinement at Spec Level**: All feedback, questions, and refinements MUST occur during the Spec phase. Code-level workarounds for specification gaps are prohibited.

**Rationale**: Clear boundaries between human intent and agent execution prevent feature creep and ensure the product evolves according to stakeholder vision.

### III. Phase Governance

The project executes in distinct phases, each with strict governance boundaries:

- **Phase I**: Task Management Foundation - Console-based todo application with in-memory storage
- **Phase II**: Full-Stack Web Application - REST API, PostgreSQL database, web frontend with authentication
- **Phase III and Later**: Advanced cloud infrastructure, AI agents, orchestration, ecosystem integration

**Phase Scoping Rules**:
- Each phase is strictly scoped by its specification document
- Future-phase features MUST NOT leak into earlier phases (no premature abstraction)
- Architecture may evolve only through updated specs and plans (via /sp.plan and /sp.tasks)
- Cross-phase dependencies require explicit architectural review and ADR documentation

**Rationale**: Phase boundaries prevent over-engineering and ensure focused delivery. Premature features add complexity without validated user need.

### IV. Technology Constraints (Phase-Specific Matrix)

The following technology stack is mandated by phase. Technologies MUST NOT be introduced before their designated phase.

#### Phase I: Console Application (Current)
**Architecture**: In-memory console application
**Backend**:
- Python 3.11+ for service logic
- CLI interface (no REST API)
- In-memory data structures (no database)

**Frontend**: Console/terminal interface only

**Constraints**:
- NO external databases permitted
- NO authentication systems permitted
- NO web frameworks or HTTP servers
- NO persistent storage (in-memory only)

#### Phase II: Full-Stack Web Application
**Architecture**: Full-stack web application with authentication
**Backend**:
- Python 3.11+ for service logic
- REST API (FastAPI or equivalent)
- SQLModel or equivalent for ORM/data layer
- Neon Serverless PostgreSQL for database

**Frontend**:
- Next.js with TypeScript
- React for UI component library

**Authentication**:
- Better Auth for user signup/signin
- Session management

**Constraints**:
- PostgreSQL (via Neon) is permitted starting Phase II
- Web frontend is permitted starting Phase II
- Authentication is permitted starting Phase II
- NO AI or agent frameworks permitted until later phases

#### Phase III and Later: Advanced Infrastructure
**Architecture**: Cloud-native, agent-enabled system
**Backend**: REST API with AI agent integration
**Infrastructure**:
- Advanced cloud infrastructure
- Agent orchestration frameworks
- AI integration capabilities

**Constraints**:
- AI and agent frameworks permitted starting Phase III
- Advanced orchestration and integration capabilities permitted starting Phase III

**Rationale**: Phase-gated technology adoption ensures each phase builds a solid foundation before introducing complexity. This prevents premature optimization and technology debt.

### V. Quality Principles

All code and architecture MUST adhere to these quality standards:

- **Clean Architecture**: Clear separation of concerns with well-defined layers (API, Service, Data, Domain)
- **Stateless Services**: Services MUST be stateless where required for horizontal scalability; state persisted to database only
- **Separation of Concerns**: Each component has single, well-defined responsibility; no god services or god objects
- **Cloud-Native Readiness**: Services designed for containerized deployment with health checks, graceful shutdown, and config via environment
- **Testability**: All business logic MUST be testable in isolation; integration tests for service boundaries
- **Observable**: Structured logging, metrics endpoints, and distributed tracing readiness

**Rationale**: Quality principles ensure the system remains maintainable as it scales across phases and complexity grows.

## Technology Stack

This section elaborates on phase-specific technology decisions and their implications.

### Phase I: Console Application Technology
- **Data Storage**: In-memory Python data structures (dicts, lists)
- **Interface**: Command-line interface with argparse or click
- **No External Dependencies**: Minimize dependencies for simplicity
- **Testing**: pytest for unit tests (in-memory fixtures)

### Phase II: Full-Stack Technology
**Database Layer**:
- Neon DB (PostgreSQL) serves as the primary data store
- SQLModel provides type-safe ORM with Pydantic validation
- Database migrations managed via Alembic with versioned schemas
- Connection pooling configured for serverless/containerized deployments

**API Design**:
- RESTful APIs with OpenAPI (Swagger) documentation
- Versioned endpoints (/api/v1/) for backward compatibility
- Standard error responses with consistent error codes
- Rate limiting prepared for future multi-tenant deployment

**Frontend Architecture**:
- Next.js App Router or Pages Router (project decision)
- TypeScript for type safety
- Component composition patterns
- State management appropriate to application scale

**Authentication**:
- Better Auth for user authentication
- Session-based or token-based auth (implementation decision)
- Protected routes and API endpoints

### Phase III+: Advanced Infrastructure
**Agent Framework** (Phase III+):
- Agent orchestration frameworks (specific TBD)
- Tool integration protocols (specific TBD)
- Clear boundary between AI logic and business logic
- Human-in-the-loop for critical decisions

**Infrastructure**:
- Container orchestration (Kubernetes or equivalent)
- Event streaming and messaging
- Distributed tracing and observability
- Multi-cloud or single-cloud deployment strategy

## Development Workflow

This section defines the development process, quality gates, and review requirements.

### Specification Process
1. User provides feature intent or problem statement
2. Agent conducts clarification (/sp.clarify) if needed
3. Specification created (/sp.specify) with complete requirements
4. Plan developed (/sp.plan) with architectural decisions
5. Tasks broken down (/sp.tasks) into implementable units
6. Implementation proceeds via Red-Green-Refactor cycle

### Quality Gates
- All code MUST have corresponding tests before merge
- Linting and type checking MUST pass (mypy, ruff, eslint)
- Security scanning REQUIRED before production deployment
- Documentation REQUIRED for new APIs and components

### Code Review
- All changes require review via pull request
- Review MUST verify specification compliance
- Architecture Decision Records (ADRs) for significant decisions
- No direct commits to main branch

### Compliance Verification
- All PRs and reviews MUST verify constitution compliance
- Complexity additions MUST be justified with reference to specifications
- Phase compliance MUST be verified (no premature technology introduction)
- Use command files in `.specify/commands/` for runtime guidance

## Governance

This constitution is the supreme governing document for the Evolution of Todo project. All other practices, conventions, and procedures are subordinate to it.

### Amendment Procedure
- Amendments require documentation of rationale
- Breaking changes require migration plan review
- Version increments follow semantic versioning:
  - MAJOR: Backward-incompatible governance changes
  - MINOR: New principles or expanded guidance
  - PATCH: Clarifications, wording, typo fixes
- Ratified amendments take effect immediately upon merge

### Compliance Review
- Regular audits verify ongoing compliance
- Violations flagged in code review process
- Remediation required before merge approval

### Interpretation
- Principles are declarative and MUST NOT be weakened
- "Should" indicates strong recommendation; "MUST" indicates requirement
- Ambiguities resolved by referencing original specification intent
- Phase constraints are binding - technology cannot be introduced before authorized phase

**Version**: 1.1.0 | **Ratified**: 2026-01-01 | **Last Amended**: 2026-01-02
