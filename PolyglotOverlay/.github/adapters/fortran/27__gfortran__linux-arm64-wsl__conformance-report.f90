! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:linux-arm64-wsl:conformance-report:27
! capability: conformance-report
! runtime: gfortran
! platform: linux-arm64-wsl
! status: buildable-reference
program adapter27conformance
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"conformance-report","status":"buildable-reference"}'
end program adapter27conformance
