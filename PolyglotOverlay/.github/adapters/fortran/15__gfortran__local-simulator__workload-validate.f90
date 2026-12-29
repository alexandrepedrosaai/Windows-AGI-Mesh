! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:local-simulator:workload-validate:15
! capability: workload-validate
! runtime: gfortran
! platform: local-simulator
! status: buildable-reference
program adapter15workloadval
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"workload-validate","status":"buildable-reference"}'
end program adapter15workloadval
