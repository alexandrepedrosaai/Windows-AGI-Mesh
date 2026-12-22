! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:azure:deterministic-selftest:29
! capability: deterministic-selftest
! runtime: gfortran
! platform: azure
! status: buildable-reference
program adapter29deterministi
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"deterministic-selftest","status":"buildable-reference"}'
end program adapter29deterministi
