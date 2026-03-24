from mcp_client import list_mcp_tools, call_mcp_tool
from llm_ollama import call_llm
from langchain_core.messages import AIMessage
from prompt import get_prompt

class ChatAgent:
    
    def needs_tool_execution(self, llm_response: AIMessage) -> bool:
        return bool(llm_response.tool_calls)
    
    async def run(self, query: str) -> str:

        tools_response = await list_mcp_tools()
        
        tools = [
            {
                "type": "function",
                "function": {
                    "name": tool.name,
                    "description": tool.description,
                    "parameters": tool.inputSchema,
                },
            }
            for tool in tools_response.tools
        ]
        print("\n tools", tools)

        custom_prompt = get_prompt(query)

        print("\n custom prompt 1", custom_prompt)

        llm_response = call_llm(custom_prompt, tools) # giving  prompt + mcp tools list to llm

        print("\n llm response 1", llm_response)
        
        if self.needs_tool_execution(llm_response): # From llm responnse we will check which mcp tool ll has suggested to use on the basis of query we have passed

            tool_call = llm_response.tool_calls[0]

            tool_result = await call_mcp_tool( # call mcp tool and get result
                tool_name=tool_call["name"],
                arguments=tool_call["args"]
            )

            print("\n tool result", tool_result)

            custom_prompt = get_prompt(query, tool_result)

            print("\n custom prompt 2", custom_prompt)

            llm_response = call_llm(custom_prompt, tools) # Give prompt + tool_result + mcp tools list to llm 

            print("\n llm response 2", llm_response)

            final_answer = llm_response.content # Final Response

            print("\n final_answer is", final_answer)
        else:
            final_answer = llm_response.content
        
        return final_answer
