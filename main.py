secret=27
max_attempts=5
count=0
guess=0

print("=" * 42)
print("🎮 NUMBER GUESSING GAME")
print("=" * 42)
print("I have a secret number between 1 and 50.")
print("You have five attempts to guess it.")
print("After each wrong guess I will give you a hint.")
print()

while count < max_attempts and guess != secret:
    guess=int(input("Your Guess: "))
    count= count + 1
    if guess==secret:
        print()
        print("🎉 Correct! You gussed it in", count, "attempt(s)!")
        print("Well done - you are a number wizard! 🧙‍♂️")
    else:
        if guess > secret:
            diff= guess - secret
        else:
            diff=secret - guess
        if diff >=20:
            print("🧊 Ice Cold! You are very far away.")
        elif diff>=10:
            print("🥶 Cold. Still quite a distace to go.")



        
        elif diff >= 5:
            print("🌡️ Warm! Getting closer...")
        else:
            print("🔥 Hot! Almost there!")

        # ---------- PART 4: lives left ----------
        remaining = max_attempts - count
        if remaining > 0:
            print("Lives left: ", end="")
            for i in range(remaining):
                print("❤️ ", end="")
            print()
            print()

# ---------- PART 4: game over ----------
if guess != secret:
    print("=" * 42)
    print("💀 Game over! You used all 5 attempts.")
    print("   The secret number was:", secret)
    print("=" * 42)
