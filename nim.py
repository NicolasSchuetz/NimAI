import random

class Nim():
    def __init__(self, initial=[4, 4, 4, 4]):
        self.piles = initial.copy()
        self.player = 0  # Player 0 starts
        self.winner = None

    @classmethod
    def available_actions(cls, piles):
        actions = set()
        for i, pile in enumerate(piles):
            for j in range(1, pile + 1):
                actions.add((i, j))
        return actions

    @classmethod
    def other_player(cls, player):
        return 0 if player == 1 else 1

    def switch_player(self):
        self.player = Nim.other_player(self.player)

    def move(self, action):
        #print(action)
        pile, count = action
        self.piles[pile] -= count
        self.switch_player()
        if all(pile == 0 for pile in self.piles):
            self.winner = self.player



class NimAI():
    def __init__(self, alpha=0.5, epsilon=0.1):
        self.q = dict()  # Q-value table
        self.q[(0, 0, 0, 2), (3, 2)] = -1 # Test Q-Value 
        self.q[(0, 0, 0, 2), (3, 1)] = 10 # Test Q-Value 
        
        self.alpha = alpha  # Learning rate
        self.epsilon = epsilon  # Exploration rate

    def update(self, old_state, action, new_state, reward):
        old_q = self.get_q_value(old_state, action)
        best_future_q = self.best_future_reward(new_state)
        self.update_q_value(old_state, action, old_q, reward, best_future_q)

    def get_q_value(self, state, action): 
        #state=[1, 2, 3, 1] action=(1, 2)
        #print(state,action)
        if not (tuple(state),action) in self.q:
            return 0
        else:
            return self.q[(tuple(state),action)]
        
    def update_q_value(self, state, action, old_q, reward, future_q):
        future_q = old_q + self.alpha * (reward + self.epsilon * future_q - old_q)
        self.q[(tuple(state),action)]=future_q
        return None
    
    def best_future_reward(self, state): 
        """
    Determine the highest Q-value among all possible actions in a given state.
    
    Parameters:
        state (list): The state for which to compute the best future reward.
        
    Returns:
        float: The highest Q-value among available actions. 
               Returns 0 if no actions are available.
    """
        best_reward=0
        for i,r in self.q.items():
            if i[0]==state:
                if r>best_reward:
                    best_reward=r
        return best_reward

    def choose_action(self, state, epsilon=True): #TODO: choose_action
        """
    Choose an action for the given state using an epsilon-greedy strategy.
    
    Parameters:
        state (list): The current game state.
        epsilon (bool): If True, use epsilon-greedy exploration; otherwise, choose the best action.
    
    Returns:
        tuple: The chosen action from the available actions.
    """
        actions=Nim.available_actions(state)
        if not actions:
            return None
        best_action=()
        best_q=int()
        for i in actions:
            q=self.get_q_value(state,i)
            if q>best_q:
                best_q=q
                best_action=i

        if epsilon==True or best_action==():
            action=random.choice(list(actions))
        else:
            action=best_action
        print("Action:", action)
        return action
            
    
def train(n):
    player = NimAI()

    for i in range(n):
        game = Nim([4, 4, 4, 4])
        last_move = {0: {"state": None, "action": None}, 1: {"state": None, "action": None}}

        while True:
            state = game.piles.copy()
            print("Before")
            action = player.choose_action(state)
            print("After")
            last_move[game.player]["state"] = state
            last_move[game.player]["action"] = action

            game.move(action)
            new_state = game.piles.copy()

            if game.winner is not None:
                player.update(state, action, new_state, -1)
                player.update(last_move[game.player]["state"], last_move[game.player]["action"], new_state, 1)
                break
            elif last_move[game.player]["state"] is not None:
                player.update(last_move[game.player]["state"], last_move[game.player]["action"], new_state, 0)

    return player

if __name__=="__main__":
    AI=NimAI()
    q=AI.get_q_value((0, 0, 0, 2), (3, 1))
    print(q)
