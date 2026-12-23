# Nova_OS V3 — Master Build Prompt

Project repository: https://github.com/hansithwin8/Nova_OS  
Official website: https://hansithwin8.github.io/Nova_OS/  
Website source: `docs/index.html`  
Project contact: hansithwin8@gmail.com  
Brand: **Nova_OS**, developed under **Real Executers**.

You are working on Nova_OS, an independently developed Debian-based Linux distribution. Treat the existing repository as the source of truth: inspect its build scripts, package lists, installer, desktop configuration, branding assets and website before changing anything. Do not assume a file path or replace working components blindly. Preserve existing V1/V2 release assets and current website functionality unless a change is explicitly required.

This document is a product and engineering specification, not evidence that any feature is already implemented. Build incrementally, test every component, and clearly label unfinished or experimental features.

---

## 1. Overall V3 direction

Nova_OS V3 must be a substantial redesign, not a small V2/V2 Pro update.

Primary goals:

- Lightweight-first desktop experience for older and lower-resource computers, including legacy systems around the 2007 era.
- Dark, minimal visual identity with consistent Nova_OS / Real Executers branding.
- Reliable installer with safe hardware and firmware detection.
- Working native terminal and system tools.
- Optional compatibility layers for applications from other operating systems.
- First-boot setup (OOBE) with optional Nova Account sign-in for beta updates.
- Useful, low-overhead system monitoring and malware scanning tools.

Hyprland is discontinued as a Nova_OS desktop choice. Do not make it a dependency of V3. Offer lightweight desktop environments and test them on low-memory hardware. Keep the desktop modular so users can select an environment during installation.

Do not promise that every old PC or every foreign-OS application will work. Publish tested hardware and application compatibility information.

## 2. Boot experience and login

### Live installer environment

- The live environment should automatically log in to a restricted, non-root live user so the user reaches the installer without typing credentials.
- Do not expose an administrative/root shell through auto-login.
- The live session must launch the Nova_OS installer clearly and reliably.
- Use Plymouth (or an equivalent supported splash system) for a quiet graphical boot.
- During normal boot, hide verbose text boot output and show a centered spinning progress indicator, with the **Real Executers** logo/wordmark positioned above it.
- Use the repository's genuine Real Executers logo asset. Do not redraw or substitute a different brand mark.
- Keep diagnostic logs available locally and provide a safe way to reveal boot details (for example, an Esc key or boot menu option). Do not suppress kernel errors, emergency prompts or important failure messages when the system needs user intervention.
- Respect firmware boot mode and Secure Boot constraints. Do not claim Secure Boot support unless the actual boot chain is signed and tested.

### Installed system login

- Do not silently enable permanent auto-login on the installed system.
- During OOBE, let the user create a local account and choose whether to enable auto-login. Default to secure password-based login.
- Ensure the display manager, session and user services start reliably after installation.

## 3. Installer

Build a graphical installer with clear progress, accessible controls, error reporting and a review screen before any disk changes.

### Firmware and disk detection

- Detect whether the machine booted in UEFI or legacy BIOS mode using reliable system interfaces (for example, EFI variables and firmware boot state); do not infer from the disk partition table alone.
- Detect disks, partition tables, filesystems, RAM, CPU architecture, graphics hardware and available storage.
- Detect GPT/MBR and explain the appropriate bootloader installation plan.
- Handle UEFI and legacy BIOS installation paths separately.
- Detect existing operating systems and partitions where practical.
- Offer erase-disk, install-alongside/manual partitioning only when the implementation can do so safely.
- Never format, repartition or overwrite a disk without explicit user confirmation.
- Clearly identify the target disk by model, capacity and device path. Never preselect a disk silently.
- Preserve existing data when the user chooses a non-destructive option. If safe dual-boot installation cannot be guaranteed, say so and stop rather than guessing.
- Validate power, free space, filesystem and bootloader prerequisites before installation.
- Provide a detailed summary of planned disk changes and require a final confirmation.

### Desktop environment selection

Let the user choose an available desktop environment during installation. Keep the selection modular and show a short description plus approximate resource profile. Offer a sensible lightweight default. Only list environments that are actually packaged, tested and supported by the current build. Ensure the installer installs the selected environment and configures the correct display manager/session. Provide a safe fallback if the chosen desktop fails to start.

