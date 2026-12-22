Name:           gdandy
Version:        1.0.0
Release:        1%{?dist}
Summary:        An elegant GNOME graphical installer for local RPM packages
License:        MIT
BuildArch:      noarch
Requires:       bash, zenity, polkit, dnf, python3-rpm, desktop-file-utils, hicolor-icon-theme, rpm

Source0:        gdandy
Source1:        gdandy.desktop
Source2:        gdandy.png

%description
Gdandy (GNOME Dandified YUM) is a lightweight, native GTK/Zenity graphical
installer for local .rpm packages in Fedora and GNOME environments.

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/512x512/apps

install -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/gdandy
install -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/applications/gdandy.desktop
install -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/gdandy.png

%files
%{_bindir}/gdandy
%{_datadir}/applications/gdandy.desktop
%{_datadir}/icons/hicolor/512x512/apps/gdandy.png

%changelog
* Mon Dec 21 2026 Zar <zar@localhost> - 1.0.0-1
- Initial release of Gdandy

