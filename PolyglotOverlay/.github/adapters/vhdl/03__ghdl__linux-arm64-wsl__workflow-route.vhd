-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:linux-arm64-wsl:workflow-route:03
-- capability: workflow-route
-- runtime: ghdl
-- platform: linux-arm64-wsl
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_3_workflow_route is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_3_workflow_route is begin result <= value + 1; end rtl;
