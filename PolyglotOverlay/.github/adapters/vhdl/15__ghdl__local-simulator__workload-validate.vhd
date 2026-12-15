-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:local-simulator:workload-validate:15
-- capability: workload-validate
-- runtime: ghdl
-- platform: local-simulator
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_15_workload_validate is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_15_workload_validate is begin result <= value + 1; end rtl;
