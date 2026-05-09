from prompts import system_prompt
from cli_commands_parser import args
from gemini import Gemini

gemini = Gemini(verbose=args.verbose, system_prompt=system_prompt)
print(f"Response:\n{gemini.ask(args.user_prompt)}")