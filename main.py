import pygame
from constants import *
from logger import log_state,log_event
from player import Player
from circleshape import CircleShape
from asteroids import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys
def main():
    pygame.init()
    clock=pygame.time.Clock()
    dt=0.0
    shots=pygame.sprite.Group()
    updatable=pygame.sprite.Group()
    drawable=pygame.sprite.Group()
    asteroids=pygame.sprite.Group()
    AsteroidField.containers=(updatable)
    Shot.containers=(shots,drawable,updatable)
    asteroidfield=AsteroidField()
    Player.containers=(updatable,drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player=Player(SCREEN_WIDTH / 2 ,SCREEN_HEIGHT / 2)
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print("Screen width:",SCREEN_WIDTH)
    print("Screen height:",SCREEN_HEIGHT)
    
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                return
        screen.fill("black")
        for thing in drawable:
            thing.draw(screen)
        updatable.update(dt)
        for thing in asteroids:
            distance = player.position.distance_to(thing.position) 
            for shot in shots:
                if shot.position.distance_to(thing.position)<=SHOT_RADIUS+thing.radius:
                    log_event("asteroid_shot")
                    shot.kill()
                    thing.split()      
            if distance<=(player.radius+thing.radius):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            
        pygame.display.flip()
        
        
        dt = clock.tick(60) / 1000




if __name__ == "__main__":
    main()
