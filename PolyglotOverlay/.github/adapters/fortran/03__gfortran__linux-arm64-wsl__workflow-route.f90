! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:linux-arm64-wsl:workflow-route:03
! capability: workflow-route
! runtime: gfortran
! platform: linux-arm64-wsl
! status: buildable-reference
program adapter03workflowrou
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"workflow-route","status":"buildable-reference"}'
end program adapter03workflowrou
