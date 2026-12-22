! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:linux-x64-wsl:sbom-record:26
! capability: sbom-record
! runtime: gfortran
! platform: linux-x64-wsl
! status: buildable-reference
program adapter26sbomrecord
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"sbom-record","status":"buildable-reference"}'
end program adapter26sbomrecord
