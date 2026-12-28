# Graphite Blackness for KDE Plasma 6

This is a portable copy of Vince Liuice’s Graphite theme with the Blackness palette and personal appearance settings. The original KDE display name is **Graphite Black**. Keep this extracted folder or its archive outside your installed themes.

## Dark GTK update

Use `bash install.sh --gtk-only --activate` to install and select just the GTK theme. Add `--dry-run` to preview the paths. Leave out `--activate` to install files without editing preferences. Existing theme folders with other names, including Graphite, stay in place.

The GTK 2 theme uses the Graphite installer’s own color_value and make_gtkrc functions with the dark variant, Blackness enabled and the default accent. It includes the upstream dark PNG assets and common RC files. Backgrounds, menus and titlebars are #0F0F0F, text is #FFFFFF, selected backgrounds are #E0E0E0 and tooltips are #181818. The GTK 3 and 4 files are unchanged from the previous portable archive. Each pair of gtk.css and gtk-dark.css files contains the same Blackness Dark styling.

The installer also copies the GTK 2 folder to `~/.themes/Graphite-Blackness/gtk-2.0` for legacy applications. Activation sets gtk-theme-name in `~/.gtkrc-2.0` if it is a regular file or absent. A linked settings file is left alone. For backup paths, home maps to your home folder. The legacy theme references the Murrine, Pixmap and Adwaita GTK 2 engines. Engine availability depends on your distribution. If KDE rewrites the preference, select Graphite-Blackness in its GTK settings. No system packages are installed.

GTK 2 source from https://github.com/vinceliuice/Graphite-gtk-theme (main snapshot, archive SHA-256 f9b30372cb0f4c2dbbb167c726f1bec8c924b515449ed2f3087df63b6c8a3f51). See LICENSE-Graphite-GTK.

## Installation

Extract the archive and open a terminal in this folder. Run as your regular desktop user. You need Bash, Python 3 and an installed Kvantum style for your Qt applications. For the window decorations, your desktop needs Aurorae support.

- Preview all changes with `bash install.sh --activate --dry-run`.
- Run `bash install.sh --activate` to install the files and select GraphiteBlack in Kvantum, Graphite Black in Konsole and Graphite-Blackness in the GTK 2, 3 and 4 settings files. Close Kvantum Manager and Konsole before changing their preferences if possible. You can run the installer from another terminal or a virtual console.
- Use `bash install.sh` to install just the assets and leave preference files alone. Existing active themes with these same IDs will then use the installed files.

Reopen System Settings → Colors & Themes → Global Theme and select **Graphite Black**. Apply appearance settings only. Keep your desktop layout. The default decoration is rounded. The regular version is also available. The original Global Theme references Tela-circle-dark icons and Graphite-dark-cursors, which were not included in the export. Deselect icons and cursors in the component chooser to keep your own. If Kvantum is missing, install it before selecting the application style.

Restart affected applications. If KDE overrides the GTK theme, select Graphite-Blackness in the GTK application style settings. GTK 4 applications using libadwaita or a sandbox may ignore theme preferences. The installer leaves custom GTK user CSS, system files, panel layouts, widgets and KWin rules alone. For visible blur, enable a compatible blur effect on the destination desktop.

## Backups

Changed targets are backed up before replacement under `$XDG_STATE_HOME/graphite-blackness/` (normally `~/.local/state/graphite-blackness/`). The installer prints the exact folder. Files that already match are skipped. To restore an earlier version, close affected programs, move the installed copy aside, and copy its saved counterpart back to the same relative location. The backup's share directory maps to `$XDG_DATA_HOME` (normally `~/.local/share`) and config maps to `$XDG_CONFIG_HOME` (normally `~/.config`). Review later edits before restoring a settings file. New files have no previous copy. Changing the active Global Theme in System Settings is a separate action.

## Comparison

The original KDE package contained 156 component files. The update shared 146 of them. Of those, 145 are identical, including every file in both Aurorae decorations and all 93 compressed Plasma SVGs. Only widgets/glowbar.svg differs. Three gradient stops and the center use #E0E0E0 in place of the dynamic highlight. Geometry and opacity are unchanged. The ten KDE files absent from the update are GraphiteBlack.colors and nine files for local.graphite.black. They come unchanged from the original. The update did not contain kdeglobals, so the live KDE palette could not be compared to the original.

The original KDE package did not ship Kvantum, Konsole or GTK. Compared with the earlier standalone copies, the Kvantum SVG matches and its configuration enables translucent windows, window blur and popup blur, with window and menu opacity reductions of 40 and 20. Konsole keeps all palette values and adds blur, 0.6 opacity and wallpaper defaults. The exported profile keeps the green cursor, spacing, margins and scrollback. Only the profile label and filename were changed to avoid overwriting another device's Profile 1.

Both exported GTK 3 stylesheets matched the earlier copies. GTK 3 and 4 use the unmodified gtk-dark.css as both CSS entry points under a separate theme name, with referenced assets. The supplied light GTK 2 files were replaced with upstream Blackness Dark files. No unrelated profiles, bookmarks, caches, desktop-specific settings dumps or other theme variants are included. The installer and documentation replace the original installation instructions.

## Sources

- https://github.com/vinceliuice/Graphite-kde-theme
- https://github.com/vinceliuice/Graphite-gtk-theme

Original credits and component metadata are retained. This package is for personal migration. See the original projects for license terms. Check integrity from this folder with `sha256sum -c SHA256SUMS`.
