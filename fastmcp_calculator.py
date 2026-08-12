#libraries

from fastmcp import FastMCP
#creating an mcp object
mcp = FastMCP(name = "Calculator")

#time to use the mcp decorator
mcp.tool()
def multiply(a: float , b : float) -> float:
    #description of the tool , dockstream imp so that the agent knows what to do 
    """Multiply two numbers.
    args: a (float): The first number
        : b (float): The second number
        
    return: float: The product of the two numbers.
    
    """
    return a * b

mcp.tool(
    name = "add",
    description = "Add two numbers",
    #key words tp recognize the tool
    tags = ["math" , "arithmetic"],
)

def add_numbers(x : float , y : float) -> float:
    """Add two numbers.
    args: x (float): The first number
        : y (float): The second number
        
    return: float: The sum of the two numbers.
    """
    
    return x + y




