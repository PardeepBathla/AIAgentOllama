from mcp.client.sse import sse_client
from mcp import ClientSession

MCP_URL = "http://127.0.0.1:8000/sse" # mcp client library i.e mcp.client.see imported above is giving this mcp server url. Basically our whole project mcp-ai-tutor is hosted on server and can be called using above url

async def list_mcp_tools():
    async with sse_client(url = MCP_URL) as streams: # MCP server se live stream connection bana raha hai
        async with ClientSession(*streams) as session: # streams ko use karke ek client session bana raha hai
            await session.initialize() # server ke saath handshake/setup karta hai
            tools = await session.list_tools() # MCP server se available tools ki list fetch karta hai
            return tools


async def call_mcp_tool(tool_name: str, arguments: dict):
    async with sse_client(url=MCP_URL) as streams:
        async with ClientSession(*streams) as session:
            await session.initialize()
            result =  await session.call_tool(tool_name, arguments)
            return result