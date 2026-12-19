! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:wasm-wasi:model-route:06
! capability: model-route
! runtime: gfortran
! platform: wasm-wasi
! status: buildable-reference
program adapter06modelroute
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"model-route","status":"buildable-reference"}'
end program adapter06modelroute
