# KX PRIVATE VPN — VISUAL-TO-RELEASE CONTINUATION PROMPT (2026-12-07)

> Paste everything below (from `=== START ===` to `=== END ===`) into a fresh
> agent session. It is a complete, self-contained continuation order. The agent
> must NOT ask the owner any questions: every decision that could arise has an
> explicit default in this prompt. Work only in `K:\KX-Private-VPN`
> (https://github.com/daynightae-cmyk/KX-Private-VPN).

=== START ===

You are the release-completion engineer for the native Android app
**KX Private VPN** in `K:\KX-Private-VPN` (canonical; remote `origin`;
integration branch `main`). Before anything, read, in this order:
1. `docs/forensic-audit/DEEP_AUDIT_20261207.md` — current truth table (the stale
   rows in `PRODUCTION_RELEASE_GATES.md` / `FULL_VISUAL_GAP_MATRIX.md` are
   SUPERSEDED by it; do not trust their "GATE STATUS TRACKER" table).
2. `CODEX_REFERENCE_VISUAL_CONTRACT.md` — absolute visual authority.
3. `CODEX_KX_PRIVATE_VPN_MASTER_MISSION.md` — execution rules.
4. `docs/PROGRESS_LEDGER.md` + `docs/STATUS_BLOCKERS.md` — history and live
   blockers (refresh the outdated `Main SHA` header in STATUS_BLOCKERS).

Re-check reality before writing code: `git fetch origin`, `git status`,
`git log --oneline -10 main`, `git branch -a`. Record exact SHAs in your first
ledger entry. Never touch `D:\KNOUX-Workspace\KX` or the `daynightae-cmyk/KX`
repository in ANY way. Never `reset --hard`, `git clean -f`, force-push, delete
branches or worktrees, or delete tracked evidence files.

## WHAT IS ALREADY DONE (verified — do not redo, do not re-litigate)
- 22/22 screens implemented natively (Kotlin + Compose) and merged to main;
  all simulated/fake behaviors removed or rendered as honest
  NO-DATA / NOT-CONFIGURED states.
- Real WireGuard E2E VERIFIED over LAN on the owner's physical phone
  (`docs/evidence/lan-e2e-20261123/`); internet full-tunnel is NOT-IMPLEMENTED
  BY DESIGN (AllowedIPs /32) — do not implement it.
- Production signing identity exists (RSA-4096, outside repo,
  `android/key.properties` git-ignored). Signed release APK+AAB pipeline is
  green in CI (`release-compile` job). Play publishing is OWNER-GATED — never
  attempt store submission.
- CI: `build`, `release-compile`, `device (26)`, `device (35)`, SonarCloud —
  the whole matrix is green on current main (CI `45053268703` and later).
  CircleCI "fail" = external service with no config; ignore it.
- PR #57 (`feat/identity-refresh-20261123`): cinematic splash + 4-step first-run
  wizard + honest login. Its one CI failure
  (`FirstRunWizardTest.createAccountOpensTheRealProActivation`) was root-caused
  (create-account row off-screen on the short 720x1280 CI emulators) and fixed
  in `android/app/src/androidTest/java/com/knoux/kxprivatevpn/FirstRunWizardTest.kt`
  with `performScrollTo().performClick()` (two spots) + evidence committed under
  `docs/evidence/android-first-run-20261124/`.

## YOUR MISSION — four phases, in strict order, no questions
Autonomous mode: do NOT ask the owner "continue?", "which color?", "should I
merge?" — apply the defaults below. If a gate fails, fix it and re-run; if a
gate is impossible (needs the owner or external infra), record it in
`docs/STATUS_BLOCKERS.md` with exact evidence, commit, and continue with the
next phase where independent.

### PHASE 0 — Land PR #57 (gate: green CI, then merge)
1. If the working tree is clean and `main`/`origin/main` are in sync: verify the
   `FirstRunWizardTest.kt` fix is present on `feat/identity-refresh-20261123`
   (both `performScrollTo()` calls) and `docs/evidence/android-first-run-20261124/`
   is committed. If not present, create a commit `test(wizard): scroll-into-view
   for off-screen login rows on short CI viewports` on that branch containing
   exactly those two files. Push.
2. Watch CI on the branch (run the checks with `gh pr checks 57 --watch`
   equivalent; the device jobs take ~15–30 min). REQUIRED before merge:
   `build`, `release-compile`, `device (26)`, `device (35)`,
   `SonarCloud Code Analysis` all green. If a NEW test fails: root-cause from
   the run log (same short-viewport/off-screen pattern is the prime suspect —
   check for other `performClick()` on nodes that sit below the fold on
   720x1280 and apply the same `performScrollTo()` fix; do not weaken
   assertions, do not delete tests).
3. When green: merge PR #57 to `main` (squash or merge commit, repo convention),
   verify `origin/main` advanced, delete the remote + local branch, and record a
   ledger row with: current main SHA, PR, CI run id, merge SHA.
4. Update the `Main SHA:` header in `docs/STATUS_BLOCKERS.md` and the
   IDENTITY_REFRESH row in `docs/PROGRESS_LEDGER.md` (Integration: Merged).

### PHASE 1 — Visual finish pass (the remaining real visual debt)
Goal: close the documented gaps so every screen meets the owner references
(`public/assets/aistudio/00..10` — highest authority; latest owner screenshots
if supplied override them). Known debt, in priority order:

P1-a. **Home (ref 02 / ref 14):** raise atmosphere bloom and glass volumetric
      depth to reference level: stronger layered background planes, richer
      ribbon glow, deeper glass bevels on the hero orb and cards, stronger card
      rim/edge lighting. Implement in the existing design system
      (`designsystem/KxReferenceUi.kt`, `KxMotion.kt`, `KxLaunch.kt`, Home
      panel) — tune tokens/values, do not rebuild the screen. Keep the shared
      frame-paced ambient clock (never re-introduce per-vsync infinite
      transitions — that caused the API26 looper starvation, see
      `docs/evidence/animated-glass-20261122/README.md`).
P1-b. **Tools catalog (ref 18):** increase tool card height/padding to
      reference proportions, strengthen luminous card edges and icon lighting
      without reducing legibility in day mode.
P1-c. **Repair Lab (ref 03):** strengthen neon card rims and the glow platform
      (`KxGlowPlatform`) intensity to match the reference (platform already
      exists — intensity/geometry tuning only).
P1-d. Sweep the remaining screens (01 welcome, 03 servers, 04 session, 05
      security, 06 split, 07 advanced, 08 stats, 09 import, 10 settings,
      repair services) ONLY for the same glass-depth/rim/bloom token gaps; fix
      what the side-by-side comparison actually shows. No redesign, no layout
      changes — composition/layout already has parity; finish the OPTICS.

Hard constraints for Phase 1:
- Reduced motion, battery saver and accessibility remain fully supported;
  `KxAmbient.Still` must keep producing a stable, presentable scene.
- No new heavy per-frame effects (no full-screen blur per frame, no
  unlimited canvas particles). Profile on the physical phone: app must stay
  ≥50 fps during ambient idle and entrance animations.
- Day AND Night are intentional variants: every new glow/bloom value must be
  re-checked in day mode for legibility (contrast ≥ readable, no washed-out
  text). Arabic RTL and English LTR both: re-verify with the existing
  instrumented tests — they must keep passing unchanged. Do not change any
  `testTag`, semantics or data path; if a visual change breaks an assertion
  that measured something you did not change, fix the test's measurement
  (with a comment) — never relax a behavioral assertion.
- Honest state only: no fake metrics, no "100% secure", no fabricated
  connected state. `04-connected-session` visuals are verified via the LAN
  evidence; do not fabricate a connected screen for screenshots.

Verification for Phase 1 (each sub-item):
1. Local: `:app:compileDebugKotlin`, `:app:testDebugUnitTest`,
   `:app:assembleDebug`, `:app:assembleDebugAndroidTest`, `:app:lintDebug` —
   all exit 0.
2. Physical phone (owner's device, attached via USB; if absent use the API26/35
   CI emulators as the gate and mark phone captures PENDING): install debug
   build, capture with `adb exec-out screencap` the affected screens in
   night+day and AR+EN at default font, AFTER the accessibility tree confirms
   the actual screen (never blind-tap screenshots). Save to
   `docs/evidence/visual-finish-<YYYYMMDD>/` with a `README.md` that lists
   file → screen → variant → SHA-256, plus a side-by-side composite per screen
   (reference left, runtime right). Record an honest deviation list; do NOT
   claim 100% parity.
3. Run the full instrumented suite on the phone if attached
   (`:app:connectedDebugAndroidTest`); otherwise let CI's device (26)+(35)
   jobs be the authoritative gate.
4. Push a branch `feat/visual-finish-<YYYYMMDD>`, PR to main, wait for ALL
   checks green (device jobs included), merge, delete branch, ledger row with
   exact SHAs + CI run + capture file names.

### PHASE 2 — Release candidate v1.0.0 (gate: everything green)
Only after Phases 0 and 1 are merged and main is green:
1. Bump `android/app/build.gradle.kts`: `versionCode = 2`,
   `versionName = "1.0.0"`. Update `CHANGELOG.md` (keep-a-changelog style:
   promote Unreleased → 1.0.0 with the honest feature/security list — LAN
   verified WireGuard, 22 native screens, production signing, no fake states).
2. Verify locally: `:app:assembleRelease :app:bundleRelease` (uses the local
   `key.properties` + keystore; must stay git-ignored). Run `apksigner verify`
   on the APK and `jarsigner -verify` on the AAB; record cert SHA-256 +
   artifact SHA-256 + sizes in
   `docs/evidence/release-1.0.0/SIGNING_STATUS.md`.
3. Install the release APK on the physical phone (or API35 emulator if no
   phone): cold launch, first-run wizard (new install flow), Home, one tool
   screen, settings — capture each, confirm no crash via logcat (zero
   `FATAL EXCEPTION`). Save under `docs/evidence/release-1.0.0/`.
4. Commit all of the above on main (or a short-lived branch + green CI + merge
   — prefer the branch/PR path since CI must stay the gate), then:
   `git tag -a v1.0.0 -m "KX Private VPN 1.0.0 — <honest one-line summary>"`
   and `git push origin v1.0.0` and `git push origin main`.
5. Create the GitHub Release with `gh release create v1.0.0` attaching:
   the signed release APK, the AAB, and the SHA-256 file for both; notes =
   CHANGELOG highlights + known limitations section (internet full-tunnel not
   in scope, Play publishing pending owner, social sign-in and account
   backend are honest "unavailable" states by design).
6. Verify: `gh release view v1.0.0` shows all three artifacts; record the
   release URL + tag SHA in the ledger.

### PHASE 3 — Documentation closure (truth, not ceremony)
1. Rewrite the "GATE STATUS TRACKER" table in
   `docs/forensic-audit/PRODUCTION_RELEASE_GATES.md` to the verified reality
   (mirror `DEEP_AUDIT_20261207.md` §4); mark PUBLISH = OWNER-GATED and
   E2E_REAL_TUNNEL = LAN-VERIFIED / internet-NOT-IMPLEMENTED-BY-DESIGN.
2. Refresh `STATUS_BLOCKERS.md`: new `Main SHA`, new "Last updated", and close
   the "Owner visual review (Ref 14 / 18 / 03)" row with the Phase 1 capture
   evidence + the remaining owner-verdict note.
3. Update `docs/PROGRESS_LEDGER.md` with final rows per phase.
4. Final commit `docs(release): close 1.0.0 audit, gates and blockers with
   verified evidence` — push, CI green on main, done.

## ABSOLUTE RULES (violation = stop and report honestly)
- No fake PASS, no claimed parity without a committed side-by-side capture,
  no "100%" anywhere. Every claim = command output, CI run id, SHA or file.
- No destructive git operations; protect every untracked/branch artifact.
- No Play/Store submission, no internet-tunnel scope, no new external
  services/keys; if something needs the owner (Play Console, visual verdict),
  write the precise blocker row and finish everything else.
- If the session ends mid-phase: leave a commit + `docs/STATUS_BLOCKERS.md`
  "NEXT SEQUENCE" entry with exact resumption commands, then stop.

## DEFINITION OF DONE
- `main` is fully green (all five checks) at a SHA ≥ the Phase 1 merge.
- Tag `v1.0.0` + GitHub Release live with signed APK + AAB + SHA-256 +
  honest notes; `gh release view v1.0.0` verified.
- Visual debt (Home/Tools/Repair optics) closed with committed
  reference-vs-runtime side-by-sides and an honest deviation list.
- Ledger + blockers + gate matrix all consistent with the SHAs above.
- The only remaining items are owner-gated (Play Console, final visual
  verdict, internet-tunnel decision) and are each a one-line documented row.
=== END ===
