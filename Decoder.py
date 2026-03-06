binary_code ={
    #Capital Letters
    "01000001": "A",
    "01000010":"B",
    "01000011": "C",
    "01000100":"D",
    "01000101": "E",
    "01000110":"F",
    "01000111": "G",
    "01001000":"H",
    "01001001": "I",
    "01001010":"J",
    "01001011": "K",
    "01001100":"L",
    "01001101": "M",
    "01001110":"N",
    "01001111": "O",
    "01010000":"P",
    "01010001": "Q",
    "01010010":"R",
    "01010011": "S",
    "01010100": "T",
    "01010101": "U",
    "01010110": "V",
    "01010111": "W",
    "01011000": "X",
    "01011001": "Y",
    "01011010": "Z",
    #Space
    "00100000": " ",
    #Small letters
    "01100001": "a",
    "01100010":"b",
    "01100011": "c",
    "01100100":"d",
    "01100101": "e",
    "01100110":"f",
    "01100111": "g",
    "01101000":"h",
    "01101001": "i",
    "01101010":"j",
    "01101011": "k",
    "01101100":"l",
    "01101101": "m",
    "01101110":"n",
    "01101111": "o",
    "01110000":"p",
    "01110001": "q",
    "01110010":"r",
    "01110011": "s",
    "01110100": "t",
    "01110101": "u",
    "01110110": "v",
    "01110111": "w",
    "01111000": "x",
    "01111001": "y",
    "01111010": "z",
    #Signs etc.
    "10000000":"?",
    "11000000":"!",
    "11100000":":",
    "11110000":")",
    "11111000":"(",
    "11111100":".",
    "11111110":"@",
    "11111111":"#",
    "00000001":"&",
    "00000011":"1",
    "00000111":"2",
    "00001111":"3",
    "00011111":"4",
    "00111111":"5",
    "01111111":"6",
    "00000000":"7",
    "01000000":"9",
    "11101110":"0",

}


n = 1
while n == 1 :
    user_input = input("Enter your binary Code (seperated by spaces) : ")
    binary_input = user_input.split()
    decoded_message = ""
    for code in binary_input:
        if code in binary_code:
            decoded_message += binary_code[code]
            
        else:
            print("Binary does not exist!!")
    print("Decoded message: ", decoded_message)
    conformation = input("If do you want to do it one more time again, enter 1, enter 0 to quit. : ")

    if conformation == '1':
        n = 1
    
    if conformation == '0':
        n = 0
    if conformation != '1' and conformation != '0':
        conformation_2 = int(input("Eror Please enter either 1 or 0 : "))
        if conformation_2 == 1:
            n = 1
                
        if conformation_2 == 0:
            n = 0
    # check(n)
    

