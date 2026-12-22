-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:linux-arm64-wsl:photonic-simulate:19
-- capability: photonic-simulate
-- runtime: ghdl
-- platform: linux-arm64-wsl
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_19_photonic_simulate is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_19_photonic_simulate is begin result <= value + 1; end rtl;
