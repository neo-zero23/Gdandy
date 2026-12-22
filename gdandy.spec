Name:           gdandy
Version:        1.0.1
Release:        1%{?dist}
Summary:        An elegant GNOME graphical installer for local RPM packages
License:        MIT
URL:            https://github.com/neo-zero23/Gdandy
BuildArch:      noarch

BuildRequires:  desktop-file-utils
BuildRequires: appstream

Requires:       bash
Requires:       coreutils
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
Source3:        gdandy.metainfo.xml

%description
Gdandy (GNOME Dandified YUM) is a lightweight graphical installer for local
RPM packages on Fedora and GNOME desktops. It uses DNF to install, update,
reinstall, or downgrade local RPM packages and provides access to operation
progress and logs.

%prep
:

%build
:

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/512x512/apps
mkdir -p %{buildroot}%{_metainfodir}

install -m 0755 %{SOURCE0} %{buildroot}%{_bindir}/gdandy
install -m 0644 %{SOURCE1} %{buildroot}%{_datadir}/applications/gdandy.desktop
install -m 0644 %{SOURCE2} %{buildroot}%{_datadir}/icons/hicolor/512x512/apps/gdandy.png
install -m 0644 %{SOURCE3} %{buildroot}%{_metainfodir}/io.github.neo_zero23.gdandy.metainfo.xml

%check
bash -n %{buildroot}%{_bindir}/gdandy
desktop-file-validate %{buildroot}%{_datadir}/applications/gdandy.desktop
appstreamcli validate --no-net %{buildroot}%{_metainfodir}/io.github.neo_zero23.gdandy.metainfo.xml

%files
%{_bindir}/gdandy
%{_datadir}/applications/gdandy.desktop
%{_datadir}/icons/hicolor/512x512/apps/gdandy.png
%{_metainfodir}/io.github.neo_zero23.gdandy.metainfo.xml

%changelog
* Tue Dec 22 2026 Zar <zar@localhost> - 1.0.1-1
- Add AppStream metadata and validate it during package builds.
- Improve desktop integration metadata.

* Mon Dec 21 2026 Zar <zar@localhost> - 1.0.0-1
- Initial release of Gdandy.
