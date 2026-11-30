# Changelog

All notable changes to this project are documented here.

## 1.2.0 - 2026-11-30

- Add an article workflow for editor selection, contextual tags, annotated screenshots, optional illustrations, edition approval and publication readback.
- Extend the read-only inspector with an article source preflight for DOCX, Markdown or text. Portal-specific identities and settings remain local.

## 1.1.0 - 2026-08-14

- Add a usage-driven Codex playbook for authenticated browser administration,
  remote portals without filesystem access, and external website integrations.
- Add deterministic workflows for named incoming webhooks, website lead forms,
  source-qualified deduplication, contact-center assignment, Open Lines,
  online-chat widgets, CRM contact forms, and durable loader placement.
- Require effective-permission analysis across all personal, department,
  inherited, and stage-specific CRM roles instead of trusting one role matrix.
- Require target-user behavioral UAT for stage changes and an explicit warning
  when `Change` access is needed and broadens permissions beyond stage moves.
- Add save/reload/reread gates, isolated visitor tests, labeled synthetic data,
  precise cleanup, evidence levels, and a secret-free operational handoff
  contract.
- Extend repository validation and discovery metadata for the new playbook.

## 1.0.0 - 2026-08-13

- Add an installable Agent Skill for boxed/self-hosted Bitrix24 and Bitrix
  Framework administration, development, integration, updates, and releases.
- Base the skill exclusively on publicly available official 1C-Bitrix,
  Bitrix24, and official open GitHub documentation.
- Cover D7 and legacy APIs, modules, components, ORM, events, agents, caching,
  business processes, REST/REST 3.0, CRM, BitrixVM, backups, PHP/database work,
  security, closed networks, and production gates.
- Add a dependency-free read-only installation inspector.
- Add repository validation, unit tests, skills CLI discovery, and CI.
