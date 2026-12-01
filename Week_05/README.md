# Week 05 · Web Security

I explain how a black-box scanner can discover web weaknesses and use direct defensive checks to verify three controls. I distinguish configuration and code evidence from what I would need to support a finding about a deployed application.

## 1. Scanner and scope

The workshop introduces Wapiti, which crawls reachable application paths and checks responses while testing for vulnerability classes such as cross-site scripting, injection, file inclusion and server-side request forgery. A scanner’s coverage depends on which endpoints are in scope, which sessions or roles it sees and what its checks can observe. An alert is a lead that needs corroboration. A quiet scan also leaves gaps, such as authenticated workflows the tool could not reach.

The [environment check](evidence/wapiti_version.txt) confirms that Wapiti 3.3.5 was installed in the reference environment. This entry covers local defensive tests and offline HTML report handling. It does not contain a Wapiti vulnerability scan against Google Gruyere, Juice Shop or any other target. If I have a module-approved report from my own workshop session, I can add a redacted extract and record its scope, coverage, method and remediation status.

## 2. Tests and reporting

From the root, I can run `python Week_05/web_review.py`. The [source](web_review.py) creates a temporary SQLite database in memory, checks content rendering and configuration and produces a local [HTML findings report](evidence/defensive_review.html). I can open the HTML in a browser after extracting the archive. The [execution log](evidence/execution.txt) preserves the observed checks as plain text.

| Control tested | Result in the reference run | Meaning and limits |
| --- | --- | --- |
| Parameter binding | A legitimate name containing an apostrophe returned one expected row, while a different name returned none. | The SQL text and bound value travel separately for this query. The fixture does not exercise the authorisation decisions that select the owner. |
| HTML text escaping | Ampersands and angle brackets were encoded on output. | The example preserves text in an HTML element. URL, script and attribute contexts require their own handling. |
| Defensive headers | `nosniff` and the policy’s framing restriction were present in source configuration. | I established configured values. I would use actual deployment response evidence to verify that a reverse proxy or error handler preserves them. |
| Offline report inspection | The locally generated HTML contained a title and four rows including the table header. | This confirms basic parsing. A count of HTML rows does not establish the number of findings in a third-party report. |

The optional `--report PATH` argument reads an existing HTML file as text with Python’s standard parser and returns its title presence and row count. I would keep raw report files private if they contain session identifiers, URLs, user data or detailed findings. In a public portfolio I would retain a redacted explanation with affected control, observed evidence, potential impact and what the retest confirms.

## 3. Reflection

I would prioritise parameter binding and contextual escaping at the code boundary and treat response policies as a separate defensive layer. A scope-limited scanner can find inconsistencies at exposed routes. A code review can explain why a guard works and can cover branches absent from a crawl. I would combine them with a written access-control test matrix and consider unauthenticated and authorised user roles separately. This avoids overstating what three successful unit-level checks say about the security of an application.

## Sources

- Week 05 seminar handout, setup, Wapiti and report example.
- [Wapiti project documentation](https://wapiti-scanner.github.io/)
- [OWASP · SQL Injection Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html)
- [OWASP · Cross Site Scripting Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Cross_Site_Scripting_Prevention_Cheat_Sheet.html)
- [OWASP · HTTP Security Response Headers Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/HTTP_Headers_Cheat_Sheet.html)
