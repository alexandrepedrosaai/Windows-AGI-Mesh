-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:windows-x64:agent-plan:16
-- capability: agent-plan
-- runtime: ghdl
-- platform: windows-x64
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_16_agent_plan is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_16_agent_plan is begin result <= value + 1; end rtl;
