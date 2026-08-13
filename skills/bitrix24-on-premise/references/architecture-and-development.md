# Architecture and development

## Platform model

Boxed Bitrix24 is a product on Bitrix Framework. The administrative interface
retains website-oriented terms, so "site" may mean the corporate portal.

The platform simultaneously exposes:

- D7 namespaced PHP APIs, ORM, service objects, controllers, and modern events;
- legacy global classes, functions, module APIs, and older event contracts;
- components, templates, modules, agents, caches, business processes, and
  product settings;
- REST for local or external integrations and application UI.

Do not force REST for code that belongs inside the installation, and do not
couple an external integration directly to product tables when a supported
REST contract exists.

## Project reconnaissance

Identify:

- `bitrix/modules/main/include/version.php` and key module versions;
- `local/modules`, `local/components`, `local/templates`, and
  `local/php_interface`;
- legacy customizations under `bitrix/php_interface`;
- Composer/autoload setup and module namespaces;
- custom event handlers, agents, cron entry points, queues, and cache tags;
- modified product-core files reported by Git;
- tests, deployment scripts, environment manifests, and rollback artifacts.

Search before editing:

```bash
rg -n "EventManager|getInstance|AddEventHandler|Loader::includeModule" local/
rg -n "CAgent::AddAgent|Agent::add|BX_CRONTAB" local/ bitrix/php_interface/
rg -n "class .*Table|DataManager|Entity\\" local/
```

## D7 and legacy selection

Use D7 for new code when the installed module provides the required contract.
Prefer composition over inheritance from volatile framework internals. Use
legacy APIs only when required by the installed version or a legacy callback.

For every call:

1. include/check the module;
2. verify the exact namespace/class/method/event in the installed version;
3. confirm parameters, result type, exceptions, and side effects;
4. check whether the API is deprecated;
5. isolate compatibility branches if multiple portal versions are supported.

## Extension layout

Prefer custom code under `local/`:

- `local/modules/<vendor.module>` for reusable domain functionality;
- `local/components/<vendor>/<component>` for components;
- `local/templates/<template>` for templates and component overrides;
- `local/php_interface` for narrow bootstrap/event registration;
- project-owned Composer packages where autoloading is intentionally managed.

Keep bootstrap files small. Put domain logic in classes/services, not anonymous
event handlers or templates. Namespace modules and database objects with a
stable vendor prefix.

## Components and templates

- Separate parameter preparation, data access, result transformation, cache,
  and presentation.
- Include every output-affecting input in cache keys.
- Register cache tags for mutable entities and invalidate them after committed
  writes.
- Avoid database calls and business logic inside templates.
- Preserve signed parameters, access checks, AJAX contracts, and SEF routing.
- Escape output according to HTML/attribute/URL/JavaScript context.

## ORM and database work

- Prefer D7 ORM for supported entities.
- Use typed filters and parameterized/escaped database access for unavoidable
  SQL.
- Do not write directly to product tables when a public domain API performs
  validation, permissions, events, indexing, history, or cache invalidation.
- Wrap multi-entity writes in transactions where supported.
- Make migrations repeatable, reversible where practical, and safe on large
  tables. Separate schema migration from high-volume backfill.
- Verify MySQL versus PostgreSQL support for the exact product edition and
  target modules.

## Events, agents, and background work

- Document event timing: before/after, mutable arguments, return semantics,
  transaction state, and retry behavior.
- Make handlers bounded and idempotent. Queue slow external calls.
- Avoid overlapping agent/cron executions with locks or job claims.
- Decide deliberately whether agents run on hits or cron; verify the actual
  production mode.
- Log identifiers and outcomes without tokens or personal payloads.

## Business processes and robots

Prefer product automation when business users must maintain the flow. Use code
when the action needs reusable validation, external integration, complex data
logic, or deterministic tests. For custom activities/robots, verify permissions,
input schema, timeouts, retries, idempotency, and behavior after module updates.

## Core-patch exception

If no stable extension exists:

1. prove the limitation in the installed version;
2. keep the patch minimal and separately tracked;
3. record the original file hash and product/module version;
4. add a regression test or reproducible probe;
5. define update conflict detection, rebase, and rollback;
6. seek removal through a supported extension or vendor fix.
