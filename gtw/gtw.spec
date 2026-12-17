# Repackages the upstream prebuilt release binaries.
%global debug_package %{nil}
%global __strip /bin/true

Name:           gtw
Version:        0.2.8
Release:        1%{?dist}
Summary:        Wikipedia in your terminal

License:        GPL-3.0-only
URL:            https://github.com/craftty-org/gtw
# Both arches are listed so the SRPM (built once, on x86_64) contains both;
# %%prep picks the right one for the target chroot.
Source0:        %{url}/releases/download/v%{version}/gtw-arch-x86_64.tar.gz#/%{name}-%{version}-x86_64.tar.gz
Source1:        %{url}/releases/download/v%{version}/gtw-arch-aarch64.tar.gz#/%{name}-%{version}-aarch64.tar.gz

ExclusiveArch:  x86_64 aarch64

Requires:       alsa-lib
Requires:       glibc
Requires:       libgcc

%description
gtw is a terminal Wikipedia reader with cached reading, rich rendering, inline
media (images, audio, video, math) and offline reading lists.

This package repackages the upstream prebuilt release binary.

%prep
%ifarch x86_64
%setup -q -T -b 0 -n gtw-arch-x86_64
%endif
%ifarch aarch64
%setup -q -T -b 1 -n gtw-arch-aarch64
%endif

%build
# nothing to build

%install
install -Dpm 0755 bin/gtw %{buildroot}%{_bindir}/gtw
install -Dpm 0644 man/man1/gtw.1 %{buildroot}%{_mandir}/man1/gtw.1
install -Dpm 0644 completions/gtw.bash %{buildroot}%{_datadir}/bash-completion/completions/gtw
install -Dpm 0644 completions/_gtw %{buildroot}%{_datadir}/zsh/site-functions/_gtw
install -Dpm 0644 completions/gtw.fish %{buildroot}%{_datadir}/fish/vendor_completions.d/gtw.fish

%files
%license LICENSE
%{_bindir}/gtw
%{_mandir}/man1/gtw.1*
%{_datadir}/bash-completion/completions/gtw
%{_datadir}/zsh/site-functions/_gtw
%{_datadir}/fish/vendor_completions.d/gtw.fish

%changelog
* Thu Dec 17 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.2.8-1
- Switch to the upstream prebuilt binary and release 0.2.8

* Wed Dec 16 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.2.7-1
- Release gtw 0.2.7

* Tue Dec 15 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.2.6-2
- gtw 0.2.6 release; drop fix-badge-bg.patch (fixed upstream)

* Tue Dec 15 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.2.6-1
- gtw v0.2.6 release

* Mon Dec 14 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.2.5-2
- Add fix-badge-bg.patch: upstream tag does not compile (undefined badge_bg)

* Mon Dec 14 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.2.5-1
- Initial COPR package
