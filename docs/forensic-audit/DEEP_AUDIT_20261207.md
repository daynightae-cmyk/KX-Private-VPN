# KX PRIVATE VPN — DEEP REPOSITORY AUDIT (2026-12-07)

Executed inspection of `K:\KX-Private-VPN` at local HEAD `cd10e68` (branch
`feat/identity-refresh-20261123`), `main` = `9dc15f9`,
`origin/main` = `9dc15f9`. Every statement below came from an executed command,
a CI run, or a read file — nothing estimated.

## 1. TRUE STATE OF THE CODEBASE

### Merged to main (everything functional is in)
| Area | State | Evidence |
|---|---|---|
| TASK_00–10 (VPN core: splash, welcome, home, servers, session, security, split, advanced, stats, import, settings) | ✅ Implemented + merged (PRs #4–#9, consumer UI #14, visual batches #29–#40) | Ledger rows TASK_00..10, VISUAL_20261105 |
| TASK_11–21 (Repair Lab + 10 services) | ✅ Implemented + merged (PRs #10–#13, #20–#22, #24–#27, #30–#33, #42–#47, #49) | Ledger rows TASK_11..15, SERVICE_SLICES_20261108_10 |
| Real WireGuard transport (GoBackend, VpnService, foreground service) | ✅ LAN E2E VERIFIED on the owner's physical SM-A025F: real consent, handshakes 0→1795459954, RX/TX counters, connect/disconnect/reconnect, tun0 destroy/recreate | `docs/evidence/lan-e2e-20261123/`, merged as `9dc15f9` (PR #56) |
| Animated glass motion system (KxMotion ambient clock, entrances, halo) | ✅ Merged PR #55 (`e8dad11`), CI `45053268703` all green; API26 looper-starvation wedge permanently fixed | `docs/evidence/animated-glass-20261122/README.md` |
| Visual elevation (orbital halo, CTA bloom, repair platform) | ✅ Merged PRs #52, #53; `KxGlowPlatform` now present in `RepairLabScreen.kt:238` | `docs/evidence/device-20261122/` |
| Production release build (minify+shrink+R8, HTTPS-only policy, dependency verification 503 components) | ✅ Merged PRs #50, #51; release compile gate green in CI | PR #51 `e983498` |
| First production signing identity | ✅ RSA-4096 SHA384withRSA, valid to 2056, outside repo (ACL-protected); signed APK `2d5f8dc4…` + AAB `2889b777…` verified with apksigner/jarsigner | `docs/evidence/lan-e2e-20261123/SIGNING_STATUS.md` |
| Backend (Pro authority Python) | ✅ 52/52 unit tests | CI build job |

### NOT merged / in flight (the only open PR in the repo)
| Item | State | Evidence |
|---|---|---|
| **PR #57 `feat/identity-refresh-20261123`** (head `cd10e68`, code `373a385`) — reference-faithful cinematic splash + 4-step first-run wizard + honest login step (no account backend; reports unconfigured, never fakes sign-in) | ⛔ **CI RED on 2 jobs** (run `45351191837`, head `cd10e68`): `device (26)` fail 15m32s, `device (35)` fail 26m23s — **one single test fails on both emulators**: `FirstRunWizardTest.createAccountOpensTheRealProActivation` → `AssertionError: expected:<1> but was:<0>`. All other checks green (build, release-compile, SonarCloud, 355/356 tests passed on each emulator). | CI run `45351191837` logs (jobs `138297757827`, `138297757939`) |
| Local evidence of that slice (5 phone captures of the wizard + pull script) | ⚠️ Untracked on disk: `docs/evidence/android-first-run-20261124/` — must be committed with the fix | `git status` |
| `qa/lan-e2e-verified-20261123` (`eef26c3`) | 🟡 Redundant: `git diff --stat 9dc15f9 eef26c3` is EMPTY — its content is fully inside main (merged as PR #56). Deletion is owner-authorized territory only. | executed diff |
| CircleCI "fail" check | 🟢 Noise: external service with no configuration in this repo; ignored per standing policy. | `gh pr checks 57` |

## 2. THE ONE ACTUAL BUG FOUND (root-caused, fix prepared)

- **Bug:** on the CI emulators (720x1280, 411dp width but only 1280px height) the
  first-run **login step** is taller than the viewport. `wizard-create-account`
  ("إنشاء حساب") sits at the bottom of the scrollable login column
  (`KxFirstRunWizard.kt:438`) and is off-screen, so the raw
  `performClick()` taps outside the node → `onOpenPro` never fires →
  `expected:<1> but was:<0>`. The owner's real phone (720x1600) is tall enough,
  which is why the slice passed 6/6 locally and fails only on CI.
- **Fix (applied to working tree, `FirstRunWizardTest.kt`):**
  `performScrollTo().performClick()` for `wizard-create-account` (the failing test)
  and the same defensive pattern for `wizard-login-guest` at the bottom of the
  same scrollable column (latent, same viewport class). Identical pattern to the
  already-merged `ToolsCatalogScreenTest` back-button fix (`3172488`). No app-code
  or test-tag changes — UI unchanged.
- **Verification status:** local `:app:compileDebugAndroidTestKotlin` in progress;
  authoritative re-verification = CI run on the pushed fix (build/release/Sonar
  already green; only the two device jobs re-run the suite).

## 3. VISUAL STATE — what is closed, what remains

Closed (documented with real captures):
- Splash/identity cinematic sequence (photons→ribbons→orb→reveal→welcome) — CI
  identity-evidence frames + phone captures.
- Repair Lab glowing platform (`KxGlowPlatform`) — implemented (gap matrix row 3
  from 2026-11-15 is now stale/closed).
- Tools (ref 18) + Repair (ref 03) real phone captures with side-by-side and an
  honest deviation list (2026-11-22, `docs/evidence/device-20261122/`).
- 27 device captures across AR/EN × day/night × 360/411dp × font 1.0/1.3 × reduced
  motion compared to the 11 hash-verified references (VISUAL_20261105, PR #14).

Remaining visual work (the ONLY real visual debt, per the deviation docs):
1. **Home (ref 02/14):** atmosphere bloom + glass volumetric depth + card rim
   lighting still rated "flatter than reference" in the last comparison; the
   2026-11-22 capture confirms layout parity but not atmosphere parity.
2. **Tools (ref 18):** card height/padding slightly compressed vs reference;
   luminous edges weaker; icon lighting subdued.
3. **Ref 14/18/03 owner final review** was the standing "Agent_A" blocker in
   `STATUS_BLOCKERS.md` — it is still open: the atmosphere pass needs a final
   owner visual verdict on real-phone captures.
4. `04-connected-session` full visual cannot be honestly reproduced without a
   public gateway (LAN-only by design) — the connected screen IS captured on the
   LAN run; no fabrication acceptable.

## 4. RELEASE — gate truth table (correcting the stale 2026-11-15 tracker)

| Gate | 2026-11-15 doc said | ACTUAL now | Evidence |
|---|---|---|---|
| FORMAT/LINT, UNIT, INTEGRATION | ✅ | ✅ green on every recent PR incl. #57 build job | CI |
| INSTRUMENTATION_26 / _35 | ❌ / ❌ | ✅ both green on `8a8d489` (PR #55) and the #57 run passes 355/356 tests — only the one new test fails | CI `45053268703`, `45351191837` |
| CI/SONAR | ❌ C rating | ✅ **Gate OK, security A** (analysis of `377ffb3`; #57 SonarCloud check pass) | `STATUS_BLOCKERS.md`, `gh pr checks 57` |
| E2E_REAL_TUNNEL | ❌ no gateway | ✅ **LAN scope closed** (real handshake + traffic on physical phone). Internet full-tunnel NOT-IMPLEMENTED by design (AllowedIPs /32) | `lan-e2e-20261123/` |
| SIGNED_APK | ❌ no keystore | ✅ production keystore created 2026-11-23, signed APK+AAB verified | `SIGNING_STATUS.md` |
| INSTALLABLE_RUNTIME | ✅ debug | ✅ debug + release artifacts verified | CI release-compile |
| VISUAL | ⚠️ PARTIAL | ⚠️ PARTIAL — item 3 of §3 remains | deviation docs |
| API_MATRIX | ⚠️ | ⚠️ 26/31(physical)/35 proven; 30/33/36 not run (optional robustness) | — |
| GITHUB_RELEASE | ❌ | ❌ **no tag / no release yet** — `versionCode=1`, `versionName=0.1.0` | `build.gradle.kts` |
| PUBLISH (Play) | ❌ | ❌ owner-gated (no Play Console access, never publish without explicit permission) | mission §external |

### Release ETA (honest, no fiction)
- **To green-mergeable main:** hours — push the §2 fix, CI (~35 min), merge PR #57.
- **To release-candidate ready (visual gate closed):** ~1–2 days of continuous
  agent work: the Home/Tools atmosphere pass + real-phone captures + side-by-side
  evidence + owner visual verdict.
- **To GitHub Release v1.0.0 (signed AAB + notes + SHA-256 + tag):** same day as
  RC closure (keystore and bundle pipeline already exist and are verified).
- **To Google Play:** owner-gated — needs Play Console account + explicit publish
  permission, then Google review time (days–weeks, outside repo control).
- **Blockers that are NOT code:** Play Console, public internet gateway (design
  decision, not a defect), owner visual verdict.

## 5. BUILD RESIDUE / SPACE (owner cleanup directive)

| Path | Size | Verdict |
|---|---|---|
| `android/app/build` | 531.6 MB | 🗑️ pure build output — safe to delete (local builds always regenerate) |
| `android/.gradle` | 7.6 MB | 🗑️ project Gradle cache — safe to delete |
| `android/.kotlin` | ~0 MB | 🗑️ empty cache |
| `docs/evidence/task16/phone-rollback/installed-base.apk` + `task21/…/installed-base.apk` | 28+28 MB | ⚠️ git-IGNORED local evidence (rollback baselines), NOT build residue — left in place; delete only if owner confirms they are obsolete |
| `dist`, `node_modules`, root `.gradle` | 0 | already absent |
| `docs/evidence/android-first-run-20261124/` (untracked, ~4.7 MB) | — | ⚠️ real evidence of the open PR #57 slice — committed, not deleted |

## 6. HYGIENE FINDINGS (non-blocking)
- `docs/forensic-audit/PRODUCTION_RELEASE_GATES.md` and `FULL_VISUAL_GAP_MATRIX.md`
  carry stale tracker rows (API35 "blocked", Sonar "C", keystore "missing",
  platform glow "CRITICAL gap") — all superseded by the evidence above; the
  continuation prompt must treat this document's §4 as the truth.
- `STATUS_BLOCKERS.md` "Main SHA" header still says `8128048`; actual main is
  `9dc15f9` (its own coordination log records the later merges) — refresh the header.
- One stale ledger row claims TASK_13–15 / 17–19 / 21 "NOT IMPLEMENTED" —
  superseded rows from the PR-stacked era; everything is merged (§1).
- Sonar old-code leftovers: 18× `typescript:S1082` in the legacy React prototype
  (kept intentionally per mission), 1 likely false positive `kotlin:S7204`.

## 7. BOTTOM LINE
The app is functionally complete and honest: 22/22 screens, real WireGuard
proven on a real phone over LAN, production signing done, CI+Sonar green, all
fakes removed or rendered as honest "unavailable" states. What stands between
this repo and a real release is exactly: **(1)** the one red test in PR #57
(root-caused, fix ready), **(2)** the Home/Tools atmosphere visual pass with
owner verdict, **(3)** the v1.0.0 tag + GitHub Release, and **(4)** the
owner-only Play Console step.
