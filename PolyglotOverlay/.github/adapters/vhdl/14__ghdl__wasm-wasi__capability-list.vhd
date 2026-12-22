-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:wasm-wasi:capability-list:14
-- capability: capability-list
-- runtime: ghdl
-- platform: wasm-wasi
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_14_capability_list is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_14_capability_list is begin result <= value + 1; end rtl;
