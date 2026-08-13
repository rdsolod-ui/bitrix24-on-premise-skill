# Administration and operations

## Baseline inventory

Before advice or change, capture only non-secret facts relevant to the task:

- product edition, license/update state, main and feature-module versions;
- operating system, PHP version/extensions, web server, database engine/version;
- BitrixVM/BitrixEnv version or custom environment;
- single-server, pool, cluster, database, cache, search, Push/RTC, and document
  conversion topology;
- disk usage, backup location/status, restore evidence, monitoring, and logs;
- agent/cron mode, mail/SMTP path, certificates, reverse proxy, and public URL;
- outbound/inbound restrictions and whether the portal is in a closed contour.

Do not record credential values, license keys, private URLs with tokens, or
customer data.

## Installation and environment

Use the current official installation course and technical requirements. Run
the product's system check before and after installation. Verify permissions,
session isolation, upload/temp paths, time zones, mail, DNS, TLS, database
encoding, OPcache, and required PHP extensions.

Use BitrixVM/BitrixEnv when its supported operational model fits the customer.
For custom environments, reproduce required nginx/Apache/PHP/database/cache/
search/Push behavior explicitly; "the page opens" is not an acceptance test.

## Updates and PHP changes

Treat platform, Marketplace solutions, PHP, database, and OS changes as
separate compatibility gates.

Safe sequence:

1. inventory versions, custom core changes, third-party modules, and blockers;
2. create and verify file/database/VM backups and rollback access;
3. reproduce on a representative non-production environment;
4. update the platform and Marketplace solutions to compatible versions;
5. change PHP/database/OS only after compatibility is confirmed;
6. run system/security/performance checks and targeted business smoke tests;
7. repeat platform/solution updates if the documented sequence requires it;
8. deploy in a maintenance window with monitoring and rollback thresholds.

Never use a stale version number from this skill as the migration target.
Re-open the official requirement and migration pages on the day of work.

## Backups and restore

A backup is not proven until restore is tested.

- Cover database, uploaded files, project customizations, configuration,
  certificates/keys through their secure backup mechanism, and infrastructure
  manifests.
- Keep backups outside the active web root and enforce retention/encryption.
- Record restore time, dependencies, and the exact recovery point.
- Before a destructive migration, confirm who can trigger rollback and how
  DNS/proxy/database traffic returns to the previous release.

## Agents and cron

- Confirm whether agents execute on web hits, cron, or a hybrid mode.
- Ensure cron uses the intended PHP binary, user, environment, and working
  directory.
- Prevent overlapping long-running jobs.
- Monitor duration, failure, queue growth, and last-success timestamps.
- Do not expose cron endpoints publicly as an operational shortcut.

## Performance

Measure before tuning:

- slow requests and queries;
- PHP worker saturation, memory, OPcache, sessions, and filesystem latency;
- database locks/indexes/buffer behavior;
- cache hit rates and invalidation;
- search/Sphinx, Push/RTC, queue, mail, and external-service latency;
- component and REST call counts.

Fix the bottleneck, not a generic checklist. Preserve correctness under cache
and concurrency. Use the official performance monitor and infrastructure
metrics together.

## Closed networks

A boxed portal can operate in a closed contour, but some features depend on
external Bitrix24 or third-party services. Build a feature matrix before
promising parity.

Check document conversion, Push&Pull, video calls, Docs, maps, payments,
delivery, BI, AI, telephony, mail, contact center, Marketplace, help content,
license/update access, REST applications, event queues, and mobile clients.

For each required external flow, document domain/IP discovery, direction,
protocol, TLS inspection constraints, proxy behavior, authentication, data
classification, failure mode, and an internal substitute if supported.

## Production verification

Separate:

- local source and tests;
- GitHub/CI state;
- staging release;
- active production release;
- public endpoint behavior.

Verify the active release identifier, PHP/module versions, background workers,
logs, queues, representative authorized user flows, REST/event delivery, and
desktop/mobile behavior. A successful upload or Git push is not a successful
production release.
