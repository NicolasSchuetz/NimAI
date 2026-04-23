from nim import NimAI

def test_get_q_value(ai):
    print("\n--- Testing get_q_value ---")
    state = (0, 0, 0, 2)
    action = (3, 2)
    value = ai.get_q_value(state, action)
    print(f"Q-value for state {state}, action {action}: {value}")


def test_update_q_value(ai):
    print("\n--- Testing update_q_value ---")
    state=(2, 1, 1, 0)
    action=(0, 1)
    old_g=0.2
    reward=1
    future_q=0.8
    ai.update_q_value(state,action,old_g,reward,future_q)
    print(ai.get_q_value(state,action))


def test_best_future_reward(ai):
    print("\n--- Testing best_future_reward ---")
    state=(0, 0, 0, 2)
    print(ai.best_future_reward(state))


def test_choose_action(ai):
    print("\n--- Testing choose_action ---")
    state=(2, 1, 1, 0)
    print("Random:")
    print(ai.choose_action(state))
    print("Best:")
    print(ai.choose_action(state,epsilon=False))


if __name__ == "__main__":
    ai = NimAI()

    test_get_q_value(ai)
    test_update_q_value(ai)
    test_best_future_reward(ai)
    test_choose_action(ai)
    print("---Q:---")
    print(ai.q)

    print("\nAll tests completed.")
