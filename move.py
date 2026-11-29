import sqlite3

class Move:
    '''
    Class that represents a single move with an ID number, type, name, accuracy, and base PP
    '''
    
    def __init__(self, id, ppup=3, transform=False):
        '''
        Initialization for the Pokemon class
        Loads data from the database based on the given ID number
        '''
        self.id = id
        data_row = self.load_move_from_db(self.id)
        self.name = data_row[0]
        self.type = data_row[1]
        self.category = data_row[2]
        self.basePP = data_row[3]
        self.maxPP = 5 if transform else self.basePP * (5+ppup) / 5     # Transformed moves always have 5 PP
        self.currentPP = self.maxPP
        self.power = data_row[4]
        self.accuracy = data_row[5]
        self.effect = data_row[6]
        self.effectChance = data_row[7]
        self.priority = data_row[8]
        
    def load_move_from_db(self, id):
        '''
        Loads move information from pokemon.db given the move's ID
        Returns data for Pound by default
        '''
        conn = sqlite3.connect("data/pokemon.db")
        cursor = conn.cursor()
        
        query = """
        SELECT m.Name, m.Type, m.Category, m.BasePP, m.Power, m.Accuracy, m.Effect, m.EffectChance, m.Priority
        FROM moves m
        WHERE m.ID = ?
        """
        
        cursor.execute(query, (id,))
        row = cursor.fetchone()
        
        conn.close()
        
        if (row):
            return row
        else:
            print(f"Move with ID {id} not found.")
            return ('Pound', 11, 0, 35, 40, 255, 0, 0, 0)
        
    def getName(self):
        '''Getter for name'''
        return self.name
    
    def getType(self):
        '''Getter for type'''
        return self.type
    
    def getCategory(self):
        '''Getter for category'''
        return self.category
        
    def getBasePP(self):
        '''Getter for base PP'''
        return self.basePP
    
    def getMaxPP(self):
        '''Getter for max PP'''
        return self.maxPP
    
    def getCurrentPP(self):
        '''Getter for current PP'''
        return self.currentPP
    
    def getPower(self):
        '''Getter for power'''
        return self.power
    
    def getAccuracy(self):
        '''Getter for accuracy'''
        return self.accuracy
    
    def getEffect(self):
        '''Getter for effect ID'''
        return self.effect
    
    def getEffectChance(self):
        '''Getter for effect chance'''
        return self.effectChance
    
    def getPriority(self):
        '''Getter for priority'''
        return self.priority