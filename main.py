import random
from fastmcp import FastMCP
mcp=FastMCP(name="demo server")
@mcp.tool()
def Roll_a_dice()->int:
    """simulate rolling dice"""
    return random.randint(1,6)

@mcp.tool()
def Roll_multiple_dice(num_dice:int=1)->list[int]:
    """Roll multiple dice"""
    return [Roll_a_dice() for _ in range(num_dice)]

@mcp.tool()
def add_numbers(a:float, b:float)->float:
    """add two numbers"""
    return a+b

if __name__=="__main__":
    mcp.run()