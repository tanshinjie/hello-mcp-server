from mcp.server.fastmcp import FastMCP

mcp = FastMCP("simple-server")

@mcp.tool()
def echo(text: str) -> str:
    """Echo back the input text."""
    return text

@mcp.resource("hello.txt")
def hello():
    return """
Hello from MCP!
This is some mock data for testing purposes.
Line 1: Foo
Line 2: Bar
Line 3: Baz
"""

if __name__ == "__main__":
    mcp.run()
