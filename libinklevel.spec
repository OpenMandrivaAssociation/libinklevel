%define major 5
%define libname %mklibname inklevel %major
%define develname %mklibname -d inklevel
%define old_libname %mklibname inklevel 2

Summary:	Library to determine the ink level of inkjet printers
Name:		libinklevel
Version:	0.9.7
Release:	1
License:	GPL-2.0-only
Group:		Publishing
URL:		https://libinklevel.sourceforge.net/
Source0:	https://downloads.sourceforge.net/project/libinklevel/libinklevel/%{version}/libinklevel-%{version}.tar.gz

BuildSystem:	autotools
BuildRequires:	pkgconfig(libusb-1.0)
BuildRequires:	pkgconfig(libxml-2.0)

%description
libinklevel checks the ink level of a printer attached by USB, and of
Canon network printers that speak the BJNP protocol. Since 0.8.0 the
USB code uses libusb, parallel-port support is gone, and Canon status
pages are read with libxml2. 0.9.7 only adds a missing include so the
library builds with musl.

%package -n %{libname}
Summary:	Library to determine the ink level of inkjet printers
Group:		Publishing
Provides:	libinklevel
Obsoletes:	%{old_libname}

%description -n %{libname}
libinklevel checks the ink level of a printer attached by USB, and of
Canon network printers that speak the BJNP protocol.

%package -n %{develname}
Summary:	Headers and link library for libinklevel
Group:		Development/C
Requires:	%{libname} = %{EVRD}
Provides:	libinklevel-devel = %{EVRD}
Obsoletes:	%{libname}-devel
Obsoletes:	%{old_libname}-devel

%description -n %{develname}
Header and shared library link for libinklevel.

%install -a
rm -f %{buildroot}%{_libdir}/*.la
rm -f %{buildroot}%{_libdir}/*.a
rm -rf %{buildroot}%{_docdir}

%files -n %{libname}
%doc ChangeLog NEWS AUTHORS README COPYING
%{_libdir}/libinklevel.so.%{major}*

%files -n %{develname}
%{_libdir}/libinklevel.so
%{_includedir}/inklevel.h
