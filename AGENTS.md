# AGENTS.md

This repository is a minimal FastMCP server scaffold. Keep it small, readable, and easy to extend.

## Purpose

- Provide a clean basis for a FastMCP server built with decorator-based tool registration.
- Favor straightforward composition over framework-heavy abstractions.
- Add structure only when there is a real second use case for it.

## Core Principles

- Prefer simple, explicit code over cleverness.
- Keep the runtime path obvious: app creation, tool registration, tool execution.
- Build small modules with single responsibilities.
- Make changes that are easy to test in memory with `fastmcp.Client`.
- Preserve a low-friction developer experience for local iteration.

## FastMCP Conventions

- Use `FastMCP` from `fastmcp` as the main application boundary.
- Register tools with decorators in focused modules under `src/server/tools/`.
- Keep the app entrypoint in `src/server/app.py`.
- Expose `create_mcp()` for tests and composition.
- Expose a module-level `mcp` for CLI and runtime integration.
- Prefer typed function signatures and clear docstrings so FastMCP can derive stable schemas.
- Use `Context` only when a tool genuinely needs logging, progress, resource reads, or client interaction.

## OOP Design Guidance

- Use classes only when they model durable domain state or encapsulate behavior that benefits from lifecycle management.
- Do not introduce classes as thin wrappers around a single function group.
- Prefer pure functions for simple data transformation and tool registration.
- Prefer dependency injection over hidden globals when a component depends on external services.
- Keep object boundaries intuitive:
  - domain logic belongs in domain-focused modules
  - transport and FastMCP wiring belongs near the app boundary
  - infrastructure clients belong in dedicated integration modules
- Avoid inheritance unless there is a real polymorphic contract. Prefer composition.
- Keep public APIs small. Hide helpers with module-private names unless reuse justifies promotion.
- Favor immutable inputs and outputs where practical.

## Folder Structure

- Keep source code under `src/server/`.
- Use this layout as the default:
  - `src/server/app.py`: FastMCP app construction and runtime entry wiring
  - `src/server/tools/`: MCP tool registration modules
  - `src/server/resources/`: MCP resources, only when needed
  - `src/server/prompts/`: MCP prompts, only when needed
  - `src/server/domain/`: business rules and domain services
  - `src/server/integrations/`: external APIs, database clients, or third-party SDK wrappers
  - `src/server/models/`: shared typed models only if they become substantial
  - `tests/`: test suite mirroring the source layout where useful
- Do not create folders preemptively. Add them when the codebase actually needs them.
- Avoid dumping unrelated logic into `app.py`. Keep it as an assembly layer.

## Tool Design

- Each tool should do one clear job.
- Keep tool names short, descriptive, and stable.
- Return compact, JSON-serializable payloads.
- Include only data that clients actually need.
- Validate inputs at the boundary and fail with clear, actionable errors.
- Do not mix heavy business logic directly into decorator functions. Move that logic into helper or domain modules once it grows.

## Testing Standards

- Add or update tests for behavior changes.
- Prefer in-memory FastMCP client tests for server behavior.
- Test observable behavior, not implementation trivia.
- Keep tests deterministic. Avoid network calls in unit tests.
- Start small: one focused test per tool path is better than broad, brittle integration coverage.

## Repo Hygiene

- Keep generated files out of version control.
- Maintain `.gitignore` as new tooling is introduced.
- Remove stale caches, dead modules, and unused imports during refactors.
- Do not leave commented-out code behind.
- Keep dependencies minimal and pinned when runtime compatibility matters.
- Update `README.md` when setup, runtime, or architecture meaningfully changes.
- Make small, coherent commits with clear intent.

## Style Expectations

- Default to ASCII unless the file already requires Unicode.
- Write concise docstrings where FastMCP schema generation or maintenance benefits from them.
- Add comments sparingly and only where intent is not obvious from the code.
- Keep function bodies short enough to scan quickly.
- Prefer descriptive names over abbreviations.

## Change Checklist

- Does the change keep the FastMCP entrypoint simple?
- Does each module still have a clear reason to exist?
- Is the folder placement intuitive for the next person reading the repo?
- Are tests covering the user-visible behavior?
- Are docs and setup instructions still accurate?

