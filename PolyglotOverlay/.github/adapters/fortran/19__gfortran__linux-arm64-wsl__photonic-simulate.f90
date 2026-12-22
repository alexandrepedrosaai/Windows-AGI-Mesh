! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:linux-arm64-wsl:photonic-simulate:19
! capability: photonic-simulate
! runtime: gfortran
! platform: linux-arm64-wsl
! status: buildable-reference
program adapter19photonicsim
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"photonic-simulate","status":"buildable-reference"}'
end program adapter19photonicsim
