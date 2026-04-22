#Python Studies #5
#CS1 Solar System
import math
import turtle

class SolarSystem:
    def __init__(self, width, height):
        self.thesun = None
        self.planets = []
        self.ssturtle = turtle.Turtle()
        self.ssturtle.hideturtle()
        self.ssscreen = turtle.Screen()
        self.ssscreen.setworldcoordinates(-width/2.0,-height/2.0,width/2.0,height/2.0)
        self.ssscreen.tracer(50)
    def addSun(self, asun):
        self.thesun = asun

    def addPlanets(self, aplanet):
        self.planets.append(aplanet)

    def movePlanets(self):
        G = .1
        dt = .001
        for p in self.planets:

            p.moveTo(p.getXPos() + dt * p.getXVel(), p.getYPos() + dt * p.getYVel())

            rx = self.thesun.getXPos() - p.getXPos()
            ry = self.thesun.getYPos() - p.getYPos()
            r = math.sqrt(rx**2 + ry**2)

            gravityx = G * self.thesun.getMass()*rx/r**3
            gravityy = G * self.thesun.getMass()*ry/r**3

            p.setXVel(p.getXVel() + dt *gravityx)

            p.setYVel(p.getYVel() + dt * gravityy)
        

class Sun:
    def __init__(self, sname, srad, smass):
        self.name = sname
        self.radius = srad
        self.mass = smass
        self.x = 0
        self.y = 0

        self.sturtle = turtle.Turtle()
        self.sturtle.shape("circle")
        self.sturtle.color("yellow")

    def getRadius(self):
        return self.radius
    def getMass(self):
        return self.mass
    def getXPos(self):
        return self.x
    def getYPos(self):
        return self.y

class Planet:
    def __init__(self, pname, prad, pmass, pdist, pvx, pvy, pcolor):
        self.name = pname
        self.radius = prad
        self.mass = pmass
        self.distance = pdist
        self.x = pdist
        self.y = 0
        self.velocityx = pvx
        self.velocityy = pvy
        self.color = pcolor

        self.pturtle = turtle.Turtle()
        self.pturtle.up()
        self.pturtle.color(self.color)
        self.pturtle.shape("circle")
        self.pturtle.goto(self.x,self.y)
        self.pturtle.down()

    def getName(self):
        return self.name
    def getRadius(self):
        return self.raadius
    def getMass(self):
        return self.mass
    def getDistance(self):
        return self.distance
    def getXPos(self):
        return self.x
    def getYPos(self):
        return self.y
    def getXVel(self):
        return self.velocityx
    def getYVel(self):
        return self.velocityy
    
    def moveTo(self, newx, newy):
        self.x = newx
        self.y = newy
        self.pturtle.goto(newx, newy)
    def setXVel(self, newvelx):
        self.velocityx = newvelx
    def setYVel(self, newvely):
        self.velocityy = newvely

class star:
    def __init__(self, stname, strad, stmass, stdist, stvx, stvy, stcolor):
        self.name = stname
        self.radius = strad
        self.mass = stmass
        self.distance = stdist
        self.x = stdist
        self.y = 0
        self.velocityx = stvx
        self.velocityy = stvy
        self.color = stcolor

        self.pturtle = turtle.Turtle()
        self.pturtle.up()
        self.pturtle.color(self.color)
        self.pturtle.shape("circle")
        self.pturtle.goto(self.x,self.y)
        self.pturtle.down()        

    

def createSSandAnimate():
    ss = SolarSystem(2,2)

    #adding the sun to our solar system
    sun = Sun("SUN", 5000, 10)
    ss.addSun(sun)

    m = Planet("EARTH", 47.5, 5000, 0.2, 0, 2.0, "green")
    ss.addPlanets(m)

    m = Planet("MARS", 20, 2500, .35, 0, 1.5, "red")
    ss.addPlanets(m)

    m = Planet("JUPITER", 30, 3000, -.375 , -0.2, 1.75, "orange")
    ss.addPlanets(m)

    a = Planet("Halley's Comet", 30, 3000, -.45, -0.3, 1.25, "grey")
    ss.addPlanets(a)

    s = star("Star1", 5,3 , 2, 0, 0, "gold")
    numTimePeriods = 20000
    for amove in range(numTimePeriods):
        ss.movePlanets()

    

createSSandAnimate()
