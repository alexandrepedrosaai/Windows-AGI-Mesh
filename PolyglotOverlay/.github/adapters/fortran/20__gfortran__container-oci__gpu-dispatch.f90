! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:container-oci:gpu-dispatch:20
! capability: gpu-dispatch
! runtime: gfortran
! platform: container-oci
! status: buildable-reference
program adapter20gpudispatch
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"gpu-dispatch","status":"buildable-reference"}'
end program adapter20gpudispatch
