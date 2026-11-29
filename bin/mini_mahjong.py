import os
import sys
import random
import re
from collections import Counter

COMP_PLAYER = 0
HUMAN_PLAYER = 1


# Display Warning messages
def prt_warn(message):
    print(f'\n{"="*52}\n*** WARNING: {message}\a')


# Get player inputs
def get_input(msg, options):
   while True:
      in_char = input(f'{msg} ').strip().lower()
      if in_char in options:
         return in_char
      else:
         prt_warn('Invalid Input!')


# Distribute Card(s)
def dist_tile(mj, num_tiles):
    """Draw num_tiles random tiles from the remaining DOTS wall."""
    dist_lst = []
    while num_tiles > 0:
        tile_key = random.choice(list(mj['DOTS'].keys()))
        if mj["DOTS"][tile_key] > 1:
            mj["DOTS"][tile_key] -= 1
        else:
            del mj["DOTS"][tile_key]

        dist_lst.append(tile_key)
        num_tiles -= 1
        mj["remain_tiles"] -= 1
    return dist_lst


# Draw Cards
def draw_tile(mj):
   mj["play_tile"][mj["current_player"]] += dist_tile(mj, 1)                


# Initialize Cards
def init_dots(mj):
    """Initialize 36 tiles and distribute four tiles to each player.

    The player who goes first receives one extra tile (five total).
    """
    #mj = {}
    # Create comprehensive to create a dictionary
    mj["DOTS"] = {f"d{i}": 4 for i in range(1, 10)}
    mj["play_tile"] = [[], []]  # player 1 and player 2 hands
    mj["open_tile"] = [[], []]  # tiles that have been discarded and are visible
    mj["discard_tile"] = [[], []]  # player 1 and player 2 discard piles
    mj["current_player"] = COMP_PLAYER  # computer starts first by default
    mj["remain_tiles"] = 36

    mj["play_tile"][COMP_PLAYER] = dist_tile(mj, 4)  # player 1 starts with 4 tiles
    mj["play_tile"][HUMAN_PLAYER] = dist_tile(mj, 4)  # player 2 starts with 5 tiles

    return mj


# Check Chow Operation
def check_chow(tile_lst):
    #print('check_chow() tile_lst:', tile_lst)   ### 
    # Check the Chow condition: the two tiles must be consecutive and in the player's hand
    claim_tiles = sorted([int(tile_lst[0][1]), int(tile_lst[1][1]), int(tile_lst[2][1])])
    # Check if the tiles are in order
    if (claim_tiles[0] + 1 == claim_tiles[1]) and claim_tiles[0] + 2 == claim_tiles[2]:
        return True
    else:
        return False


# Check Claim operation
def check_claim(mj, claim_tiles):
    # claim_tiles[] is a set of 3 tiles
    # Check Pung
    if claim_tiles[0] == claim_tiles[1] and claim_tiles[0] == claim_tiles[2]:
        return True
    else:
        if check_chow(claim_tiles):
            return True
        else:
            prt_warn(f"Your selection cannot be PUNG or CHOW !!!")
            return False
      

