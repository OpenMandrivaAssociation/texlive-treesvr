%global tl_name treesvr
%global tl_revision 71382

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	Tree macros
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/treesvr
License:	lppl1.2
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/treesvr.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/treesvr.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
The package lets you draw binary or ternary trees of any size.

