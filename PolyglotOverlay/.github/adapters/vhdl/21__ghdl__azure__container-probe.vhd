-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:azure:container-probe:21
-- capability: container-probe
-- runtime: ghdl
-- platform: azure
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_21_container_probe is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_21_container_probe is begin result <= value + 1; end rtl;
