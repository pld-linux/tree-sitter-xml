#
# Conditional build:
%bcond_without	python3	# Python 3.x binding
%bcond_without	tests	# Python binding load test

Summary:	XML parser for tree-sitter
Summary(pl.UTF-8):	Analizator formatu XML dla tree-sittera
Name:		tree-sitter-xml
Version:	0.7.0
Release:	1
License:	MIT
Group:		Libraries
#Source0Download: https://github.com/tree-sitter-grammars/tree-sitter-xml/releases
Source0:	https://github.com/tree-sitter-grammars/tree-sitter-xml/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	6ac14901857e2c9b3115e031774fa1e3
Patch0:		%{name}-make.patch
URL:		https://github.com/tree-sitter-grammars/tree-sitter-xml
# c11
BuildRequires:	gcc >= 6:4.7
%if %{with python3}
BuildRequires:	python3-devel >= 1:3.9
BuildRequires:	python3-setuptools >= 1:42
BuildRequires:	python3-wheel
%if %{with tests}
BuildRequires:	python3-tree-sitter >= 0.22
%endif
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 1.714
%endif
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		soname_ver	14.0

%description
XML parser for tree-sitter.

%description -l pl.UTF-8
Analizator formatu XML dla tree-sittera.

%package devel
Summary:	Header files for tree-sitter-xml
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki tree-sitter-xml
Group:		Development/Libraries
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description devel
Header files for tree-sitter-xml.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki tree-sitter-xml.

%package static
Summary:	Static tree-sitter-xml library
Summary(pl.UTF-8):	Statyczna biblioteka tree-sitter-xml
Group:		Development/Libraries
Requires:	%{name}-devel%{?_isa} = %{version}-%{release}

%description static
Static tree-sitter-xml library.

%description static -l pl.UTF-8
Statyczna biblioteka tree-sitter-xml.

%package -n neovim-parser-xml
Summary:	XML parser for Neovim
Summary(pl.UTF-8):	Analizator formatu XML dla Neovima
Group:		Applications/Editors
Requires:	%{name}%{?_isa} = %{version}-%{release}

%description -n neovim-parser-xml
XML parser for Neovim.

%description -n neovim-parser-xml -l pl.UTF-8
Analizator formatu XML dla Neovima.

%package -n python3-tree-sitter-xml
Summary:	XML parser for Python
Summary(pl.UTF-8):	Analizator formatu XML dla Pythona
Group:		Libraries/Python
Requires:	python3-tree-sitter >= 0.22

%description -n python3-tree-sitter-xml
XML parser for Python.

%description -n python3-tree-sitter-xml -l pl.UTF-8
Analizator formatu XML dla Pythona.

%prep
%setup -q
%patch -P0 -p1

%build
%{__make} \
	PREFIX="%{_prefix}" \
	INCLUDEDIR="%{_includedir}" \
	LIBDIR="%{_libdir}" \
	PCLIBDIR="%{_pkgconfigdir}" \
	CC="%{__cc}" \
	CFLAGS="%{rpmcppflags} %{rpmcflags}" \
	LDFLAGS="%{rpmldflags}"

%if %{with python3}
%py3_build

%if %{with tests}
PYTHONPATH=$(readlink -f build-3/lib.*) \
%{__python3} -m unittest discover -s bindings/python/tests
%endif
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT%{_libdir}/nvim/parser

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT \
	PREFIX="%{_prefix}" \
	INCLUDEDIR="%{_includedir}" \
	LIBDIR="%{_libdir}" \
	PCLIBDIR="%{_pkgconfigdir}"

%{__ln_s} -f libtree-sitter-xml.so.%{soname_ver} $RPM_BUILD_ROOT%{_libdir}/libtree-sitter-xml.so

%{__ln_s} ../../libtree-sitter-xml.so.%{soname_ver} $RPM_BUILD_ROOT%{_libdir}/nvim/parser/xml.so

# redundant symlink
%{__rm} $RPM_BUILD_ROOT%{_libdir}/libtree-sitter-*.so.14

%if %{with python3}
%py3_install

%{__rm} $RPM_BUILD_ROOT%{py3_sitedir}/tree_sitter_xml/*.c
%endif

%clean
rm -rf $RPM_BUILD_ROOT

%post   -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{_libdir}/libtree-sitter-xml.so.%{soname_ver}
%{_libdir}/libtree-sitter-dtd.so.%{soname_ver}

%files devel
%defattr(644,root,root,755)
%{_libdir}/libtree-sitter-dtd.so
%{_libdir}/libtree-sitter-xml.so
%{_includedir}/tree_sitter/tree-sitter-dtd.h
%{_includedir}/tree_sitter/tree-sitter-xml.h
%{_pkgconfigdir}/tree-sitter-dtd.pc
%{_pkgconfigdir}/tree-sitter-xml.pc

%files static
%defattr(644,root,root,755)
%{_libdir}/libtree-sitter-dtd.a
%{_libdir}/libtree-sitter-xml.a

%files -n neovim-parser-xml
%defattr(644,root,root,755)
%{_libdir}/nvim/parser/xml.so

%if %{with python3}
%files -n python3-tree-sitter-xml
%defattr(644,root,root,755)
%dir %{py3_sitedir}/tree_sitter_xml
%{py3_sitedir}/tree_sitter_xml/_binding.abi3.so
%{py3_sitedir}/tree_sitter_xml/__init__.py
%{py3_sitedir}/tree_sitter_xml/__init__.pyi
%{py3_sitedir}/tree_sitter_xml/py.typed
%{py3_sitedir}/tree_sitter_xml/__pycache__
%{py3_sitedir}/tree_sitter_xml/queries
%{py3_sitedir}/tree_sitter_xml-%{version}-py*.egg-info
%endif
