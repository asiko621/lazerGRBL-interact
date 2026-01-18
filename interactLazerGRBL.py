import pyautogui as p
import subprocess #open file paths
import time

class lazerJob:
    def __init__(self):  #Constructor
        self.filePath = "" 
        self.intList = [] #binary items in list allow for easier loops later on       
        for x in range(25):
            self.intList.append(0)
        '''
        0 self.imageSizeX
        1 self.imageSizeY = 0
        2 self.Resize = 0
        self.brightness = 0
        self.contrast = 0
        self.white_clip = 0
        self.blackAndWhite = 0
        self.conversionType = 0
        self.Spot_Removal = 0
        self.Smoothing = 0
        self.Optimize = 0
        self.Downsampling = 0
        self.Adaptive_Quality = 0
        self.Optimize_Travel = 0
        self.Filling = 0
        self.Filling_Quality = 0
        self.Border_Speed = 0
        self.Filling_Speed = 0
        self.Lazer_Mode = 0
        self.S_Min = 0
        self.S_Max = 0
        self.Size_Width = 0
        self.Size_Height = 0
        self.Offset_X = 0
        self.Offset_Y = 0
        '''
    

#Variables
path_to_lazerGRBL = "C:\Program Files (x86)\LaserGRBL\LaserGRBL.exe"
path_to_lazerJobs = "C://Users//chubb\OneDrive//Desktop//Automated lazerGRBL//lazerJobs.txt"
list_of_lazerJobs = []
p.FAILSAFE = False


def slide(xValStart, xValEnd, yVal):
    p.moveTo(xValStart,yVal)
    p.mouseDown()
    time.sleep(0.1)
    p.moveTo(xValEnd,yVal)
    p.mouseUp()

def slider(xVal,yVal, increment, valueEntered):
    p.moveTo(xVal,yVal)
    p.click()
    time.sleep(0.3)

    #go all the way to the left of the slider
    for i in range(120):
        p.press('left')
        time.sleep(0.005)
    
    #go to desired value toward the right
    for i in range(int(float(valueEntered)/float(increment))):
        p.press('right')
        time.sleep(0.01)   
    
def clickHere(xVal, yVal):

    p.moveTo(xVal, yVal, duration=0.1)  # Short visible move
    p.mouseDown(button='left')    # Press
    p.mouseUp(button='left')  

def enterValue(xVal, yVal, valueEntered):
    clickHere(xVal,yVal)
    time.sleep(0.5)
    for i in range(5):
        p.press('backspace')
    p.typewrite(str(valueEntered))

def dropDownMenu(xVal, yVal, optionNum):
    clickHere(xVal,yVal)

    #goes up to top of drop down menu assuming the list is no more than 10 items
    for i in range(20):
        p.press('up')
        time.sleep(0.3)

    for i in range(int(optionNum)):
        p.press('down')
        time.sleep(0.3)

    
    p.press('enter')



def assignJob(crrntLazerJob):
    

    #click file, then click open file
    clickHere(116,36)
    clickHere(114,60)

    #Enter image file path
    #p.typewrite(crrntLazerJob.filePath)
    time.sleep(1)
    p.press('enter')

    #slide screen to half size
    slide(962,1919,163)
    time.sleep(0.5)
    clickHere(1624,428)




    #Resize
    dropDownMenu(1141,81,int(crrntLazerJob.intList[3]))

    #Brightness
    slider(1156,112,1,crrntLazerJob.intList[4])
    #Contrast
    slider(1154,140,1,crrntLazerJob.intList[5])
    #White Clip
    slider(1144,170,1,crrntLazerJob.intList[6])

    #B&W
    if(crrntLazerJob.intList[7] != 0):
        clickHere(983,197)
    
    #CONVERSION TYPE


    #Spot Removal
    enterValue(1124,419,crrntLazerJob.intList[9])

    #Smoothing 
    enterValue(1124,449,crrntLazerJob.intList[10])

    #Optimize
    enterValue(1124,479,crrntLazerJob.intList[11])

    #Downsampling
    enterValue(1124,509,crrntLazerJob.intList[12])

    #Adaptive Quality
    if(crrntLazerJob.intList[13] != 0):
        clickHere(1093,541)
    
    #Optimize Travel
    if(crrntLazerJob.intList[14] != 0):
        clickHere(1093,567)
    
    #Filling
    dropDownMenu(1151,601,crrntLazerJob.intList[15])

    #Filling Quality
    enterValue(1131,627,crrntLazerJob.intList[16])

    #Click "Next"
    clickHere(1892,997)

    #Border speed
    enterValue(1418,377,crrntLazerJob.intList[17])

    #Filling Speed
    enterValue(1418,400,crrntLazerJob.intList[18])

    #Lazer Mode
    dropDownMenu(1446,454,crrntLazerJob.intList[19])

    #S_Min
    enterValue(1400,490,crrntLazerJob.intList[20])

    #S_Max
    enterValue(1418,516,crrntLazerJob.intList[21])

    #Width
    enterValue(1400,626,crrntLazerJob.intList[22])

    #Height
    enterValue(1500,626,crrntLazerJob.intList[23])

    #X Offset
    enterValue(1400,646,crrntLazerJob.intList[24])
    
    #Y Offset 
    enterValue(1500,637,crrntLazerJob.intList[25])

    #click Center button
    clickHere(1536,650)


#Read in lazerJob's from .txt file
#"with" autocloses file
with open(path_to_lazerJobs, 'r') as lazer_jobs_file:
    lazer_File_Lines = lazer_jobs_file.readlines() #all lines as list

print(lazer_File_Lines)

#loop through all the lines in .txt file and assign them to lazer jobs
lineNum = 0
jobNum = 0

# assume accurate data
while(lazer_File_Lines[lineNum] != "LAST JOB"):
    print("HERE")
    # set file path to first line
    list_of_lazerJobs.append(lazerJob())
    list_of_lazerJobs[jobNum].filePath = lazer_File_Lines[lineNum * (jobNum + 1)]
    lineNum += 1

    # set all int list values in the job
    for x in range(25):
        list_of_lazerJobs[jobNum].intList[x] = lazer_File_Lines[lineNum]
        lineNum += 1
   
    #next job
    jobNum  += 1

#open lazerGRBL in fullscreen
subprocess.Popen(path_to_lazerGRBL)
time.sleep(6)
p.hotkey('win', 'up')
time.sleep(0.5)


assignJob(list_of_lazerJobs[0])





