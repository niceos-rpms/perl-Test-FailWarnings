Name:           perl-Test-FailWarnings
Version:        0.008
Release:        1%{?dist}
Summary:        Add test failures if warnings are caught
Summary(ru):    Падать тестами при появлении предупреждений

License:        Apache-2.0
URL:            https://metacpan.org/release/Test-FailWarnings
Source0:        https://cpan.metacpan.org/authors/id/D/DA/DAGOLDEN/Test-FailWarnings-%{version}.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Не тянем зависимости из POD/документации и не создаём /usr/bin/perl зависимости на доках.
# EN: Do not pull deps from POD/docs and do not generate /usr/bin/perl deps from docs.
%{?perl_default_filter}

BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(blib)
BuildRequires:  perl(Capture::Tiny) >= 0.12
BuildRequires:  perl(Carp)
BuildRequires:  perl(constant)
BuildRequires:  perl(Cwd)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(File::Spec::Functions)
BuildRequires:  perl(File::Temp)
BuildRequires:  perl(IO::Handle)
BuildRequires:  perl(IPC::Open3)
BuildRequires:  perl(lib)
BuildRequires:  perl(List::Util)
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::More) >= 0.86
BuildRequires:  perl(warnings)

Requires:       perl(Test::More) >= 0.86

%description
Test::FailWarnings hooks $SIG{__WARN__} and converts warnings into Test::More
fail() calls. It is designed to be used with done_testing when you don't need
to know the test count in advance.

%description -l ru
Test::FailWarnings — небольшой тестовый модуль, который перехватывает
предупреждения Perl через $SIG{__WARN__} и превращает их в падения тестов через
Test::More->fail(). Это удобно, когда вы хотите считать любые warnings ошибками
в тестовом прогоне (особенно с done_testing, где число тестов заранее не
фиксируется).

%prep
%setup -q -n Test-FailWarnings-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%make_install

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%doc Changes CONTRIBUTING LICENSE README

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.008-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
