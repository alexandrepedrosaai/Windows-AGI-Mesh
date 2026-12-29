-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:container-oci:runtime-start:12
-- capability: runtime-start
-- runtime: ghdl
-- platform: container-oci
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_12_runtime_start is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_12_runtime_start is begin result <= value + 1; end rtl;
