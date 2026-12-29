! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:container-oci:failure-fallback:28
! capability: failure-fallback
! runtime: gfortran
! platform: container-oci
! status: buildable-reference
program adapter28failurefall
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"failure-fallback","status":"buildable-reference"}'
end program adapter28failurefall
