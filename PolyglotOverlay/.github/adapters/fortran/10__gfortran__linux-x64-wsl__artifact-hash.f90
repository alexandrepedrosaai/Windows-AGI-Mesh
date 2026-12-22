! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:linux-x64-wsl:artifact-hash:10
! capability: artifact-hash
! runtime: gfortran
! platform: linux-x64-wsl
! status: buildable-reference
program adapter10artifacthas
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"artifact-hash","status":"buildable-reference"}'
end program adapter10artifacthas
