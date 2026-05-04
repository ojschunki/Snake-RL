from snake import Snake
from agent import Agent

GAMES = 500

def train():
    agent = Agent()
    game = Snake(400, 400, game_speed=20)

    # metrics
    scores = []
    rewards = []
    avg_scores = []
    avg_rewards = []

    total_score = 0
    total_reward = 0
    episode_reward = 0
    record = 0

    while True:
        state_old = game.get_state()

        action_idx = agent.get_action(state_old)

        action = [0, 0, 0]
        action[action_idx] = 1

        reward, done, score = game.play_step(action)
        state_new = game.get_state()

        agent.train_step(state_old, action_idx, reward, state_new, done)

        episode_reward += reward

        if done:
            game.reset()
            agent.n_games += 1

            # store metrics
            scores.append(score)
            rewards.append(episode_reward)

            total_score += score
            total_reward += episode_reward

            mean_score = total_score / agent.n_games
            mean_reward = total_reward / agent.n_games

            avg_scores.append(mean_score)
            avg_rewards.append(mean_reward)

            if score > record:
                record = score

            print(
                "Game:", agent.n_games,
                "Score:", score,
                "Record:", record,
                "Avg Score:", round(mean_score, 2),
                "Episode Reward:", round(episode_reward, 2),
                "Avg Reward:", round(mean_reward, 2)
            )

            episode_reward = 0

            if agent.n_games > GAMES:
                break


if __name__ == "__main__":
    train()