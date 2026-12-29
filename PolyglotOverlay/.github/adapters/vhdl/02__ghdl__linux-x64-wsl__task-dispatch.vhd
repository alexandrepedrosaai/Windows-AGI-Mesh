-- Generated Windows-AGI-Mesh polyglot adapter
-- adapter: vhdl:ghdl:linux-x64-wsl:task-dispatch:02
-- capability: task-dispatch
-- runtime: ghdl
-- platform: linux-x64-wsl
-- status: experimental-compile-target
library ieee; use ieee.std_logic_1164.all; use ieee.numeric_std.all;
entity agimesh_2_task_dispatch is port(value: in unsigned(31 downto 0); result: out unsigned(31 downto 0)); end;
architecture rtl of agimesh_2_task_dispatch is begin result <= value + 1; end rtl;
