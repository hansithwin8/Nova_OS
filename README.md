# Nova_OS

**Nova_OS --- v1**

**Nova_OS** is a lightweight, ultra-minimalist Debian-based Linux
distribution built around a custom Linux `7.4.0-rc4` kernel and a
Wayland desktop powered by Hyprland.

Nova_OS v1 is an early version of the project. Its appearance is **not
the best looking yet**; the visual design and desktop experience are
still works in progress and may evolve in future versions.

Its current visual identity combines a matte dark-slate desktop, a dark
Nova_OS logo, and a contrasting light-grey Waybar. The interface aims to
feel minimal, focused, and responsive, with short animations, sharp
borders, and no GPU blur effects.

## Desktop Experience

Nova_OS uses Hyprland as its Wayland compositor and features:

-   A matte dark-slate desktop wallpaper.
-   A light-grey Waybar (`#D8DADF`) with dark typography (`#1E1E24`).
-   A Niagara-inspired vertical application launcher.
-   A minimalist Foot terminal configuration.
-   Fast `0.15s` animations, zero blur, and crisp `1px` borders.
-   Consistent GTK, Qt, launcher, and desktop styling.

### Keyboard Shortcuts

  Shortcut           Action
  ------------------ -------------------------------
  `Super + Return`   Open the Foot terminal
  `Super + Space`    Open the application launcher
  `Super + Q`        Close the active window
  `Super + L`        Lock the screen

## Login and Lock Screen

Nova_OS features a custom login experience built with GTK4 and
`gtk4-layer-shell`, managed through greetd.

The greeter follows the operating system's flat, high-contrast visual
style. It includes a tall, ultra-thin digital clock near the upper
center, user and password controls near the bottom, and a discreet
Nova_OS watermark.

The lock screen also includes a five-minute ambient mode. After 300
seconds of inactivity, the display transitions to a pure-black
(`#000000`) background, hides the controls, and leaves only a dimly
illuminated clock visible. Pointer movement or a keypress restores the
normal lock prompt.

## System Foundation

Nova_OS is based on Debian and uses a custom Linux `7.4.0-rc4` kernel.
Its system experience brings together the Hyprland Wayland desktop,
greetd login manager, custom GTK4 greeter, Hyprlock screen, and Plymouth
boot splash.

## Visual Identity

Nova_OS is currently defined by a restrained dark aesthetic with
carefully chosen contrast:

-   **Primary desktop appearance:** Matte dark slate.
-   **Branding:** Dark Nova_OS logo.
-   **Panel:** Light grey with dark text.
-   **Interface style:** Flat, minimal, and high contrast.
-   **Motion:** Short, responsive animations.
-   **Lock-screen ambience:** Pure black with a subtle digital clock.

## Project Status

**Version:** v1\
**Design status:** Work in progress

Nova_OS v1 establishes the project's initial system foundation and
desktop direction. The current look is not the best looking yet, and
there is room for improvement as the project develops.
