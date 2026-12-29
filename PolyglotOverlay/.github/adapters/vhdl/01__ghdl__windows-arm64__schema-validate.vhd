-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:windows-arm64:schema-validate:01
-- capability: schema-validate
-- runtime: ghdl
-- platform: windows-arm64
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_1_schema_validate is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_1_schema_validate is begin result <= value + 1; end rtl;
