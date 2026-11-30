#!/usr/bin/env python3
"""Apply the InfinityDesk branding and server settings to the RustDesk source tree.

Every edit is an exact text replacement read from this file and infinitydesk/brand.json:
  * already applied  -> skipped (the script is idempotent, safe to re-run after an upstream merge)
  * original found   -> replaced exactly `count` times
  * neither found    -> the script stops with an error naming the file, so an upstream change is never
                        silently missed.

Kept on purpose (AGPL-3.0 and copyright notices): RustDesk's copyright lines are extended, never removed,
the "Powered by RustDesk" footer stays, and internal identifiers (librustdesk.dll, Flutter channels) are
untouched because users never see them.

Run from the repository root:  python infinitydesk/tools/rebrand.py [--check]
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
B = json.loads((ROOT / "infinitydesk" / "brand.json").read_text(encoding="utf-8"))

UPSTREAM_COPYRIGHT = "Copyright © 2026 Purslane Tech Pte. Ltd. All rights reserved."
EXE_COPYRIGHT = (
    f"Copyright © 2026 {B['company']}. Based on RustDesk, Copyright © 2026 Purslane Tech Pte. Ltd. "
    "Licensed under the GNU AGPL-3.0."
)

BUILTIN_SETTINGS_FN = f'''/// InfinityDesk: settings built into every client. They are forced (OVERWRITE_SETTINGS has priority over
/// the user's own options), so the app always uses the Infinity Solutions servers:
///   * ID and relay servers reached over WebSocket on port 443 (wss://<server>/ws/id and /ws/relay),
///     because the server sits behind a gateway that only forwards HTTPS;
///   * Infinity Field Service as API server (heartbeat, device info, connection audit, login, address book).
/// A custom.txt signed by Infinity Field Service may still add per-customer settings afterwards.
fn apply_infinitydesk_settings() {{
    let mut overwrite = config::OVERWRITE_SETTINGS.write().unwrap();
    for (k, v) in [
        ("custom-rendezvous-server", "{B['rendezvousServer']}"),
        ("relay-server", "{B['relayServer']}"),
        ("key", "{B['serverPublicKey']}"),
        ("api-server", "{B['apiServer']}"),
        (keys::OPTION_ALLOW_WEBSOCKET, "Y"),
    ] {{
        overwrite.insert(k.to_owned(), v.to_owned());
    }}
}}

pub fn load_custom_client() {{
    apply_infinitydesk_settings();'''

# (file, original, replacement, expected occurrences of the original)
EDITS = [
    # --- identity, servers and keys (hbb_common) ---
    ("libs/hbb_common/src/config.rs",
     'pub static ref APP_NAME: RwLock<String> = RwLock::new("RustDesk".to_owned());',
     f'pub static ref APP_NAME: RwLock<String> = RwLock::new("{B["appName"]}".to_owned());', 1),
    ("libs/hbb_common/src/config.rs",
     'pub const RENDEZVOUS_SERVERS: &[&str] = &["rs-ny.rustdesk.com"];',
     f'pub const RENDEZVOUS_SERVERS: &[&str] = &["{B["rendezvousServer"]}"];', 1),
    ("libs/hbb_common/src/config.rs",
     'pub const RS_PUB_KEY: &str = "OeVuKk5nlHiXp+APNn0Y3pC1Iwpwn44JGqrQCsWqmBw=";',
     f'pub const RS_PUB_KEY: &str = "{B["serverPublicKey"]}";', 1),
    # --- built-in settings, API server fallback, custom.txt signing key (client) ---
    ("src/common.rs", "pub fn load_custom_client() {", BUILTIN_SETTINGS_FN, 1),
    ("src/common.rs", '"https://admin.rustdesk.com".to_owned()', f'"{B["apiServer"]}".to_owned()', 1),
    ("src/common.rs",
     'const KEY: &str = "5Qbwsde3unUcJBtrx9ZkvUmwFNoExHzpryHuPUdqlWM=";',
     f'const KEY: &str = "{B["configSigningPublicKey"]}"; // InfinityDesk: only configs signed by Infinity Field Service', 1),
    # --- executable metadata (Windows "Details" tab, installer, portable packer) ---
    ("Cargo.toml", 'description = "RustDesk Remote Desktop"', f'description = "{B["productDescription"]} (based on RustDesk)"', 1),
    ("Cargo.toml", f'LegalCopyright = "{UPSTREAM_COPYRIGHT}"', f'LegalCopyright = "{EXE_COPYRIGHT}"', 1),
    ("Cargo.toml", 'ProductName = "RustDesk"', f'ProductName = "{B["appName"]}"', 1),
    ("Cargo.toml", 'FileDescription = "RustDesk Remote Desktop"', f'FileDescription = "{B["productDescription"]}"', 1),
    ("Cargo.toml", 'OriginalFilename = "rustdesk.exe"', f'OriginalFilename = "{B["appName"]}.exe"', 1),
    ("libs/portable/Cargo.toml", 'description = "RustDesk Remote Desktop"', f'description = "{B["productDescription"]} (based on RustDesk)"', 1),
    ("libs/portable/Cargo.toml", f'LegalCopyright = "{UPSTREAM_COPYRIGHT}"', f'LegalCopyright = "{EXE_COPYRIGHT}"', 1),
    ("libs/portable/Cargo.toml", 'ProductName = "RustDesk"', f'ProductName = "{B["appName"]}"', 1),
    ("libs/portable/Cargo.toml", 'OriginalFilename = "rustdesk.exe"', f'OriginalFilename = "{B["appName"]}.exe"', 1),
    ("libs/portable/Cargo.toml", 'FileDescription = "RustDesk Remote Desktop"', f'FileDescription = "{B["productDescription"]}"', 1),
    ("libs/portable/src/main.rs", 'const APP_PREFIX: &str = "rustdesk";', f'const APP_PREFIX: &str = "{B["appSlug"]}";', 1),
    ("flutter/windows/runner/Runner.rc", 'VALUE "CompanyName", "Purslane Tech Pte. Ltd." "\\0"', f'VALUE "CompanyName", "{B["company"]}" "\\0"', 1),
    ("flutter/windows/runner/Runner.rc", 'VALUE "FileDescription", "RustDesk Remote Desktop" "\\0"', f'VALUE "FileDescription", "{B["productDescription"]}" "\\0"', 1),
    ("flutter/windows/runner/Runner.rc", 'VALUE "InternalName", "rustdesk" "\\0"', f'VALUE "InternalName", "{B["appSlug"]}" "\\0"', 1),
    ("flutter/windows/runner/Runner.rc", f'VALUE "LegalCopyright", "{UPSTREAM_COPYRIGHT}" "\\0"', f'VALUE "LegalCopyright", "{EXE_COPYRIGHT}" "\\0"', 1),
    ("flutter/windows/runner/Runner.rc", 'VALUE "OriginalFilename", "rustdesk.exe" "\\0"', f'VALUE "OriginalFilename", "{B["appName"]}.exe" "\\0"', 1),
    ("flutter/windows/runner/Runner.rc", 'VALUE "ProductName", "RustDesk" "\\0"', f'VALUE "ProductName", "{B["appName"]}" "\\0"', 1),
    # --- About box: our notice first, RustDesk's copyright kept ---
    ("flutter/lib/desktop/pages/desktop_setting_page.dart",
     "'Copyright © ${DateTime.now().toString().substring(0, 4)} Purslane Tech Pte. Ltd.\\n$license',",
     f"'Copyright © ${{DateTime.now().toString().substring(0, 4)}} {B['company']}\\n'\n"
     "                                'Based on RustDesk, Copyright © ${DateTime.now().toString().substring(0, 4)} Purslane Tech Pte. Ltd.\\n$license',", 1),
    # --- links shown to users ---
    ("flutter/lib/desktop/pages/desktop_setting_page.dart", "launchUrlString('https://rustdesk.com/privacy.html');", f"launchUrlString('{B['privacyUrl']}');", 1),
    ("flutter/lib/desktop/pages/desktop_setting_page.dart", "launchUrlString('https://rustdesk.com');", f"launchUrlString('{B['websiteUrl']}');", 1),
    ("flutter/lib/desktop/pages/install_page.dart", "https://rustdesk.com/privacy.html", B["privacyUrl"], 2),
    ("flutter/lib/desktop/pages/desktop_home_page.dart", "https://rustdesk.com/download", B["downloadUrl"], 1),
    ("flutter/lib/desktop/pages/connection_page.dart", 'const url = "https://rustdesk.com/pricing";', f'const url = "{B["websiteUrl"]}";', 1),
]


def main() -> None:
    check_only = "--check" in sys.argv
    changed, pending = 0, []
    for rel, old, new, count in EDITS:
        path = ROOT / rel
        try:
            with path.open(encoding="utf-8", newline="") as fh:  # newline="": keep CRLF/LF exactly as upstream
                text = fh.read()
        except FileNotFoundError:
            sys.exit(f"ERROR {rel}: file not found")
        except UnicodeDecodeError:
            sys.exit(f"ERROR {rel}: not UTF-8, edit it by hand")
        if new in text and (old not in text or old in new):
            continue  # already applied
        found = text.count(old)
        if found != count:
            sys.exit(f"ERROR {rel}: expected {count} occurrence(s) of {old!r}, found {found} — upstream changed, update rebrand.py")
        if check_only:
            pending.append(rel)
            continue
        path.write_text(text.replace(old, new), encoding="utf-8", newline="")
        changed += 1
    if check_only:
        print("Pending edits in: " + ", ".join(sorted(set(pending))) if pending else "All InfinityDesk edits are applied.")
        sys.exit(1 if pending else 0)
    print(f"{changed} edit(s) applied, {len(EDITS) - changed} already in place.")


if __name__ == "__main__":
    main()
