! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:container-oci:runtime-start:12
! capability: runtime-start
! runtime: gfortran
! platform: container-oci
! status: buildable-reference
program adapter12runtimestar
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"runtime-start","status":"buildable-reference"}'
end program adapter12runtimestar
