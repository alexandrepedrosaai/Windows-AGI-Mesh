! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:windows-arm64:memory-checkpoint:09
! capability: memory-checkpoint
! runtime: gfortran
! platform: windows-arm64
! status: buildable-reference
program adapter09memorycheck
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"memory-checkpoint","status":"buildable-reference"}'
end program adapter09memorycheck
