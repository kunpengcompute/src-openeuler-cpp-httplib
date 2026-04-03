Name:    cpp-httplib
Version: 0.40.0
Release: 1
Summary: A C++ header-only HTTP/HTTPS server and client library 
License: MIT
URL:	 https://github.com/yhirose/cpp-httplib
Source0: https://github.com/yhirose/cpp-httplib/archive/v%{version}/%{name}-%{version}.tar.gz
# https://github.com/yhirose/cpp-httplib/issues/2414
Patch0:  Fix-WebSocketIntegrationTest.SocketSettings-fails.patch
BuildRequires: gcc-c++
BuildRequires: cmake
BuildRequires: pkgconfig(libcurl)
BuildRequires: pkgconfig(gtest)
BuildRequires: pkgconfig(libbrotlicommon)
BuildRequires: pkgconfig(libbrotlidec)
BuildRequires: pkgconfig(libbrotlienc)
BuildRequires: pkgconfig(openssl) >= 3.0.0
BuildRequires: pkgconfig(zlib)
BuildRequires: /usr/bin/openssl
BuildRequires: /usr/bin/python3

%description
A C++11 single-file header-only cross platform HTTP/HTTPS library.
It's extremely easy to setup. Just include httplib.h file in your code!

%package devel
Summary:        A C++11 single-file header-only cross platform HTTP/HTTPS library
Requires:       %{name}%{?_isa} = %{version}-%{release}
Conflicts:      %{name} < 0.18.0

%description devel
A C++11 single-file header-only cross platform HTTP/HTTPS library.
It's extremely easy to setup. Just include the httplib.h file in your code!
NOTE: This is a multi-threaded 'blocking' HTTP library.
If you are looking for a 'non-blocking' library, this is not the one that you want.
Development files only.

%prep
%autosetup -p1 -n %{name}-%{version}

%build
%cmake \
    -S %{_vpath_srcdir} \
    -B %{_vpath_builddir} \
    -DBUILD_SHARED_LIBS=ON \
    -DHTTPLIB_COMPILE=ON \
    -DHTTPLIB_TEST=ON
cmake --build %{_vpath_builddir} %{?_smp_mflags} --verbose

%install
DESTDIR="%{buildroot}" cmake --install %{_vpath_builddir}
rm -r $RPM_BUILD_ROOT%{_docdir}/httplib
rm -r $RPM_BUILD_ROOT%{_licensedir}/httplib

%check
cd %{_vpath_builddir}
/usr/bin/ctest --output-on-failure --force-new-ctest-process %{?_smp_mflags} --parallel 1 --exclude-regex '_Online$'
cd -

%files
%license LICENSE
%{_libdir}/lib%{name}.so.*

%files devel
%doc README.md example
%{_includedir}/httplib.h
%{_libdir}/lib%{name}.so
%{_libdir}/cmake/httplib

%changelog
* Fri Apr 03 2026 yaoxin <1024769339@qq.com> - 0.40.0-1
- Update to 0.40.0 for fix CVE-2026-33745 and CVE-2026-34441

* Mon Mar 16 2026 yaoxin <1024769339@qq.com> - 0.38.0-1
- Update to 0.38.0 for fix CVE-2026-32627

* Thu Mar 12 2026 Funda Wang <fundawang@yeah.net> - 0.37.1-1
- update to 0.37.1

* Sun Mar 08 2026 Funda Wang <fundawang@yeah.net> - 0.37.0-1
- update to 0.37.0

* Thu Mar 05 2026 yaoxin <1024769339@qq.com> - 0.36.0-1
- Update to 0.36.0 for fix CVE-2026-28434 and CVE-2026-28435

* Tue Jan 13 2026 yaoxin <1024769339@qq.com> - 0.30.1-1
- Update to 0.30.1 for fix CVE-2026-21428 and CVE-2026-22776

* Mon Dec 08 2025 yaoxin <1024769339@qq.com> - 0.27.0-1
- Update to 0.27.0 for fix CVE-2025-66570 and CVE-2025-66577

* Tue Jul 15 2025 yaoxin <1024769339@qq.com> - 0.22.0-2
- Fix CVE-2025-53629

* Tue Jul 01 2025 yaoxin <1024769339@qq.com> - 0.22.0-1
- Update to 0.22.0 for fix CVE-2025-52887

* Wed May 07 2025 yaoxin <1024769339@qq.com> - 0.14.0-4
- Fix CVE-2025-46728

* Fri Feb 07 2025 yaoxin <1024769339@qq.com> - 0.14.0-3
- Fix CVE-2025-0825

* Wed Sep 27 2023 Chenxi Mao <chenxi.mao@suse.com> - 0.14.0-2
- Add openssl to build require list to fix build error

* Thu Sep 14 2023 liyanan <thistleslyn@163.com> - 0.14.0-1
- update to 0.14.0

* Tue Jun 13 2023 yaoxin <yao_xin001@hoperun.com> - 0.12.4-1
- Update to 0.12.4 for fix CVE-2023-26130

* Tue Aug 16 2022 jinzhiguang <jinzhiguang@kylinos.cn> - 0.11.1-1
- update to 0.11.1

* Wed Mar 03 2021 Liu Gang <liuganga@uniontech.com>
- cp httplib.h to doc dir for make example

* Mon Oct 12 2020 liqingqing_1229 <liqingqing3@huawei.com>
- update source0's url

* Sun Mar 29 2020 Wei Xiong <myeuler@163.com>
- Package init

