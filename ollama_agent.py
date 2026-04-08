from typing import Tuple
import os
from dotenv import load_dotenv
load_dotenv()

# Bypass system proxy (e.g. Sophos) for localhost Ollama requests
os.environ.setdefault('NO_PROXY', 'localhost,127.0.0.1')
os.environ.setdefault('no_proxy', 'localhost,127.0.0.1')

import tiktoken
from typing import Dict
from langchain_ollama import ChatOllama
from langchain_openai import ChatOpenAI
from langchain_core.messages import ToolMessage
import subprocess
import requests
import shutil
import sys
from rich.console import Console
from rich.markdown import Markdown
from rich.rule import Rule
from rich.live import Live
from rich.text import Text

console = Console()

GREEN='\033[92m'
RED='\033[91m'
YELLOW='\033[93m'
BLUE='\033[94m'
MAGENTA='\033[95m'
CYAN='\033[96m'
ENDC='\033[0m'

def run_command(command:str)->Tuple[str,int]:
    current_env = os.environ.copy()
    try:
        result = subprocess.run(
            command,
            shell=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            env=current_env
        )
        return result.stdout, result.returncode
    except Exception as e:
        return str(e), 1

llm=ChatOllama(
    model=os.getenv('OLLAMA_MODEL'),
    base_url=os.getenv('OLLAMA_BASE_URL','http://localhost:11434'),
)

tools=[run_command]
llm=llm.bind_tools(tools)

available_tools={func.__name__:func for func in tools}
messages=[{'role':'system','content':'You are a AI agent to navigate directories and run complex projects. The run_command tool is configured to run commands for windows environment, by using subprocesses.run() method'}]

def estimateTokens(text,model='',unpredictable=False):
    if not unpredictable and not model:
        raise Exception('model required')
    try:
        if unpredictable:
            enc=tiktoken.get_encoding('o200k_base')
        else:
            enc=tiktoken.get_encoding(model)
        return len(enc.encode(text))
    except Exception:
        return len(text)//4

if __name__=='__main__':
    text=''
    full_msg=None
    while (prompt:=input(f"{GREEN}\nYou: "))!="/bye":
        messages.append({'role':'user','content':prompt})
        text=''
        while True:
            console.print(Rule(style='dim'))
            with Live(console=console, refresh_per_second=8) as live:
                for response in llm.stream(messages):
                    text += response.content
                    if full_msg is None:
                        full_msg = response
                    else:
                        full_msg += response
                    if text.strip():
                        live.update(Markdown(text))
            console.print(Rule(style='dim'))

            if full_msg.tool_calls:
                print(f"{GREEN}Tool executed: {full_msg.tool_calls[0]['name']}{ENDC}")
                messages.append(full_msg)
                try:
                    result=available_tools[full_msg.tool_calls[0]['name']](**full_msg.tool_calls[0]['args'])
                except Exception as e:
                    result=str(e)
                messages.append(ToolMessage(content=result,tool_call_id=full_msg.tool_calls[0]['id']))
                full_msg=None
            else:
                messages.append(full_msg)
                full_msg=None
                break