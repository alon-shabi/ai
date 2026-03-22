from google import genai
from google.genai import types
from functions.prompts import system_prompt
from functions.call_function import available_functions, call_function

def run_agent_loop(client, user_prompt, max_iterations=20, verbose=False):
    messages = [types.Content(role="user", parts=[types.Part(text=user_prompt)])]

    for _ in range(max_iterations):
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],
                system_instruction=system_prompt,
                temperature=0
            )
        )

        function_responses = []

        for candidate in response.candidates:
            if candidate.content:
                messages.append(candidate.content)

        if response.function_calls:
            for fc in response.function_calls:
                result = call_function(fc, verbose=verbose)
                function_responses.append(result)
                if verbose:
                    print(f"-> {result.parts[0].function_response.response}")
        else:
            print("Final response:")
            print(response.text)
            return

        if function_responses:
            parts_to_add = []
            for fr in function_responses:
                parts_to_add.extend(fr.parts)
            messages.append(types.Content(role="user", parts=parts_to_add))

    print(f"Maximum iterations ({max_iterations}) reached without final response")
    exit(1)
