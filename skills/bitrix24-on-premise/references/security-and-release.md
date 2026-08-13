# Security and release gates

## Secrets and personal data

Never publish or paste values from:

- `bitrix/.settings.php`, `bitrix/php_interface/dbconn.php`, environment files,
  or secret managers;
- incoming webhook URLs, OAuth tokens, application secrets, cookies, license
  keys, SMTP credentials, private keys, or database DSNs;
- database dumps, logs with request bodies, CRM exports, uploaded documents,
  employee/customer records, or authenticated browser profiles.

Inspect structure and boolean risk markers without echoing secret-bearing
lines. Redact URLs at the origin rather than after logging.

## Application controls

- Authenticate and authorize every server-side action.
- Apply CSRF/session-intent protection to browser actions.
- Validate types, ranges, enums, ownership, file type/size, and entity state.
- Escape output for its destination context.
- Use supported domain APIs so permissions, events, history, indexes, and
  caches remain consistent.
- Validate webhook/event authenticity and idempotency.
- Keep privileged integration identities separate from human administrators.
- Record security-relevant actions without payloads containing secrets or
  unnecessary personal data.

## Public endpoints and files

Check whether installation, restore, diagnostic, debug, log, backup, export,
or temporary files are reachable from the web. Remove or protect them through
the supported operational process. Do not disclose an exploitable public URL
in a public issue.

Keep debug mode and verbose error display off in production. Route detailed
errors to protected logs with retention and access controls.

## Update and supply-chain gate

- Inventory product and Marketplace modules and their maintainers.
- Verify package origin, signatures/checksums where available, compatibility,
  and release notes.
- Back up and test restore before changes.
- Test custom modules against the target platform/PHP/database versions.
- Reject hidden core patches, obfuscated unknown code, or bundled credentials.
- Keep public skill/repository artifacts free of product source, paid modules,
  private documentation, and customer data.

## Deployment sequence

1. Confirm scope, maintenance window, owner, and rollback authority.
2. Capture current release/version/health evidence.
3. Back up and verify recovery.
4. Build/test in a representative non-production environment.
5. Review the exact diff and configuration changes.
6. Deploy atomically or with an explicit migration sequence.
7. Run health, queue/agent, authorized-flow, REST/event, and UI smoke checks.
8. Monitor logs/metrics and compare rollback thresholds.
9. Record the active release and remaining risks.

Database migrations must be backward-compatible during rolling releases or
must enforce a maintenance window. Separate reversible schema changes from
large backfills.

## Review checklist

- No normal customization edits product core.
- No secrets, personal data, backups, logs, generated caches, or uploads enter
  Git or the response.
- Permissions are checked both at application and entity/user levels.
- External calls have timeouts, bounded retries, idempotency, and monitoring.
- Agents/jobs cannot overlap unsafely.
- Cache invalidation follows committed writes.
- Update/PHP/database compatibility is verified for installed versions.
- Tests cover unauthorized, invalid, duplicate, failure, and rollback paths.
- Local, GitHub, staging, active production, and public endpoint states are
  reported separately.

The bundled inspector is a structural aid, not a security certification. Its
findings require engineering review and live verification.
