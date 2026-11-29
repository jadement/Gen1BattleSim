from math import sqrt, ceil, floor
from random import randint

class Stats:
    '''Class to hold stat information and calculate final stats'''
    
    def __init__(self, base, level, randomize=False, vitamins=False):
        '''
        Initialize base stats, DVs, stat experience, and associated level
        '''
        self.base = base
        
        # Randomize DVs and stat experience if requested.
        if randomize:
            self.dvs = self.randomize_dvs()
            self.stat_exp = self.randomize_stat_exp()
        # Set all stats to 25600 stat exp, equivalent to using 10 of each vitamin. DVs are set to the max value, 15
        elif vitamins:
            self.dvs = {'hp': 15, 'attack': 15, 'defense': 15, 'speed': 15, 'special': 15}
            self.stat_exp = {'hp': 25600, 'attack': 25600, 'defense': 25600, 'speed': 25600, 'special': 25600}
        # Set all DVs and stat exp to the max value, 15 and 65535 respectively.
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
        Simulated by first giving between 0-10 of each vitamin (2560 stat exp each)
        From there, stat experience from wild encounters is approximated by KOing a random number of:
        Jigglypuff (HP: 115, Attack: 45, Defense: 20, Speed: 20, Special: 25)
        Dugtrio (HP: 35, Attack: 80, Defense: 50, Speed: 120, Special: 70)
        Abra (HP: 25, Attack: 20, Defense: 15, Speed: 90, Special: 105)
        Graveler (HP: 55, Attack: 95, Defense: 115, Speed: 35, Special: 45)
        Ditto (HP: 48, Attack: 48, Defense: 48, Speed: 48, Special: 48)
        
        This is by no means a perfect way to randomize stats, slightly favoring attack and special, but it's a decent approximation and always gives possible stat spreads.
        '''
        jigglypuff_kos = randint(0, 180)
        dugtrio_kos = randint(0, 90)
        abra_kos = randint(0, 210)
        graveler_kos = randint(0, 270)
        ditto_kos = randint(0, 180)

        return {'hp': min(2560*randint(0, 10) + 115*jigglypuff_kos + 35*dugtrio_kos + 25*abra_kos + 55*graveler_kos + 48*ditto_kos, 65535),
                'attack': min(2560*randint(0, 10) + 45*jigglypuff_kos + 80*dugtrio_kos + 20*abra_kos + 95*graveler_kos + 48*ditto_kos, 65535),
                'defense': min(2560*randint(0, 10) + 20*jigglypuff_kos + 50*dugtrio_kos + 15*abra_kos + 115*graveler_kos + 48*ditto_kos, 65535),
                'speed': min(2560*randint(0, 10) + 20*jigglypuff_kos + 120*dugtrio_kos + 90*abra_kos + 35*graveler_kos + 48*ditto_kos, 65535),
                'special': min(2560*randint(0, 10) + 25*jigglypuff_kos + 70*dugtrio_kos + 105*abra_kos + 45*graveler_kos + 48*ditto_kos, 65535)}