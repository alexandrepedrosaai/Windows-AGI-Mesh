-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:local-simulator:azure-target:23
-- capability: azure-target
-- runtime: ghdl
-- platform: local-simulator
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_23_azure_target is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_23_azure_target is begin result <= value + 1; end rtl;
