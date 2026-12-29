! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:windows-x64:edge-inference:24
! capability: edge-inference
! runtime: gfortran
! platform: windows-x64
! status: buildable-reference
program adapter24edgeinferen
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"edge-inference","status":"buildable-reference"}'
end program adapter24edgeinferen
