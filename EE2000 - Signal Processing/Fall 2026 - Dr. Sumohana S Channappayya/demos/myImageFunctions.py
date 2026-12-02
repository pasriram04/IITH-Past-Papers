# This module contains a set of functions written to support basic image processing
import numpy as np
import matplotlib.pyplot as plt

# Display an image
def displayImage(I, title, map): 
    if('gray' == map):   
        plt.imshow(I, cmap=plt.cm.gray)
    else:
        plt.imshow(I)
    plt.axis('off')
    plt.title(title)
    plt.show()

# Extract a channel from a color image
# This function assumes the channel indexing convention in imread
# Input: Color image I
# Input: Color channel name 'channel'
# Output: Color channel
def extractChannel(I, channel):    
    if ('R'== channel):
        return I[:, :, 0]
    elif('G' == channel):
        return I[:, :, 1]
    elif('B' == channel):
        return I[:, :, 2]
    else:
        print('Unknown channel index')
        return I

# Find the histogram of a gray-scale image
# Input: Gray scale image I
# Input: Number of gray levels K
# Output: K-element histogram vector
def imageHistogram(I, K):
    # Declare and define the histogram variable
    h = np.zeros(K)

    # Vectorize the image
    i = I.flatten()
    
    # Loop over intensities and find count of occurences
    for k in range(K):
        # Find all locations where the intensity in the flattened array i equals k
        kIndices = np.argwhere(i == k)
        # Count the number of such locations
        h[k] = np.size(kIndices)

    # Return the histogram
    return h

# Binarize an image using the specified threshold
# Input: Gray scale image I
# Input: Threshold value threshold
# Output: Binarized image
def binarizeImage(I, threshold):
    # Initialize binary image to zeros
    IBinary = np.zeros(np.shape(I))

    # Find the locations that exceed the threshold
    oneIndices = np.argwhere(I > threshold)

    # Set these locations to 1
    for x in oneIndices:
        IBinary[x[0], x[1]] = 1

    return IBinary

# Extend an image about its boundary
# Input: Binary image I
# Input: x pixels each at the left and right of the image
# Input: y pixels each at the top and bottoms of the image
# Output: Extended image
def extendImage(I, x, y):
    # Find the shape of the I
    ISize = np.shape(I)
    #print(ISize)
    
    # Define the extended image
    IExtended = np.zeros((ISize[0] + 2*x, ISize[1] + 2*y))

    # Now assign the central region of the extended image to the input image
    IExtended[x:x + ISize[0], y:y + ISize[1]] = I

    #print(np.shape(IExtended))
    return IExtended
    #return I

# Dilate an image
# Input: Binary image I
# Input: Window of offsets
# Output: Dilated image
def dilateImage(I, x, y, Window):    
    #print(x, y)
    # First extend image about boundary
    IExtended = extendImage(I, x, y)
    windowedSet = np.zeros(np.shape(Window)[0])
    #print(windowedSet)
    ISize = np.shape(I)
    IDilated = np.zeros((ISize[0], ISize[1]))
    #print(ISize)
    for i in range(x,x+ISize[0]):
        for j in range(y,y+ISize[1]):
            idx = 0
            for w in Window:
                #print(idx, i, j, w)
                windowedX = i + w[0]
                windowedY = j + w[1]
                #print(idx, i, j, w)
                windowedSet[idx] = IExtended[windowedX, windowedY]
                idx += 1
            nonZeroIndices = np.nonzero(windowedSet)
            # Check for at least one 1
            if(np.size(nonZeroIndices) == 0):
                IDilated[i-x,j-y] = 0
            else:
                IDilated[i-x,j-y] = 1    
    # Return the dilated image        
    return IDilated

# Erode an image
# Input: Binary image I
# Input: Window of offsets
# Output: Eroded image
def erodeImage(I, x, y, Window):    
    #print(x, y)
    # First extend image about boundary
    IExtended = extendImage(I, x, y)
    windowedSet = np.zeros(np.shape(Window)[0])
    #print(windowedSet)
    ISize = np.shape(I)
    IEroded = np.zeros((ISize[0], ISize[1]))
    #print(ISize)
    for i in range(x,x+ISize[0]):
        for j in range(y,y+ISize[1]):
            idx = 0
            for w in Window:
                #print(idx, i, j, w)
                windowedX = i + w[0]
                windowedY = j + w[1]
                #print(idx, i, j, w)
                windowedSet[idx] = IExtended[windowedX, windowedY]
                idx += 1
            nonZeroIndices = np.nonzero(windowedSet)
            # Check for all ones
            if(np.size(nonZeroIndices) != np.shape(Window)[0]):
                IEroded[i-x,j-y] = 0
            else:
                IEroded[i-x,j-y] = 1    
            
    return IEroded


