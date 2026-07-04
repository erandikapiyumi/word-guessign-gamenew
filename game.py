import random

def play_hangman():
    # ක්‍රීඩාව සඳහා වචන ලැයිස්තුව
    words = ['python', 'kandy', 'programming', 'computer', 'science', 'development']
    
    # ලැයිස්තුවෙන් අහඹු ලෙස වචනයක් තෝරා ගැනීම
    secret_word = random.choice(words)
    guessed_letters = []
    attempts = 6 # ලබා දෙන උපරිම අවස්ථා ගණන

    print("=== Word Guessing Game (Hangman) ===")
    print("පරිගණකය විසින් වචනයක් තෝරාගෙන ඇත. එය අනුමාන කරන්න!")

    while attempts > 0:
        # වචනයේ තත්ත්වය පෙන්වීම (උදා: p _ t h _ n)
        display_word = ""
        for letter in secret_word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nවචනය: " + display_word.strip())
        print(f"ඉතිරිව ඇති අවස්ථා ගණන: {attempts}")
        
        # සියලුම අකුරු නිවැරදිව අනුමාන කර ඇත්නම්
        if "_" not in display_word:
            print("\n🎉 සුභ පැතුම්! ඔබ වචනය නිවැරදිව අනුමාන කළා: " + secret_word)
            break

        # පරිශීලකයාගෙන් අකුරක් ලබා ගැනීම
        guess = input("අකුරක් ඇතුළත් කරන්න: ").lower()

        # Input එක නිවැරදිදැයි පරීක්ෂා කිරීම
        if len(guess) != 1 or not guess.isalpha():
            print("කරුණාකර එක් අකුරක් පමණක් ඇතුළත් කරන්න.")
            continue
        
        if guess in guessed_letters:
            print("ඔබ මෙම අකුර කලින් ඇතුළත් කර ඇත. වෙනත් අකුරක් උත්සාහ කරන්න.")
            continue

        guessed_letters.append(guess)

        # අකුර වචනය තුළ තිබේදැයි පරීක්ෂා කිරීම
        if guess in secret_word:
            print("✔ නිවැරදි අකුරක්!")
        else:
            print("❌ වැරදි අකුරක්!")
            attempts -= 1

    if attempts == 0:
        print("\n💀 ක්‍රීඩාව අවසන්! ඔබ පරාජය වුණා.")
        print("නිවැරදි වචනය වූයේ: " + secret_word)

# ක්‍රීඩාව ආරම්භ කිරීම
if __name__ == "__main__":
    play_hangman()