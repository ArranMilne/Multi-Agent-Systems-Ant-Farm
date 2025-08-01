#!/usr/bin/env python3
import asyncio
import random


#this is set to true when the ant agents have collected all the food in the environment
won = False

#one ant moves then turn over. This adds structure, one print message for one move.
#also controls when pheremones decay
turn = 1


#each of the pheremone strengths the spaces can have
pheremone_levels = [' 3 ', ' 2 ', ' 1 ']







#class to manage the MAS ant farm environment
class Environment():
    def __init__(self):


        #creating a 7x7 grid for the ant farm environment.
        #each space has an icon on it to show whats there
        #easier to get ants to move, its just space number addition or subtraction
        self.board = [' - '] * 49
        

        #attribute to set the nest pos to 24. This is used by 'print_board()'
        #to make 'N' icon always dispalyed in environment
        self.nest_pos = 24

        #setting specific spaces in the environment to contain the 'F' icon
        #this means they contain food. Food is in chunks of 4 to represent a large piece of food which
        #ants take parts of. Also it means pheremone trails lead to where the rest of the large piece of food is
        self.board[0] = ' F '
        self.board[1] = ' F '
        self.board[7] = ' F '
        self.board[8] = ' F '
        self.board[48] = ' F '
        self.board[47] = ' F '
        self.board[41] = ' F '
        self.board[40] = ' F '





    
    #to print the environment each turn
    def print_board(self):

        #using the 'nest_pos' in environment
        self.board[self.nest_pos] = ' N '

        print(self.board[0]  + '|' + self.board[1]  + '|' + self.board[2]  + '|' + self.board[3]  + '|' + self.board[4]  + '|' + self.board[5]  + '|' + self.board[6])
        print(self.board[7]  + '|' + self.board[8]  + '|' + self.board[9]  + '|' + self.board[10] + '|' + self.board[11] + '|' + self.board[12] + '|' + self.board[13])
        print(self.board[14] + '|' + self.board[15] + '|' + self.board[16] + '|' + self.board[17] + '|' + self.board[18] + '|' + self.board[19] + '|' + self.board[20])
        print(self.board[21] + '|' + self.board[22] + '|' + self.board[23] + '|' + self.board[24] + '|' + self.board[25] + '|' + self.board[26] + '|' + self.board[27])
        print(self.board[28] + '|' + self.board[29] + '|' + self.board[30] + '|' + self.board[31] + '|' + self.board[32] + '|' + self.board[33] + '|' + self.board[34])
        print(self.board[35] + '|' + self.board[36] + '|' + self.board[37] + '|' + self.board[38] + '|' + self.board[39] + '|' + self.board[40] + '|' + self.board[41])
        print(self.board[42] + '|' + self.board[43] + '|' + self.board[44] + '|' + self.board[45] + '|' + self.board[46] + '|' + self.board[47] + '|' + self.board[48])






    #to get the list of moves an ant can make on the current turn
    #the ants list of previous moves is passed in to exclude the last move to stop the ant moving to where it just was. ants were getting stuck between pheremones
    def get_possible_moves(self, pos, path):

        possible_moves = []
  

        #making sure the ant cant move out of the environment boundaries.
        #if the ant is not currently on a space against the left side of the environment
        #then ant is allowed to move left this turn
        if pos not in [0, 7, 14, 21, 28, 35, 42]:  
            possible_moves.append(pos - 1)

        #doing the same check for the other possible directions
        if pos not in [6, 13, 20, 27, 34, 41, 48]:
            possible_moves.append(pos + 1)
        if pos not in [0, 1, 2, 3, 4, 5, 6]:  
            possible_moves.append(pos - 7)
        if pos not in [42, 43, 44, 45, 46, 47, 48]:  
            possible_moves.append(pos + 7)




        #checking if the ants path has any moves in it
        if len(path) > 1:
            #getting the last move the ant made by looking at '-2' in its path 
            last_move = path[-2]

        else:
            last_move = None

       
        #removing the last move the ant made from the list so it cant move backwards. ants were getting stuck between pheremones.
        #removing any moves if the space has a letter icon on it. ants cant move onto other ants
        possible_moves = [move for move in possible_moves if move != last_move and self.board[move] not in [' A ', ' B ', ' C ']]
        
        
        return possible_moves






    #to get whats on one space in the environment
    #ant has to call this method in environment to be allowed to see whats on a space next to it,
    #adds seperation
    def get_space_icon(self, pos):

        return self.board[pos]






    #to update one spaces icon in the environment
    #ant has to call this method to be allowed to update its pos on the environment,
    #adds seperation
    def set_space_icon(self, pos, icon):

        self.board[pos] = icon






    #to update the new move in the environment visually
    #also gives the ant the icon of the new space to use when it leaves
    def make_move_in_environment(self, ant, new_pos):
         

        #checking if the new move is onto a letter icon
        if self.board[new_pos] not in [' A ', ' B ', ' C ', ' N ', ' F ']:

            #the new moves icon is given to the ant to store in the attribute 'space icon'.
            #when the ant moves off this space, it puts what was there before back
            ant.space_icon = self.board[new_pos]

        #putting the ants icon on the new space to show the ant has moved
        self.board[new_pos] = ant.icon





    #method the ant uses to place a phermeone on a space.
    #if a pheremone is already on that space, one is added to the number to show the pheremone is now stronger
    #since more ants have gone over it
    def place_pheremone(self, pos):
        if self.board[pos] == ' - ':
            self.board[pos] = ' 1 '
        elif self.board[pos] == ' 1 ':
            self.board[pos] = ' 2 '
        elif self.board[pos] == ' 2 ':
            self.board[pos] = ' 3 '






    #to reduce the pheremone strength oin the environment, called after a set number of turns in 'take_turn'
    def decay_pheremone(self):

        #goes through every space in the environment
        for pos in range(len(self.board)):
            if self.board[pos] == ' 3 ':
                self.board[pos] = ' 2 '
            elif self.board[pos] == ' 2 ':
                self.board[pos] = ' 1 '
            elif self.board[pos] == ' 1 ':
                self.board[pos] = ' - '











