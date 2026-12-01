# SignPath Foundation code signing — application and setup

SignPath Foundation signs open-source projects for free. The certificate is issued to **SignPath Foundation**, so
Windows shows "SignPath Foundation" as the publisher (not Infinity Solutions). Terms: <https://signpath.org/terms>.
Application form: <https://signpath.org/apply>.

## 1. Before applying

The terms are checked before the project is accepted. Status of this repository:

| Condition (signpath.org/terms) | Status |
|---|---|
| OSI licence for all components, no commercial dual licensing | AGPL-3.0, like upstream RustDesk |
| No proprietary components | Amyuni virtual display driver and remote printer driver removed from the build |
| Already released in the form to be signed | pre-releases `v1.5.3-infinity.1` / `.2` (exe + msi) |
| Functionality described on the download page | release notes describe the app (from the next release) |
| "Code signing policy" on the home page and the download page, with the SignPath sentence and team roles | README, [CODE_SIGNING_POLICY.md](../../CODE_SIGNING_POLICY.md), release notes |
| Privacy policy, shown during installation | [PRIVACY.md](../../PRIVACY.md), linked from the install screen and the About page |
| Build fully automated from the repository, on GitHub-hosted runners | `.github/workflows/infinitydesk-windows.yml` |
| Only own binaries signed; product name set and enforced | [app-files.xml](app-files.xml), [installers.xml](installers.xml) |
| **Multi-factor authentication** for every team member on GitHub and SignPath | **to confirm** (GitHub → Settings → Password and authentication) |
| **Modified upstream builds: the project must visibly be a fork** (e.g. GitHub's fork feature) and its release branches based on upstream branches | **not met**: this repository is a fresh import of RustDesk 1.5.3, not a GitHub fork |
| Software collecting user data for systems the user did not choose: install-time options to disable it | **open**: the device information sent to Infinity Field Service cannot be switched off at install time |

## 2. Application answers (draft)

The form at signpath.org/apply is rendered in the browser; these answers cover what it usually asks.

- **Project name:** InfinityDesk
- **Repository:** https://github.com/haytimox/infinitydesk
- **Homepage / download page:** https://github.com/haytimox/infinitydesk/releases
- **Licence:** GNU AGPL-3.0 (same as upstream RustDesk)
- **Description:** InfinityDesk is a remote support app for Windows: a rebranded build of the open-source
  remote desktop RustDesk 1.5.3, set up to use the self-hosted open-source RustDesk server of Infinity Solutions
  (an IT services company in Casablanca, Morocco) and its support console. The person being helped runs
  InfinityDesk and gives the technician the ID and password shown in its window. Every change from upstream is
  a separate, documented commit (see the README).
- **Why code signing:** customers who download the app for a support session get the Windows "Unknown publisher"
  and SmartScreen warnings, which also make the app look like the fake support tools used by scammers. A signature
  that ties each binary to this public repository protects them.
- **Build system:** GitHub Actions on GitHub-hosted runners (`.github/workflows/infinitydesk-windows.yml`),
  manual dispatch per release.
- **Artifacts to sign:** `InfinityDesk.exe` and `librustdesk.dll` (before packing), then
  `InfinityDesk-<version>-x86_64.exe` and `InfinityDesk-<version>-x86_64.msi`.
- **Team:** haytimox (committer, reviewer and approver), with multi-factor authentication on GitHub and SignPath.
- **Code signing policy:** https://github.com/haytimox/infinitydesk/blob/main/CODE_SIGNING_POLICY.md
- **Privacy policy:** https://github.com/haytimox/infinitydesk/blob/main/PRIVACY.md

## 3. After acceptance

1. In SignPath: project `infinitydesk`, trusted build system "GitHub.com" linked to it, artifact configurations
   `app-files` and `installers` with the content of the two XML files here, signing policy `release-signing`.
2. In GitHub (Settings → Secrets and variables → Actions): secret `SIGNPATH_API_TOKEN` (a SignPath user with
   the submitter role), variable `SIGNPATH_ORGANIZATION_ID`; variables `SIGNPATH_PROJECT_SLUG` and
   `SIGNPATH_SIGNING_POLICY_SLUG` only if the slugs differ from `infinitydesk` / `release-signing`.
3. Run the workflow with a `release-tag`. It stops twice for approval in SignPath (app files, then exe + msi);
   each step fails if the file it receives is not validly signed.
4. Align the product versions before the first signed release: `InfinityDesk.exe` takes its version from
   `flutter/pubspec.yaml` (`1.5.3+71`), the DLL and the packer from `Cargo.toml` (`1.5.3`). Then add
   `product-version` restrictions to the two XML files, as SignPath asks for.
