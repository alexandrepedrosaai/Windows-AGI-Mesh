! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:windows-arm64:security-policy:25
! capability: security-policy
! runtime: gfortran
! platform: windows-arm64
! status: buildable-reference
program adapter25securitypol
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"security-policy","status":"buildable-reference"}'
end program adapter25securitypol
