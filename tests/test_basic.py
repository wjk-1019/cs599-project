import sys
sys.path.insert(0, '.')

from src.config.settings import config, AppConfig
from src.config.prompts import create_chat_prompt, SYSTEM_PROMPT
print('[OK] config imports')

from src.tools.calculator import calculator
from src.tools.file_ops import read_file, write_file, list_files
from src.tools.registry import get_default_tools
print('[OK] tools imports')

from src.memory.conversation import ConversationMemory
print('[OK] memory imports')

from src.utils.monitor import TraceLogger
print('[OK] utils imports')

result = calculator.invoke('2 + 3')
assert result == '5', f'Expected 5, got {result}'
print('[OK] calculator works')

prompt = create_chat_prompt()
msgs = prompt.format_messages(chat_history=[], input='hello')
assert len(msgs) == 2
print('[OK] prompt template works')

tools = get_default_tools()
assert len(tools) >= 3
print(f'[OK] {len(tools)} tools registered')

mem = ConversationMemory(persist_dir='/tmp/dt')
mem.add_message('t', 'human', 'hi')
mem.add_message('t', 'ai', 'hello')
assert len(mem.get_history('t')) == 2
print('[OK] memory works')

trace = TraceLogger(log_dir='/tmp/dt_traces')
trace.log_tool_call('calc', '2+3', '5', 1.2)
summary = trace.get_summary()
assert summary['tool_calls'] == 1
print('[OK] trace logger works')

print('\nAll basic tests passed!')
