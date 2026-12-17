# Repackages the upstream cargo-dist release binaries.
%global debug_package %{nil}
%global __strip /bin/true

Name:           aoc-tui
Version:        0.7.0
Release:        2%{?dist}
Summary:        A TUI for Advent of Code

License:        GPL-3.0-or-later
URL:            https://github.com/craftty-org/aoc-tui
# Both arches are listed so the SRPM (built once, on x86_64) contains both;
# %%prep picks the right one for the target chroot.
Source0:        %{url}/releases/download/v%{version}/%{name}-x86_64-unknown-linux-gnu.tar.xz#/%{name}-%{version}-x86_64.tar.xz
Source1:        %{url}/releases/download/v%{version}/%{name}-aarch64-unknown-linux-gnu.tar.xz#/%{name}-%{version}-aarch64.tar.xz

ExclusiveArch:  x86_64 aarch64

%description
aoc-tui is a terminal user interface for Advent of Code. It lets you browse
puzzles and work with the Advent of Code site from the terminal.

This package repackages the upstream prebuilt release binary.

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
* Thu Dec 17 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.7.0-2
- Switch to the upstream prebuilt binary

* Mon Dec 14 2026 Vaishnav Sabari Girish <vaishnav.sabari.girish@gmail.com> - 0.7.0-1
- Initial COPR package
