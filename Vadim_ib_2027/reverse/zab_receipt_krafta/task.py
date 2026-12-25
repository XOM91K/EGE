#!/usr/bin/env python3
# Древний свиток крафта - соберите все ингредиенты из сундуков!

from wooden_chest.old_map import TREASURE_X, MAP_DATA
from diamond_chest.ancient_scroll import RECIPE_FRAGMENT_ALPHA
from emerald_chest.fake_ingredient import USEFULL_DATA, DECOY_VALUE
from iron_chest.crafting_table import RECIPE_FRAGMENT_BETA
from gold_chest.enchanted_book import ENCHANTMENT_LEVEL, MAGIC_RECIPE
from netherite_chest.nether_portal import RECIPE_FRAGMENT_GAMMA

import base64
def craft_legendary_artifact():
    print(base64.b32decode(RECIPE_FRAGMENT_ALPHA))
    print(bytes.fromhex('5F726563653170747D'))
    print(base64.b64decode('dnNvc2h7czNjcjN0'))
# vsosh{s3cr3t_0f_th3_rece1pt}
if __name__ == "__main__":
    craft_legendary_artifact()