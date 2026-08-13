# Security policy

## Supported version

Security fixes are applied to the latest release.

## Report a vulnerability

Use GitHub private vulnerability reporting for this repository. Do not publish
an exploitable portal URL, credentials, license keys, webhook URLs, OAuth
tokens, cookies, private customer/employee records, database exports, or
authenticated browser state in a public issue.

## Public-repository boundary

This repository must not contain:

- Bitrix24/Bitrix Framework product source or paid Marketplace module source;
- private support answers or mirrored copies of official documentation;
- `.settings.php`, `dbconn.php`, environment values, database backups, logs,
  uploads, caches, or production exports;
- webhook URLs, OAuth tokens, application secrets, cookies, license keys,
  SMTP/database credentials, or private keys;
- customer, employee, CRM, task, chat, file, telephony, or analytics data;
- instructions that bypass product licensing, authorization, or access rules.

The repository validator detects common leaks, but every public change still
requires human review.

## Skill behavior

The bundled inspector is dependency-free and read-only. It reports structural
markers, module versions, customization counts, boolean debug/cron markers,
and tracked product-core changes. It does not print configuration contents and
does not prove that an installation is secure.
