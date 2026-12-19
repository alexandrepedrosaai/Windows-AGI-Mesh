-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:windows-arm64:agent-review:17
-- capability: agent-review
-- runtime: ghdl
-- platform: windows-arm64
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_17_agent_review is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_17_agent_review is begin result <= value + 1; end rtl;
