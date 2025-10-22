class Node:

    def __init__(self, parent, state):
        self.parent : Node = parent #knows its parents
        self.state = state #the state within it
        self.score = 0#and its score for best-first and A*

    def __lt__(self, other_node):
        return self.score < other_node.score
    
    def block_is_clear(self, block):
        """
        checks if a block in the current node's
        state is clear to move
        used to generate available children / moves
        """
        is_clear = True
        for v in self.state.values():
            if(v == block):
                #print(f"{v} {block}")
                is_clear = False 
        return is_clear
    
    def state_is_equal(self, other_state):
        return self.state == other_state

    def get_children(self):
        """
        generate the children of a node
        """  
        children = []#empty list for the node's children
        free_blocks = []#empty list to put the names of the free blocks
        for block in self.state:
            if self.block_is_clear(block):
                free_blocks.append(block) #populating the list of free blocks

        for block in free_blocks:
            child_state = self.state.copy()
            child_state[block] = "table"#each free block can go to the table
            if not self.state_is_equal(child_state):
                """if the current node's state is equal
                    to a child's it is not added"""
                children.append(Node(self, child_state))
            
            for other_block in free_blocks:
                child_state = self.state.copy()
                if other_block != block:
                    child_state[block] = other_block#the free block of each iteration can go on any other free block, other than itself
                    if not self.state_is_equal(child_state):#again, eliminating copy states
                        children.append(Node(self, child_state))
        return children
    
    def g(self):
        """
        the cost from root
        is calculated by tracing back to the root
        and counting the "steps"
        """
        steps = 0
        current_node = self
        while current_node is not None:  # Traverse up until the root
            steps += 1
            current_node = current_node.parent
        return steps - 1

    def h_astar(self, goal_state):
        """
        heuristisc for astar, selected after testing
        """
        heuristic = 0

        curr_state = self.state.copy()

        for block in curr_state:
            #count the blocks that are out of place
            if curr_state[block] != goal_state[block]:
                heuristic += 1
        return heuristic
    
    def h_best(self, goal_state):
        """
        heuristisc for best-first, selected after testing
        """
        out_of_place = 0

        for block in self.state:
            """for each block
            check if the block below it is out of place
            then it is also out of place"""
            if self.state[block] != "table":
                block_below = self.state[block]
                if self.state[block_below] != goal_state[block_below]:
                    out_of_place += 1
        return out_of_place

    def get_blocks_above(self, block):
        blocks_above = 0

        if self.block_is_clear(block):
            return blocks_above
        else:
            curr_block = block
            while True:
                for v in self.state.values():
                    if v == curr_block:
                        temp_list = list(self.state.values())
                        curr_block = temp_list.index(v)
                        blocks_above += 1
                if self.block_is_clear(curr_block):
                    break
        return blocks_above
            
    def get_move(self):
        """returns the move that was made from its parent
        node to itself"""
        move = ""
        for block in self.state:
            if self.state[block] != self.parent.state[block]:
                move = f"Move ({block}, {self.parent.state[block]}, {self.state[block]})\n"
        return move
    
    def get_path(self):
        """gets the path from a node to the root"""
        nodes = set()
        
        curr_node = self
        while curr_node.parent != None:
            #print(curr_node.self.state)
            nodes.add(curr_node)
            curr_node = curr_node.parent
        
        return nodes
    
    def translate_to_strings(self):
        reverse_mapping = {
        0: "table",
        1: "A", 2: "B", 3: "C", 4: "D", 5: "E", 6: "F", 7: "G", 8: "H", 9: "I", 10: "J",
        11: "K", 12: "L", 13: "M", 14: "N", 15: "O", 16: "P", 17: "Q", 18: "R", 19: "S", 20: "T",
        21: "U", 22: "V", 23: "W", 24: "X", 25: "Y", 26: "Z"
    }
        new_state = {}
        for block in self.state:
            
            new_key = ""

            key_tup = divmod(block, 26)
            if block > 26:
                new_key = reverse_mapping[key_tup[0]] + reverse_mapping[key_tup[1]]
            else:
                new_key = reverse_mapping[block]
            
            new_value = ""
            
            if self.state[block] == 0:
                new_value = "table"
            elif block > 26:
                val_tup = divmod(block, 26)
                new_value = reverse_mapping[self.state[val_tup[0]]] + reverse_mapping[self.state[val_tup[1]]]
            else :
                new_value = reverse_mapping[self.state[block]]
            new_state[new_key] = new_value
        self.state = new_state
