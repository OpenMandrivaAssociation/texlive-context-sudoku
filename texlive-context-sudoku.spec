%global tl_name context-sudoku
%global tl_revision 77880

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	Sudokus for ConTeXt
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/context/contrib/context-sudoku
License:	mit
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/context-sudoku.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/context-sudoku.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
BuildRequires:	texlive-tlpkg
%texlive_base_requires
Requires:	texlive(context)
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
A port of Peter Norvig's sudoku solver to Lua/ConTeXt. It provides four
basic commands for typesetting sudokus, as well as a command handler.

