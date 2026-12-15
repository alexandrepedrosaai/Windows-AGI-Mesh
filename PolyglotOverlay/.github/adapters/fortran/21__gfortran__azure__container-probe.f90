! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:azure:container-probe:21
! capability: container-probe
! runtime: gfortran
! platform: azure
! status: buildable-reference
program adapter21containerpr
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"container-probe","status":"buildable-reference"}'
end program adapter21containerpr
