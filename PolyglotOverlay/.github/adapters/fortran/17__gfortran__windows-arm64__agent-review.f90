! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:windows-arm64:agent-review:17
! capability: agent-review
! runtime: gfortran
! platform: windows-arm64
! status: buildable-reference
program adapter17agentreview
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"agent-review","status":"buildable-reference"}'
end program adapter17agentreview
