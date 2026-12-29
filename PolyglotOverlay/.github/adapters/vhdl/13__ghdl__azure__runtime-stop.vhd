-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:azure:runtime-stop:13
-- capability: runtime-stop
-- runtime: ghdl
-- platform: azure
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_13_runtime_stop is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_13_runtime_stop is begin result <= value + 1; end rtl;
