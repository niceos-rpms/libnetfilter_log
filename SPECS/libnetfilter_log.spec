%global _unpackaged_files_terminate_build 1

Name:           libnetfilter_log
Version:        1.0.1
Release:        1%{?dist}
Summary:        Netfilter logging userspace library
Summary(ru):    Пользовательская библиотека логирования Netfilter

License:        GPL-2.0-only
URL:            http://netfilter.org
Source0:        http://netfilter.org/projects/%{name}/files/%{name}-%{version}.tar.bz2
Patch0:         https://src.fedoraproject.org/rpms/libnetfilter_log/raw/rawhide/f/libnetfilter_log-sysheader.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  kernel-headers
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  pkgconfig(libnfnetlink)

%description
libnetfilter_log is a userspace library providing an interface to packets that
have been logged by the kernel packet filter. It is part of a system that
deprecates the old syslog/dmesg-based packet logging.

libnetfilter_log has been previously known as libnfnetlink_log.

libnetfilter_log is used by ulogd2.

%description -l ru
libnetfilter_log — пользовательская библиотека, предоставляющая интерфейс к
пакетам, которые были залогированы фильтром пакетов ядра. Она является частью
системы, которая заменяет старый механизм логирования пакетов через syslog/dmesg.

Ранее libnetfilter_log была известна как libnfnetlink_log.

libnetfilter_log используется ulogd2.

%package        devel
Summary:        Netfilter logging userspace library (development files)
Summary(ru):    Файлы разработки для libnetfilter_log
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       kernel-headers
Requires:       pkgconfig

%description -n %{name}-devel
Development files for libnetfilter_log: headers, pkg-config file and the
unversioned shared library symlink.

%description -l ru -n %{name}-devel
Файлы разработки для libnetfilter_log: заголовки, файл pkg-config и
неверсионированная ссылка на разделяемую библиотеку.

%prep
%autosetup -p1

%build
%configure --disable-static --disable-rpath

# RU: Отключаем rpath в libtool (сохраняем исходную семантику upstream/spec).
# EN: Disable rpath in libtool (preserve upstream/spec semantics).
sed -i 's|^hardcode_libdir_flag_spec=.*|hardcode_libdir_flag_spec=""|g' libtool
sed -i 's|^runpath_var=LD_RUN_PATH|runpath_var=DIE_RPATH_DIE|g' libtool

%make_build

%install
%make_install
find %{buildroot} -type f -name '*.la' -delete

%ldconfig_scriptlets

%files
%license COPYING
%{_libdir}/*.so.*

%files devel
%dir %{_includedir}/%{name}
%{_includedir}/%{name}/*.h
%{_libdir}/*.so
%{_libdir}/pkgconfig/%{name}.pc

%changelog
* Mon Jan 12 2026 NiceOS Team <niceos@ncsgp.ru> - 1.0.1-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
