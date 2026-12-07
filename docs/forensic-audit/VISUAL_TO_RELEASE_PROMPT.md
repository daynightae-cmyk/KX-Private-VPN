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

### PHASE 0 — Land PR #57 — ✅ DONE (executed 2026-12-07)
Executed facts (do NOT redo): the `FirstRunWizardTest.kt` fix
(`hideKeyboard()` + `performScrollTo()`, plus the evidence commit
`docs/evidence/android-first-run-20261124/`) landed as `ab2b6b5` + `85daf60`
on `feat/identity-refresh-20261123`; phone-verified `OK (6 tests)` on a
physical itel A02 API 35 (the previous 1/6 failure reproduced there);
CI run `47896662879` **ALL GREEN** (build 6m09s, release-compile 3m48s,
device 26 15m38s, device 35 23m33s, SonarCloud pass — CircleCI "fail" is
the configured external-noise, ignored per repo policy); **MERGED as
`d2f1882`**, branch deleted local + remote, ledger row updated
(`e2355b2`). Continue from PHASE 1.

### PHASE 1 — Visual finish pass (measured from real side-by-sides, 2026-12-07)
Goal: close the OPTICS debt so every screen meets the owner references
(`public/assets/aistudio/00..10` — highest authority; latest owner screenshots
if supplied override them). The 2026-12-07 deep audit already opened the real
side-by-sides (ref 02 Home vs `animated-glass-20261122/device/final-01-home`,
ref 18 Tools vs `device-20261122/compare/ref18-vs-runtime-tools`, ref 03 Repair
vs `final-03-repair`). Findings are MEASURED, not "make it richer":

P1-a. **Home (ref 02 / ref 14):**
  1. **Hero orb scale + glow.** The reference hero orb fills ~65% of screen
     width and is the dominant element; the runtime orb reads smaller and dimmer
     in the hero zone. Raise the Home hero orb size and its `KxOrbAura`/
     `KxOrbitalHalo` intensity so the orb + rim are the clear focal point (tune
     the Home panel's hero box + `KxOrbAura(strength)` / `KxOrbitalHalo`
     alphas — do NOT change the splash/identity orb, which is a different size
     contract). Keep the power/status glyph and the honest `غير متصل` pill.
  2. **Metric-card rim lighting.** The reference Ping/Download/Upload/IP-Masking
     cards have a bright 3-pass neon rim (cyan→violet→pink) + a soft outer
     bloom. The runtime cards use a single 1.dp rim at low alpha. Strengthen
     `KxGlassPanel`'s night rim (raise the 3 rim alphas and add the same
     2-pass outer bloom the `KxGlowPlatform`/`neonSweep` already do) so the
     glass cards read luminous, while the day-mode rim stays high-contrast
     (white .98 top) — verify day legibility, not just night.
  3. **Hero-zone atmosphere bloom.** The reference has a wider violet bloom
     behind the orb and a brighter hero ribbon. Nudge the STANDARD
     `KxReferenceAtmosphere` corner-bloom alpha and the hero-ribbon core width
     up slightly (see the exact alpha/width values already in
     `KxReferenceUi.kt:160-340`) — keep the frame-paced ambient clock, never
     re-introduce per-vsync infinite transitions (that caused the API26 looper
     starvation, `docs/evidence/animated-glass-20261122/README.md`).

P1-b. **Tools catalog (ref 18):**
  1. **Card neon rims.** The reference 9 tool cards each carry a distinct bright
     neon rim (cyan / violet / pink per card) that is clearly brighter than the
     runtime's. In `ToolCard` (`ToolsCatalogScreen.kt:413`) raise the rim
     alpha/width and, where the entry already has an accent colour, drive the
     rim from that accent so each card glows its own hue (the reference does
     exactly this). Do not add per-card blur.
  2. **Card height / padding.** The reference cards are a bit taller with more
     vertical padding (title + 2-line body sit with breathing room). Bump the
     ToolCard inner padding and the icon-tile size to match, keeping the
     two-column grid and the `fontScale >= 1.3f` single-column fallback intact.
  3. **Icon-tile glow.** `KxGlassIconTile` icons read dimmer than the reference
     luminous glyphs — raise the icon tile's inner glow / rim slightly.

P1-c. **Repair Lab (ref 03):**
  1. **Glow platform intensity.** `KxGlowPlatform` (`KxReferenceUi.kt:608`) is
     present but reads softer than the reference's hot portal floor. Raise the
     hot-core alpha and the outer bloom radius a step; keep it a Canvas draw
     (no RenderEffect).
  2. **Service-card neon rims.** Same rim treatment as P1-b/1 for the ten
     repair service cards in `RepairLabScreen.kt`.

P1-d. Sweep the remaining screens (01 welcome, 03 servers, 04 session, 05
      security, 06 split, 07 advanced, 08 stats, 09 import, 10 settings,
      repair services) ONLY for the SAME token gaps that P1-a/b/c prove (rim
      alpha, bloom, platform). Fix what a side-by-side actually shows; if a
      screen already matches, leave it. No redesign, no layout/composition
      changes — composition/layout already has parity; finish the OPTICS only.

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
