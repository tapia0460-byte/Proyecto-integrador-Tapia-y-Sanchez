# Juego proyecto integrador
from random import randint, choice

class MapGrid:
    def __init__(self, width=30, height=15):
        self.width = width
        self.height = height
        self.walls = []

def draw_grid(graph):
    for y in range(graph.height):
        for x in range(graph.width):
            if (x, y) in graph.walls:
                print('# ', end="")         
            else:                
                print('. ', end="")        
        print()

def get_walls(g, pct=0.3):
    out = []
    for i in range(int(g.height*g.width*pct)//2):    
        x = randint(1, g.width-1)
        y = randint(1, g.height-2)                    
        out.append((x, y))        
    return out

g = MapGrid()
g.walls = get_walls(g,0.5)
draw_grid(g)