! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:linux-arm64-wsl:provenance-record:11
! capability: provenance-record
! runtime: gfortran
! platform: linux-arm64-wsl
! status: buildable-reference
program adapter11provenancer
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"provenance-record","status":"buildable-reference"}'
end program adapter11provenancer
