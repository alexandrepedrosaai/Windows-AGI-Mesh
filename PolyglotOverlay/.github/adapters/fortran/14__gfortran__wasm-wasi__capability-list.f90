! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:wasm-wasi:capability-list:14
! capability: capability-list
! runtime: gfortran
! platform: wasm-wasi
! status: buildable-reference
program adapter14capabilityl
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"capability-list","status":"buildable-reference"}'
end program adapter14capabilityl
