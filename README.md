# Nova_OS

A Linux OS designed to be simple, flexible and compatible.

Nova_OS is a Linux distribution based on Debian, developed to be a 'next generation' desktop, with a dark graphical theme, modified core operating system tools and AI features.

Developed independently, to allow a flexible Linux desktop.

<p align="left">
  <img src="https://img.shields.io/github/stars/hansithwin8/Nova_OS?style=flat-square&label=Stars" alt="GitHub stars">
  <img src="https://img.shields.io/github/forks/hansithwin8/Nova_OS?style=flat-square&label=Forks" alt="GitHub forks">
  <img src="https://img.shields.io/github/issues/hansithwin8/Nova_OS?style=flat-square&label=Issues" alt="GitHub issues">
  <img src="https://hits.sh/github.com/hansithwin8/Nova_OS.svg?style=flat-square&label=Repository%20views" alt="Approximate repository page hits">
</p>

---

## Releases

| Feature | Nova_OS V2 | Nova_OS V2 Pro |
|---|---|---|
| Debian-based system | Yes | Yes |
| Custom desktop | Yes | Yes |
| Nova AI | Yes | Yes |
| Graphical installer | Yes | Yes |
| Universal app runner | No | Yes |
| Universal application runner | No | Yes |
| Extended application compatibility work | No | Yes |
| Gaming runtime and compatibility work | No | Yes |

---

## ISO Login Credentials

The default login credentials for the Nova_OS installer/live ISO are:

| Field | Value |
|---|---|
| Username | `nova` |
| Password | `nova` |

Both the username and password are `nova`. These are default credentials for the installer/live ISO environment; change the password after installation.

---

## Nova_OS V2

Nova_OS V2 is an evolution of the original Nova_OS.

Features include:

- A modern Linux desktop, with a custom dark graphical theme.
- Nova AI; an AI client built into the operating system, with support for a variety of different AI 'providers'.
- Provider flexibility through configurable API credentials.
- Custom API endpoints, including OpenAI-compatible APIs.
- A graphical installer.
- A customized Debian Linux foundation.

### Nova AI

With Nova AI, you have the option to select which AI provider you want to use, rather than being locked in to one.

It supports:

- Multiple AI providers.
- Custom API endpoints.
- OpenAI-compatible APIs.
- User-configurable provider connections.

The user can select the provider(s) that they want to use, and set up the appropriate connection(s).

---

## Nova_OS V2 Pro

Nova_OS V2 Pro is the flagship edition of Nova_OS. It includes the V2 experience and adds the Universal Application Runner, broader application-compatibility work and dedicated gaming-compatibility work.

### Universal Application Runner

An attempt is being made to allow users to run applications that have been developed for other operating systems.

Planned and supported application formats include:

**Windows**

- `.exe`
- `.msi`
- `.msix`

As different applications may have other dependencies and requirements, not all applications using a given format will necessarily be supported.

### Gaming Compatibility

Similarly, an increased range of games is being targeted.

V2 Pro includes dedicated gaming compatibility work. Depending on the game, its technical requirements and any anti-cheat system it uses, compatibility is not guaranteed. Individual games may not run.

---

## Design Philosophy

Nova_OS follows a minimal, dark visual identity.

The project focuses on:

- Dark interface design.
- Minimal visual clutter.
- Responsive interactions.
- Consistent system styling.
- A straightforward desktop experience.

The design of the OS is subject to change.

---

## Inspiration and Philosophy

I don't claim that Nova_OS is the 'best' operating system. There are many other Linux distributions (and operating systems in general) available, with different goals and communities, etc.

Personally, I use [Ubuntu](https://ubuntu.com/), and Ubuntu is a major influence on this project.

However, there is much to be gained from looking at other operating systems, and Nova_OS is a way for me to pursue that, while creating my own operating system.

---

## Development and Release Schedule

There is a target to release updated versions of Nova_OS roughly every 3 months.

This period is to allow the development of ideas, learning from other operating systems, enhancing functionality etc.

Obviously I will adjust this as I develop and consider what else I want to do. Quality comes before quantity!

---

## System Foundation

Nova_OS is built on top of the Debian Linux operating system, with key components of the operating system modified.

The original V1 foundation included:

- Hyprland Wayland compositor.
- greetd login manager.
- Custom GTK4 greeter.
- Hyprlock.
- Plymouth boot splash.

System components may evolve between releases.

---

## Project Status

Nova_OS is an independent project and is undergoing active development.

After the V1 desktop environment, the project is moving to V2, with V2 Pro to be an extended version allowing support for additional applications.

Degree of feature and compatibility support will vary.

---

## Open Source

Nova_OS is an open-source project.

I want the OS to be usable by developers, enthusiasts and others who wish to give it a try.

Contributions, suggestions, and feedback are welcome.

For contributions, suggestions, or feedback, contact [hansithwin8@gmail.com](mailto:hansithwin8@gmail.com).

**Nova_OS - Built independently. Designed to evolve.**

---

## Copyright and Attribution

Copyright © 2026 Hansith Bolla. Original Nova_OS code, documentation, artwork and other original materials are protected by applicable copyright laws. This notice does not claim ownership of third-party software or assets; those remain subject to their respective licences.

Nova_OS is independently developed in Telangana, India.

For copyright or project enquiries, contact [hansithwin8@gmail.com](mailto:hansithwin8@gmail.com).

---

## Nova_OS V3 — Development Roadmap

Nova_OS V3 is intended to be a substantial redesign rather than a small update to V2 or V2 Pro. The following items describe development goals and are not promises of completed functionality.

- **Desktop direction:** Hyprland is discontinued as a Nova_OS desktop choice. V3 will prioritize lighter desktop environments and broader support for older or lower-resource PCs.
- **Nova Terminal:** A new terminal application.
- **Nova Settings:** A new settings application.
- **Official installation verification:** A way to help users verify whether an installation is an authentic Nova_OS release.
- **Android integration:** Planned phone linking, potentially using scrcpy for remote display and control over a network, subject to secure pairing and compatibility testing.
- **Gaming edition:** A separately tuned gaming edition with a carefully selected kernel configuration and graphics-driver options.

### Kernel and NVIDIA graphics direction

V3 is considering a conservative, supported Linux LTS kernel baseline to prioritize hardware compatibility and stability on older PCs. A lower kernel version is not automatically faster; performance and hardware support must be tested on representative systems.

For supported newer NVIDIA GPUs, V3 may evaluate the upstream **NVIDIA Nova** Rust-based open-source kernel driver as an experimental option when it is sufficiently mature. This is a separate upstream project, not a driver written by the Nova_OS project. It is still under active development and targets GSP-capable NVIDIA GPUs, beginning with Turing-generation hardware. Older NVIDIA GPUs will need an appropriate alternative driver path. Driver availability and functionality will depend on the GPU, kernel and firmware.

V3 is under development. Features, supported hardware and release plans may change.
