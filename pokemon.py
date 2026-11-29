import sqlite3
from stats import Stats

class Pokemon:
    '''
    Class that represents a single Pokemon with an ID number, types, name, and stats
    Stats are broken down into base stats, DVs, and stat experience
    '''
    
    def __init__(self, id, dateIndex=27, level=100, randomize=False, vitamins=False):
        '''
        Initialization for the Pokemon class
        Loads data from the database based on the given ID number
        '''
        self.id = id
        self.level = level
        data_row = self.load_pokemon_from_db(self.id, dateIndex)
        self.name = data_row[0]
        self.type1 = data_row[1]
        self.type2 = data_row[2]
        baseStats = {'hp': data_row[3],
                     'attack': data_row[4],
                     'defense': data_row[5],
                     'speed': data_row[6],
                     'special': data_row[7]}
        self.stats = Stats(baseStats, self.level, randomize, vitamins)
        
    def load_pokemon_from_db(self, id, dateIndex):
        '''
        Loads Pokemon information from pokemon.db given the Pokemon's ID
        Returns data for Pikachu by default
        '''
        conn = sqlite3.connect("data/pokemon.db")
        cursor = conn.cursor()
        
        # Query for collecting all of the stat and type data for the Pokemon
        query = """
        SELECT p.Name, p.Type1, p.Type2, p.HP, p.Attack, p.Defense, p.Speed, p.Special
        FROM pokemon p
        WHERE p.ID = ?
        """
        
        cursor.execute(query, (id,))
        row = cursor.fetchone()
        
        # Query for checking that the Pokemon's level is valid for the provided date index
        query = """
        SELECT MinLevel
        FROM pokemonMinLevels
        WHERE PokemonID = ? AND DateIndex <= ?
        ORDER BY DateIndex DESC
        LIMIT 1
        """        
        
        cursor.execute(query, (id, dateIndex,))
        minLevel = cursor.fetchone()
        
        conn.close()
        
        if minLevel is None:
            print(f"Pokémon with ID {id} not found.")
            self.id = 25
            self.level = 100
            return ('Pikachu', 3, None, 35, 55, 30, 90, 50)
        
        if minLevel[0] > self.level:
            print(f"Pokémon with ID {id} must be at least level {minLevel[0]}. Level set to {minLevel[0]}.")
            self.level = minLevel[0]
        
        if (row):
            return row
        else:  # This should never be triggered but is included in case the database ever has bad information
            print(f"Pokémon with ID {id} not found.")
            self.id = 25
            return ('Pikachu', 3, None, 35, 55, 30, 90, 50)
        
    def randomize_dvs(self):
        '''Randomize DVs'''
        self.stats.randomize_dvs()
        self.stats.calculate_final_stats()  # Reset final stats whenever DVs are changed

    def getLevel(self):
        '''Getter for level'''
        return self.level

    def getName(self):
        '''Getter for name'''
        return self.name
    
    def getType1(self):
        '''Getter for primary type'''
        return self.type1

    def getType2(self):
        '''Getter for secondary type'''
        return self.type2

    def getCurrentHP(self):
        '''Getter for current HP'''
        return self.stats.final_stats['current_hp']
    
    def getMaxHP(self):
        '''Getter for max HP'''
        return self.stats.final_stats['max_hp']
    
    def getAttack(self):
        '''Getter for attack'''
        return self.stats.final_stats['attack']
    
    def getDefense(self):
        '''Getter for defense'''
        return self.stats.final_stats['defense']
    
    def getSpeed(self):
        '''Getter for speed'''
        return self.stats.final_stats['speed']
    
    def getSpecial(self):
        '''Getter for special'''
        return self.stats.final_stats['special']

if __name__ == '__main__':
    pokemon = Pokemon(42, level=23, dateIndex=0, randomize=True)
    print(pokemon.getMaxHP())
    print(pokemon.getCurrentHP())
    print(pokemon.getAttack())
    print(pokemon.getDefense())
    print(pokemon.getSpeed())
    print(pokemon.getSpecial())