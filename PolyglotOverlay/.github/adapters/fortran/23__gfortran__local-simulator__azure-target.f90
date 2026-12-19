! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:local-simulator:azure-target:23
! capability: azure-target
! runtime: gfortran
! platform: local-simulator
! status: buildable-reference
program adapter23azuretarget
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"azure-target","status":"buildable-reference"}'
end program adapter23azuretarget
