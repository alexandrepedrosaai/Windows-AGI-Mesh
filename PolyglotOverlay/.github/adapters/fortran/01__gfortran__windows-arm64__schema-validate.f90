! Generated Windows-AGI-Mesh polyglot adapter
! adapter: fortran:gfortran:windows-arm64:schema-validate:01
! capability: schema-validate
! runtime: gfortran
! platform: windows-arm64
! status: buildable-reference
program adapter01schemavalid
  implicit none
  integer :: value
  value = 1 + 1
  if (value /= 2) stop 1
  print *, '{"family":"fortran","capability":"schema-validate","status":"buildable-reference"}'
end program adapter01schemavalid
