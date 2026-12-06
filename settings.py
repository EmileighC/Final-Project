# Contains our settings and more "aesthetics" but also functionality for things especially UI
import pygame
import sys
import os
import modules.MainMenu as MainMenu
import modules.PlayGame as PlayGame
import modules.Preferences as Preferences

# Suppress stderr
sys.stderr = open(os.devnull, 'w') 

# Ensuring that the required files exist
os.makedirs('data', exist_ok=True)
with open('data/path.txt', 'a'):
    pass
if not os.path.isfile('data/LeastTimes.txt'):
    with open('data/LeastTimes.txt', 'w') as f:
        f.write("1000\n1000\n1000")

# Initializing Pygame
pygame.init()
pygame.mixer.init()


# Defining a Quit function, which quits the pygame
def Quit():
    pygame.quit()
    sys.exit()


# For Loading a ScaledImage easily
def LoadScaledImage(image_path: str, scaling_factor: float = 1.0, scaling_dim: tuple = (0, 0)):
    image = pygame.image.load(image_path)
    if scaling_dim != (0, 0):
        resized_image = pygame.transform.scale(image, scaling_dim)
    elif scaling_factor != 1:
        new_width = int(image.get_width() * scaling_factor)
        new_height = int(image.get_height() * scaling_factor)
        resized_image = pygame.transform.scale(image, (new_width, new_height))
    else:
        resized_image = image
    return resized_image


# DIMENSIONS
WINDOW_DIM = (1440, 810)  # Three-Fourths of the most common screen resolution: 1920 * 1080
# Clock
clock = pygame.time.Clock()
# General Key delay
KeyDelay = 0.1
# General Button delay
ButtonDelay = 0.1
# Back Button - General
BackButtonBackground = LoadScaledImage("media/images/Buttons/MainMenuButton.png", scaling_dim=(300, 100))
BackButtonPos = ((WINDOW_DIM[0] / 2), (WINDOW_DIM[1] * 3 / 4)) # og 5/6
BackButtonDelay = 0.5

# Sounds
ButtonSound = pygame.mixer.Sound("media/sounds/MouseClick.mp3")

SoundControlButtonImageOn = LoadScaledImage("media/images/Buttons/MusicOn.png", scaling_dim=(100, 100))
SoundControlButtonImageOff = LoadScaledImage("media/images/Buttons/MusicOff.png", scaling_dim=(100, 100))

# Intro
IntroTime = 3
PygameLogo = LoadScaledImage("media/images/Logos/TitleText.png", scaling_factor=(1 / 3))
PygameLogoPosition = ((WINDOW_DIM[0] / 2), (WINDOW_DIM[1] / 2) - 100)

IntroFontSize = 70
MazeHeadingFont = pygame.font.Font("media/fonts/HexoriaRegular-BLKMw.ttf", IntroFontSize)
IntroMazeText = MazeHeadingFont.render("A Maze...", True, 'White')

IntroLoadingBarBackground = LoadScaledImage("media/images/IntroLoadingBar/IntroLoadingBarBackground.png",
                                            scaling_dim=(500, 50))

# Main Menu

#    Music
IntroMusicAddress = "media/sounds/BlackCatCafe.mp3"

#    Background
MainMenuBackground = [LoadScaledImage(f"media/videos/MainMenuBackgroundDimmed/frame{i}.png", scaling_dim=WINDOW_DIM) for
                      i in range(10)]
MainMenuBackgroundFrameTime = 70

#    Header

#        PYGAME
MainMenuHeaderLogo = LoadScaledImage("media/images/Logos/TitleText.png", scaling_factor=(1 / 5))
MainMenuHeaderLogoPosition = ((WINDOW_DIM[0] / 2), (WINDOW_DIM[1] / 10))
MainMenuHeaderMaze = MazeHeadingFont.render("Maze", True, 'White')

#        MAZE
MainMenuMazeFontSize = 75
MainMenuMazeFont = pygame.font.Font("media/fonts/HexoriaRegular-BLKMw.ttf", MainMenuMazeFontSize)
MainMenuMazeText = MainMenuMazeFont.render("A Maze..", True, "White")

#    Buttons
MMButtonsImage = LoadScaledImage("media/images/Buttons/MainMenuButton.png", scaling_dim=(400, 100))
InactiveButtonFontSize = 25
ActiveButtonFontSize = 35
ButtonsFontInactive = pygame.font.Font("media/fonts/HexoriaRegular-BLKMw.ttf", InactiveButtonFontSize)
ButtonsFontActive = pygame.font.Font("media/fonts/HexoriaRegular-BLKMw.ttf", ActiveButtonFontSize)

PlayPos = (WINDOW_DIM[0] / 2, 350)
PreferencesPos = (WINDOW_DIM[0] / 2, 450)
QuitPos = (WINDOW_DIM[0] / 2, 550)

# Game!
GameplayMusicAddress = "media/sounds/BlackCatCafe.mp3"
PlayerName = "MrStark"  # Default Name

