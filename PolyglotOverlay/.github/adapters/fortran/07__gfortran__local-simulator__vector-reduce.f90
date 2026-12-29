! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:local-simulator:vector-reduce:07
! capability: vector-reduce
! runtime: gfortran
! platform: local-simulator
! status: buildable-reference
program adapter07vectorreduc
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"vector-reduce","status":"buildable-reference"}'
end program adapter07vectorreduc
