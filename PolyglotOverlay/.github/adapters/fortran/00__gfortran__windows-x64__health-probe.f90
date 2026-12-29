! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:windows-x64:health-probe:00
! capability: health-probe
! runtime: gfortran
! platform: windows-x64
! status: buildable-reference
program adapter00healthprobe
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"health-probe","status":"buildable-reference"}'
end program adapter00healthprobe
