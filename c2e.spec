
%if 0%{?bash_completions_dir:1} == 0
%global bash_completions_dir	%(pkg-config --variable=completionsdir bash-completion 2>/dev/null || echo "/etc/bash_completion.d")
%endif

Name:		c2e
Version:	0.1.1
Release:	1%{?dist}
Summary:	Generate escape sequences to customize text display properties
Group:		Applications/Productivity

License:	Redistributable, no modification permitted
URL:		http://mediawiki.nita.ru/c2e
Source0:	http://gitserver/DevOps/scripts/%{name}/snapshot/%{name}-%{version}.tar.bz2

BuildArch:	noarch

BuildRequires:	pkgconfig
BuildRequires:	pkgconfig(bash-completion)
BuildRequires:	make
BuildRequires:	coreutils
BuildRequires:	cmake
BuildRequires:	cmake-rpm-macros

Requires:	bash-completion
Requires:	bash
# getopt
Requires:	util-linux

%description
Generate escape sequences to customize text display properties.

%{?__cmake_in_source_build:%global __cmake_in_source_build %{nil}}
%{!?_vpath_builddir:%global _vpath_builddir %{_vendor}-%{_target_os}-build}
%{!?_vpath_srcdir:%global _vpath_srcdir .}

%prep
:

%build
%undefine __cmake_in_source_build
%cmake

%install
rm -rf %{buildroot}
%cmake_install

%files
%defattr(-,root,root,-)
%{_bindir}/*
%{bash_completions_dir}/*

%changelog
* Thu Feb 12 2026 Богаченков Вячеслав <bvy@nita.ru> - 0.1.1-1
- поправлены ссылки (#34087)

* Tue Feb 10 2026 Богаченков Вячеслав <bvy@nita.ru> - 0.1.0-1
- инициализация (#34079)
