-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:local-simulator:vector-reduce:07
-- capability: vector-reduce
-- runtime: ghdl
-- platform: local-simulator
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_7_vector_reduce is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_7_vector_reduce is begin result <= value + 1; end rtl;
