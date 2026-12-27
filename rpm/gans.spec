# The .rpm carries the files of the .deb. scripts/build-rpm.sh passes their
# directory as payload and the version as deb_version. openSUSE packages the
# bindings that Python loads apart from the libraries, which answer to
# Fedora's package names too. An "or" could pick the bare library, so those
# dependencies ask for openSUSE itself, which always has rpm-config-SUSE.
Name:           gans
Version:        %{deb_version}
Release:        1
Summary:        Ente Auth 2FA codes, one keystroke away (tray agent)
License:        Unlicense
URL:            https://github.com/L-K-M/Gans
Requires:       python3 >= 3.10
Requires:       python3-gobject
Requires:       (python3-gobject-cairo if rpm-config-SUSE else python3-cairo)
Requires:       (girepository-1_0 if rpm-config-SUSE else gobject-introspection)
Requires:       (typelib-1_0-Gtk-3_0 if rpm-config-SUSE else gtk3)
Requires:       (python3-pynacl or python3-PyNaCl)
Requires:       python3-xlib
Requires:       (python3-secretstorage or python3-SecretStorage)
Requires:       (gdk-pixbuf-loader-rsvg if rpm-config-SUSE else librsvg2)
Requires:       (typelib-1_0-AyatanaAppIndicator3-0_1 if rpm-config-SUSE else libayatana-appindicator-gtk3)
# A Secret Service for the vault key, the app lock and the copy sound.
Recommends:     (gnome-keyring or kwalletmanager or keepassxc)
Recommends:     polkit
Recommends:     (gstreamer1 or typelib-1_0-Gst-1_0)
Recommends:     (gstreamer1-plugins-base or gstreamer-plugins-base)

%description
Gans is a tray-resident client for Ente Auth, the open-source two-factor
authenticator. It signs in to your Ente account, syncs your codes, and keeps
them one keystroke away: press the global hotkey, type to filter, press
Return, and the current code is typed into the field that had focus. The
tray menu lists every entry with its live code.

Everything is end-to-end encrypted. The session token and the authenticator
key are kept in the Secret Service (GNOME Keyring, KWallet or KeePassXC).

%install
mkdir -p %{buildroot}
cp -a %{payload}/. %{buildroot}/

%files
%{_bindir}/gans
%{_datadir}/gans
%{_datadir}/applications/ch.lkmc.Gans.desktop
%{_datadir}/polkit-1/actions/ch.lkmc.gans.policy
%{_datadir}/metainfo/ch.lkmc.Gans.metainfo.xml
%{_datadir}/icons/hicolor/*/apps/ch.lkmc.Gans.png
%{_datadir}/icons/hicolor/symbolic/apps/gans-tray*-symbolic.svg
%{_mandir}/man1/gans.1.gz
%dir %{_datadir}/doc/gans
%license %{_datadir}/doc/gans/copyright
