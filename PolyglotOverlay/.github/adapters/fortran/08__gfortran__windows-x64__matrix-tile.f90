! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:windows-x64:matrix-tile:08
! capability: matrix-tile
! runtime: gfortran
! platform: windows-x64
! status: buildable-reference
program adapter08matrixtile
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"matrix-tile","status":"buildable-reference"}'
end program adapter08matrixtile
