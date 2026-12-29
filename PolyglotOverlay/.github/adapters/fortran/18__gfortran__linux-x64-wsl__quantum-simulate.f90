! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:linux-x64-wsl:quantum-simulate:18
! capability: quantum-simulate
! runtime: gfortran
! platform: linux-x64-wsl
! status: buildable-reference
program adapter18quantumsimu
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"quantum-simulate","status":"buildable-reference"}'
end program adapter18quantumsimu
