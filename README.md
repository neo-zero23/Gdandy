<p align="center">
  <img width="512" height="512" alt="gdandy" src="https://github.com/user-attachments/assets/5d883f66-b404-4ae1-b9c6-ba463b9226af" />
</p>

<h1 align="center">Gdandy</h1>

<p align="center">
  An elegant, lightweight GNOME graphical installer for local <code>.rpm</code> packages in Fedora (inspired by GDebi).
</p>

## Features
- **Native GNOME / GTK4 look** using Zenity and Polkit (`pkexec`).
- **Smart package handling:** Automatically detects whether to `install`, `upgrade`, `reinstall`, or `downgrade` a package.
- **Live DNF log viewer:** Inspect the full transaction output in real time or after completion.
- **File manager integration:** Double-click or right-click any `.rpm` file in GNOME Files, or launch **Gdandy** directly from the app grid.
- **Bilingual UI:** Automatically adapts to English and Spanish (`LANG`).

## Installation

### From Releases (Recommended)
1. Download the latest `.rpm` package from the [Releases](https://github.com/neo-zero23/Gdandy/releases) page.
2. Install it via terminal (or double-click it):
   ```bash
   sudo dnf install ./gdandy-*.noarch.rpm
   ```

### Build from Source
```bash
mkdir -p ~/rpmbuild/{SOURCES,SPECS}
cp gdandy gdandy.desktop gdandy.png ~/rpmbuild/SOURCES/
cp gdandy.spec ~/rpmbuild/SPECS/
rpmbuild -ba ~/rpmbuild/SPECS/gdandy.spec
```

## License
Distributed under the [MIT License](LICENSE).
