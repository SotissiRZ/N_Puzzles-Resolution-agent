
import numpy as np # type: ignore
import pygame # type: ignore
import sys
import random
from pygame.locals import * # type: ignore
from copy import deepcopy
from operator import itemgetter
from Heuristic import Heuristic
from Board import Board
import tkinter.messagebox as pop


class GUI:
    # Create the constants (go ahead and experiment with different values)
    # BoardData is a class for datastructure of the board which all data is stored in it and retreved from it \\Kamel

    BoardData = Board()

    def __init__(self):
        self.solution = list()
        self.Space = {}
        self.Fronte = list()
        self.key = 0
        self.counter = 0
        self.Goal = self.BoardData.getBoard()
        self.CloseList = list()
        self.allMoves = list()
        self.solved = False

    WINDOWWIDTH = 740
    WINDOWHEIGHT = 480
    XMARGIN = int(
        (WINDOWWIDTH - (BoardData.getTILESIZE() * BoardData.getBOARDERSIZE() + (BoardData.getBOARDERSIZE() - 1))) / 2)
    YMARGIN = int(
        (WINDOWHEIGHT - (BoardData.getTILESIZE() * BoardData.getBOARDERSIZE() + (BoardData.getBOARDERSIZE() - 1))) / 2)
    FPS = 60
    BLANK = None

    #                 R    G    B
    BLACK = (0, 0, 0)
    WHITE = (255, 255, 255)

    DARKTURQUOISE = (128, 128, 128)
    GREEN = (0, 0, 0)

    BGCOLOR = DARKTURQUOISE
    TILECOLOR = GREEN
    TEXTCOLOR = WHITE
    BORDERCOLOR = WHITE
    BASICFONTSIZE = 20

    BUTTONCOLOR = WHITE
    BUTTONTEXTCOLOR = BLACK
    MESSAGECOLOR = WHITE

    UP = 'up'
    DOWN = 'down'
    LEFT = 'left'
    RIGHT = 'right'

    def main(self):
        global FPSCLOCK, DISPLAYSURF, BASICFONT, RESET_SURF, RESET_RECT, NEW_SURF, NEW_RECT, SOLVE_SURF, SOLVE_RECT, S3_SURF, S3_RECT, S4_SURF, S4_RECT, S5_SURF, S5_RECT, Manhattan_SURF, Manhattan_RECT, counterTextSURF, counterTextRECT, counterSURF, counterRECT, resizeable

        resizeable = True  # variable to check wither the puzzle size is chosen or not to disaple updating it while working
        msg = ''
        pygame.init()
        FPSCLOCK = pygame.time.Clock()
        DISPLAYSURF = pygame.display.set_mode(
            (self.WINDOWWIDTH, self.WINDOWHEIGHT))
        pygame.display.set_caption('N-Puzzle')
        BASICFONT = pygame.font.Font('freesansbold.ttf', self.BASICFONTSIZE)

        # Store the option buttons and their rectangles in OPTIONS.
        NEW_SURF, NEW_RECT = self.makeText(
            'New Game', self.TEXTCOLOR, self.TILECOLOR, self.WINDOWWIDTH - 120, self.WINDOWHEIGHT - 60)
        SOLVE_SURF, SOLVE_RECT = self.makeText(
            'Solve', self.TEXTCOLOR, self.TILECOLOR, self.WINDOWWIDTH - 120, self.WINDOWHEIGHT - 30)
        
        counterTextSURF, counterTextRECT = self.makeText(
            "Number of Moves", self.MESSAGECOLOR, self.BGCOLOR, 5, 30)
        
        
        counterSURF, counterRECT = self.makeText(
            str(self.counter), self.MESSAGECOLOR, self.BGCOLOR, 190, 30)

        mainBoard = deepcopy(self.Goal)
        self.drawBoard(mainBoard, msg)  # Draw starting board as goal board

        # a solved board is the same as the board in a start state.
        SOLVEDBOARD = deepcopy(mainBoard)

        while True:  # main game loop
            slideTo = None  # the direction, if any, a tile should slide
            if mainBoard == SOLVEDBOARD and not resizeable:
                msg = 'Solved!'
                self.BoardData.resetMovCounter()                        #1 last one added to reset

            self.checkForQuit()
            for event in pygame.event.get():  # event handling loop
                
                if event.type == MOUSEBUTTONUP:
                    spotx, spoty = self.getSpotClicked(
                        event.pos[0], event.pos[1])

                    if (spotx, spoty) == (None, None):
                        # check if the user clicked on an option button
                        # Determine which button was clicked \\Kamel

                        # if Manhattan_RECT.collidepoint(event.pos):
                            
                        #     self.drawBoard(mainBoard, "Solution Path Found using Manhattan press solve")
                        if NEW_RECT.collidepoint(event.pos):
                            mainBoard = self.generateNewPuzzle(
                                random.randint(15,20))  # clicked on New Game button
                            self.drawBoard(
                                mainBoard, "Choose heuristic to solve the puzzle using it")   
                        if SOLVE_RECT.collidepoint(event.pos):
                            self.creatSearchSpace(mainBoard, Heuristic().Manhattan)
                            resizeable = False
                            self.solved = True
                            solutionpath = self.BoardData.getSolution()
                            self.applysolution(mainBoard, solutionpath)
                            # print(solutionpath)                                             #1 up up
                            # print(self.Space)                                               #1 all over space



                            # print(self.Space.items())  

                                                # Ouvrir le fichier en mode écriture
                    



                            self.drawBoard(mainBoard, "solved")
                            solutionpath = list()
                            self.Fronte = list()
                            self.key = 0
                            self.CloseList = list()
                            self.Space = {}
                            resizeable = True
                            self.solved = False
                    else:
                        # check if the clicked tile was next to the blank spot
                        blankx, blanky = self.getBlankPosition(mainBoard)
                        if spotx == blankx + 1 and spoty == blanky:
                            slideTo = self.LEFT
                        elif spotx == blankx - 1 and spoty == blanky:
                            slideTo = self.RIGHT
                        elif spotx == blankx and spoty == blanky + 1:
                            slideTo = self.UP
                        elif spotx == blankx and spoty == blanky - 1:
                            slideTo = self.DOWN
            if slideTo:
                # show slide on screen
                self.slideAnimation(mainBoard, slideTo, msg, 10)
                self.makeMove(mainBoard, slideTo)
            pygame.display.update()
            FPSCLOCK.tick(self.FPS)
        

    def clearall(self):
        self.BoardData.clearSolution()
        self.solution.clear()
        self.Fronte = list()
        self.key = 0
        self.CloseList = list()
        self.Space = {}

    def terminate(self):
        pygame.quit()
        sys.exit()

    def checkForQuit(self):
        for event in pygame.event.get(QUIT):  # get all the QUIT events
            self.terminate()  # terminate if any QUIT events are present
        for event in pygame.event.get(KEYUP):  # get all the KEYUP events
            if event.key == K_ESCAPE:
                self.terminate()  # terminate if the KEYUP event was for the Esc key
            pygame.event.post(event)  # put the other KEYUP event objects back

    # Return the x and y of board coordinates of the blank space.
    def getBlankPosition(self, board):
        n = self.BoardData.getBOARDERSIZE()
        for x in range(n):
            for y in range(n):
                if board[x][y] == self.BLANK:
                    return (x, y)

    def makeMove(self, board, move):
        global counterSURF, counterRECT
        
        blankx, blanky = self.getBlankPosition(board)
        if move == self.UP:
            if self.solved:
                self.counter += 1
            board[blankx][blanky], board[blankx][blanky +
                                                 1] = board[blankx][blanky + 1], board[blankx][blanky]
        elif move == self.DOWN:
            if self.solved:
                self.counter += 1
            board[blankx][blanky], board[blankx][blanky -
                                                 1] = board[blankx][blanky - 1], board[blankx][blanky]
        elif move == self.LEFT:
            if self.solved:
                self.counter += 1
            board[blankx][blanky], board[blankx +
                                         1][blanky] = board[blankx + 1][blanky], board[blankx][blanky]
        elif move == self.RIGHT:
            if self.solved:
                self.counter += 1
            board[blankx][blanky], board[blankx -
                                         1][blanky] = board[blankx - 1][blanky], board[blankx][blanky]
        return board

    def isValidMove(self, board, move):
        blankx, blanky = self.getBlankPosition(board)
        if move == self.UP:
            return blanky != len(board[0]) - 1
        elif move == self.DOWN:
            return blanky != 0
        elif move == self.LEFT:
            return blankx != len(board) - 1
        elif move == self.RIGHT:
            return blankx != 0


    def getLeftTopOfTile(self, tileX, tileY):
        left = self.XMARGIN + \
            (tileX * self.BoardData.getTILESIZE()) + (tileX - 1)
        top = self.YMARGIN + \
            (tileY * self.BoardData.getTILESIZE()) + (tileY - 1)
        return (left, top)

    def getSpotClicked(self, x, y):
        # from the x & y pixel coordinates, get the x & y board coordinates
        for tileX in range(self.BoardData.getBOARDERSIZE()):
            for tileY in range(self.BoardData.getBOARDERSIZE()):
                left, top = self.getLeftTopOfTile(tileX, tileY)
                tileRect = pygame.Rect(
                    left, top, self.BoardData.getTILESIZE(), self.BoardData.getTILESIZE())
                if tileRect.collidepoint(x, y):
                    return (tileX, tileY)
        return (None, None)

    def drawTile(self, tilex, tiley, number, adjx=0, adjy=0):
        # draw a tile at board coordinates tilex and tiley, optionally a few
        # pixels over (determined by adjx and adjy)
        left, top = self.getLeftTopOfTile(tilex, tiley)
        pygame.draw.rect(DISPLAYSURF, self.TILECOLOR,
                         (left + adjx, top + adjy, self.BoardData.getTILESIZE(), self.BoardData.getTILESIZE()))
        textSurf = BASICFONT.render(str(number), True, self.TEXTCOLOR)
        textRect = textSurf.get_rect()
        textRect.center = left + int(self.BoardData.getTILESIZE() / 2) + adjx, top + int(
            self.BoardData.getTILESIZE() / 2) + adjy
        DISPLAYSURF.blit(textSurf, textRect)

    def makeText(self, text, color, bgcolor, top, left):
        # create the Surface and Rect objects for some text.
        textSurf = BASICFONT.render(text, True, color, bgcolor)
        textRect = textSurf.get_rect()
        textRect.topleft = (top, left)
        return (textSurf, textRect)

    def drawBoard(self, board, message):
        DISPLAYSURF.fill(self.BGCOLOR)
        if message:
            textSurf, textRect = self.makeText(
                message, self.MESSAGECOLOR, self.BGCOLOR, 5, 5)
            DISPLAYSURF.blit(textSurf, textRect)

        for tilex in range(self.BoardData.getBOARDERSIZE()):
            for tiley in range(self.BoardData.getBOARDERSIZE()):
                if board[tilex][tiley]:
                    self.drawTile(tilex, tiley, board[tilex][tiley])

        # Draw the board border (Blue line around the tiles) \\Kamel
        left, top = self.getLeftTopOfTile(0, 0)
        width = 250
        height = 250
        pygame.draw.rect(DISPLAYSURF, self.BORDERCOLOR,
                         (left - 5, top - 5, width + 11, height + 11), 4)
        DISPLAYSURF.blit(NEW_SURF, NEW_RECT)
        DISPLAYSURF.blit(SOLVE_SURF, SOLVE_RECT)

        DISPLAYSURF.blit(counterTextSURF, counterTextRECT)
        counterSURF, counterRECT = self.makeText(
            str(self.BoardData.getMovCounter()), self.MESSAGECOLOR, self.BGCOLOR, 190, 30)
        DISPLAYSURF.blit(counterSURF, counterRECT)

    def slideAnimation(self, board, direction, message, animationSpeed):
        # Note: This function does not check if the move is valid.

        blankx, blanky = self.getBlankPosition(board)
        if direction == self.UP:
            movex = blankx
            movey = blanky + 1
        elif direction == self.DOWN:
            movex = blankx
            movey = blanky - 1
        elif direction == self.LEFT:
            movex = blankx + 1
            movey = blanky
        elif direction == self.RIGHT:
            movex = blankx - 1
            movey = blanky

        # prepare the base surface
        self.drawBoard(board, message)
        baseSurf = DISPLAYSURF.copy()
        # draw a blank space over the moving tile on the baseSurf Surface.
        moveLeft, moveTop = self.getLeftTopOfTile(movex, movey)
        pygame.draw.rect(baseSurf, self.BGCOLOR,
                         (moveLeft, moveTop, self.BoardData.getTILESIZE(), self.BoardData.getTILESIZE()))

        for i in range(0, self.BoardData.getTILESIZE(), animationSpeed):
            # animate the tile sliding over
            self.checkForQuit()
            DISPLAYSURF.blit(baseSurf, (0, 0))
            if direction == self.UP:
                self.drawTile(movex, movey, board[movex][movey], 0, -i)
            if direction == self.DOWN:
                self.drawTile(movex, movey, board[movex][movey], 0, i)
            if direction == self.LEFT:
                self.drawTile(movex, movey, board[movex][movey], -i, 0)
            if direction == self.RIGHT:
                self.drawTile(movex, movey, board[movex][movey], i, 0)

            pygame.display.update()
            DISPLAYSURF.blit(counterTextSURF, counterTextRECT)
            counterSURF, counterRECT = self.makeText(str(self.BoardData.getMovCounter()), self.MESSAGECOLOR,
                                                     self.BGCOLOR, 190, 30)
            DISPLAYSURF.blit(counterSURF, counterRECT)
            FPSCLOCK.tick(self.FPS)

    def generateNewPuzzle(self, numSlides):
        # From a starting configuration, make numSlides number of moves (and
        # animate these moves).
        self.BoardData.resetMovCounter()
        board = deepcopy(self.BoardData.getBoard())
        self.drawBoard(board, '')
        pygame.display.update()
        pygame.time.wait(500)  # pause 500 milliseconds for effect
        lastMove = None
        for i in range(numSlides):
            move = self.getRandomMove(board, lastMove)
            self.slideAnimation(board, move, 'Generating new puzzle...', animationSpeed=int(
                self.BoardData.getTILESIZE() / 3))
            self.makeMove(board, move)
            lastMove = move
        return board

    def applysolution(self, board, moves):
        for move in moves:
            if self.isValidMove(board, move):
                self.BoardData.incMovCounter()
                self.slideAnimation(board, move, 'solving...', animationSpeed=int(
                    self.BoardData.getTILESIZE() / 2))
                self.makeMove(board, move)

    def creatSearchSpace(self, state, heuristicF, parent=-1, lastmove=None):
        solutionfound = False

        

        while not solutionfound:

            #1 Processor is working in the background
    
            # print("Chemin vers solution : "+str(parent)+' : '+str(self.Space.get(parent)))     ############# Hada kay3tik chemin 
            # --> txt 
            # Open the file in write mode
            # with open(f'.\graphe_BeFS\Chemin_Optimale.txt', 'w') as file:
            #     # Redirect print to the file
            #     print("Chemin vers solution : "+str(parent)+' : '+str(self.Space.get(parent)), file=file)
            

            #1 conf actuelle = conf final
            if state == self.Goal:
                self.Space.update(
                    {-2 : [deepcopy(state), heuristicF(state), lastmove, parent]})
                self.BoardData.setSearchSpace(self.Space)
                solutionfound = True

            #1 conf actuelle = conf final
            else:
                if self.key == 0:

                    self.Space.update(
                        {self.key: [deepcopy(state), heuristicF(state), lastmove, parent]})
                    parent = self.key
                    self.key += 1

                self.CloseList.append(state)
                # possiblestates is a list of [boardstate, lastmove]

                possiblestates = self.nextstate(state, lastmove)
                self.BoardData.resetMovCounter()
                # print(possiblestates)                                   #1 a
                for pstate in possiblestates:
                    if pstate[0] not in self.CloseList:
                        # pstate[0] represent boardstate
                        heuristicvalue = heuristicF(pstate[0])
                        self.Space.update(
                            {self.key: [deepcopy(pstate[0]), heuristicvalue, pstate[1], parent]})
                        self.Fronte.append(
                            [heuristicvalue, self.key, pstate[1]])
                        self.key += 1

                self.Fronte = sorted(
                    self.Fronte, key=itemgetter(0), reverse=True)
                

                NextState = self.Fronte.pop()

                state = self.Space.get(NextState[1])[0]
                parent = NextState[1]
                lastmove = NextState[2]

                # print("-----------------")
                # print(np.array(state).T)                      #1 States
                # print(state)
                # print(parent)
            # Ouvrir le fichier en mode écriture
    #         with open('./graphe_BFS/chemin_de_solution', 'w') as f:
    #             L = [] 
    # # Récupérer l'élément dans Space en fonction du parent
    #             K = self.Space.get(parent)
    
    # # Ajouter des éléments à L
    #             L.extend([np.array(K[0]).T.tolist(), int(K[1]), K[2], K[3]])
    
    # # Écrire le résultat dans le fichier
    #             f.write(f"{str(parent)} : {str(L)}\n")


    def nextstate(self, board, lastMove):
        validMoves = [self.UP, self.DOWN, self.LEFT, self.RIGHT]
        nextstates = []
        # remove moves from the list as they are disqualified
        if lastMove == self.UP or not self.isValidMove(board, self.DOWN):
            validMoves.remove(self.DOWN)
        if lastMove == self.DOWN or not self.isValidMove(board, self.UP):
            validMoves.remove(self.UP)
        if lastMove == self.LEFT or not self.isValidMove(board, self.RIGHT):
            validMoves.remove(self.RIGHT)
        if lastMove == self.RIGHT or not self.isValidMove(board, self.LEFT):
            validMoves.remove(self.LEFT)
        for move in validMoves:
            nextstates.append([self.makeMove(deepcopy(board), move), move])
        return nextstates
    def getRandomMove(self, board, lastMove=None):
        # start with a full list of all four moves
        validMoves = [self.UP, self.DOWN, self.LEFT, self.RIGHT]

        # remove moves from the list as they are disqualified
        if lastMove == self.UP or not self.isValidMove(board, self.DOWN):
            validMoves.remove(self.DOWN)
        if lastMove == self.DOWN or not self.isValidMove(board, self.UP):
            validMoves.remove(self.UP)
        if lastMove == self.LEFT or not self.isValidMove(board, self.RIGHT):
            validMoves.remove(self.RIGHT)
        if lastMove == self.RIGHT or not self.isValidMove(board, self.LEFT):
            validMoves.remove(self.LEFT)
        # return a random move from the list of remaining moves
        return random.choice(validMoves)


if __name__ == '__main__':

    GUI().main()