SolutionPathFileAddress = "data/path.txt"

GameOverPNG_Address = "media/images/GameOver.png"
GameOverMusicAddress = "media/sounds/GameOverGhost.mp3"


''' PyGame Variables '''

# Pygame Screen
screen = pygame.display.set_mode(WINDOW_DIM)
pygame.display.set_caption("Maze!")

# MAIN MENU
#    Main Menu Buttons
MM_Play = MainMenu.MainMenuButton(screen, "PLAY", ButtonsFontInactive, ButtonsFontActive, MMButtonsImage, PlayPos,
                                  ButtonSound)
MM_Preferences = MainMenu.MainMenuButton(screen, "PREFERENCES", ButtonsFontInactive, ButtonsFontActive, MMButtonsImage,
                                         PreferencesPos, ButtonSound)
MM_Quit = MainMenu.MainMenuButton(screen, "QUIT", ButtonsFontInactive, ButtonsFontActive, MMButtonsImage, QuitPos,
                                  ButtonSound)
#    Main Menu Screen
main_menu = MainMenu.MainMenu(screen, (MM_Play, MM_Preferences, MM_Quit))

# The GAME!!!
PlayerImagesPath = "media/images/Player"
MazeImagesPath = "media/images/MazeBackground"
Game = PlayGame.GamePlay(screen, PlayerName, PlayerImagesPath, MazeImagesPath, SolutionPathFileAddress, GameOverPNG_Address)
#    Game Level Buttons
EasyPos = (WINDOW_DIM[0] / 2, 150)
MediumPos = (WINDOW_DIM[0] / 2, 300)
DifficultPos = (WINDOW_DIM[0] / 2, 450)
GLB_Easy = MainMenu.MainMenuButton(screen, "EASY", ButtonsFontInactive, ButtonsFontActive, MMButtonsImage, EasyPos,
                                   ButtonSound)
GLB_Medium = MainMenu.MainMenuButton(screen, "MEDIUM", ButtonsFontInactive, ButtonsFontActive, MMButtonsImage,
                                     MediumPos, ButtonSound)
GLB_Difficult = MainMenu.MainMenuButton(screen, "DIFFICULT", ButtonsFontInactive, ButtonsFontActive, MMButtonsImage,
                                        DifficultPos, ButtonSound)

GLB_Level_Back = MainMenu.MainMenuButton(screen, "BACK", ButtonsFontInactive, ButtonsFontActive, BackButtonBackground,
                                         BackButtonPos, ButtonSound)

#    Game
GameRightBackground = MainMenuBackground[0].subsurface(pygame.Rect(screen.get_height() + Game.XShift, 0, screen.get_width() - (screen.get_height() + Game.XShift), screen.get_height()))

# Game Over
MainMenuPos = (WINDOW_DIM[0] / 2, 475)
GameOver_Back = MainMenu.MainMenuButton(screen, "MAIN MENU", ButtonsFontInactive, ButtonsFontActive, BackButtonBackground, MainMenuPos, ButtonSound)

#        GameButtons
GameSoundButtonPos = ((screen.get_height() + screen.get_width()) / 2 + Game.XShift / 2, screen.get_height() / 2 + 100)
Game_Sound = MainMenu.MainMenuButton(screen, "", ButtonsFontInactive, ButtonsFontActive, SoundControlButtonImageOn,
                                     GameSoundButtonPos, ButtonSound)

GameBackButtonPos = ((screen.get_height() + screen.get_width()) / 2 + Game.XShift / 2, BackButtonPos[1])
Game_Back = MainMenu.MainMenuButton(screen, "BACK", ButtonsFontInactive, ButtonsFontActive, BackButtonBackground,
                                    GameBackButtonPos, ButtonSound)


GameButtonImage = LoadScaledImage("media/images/Buttons/MainMenuButton.png", scaling_dim=(300, 100))


# Preferences
GamePreferences = Preferences.Preferences(screen)
SoundButtonBackground = LoadScaledImage("media/images/Buttons/MainMenuButton.png", scaling_dim=(450, 100))

GP_MusicText = MainMenu.MainMenuButton(screen, "MUSIC:", ButtonsFontActive, ButtonsFontActive, SoundButtonBackground,
                                       (WINDOW_DIM[0] / 2 - 100, WINDOW_DIM[1] / 2 - 100))

SoundClickTimestamp = 10
GP_Sound = MainMenu.MainMenuButton(screen, "", ButtonsFontInactive, ButtonsFontActive, SoundControlButtonImageOn,
                                   ((WINDOW_DIM[0] / 2 + 300), (WINDOW_DIM[1] / 2 - 100)), ButtonSound)
SoundButtonDelay = 0.3

GP_Back = MainMenu.MainMenuButton(screen, "BACK", ButtonsFontInactive, ButtonsFontActive, BackButtonBackground,
                                  BackButtonPos, ButtonSound)