# Human player Claim or Draw Tiles
def human_claim_or_draw(mj):
    if mj["discard_tile"][COMP_PLAYER]:
        while True:
            usr_input = get_input("User Options - Claim/Draw (C/D):", ['c','d'])
            if usr_input == "d":
                # draw a tile
                draw_tile(mj) 
                return False
            elif usr_input == "c":
                    claim_str = input("Select 1 tile for PAIR and win, Or 2 tile for CHOW/PUNG: ")
                    """Separate a string of tiles into a list of individual tile strings."""
                    sep_tile = re.findall(r'd[1-9]', claim_str)
                    #print('human_claim_or_draw() sep_tile:', sep_tile, len(sep_tile), 'mj["play_tile"][HUMAN_PLAYER]:', mj["play_tile"][HUMAN_PLAYER])   ###
                    if len(sep_tile) == 2:
                        if (sep_tile[0] not in mj["play_tile"][HUMAN_PLAYER]):
                            prt_warn(f"{sep_tile[0]} is not in play tile")
                        if (sep_tile[1] not in mj["play_tile"][HUMAN_PLAYER]):
                            prt_warn(f"{sep_tile[1]} is not in play tile")
                        claim_set = sep_tile + [mj["discard_tile"][COMP_PLAYER][-1]]
                        if check_claim(mj, claim_set):
                            # Add the dicard tile into the open tile
                            mj["open_tile"][HUMAN_PLAYER] += claim_set
                            mj['play_tile'][HUMAN_PLAYER].remove(sep_tile[0])
                            mj['play_tile'][HUMAN_PLAYER].remove(sep_tile[1])
                            mj["discard_tile"][COMP_PLAYER] = mj["discard_tile"][COMP_PLAYER][:-1]
                            return check_win(mj, mj["open_tile"][HUMAN_PLAYER] + mj["play_tile"][HUMAN_PLAYER])
                        else:
                            prt_warn('The Claim is Invalid!!!')
                    elif len(sep_tile) == 1 :
                        claim_win_set = mj["play_tile"][HUMAN_PLAYER] + \
                                        mj["open_tile"][HUMAN_PLAYER] + \
                                        [mj["discard_tile"][COMP_PLAYER][-1]]
                        print('human_claim_or_draw():', mj["open_tile"][HUMAN_PLAYER], mj["play_tile"][HUMAN_PLAYER], [mj["discard_tile"][COMP_PLAYER][-1]])   ###
                        # Claim the PAIR and win
                        if check_win(mj, mj["play_tile"][HUMAN_PLAYER] + \
                                         mj["open_tile"][HUMAN_PLAYER] + \
                                         [mj["discard_tile"][COMP_PLAYER][-1]]):
                            mj["open_tile"][HUMAN_PLAYER] += mj["play_tile"][HUMAN_PLAYER] + \
                                                             [mj["discard_tile"][COMP_PLAYER][-1]]
                            mj['play_tile'][HUMAN_PLAYER] = []
                            #mj["discard_tile"][COMP_PLAYER] = mj["discard_tile"][COMP_PLAYER][:-1]
                            return True
                        else:
                            prt_warn(f"Cannot Claim {sep_tile} as PAIR !!!")
                    else:
                        prt_warn(f"Selected tile {sep_tile} is NOT in your Play Tiles !!!")
                #else:
                #    prt_warn("Incorrect Input Tile(s) !!!")
    else:   # Beginning of the Game
        draw_tile(mj)
        return False


# Human Win or Discard Tiles
def human_win_or_discard(mj):
    #Remove a tile from a player's hand and update DOTS.
    while True:
        usr_input = get_input("Options: Discard/Rearrange/Win (D/R/W)", ['d','r','w'])
        if usr_input == "r":
            # Rearrange the tile
            rearrange_tile_str = input("Input your re-arrange tile ")
            rearrange_tile = re.findall(r'd[1-9]', rearrange_tile_str)
            if Counter(rearrange_tile) == Counter(mj["play_tile"][HUMAN_PLAYER]):
                mj["play_tile"][HUMAN_PLAYER] = rearrange_tile
                prt_MJ_table(mj)
            else:
                prt_warn(f"Rearrange tiles and Play tiles are not equal !!!")
        elif usr_input == "d":
                disc_tile_str = input("Which tile to discard ?")
                disc_tile = re.findall(r'd[1-9]', disc_tile_str)
                if len(disc_tile) == 1:
                    #print('human_win_or_discard() mj["play_tile"][HUMAN_PLAYER]:', mj["play_tile"][HUMAN_PLAYER])   ###
                    if disc_tile[0] in mj["play_tile"][HUMAN_PLAYER]:
                        mj["play_tile"][HUMAN_PLAYER].remove(disc_tile[0])
                        mj['discard_tile'][HUMAN_PLAYER].append(disc_tile[0])
                        return False
                    else:
                        prt_warn(f"Your discard tile is not in your play tiles !")
                else:
                    prt_warn(f"You can only discard one tile !")
        elif usr_input == "w":
            #print('human_win_or_discard() mj["play_tile"][HUMAN_PLAYER]:', mj["play_tile"][HUMAN_PLAYER], 'mj["open_tile"][HUMAN_PLAYER]:', mj["open_tile"][HUMAN_PLAYER])   ###
            if check_win(mj, mj["play_tile"][HUMAN_PLAYER] + mj["open_tile"][HUMAN_PLAYER]):
                prt_MJ_table(mj)
                print("User win !!!")
                return True
            else:
                prt_warn("Cannot Win !!!")


