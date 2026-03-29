from math import sqrt, ceil, floor
from random import randint

class Stats:
    '''Class to hold stat information and calculate final stats'''
    
    def __init__(self, base, level, randomize):
        '''
        Initialize base stats, DVs, stat experience, and associated level
        '''
        self.base = base
        
        # Randomize DVs and stat experience if requested. Otherwise default to max
        if randomize:
            self.dvs = self.randomize_dvs()
            self.stat_exp = self.randomize_stat_exp()
        else:
            self.dvs = {'hp': 15, 'attack': 15, 'defense': 15, 'speed': 15, 'special': 15}
            self.stat_exp = {'hp': 65535, 'attack': 65535, 'defense': 65535, 'speed': 65535, 'special': 65535}
            
        self.level = level
        self.final_stats = {}
        self.calculate_final_stats()
        
    def calculate_final_stats(self):
        '''Calculate the final stats using base, dvs, and stat_exp'''
        self.final_stats['max_hp'] = self.calculate_hp()
        self.final_stats['current_hp'] = self.final_stats['max_hp']
        
        for stat in ['attack', 'defense', 'speed', 'special']:
            self.final_stats[stat] = self.calculate_stat(stat)
    
    def calculate_hp(self):
        '''Calculate the max HP given base, dvs, and stat_exp'''
        hp = (self.base['hp'] + self.dvs['hp']) * 2
        ev = min(255, ceil(sqrt(self.stat_exp['hp'])))
        hp += floor(ev / 4)
        hp = floor(hp * self.level / 100) + self.level + 10
        return hp
    
    def calculate_stat(self, stat_name):
        '''Calculate stat that is not HP given base, dvs, and stat_exp'''
        stat = (self.base[stat_name] + self.dvs[stat_name]) * 2
        ev = min(255, ceil(sqrt(self.stat_exp[stat_name])))
        stat += floor(ev / 4)
        stat = floor(stat * self.level / 100) + 5
        return stat
    
    def randomize_dvs(self):
        '''Generate random DVs between 0 and 15 for all stats'''
        # Randomize attack, defense, speed, special DVs
        attack_dv = randint(0, 15)
        defense_dv = randint(0, 15)
        speed_dv = randint(0, 15)
        special_dv = randint(0, 15)
        
        # Calculate HP DV based on the other DVs
        hp_dv = ((attack_dv & 1) << 3) + ((defense_dv & 1) << 2) + ((speed_dv & 1) << 1) + (special_dv & 1)
        
        return {
            'hp': hp_dv,
            'attack': attack_dv,
            'defense': defense_dv,
            'speed': speed_dv,
            'special': special_dv
        }
        
    def randomize_stat_exp(self):
        '''
        Generate random stat experience between 0 and 65535. 
        Not restricted to legal values because it isn't that important and requires a lot of database calls
        '''
        return {
            'hp': randint(0, 65535),
            'attack': randint(0, 65535),
            'defense': randint(0, 65535),
            'speed': randint(0, 65535),
            'special': randint(0, 65535)            
        }