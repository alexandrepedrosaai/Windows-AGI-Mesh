! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:wasm-wasi:wsl-probe:22
! capability: wsl-probe
! runtime: gfortran
! platform: wasm-wasi
! status: buildable-reference
program adapter22wslprobe
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"wsl-probe","status":"buildable-reference"}'
end program adapter22wslprobe
