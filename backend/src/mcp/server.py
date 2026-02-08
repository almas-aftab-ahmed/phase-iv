import asyncio
from mcp.server import Server
from mcp.types import TextContent, Prompt, PromptResult, CallToolResult, Tool
from pydantic import BaseModel
from typing import Dict, Any, List
import json


class MCPServer:
    def __init__(self):
        self.server = Server("todo-agent-server")
        self.tools = {}

    async def initialize(self):
        """Initialize the MCP server with tools."""
        # Register tools with the server
        for tool_name, tool_func in self.tools.items():
            self.server.add_tool_definition(
                Tool(
                    name=tool_name,
                    description=tool_func.__doc__ or f"Tool for {tool_name}",
                    input_schema={
                        "type": "object",
                        "properties": {},
                        "required": []
                    }
                )
            )

        @self.server.request_handler("tools/call")
        async def handle_call_tool_request(context, params):
            tool_name = params.name
            arguments = params.arguments or {}
            
            if tool_name in self.tools:
                try:
                    result = await self.tools[tool_name](arguments)
                    return CallToolResult(output=[TextContent(type="text", text=json.dumps(result))])
                except Exception as e:
                    return CallToolResult(error={"message": str(e)})
            else:
                return CallToolResult(error={"message": f"Tool '{tool_name}' not found"})
        
        # Add prompts handler
        @self.server.request_handler("prompts/list")
        async def handle_list_prompts_request(context):
            return {"prompts": []}

        @self.server.request_handler("prompts/get")
        async def handle_get_prompt_request(context, params):
            return PromptResult(prompt=Prompt(
                name=params.name,
                description="",
                messages=[]
            ))

    def register_tool(self, name: str, func):
        """Register a tool with the server."""
        self.tools[name] = func

    async def start(self, host: str = "localhost", port: int = 8001):
        """Start the MCP server."""
        await self.initialize()
        print(f"MCP Server starting on {host}:{port}")
        await self.server.run_tcp(host, port)

    async def stop(self):
        """Stop the MCP server."""
        await self.server.shutdown()


# Global server instance
mcp_server = MCPServer()