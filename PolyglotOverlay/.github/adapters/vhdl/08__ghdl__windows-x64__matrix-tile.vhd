-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:windows-x64:matrix-tile:08
-- capability: matrix-tile
-- runtime: ghdl
-- platform: windows-x64
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_8_matrix_tile is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_8_matrix_tile is begin result <= value + 1; end rtl;
