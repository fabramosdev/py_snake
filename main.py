import curses
import random
import time

def game_loop(window):
    # Initial Setup
    curses.curs_set(0) # Remove cursor
    snake = [[10, 15]] # [Eixo Y, Eixo X]
    fruit = get_new_fruit(window=window)
    current_dir = curses.KEY_DOWN
    snake_eat_fruit = False
    score = 0
    speed = 500

    window.border(0)

    while True:
        draw_screen(window=window)
        draw_snake(snake=snake, window=window)
        draw_actor(actor=fruit, window=window, char=curses.ACS_DIAMOND)

        if score <= 5:
            speed = 500
        elif score > 5 and score <= 9:
            speed = 300
        elif score > 10 and score <= 15:
            speed = 100 
        elif score > 16 and score <= 20:
            speed = 50 
        elif score > 21 and score <= 25:
            speed = 30     
        elif score > 26 and score <= 30:
            speed = 10  
        elif score > 31:
            speed = 5 

        direction = get_new_direction(window=window, timeout=speed)

        if direction is None:
            direction = current_dir
        if direction_is_opposite(direction=direction, current_dir=current_dir):
            direction = current_dir
        move_snake(snake=snake, direction=direction, snake_eat_fruit=snake_eat_fruit)        
        if snake_hit_border(snake=snake, window=window):
            break  
        if snake_hit_itself(snake=snake):
            break
        if snake_hit_fruit(snake=snake, fruit=fruit):
            snake_eat_fruit = True
            fruit = get_new_fruit(window=window)
            score += 1
        else:
            snake_eat_fruit = False
  
        current_dir = direction    
    
    finish_game(score=score, window=window)

def finish_game(score, window):
    height, width = window.getmaxyx()
    s = f'Você perdeu! Coletou {score} frutas...'
    y = int(height / 2)
    x = int((width - len(s)) / 2)
    window.addstr(y, x, s)
    window.refresh()
    time.sleep(2)

def direction_is_opposite(direction, current_dir):
     match direction:
            case curses.KEY_UP:
                return current_dir == curses.KEY_DOWN
            case curses.KEY_DOWN:
                return current_dir == curses.KEY_UP
            case curses.KEY_LEFT:
                return current_dir == curses.KEY_RIGHT
            case curses.KEY_RIGHT:
                return current_dir == curses.KEY_LEFT

def snake_hit_itself(snake):
     head = snake[0]
     body = snake[1:]
     return head in body

def get_new_fruit(window):
     height, width = window.getmaxyx()
     return [random.randint(1, height-2), random.randint(1, width-2)]

def snake_hit_fruit(snake, fruit):
    return fruit in snake

def draw_screen(window):
        window.clear()
        window.border(0)

def draw_snake(snake, window):
     head = snake[0]
     head_snake = "@"
     body_snake = "s"
     draw_actor(actor=head, window=window, char=head_snake)
     body = snake[1:]
     for body_part in body:
          draw_actor(actor=body_part, window=window, char=body_snake)

def draw_actor(actor, window, char):
    window.addch(actor[0], actor[1], char)

def get_new_direction(window, timeout):
        window.timeout(timeout)
        direction = window.getch()
        if direction in [curses.KEY_UP, curses.KEY_DOWN, curses.KEY_LEFT, curses.KEY_RIGHT]:
             return direction
        return None

def move_snake(snake, direction, snake_eat_fruit):
     head = snake[0].copy()
     move_actor(actor=head, direction=direction)
     snake.insert(0, head)
     if not snake_eat_fruit:
        snake.pop()

def move_actor(actor, direction):
        match direction:
            case curses.KEY_UP:
                # Mover para cima
                actor[0] -= 1
            case curses.KEY_DOWN:
                # Mover para baixo
                actor[0] += 1
            case curses.KEY_LEFT:
                # Mover para esquerda
                actor[1] -= 1
            case curses.KEY_RIGHT:
                # Mover para direita
                actor[1] += 1

def snake_hit_border(snake, window):
     head = snake[0]
     return actor_hit_border(actor=head, window=window)

def actor_hit_border(actor, window):
    height, width = window.getmaxyx()
    if (actor[0] <= 0) or (actor[0] >= height -1):
            return True
    if (actor[1] <= 0) or (actor[1] >= width -1):
            return True
    return False

if __name__ == '__main__':
    curses.wrapper(game_loop)