#class to manage the MAS ant agents
class Agent():
    def __init__(self, name, id, icon):
        
        self.name = name
        self.id = id
        self.icon = icon

        #the ants have knowledge of where the nest is
        self.nest_pos = 24

        #setting the ants to start from the nest
        self.pos = self.nest_pos
       
        #attribute to keep track of if the ant has food or not
        #each turn the ant looks at this to decide what move to make 
        self.has_food = False

        #attribute to keep track of what icon is on the space the ant moves to.
        #ants know what they land on
        self.space_icon = ' - '

        #list to store the moves the ants made 
        self.path = []

       




    #to decide the ants action every turn by using the ants 'has_food' attribute
    def act(self, environment):

        if self.has_food == True:
            self.back_to_nest(environment)

        elif self.has_food == False:
            self.search_for_food(environment)






   #to represent the ant agents lifecycle
   #using 'async' so multiple ant agents can act
    async def run(self, environment):
        while True:
            
            self.act(environment)
            take_turn(environment)  

            try:
                #how quick the MAS runs in the terminal
                await asyncio.sleep(2)
            except asyncio.CancelledError:
                print("Stopping agents & cleaning up ...")
                raise






    #for the ant to move when it has food and is bringing it back to the nest
    def back_to_nest(self, environment):


        #to remove the ants icon from its current space and put back what icon was there before
        environment.set_space_icon(self.pos, self.space_icon)
    
        #ant will then leave a pheremone on the space. if theres already a pheremone on the space
        #its strength is increased
        environment.place_pheremone(self.pos)


        #getting the list of possible moves that the ant can make this turn.
        #pass in the ants current pos so the list of possible moves is created from this position.
        #previous move path is passed to stop ant moving to where it just was
        possible_moves = environment.get_possible_moves(self.pos, self.path)


        #now going through each move option
        #first checking if the ant is next to the nest
        if environment.nest_pos in possible_moves:

          
            #using the environment method to make the move in the environment visually
            environment.make_move_in_environment(self, self.nest_pos)

            #setting the ants internal pos to the new pos. next time this ant moves it gets the list of possible moves
            #from this new pos its on
            self.pos = self.nest_pos
            self.has_food = False
            self.path = []


            #each type of move has a unique message to make it clear to the user what happens each turn
            print()
            print(self.name + " returned to the nest with food")


        
            #dont need to do the rest of the method since ant has now moved
            return 
                  


        #for if the ant was not next to the nest
        else:


            #keeping track of the best move found out of the ants possible moves list
            best_move = possible_moves[0]             
            #its only the moves in possible moves, ants cant move onto other ants
            for move in possible_moves:
         
                #the ant can use the nest pos here because ants are created with knowledge of where the nest is      
                if abs(self.nest_pos - move) < abs(self.nest_pos - best_move):

                    best_move = move

      
            #to make the new move in the environment visually
            environment.make_move_in_environment(self, best_move)

            #setting the ants internal pos to the new pos. the next time the ant gets possible moves list
            #its from this new space
            self.pos = best_move


            print()
            print(self.name + " headed back to the nest from pos " + str(self.pos))

       






    #for moving the ant when it has no food
    def search_for_food(self, environment):
    
    
        #before moving add the ants current location to its path list
        #this list stops ants moving to where they just were
        self.path.append(self.pos)


        environment.set_space_icon(self.pos, self.space_icon)


        possible_moves = environment.get_possible_moves(self.pos, self.path)



        for move in possible_moves:

            #checking if a food symbol is on one of the spaces in 'possible moves' list
            if environment.get_space_icon(move) == ' F ':
               

                #to make the new move in the environment visually

                environment.make_move_in_environment(self, move) 


                #to update the ants internal pos to the new pos
                self.pos = move
                self.has_food = True
                
                #getting ant to store '-' in its previous space content
                #so it doesnt put the 'F' icon back on the space when it
                #picks up the food here
                self.previous_space_icon = ' - '




                print()
                print(self.name + " saw food and moved to space " + str(self.pos) + " to collect it")
              

                #exit method since the move is made
                return
                
            
        
        #going throuhg every pheremone level for every possible move. finding the highest pheremone level the ant can move to.
        #first looks for pheremone strength 3 then checks for 2 then checks for 1
        for level in pheremone_levels:

            for move in possible_moves: 

                #to check what specific pheremone level is on the space
                if environment.get_space_icon(move) == level:
                    
                    break  
            else:
        
                continue  

            break  



        else:

            #if there is no food next to the ant and no pheremones next to it, ant does random move
            #from its possible moves list
            move = random.choice(possible_moves)


        environment.make_move_in_environment(self, move)

        self.pos = move

        print()
        print(self.name + " moved to space " + str(self.pos))

      





   
