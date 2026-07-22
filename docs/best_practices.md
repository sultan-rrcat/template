# Best Practices

> Build software that is easy for humans to understand and easy for AI agents to extend.

---

# 1. Architecture First

- Design before coding.
- Define module boundaries.
- Separate business logic from infrastructure.
- Prefer composition over inheritance.
- Keep systems loosely coupled.

---

# 2. Organize by Feature, Not by File Type

❌ Avoid

```
routes/
services/
models/
utils/
```

✅ Prefer

```
modules/

    auth/
    users/
    incidents/
    alarms/
    cameras/
```

Each module owns everything related to itself.

---

# 3. One Responsibility Per File

- One file = one responsibility.
- Prefer many small files over a few large ones.
- Target 200–400 lines per file.
- Split before it becomes painful.

---

# 4. Every Feature Owns

- API
- Service
- Repository
- Types/Schemas
- Tests
- Documentation

---

# 5. Business Logic Never Lives In

- Routes
- Controllers
- UI Components
- Database Layer

Business logic belongs only in services/domain modules.

---

# 6. Everything Has Types

Never rely on implicit structures.

Always define

- DTOs
- Request models
- Response models
- Event schemas
- Database models

---

# 7. Prefer Contracts Over Assumptions

Document

- REST APIs
- WebSocket messages
- Kafka events
- Internal interfaces

If another module consumes it, define the contract.

---

# 8. Documentation Is Code

Every project should contain

```
docs/

architecture/
adr/
flows/
knowledge/
```

If the architecture changes, update the docs first.

---

# 9. Every Module Has README.md

Each module should explain

- Purpose
- Responsibilities
- Dependencies
- Public API
- Events Produced
- Events Consumed

---

# 10. Keep Dependencies Directional

```
Router

↓

Service

↓

Repository

↓

Database
```

Never reverse the dependency flow.

---

# 11. Event-Driven When Appropriate

Prefer publishing events over tightly coupling services.

Think

```
Event

↓

Consumers

↓

Independent Actions
```

---

# 12. Make Things Replaceable

Every external dependency should be swappable.

Examples

- Database
- Message Broker
- AI Model
- Storage
- Authentication

Avoid vendor lock-in.

---

# 13. Design For Testing

Every important module should be testable independently.

Prefer

- Unit tests
- Integration tests
- End-to-end tests

Testing should require minimal setup.

---

# 14. Keep Configuration Separate

Configuration is not code.

Use

- Environment variables
- Config files
- Secrets manager

Never hardcode values.

---

# 15. Automate Everything

One command should run

- Formatting
- Linting
- Type checking
- Tests
- Docker build

If it is repetitive, automate it.

---

# 16. Prefer Explicitness

Avoid

- Magic
- Hidden side effects
- Implicit behavior

Future developers should not have to guess.

---

# 17. Build For AI Agents

Create

```
AGENTS.md
```

Include

- Coding rules
- Project conventions
- Architecture rules
- Things AI must never do

Assume every contributor is an AI agent.

---

# 18. Tasks Are Specifications

Never start coding from vague ideas.

Each task should define

- Goal
- Scope
- Acceptance Criteria
- Files Affected
- Out of Scope

---

# 19. Small Pull Requests Win

Prefer

```
Add Login

↓

Review

↓

Merge

↓

Add JWT

↓

Review

↓

Merge
```

Instead of

```
Build Entire Authentication System
```

---

# 20. Keep Context Local

A developer (or AI) should understand a feature without reading the whole project.

Optimize for local understanding.

---

# 21. Consistency Beats Cleverness

Prefer predictable code over impressive code.

Naming, folder structure, and patterns should remain consistent.

---

# 22. Treat AI As A Junior Engineer

AI can

- Generate
- Refactor
- Explain
- Test
- Document

AI cannot replace

- Architecture
- Product decisions
- Security judgment
- Business reasoning

Review everything.

---

# 23. Protect Business Invariants

Document rules that must never break.

Examples

- One active alarm per camera.
- Incident cannot exist without detection.
- Deleted users cannot authenticate.

These rules are more important than implementation.

---

# 24. Optimize For Maintainability

Always ask

> Will this still make sense six months from now?

Not

> Can I finish this today?

---

# 25. Think In Systems

Don't build pages.

Build features.

Don't build endpoints.

Build workflows.

Don't build databases.

Build information flow.

Always understand how data moves through the system.

---

# Engineering Checklist

Before writing code

- [ ] Architecture understood
- [ ] Module identified
- [ ] Existing patterns checked
- [ ] Contracts defined
- [ ] Acceptance criteria written

Before committing

- [ ] Code formatted
- [ ] Types pass
- [ ] Tests pass
- [ ] Documentation updated
- [ ] No duplicated logic
- [ ] No unnecessary complexity

Before merging

- [ ] Feature complete
- [ ] Edge cases handled
- [ ] Errors handled
- [ ] Logging added where useful
- [ ] Future maintainers can understand it

---

# Guiding Principle

> Write code as if the next developer is an intelligent stranger with zero context.

That developer may be your teammate, your future self, or an AI agent.