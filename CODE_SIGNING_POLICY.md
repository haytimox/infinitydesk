# Code signing policy

Free code signing provided by [SignPath.io](https://about.signpath.io), certificate by
[SignPath Foundation](https://signpath.org).

> **Status:** InfinityDesk is applying to SignPath Foundation. Until the application is accepted, the builds
> published on the [Releases](../../releases) page are not code-signed, and their release notes say so.

## What is signed

Only files built by this repository's GitHub Actions workflow
([`infinitydesk-windows.yml`](.github/workflows/infinitydesk-windows.yml)) on GitHub-hosted runners, from the
source code at the release tag:

| File | Signed |
|---|---|
| `InfinityDesk.exe`, `librustdesk.dll` | yes, before they are packed |
| `InfinityDesk-<version>-x86_64.exe` (runs without installation, or installs itself) | yes |
| `InfinityDesk-<version>-x86_64.msi` (silent installation) | yes |
| Open-source upstream files shipped unchanged inside the package (Flutter engine and plugin DLLs, RustDeskTempTopMostWindow) | no, never signed with this certificate |

The SignPath artifact configurations are kept in [`infinitydesk/signpath/`](infinitydesk/signpath). Every
signing request is approved by hand by an approver listed below. No binary built outside that workflow is signed.

## Team roles

| Role | Members |
|---|---|
| Committers (may change the source without further review) | [haytimox](https://github.com/haytimox) |
| Reviewers (review every pull request from anyone else before it is merged) | [haytimox](https://github.com/haytimox) |
| Approvers (approve every signing request) | [haytimox](https://github.com/haytimox) |

All team members use multi-factor authentication for GitHub and for SignPath.

## Privacy

See the [privacy policy](PRIVACY.md): InfinityDesk sends information only to the servers of Infinity Solutions,
and the policy lists everything it sends, where to and why. It is linked from the app's installation screen and
from its About page.

## Reporting a problem

To report a signed file that seems wrong, or a security problem, open an issue in this repository (without
sensitive details) asking for a private contact.
