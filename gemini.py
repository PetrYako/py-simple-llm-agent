from sys import exit
from google import genai
from google.genai import types
from google.genai.types import GenerateContentResponseUsageMetadata

from config import api_key
from functions.tools import available_functions, call_function


class Gemini:
    def __init__(self, verbose: str, system_prompt: str):
        self.client = genai.Client(api_key=api_key)
        self.model = "gemini-2.5-flash"
        self.messages = []
        self.verbose = verbose
        self.system_prompt = system_prompt

    def ask(self, question: str) -> str | None:
        self.messages.append(
            types.Content(role="user", parts=[types.Part(text=question)])
        )
        if self.verbose:
            print(f"User prompt: {question}")
        for _ in range(20):
            response = self.client.models.generate_content(
                model=self.model,
                contents=self.messages,
                config=types.GenerateContentConfig(
                    system_instruction=self.system_prompt, tools=[available_functions]
                ),
            )
            if response.candidates:
                for candidate in response.candidates:
                    self.messages.append(candidate.content)
            if response.usage_metadata is None:
                raise RuntimeError("Gemini failed to respond")
            if self.verbose:
                self.print_usage(response.usage_metadata)
            if response.function_calls:
                function_results = []
                for fc in response.function_calls:
                    function_call_result = call_function(fc)
                    parts = function_call_result.parts
                    if not parts:
                        raise RuntimeError("Call function no parts")
                    first_part_func_resp = parts[0].function_response
                    if not first_part_func_resp:
                        raise RuntimeError("Call function part 1 no function response")
                    first_part_response = first_part_func_resp.response
                    if not first_part_response:
                        raise RuntimeError("Call function no response in func call")
                    function_results.append(parts[0])
                    if self.verbose:
                        print(f"-> {first_part_response}")
                self.messages.append(types.Content(role="user", parts=function_results))    
            else:
                return response.text
        print("Agent stuck in the loop and can't answer after 20 attempts")        
        exit(1)

    def print_usage(self, metadata: GenerateContentResponseUsageMetadata):
        print(f"Prompt token: {metadata.prompt_token_count}")
        print(f"Response tokens: {metadata.candidates_token_count}")
