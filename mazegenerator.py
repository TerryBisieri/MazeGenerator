import random
import turtle

def listsum(input):
    my_sum = 0
    for row in input:
        my_sum += sum(row)
    return my_sum

def mazegenerate(sizex, sizey):
    Walls=[[[1,1,1,1] for a in range(sizex)] for b in range(sizey)]
    x=0
    y=0
    visitsum=0
    currentnode=[x,y]
    visited= [[0 for a in range(sizex)] for b in range(sizey)]
    visited[x][y]=1
    visitn= [[x,y]]
    n=0
    while visitsum!=(sizex*sizey):#check to see if finished
        options=[0,0,0,0]
        if x!=0:
            if visited[y] [x-1]==0:
                options[0]=1
                #wall can be removed on the left
        if y!=sizey-1:
            if visited[y+1] [x]==0:
                options[1]=1
                #wall can be removed from above
        if x!=sizex-1:
            if visited[y][x+1]==0:
                options[2]=1
                #wall can be removed on the right
        if y!=0:
            if visited[y-1][x]==0:
                options[3]=1
                #wall can be removed from below
        if options==[0,0,0,0]:
            currentnode=visitn[n-1]
            x=currentnode[0]
            y=currentnode[1]
            n=n-1
            #moves back to the last node if there are no options
        else:
            nodefound=False
            while nodefound==False:
                randomint=random.randint(0,3)
                if options[randomint]==1:
                    if randomint==0:
                        oppositenode=[currentnode[0]-1,currentnode[1]] 
                        Walls[currentnode[1]][currentnode[0]][0]=0
                        Walls[oppositenode[1]][oppositenode[0]][2]=0
                    elif randomint==1:
                        oppositenode=[currentnode[0],currentnode[1]+1]
                        Walls[currentnode[1]][currentnode[0]][1]=0
                        Walls[oppositenode[1]][oppositenode[0]][3]=0
                    elif randomint==2:
                        oppositenode=[currentnode[0]+1,currentnode[1]]
                        Walls[currentnode[1]][currentnode[0]][2]=0
                        Walls[oppositenode[1]][oppositenode[0]][0]=0
                    else:
                        oppositenode=[currentnode[0],currentnode[1]-1]
                        Walls[currentnode[1]][currentnode[0]][3]=0
                        Walls[oppositenode[1]][oppositenode[0]][1]=0
                    n=n+1
                    visitn.insert(n,oppositenode)
                    currentnode=oppositenode
                    visited[currentnode[1]][currentnode[0]]=1
                    x=currentnode[0]
                    y=currentnode[1]
                    nodefound=True
            visitsum=listsum(visited)
    return Walls
def printmaze(sizex,sizey,Walls):
    startx=-380
    starty=-startx
    gridsize=(2*(-startx))/sizex
    turtle.clear()
    turtle.speed(3)
    turtle.penup()
    turtle.goto(startx, starty)
    turtle.pendown()
    turtle.goto(-startx, starty)
    turtle.goto(-startx, -starty)
    turtle.setheading(0)
    for y in range(sizex):
        turtle.penup()
        turtle.goto(startx, -starty+(y*gridsize))
        for x in range(sizey):
            if Walls[y][x][0]==1:
                turtle.pendown()
            else:
                turtle.penup()
            turtle.goto(startx+(x*gridsize), -starty+(y*gridsize))
            if Walls[y][x][3]==1:
                turtle.pendown()
            else:
                turtle.penup()
            turtle.forward(gridsize)
    turtle.left(90)
    for x in range(sizex):
        turtle.penup()
        turtle.goto(startx+(x*gridsize), -starty)
        for y in range(sizey):
            if Walls[y][x][0]==1:
                turtle.pendown()
            else:
                turtle.penup()
            turtle.forward(gridsize)
from PIL import Image

def savemazeimage():
    screen = turtle.getscreen()
    canvas = screen.getcanvas()

    # Save as EPS first
    canvas.postscript(file="maze3.eps")
    # Convert EPS to PNG
    img = Image.open("maze3.eps")
    img.save("maze3.png")

    print("Maze saved as maze3.png")
# main program
sizex=50
sizey=50
Walls=mazegenerate(sizex,sizey)
print(Walls)
printmaze(sizex,sizey,Walls)
savemazeimage()
turtle.done()