### Kernel

- Use a maintained **6.x Linux LTS kernel** selected at build time after checking the official kernel.org long-term support status.
- Pin and document the exact kernel package/version used in each ISO.
- Prioritize compatibility, security updates and stable hardware support. Do not assume that an older kernel is automatically faster.
- Test boot, storage, Wi-Fi, graphics, suspend and input devices on representative older and newer hardware.
- Make kernel updates maintainable through the distro's package/update process.

## 4. Desktop design

### Visual system

- Dark theme by default, including dark panels, dialogs, icons and system applications.
- Avoid a heavy blur/glass-first design. Keep effects optional and lightweight.
- Use consistent spacing, typography, icon sizing, focus states and accessible contrast.
- Use the Real Executers logo only where appropriate; do not distort it.

### Lockscreen

- Design a minimal lockscreen inspired by Niagara Launcher's information hierarchy, but do not copy its proprietary assets or exact interface.
- Place a large clock in the center of the screen.
- Use a dark background and dark-theme iconography with enough contrast to remain readable.
- Include date, notifications and unlock controls without clutter.
- Ensure keyboard navigation, screen-reader labels and reliable session locking.
- Do not expose private notification contents on the lockscreen by default.

### Default browser and search

- Set a maintained, security-updated browser as the default (prefer Firefox ESR or another suitable supported browser).
- Configure **DuckDuckGo** as the default search engine.
- Do not bundle an unmaintained browser or disable browser security updates.
- Make changing the default browser/search engine straightforward.

## 5. Nova Terminal — must actually work

Create a real terminal emulator, not a decorative mockup or fake command interface.

Requirements:

- Use a maintained terminal widget/backend (for example, VTE where appropriate) and a real PTY.
- Launch the user's configured shell, with Bash available by default.
- Correctly handle command execution, arguments, quoting, pipes, redirection, environment variables, exit codes, working directories, signals, interactive programs, resize events, Unicode, copy/paste and scrollback.
- Support multiple tabs or windows if this can be done without making the application heavy.
- Support standard terminal colours and a readable dark theme.
- Never evaluate shell commands through unsafe string concatenation. Pass arguments safely and let the user's shell interpret commands.
- Do not run as root by default. Provide an explicit, auditable privilege escalation path using the system's normal `sudo`/polkit mechanisms.
- Show real errors from the shell and terminal backend; do not swallow them.
- Include automated tests for command execution, exit status, pipes, redirection, interactive input, resize and Unicode.
- Run static analysis, formatting, build checks and tests. Fix compiler errors, warnings that indicate real defects, runtime crashes and packaging problems before calling the app complete.

The terminal must not invent its own shell syntax. It should execute the user's actual shell, so valid Bash commands behave like Bash and invalid commands return the shell's genuine error.

## 6. Nova Settings

Build a functional settings application with real system integrations, not placeholder switches.

Prioritize:

- Appearance and theme.
- Display and resolution.
- Keyboard, mouse and touchpad.
- Network and Bluetooth (where supported).
- Sound.
- Users and login preferences.
- Date, time and language.
- Updates and repositories.
- Default applications.
- Desktop environment/session information.
- Privacy and security status.

Use existing system services and supported configuration APIs. Validate settings before applying them and provide clear errors. Do not invent settings that do not change system state.

## 7. Application compatibility and package handling

Create a transparent application manager/runner that detects file type, architecture, dependencies and compatibility requirements. Do not claim native support when an application is actually running through a compatibility layer, container or virtual machine.

Target formats:

### Linux-native packages

Support the distribution's native package format and repositories as the primary installation method. Use signed repositories, package metadata, dependency resolution, rollback/recovery where feasible and clear uninstall behaviour.

### Windows formats

- `.exe`: support compatible applications through Wine or another maintained compatibility layer.
- `.msi`: use the appropriate Wine installer mechanism when compatible.
- `.msix`: treat as experimental; document limitations and do not claim universal support.
- Isolate application prefixes/containers where practical so dependencies for one app do not corrupt another.
- Provide per-application compatibility settings and clear uninstall data.

### Android

- `.apk`: support only through a compatible Android runtime/container such as Waydroid, when the hardware, kernel and graphics stack support it.
- Detect unsupported architectures and missing kernel features before offering installation.
- Do not install Android packages directly into the host Linux filesystem as if they were native Linux packages.

