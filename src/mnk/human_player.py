letters = "abcdefghijklmnopqrstuvwxyz"
digits = "0123456789"

def parse_move(text):
    '''Rechnet eine Eingabe wie 3b in (2, 1) um. Bei falschem Format kommt None zurück.'''
    text = text.strip().lower()
    if len(text) < 2:
        return None
    number_text = text[:-1] # bsp. text:3b, number_text[:-1] : 3 letter[-1]: b
    letter = text[-1] 
    for number in number_text: # loop überprüft ob Eingabe ein digit bsp. text = 3zb : "3z" = None
        if number not in digits:
            return None
    col = None
    for index in range(len(letters)):
        if letters[index] == letter:
            col = index
    if col is None:
        return None
    row = int(number_text) -1
    if row < 0:
        return None 
    return (row, col)
    
    
    
