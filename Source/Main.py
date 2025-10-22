import sys
import Parser
from Tree_Node import Node
from Intelligent_Agent import Robot

if __name__ == "__main__":

    #python Main.py depth probBLOCKS-4-0.pddl output.txt

    if len(sys.argv) != 4:
        print("Please use in the following format:")
        print("python Main.py [search method] [input file] [output file]")
        print("Search methods available: depth, breadth, best, astar")
        print("Only works with probperly formated blocks-world .ppdl files")
    else:
        init_state = {}
        goal_state = {}

        file_parser = Parser.PDDL_file_parser(sys.argv[2])#creating the parser

        file_parser.read_pddl_file()#reading the file

        #adding objects to both states
        #and setting them up
        init_state = file_parser.add_objects_to_state()
        init_state = file_parser.create_state(init_state, "INIT")

        goal_state = file_parser.add_objects_to_state()
        goal_state = file_parser.create_state(goal_state, "goal")

        root_node = Node(None, init_state) #root has no parent and the initial state
        search_agent = Robot(goal_state, root_node)

        search_agent.start_search(sys.argv[1])

        print("Goal reached : ", search_agent.final_node.state)
        print("Time used : ", search_agent.time_elapsed)
        search_agent.get_moves_to_result()
        print("Moved made :", len(search_agent.moves_list))
        print(f"Check {sys.argv[3]}")
        search_agent.write_moves_to_outputfile(sys.argv[3])


