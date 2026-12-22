Name:           gdandy
Version:        1.0.0
Release:        1%{?dist}
Summary:        An elegant GNOME graphical installer for local RPM packages
License:        MIT
URL:            https://github.com
BuildArch:      noarch

BuildRequires:  desktop-file-utils
Requires:       bash
Requires:       coreutils
Requires:       desktop-file-utils
Requires:       dnf
Requires:       hicolor-icon-theme
Requires:       polkit
Requires:       python3-rpm
Requires:       rpm
Requires:       sed
Requires:       zenity

Source0:        gdandy
Source1:        gdandy.desktop
Source2:        gdandy.png

%description
Gdandy (GNOME Dandified YUM) is a lightweight, native GTK/Zenity graphical
installer for local .rpm packages in Fedora and GNOME environments.

%prep
# No archive to unpack

%build
# No compilation required for interpreted script

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/512x512/apps

install -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/gdandy
install -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/applications/gdandy.desktop
install -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/gdandy.png

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/gdandy.desktop

%files
%{_bindir}/gdandy
%{_datadir}/applications/gdandy.desktop
%{_datadir}/icons/hicolor/512x512/apps/gdandy.png

%changelog
* Mon Dec 21 2026 Zar <zar@localhost> - 1.0.0-1
- Initial release of Gdandy
