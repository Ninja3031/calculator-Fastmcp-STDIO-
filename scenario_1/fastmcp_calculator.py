#libraries

from fastmcp import FastMCP
#creating an mcp object
mcp = FastMCP(name = "Calculator")

#time to use the mcp decorator
@mcp.tool()
def multiply(a: float , b : float) -> float:
    #description of the tool , dockstream imp so that the agent knows what to do 
    """Multiply two numbers.
    args: a (float): The first number
        : b (float): The second number
        
    return: float: The product of the two numbers.
    
    """
    return a * b
#the description for the add is different since it has taken
#description form the tool fn intead of the args
@mcp.tool(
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

@mcp.tool(
    name = "subtract",
    description = "Subtract two numbers",
    #key words to recognize the tool
    tags = ["math" , "arithmetic"],
)
def subtract(a:float , b:float) -> float:
    """Subtract two numbers.
    
    args: a (float): The first number
        : b (float): The second number
        
    return: float: The difference of the two numbers.
    
    """
    
    return a - b


@mcp.tool()
def divide(a:float , b:float) -> float:
    """Divide two numbers.
    
    args : a(float): The first number
         : b(float): The second number
         
    return: float: The quotient of the two numbers.
    
    """
    
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

if __name__ == "__main__":
    mcp.run() #studio by default
    
    
    


