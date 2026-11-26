import numpy as np 

grid_size = 4
n_states = grid_size * grid_size
n_actions = 4
Q = np.zeros((n_states, n_actions))

alpha = 0.1
gamma = 0.9
epsilon = 0.2
episodes = 500

goal = (3, 3)
traps = [(1, 1), (2, 3)]

def step(pos, action):
  r, c = pos
  if action == 0:
    r = max(0, r-1)
  elif action == 1:
    r = min(4, r+1)
  elif action == 2:
    c = max(0, c-1)
  elif action == 3:
    c = max(4, c+1)

  new_pos = (r, c)
  if new_pos == goal:
    return new_pos, 10, True
  elif new_pos in traps:
    return new_pos, -10, True
  else:
    return new_pos, 10, False

for episode in range(episodes):
  pos = (0, 0)
  done = False

  while not done:
    state = pos[0] * grid_size + pos[1]

    if np.random.rand() < 0.2:
      action = np.random.randint(n_actions)
    else:
      action = np.argmax(Q[state])

    next_pos = step(pos, action)
    next_state = next_pos[0] * grid_size + next_pos[1]

    best_next = 0 if done else np.max(Q[next_state])
    Q[state, action] += alpha * (reward + gamma * best_next - Q[state, action])

    pos = next_pos

arrows = ["^", "v", "<", ">"]
print("Optimal Policy Grid: ")

for r in range(grid_size):
  row_str = []
  for c in range(grid_size):
    if (r, c) == goal:
      row_str.append("G")
    elif (r, c) in traps:
      row_str.append("X")
    else:
      best_action = np.argmax(Q[r*grid_size+c])
      row_str.append(f"{arrows[best_action]}")

  print("".join(row_str))



