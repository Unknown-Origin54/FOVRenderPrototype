import pygame
from pygame.locals import *
import math

pygame.init()
pygame.mouse.get_pressed(3)
screen_size = 900
screen = pygame.display.set_mode((screen_size, screen_size))
pygame.display.set_caption("Perspective View Proof of Concept")


fov = 110
center = (450, 450)
clock = pygame.time.Clock()
simrate = 60
stnd_font = pygame.font.SysFont('consolas', 40)

text = [':']
objects = {}
sliders = []
colors = {'black': (0, 0, 0),         'gray': (136, 136, 136), 'white': (255, 255, 255),
          'maroon': (153, 0, 0),      'red': (255, 0, 0),      'pink': (255, 105, 180),
          'forest_green': (0, 85, 0), 'green': (0, 204, 0),    'lime': (144, 238, 144),
          'navy': (0, 0, 153),        'blue': (0, 0, 255),     'sky_blue': (135, 206, 235),
          'orange': (255, 136, 0),    'purple': (204, 0, 204), 'yellow': (255, 255, 0),
          'magenta': (255, 0, 255),   'brown': (139, 69, 19),  'cyan': (8, 143, 143),
          'creator\'s_favorite': (255, 0, 204)}
box_color = colors['gray']


def points_add(point1, point2):
    point1x = point1[0]
    point1y = point1[1]
    point1z = point1[2]
    
    point2x = point2[0]
    point2y = point2[1]
    point2z = point2[2]
    
    return point1x + point2x, point1y + point2y, point1z + point2z


def points_sub(point1, point2):
    point1x = point1[0]
    point1y = point1[1]
    point1z = point1[2]
    
    point2x = point2[0]
    point2y = point2[1]
    point2z = point2[2]
    
    return point1x - point2x, point1y - point2y, point1z - point2z


def points_avg(point1, point2):
    point1x = point1[0]
    point1y = point1[1]
    point1z = point1[2]
    
    point2x = point2[0]
    point2y = point2[1]
    point2z = point2[2]
    
    return (point1x + point2x) / 2, (point1y + point2y) / 2, (point1z + point2z) / 2


def render():
    screen.fill(0x000000)
    fov_rad = math.tan(fov * math.pi / 360)
    
    for shape in objects:
        first_point = True
        for point in objects[shape].data[0]:
            x = float(point[0])
            y = float(point[1])
            z = float(point[2]) if int(point[2]) != 0 else 1.0
            projected_point = [x / z, y / z, 1]
            screen_point = [(screen_size / (2 * fov_rad))*(projected_point[0] + fov_rad),
                            (screen_size / (2 * fov_rad))*(projected_point[1] + fov_rad)]
            # Adjusting for pygame display and other weirdness Kitty don't want to actually fix :3
            screen_point = (screen_point[0], -screen_point[1] + screen_size)
            
            pygame.draw.circle(screen, colors['red'] if first_point else colors['white'], screen_point, 3)
            first_point = False
    
    control_box = pygame.draw.rect(screen, box_color, pygame.Rect(0, 860, 900, 60))
    text_to_render = stnd_font.render(text[0], True, 0x000000)
    screen.blit(text_to_render, control_box)
    
    pygame.display.flip()


def text_edit(item):
    global run, box_color
    render()
    text = '_' + item[0]
    editing = True
    current_character_index = len(text) - 1
    msg_rndr = False
    while editing:
        for event in pygame.event.get():
            if event.type == QUIT:
                pygame.quit()
                editing = False
                run = False
                quit()

            if event.type == KEYDOWN:
                msg_rndr = True
                if event.key == K_RETURN:
                    box_color = colors['gray']
                    editing = False
                if event.key == K_LEFT:
                    current_character_index -= 1
                if event.key == K_RIGHT:
                    current_character_index += 1

            if event.type == TEXTINPUT:
                text = f'{text[:current_character_index + 1]}{event.dict["text"]}{text[current_character_index + 1:]}'
                current_character_index += 1
            elif event.type == KEYDOWN and event.key == K_BACKSPACE and current_character_index != 1:  # Backspacing
                text = f'{text[:current_character_index]}{""}{text[current_character_index + 1:]}'
                current_character_index -= 1

            if current_character_index < 1:
                current_character_index = 1
            if current_character_index > len(text) - 1:
                current_character_index = len(text) - 1

            if msg_rndr:
                render()
                pygame.draw.line(screen, 0x000000, (22 * current_character_index, 860),
                                                         (22 * current_character_index, 900), 2)
                pygame.display.flip()

        item[0] = text[1:]
        clock.tick(simrate)
        

