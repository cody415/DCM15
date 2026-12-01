students = set(range(1, 11))

chess = {1, 2, 3, 4, 5}
robotics = {4, 5, 6, 7}
drama = {8, 9, 10}

both = chess.intersection(robotics)
either = chess.union(robotics)

print("Students in both Chess and Robotics:", both)
print("Students in Chess or Robotics:", either)

prob_chess_or_robotics = len(either) / len(students)
print("Probability of Chess or Robotics:", prob_chess_or_robotics)

chess_or_drama = chess.union(drama)
prob_chess_or_drama = len(chess_or_drama) / len(students)
print("Probability of Chess or Drama:", prob_chess_or_drama)

prob_with_replacement = (1 / 10) * (1 / 10)
prob_without_replacement = (1 / 10) * (1 / 9)

print("Probability with replacement:", prob_with_replacement)
print("Probability without replacement:", prob_without_replacement)
