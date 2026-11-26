import numpy as np

# 1. Environment Setup (4x4 Grid = 16 states, 4 actions)
grid_size = 4
n_states = grid_size * grid_size
n_actions = 4  # 0: Up, 1: Down, 2: Left, 3: Right
Q = np.zeros((n_states, n_actions))

goal = (3, 3)
traps = [(1, 1), (2, 3)]

# Hyperparameters
alpha = 0.1
gamma = 0.9
epsilon = 0.2
episodes = 500


def step(pos, action):
  r, c = pos
  if action == 0:
    r = max(0, r - 1)  # Up
  elif action == 1:
    r = min(grid_size - 1, r + 1)  # Down
  elif action == 2:
    c = max(0, c - 1)  # Left
  elif action == 3:
    c = min(grid_size - 1, c + 1)  # Right

  next_pos = (r, c)
  if next_pos == goal:
    return next_pos, 10, True  # Reward +10, episode done
  elif next_pos in traps:
    return next_pos, -10, True  # Trap -10, episode done
  else:
    return next_pos, -1, False  # Step cost -1, continue


# 2. Training Loop
for _ in range(episodes):
  pos = (0, 0)
  done = False

  while not done:
    state = pos[0] * grid_size + pos[1]  # 2D (r, c) -> 1D index (0..15)

    # Epsilon-Greedy
    if np.random.rand() < epsilon:
      action = np.random.randint(n_actions)
    else:
      action = np.argmax(Q[state])

    next_pos, reward, done = step(pos, action)
    next_state = next_pos[0] * grid_size + next_pos[1]

    # Bellman Update Formula (Exact same formula!)
    best_next = 0 if done else np.max(Q[next_state])
    Q[state, action] += alpha * (reward + gamma * best_next - Q[state, action])

    pos = next_pos

# 3. Display Learned Policy Grid (Visual Output for Examiner)
arrows = ["↑", "↓", "←", "→"]
print("Learned Optimal Policy Grid:")
for r in range(grid_size):
  row_str = []
  for c in range(grid_size):
    if (r, c) == goal:
      row_str.append(" G ")
    elif (r, c) in traps:
      row_str.append(" X ")
    else:
      best_action = np.argmax(Q[r * grid_size + c])
      row_str.append(f" {arrows[best_action]} ")

  print(" ".join(row_str))