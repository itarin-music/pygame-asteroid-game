import pygame
from logger import log_state

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720


def main():
	print("Starting Asteroids with pygame vesrion: VERSION Screen width: 1280 Screen height: 720")
	
	pygame.init()
	screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
	
	while True:
		log_state()
		for event in pygame.event.get():
			for event in pygame.event.get():
    				if event.type == pygame.QUIT:
       					 return

		screen.fill("black")
		pygame.display.flip()

if __name__ == "__main__":
	main()
