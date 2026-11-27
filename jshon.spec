Summary:	Jshon is a JSON parser designed for maximum convenience within the shell
Name:		jshon
Version:	20180209.d919aea
Release:	1
License:	MIT
Group:		Applications/System
Source0:	http://ftp.debian.org/debian/pool/main/j/jshon/%{name}_%{version}.orig.tar.xz
# Source0-md5:	53ade0abcd95bee21b5310045ce2a864
URL:		https://github.com/keenerd/jshon
BuildRequires:	jansson-devel
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Jshon is a JSON parser designed for maximum convenience within the
shell

%prep
%setup -q

%build
%{__make} \
	CC="%{__cc}" \
	CFLAGS="%{rpmcflags} %{rpmcppflags}" \
	LDFLAGS="%{rpmldflags}"

%install
rm -rf $RPM_BUILD_ROOT
%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT \
	ZSHCOMP=$RPM_BUILD_ROOT%{zsh_compdir}/_jshon

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%attr(755,root,root) %{_bindir}/jshon
%{_mandir}/man1/jshon.1*
%{zsh_compdir}/_jshon