### macOS

- `.dmg` and `.pkg`: do not claim native Linux execution. These formats are designed for macOS. Offer inspection/extraction only where safe and legally permitted, or explain that a macOS environment/virtual machine on compatible hardware may be required. Never promise that arbitrary macOS apps can run on Linux.

### Per-application OS/runtime version

For every imported app, record the source format, architecture, required runtime/compatibility layer, selected runtime version, install location, dependencies and compatibility notes. Allow a user to select a supported runtime version per app when multiple versions are available. Keep app data isolated where possible and make it clear that this is a compatibility runtime, not a full copy of the original operating system.

Never run downloaded installers automatically. Show publisher/source, file type, requested permissions and compatibility warnings, then ask the user to confirm. Verify signatures/checksums when available.

## 8. First-boot setup (OOBE) and Nova Account

Create a one-time OOBE wizard that launches after the first successful installation boot.

Suggested flow:

1. Welcome to Nova_OS.
2. Select language, region, keyboard and time zone.
3. Create or confirm the local user account.
4. Configure privacy and update preferences.
5. Offer optional Nova Account sign-in to receive beta-update access and account-linked beta information.
6. Explain what signing in does and what data is sent.
7. Finish and enter the desktop.

Nova Account sign-in must be optional. Include a clear **Skip for now** action. Skipping must not block desktop access, local account use, normal security updates or stable releases.

The OOBE must run only once after a successful installation. Persist a reliable completion marker in the installed system. Do not show the wizard every day or on every login. Provide a way to reopen relevant setup pages from Nova Settings. If the user skips Nova Account, allow them to sign in later from Settings.

Do not confuse the local Linux user account with the online Nova Account. The online account is only for services such as beta updates; it must not replace or silently change the local login credentials.

### Nova Account authentication

- Reuse the existing Nova website authentication project where practical: Supabase Auth at the existing project configured for the website.
- Support email/password and OAuth sign-in using Supabase's supported OAuth flow.
- Use the OAuth authorization-code flow with PKCE where supported; validate state/nonce and redirect URIs through the provider/Supabase configuration.
- Store tokens using the operating system's secure credential store (Secret Service/libsecret or another supported keyring). Do not store access or refresh tokens in plaintext files, logs, command-line arguments or shell history.
- Request only the minimum scopes needed for identity and beta access.
- Do not embed OAuth client secrets, Supabase service-role keys or privileged credentials in the desktop application or static website.
- Handle expired sessions, revoked access, offline use, cancellation and sign-out safely.
- Never make the user's online Nova Account password equal to their Linux password.
- Beta downloads and privileged beta actions must be authorized server-side. Hiding a website section in JavaScript is not access control.

## 9. Nova website — OAuth option

The official website is:

https://hansithwin8.github.io/Nova_OS/

The current website source is `docs/index.html`. Preserve the existing dark design, logo, V1/V2/V2 Pro download links, USB Flasher preview, Beta Program section, copyright notice and vibe-coded bug-report note.

Add an OAuth option to the existing Nova Account login/create-account dialog alongside email/password. Use the existing Supabase Auth project and its OAuth provider integration rather than inventing a custom password/token system.

Implementation requirements:

- Add a clearly labelled **Continue with [provider]** button (or provider buttons if multiple providers are configured).
- Use the official Supabase JavaScript client and `supabaseClient.auth.signInWithOAuth(...)` with a fixed, allowlisted redirect destination on the official website.
- Configure provider credentials and allowed redirect URLs in the Supabase dashboard. Do not put provider client secrets or service-role keys in `docs/index.html`.
- Handle the OAuth callback, loading state, cancellation, provider errors and successful session restoration.
- Keep the existing email/password sign-in and sign-up working.
- Keep Beta Builds hidden until a valid authenticated session exists, and show/hide it consistently on refresh, sign-in and sign-out.
- Do not treat a matching email address as proof of owner/admin status.
- Keep beta-build authorization and any future upload/admin controls on a trusted server-side policy or function with row-level security. Never trust a frontend-only role flag.
- Document the provider setup steps, redirect URLs and required Supabase dashboard configuration.
- Test the deployed GitHub Pages website, not just a local HTML preview.

