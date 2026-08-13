# REST and integrations

## Select the integration shape

Use:

- an incoming webhook for a narrow server-to-portal integration with fixed
  permissions and no application UI;
- an outgoing webhook/event for supported portal-to-server notifications;
- a local application for one portal, UI placements, OAuth-like lifecycle, or
  broader integration logic;
- a Marketplace application for a distributable multi-portal product;
- server-side D7/PHP inside the box when the behavior is inherently local and
  a supported internal extension point exists.

Avoid embedding permanent webhook URLs in browser code or repositories.

## Version and availability gate

The online REST reference describes current Bitrix24, while a box exposes the
methods installed in its module versions.

1. record `main`, `rest`, and feature-module versions;
2. determine REST versus REST 3.0 for the exact method;
3. verify the method using the portal's developer tools or a safe discovery/
   test call;
4. confirm request/response shape, pagination, errors, and events;
5. preserve compatibility branches only when multiple versions are required.

Do not silently replace a deprecated method until the replacement is available
on the target portal and behavior is regression-tested.

## Authorization and permissions

Effective access is the intersection of:

- application/webhook scopes;
- the acting user's product permissions;
- entity/category/stage/department access rules;
- network and portal security policy.

Grant the smallest scopes and use a dedicated integration identity when
appropriate. Rotate compromised webhooks/tokens and audit their usage. Never
log full authorization headers, webhook URLs, refresh tokens, or cookies.

## Request discipline

- Use HTTPS and validate TLS.
- Set bounded connect/read/total timeouts.
- Handle documented HTTP and Bitrix error codes separately.
- Retry only transient failures with exponential backoff and jitter.
- Make creates and event processing idempotent with stable external keys or a
  deduplication store.
- Use pagination and checkpoints; do not assume a single list response is
  complete.
- Use `batch` where it reduces HTTP overhead, but remember that nested methods
  still consume server resources.
- Queue bursts and enforce concurrency limits even when box-side cloud limits
  are disabled.
- Treat files according to the exact method's upload/download contract.

## Events

- Authenticate the sender using the documented mechanism.
- Acknowledge quickly and queue slow work.
- Expect duplicates, reordering, delay, and retries.
- Store event identifiers/checkpoints and make handlers idempotent.
- Reconcile periodically because event delivery is not a substitute for a
  consistency check.
- Monitor subscription state, last event, last success, queue depth, and dead
  letters.

## Box-specific capabilities

Depending on the installed version and network, boxed Bitrix24 can support:

- custom REST methods and scopes;
- locally hosted static or server-side applications;
- a custom authorization provider for isolated deployments;
- server-side tuning of REST resource limits;
- explicit inbound/outbound firewall rules for application and event servers.

Treat the official dynamic endpoint for event-server IPs as dynamic. Do not
hardcode a dated allowlist into this skill or a long-lived deployment.

## CRM and smart processes

Before writing:

- discover entity types, categories, stages, field codes/types, required
  fields, automation, permissions, and duplicate rules;
- distinguish leads, deals, contacts, companies, quotes, invoices/orders, and
  smart-process items;
- preserve source/UTM/tracking fields and consent evidence where applicable;
- avoid name-based reconciliation when stable IDs exist;
- handle timeline, products, payments, documents, and automation as separate
  contracts when the scenario depends on them.

Never submit a test lead/deal or modify live CRM merely to prove connectivity
unless the user authorizes the write and a cleanup/labeling plan exists.

## 1C and other business systems

Define system ownership before integration:

- entity and field mapping;
- identifiers and cross-reference storage;
- direction and conflict policy;
- initial load versus incremental sync;
- deletion/archive semantics;
- currency, tax, units, catalog variants, stock, orders, payments, and document
  status rules;
- retry, idempotency, reconciliation, and audit trail;
- personal-data and retention boundaries.

Use the current official 1C integration course for supported configurations.
Do not infer support for a newer 1C/product edition from an older exchange
example.

## Acceptance evidence

Test success, permissions failure, invalid data, duplicate/replayed event,
timeout, rate/resource limit, partial batch failure, token rotation, portal
domain change, network outage, recovery, and reconciliation. Report the exact
portal/module versions and whether evidence came from local, staging, or
production.
