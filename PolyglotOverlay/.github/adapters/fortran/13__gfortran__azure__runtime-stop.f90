! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:azure:runtime-stop:13
! capability: runtime-stop
! runtime: gfortran
! platform: azure
! status: buildable-reference
program adapter13runtimestop
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"runtime-stop","status":"buildable-reference"}'
end program adapter13runtimestop
