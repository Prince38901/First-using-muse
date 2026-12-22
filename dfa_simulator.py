"""Simple DFA simulator.

Example DFA: strings over {0, 1} ending with 1.
States: q0 = last symbol was not 1 (start), q1 = last symbol was 1 (accept).
"""


class DFA:
    def __init__(self, states, alphabet, transitions, start, accept):
        self.states = states
        self.alphabet = alphabet
        self.transitions = transitions  # {(state, symbol): next_state}
        self.start = start
        self.accept = accept

    def accepts(self, string):
        state = self.start
        for symbol in string:
            if symbol not in self.alphabet:
                return False
            state = self.transitions.get((state, symbol))
            if state is None:
                return False
        return state in self.accept


ends_with_1 = DFA(
    states={"q0", "q1"},
    alphabet={"0", "1"},
    transitions={("q0", "0"): "q0", ("q0", "1"): "q1", ("q1", "0"): "q0", ("q1", "1"): "q1"},
    start="q0",
    accept={"q1"},
)

if __name__ == "__main__":
    for s in ["", "0", "1", "101", "100", "111"]:
        print(s or "(empty)", "->", "accept" if ends_with_1.accepts(s) else "reject")
