from Tree_Node import Node
from queue import Queue, PriorityQueue

import time

class Robot:

    def __init__(self, goal_state, root):
        self.goal_state = goal_state # all states are a dictionary of the form {block : surface it is on, ... }
        self.root_node : Node = root # the starting node of the problem
        self.final_node : Node = None # the node where the solution it was found

        #to be used for logging the results
        self.moves_made = 0 
        self.time_elapsed = 0
        self.moves_list = [] #a list to save strings representing the series of moves made

    def start_search(self, search_method):
        """
        an "intermedidary" method that takes 
        a string as an argument and calls the
        requested search method
        """
        if search_method not in ["depth", "breadth", "best", "astar"]:
            print("Invalid search method.")
        else:
            start = time.time()
            if search_method == "depth":
                print("DFS")
                self.final_node = self.depth_first_search()
            if search_method == "breadth":
                print("BFS")
                self.final_node = self.breadth_first_search()
            if search_method == "best":
                print("BEST FIRST")
                self.final_node = self.best_first_search()
            if search_method == "astar":
                print("A*")
                self.final_node = self.astar()
            end = time.time()
            self.time_elapsed = end - start

    def get_moves_to_result(self):
        """
        to be called after a result has been found

        calls the get_move() function for each
        node until the root node and places
        the results in moves_list
        """
        path_nodes = self.final_node.get_path()

        for node in path_nodes:
            if node.parent != None:
                self.moves_list.append(node.get_move())

    def write_moves_to_outputfile(self, filename):
        """
        writes the moves performed to an
        output file
        """
        output_file = open(filename, "w")
        for move in self.moves_list:
            output_file.write(move)
        output_file.close()

    def depth_first_search(self):
        visited = set() #a set used to store the visited nodes. Prefered over a list because of speed of access
        node_stack = [] #a list to store the nodes that will be explored. Will be treated as a stack
        node_stack.append(self.root_node) #putting the root node into the stack

        while node_stack:
            #curr_node : Node = node_stack.pop()
            #print(curr_node.state)
            curr_node : Node = node_stack[0] #we take the first node of the stack, esentially reversing it, otherwise it gets stuck

            if len(node_stack) >= 1:
                node_stack = node_stack[1:] #practically popping the current node by copying the list after it on to itself

            if not curr_node in visited:

                if curr_node.state_is_equal(self.goal_state):
                    return curr_node #checking the if we have found the solution
                visited.add(curr_node)

                for child in reversed(curr_node.get_children()):
                    #getting the children of the current
                    if not child in visited:
                        #and adding them to the stack
                        node_stack.append(child)
        return None

    def breadth_first_search(self):
        node_queue = Queue() #queue for the nodes
        node_queue.put(self.root_node)#root goes in the que

        while (node_queue):
            curr_node : Node = node_queue.get()#getting the current node thus removing it from the queue
            
            if curr_node.state_is_equal(self.goal_state):
                return curr_node
            
            for child in curr_node.get_children():
                node_queue.put(child)#putting the children of the current node into the queue
        print("FAIL")
        return None
    
    def best_first_search(self):
        node_queue = PriorityQueue() #priority queue, since the nodes have a score to keep in mind
        visited = set() #same with DFS
        g_s = self.goal_state.copy() #the goal state, we need to know it for the heuristic

        curr_node : Node = self.root_node
        node_queue.put((curr_node.score, curr_node))
        visited.add(curr_node)

        while node_queue:
            curr_node = node_queue.get()[1]#nodes are kept in tuples (priority, node), so we get [1]

            if curr_node.state_is_equal(g_s):
                return curr_node

            for child in curr_node.get_children():
                if not child in visited:#getting the children that we have not visited
                    child_score = child.h_best(g_s)#applying h(n)
                    node_queue.put((child_score, child))
            visited.add(curr_node)

        return curr_node
    
    def astar(self):
        node_queue = PriorityQueue()
        visited = set()
        g_s = self.goal_state.copy()

        curr_node : Node = self.root_node
        node_queue.put((curr_node.score, curr_node))
        visited.add(curr_node)

        while node_queue:
            curr_node = node_queue.get()[1]

            if curr_node.state_is_equal(g_s):
                return curr_node

            for child in curr_node.get_children():
                if not child in visited:
                    child_score = child.g() + child.h_astar(g_s)#only difference from best-first is that we also apply g(n)
                    node_queue.put((child_score, child))
            visited.add(curr_node)

        return curr_node
    



        