# Public documentation coverage

Snapshot date: **2026-08-14**.

## Scope

The skill covers boxed/self-hosted Bitrix24 plus the shared Bitrix Framework
layers required to administer and extend it. It includes public documentation
for users, administrators, developers, REST integrations, infrastructure,
updates, business processes, high load, BitrixVM, and supported 1C exchange.

It does not include the documentation of unrelated 1C:Enterprise
configurations, private support content, authenticated customer portals, paid
training, product source, or paid Marketplace modules.

## Reviewed official entry points

- https://helpdesk.bitrix24.ru/open/9721839
- https://helpdesk.bitrix24.ru/section/109831/
- https://dev.1c-bitrix.ru/learning/course/index.php/?COURSE_ID=48&INDEX=Y
- https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=135
- https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=37
- https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=53
- https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=43
- https://dev.1c-bitrix.ru/api_help/
- https://dev.1c-bitrix.ru/api_d7/
- https://dev.1c-bitrix.ru/user_help/
- https://apidocs.bitrix24.ru/
- https://github.com/bitrix-tools/b24-rest-docs
- https://github.com/bitrix-tools/bitrix24-dev-hub
- https://dev.1c-bitrix.ru/learning/course/?COURSE_ID=57&TYPE=Y
- https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=131
- https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=38
- https://helpdesk.bitrix24.ru/open/5825131/
- https://helpdesk.bitrix24.ru/open/17332020/
- https://helpdesk.bitrix24.ru/open/28321610/
- https://helpdesk.bitrix24.ru/open/14749830/
- https://helpdesk.bitrix24.ru/open/23240636/
- https://helpdesk.bitrix24.ru/open/25004908/
- https://helpdesk.bitrix24.ru/open/25268342/
- https://helpdesk.bitrix24.ru/open/25697354/
- https://helpdesk.bitrix24.ru/open/25985864/
- https://apidocs.bitrix24.ru/api-reference/crm/main-entities-fields.html

All URLs above returned HTTP 200 during the snapshot check.

## Index evidence

- Box administrator course: 134 unique chapter links.
- Bitrix Framework developer course: 82 chapter links.
- Installation/configuration course: 40 chapter links.
- BitrixVM course: 61 chapter links.
- Corporate portal implementation course: 17 chapter links.
- Business-process course: 28 chapter links.
- High-load course: 25 chapter links.
- 1C integration course: 12 chapter links.
- Official REST repository at commit
  `1cc20f83aab4e21210c40ad9a519fdf27f1cbc2c`: 3,557 files, including 3,132
  Markdown/YAML files, 2,837 API-reference files, 86 tutorials, 71 SDK pages,
  55 settings pages, and 39 Marketplace pages.

## Method

1. Start from official documentation hubs rather than a general web search.
2. Extract and classify course/index links.
3. Inspect current D7, legacy API, user-help, and Helpdesk entry points.
4. Clone the official open REST documentation repository for exact full-text
   search and record its commit.
5. Summarize workflows and decision gates; do not mirror the source pages.
6. Require live installed-version verification for every implementation.

## Usage-driven 1.1.0 review

The 1.1.0 operational playbook was derived from post-release Codex traces that
actually loaded the skill, plus their secret-free work logs. Recurring cases
included remote authenticated administration, incoming website forms,
source-specific lead routing, effective CRM permissions, Open Lines, online
chat, CRM contact forms, widget installation, repeated template overwrites,
desktop/mobile browser QA, synthetic UAT, cleanup, and handoff documentation.

Only transferable procedures and public official links were added. Portal
domains, employee/customer data, webhook values, cookies, production payloads,
and private configuration were not copied into the public skill.

## Drift policy

Online documentation describes the current product, while a customer box can
lag by many module releases. Every consequential task must recheck the current
official page and the installed implementation. If official pages conflict,
prefer the newer, requirement-specific source and confirm with the target
portal's system check or technical support.
