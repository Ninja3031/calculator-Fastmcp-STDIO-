#HTTP
from fastapi import FastAPI
from fastapi_mcp import FastApiMCP


#1. Lets make a fastAPI app(that means api first)

app = FastAPI(title="Calculator API")

@app.post("/multiply")
def multiply_numbers(a: float, b: float):
    """Multiply two numbers.
    args: a (float): The first number
        : b (float): The second number
        
    return: float: The product of the two numbers.
    """
    result = a * b
    return {"result": result}

@app.post("/add")
def add_numbers(a: float, b: float):    
    """Add two numbers.
    args: a (float): The first number
        : b (float): The second number
        
    return: float: The sum of the two numbers.
    """
    result = a + b
    return {"result": result}

@app.post("/subtract")
def subtract_numbers(a: float, b: float):
    """Subtract two numbers.
    args: a (float): The first number
        : b (float): The second number
        
    return: float: The difference of the two numbers.
    """
    result = a - b
    return {"result": result}   

@app.post("/divide")
def divide_numbers(a: float, b: float):
    """Divide two numbers.
    args : a(float): The first number
        : b(float): The second number
        
    return: float: The quotient of the two numbers.
    """
    if b == 0:
        raise ValueError("Cannot divide by zero")
    result = a / b
    return {"result": result}   


#convert it to mcp 
mcp = FastApiMCP(app , name="Calculator")   
mcp.mount_http()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="localhost", port=8002)