! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:azure:benchmark-score:05
! capability: benchmark-score
! runtime: gfortran
! platform: azure
! status: buildable-reference
program adapter05benchmarksc
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"benchmark-score","status":"buildable-reference"}'
end program adapter05benchmarksc