# Computer Player Claim Tiles
def comp_try_claim(mj, discard_tile):
    # return a list of 1 tile for PAIR or 2 tiles for CHOW/PUNG form mj['play_tile'][COMP_PLAYER]
    tmp_play_tile = list(mj["play_tile"][COMP_PLAYER]) # Make a copy of play_tile of Computer
    play_count = Counter(tmp_play_tile)
    #play_num = sorted(re.findall(r'd([1-9])', str(tmp_play_tile)))
    # Check if Claim for PAIR (imply WIN)
    for tile in play_count:
        if play_count[tile] == 3:
            for i in range(0,3):
                tmp_play_tile.remove(tile)
            if tmp_play_tile[0] == discard_tile:
                return tmp_play_tile
    # Refresh tmp_play_tile
    tmp_play_tile = list(mj["play_tile"][COMP_PLAYER]) # Make a copy of play_tile of Computer
    # Check for PUNG
    for tile in play_count:
        if play_count[tile] == 2:
            if tile == discard_tile:
                return [tile, tile]
    # Check for CHOW
    if len(mj["play_tile"][COMP_PLAYER]) == 4:
        sort_play = sorted(mj["play_tile"][COMP_PLAYER])
        for i in range(0,3):
            if check_chow(sort_play[i:i+2] + [discard_tile]):
                return sort_play[i:i+2]
        # Check for PAIR with CHOW in play_tile
        for i in range(0,2):
           if check_chow(sort_play[i:i+3]):
              remain_tile = sort_play[:i] + sort_play[i+3:]
              if remain_tile[0] == discard_tile:
                 return [remain_tile[0]]
    return[]


# Computer Player Claim or Draw
def comp_claim_or_draw(mj):
    if mj['discard_tile'][HUMAN_PLAYER]:
        # Claim and win
        if check_win(mj, mj["open_tile"][COMP_PLAYER] + mj["play_tile"][COMP_PLAYER] + \
                         [mj["discard_tile"][HUMAN_PLAYER][-1]]):
            mj["open_tile"][COMP_PLAYER] += mj["play_tile"][COMP_PLAYER] + \
                         [mj["discard_tile"][HUMAN_PLAYER][-1]]
            mj["play_tile"][COMP_PLAYER] = []
            mj["discard_tile"][HUMAN_PLAYER] = mj["discard_tile"][HUMAN_PLAYER][:-1]
            return

        claim_tile_set = comp_try_claim(mj, mj['discard_tile'][HUMAN_PLAYER][-1])
        if claim_tile_set:
            print('\n' + f'{"*** Computer Claims " +  str(mj["discard_tile"][HUMAN_PLAYER][-1]) + ' ***\n':^{52}}')
            mj["open_tile"][COMP_PLAYER] += claim_tile_set + [mj['discard_tile'][HUMAN_PLAYER][-1]]
            mj['play_tile'][COMP_PLAYER].remove(claim_tile_set[0])
            if len(claim_tile_set) == 2:
                mj['play_tile'][COMP_PLAYER].remove(claim_tile_set[1])
            mj["discard_tile"][HUMAN_PLAYER] = mj["discard_tile"][HUMAN_PLAYER][:-1]
            
            #print('comp_claim_or_draw():', mj["play_tile"][COMP_PLAYER], mj["open_tile"][COMP_PLAYER])   ###
            return check_win(mj, mj["play_tile"][COMP_PLAYER] + mj["open_tile"][COMP_PLAYER])
        else:
            draw_tile(mj)
    else:    # Beginning of Game
        draw_tile(mj)
    return False


# Keys with Minimum Values
def keys_with_min_values(d):
    # Return a list of key(s) with minimum value in the input dictionary
    k_lst = []
    min_v = float('inf')
    for k, v in d.items():
        if v < min_v:
            min_v = v
            k_lst = [k]
        elif v == min_v:
           k_lst.append(k)
    return k_lst


# Get Player Probability
def get_probability(mj, tile):
    if tile in mj["DOTS"]:
       return mj["DOTS"][tile]/mj["remain_tiles"]
    else:
        return -1


