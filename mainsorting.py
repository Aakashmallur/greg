import random
import pygame
from pygame.locals import *
import time
def background(img):
    background=pygame.image.load(img)
    bg=pygame.transform.scale(background,(screen_WIDTH,screen_HEIGHT))
    screen.blit(bg,(0,0))
pygame.init()
pygame.display.set_caption("Sorting Visualizer")
screen_WIDTH=900
screen_HEIGHT=700
screen=pygame.display.set_mode((screen_WIDTH,screen_HEIGHT))
class Bin(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.imge=pygame.image.load("bin.png").convert_alpha()
        self.image=pygame.transform.scale(self.imge,(40,60))
        self.rect=self.image.get_rect()
class Recyclable(pygame.sprite.Sprite):
    def __init__(self,img):
        super().__init__()
        self.imge=pygame.image.load(img).convert_alpha()
        self.image=pygame.transform.scale(self.imge,(30,30))
        self.rect=self.image.get_rect()
class nonrecyclables(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.imge=pygame.image.load("bag.png").convert_alpha()
        self.image=pygame.transform.scale(self.imge,(30,30))
        self.rect=self.image.get_rect()