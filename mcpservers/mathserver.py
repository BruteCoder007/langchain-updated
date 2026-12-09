from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Math") # math is the server name of the mcp server

@mcp.tool()
def add(a: int , b: int)->int:
    """_summary_
            tool to add two numbers
        args:
            integer a
            integer b
         result:
            integer addition of a and b
    """
    return a + b

@mcp.tool()
def multiply(a: int , b: int)->int:
    """_summary_
            tool to multiply two numbers
        args:
            integer a
            integer b
         result:
            integer multiplication of a and b
    """
    return a * b

if __name__ == "__main__":
    mcp.run(transport="stdio") #we're setting the transport as stdio protocol (use stdin and stdout to receive and respond to tool)