Do not claim OAuth is operational until the provider is enabled in Supabase, redirect URLs are configured and a real sign-in round trip has been tested. If provider credentials or dashboard access are unavailable, implement the safe client integration and clearly document the remaining dashboard setup rather than fabricating credentials.

## 10. Nova Task Manager

Build a lightweight task/system monitor showing:

- Running processes.
- CPU usage.
- Memory and swap usage.
- Disk usage and activity where available.
- Network activity where available.
- Process owner, PID and resource consumption.
- Search/filter and sort.
- Safe process termination with confirmation and permission checks.

Use efficient system interfaces such as procfs/systemd APIs. Refresh at a sensible interval and avoid constant high-frequency polling. Do not require root for ordinary monitoring. Privileged actions must use polkit or an equivalent explicit authorization mechanism.

## 11. Lightweight open-source security / antivirus app

Provide a low-overhead security center with an open-source scanning engine. Prefer an established project such as ClamAV rather than writing a new antivirus engine.

- Keep real-time scanning optional; do not impose a heavy always-running scanner on low-resource computers.
- Provide on-demand scans of selected files, folders and removable media.
- Allow scheduled scans with user-controlled frequency.
- Update malware signatures through a trusted, verifiable update process.
- Show scan progress, detections, quarantine actions and logs.
- Quarantine rather than silently delete detected files; require confirmation before removal.
- Avoid scanning system paths in a way that makes the system unusable.
- Explain that no antivirus can guarantee detection of all threats and that Linux malware protection is layered: signed updates, least privilege, sandboxing and safe downloads matter too.
- Benchmark idle RAM/CPU and scan performance on a 4 GB RAM legacy test machine.
- Do not advertise the app as lightweight until measurements support that claim.

## 12. Website and project integration

Keep the website aligned with the real state of the project:

- Clearly distinguish released V1/V2/V2 Pro downloads from V3 roadmap items.
- Add Nova Account OAuth UI only when backed by a working authentication flow.
- Explain that Nova Account is optional and used for beta-program access.
- Keep official contact email: hansithwin8@gmail.com.
- Preserve the existing Real Executers logo asset and current site navigation.
- Do not publish secrets, private keys, passwords or service-role credentials.
- Do not publish untested download links or describe planned features as finished.

## 13. Engineering, performance and release quality

- Inspect the current repository and build system before editing.
- Keep changes modular and document new services, packages and systemd units.
- Prefer maintained, open-source dependencies with compatible licences.
- Minimize background services, RAM use, disk use and startup latency.
- Test on a virtual machine and representative physical hardware, including legacy BIOS and UEFI systems.
- Include tests for installer safety, partition detection, bootloader selection, OOBE one-time behaviour, OAuth session handling, terminal behaviour, app installation/uninstallation, task manager permissions and security scanning.
- Test failure paths: interrupted installation, network loss, missing firmware, insufficient disk space, unsupported GPU, cancelled OAuth and corrupted package metadata.
- Run linters, static checks, build tests and integration tests. Fix actual errors rather than hiding them.
- Provide reproducible build instructions and checksums for release ISOs.
- Keep a changelog and record exact package/kernel versions.
- Do not overwrite the user's data or existing release artifacts.
- Do not claim a feature works until it has been tested on the relevant hardware/software path.

## 14. Required delivery order

Implement in small, reviewable milestones:

1. Repository audit and reproducible baseline build.
2. Kernel/firmware detection and installer safety design.
3. Lightweight desktop selection and base session.
4. Plymouth boot splash and live-session auto-login.
5. Working Nova Terminal.
6. Nova Settings.
7. Task Manager.
8. OOBE with optional Nova Account.
9. Supabase OAuth integration in the website and desktop client, after provider configuration.
10. Native package manager and compatibility-runner framework.
11. Optional ClamAV-based security center.
12. Lockscreen, icons, DuckDuckGo default search and final theme polish.
13. Hardware testing, performance measurements, documentation and release packaging.

At each milestone, report:
- Files changed.
- Packages/services added or removed.
- Commands used to build and test.
- Test results and known limitations.
- Any manual configuration still required.

**Final principle:** Nova_OS V3 should be lightweight, honest about compatibility, safe to install, and genuinely functional. Prefer a smaller set of reliable features over a large collection of non-working placeholders.
