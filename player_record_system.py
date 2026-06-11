class Record:
    Sport = "Cricket"
    Nation = "India"

    def __init__(self,Name,age,Matches,Runs,Wickets,role):
        self.name = Name
        self.age = age
        self.match = Matches
        self.runs = Runs
        self.wickets = Wickets
        self.role = role


    def details(self):
        print("--Player Details--")
        print(f"Name : {self.name}")
        print(f"Age : {self.age}")
        print(f"Matches Played : {self.match}")
        print(f"Runs Scored : {self.runs}")
        print(f"Wickets Taken : {self.wickets}")


    
    def runs_update(self,scored_runs,w_taken):
            if scored_runs>0:
               self.runs +=scored_runs
               print("Total Runs scored : ", self.runs)

            if w_taken>0:
                 self.wickets+=w_taken
                 print("Total wickets : ", self.wickets)


            self.match+=1
            

    def matches(self):
            print(f"Total matches played : {self.match} ")
 

    def roles(self):
            if self.runs>self.wickets:
                self.role = "Batsman"
                print(f"Role : {self.role}")
            elif self.runs<self.wickets:
                self.role = "Bowler"
                print(f"Role : {self.role}")



@staticmethod
def creation():
       for j in range(1):
          print("---Add a player---")
          n = input("Enter Name :")
          age = int(input("Enter age : "))
          matches = 0
          run = 0 
          wickets = 0 
          role = input("Type Role : ")

          assests = [n,age,matches,run,wickets,role]
          global i
          for i in range(len(assests)):
               i = Record(n,age,matches,run,wickets,role)
               

          
        
   
# p1 = Record("Virat Kohli",37,0,0,0,"Batsman")
# p2 = Record("Rohit Sharma",38,0,0,0,"Batsman")
# p3 = Record("Ms Dhoni ",43,0,0,0,"Batsman")


def choices():
    
    while True:
      print("---Select your choice---")
      print("1 to add a new Player.")
      print("2 for Player details ")
      print("3 for Runs and Wickets Updation ")
      print("4 to see the total number of matches played ")
      print("5 to know the role of the player ")
    


      choice = int(input("Enter your choice : "))
      if choice == 1:
        creation()

      elif choice == 2:
        i.details() 
      
      elif choice ==3:
           scored_runs = int(input("Enter scored runs : "))
           w_taken = int(input("Enter Wickets taken : "))
           i.runs_update(scored_runs,w_taken)
 
      elif choice ==4:
           i.matches()

      elif choice == 5:
          i.roles()
         
         
    
choices()



    
         