def execute(inp):
    try:
        command = inp.split(' ')
        order = command[0]
        if order == 'Create':
            print('\nCreating...', end=' ')
            shape = command[1]
            if shape == 'Point':
                print('Point!')
                details = command[2:]
                name = details[0]
                location = details[1].split(',')
                for i in range(3):
                    location[i] = float(location[i])
                print(f'{name}: {location}')
                objects[name] = Point(location)
                
            elif shape == 'Cube':
                print('Cube!')
                details = command[2:]
                name = details[0]
                origin = details[1].split(',')
                for i in range(3):
                    origin[i] = float(origin[i])
                scale = float(details[2])
                print(f'{name}: {origin}, {scale}')
                objects[name] = Cube(origin, scale)
            
            elif shape == 'RectPrism':
                print('RectPrism!')
                details = command[2:]
                # change for prism
                name = details[0]
                origin = details[1].split(',')
                for i in range(3):
                    origin[i] = float(origin[i])
                scale = float(details[2])
                print(f'{name}: {origin}, {scale}')
                objects[name] = Cube(origin, scale)
            
            elif shape == 'Slider':
                name, lower_bound, upper_bound, speed, step = command[1:6]
                pass
                
        elif order == 'Print':
            print('\nPrinting...')
            object = command[1]
            if object == 'Objects':
                details = command[2:]
                if details[0] == '*':
                    for i in objects:
                        print(i, objects[i])
                else:
                    if details[2] == '*':
                        print(objects[details[0]])
                    elif details[2] == 'Points':
                        print(objects[details[0]].points)
                    elif details[2] == 'Center':
                        print(objects[details[0]].center)
                    elif details[2] == 'Data':
                        print(objects[details[0]].data)
        
        elif order == 'CLEAR':
            if len(objects) == 0:
                print('Empty')
            else:
                print(f'{len(objects)} Objects Cleared')
                objects.clear()
        
        elif order == 'Move':
            respect = command[1]
            shape = command[2]
            details = command[3].split(',')
            print(f'\nMoving... {shape}!')
            if respect == 'Relative':
                print(f'{details} Relative to Itself!')
                for point in objects[shape].data[0]:
                    for val in range(3):
                        point[val] += float(details[val])
            elif respect == 'Fixed':
                print(f'To {details}!')
                for point in objects[shape].data[0]:
                    for val in range(3):
                        point[val] = float(details[val])
        
        else:
            print(f"INVALID\n  Attepting command:\n{inp}  --  ", end="")
            eval(inp)
                    
    except:
        try:
            print('FAIL\nattemting command:')
            
        except:
            # error msg
            print('ERROR')
            pass
            

class Cube:
    
    identity = 'cube'
    
    def __init__(self, origin, scale):
        self.points = [origin,
                       [origin[0], origin[1], origin[2] + scale],
                       [origin[0], origin[1] + scale, origin[2]],
                       [origin[0] + scale, origin[1], origin[2]],
                       [origin[0], origin[1] + scale, origin[2] + scale],
                       [origin[0] + scale, origin[1], origin[2] + scale],
                       [origin[0] + scale, origin[1] + scale, origin[2]],
                       [origin[0] + scale, origin[1] + scale, origin[2] + scale]]
        self.center = points_avg(self.points[0], self.points[-1])
        
        self.data = [self.points, self.center]


class Point:
    
    identity = 'point'
    
    def __init__(self, location):
        self.location = [location]
        
        self.data = [self.location]


class Slider:
    
    identity = 'slider'
    
    def __init__(self, name, upper, lower, speed):
        self.name = name
        self.upper_bound = upper
        self.lower_bound = lower
        self.current_value = self.lower_bound
        self.speed = speed
        self.direction = 1
        
        self.data = [self.name, self.upper_bound, self.lower_bound, self.speed]
    
    def slide(self):
        self.current_value += self.speed * self.direction

        if self.current_value < self.lower_bound:
            self.current_value = self.lower_bound
        elif self.current_value > self.upper_bound:
            self.current_value = self.upper_bound
        
        if self.current_value == self.lower_bound or self.current_value == self.upper_bound:
            self.direction *= -1


while True:
    render()
    for event in pygame.event.get():
        if event.type == QUIT:
            pygame.quit()
            quit()
        
        elif event.type == KEYDOWN and event.key == K_RETURN:
            box_color = colors['white']
            text_edit(text)
            print(f"\n Command:\n{text[0]}")
            execute(text[0][1:])
            text = [':']
    
    clock.tick(simrate)