# Majority filter a binary image
# Input: Binary image I
# Input: Window of offsets
# Output: Majority filtered image
def majorityFilterImage(I, x, y, Window):    
    #print(x, y)
    # First extend image about boundary
    IExtended = extendImage(I, x, y)
    windowedSet = np.zeros(np.shape(Window)[0])
    #print(windowedSet)
    ISize = np.shape(I)
    IMaj = np.zeros((ISize[0], ISize[1]))
    #print(ISize)
    for i in range(x,x+ISize[0]):
        for j in range(y,y+ISize[1]):
            idx = 0
            for w in Window:
                #print(idx, i, j, w)
                windowedX = i + w[0]
                windowedY = j + w[1]
                #print(idx, i, j, w)
                windowedSet[idx] = IExtended[windowedX, windowedY]
                idx += 1
            nonZeroIndices = np.nonzero(windowedSet)
            # Apply the majority rule
            if(np.size(nonZeroIndices) > (int)(np.shape(Window)[0]-1)/2):
                IMaj[i-x,j-y] = 1
            else:
                IMaj[i-x,j-y] = 0    
            
    return IMaj

# OPEN a binary image
# This is implemented by first eroding an image followed by dilating it
# Input: Binary image I
# Input: Window of offsets
# Output: OPENed image
def openImage(I, x, y, Window):
    erodedImage = erodeImage(I, x, y, Window)
    openedImage = dilateImage(erodedImage, x, y, Window)
    return openedImage

# CLOSE a binary image
# This is implemented by first dilating an image followed by eroding it
# This is implemented by first eroding an image followed by dilating it
# Input: Binary image I
# Input: Window of offsets
# Output: CLOSEd image
def closeImage(I, x, y, Window):
    dilatedImage = dilateImage(I, x, y, Window)
    closedImage = erodeImage(dilatedImage, x, y, Window)
    return closedImage

# Full scale contrast stretch (FSCS) an image
# Assume 8-bit images
# Input: I
# Window of offsets
# Output: FSCS of I
def FSCSImage(I):
    # Vectorize the image
    i = I.flatten()

    B = 8
    K = np.power(2, B)

    # Find the max and min value of i
    A = np.min(i)
    if (-np.inf == A):
        A = 0
    
    B = np.max(i)
    if(np.inf == B):
        B = (K-1)

    # Find the scale factor P and addtive term L
    P = (K - 1)/(B - A)
    L = -A*P

    # Now apply FSCS
    IFSCS = (P*I + L)
    IFSCSInt = IFSCS.astype(int)
    iFSCS = IFSCSInt.flatten()

    # Find the max and min value of h
    AFSCS = np.min(iFSCS)
    BFSCS = np.max(iFSCS)
    print('Minimum intensity before/after FSCS: ',A, AFSCS, 'maximum intensity before/after FSCS:',B, BFSCS)

    return IFSCS.astype(int)

# Histogram equalize an image
def histogramEqualizeImage(I):
    # Vectorize the image
    i = I.flatten()

    # Let's compute the histogram of an image
    # Number of bits
    Bits = 8
    # Number of intensity levels
    K = np.power(2, Bits)

    # Compute the histogram
    h = imageHistogram(I, K)

    # Normalize histogram
    p = h/np.size(i)
    P = p

    # Find the CDF of the image
    for k in range(K):
        if(k > 0):
            P[k] = p[k] + P[k-1]
    
    
    # Find the shape of the I
    ISize = np.shape(I)
    flattenedImage = np.zeros(ISize)
    
    for x in range(ISize[0]):
        for y in range(ISize[1]):
            currentPixel = I[x,y]
            flattenedImage[x,y] = P[currentPixel]

    return FSCSImage(flattenedImage)

# Function that returns the centered DFT of an image
def centeredDFT(I, shape):
    IModulated = modulatedImage(I)

    # Now compute its 2D DFT
    ITildeCentered = np.fft.fft2(IModulated, shape)

    return ITildeCentered

# Function that returns the centered DFT of an image
def modulatedImage(I):
    IModulated = np.zeros(I.shape)

    for i in range(I.shape[0]):
        for j in range(I.shape[1]):
            IModulated[i, j] = np.power(-1, (i + j))*I[i, j]

    return IModulated

