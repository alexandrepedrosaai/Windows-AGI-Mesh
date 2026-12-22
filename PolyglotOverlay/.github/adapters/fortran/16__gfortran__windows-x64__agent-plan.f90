! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:windows-x64:agent-plan:16
! capability: agent-plan
! runtime: gfortran
! platform: windows-x64
! status: buildable-reference
program adapter16agentplan
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"agent-plan","status":"buildable-reference"}'
end program adapter16agentplan
