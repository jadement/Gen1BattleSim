from pokemon import Pokemon
from typing import List

class Team:
    '''
    Class that stores a list of between 0 and 6 Pokemon
    '''
    
    def __init__(self, pokemon_list: List[Pokemon]):
        '''Initilization of the Team class'''
        self.team_list = []
        for poke in pokemon_list:
            self.add_pokemon(poke)
            
    def add_pokemon(self, poke: Pokemon):
        '''Adds a Pokemon to the team'''
        if (len(self.team_list) >= 6):
            print('Team already contains 6 Pokémon. Cannot add more.')
            return
        
        self.team_list.append(poke)
        
    def check_team(self):
        '''Returns True as long as any Pokemon on the team is not fainted'''
        for poke in self.team_list:
            if poke.stats.final_stats['current_hp'] > 0:
                return True
        return False
    
    def print_team(self):
        '''Print the current team members'''
        for poke in self.team_list:
            print(f'{poke.getName()}: {poke.getCurrentHP()}/{poke.getMaxHP()}')