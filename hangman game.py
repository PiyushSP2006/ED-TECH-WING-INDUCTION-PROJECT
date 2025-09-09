#IMPORTING REQUIRED LIBRARIES
import pygame
import random

#CHOOSING CORRECT WORD
def choosing(some_list):
    index=random.randint(0,len(some_list)+1)
    word_required=words[index]
    return word_required,len(word_required)
fobj=open("D:\ED - CELL INTRO PROJECT\hangmans\words.txt","r")
words=fobj.read().upper().split(", ")
number_of_guesses=7
word_to_guess,length_of_word=choosing(words)
print(word_to_guess)

#USING PYGAME 
pygame.init()

#LOADING THE IMAGES FOR MAN
image1=pygame.image.load("image 1.jpg")
image2=pygame.image.load("image2.jpeg")
image3=pygame.image.load("image3.jpeg")
image4=pygame.image.load("image4.jpeg")
image5=pygame.image.load("image5.jpeg")
image6=pygame.image.load("image6.jpeg")
image7=pygame.image.load("image7.jpeg")

platform_image=pygame.image.load("execution platform 2.png")

#FUNDAMENTALS
display_screen=pygame.display.set_mode((680,536))
font = pygame.font.SysFont(None, 55)
game_running=True
user_input = ""   # current typed word
game_over = False
result_message = ""

#GIVING THE OPTION TO CLOSE USING RED "X"
while game_running:
    #EVENT LOOP
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
           game_running=False

#lines 43 to 62 are created using chatgpt coz i dont know how to take such input

        if event.type == pygame.KEYDOWN and not game_over:
                if event.key == pygame.K_RETURN:  # submit word
                    if user_input.isalpha():
                        if user_input.upper() == word_to_guess:
                            result_message = "YOU WON! "
                            game_over = True
                        else:
                            number_of_guesses -= 1
                            if number_of_guesses <= 0:
                                result_message = f"YOU LOST! Word was: {word_to_guess}"
                                game_over = True
                    user_input = ""  # reset after enter

                elif event.key == pygame.K_BACKSPACE:
                    user_input = user_input[:-1]
                else:
                    if event.unicode.isalpha():
                        user_input += event.unicode.upper()


    lives_text = font.render(f"Lives left: {number_of_guesses}", True, (245,245,220))
    hint_text = font.render(
        str(word_to_guess[0]) + " _ " * (length_of_word - 2) + str(word_to_guess[-1]),
        True,
        (245,245,220),
    )
    input_text = font.render("Your guessed word: " + user_input, True, (245,245,220))

    display_screen.blit(platform_image,(0,0))

#FOR THE MAN 
    if number_of_guesses==6:
        display_screen.blit(image1,(0,0))
    elif number_of_guesses==5:
        display_screen.blit(image2,(0,0))
    elif number_of_guesses==4:
        display_screen.blit(image3,(0,0))
    elif number_of_guesses==3:
        display_screen.blit(image4,(0,0))
    elif number_of_guesses==2:
        display_screen.blit(image5,(0,0))
    elif number_of_guesses==1:
        display_screen.blit(image6,(0,0))
    elif number_of_guesses==0:
        display_screen.blit(image7,(0,0))
    
    if game_over:
        result_text = font.render(result_message, True, (245,245,220) if "LOST" in result_message else (245,245,220))
        display_screen.blit(result_text, (25, 300))

    #DISPLAYING THINGS
    
    display_screen.blit(lives_text, (25, 100))
    display_screen.blit(hint_text, (25, 170))
    display_screen.blit(input_text, (25, 230))

    pygame.display.update()
    display_screen.fill("white")
    
pygame.quit()
