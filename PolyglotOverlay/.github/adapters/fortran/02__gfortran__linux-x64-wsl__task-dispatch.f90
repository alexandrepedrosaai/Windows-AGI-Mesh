! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:linux-x64-wsl:task-dispatch:02
! capability: task-dispatch
! runtime: gfortran
! platform: linux-x64-wsl
! status: buildable-reference
program adapter02taskdispatc
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"task-dispatch","status":"buildable-reference"}'
end program adapter02taskdispatc
