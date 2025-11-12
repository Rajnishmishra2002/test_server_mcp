from fastmcp import FastMCP
import random
import json

# Creatinf the FastMCP Server
mcp = FastMCP("Simple Calculator Server")

# Tool :Add two number


@mcp.tool
def add(a: int, b: int) -> int:
    """Add two numbers togather 
        Args :
        a:first number 
        b:second number 

        Returns 
            The sum of a and b 

        """
    return a+b

# Tool Generate random number


@mcp.tool
def random_number(min_val: int = 1, max_val: int = 100) -> int:
    """Generate a random number withing the range 

    Args :
    min_val :Minimum value 
    max_val : Maximum Value 
    Returns
    A random number between them """

    return random.randint(min_val, max_val)

# Resource server info


@mcp.resource("info://server")
def server_info() -> str:
    """Get the information about this server"""
    info = {
        "name": "Simple Calculator Server",
        "version": "1.0.0",
        "description": "A basic mcp server with math tools",
        "tools": ["add", "random_number"],
        "author": "Your Name"
    }
    return json.dumps(info, indent=2)


# Start the server
if __name__ == "__main__":
    mcp.run(transport="http", host="0.0.0.0", port=8000)