# Computer Player Win or Discard Tiles
def comp_win_or_discard(mj):
    # PAIR
    #print('comp_win_or_discard() mj["play_tile"][COMP_PLAYER]', mj["play_tile"][COMP_PLAYER])   ###
    if len(mj["play_tile"][COMP_PLAYER]) == 2:
        if mj["play_tile"][COMP_PLAYER][0] == mj["play_tile"][COMP_PLAYER][1]:
            return True
    else:
        if check_win(mj, mj["play_tile"][COMP_PLAYER] + mj["open_tile"][COMP_PLAYER]):
            return True
    
    # Discard a tile
    remain_t = mj["remain_tiles"]
    # remain_t = sum(v for v in mj["DOTS"].values())
    disc_proba = {}    #Discard_tile:float
    '''
    find:
        CHOW or PUNG and keep higher possible one for PAIR
        PAIR and keep close two;
        dump less close one
    '''
    p_tile_count = Counter(mj["open_tile"][COMP_PLAYER])
    # Try to claim for PAIR 
    if len(mj["play_tile"][COMP_PLAYER]) == 2:
        disc_proba[mj["play_tile"][COMP_PLAYER][0]] = get_probability(mj, \
                   mj["play_tile"][COMP_PLAYER][0])
        disc_proba[mj["play_tile"][COMP_PLAYER][1]] = get_probability(mj, \
                   mj["play_tile"][COMP_PLAYER][1])

        discard_t = random.choice(keys_with_min_values(disc_proba))
        mj["play_tile"][COMP_PLAYER].remove(discard_t)
        mj["discard_tile"][COMP_PLAYER].append(discard_t)
    else:
        found_pung_or_chow = False
        # Find PUNG
        for t, v in p_tile_count.items():
            if v == 3:
                temp_tile = list(mj["play_tile"][COMP_PLAYER])
                for i in range(0, 3):
                    temp_tile.remove(t)
                disc_proba[temp_tile[0]] = get_probability(mj, temp_tile[0])
                disc_proba[temp_tile[1]] = get_probability(mj, temp_tile[1])
                found_pung_or_chow = True
        # Find CHOW
        for i in range(0, 3):   # There are 5 tiles in play_tile
            if check_chow(mj["play_tile"][COMP_PLAYER][i:i+3]):
                temp_tile = list(mj["play_tile"][COMP_PLAYER])
                for j in range(i, i+3):
                    temp_tile.remove(mj["play_tile"][COMP_PLAYER][j])
                disc_proba[temp_tile[0]] = get_probability(mj, temp_tile[0])
                disc_proba[temp_tile[1]] = get_probability(mj, temp_tile[1])
                found_pung_or_chow = True

        if found_pung_or_chow:
            discard_t = random.choice(keys_with_min_values(disc_proba))
            mj["play_tile"][COMP_PLAYER].remove(discard_t)
            mj["discard_tile"][COMP_PLAYER].append(discard_t)
        else:
            # Keep PAIR if there is
            temp_tile_num = sorted(int(x[1]) for x in mj["play_tile"][COMP_PLAYER])
            for t, v in p_tile_count.values():
                if v == 2:
                    temp_tile_num.remove(int(v[1]))
                    temp_tile_num.remove(int(v[1]))
            # Find the possible CHOW or PUNG
            for i in range(0, len(temp_tile_num)):
                tmp_dot = "d" + str(temp_tile_num[i])
                disc_proba[tmp_dot] = get_probability(mj, tmp_dot)
                if temp_tile_num[i] != 1:
                    if (temp_tile_num[i] - 1) in temp_tile_num:
                        disc_proba[tmp_dot] += 5/remain_t
                    else:
                        disc_proba[tmp_dot] += get_probability(mj, "d" + str(temp_tile_num[i]-1))
                if i != 9:
                    if (i + 1) in temp_tile_num:
                        disc_proba[tmp_dot] += 5/remain_t
                    else:
                        disc_proba[tmp_dot] += get_probability(mj, "d" + str(temp_tile_num[i]+1))
            # DIscard the tile with lowest chance
            discard_t = random.choice(keys_with_min_values(disc_proba))
            mj["play_tile"][COMP_PLAYER].remove(discard_t)
            mj["discard_tile"][COMP_PLAYER].append(discard_t)
        
    return False


# ------------------------------------------------------------
# ROUND AND MAIN GAME
# ------------------------------------------------------------

