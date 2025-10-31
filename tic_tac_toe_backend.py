# ----------------------------------------------------------------------
# Tic Tac Toe Backend Logic (Python)
# This module contains the core game rules and state management.
# ----------------------------------------------------------------------

# The winning combinations (indices 0-8)
WIN_CONDITIONS = [
    [0, 1, 2], [3, 4, 5], [6, 7, 8], # Rows
    [0, 3, 6], [1, 4, 7], [2, 5, 8], # Columns
    [0, 4, 8], [2, 4, 6]             # Diagonals
]

def create_new_board():
    """Initializes and returns a new empty board state."""
    # A list of 9 empty strings representing the 9 cells.
    return ["", "", "", "", "", "", "", "", ""]

def check_win(board, player):
    """
    Checks if the specified player ('X' or 'O') has won on the current board.
    Returns True if the player has won, False otherwise.
    """
    for combo in WIN_CONDITIONS:
        # Check if the player occupies all three positions in a winning combination
        if board[combo[0]] == player and board[combo[1]] == player and board[combo[2]] == player:
            return True
    return False

def check_draw(board):
    """
    Checks if the game is a draw (no winner and no empty spaces left).
    """
    # If no empty strings remain and no winner was found
    return "" not in board

def process_move(board, index, player):
    """
    Attempts to make a move and returns the new state or an error message.
    
    :param board: The current 9-element board list.
    :param index: The 0-8 index of the cell where the player wants to move.
    :param player: The current player ('X' or 'O').
    :return: A tuple (success_boolean, new_board/error_message, game_status)
    """
    # Basic input validation
    if not (0 <= index <= 8):
        return (False, "Invalid board index.", "active")
    
    # Check if the space is already taken
    if board[index] != "":
        return (False, "Cell is already occupied.", "active")
    
    # Make the move
    new_board = list(board) # Create a copy to avoid modifying original state directly
    new_board[index] = player
    
    # Check status
    if check_win(new_board, player):
        return (True, new_board, "win")
    
    if check_draw(new_board):
        return (True, new_board, "draw")
        
    # If game continues, switch to the next player
    return (True, new_board, "active")

# Example of how this logic would be used by a server:
if __name__ == '__main__':
    current_board = create_new_board()
    print("New Game Board:", current_board)
    
    # Simulate Player X moving to index 4 (center)
    success, new_state, status = process_move(current_board, 4, 'X')
    if success:
        current_board = new_state
        print(f"X moves to 4. Board: {current_board}, Status: {status}")
