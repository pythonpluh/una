%global debug_package %{nil}
%global __os_install_post %{nil}
%global _build_id_links none
%global source_date_epoch_from_changelog 0

Name: una
Version: %{una_version}
Release: 1
Summary: Una from DOGMA, on your desktop
License: LicenseRef-Proprietary
URL: https://github.com/pythonpluh/una
ExclusiveArch: x86_64
AutoReqProv: no
Requires: portaudio
Requires: libsndfile
Requires: libxcb
Requires: xcb-util-cursor
Requires: xcb-util-wm
Requires: xcb-util-image
Requires: xcb-util-keysyms
Requires: xcb-util-renderutil
Requires: libxkbcommon
Requires: libxkbcommon-x11
Requires: libX11
Requires: libX11-xcb
Requires: fontconfig
Requires: freetype
Requires: libglvnd-egl
Requires: libglvnd-glx
Requires: dbus-libs
Requires: systemd
Requires: hicolor-icon-theme
Requires: (gnome-shell-extension-appindicator if gnome-shell)

%description
Una hides on your desktop, pops up to ask you something or ask for a gift, reacts to your answer and leaves.

%install
mkdir -p %{buildroot}/opt/una %{buildroot}%{_bindir} %{buildroot}%{_datadir}/applications
mkdir -p %{buildroot}%{_datadir}/icons/hicolor/256x256/apps
mkdir -p %{buildroot}%{_datadir}/gnome-shell/extensions/una@pythonpluh.github.io
cp -a "%{una_build}/." %{buildroot}/opt/una/
ln -s ../../opt/una/Una %{buildroot}%{_bindir}/una
install -m 644 "%{una_desktop}" %{buildroot}%{_datadir}/applications/una.desktop
install -m 644 "%{una_icon}" %{buildroot}%{_datadir}/icons/hicolor/256x256/apps/una.png
install -m 644 "%{una_extension}/extension.js" "%{una_extension}/metadata.json" \
    %{buildroot}%{_datadir}/gnome-shell/extensions/una@pythonpluh.github.io/

%preun
if [ $1 -eq 0 ]; then
    pkill -x 'Una|una' || :
fi

%files
/opt/una
%{_bindir}/una
%{_datadir}/applications/una.desktop
%{_datadir}/icons/hicolor/256x256/apps/una.png
%{_datadir}/gnome-shell/extensions/una@pythonpluh.github.io