# Play Game
def play_game(mj):
    prt_how_to_play()   ###
    mj = init_dots(mj)
    # Determine who plays first
    who_plays_first = get_input("Computer play first? (y/n):", ['y', 'n'])   
    if who_plays_first == "n": mj["current_player"] = HUMAN_PLAYER

    # Start playing
    while mj['DOTS']:
        if mj["current_player"] == COMP_PLAYER:
            is_win = comp_claim_or_draw(mj)
            #print('play_game() mj["open_tile"][COMP_PLAYER]:', mj["open_tile"][COMP_PLAYER], 'mj["play_tile"][COMP_PLAYER]:', mj["play_tile"][COMP_PLAYER]) ###
            if not is_win:
                is_win = comp_win_or_discard(mj)
        else:
            is_win = human_claim_or_draw(mj)
            if not is_win:
                prt_MJ_table(mj)
                is_win = human_win_or_discard(mj)

        prt_MJ_table(mj)
        if is_win:
            winner = "Human" if mj["current_player"] == HUMAN_PLAYER else "Computer"
            print(f'{winner + " WIN!!!":{52}}')
            break        
        # Computer = 0, Human = 1; switch turns
        mj["current_player"] = (mj["current_player"] + 1) % 2
    else:
        prt_warn("Game ended Evenly!")

    play_again = get_input('Play Again (Y/N)?', ['y', 'n'])
    if play_again == 'y': return True
    return False


# Check Winning Patterns
def check_win(mj, chk_tiles):
    """Check the four requested five-tile patterns; hand order is irrelevant.

    X1 X2 X3 Y Y : three consecutive tiles + identical pair
    Y Y X1 X2 X3 : identical pair + three consecutive tiles
    Y Y Y X X    : three identical tiles + a different identical pair
    X X Y Y Y    : identical pair + three identical tiles

    The two arrangements in each pair are the same tile combination when
    order is ignored, but all four descriptions are documented here.
    """
    # Get the number of play tile
    counts = Counter(chk_tiles)
    # Check how many play list has pair
    #print('check_win() chk_tiles:', chk_tiles, 'counts:', counts)   ###
    for pair_tile, val in counts.items():
        if val == 2:  
            chk_tiles.remove(pair_tile)
            chk_tiles.remove(pair_tile)
            # Check if the remaining one is chow
            #print('check_win() chk_tiles:', chk_tiles)   ###
            if check_chow(chk_tiles) or \
               (chk_tiles[0] == chk_tiles[1] and chk_tiles[0] == chk_tiles[2]):
                return True
            else:
                #prt_warn("Cannot win!!")
                return False
        elif val == 3:
            for i in range(0,3): chk_tiles.remove(pair_tile)
            if chk_tiles[0] == chk_tiles[1]:
                return True
            else:
                if check_chow([pair_tile] + chk_tiles):
                    return True
                else:
                    return False
    return False


# ------------------------------------------------------------
# HELP, WARNINGS, DISPLAY, AND TURN SUPPORT
# ------------------------------------------------------------

# Print How to Play
def prt_how_to_play():
    print("python mini_mahjong.py [-h] [-debug] [-randomseed <INTEGER>]")
    print("   -h         : help")
    print("   -debug     : debug mode")
    print("   -randomseed: Set the random seed, must give an integer\n")

    print("*" * 39)
    print("Welcome To The Traditional MAHJONG Game")
    print("*" * 39)

    print("=== HOW TO PLAY ===")
    print("=" * 39)
    print("- There are 36 \"Dots\" tiles: d1 through d9, four copies each.")
    print("- Each player starts with four tiles.")
    print("- Take turns, drawing one tile if not win, then discard one.")
    print("- A winning hand contains exactly five tiles in one approved pattern.")
    print("- The approved patterns are pair + chow, or pung + pair.")
    print("    pair: 2 identical tiles (e.g.: d1,d1).")
    print("    chow: 3 consecutive tiles (e.g.: d3,d4,d5)")
    print("    pung (e.g.: d2,d2,d2).")
    print("    Winning Examples are:")
    print("       d4,d5,d6,d4,d4 => chow + pair") 
    print("       d6,d6,d2,d2,d2 => pair + pung") 
    print("=" * 52)
    # prt_test_cases()


