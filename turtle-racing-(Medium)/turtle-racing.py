import turtle
import time
import random

WIDTH, HEIGHT = 500, 500
COLORS = ['red', 'green', 'blue', 'orange', 'yellow', 'black', 'purple', 'pink', 'brown', 'cyan']

class ctrl:
  MAX_BOOST = 16
  GAIN_PER_CLICK = 3
  DECAY = 1
  def __init__(self):
    self.boost = 0
  def gain_per_click(self, event):
    # Tkinter sends `event` when you left-click (<Button-1>).
    self.boost = min(self.MAX_BOOST, self.boost + self.GAIN_PER_CLICK)
  def apply_decay(self):
    # Subtract DECAY each frame, never below 0.0.
    self.boost = max(0, self.boost - self.DECAY)


def get_number_of_racers():
  racers = 0
  while True:
    racers = input('Enter the number of racer turtles (2 - 10): ')
    if racers.isdigit():
      racers = int(racers)
    else:
      print('Input is not numeric... Try Again! ')
      continue
    if 2 <= racers <= 10:
      return racers
    else:
      print('Number not in range 2-10. Try Again! ')

def create_turtles(colors : list) -> list:
  turtles = []
  spacingx = WIDTH // (len(colors)+1)
  for i, color in enumerate(colors):
    racer = turtle.Turtle()
    racer.color(color)
    racer.shape('turtle')
    racer.left(90)
    racer.penup()
    racer.setpos(-WIDTH//2 + (i+1)*spacingx ,-HEIGHT//2 + 20)
    racer.pendown()
    turtles.append(racer)
  return turtles

def select_player_color(colors: list[str]):
  while True:
    player_color = input(f"Choose your turtle color from these colors {colors}: ").strip().lower()
    for i, color in enumerate(colors):
      if color.lower() == player_color:
        return (i, color)
    print('This color is not included, please choose another one!')

def race(colors: list, screen, player_index: int, controller: ctrl):
  turtles = create_turtles(colors)
  turtles[player_index].shapesize(1.3)
  canvas = screen.getcanvas()
  # Only left-click (<Button-1>) is bound. Right/middle clicks are ignored.
  canvas.bind("<Button-1>", controller.gain_per_click)
  base_speed = 6 if len(turtles) <= 4 else 4
  max_distance = 12 if len(turtles) <= 4 else 16
  while True:
    for i, racer in enumerate(turtles):
      if i == player_index:
        distance = base_speed + controller.boost
      else:
        distance = random.randrange(1, max_distance)
      racer.forward(distance)
      x, y = racer.pos()
      if y >= HEIGHT // 2 - 10:
        try:
          canvas.unbind("<Button-1>")
        except Exception:
          pass
        return colors[i]
    controller.apply_decay()
    # Decay once per full round (after all turtles move).

def init_turtle():
  screen = turtle.Screen()
  screen.setup(WIDTH, HEIGHT)
  screen.title('Turtle Racing!')
  return screen

if __name__ == "__main__":
  print('--------Racer Turtel Game--------', end='\n\n')
  racers = get_number_of_racers()
  colors = random.sample(COLORS, racers)
  player_index, player_color = select_player_color(colors)
  controller = ctrl()

  screen = None
  winner = None
  try:
    screen = init_turtle()
    winner = race(colors, screen, player_index, controller)
    time.sleep(2)
    screen.bye()
  except (turtle.Terminator, Exception):
    pass
  finally:
    if screen is not None:
      try:
        screen.bye()
      except Exception:
        pass

  print("The winner is the turtle with color:", winner)
  print("Your turtle was:", player_color)
  time.sleep(2)