#to control what happens each turn
def take_turn(environment):
    global turn


    print()
    print("Turn " + str(turn) + ":")
 
    #printing the environment every turn
    environment.print_board()  

    #passing the current environment to 'check staus' to check if all the
    #food icons have been removed yet
    check_status(environment)


    if won:
        print()
        print("All food has been collected")
        stop_agents()


    #the pheremone levels in the environment will reduce every 30 turns
    #hard to decide what number is best
    #They need to be there for long enough so the ants can use them,
    #but if there for too long the strongest paths become unclear
    elif turn % 50 == 0:
         print()
         print("Pheremones decay:")

         #to decay pheremones because ants dont control it since it is visual change
         environment.decay_pheremone()



    #it will end after 60 turns even if there is still food in the environment
    #elif turn >= 60:
        #print("Max number of turns reached")
        #stop_agents()


    turn = turn + 1







#to check if the win condition has been met
def check_status(environment):
     global won
     
    #checking if all the ' F ' icons have been removed from the environment
     if all(space != ' F ' for space in environment.board):
        won = True
     






#to stop the ant agents when the MAS ends
def stop_agents():
    #looks at the asyncio tasks that are running these are the ant agents
    tasks = asyncio.all_tasks()
    for task in tasks:
        task.cancel()






#main method of the program
async def main():


    #creating the virtual ant farm environment
    environment = Environment()


    #creating three agents to represent the three ants. Giving each one a name, id and icon that will show
    #where they are.
    agent1 = Agent('ant A', '001', ' A ') 
    agent2 = Agent('ant B', '002', ' B ')
    agent3 = Agent('ant C', '003', ' C ')


    #to show the user what the starting environemnt looks like before the ants start moving
    take_turn(environment)
    await asyncio.sleep(3)

    try:
        #starting each ant agent
        await asyncio.gather(agent1.run(environment), agent2.run(environment), agent3.run(environment))
    except asyncio.CancelledError:
        print("Agents laid to rest ....")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Caught keyboard interrupt. Stopping ...")