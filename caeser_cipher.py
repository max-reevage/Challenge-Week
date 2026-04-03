def caeser_cipher(text, shift):
    result = ""
    for char in text:
        char_unicode = ord(char)
        if char_unicode >= ord('a') and char_unicode <= ord('z'):
            char_unicode -= ord('a')
            char_unicode += shift
            char_unicode = char_unicode % 26
            char_unicode += ord('a')
        elif char_unicode >= ord('A') and char_unicode <= ord('Z'):
            char_unicode -= ord('A')
            char_unicode += shift
            char_unicode = char_unicode % 26
            char_unicode += ord('A')
        shifted_char = chr(char_unicode)
        result += shifted_char
    return result

print(caeser_cipher("The duck flies at midnight", 2319))