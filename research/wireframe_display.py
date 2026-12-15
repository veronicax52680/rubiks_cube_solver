# https://www.petercollingridge.co.uk/explorations/pygame/nodes-and-edges/

import wireframe 
import pygame

key_to_function = {
    pygame.K_LEFT:   (lambda x: x.translateAll('x', -10)),
    pygame.K_RIGHT:  (lambda x: x.translateAll('x',  10)),
    pygame.K_DOWN:   (lambda x: x.translateAll('y',  10)),
    pygame.K_UP:     (lambda x: x.translateAll('y', -10)),
    pygame.K_EQUALS: (lambda x: x.scaleAll(1.25)),
    pygame.K_MINUS:  (lambda x: x.scaleAll( 0.8)), 
    pygame.K_q: (lambda x: x.rotateAll('X',  0.1)),
    pygame.K_w: (lambda x: x.rotateAll('X', -0.1)),
    pygame.K_a: (lambda x: x.rotateAll('Y',  0.1)),
    pygame.K_s: (lambda x: x.rotateAll('Y', -0.1)),
    pygame.K_z: (lambda x: x.rotateAll('Z',  0.1)),
    pygame.K_x: (lambda x: x.rotateAll('Z', -0.1))}

class ProjectionViewer: 
    def __init__(self, width, height): 
        self.width = width
        self.height = height 
        self.screen = pygame.display.set_mode((width, height))
        pygame.display.set_caption("Wireframe Display")
        self.background = (10, 10, 50)

        self.wireframes = {}
        self.displayNodes = True 
        self.displayEdges = True 
        self.nodeColor = (255, 255, 255)
        self.edgeColor = (200, 200, 200)
        self.nodeRadius = 4

    def run(self): 

        running = True 
        while running: 
            for event in pygame.event.get(): 
                if event.type == pygame.QUIT: 
                    running = False

                elif event.type == pygame.KEYDOWN: 
                    if event.key in key_to_function: 
                        key_to_function[event.key](self)

            self.display()
            pygame.display.flip()

    def addWireframe(self, name, wireframe): 
        self.wireframes[name] = wireframe

    def display(self): 
        self.screen.fill(self.background)

        for wireframe in self.wireframes.values(): 
            if self.displayEdges: 
                for edge in wireframe.edges: 
                    # draw an anti-aliasing line (removes jagged edges)
                    pygame.draw.aaline(self.screen, self.edgeColor, (edge.start.x, edge.start.y), (edge.stop.x, edge.stop.y), 1)
            if self.displayNodes: 
                for node in wireframe.nodes: 
                    pygame.draw.circle(self.screen, self.nodeColor, (int(node.x), int(node.y)), self.nodeRadius, 0)

    def translateAll(self, axis, d):
        for wireframe in self.wireframes.values():
            wireframe.translate(axis, d)

    def scaleAll(self, scale):
        center_x = self.width/2
        center_y = self.height/2

        for wireframe in self.wireframes.values():
            wireframe.scale(center_x, center_y, scale)

    def rotateAll(self, axis, theta): 
        rotateFunction = "rotate" + axis 

        for wireframe in self.wireframes.values(): 
            center = wireframe.findCenter()
            getattr(wireframe, rotateFunction)(center[0], center[1], center[2], theta)

    # def offscreen(self): 
    # add detection for it being off screen 

cube = wireframe.Wireframe()
cube.addNodes([(x ,y, z) for x in (50, 250) for y in (50, 250) for z in (50, 250)])
cube.addEdges([(n,n+4) for n in range(0,4)]+[(n,n+1) for n in range(0,8,2)]+[(n,n+2) for n in (0,1,4,5)])

pv = ProjectionViewer(400, 300)
pv.addWireframe("cube", cube)
pv.run()