# Print Test Cases
def prt_test_cases():
    """Display the automated test coverage after the How to Play rules."""
    print("*** AUTOMATED TEST CASES *** (run: python -m unittest -v)")
    print("=" * 52)
    test_cases = [
        "1. test_dist_tile_draws_requested_number",
        "2. test_dist_tile_draws_all_remaining_tiles",
        "3. test_dist_tile_removes_exhausted_key",
        "4. test_draw_tile_adds_tile_to_current_player",
        "5. test_human_discard_moves_tile_to_discard_pile",
        "6. test_usr_lst",
        "7. test_usr_discard_tile_valid",
        "8. test_usr_discard_tile_invalid",
        "9. test_pair",
        "10. test_pung",
        "11. test_chow",
        "12. test_order_list",
        "13. test_check_claim_accepts_pung",
        "14. test_check_claim_accepts_chow",
        "15. test_check_claim_rejects_invalid_set",
        "16. test_four_approved_patterns",
        "17. test_all_permutations_of_chow_pair",
        "18. test_all_permutations_of_pung_pair",
        "19. test_invalid_hand",
        "20. test_human_starts_with_four",
        "21. test_computer_starts_with_four",
        "22. test_deal_accounts_for_all_36_tiles",
        "23. test_publicly_discarded_four_d1_tiles_are_unavailable",
        "24. test_keys_with_min_values_returns_all_ties",
        "25. test_get_probability_for_available_tile",
        "26. test_get_probability_for_unavailable_tile",
        "27. test_comp_try_claim_for_pung",
        "28. test_comp_try_claim_for_chow",
        "29. test_comp_try_claim_returns_empty_when_no_claim",
        "30. test_test_case_checklist_is_printed",
        "31. test_invalid_menu_choice_prompts_again",
    ]
    for number, description in enumerate(test_cases, start=1):
        print(f"{number}. {description}")
    print("=" * 52)


# Print Help
def prt_help():
    print("=" * 52)
    print("Commands:")
    print("  d1 through d9  - discard the matching tile")
    print("  help           - show these commands")
    print("  rules          - show how to play")
    print("  hand           - show your current hand")
    print("  quit           - end the round\n")


# Print Mahjong Framework
def prt_MJ_table(mj):
    t_width = 52
    print("=" * t_width)
    print(f"{'*** TRADITIONAL MAHJONG ***':^{t_width}}")
    print("=" * t_width)
    c_open = f'[{",".join(mj["open_tile"][COMP_PLAYER])}]'
    #print('prt_MJ_table() mj["debig"]:', mj["debug"])   ###
    if not mj["debug"]:
        c_play = f'[{",".join(["\N{FULL BLOCK}"]*len(mj["play_tile"][COMP_PLAYER]))}]'
    else:
        c_play = f'[{",".join(mj["play_tile"][COMP_PLAYER])}]'
    c_disc = f'[{",".join(mj["discard_tile"][COMP_PLAYER][:-1])}]'
    if mj["discard_tile"][COMP_PLAYER]:
        c_disc += f'   [{mj["discard_tile"][COMP_PLAYER][-1]}]'
    h_open = f'[{",".join(mj["open_tile"][HUMAN_PLAYER])}]'
    h_play = f'[{",".join(mj["play_tile"][HUMAN_PLAYER])}]'
    h_disc = f'[{",".join(mj["discard_tile"][HUMAN_PLAYER][:-1])}]'
    if mj["discard_tile"][HUMAN_PLAYER]:
        h_disc += f'   [{mj["discard_tile"][HUMAN_PLAYER][-1]}]'
    
    print(f'{"Computer:" + c_open + "    " + c_play:^{t_width}}')
    print(f'{c_disc:^{t_width}}')
    print("\n" + f'{"Unopen Tiles: " + str(sum(mj["DOTS"].values())) + "\n":^{t_width}}')
    print(f'{h_disc:^{t_width}}')
    print(f'{"Human:" + h_open + "    " + h_play:^{t_width}}')
  
    #print("-" * t_width)


def main(argv):
    mj = {}
    mj['debug'] = False
    i = 1
    #random.seed(42)
    
    a_len = len(argv)
    while i < a_len:
        if argv[i] == '-h':
            prt_how_to_play()
            sys.exit()

        if argv[i] == '-debug':
            mj['debug'] = True
            i += 1
        elif argv[i] == '-randomseed':
            if i + 1 < a_len:
                i += 1
                random.seed(int(argv[i]))
                i += 1
            else:
                prt_warn('-randomseed NEED an integer parameter !!!')
                i += 1
        else:
           prt_warn(f'{argv[i]} is NOT a Valid Parameter !!!')
           sys.exit()

    while True:
        if not play_game(mj):
            break


if __name__ == "__main__":
    main(sys.argv)
