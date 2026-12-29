! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:container-oci:telemetry-emit:04
! capability: telemetry-emit
! runtime: gfortran
! platform: container-oci
! status: buildable-reference
program adapter04telemetryem
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"telemetry-emit","status":"buildable-reference"}'
end program adapter04telemetryem
