# Gumdrop Glacier Run
this is my final project game !! 
Get excited because the best, fun-est, and coolest game is online (created by me) ! 

![This is my super awesome game](PYGAME.png)

## How to Play 
This game is a multi-level game so you have to make it through both levels to win. 
You start off in a world where the Bad Gumdrop chases you around. You must avoid the Bad Drop and the Lollipops to win. 
You may jump on the donuts because they act as walls. However; they do just that. They don't let you pass so DO-NUT get stuck.
You have to collect 3 coins in order to get to the next level. Every time you collect a coin the game gets harder because it gets faster. 

Once you pass the level by collecting 3 coins, you will get a chance to shoot the Bad Drop that has been chasing you the entire time. Don't worry he doesn't fight back much. 
If you beat him, then you win the game. 

### Things I want points for: 
- Keyboard King : 2
- Tiler : 2
- Sound Blaster : 2
- Level Up : 4 (Goes into different level if you eat 5 coins) 
- Healthy Eater : 4 (Gets faster per coin)
- Track - R - Us : 2
- Physical : 4 
- Shooter : 2 
- Terminator : 4
- Helping Hand : 3 - Vicente , Noah , Nathan Wattke 
- Shifting Screens : 2
- Fancy Fonts : 1
- The Walls are Hard : 4 

## What I would do if i could redo the game: 
This was fun but I struggled a little. If i could do this again, I would probably make the floor have different level changes. I think I would also have different and harder levels as the game goes on too. I think I would make the final boss round harder. I think I would also make the Bad Drop have more of a tracker. I could only figure out how to make him go up with the Good Drop. 

## My favorite part of making the game 

```
{
Honestly, I loved working on the gravity aspect because it came together the easiest. (Kinda) Specifically on the Good Gum Drop Guy. Also my favorite part is the coins making the game go faster as you go. 
}
  ```

## My least favorite part of making the game 
it just took forever to figure out 
but basically makes a copy of the list and then I just choose to do little circles so keep it simple. 
and then once it hits the bad drop, it takes away health. 
```
     {  for shot in gumdrop_shots[:]:
            shot.x += shot_speed
            # pink_circle 
            pygame.draw.circle(screen, (255, 105, 180), shot.center, 10)
            if shot.colliderect(baddrop.rect):
                baddrop_health -= 1
                gumdrop_shots.remove(shot)
            elif shot.left > WIDTH:
                gumdrop_shots.remove(shot)
}
```

# Enjoy the game I hope you have fun playing! 
