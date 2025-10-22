class PDDL_file_parser:

    def __init__(self, filename):
        self.filename = filename
        self.words = []

    def read_pddl_file(self):
        """reads the contents of the file
        returns a list of the words within it, 
        to be parsed individually"""
        problem_file = open(self.filename)
        problem_file_contents = problem_file.read()
        self.words = problem_file_contents.replace('(', '').replace(')', '').replace(':', '').strip().split()
        #print(self.words)
        problem_file.close()

    def add_objects_to_state(self):
        state = {}#start with an empty state
        for i in range(0, len(self.words)-1):

            if self.words[i] == "objects":
                #"objects" found, start from the next index
                j = i + 1
                while j < len(self.words) and self.words[i] != "INIT":
                    #while INIT is not found
                    state[self.words[j]] = "table"
                    j += 1
                    #add the object to the dictioary
                    if self.words[j] == "INIT":
                        break
        #print(state)
        return state

    def create_state(self, state, state_type):
        """a function for setting up either the initial state
        or the goal state"""
        new_state = state.copy()
        #print(state_type)
        if state_type != "goal" and state_type !="INIT":
            print("Only works with 'goal' or 'INIT' ")
            return None
        else:
            i = 0
            other_state_type = ""
            #if the state is the goal state, the other one is INIT
            if state_type == "goal":
                other_state_type = "INIT"
            else:
                other_state_type = "goal"

            while i < len(self.words) - 1:
                #print(self.words[i])
                if self.words[i] == state_type:
                    i += 1
                    #if you find the state given go to the next word
                    while i < len(self.words) and self.words[i] != other_state_type:
                        #while you are in the state given and not the other state
                        if self.words[i] == "ONTABLE":
                            #ONTABLE found
                            if i + 1 < len(self.words):
                                new_state[self.words[i + 1]] = "table"
                                i += 2
                                #take the next index's word and add it to the state
                                #it is on the table
                                #move over two indexes since we went over two words, ONTABLE [object]
                            else:
                                break
                        elif self.words[i] == "ON":
                            #ON found
                            if i + 2 < len(self.words):
                                new_state[self.words[i + 1]] = self.words[i + 2]
                                i += 3 
                                #skip over ON [blockA] [blockB]
                            else:
                                break
                        else:
                            i += 1
                else:
                    i += 1
        #print(new_state)
        return new_state

    def translate_to_integers(self, state):
        mapping = {
    "table": 0,
    "A": 1, "B": 2, "C": 3, "D": 4, "E": 5, "F": 6, "G": 7, "H": 8, "I": 9, "J": 10,
    "K": 11, "L": 12, "M": 13, "N": 14, "O": 15, "P": 16, "Q": 17, "R": 18, "S": 19, "T": 20,
    "U": 21, "V": 22, "W": 23, "X": 24, "Y": 25, "Z": 26, "1": 26, "2" : 52 }
        new_state = {}
        for block in state:
            
            new_key = 0

            for c in block:
                new_key += mapping[c]
            new_state[new_key] = 0

            new_value = 0
            if state[block] != "table":
                for c in state[block]:
                    new_value += mapping[state[block]]
            new_state[new_key] = new_value
        return new_state