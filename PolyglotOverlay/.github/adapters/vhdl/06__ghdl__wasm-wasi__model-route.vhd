-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:wasm-wasi:model-route:06
-- capability: model-route
-- runtime: ghdl
-- platform: wasm-wasi
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_6_model_route is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_6_model_route is begin result <= value + 1; end rtl;
