Name:    cpp-httplib
Version: 0.11.1
Release: 1
Summary: A C++ header-only HTTP/HTTPS server and client library 
License: MIT
URL:	 https://github.com/yhirose/cpp-httplib
Source0: https://github.com/yhirose/%{name}/archive/refs/tags/v%{version}.tar.gz

BuildArch:      noarch
Requires:       openssl-devel, glibc-devel, zlib-devel

%description
A C++11 single-file header-only cross platform HTTP/HTTPS library.
It's extremely easy to setup. Just include httplib.h file in your code!

%prep
%setup -q -n %{name}-%{version}/

%build

%install
install -d %{buildroot}/%{_includedir}
install -m0644 httplib.h %{buildroot}/%{_includedir}
install -d %{buildroot}/%{_docdir}/%{name}
cp -r example %{buildroot}/%{_docdir}/%{name}
cp %{buildroot}/%{_includedir}/httplib.h %{buildroot}/%{_docdir}/%{name}


%pre
%preun
%post
%postun

%check

%files
%license  LICENSE
%doc README.md split.py
%{_includedir}/*
%{_docdir}/%{name}/httplib.h
%{_docdir}/%{name}/example

%changelog
* Tue Aug 16 2022 jinzhiguang <jinzhiguang@kylinos.cn> - 0.11.1-1
- update to 0.11.1

* Wed Mar 03 2021 Liu Gang <liuganga@uniontech.com>
- cp httplib.h to doc dir for make example

* Mon Oct 12 2020 liqingqing_1229 <liqingqing3@huawei.com>
- update source0's url

* Sun Mar 29 2020 Wei Xiong <myeuler@163.com>
- Package init

