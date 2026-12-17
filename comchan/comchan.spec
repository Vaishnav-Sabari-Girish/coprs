# Repackages the upstream cargo-dist release binaries (features: ble, rhai, ratty).
%global debug_package %{nil}
%global __strip /bin/true

Name:           comchan
Version:        0.16.0
Release:        2%{?dist}
Summary:        Blazingly fast and minimal serial monitor for embedded applications

License:        MIT
URL:            https://github.com/Vaishnav-Sabari-Girish/ComChan
# Both arches are listed so the SRPM (built once, on x86_64) contains both;
# %%prep picks the right one for the target chroot.
Source0:        %{url}/releases/download/v%{version}/%{name}-x86_64-unknown-linux-gnu.tar.xz#/%{name}-%{version}-x86_64.tar.xz
Source1:        %{url}/releases/download/v%{version}/%{name}-aarch64-unknown-linux-gnu.tar.xz#/%{name}-%{version}-aarch64.tar.xz

ExclusiveArch:  x86_64 aarch64

%description
ComChan (Communication Channel) is a fast, minimal serial monitor for embedded
systems and serial communication. It supports reading and writing serial data,
a terminal-based plotter (line, bar, scatter, histogram), 3D IMU telemetry,
dual-port side-by-side monitoring, BLE (Nordic UART Service) streaming,
RTT/defmt logging via debug probes, hex dumps, CSV/log recording and replay,
and Rhai scripting.

This package repackages the upstream prebuilt release binary, which includes
the "ble", "rhai" and "ratty" (Ratty terminal 3D rendering) features.

%prep
%ifarch x86_64
%setup -q -T -b 0 -n %{name}-x86_64-unknown-linux-gnu
%endif
%ifarch aarch64
%setup -q -T -b 1 -n %{name}-aarch64-unknown-linux-gnu
%endif

%build
# nothing to build

%install
install -Dpm 0755 %{name} %{buildroot}%{_bindir}/%{name}

%files
%license LICENSE
%doc README.md CHANGELOG.md
%{_bindir}/%{name}

%changelog
* Thu Dec 17 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.16.0-2
- Switch to the upstream prebuilt binary (adds the ratty feature)

* Sun Dec 13 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.16.0-1
- Initial COPR package
