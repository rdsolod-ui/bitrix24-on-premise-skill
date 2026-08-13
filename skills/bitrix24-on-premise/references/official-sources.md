# Public official source map

This skill is an independent navigation and workflow layer built exclusively
from publicly accessible official 1C-Bitrix/Bitrix24 material. It does not
bundle Bitrix24 product source, paid modules, private support answers,
authenticated portal data, or mirrored copies of the documentation.

Snapshot reviewed: **2026-08-13**. Requirements and APIs change; re-open the
current page before a version-sensitive decision.

## Source hierarchy

Use sources in this order:

1. the user's current instruction;
2. the installed product source, module versions, configuration state, tests,
   and verified live behavior;
3. current public official online documentation;
4. the official open REST documentation repository and official SDK sources;
5. older CHM/offline documentation only as a fallback;
6. community material only as a lead that must be verified against the layers
   above.

The official D7 and legacy documentation explicitly warn that not every method
is documented and that old and new APIs coexist. The installed call site may
therefore be necessary to resolve an exact contract.

## Canonical entry points

| Area | Public official URL |
| --- | --- |
| Box documentation hub | https://helpdesk.bitrix24.ru/open/9721839 |
| Box-specific Helpdesk section | https://helpdesk.bitrix24.ru/section/109831/ |
| Administrator course, boxed Bitrix24 | https://dev.1c-bitrix.ru/learning/course/index.php/?COURSE_ID=48&INDEX=Y |
| Installation and configuration | https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=135 |
| BitrixVM/BitrixEnv | https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=37 |
| Corporate portal implementation | https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=53 |
| Bitrix Framework developer course | https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=43 |
| Legacy Bitrix Framework API | https://dev.1c-bitrix.ru/api_help/ |
| D7 API | https://dev.1c-bitrix.ru/api_d7/ |
| Components and settings | https://dev.1c-bitrix.ru/user_help/ |
| Current REST documentation | https://apidocs.bitrix24.ru/ |
| Official REST documentation source | https://github.com/bitrix-tools/b24-rest-docs |
| Official developer SDK/UI hub | https://github.com/bitrix-tools/bitrix24-dev-hub |
| Business processes | https://dev.1c-bitrix.ru/learning/course/?COURSE_ID=57&TYPE=Y |
| 1C integration | https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=131 |
| High-load projects | https://dev.1c-bitrix.ru/learning/course/index.php?COURSE_ID=38 |
| Current technical requirements | https://helpdesk.bitrix24.ru/open/5825131/ |
| PHP migration guidance | https://helpdesk.bitrix24.ru/open/17332020/ |
| Closed-network behavior | https://helpdesk.bitrix24.ru/open/28321610/ |

## Coverage of the reviewed public corpus

- The boxed administrator course exposed 134 unique chapter links in the
  reviewed index.
- The official REST repository snapshot at commit
  `1cc20f83aab4e21210c40ad9a519fdf27f1cbc2c` contained 3,557 files, including
  3,132 Markdown/YAML files: 2,837 under `api-reference`, 86 tutorials, 71 SDK
  pages, 55 settings pages, and 39 Marketplace pages.
- Related course indexes covered Bitrix Framework development, installation,
  BitrixVM, implementation, business processes, high load, and 1C exchange.

These counts describe a dated navigation snapshot, not a promise that every
page or installed product version is unchanged.

## Search strategy

1. Search by module, namespace, class, REST method, or exact UI label.
2. Read the concept/index page before copying a method example.
3. Check version notes and deprecation markers.
4. Compare the page with the installed module implementation.
5. Preserve the URL and verification date in consequential reports.

For REST, search the online reference or the open repository by exact method:

```bash
rg -n "crm\.item\.list|tasks\.task\.get|event\.bind" b24-rest-docs/
```

For server-side APIs, use the D7 and legacy indexes, then locate the installed
class or event under `bitrix/modules/<module>` without publishing proprietary
source.

## Known documentation-drift example

On 2026-08-13, current technical requirements and the dedicated PHP migration
article required PHP 8.2 minimum and recommended PHP 8.3 or newer, while a
general update article still mentioned PHP 8.1. Prefer the newer,
requirement-specific pages and the target portal's system check. Apply this
conflict-resolution rule to all volatile version requirements.
