"""
DSC 20 Project
Name(s): Santiago Cardenas Rey
Partner's Name: Supriyaa Chordia
Partner's PID: A17483488
PID(s):  A17752939
Sources: None
"""

import numpy as np
import os
from PIL import Image

NUM_CHANNELS = 3


# --------------------------------------------------------------------------- #

def img_read_helper(path):
    """
    Creates an RGBImage object from the given image file
    """
    # Open the image in RGB
    img = Image.open(path).convert("RGB")
    # Convert to numpy array and then to a list
    matrix = np.array(img).tolist()
    # Use student's code to create an RGBImage object
    return RGBImage(matrix)


def img_save_helper(path, image):
    """
    Saves the given RGBImage instance to the given path
    """
    # Convert list to numpy array
    img_array = np.array(image.get_pixels())
    # Convert numpy array to PIL Image object
    img = Image.fromarray(img_array.astype(np.uint8))
    # Save the image object to path
    img.save(path)


# --------------------------------------------------------------------------- #

# Part 1: RGB Image #
class RGBImage:
    """
    Represents an image in RGB format
    """

    def __init__(self, pixels):
        """
        Initializes a new RGBImage object

        # Test with non-rectangular list
        >>> pixels = [
        ...              [[255, 255, 255], [255, 255, 255]],
        ...              [[255, 255, 255]]
        ...          ]
        >>> RGBImage(pixels)
        Traceback (most recent call last):
        ...
        TypeError

        # Test instance variables
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img.pixels
        [[[255, 255, 255], [0, 0, 0]]]
        >>> img.num_rows
        1
        >>> img.num_cols
        2
        """
        # YOUR CODE GOES HERE #
        #Checking if pixels is a list that 
        # is not empty through TypeError
        if not isinstance(pixels, list) or len(pixels) == 0:
            raise TypeError
        #Assuring all rows are lists and non-empty
        for row in pixels:
            if not isinstance(row, list) or len(row) == 0:
                raise TypeError
        #Assigning a column amount value
        column_count = len(pixels[0])
        #Securing all rows to be the same length
        for row in pixels:
            if len(row) != column_count:
                raise TypeError
        #Making sure the elements in the rows in pixels 
        # are composed of lists and have 3 values
        for row in pixels:
            for element in row:
                if not isinstance(element, list) or len(element) != 3:
                    raise TypeError
                #Evaluating each value to be an 
                # integer and between 0 and 255
                for value in element:
                    if not isinstance(value, int) or not (0 <= value <= 255):
                        raise ValueError
        #Assigning a value to the number of existing rows
        row_count = len(pixels)
            
        # Raise exceptions here
        self.pixels = pixels
        self.num_rows = row_count
        self.num_cols = column_count

    def size(self):
        """
        Returns the size of the image in (rows, cols) format

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img.size()
        (1, 2)
        """
        # YOUR CODE GOES HERE #
        return (self.num_rows, self.num_cols)
            
    def get_pixels(self):
        """
        Returns a copy of the image pixel array

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img_pixels = img.get_pixels()

        # Check if this is a deep copy
        >>> img_pixels                               # Check the values
        [[[255, 255, 255], [0, 0, 0]]]
        >>> id(pixels) != id(img_pixels)             # Check outer list
        True
        >>> id(pixels[0]) != id(img_pixels[0])       # Check row
        True
        >>> id(pixels[0][0]) != id(img_pixels[0][0]) # Check pixel
        True
        """
        # YOUR CODE GOES HERE #
        return [[[value for value in element] for element in row] for row in self.pixels]

    def copy(self):
        """
        Returns a copy of this RGBImage object

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img_copy = img.copy()

        # Check that this is a new instance
        >>> id(img_copy) != id(img)
        True
        """
        # YOUR CODE GOES HERE #
        new_copy_pixels = self.get_pixels()
        return RGBImage(new_copy_pixels)

    def get_pixel(self, row, col):
        """
        Returns the (R, G, B) value at the given position

        # Make sure to complete __init__ first
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)

        # Test with an invalid index
        >>> img.get_pixel(1, 0)
        Traceback (most recent call last):
        ...
        ValueError

        # Run and check the returned value
        >>> img.get_pixel(0, 0)
        (255, 255, 255)
        """
        # YOUR CODE GOES HERE #
        #Condition for TypeError if values are not integers
        if not isinstance(row, int) or not(col, int): 
            raise TypeError
        #Condition for making sure index value is not out of bounds
        if (col < 0 or row < 0) or (row >= self.num_rows) or (col >= self.num_cols):
            raise ValueError
        #Output
        return tuple(self.pixels[row][col])
        

    def set_pixel(self, row, col, new_color):
        """
        Sets the (R, G, B) value at the given position

        # Make sure to complete _init_ first

        # Test with a non-integer row or column
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img.set_pixel(1, 0.5, (256, 0, 0))
        Traceback (most recent call last):
        ...
        TypeError: row and col values must be integers
    
        # Test with an invalid row or column
        >>> img.set_pixel(1, 0, (256, 0, 0))
        Traceback (most recent call last):
        ...
        ValueError: Rows and columns must be of possible dimensions

        # Test with an invalid new_color tuple
        >>> img.set_pixel(0, 0, (254, 0))
        Traceback (most recent call last):
        ...
        TypeError: Make the length of the tuple new_color is 3

        # Test with a new_color tuple that is out of range
        >>> img.set_pixel(0, 0, (256, 0, 0))
        Traceback (most recent call last):
        ...
        ValueError: Please have each value to be less than 255

        # Check that the R/G/B value with negative is unchanged
        >>> img.set_pixel(0, 0, (-1, 0, 0))
        >>> img.pixels
        [[[255, 0, 0], [0, 0, 0]]]
        
        # Original DOCTESTS HERE BELOW
        
        # Check if the function changes values correctly
        >>> img.pixels = [
        ...              [[255, 4, 55], [4, 2, 63]]
        ...          ]
        >>> img.set_pixel(0, 1, (-1, 5, 0))
        >>> img.pixels
        [[[255, 4, 55], [4, 5, 0]]]
        """
        # YOUR CODE GOES HERE #
        if not isinstance(row, int) or not isinstance(col, int):
            raise TypeError('row and col values must be integers')
        if (col < 0 or row < 0) or (row >= self.num_rows) or (col >= \
            self.num_cols):
            raise ValueError('Rows and columns must be of possible dimensions')
        if not isinstance(new_color, tuple):
            raise TypeError
        if len(new_color) != 3:
            raise TypeError('Make the length of the tuple new_color is 3')
        if not all(isinstance(value, int) for value in new_color):
            raise TypeError
        if not all(value <= 255 for value in new_color):
            raise ValueError('Please have each value to be less than 255')
        
        adjusted_pixel = [old_value if value < 0 else value for value, \
        old_value in zip(list(new_color), self.pixels[row][col])]
        self.pixels[row][col] = adjusted_pixel
        

# Part 2: Image Processing Template Methods #
class ImageProcessingTemplate:
    """
    Contains assorted image processing methods
    Intended to be used as a parent class
    """

    def __init__(self):
        """
        Creates a new ImageProcessingTemplate object

        # Check that the cost was assigned
        >>> img_proc = ImageProcessingTemplate()
        >>> img_proc.cost
        0
        """
        # YOUR CODE GOES HERE #
        #Instructions weirdly stated to just leave 0 on it
        self.cost = 0

    def get_cost(self):
        """
        Returns the current total incurred cost

        # Check that the cost value is returned
        >>> img_proc = ImageProcessingTemplate()
        >>> img_proc.cost = 50 # Manually modify cost
        >>> img_proc.get_cost()
        50
        """
        # YOUR CODE GOES HERE #
        #This is to maintain the instructions of constantly 
        # maintaining the current value of the self.cost
        return self.cost

    def negate(self, image):
        """
        Returns a negated copy of the given image

        # Check if this is returning a new RGBImage instance
        >>> img_proc = ImageProcessingTemplate()
        >>> pixels = [
        ...              [[255, 255, 255], [0, 0, 0]]
        ...          ]
        >>> img = RGBImage(pixels)
        >>> img_negate = img_proc.negate(img)
        >>> id(img) != id(img_negate) # Check for new RGBImage instance
        True

        # The following is a description of how this test works
        # 1 Create a processor
        # 2/3 Read in the input and expected output
        # 4 Modify the input
        # 5 Compare the modified and expected
        # 6 Write the output to file
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()                            # 1
        >>> img = img_read_helper('img/test_image_32x32.png')                 # 2
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_negate.png')  # 3
        >>> img_negate = img_proc.negate(img)                               # 4
        >>> img_negate.pixels == img_exp.pixels # Check negate output       # 5
        True
        >>> img_save_helper('img/out/test_image_32x32_negate.png', img_negate)# 6
        """
        # YOUR CODE GOES HERE #
        #Created a list comprehension to basically invert the value since 
        # there cannot be negatives. Then proceeded to do the 3 for loops in the
        # comprehension but with the final twist of setting image.get_pixels() 
        # because image is the image we are getting and the .get_pixels()
        # creates a deep copy of the pixels in the image. Which we will then
        # negate whilst also having in memory the original copy.
        negated_pixels = [[[255 - value for value in pixel] for pixel in row] for row in image.get_pixels()]
        return RGBImage(negated_pixels)

    def grayscale(self, image):
        """
        Returns a grayscale copy of the given image

        # See negate for info on this test
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_gray.png')
        >>> img_gray = img_proc.grayscale(img)
        >>> img_gray.pixels == img_exp.pixels # Check grayscale output
        True
        >>> img_save_helper('img/out/test_image_32x32_gray.png', img_gray)
        """
        # YOUR CODE GOES HERE #
        #This will return a list of lists and 
        # within second degree list's value 
        # it represents the average value of
        # the original third degree lists
        multipurpose_three = 3
        avg_value = list(map(
            lambda sub_row: list(
                map(
                    lambda sub_element: \
                        [sum(sub_element) // multipurpose_three] * multipurpose_three, sub_row
                    )
                ), image.get_pixels()
            ))
        return RGBImage(avg_value)
        

    def rotate_180(self, image):
        """
        Returns a rotated version of the given image

        # See negate for info on this test
        # You can view the output in the img/out/ directory
        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_rotate.png')
        >>> img_rotate = img_proc.rotate_180(img)
        >>> img_rotate.pixels == img_exp.pixels # Check rotate_180 output
        True
        >>> img_save_helper('img/out/test_image_32x32_rotate.png', img_rotate)
        """
        # YOUR CODE GOES HERE #
        #I want to preface this that I figure 
        # this out by basic linear algebra. 
        # In 180 degree linear transformations matrixes 
        # can be transformed from 
        # [[1, 0], [0, 1]] ---> [[0, -1], [-1, 0]]. 
        # But in images the values cannot go to negative values, 
        # so what you can do is reverse the pixels themselves 
        # and it will show the same effect. So the first function reverses the pixels.
        reversed_rows = list(map(lambda pixel: pixel[::-1], image.get_pixels()))
        #This reverses the rows. I am aware the variable 
        # calling seems controversial so please notify me
        # if you find a better way to organize this.
        reversed_order = list(map(lambda row: row, reversed_rows[::-1]))
        return RGBImage(reversed_order)

    def get_average_brightness(self, image):
        """
        Returns the average brightness for the given image

        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_proc.get_average_brightness(img)
        86
        """
        # YOUR CODE GOES HERE #
        multipurpose_three = 3
        #This is summing the values within the averaged pixle combination 
        # so the output from this line is a singles number
        sum_avg_value = sum(
            sum(
                sum(pixel) // multipurpose_three for pixel in row
                ) for row in image.get_pixels()
            )
        #Then we count the number of pixles by adding the 
        # column conut for each row so basically row times height
        length_of_list = sum(len(row) for row in image.get_pixels())
        return sum_avg_value // length_of_list

    def adjust_brightness(self, image, intensity):
        """
        Returns a new image with adjusted brightness level

        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_adjusted.png')
        >>> img_adjust = img_proc.adjust_brightness(img, 75)
        >>> img_adjust.pixels == img_exp.pixels # Check adjust_brightness
        True
        >>> img_save_helper('img/out/test_image_32x32_adjusted.png', img_adjust)
        """
        # YOUR CODE GOES HERE #
        #First inserting my exceptions
        if not isinstance(intensity, int):
            raise TypeError('Have intensity to be an integer')
        if intensity < -255 or intensity > 255:
            raise ValueError('Please have the intensity to be between -255 and 255')
        #Have a triple iteration to go through a 3D 
        # matrix to add the constant value. 
        # Then it will determine which one is higher 
        # the output or -255 and then which 
        # is smaller the output or 255. This is to
        # keep the bounds in check.
        adjusted_brightness = list(
                map(
                    lambda row: list(
                        map(
                            lambda element: list(
                                map(
                                    lambda pixel: min(
                                        max(
                                            pixel + intensity, -255
                                            ), 255
                                        ),
                                    element
                                )
                            ),
                            row
                        )
                    ),
                    image.get_pixels()
                )
            )        
        
        return RGBImage(adjusted_brightness)

    def blur(self, image):
        """
        Returns a new image with the pixels blurred

        >>> img_proc = ImageProcessingTemplate()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_blur.png')
        >>> img_blur = img_proc.blur(img)
        >>> img_blur.pixels == img_exp.pixels # Check blur
        True
        >>> img_save_helper('img/out/test_image_32x32_blur.png', img_blur)
        """
        # YOUR CODE GOES HERE #
        
        #I WANT TO PREFACE THIS THAT I ASSIGNED i (X-AXIS) AND j (Y-AXIS) TO REPRESENT 
        # THE AXISES OF THE MATRIX JUST LIKE LINEAR ALGEBRA. I TAKE GREAT 
        # INSPIRATION FROM LINEAR ALGEBRA FUNDAMENTALS TO REALIZE THIS TASK. 
        # KEY: AS i INCREASES THE DOWNWARD IT GOES. AS j INCREASES THE RIGHTWARD IT GOES.
        
        #To follow DRY I assigned this to a variable
        pixels = image.get_pixels()
        adjusted_image = []
        #This function is to retrieve the values in 
        # the respective coordinate order.
        # I did this because I was not about to retype this 
        # everytime and there could be an arbitrary amount of pixels.
        #This is to best call relative cordinates to one specific one.
        def pixel_coordinates(pixels, i, j):
            if 0 <= i <= len(pixels) - 1 and 0 <= j <= len(pixels) - 1:
                return pixels[i][j]
            
        #Now I will create 3 functions for 3 scenarios. 
        # Inside pixel (9 pixels to avg). Edge pixel (6 pixels to avg). 
        # Corner pixel (4 pixels to avg).
        def edges(pixels, i, j):
            if i == 0:
                assigned_pixels = [
                    pixel_coordinates(pixels, i, j-1), pixels[i][j], pixel_coordinates(pixels, i, j+1),
                    pixel_coordinates(pixels, i+1, j-1), pixel_coordinates(pixels, i+1, j), pixel_coordinates(pixels, i+1, j+1)
                ]
            elif j == len(pixels) - 1:
                assigned_pixels = [
                    pixel_coordinates(pixels,i-1, j-1), pixel_coordinates(pixels, i-1, j),
                    pixel_coordinates(pixels, i, j-1), pixels[i][j],
                    pixel_coordinates(pixels, i+1, j-1), pixel_coordinates(pixels, i+1, j)
                ]
            elif j == 0:
                assigned_pixels = [
                    pixel_coordinates(pixels, i-1, j), pixel_coordinates(pixels, i-1, j+1),
                    pixels[i][j], pixel_coordinates(pixels, i, j+1),
                    pixel_coordinates(pixels, i+1, j), pixel_coordinates(pixels, i+1, j+1)
                ]
            elif i == len(pixels) - 1:
                assigned_pixels = [
                pixel_coordinates(pixels, i-1, j-1), pixel_coordinates(pixels, i-1, j), pixel_coordinates(pixels, i-1, j+1),
                pixel_coordinates(pixels, i, j-1), pixels[i][j], pixel_coordinates(pixels, i, j+1)
                ]
                #I put an asterisk on it because there could be an arbitrary number
            avg_for_pixel = [sum(value) // len(assigned_pixels) for value in zip(*assigned_pixels)]
            return avg_for_pixel
                
        def corners(pixels, i, j):
            if i == 0 and j == 0:
                assigned_pixels = [
                    pixels[i][j], pixel_coordinates(pixels, i, j+1),
                    pixel_coordinates(pixels, i+1, j), pixel_coordinates(pixels, i+1, j+1)
                ]
            elif i == 0 and j == len(pixels) - 1:
                assigned_pixels = [
                    pixel_coordinates(pixels, i, j-1), pixels[i][j],
                    pixel_coordinates(pixels, i+1, j-1), pixel_coordinates(pixels, i+1, j)
                ]
            elif i == len(pixels) - 1 and j == 0:
                assigned_pixels = [
                    pixel_coordinates(pixels, i-1, j), pixel_coordinates(pixels, i-1, j+1),
                    pixels[i][j], pixel_coordinates(pixels, i, j+1)
                ]
            elif i == len(pixels) - 1 and j == len(pixels) - 1:
                assigned_pixels = [
                    pixel_coordinates(pixels, i-1, j-1), pixel_coordinates(pixels, i-1, j),
                    pixel_coordinates(pixels, i, j-1), pixels[i][j]
                ]
            avg_for_pixel = [sum(value) // len(assigned_pixels) for value in zip(*assigned_pixels)]
            return avg_for_pixel
        
        def insiders(pixels, i, j):
            assigned_pixels = [
                pixel_coordinates(pixels, i-1, j-1), pixel_coordinates(pixels, i-1, j), pixel_coordinates(pixels, i-1, j+1),
                pixel_coordinates(pixels, i, j-1), pixels[i][j], pixel_coordinates(pixels, i, j+1),
                pixel_coordinates(pixels, i+1, j-1), pixel_coordinates(pixels, i+1, j), pixel_coordinates(pixels, i+1, j+1)
            ]
            avg_for_pixel = [sum(value) // len(assigned_pixels) for value in zip(*assigned_pixels)]
            return avg_for_pixel
        
        #Now I will assign the pixels to be blurrified into this function that will grab the various helper functions created.
        def blurifier(pixels, i, j):
            if (i == 0 or i == len(pixels) - 1) and (j == 0 or j == len(pixels) - 1):
                return corners(pixels, i, j)
            elif i == 0 or i == len(pixels) - 1 or j == 0 or j == len(pixels) - 1:
                return edges(pixels, i, j)
            else:
                return insiders(pixels, i, j)
                
        #This is the double for loop to find the corners.
        # The first one is to grab the top and bottom rows.
        for i, row in enumerate(pixels):
                current_row = []
                #This is the second one, to grab the 
                # first and last element which mark the corners.
                for j, element in enumerate(row):
                    current_row.append(blurifier(pixels, i, j))
                    
                adjusted_image.append(current_row)

        return RGBImage(adjusted_image)


# Part 3: Standard Image Processing Methods #
class StandardImageProcessing(ImageProcessingTemplate):
    """
    Represents a standard tier of an image processor
    """

    def __init__(self):
        """
        Creates a new StandardImageProcessing object

        # Check that the cost was assigned
        >>> img_proc = ImageProcessingTemplate()
        >>> img_proc.cost
        0
        """
        # YOUR CODE GOES HERE #
        self.cost = 0
        self.redeem = 0

    def negate(self, image):
        """
        Returns a negated copy of the given image

        # Check the expected cost
        >>> img_proc = StandardImageProcessing()
        >>> img_in = img_read_helper('img/square_32x32.png')
        >>> negated = img_proc.negate(img_in)
        >>> img_proc.get_cost()
        5

        # Check that negate works the same as in the parent class
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_negate.png')
        >>> img_negate = img_proc.negate(img)
        >>> img_negate.pixels == img_exp.pixels # Check negate output
        True
        """
        # YOUR CODE GOES HERE #
        if self.redeem > 0:
            self.redeem -= 1
        else:
            self.cost+=5
        return super().negate(image)

    def grayscale(self, image):
        """
        Returns a grayscale copy of the given image

        """
        # YOUR CODE GOES HERE #
        if self.redeem > 0:
            self.redeem -= 1
        else:
            self.cost+=6
        return super().grayscale(image)
        

    def rotate_180(self, image):
        """
        Returns a rotated version of the given image
        """
        # YOUR CODE GOES HERE #
        if self.redeem > 0:
            self.redeem -= 1
        else:
            self.cost+=10
        return super().rotate_180(image)

    def adjust_brightness(self, image, intensity):
        """
        Returns a new image with adjusted brightness level
        """
        # YOUR CODE GOES HERE #
        if self.redeem > 0:
            self.redeem -= 1
        else:
            self.cost+=1
        return super().adjust_brightness(image, intensity)
    
    def blur(self, image):
        """
        Returns a new image with the pixels blurred
        """
        # YOUR CODE GOES HERE #
        if self.redeem > 0:
            self.redeem -= 1
        else:
            self.cost+=5
        return super().blur(image)

    def redeem_coupon(self, amount):
        """
        Makes the given number of methods calls free

        # Check that the cost does not change for a call to negate
        # when a coupon is redeemed
        >>> img_proc = StandardImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_proc.redeem_coupon(1)
        >>> img = img_proc.rotate_180(img)
        >>> img_proc.get_cost()
        0
        """
        # YOUR CODE GOES HERE #
        if not isinstance(amount, int):
            raise TypeError('Amount must be an integer')
        if not amount > 0:
            raise ValueError('Amount must be a positive integer.')
        self.redeem += amount
        


# Part 4: Premium Image Processing Methods #
class PremiumImageProcessing(ImageProcessingTemplate):
    """
    Represents a paid tier of an image processor
    """

    def __init__(self):
        """
        Creates a new PremiumImageProcessing object

        # Check the expected cost
        >>> img_proc = PremiumImageProcessing()
        >>> img_proc.get_cost()
        50
        """
        # YOUR CODE GOES HERE #
        self.cost = 50

    def chroma_key(self, chroma_image, background_image, color):
        """
        Returns a copy of the chroma image where all pixels with the given
        color are replaced with the background image.

        # Check output
        >>> img_proc = PremiumImageProcessing()
        >>> img_in = img_read_helper('img/square_32x32.png')
        >>> img_in_back = img_read_helper('img/test_image_32x32.png')
        >>> color = (255, 255, 255) 
        >>> img_exp = img_read_helper('img/exp/square_32x32_chroma.png')
        >>> img_chroma = img_proc.chroma_key(img_in, img_in_back, color)
        >>> img_chroma.pixels == img_exp.pixels # Check chroma_key output
        True
        >>> img_save_helper('img/out/square_32x32_chroma.png', img_chroma)
        """
        # YOUR CODE GOES HERE #
        # Check that images are RGBImage instance and have the same size
        if not isinstance(chroma_image, RGBImage) or not isinstance(background_image, RGBImage):
            raise TypeError('chroma_image and background_image must be RGBImage instances')
        if len(chroma_image.pixels) != len(background_image.pixels):
            raise ValueError('chroma_image and background_image must have the same size')
        #Creates a copy of chroma_image that can be manipulated
        final_image = chroma_image.copy()
        #Access the row and column pixels
        for col in range(chroma_image.num_cols):
            for row in range(chroma_image.num_rows):
                #Checks if the pixels in chroma_image corresponds to the 
                #specified color
                if chroma_image.get_pixel(row, col) == color:
                    #Replace the pixels in chroma_image with the 
                    #corresponding pixels in background_image
                    final_image.set_pixel(row, col, background_image.get_pixel(row, col))
                else:
                    continue
        return final_image

    def sticker(self, sticker_image, background_image, x_pos, y_pos):
        """
        Returns a copy of the background image where the sticker image is
        placed at the given x and y position.

        # Test with out-of-bounds image and position size
        >>> img_proc = PremiumImageProcessing()
        >>> img_sticker = img_read_helper('img/square_6x6.png')
        >>> img_back = img_read_helper('img/test_image_32x32.png')
        >>> x, y = (31, 0)
        >>> img_proc.sticker(img_sticker, img_back, x, y)
        Traceback (most recent call last):
        ...
        ValueError: The sticker will not fit at the given position
        >>> x, y = (-4, 0)
        >>> img_proc.sticker(img_sticker, img_back, x, y)
        Traceback (most recent call last):
        ...
        ValueError: x_pos and y_pos must be positive
        >>> x, y = (0, 3.6)
        >>> img_proc.sticker(img_sticker, img_back, x, y)
        Traceback (most recent call last):
        ...
        TypeError: x_pos and y_pos must be integers
        >>> img_proc.sticker([5, 6, 1], img_back, 3, 3)
        Traceback (most recent call last):
        ...
        TypeError: sticker_image and background_image must be RGBImage instances

        # Check output
        >>> img_proc = PremiumImageProcessing()
        >>> img_sticker = img_read_helper('img/square_6x6.png')
        >>> img_back = img_read_helper('img/test_image_32x32.png')
        >>> x, y = (3, 3)
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_sticker.png')
        >>> img_combined = img_proc.sticker(img_sticker, img_back, x, y)
        >>> img_combined.pixels == img_exp.pixels # Check sticker output
        True
        >>> img_save_helper('img/out/test_image_32x32_sticker.png', img_combined)
        """
        # YOUR CODE GOES HERE #
        #Raised exceptions
        if not isinstance(sticker_image, RGBImage) or not \
        isinstance(background_image, RGBImage):
            raise TypeError('sticker_image and background_image must be \
RGBImage instances')
        #Checks if length or width of sticker is greater than those of 
        #background_image
        if sticker_image.size()[0] > background_image.size()[0] or \
        sticker_image.size()[1] > background_image.size()[1]:
            raise ValueError('Sticker should not be wider or taller than \
the background')
        if not isinstance(x_pos, int) or not isinstance(y_pos, int):
            raise TypeError('x_pos and y_pos must be integers')
        if x_pos < 0 or y_pos < 0:
            raise ValueError('x_pos and y_pos must be positive')
        #x-axis refers to the column and y-axis to the row so I added the 
        #coressponding values to sticker_image and comapred them to 
        #background_image
        if x_pos + sticker_image.size()[1] > background_image.size()[1] or \
        y_pos + sticker_image.size()[0] > background_image.size()[0]:
            raise ValueError('The sticker will not fit at the given position')
        #Copy of background_image to add the sticker on
        final_image = background_image.copy()
        #Accesses each pixel of sticker_image and changes it to the pixels of 
        #sticker_image when appropriate
        for col in range(sticker_image.size()[1]):
            for row in range(sticker_image.size()[0]):
                final_image.set_pixel(y_pos + row, x_pos + col, \
                    sticker_image.get_pixel(row, col))
        return final_image
    
    def edge_highlight(self, image):
        """
        Returns a new image with the edges highlighted

        # Check output
        >>> img_proc = PremiumImageProcessing()
        >>> img = img_read_helper('img/test_image_32x32.png')
        >>> img_edge = img_proc.edge_highlight(img)
        >>> img_exp = img_read_helper('img/exp/test_image_32x32_edge.png')
        >>> img_exp.pixels == img_edge.pixels # Check edge_highlight output
        True
        >>> img_save_helper('img/out/test_image_32x32_edge.png', img_edge)
        """
        # YOUR CODE GOES HERE #
        three_to_twoD = [[sum(pixel) // 3 for pixel in row] for row in image.get_pixels()]
        pixels = three_to_twoD
        adjusted_image = []
        #This function is the same dynamic as the blur function. 
        # In fact it was copied and pasted for the adjusted needs off of the instructions.
        def pixel_coordinates(pixels, i, j):
            if 0 <= i <= len(pixels) - 1 and 0 <= j <= len(pixels) - 1:
                return pixels[i][j]
            return None
        #Now I will create 3 functions for 3 scenarios. 
        # Inside pixel (9 pixels to avg). Edge pixel (6 pixels to avg). 
        # Corner pixel (4 pixels to avg).
        def edges(pixels, i, j):
            if i == 0:
                assigned_pixels = [
                    pixel_coordinates(pixels, i, j-1) * -1, pixels[i][j] * 8, pixel_coordinates(pixels, i, j+1) * -1,
                    pixel_coordinates(pixels, i+1, j-1) * -1, pixel_coordinates(pixels, i+1, j) * -1, pixel_coordinates(pixels, i+1, j+1) * -1
                ]
            elif j == len(pixels) - 1:
                assigned_pixels = [
                    pixel_coordinates(pixels,i-1, j-1) * -1, pixel_coordinates(pixels, i-1, j) * -1,
                    pixel_coordinates(pixels, i, j-1) * -1, pixels[i][j] * 8,
                    pixel_coordinates(pixels, i+1, j-1) * -1, pixel_coordinates(pixels, i+1, j) * -1
                ]
            elif j == 0:
                assigned_pixels = [
                    pixel_coordinates(pixels, i-1, j) * -1, pixel_coordinates(pixels, i-1, j+1) * -1,
                    pixels[i][j] * 8, pixel_coordinates(pixels, i, j+1) * -1,
                    pixel_coordinates(pixels, i+1, j) * -1, pixel_coordinates(pixels, i+1, j+1) * -1
                ]
            elif i == len(pixels) - 1:
                assigned_pixels = [
                pixel_coordinates(pixels, i-1, j-1) * -1, pixel_coordinates(pixels, i-1, j) * -1, pixel_coordinates(pixels, i-1, j+1) * -1,
                pixel_coordinates(pixels, i, j-1) * -1, pixels[i][j] * 8, pixel_coordinates(pixels, i, j+1) * -1
                ]
                #I put an asterisk on it because there could be an arbitrary number
            
            sum_for_pixel = sum(assigned_pixels)
            if sum_for_pixel > 255:
                sum_for_pixel = 255
            elif sum_for_pixel < 0:
                sum_for_pixel = 0
            return [sum_for_pixel, sum_for_pixel, sum_for_pixel]
                
        def corners(pixels, i, j):
            if i == 0 and j == 0:
                assigned_pixels = [
                    pixels[i][j] * 8, pixel_coordinates(pixels, i, j+1) * -1,
                    pixel_coordinates(pixels, i+1, j) * -1, pixel_coordinates(pixels, i+1, j+1) * -1
                ]
            elif i == 0 and j == len(pixels) - 1:
                assigned_pixels = [
                    pixel_coordinates(pixels, i, j-1) * -1, pixels[i][j] * 8,
                    pixel_coordinates(pixels, i+1, j-1) * -1, pixel_coordinates(pixels, i+1, j) * -1
                ]
            elif i == len(pixels) - 1 and j == 0:
                assigned_pixels = [
                    pixel_coordinates(pixels, i-1, j) * -1, pixel_coordinates(pixels, i-1, j+1) * -1,
                    pixels[i][j] * 8, pixel_coordinates(pixels, i, j+1) * -1
                ]
            elif i == len(pixels) - 1 and j == len(pixels) - 1:
                assigned_pixels = [
                    pixel_coordinates(pixels, i-1, j-1) * -1, pixel_coordinates(pixels, i-1, j) * -1,
                    pixel_coordinates(pixels, i, j-1) * -1, pixels[i][j] * 8
                ]
            sum_for_pixel = sum(assigned_pixels)
            if sum_for_pixel > 255:
                sum_for_pixel = 255
            elif sum_for_pixel < 0:
                sum_for_pixel = 0
            return [sum_for_pixel, sum_for_pixel, sum_for_pixel]
        
        def insiders(pixels, i, j):
            assigned_pixels = [
                pixel_coordinates(pixels, i-1, j-1) * -1, pixel_coordinates(pixels, i-1, j) * -1, pixel_coordinates(pixels, i-1, j+1) * -1,
                pixel_coordinates(pixels, i, j-1) * -1, pixels[i][j] * 8, pixel_coordinates(pixels, i, j+1) * -1,
                pixel_coordinates(pixels, i+1, j-1) * -1, pixel_coordinates(pixels, i+1, j) * -1, pixel_coordinates(pixels, i+1, j+1) * -1
            ]
            sum_for_pixel = sum(assigned_pixels)
            if sum_for_pixel > 255:
                sum_for_pixel = 255
            elif sum_for_pixel < 0:
                sum_for_pixel = 0
            return [sum_for_pixel, sum_for_pixel, sum_for_pixel]
        
        #Now I will assign the pixels to be blurrified into this function that will grab the various helper functions created.
        def highlighter(pixels, i, j):
            if (i == 0 or i == len(pixels) - 1) and (j == 0 or j == len(pixels) - 1):
                return corners(pixels, i, j)
            elif i == 0 or i == len(pixels) - 1 or j == 0 or j == len(pixels) - 1:
                return edges(pixels, i, j)
            else:
                return insiders(pixels, i, j)
                
        #This is the double for loop to find the corners.
        # The first one is to grab the top and bottom rows.
        for i, row in enumerate(pixels):
            
                current_row = []
                #This is the second one, to grab the 
                # first and last element which mark the corners.
                for j, element in enumerate(row):
                    
                    current_row.append(highlighter(pixels, i, j))
                    
                adjusted_image.append(current_row)
        
        return RGBImage(adjusted_image)


# Part 5: Image KNN Classifier #
class ImageKNNClassifier:
    """
    Represents a simple KNNClassifier
    """

    def __init__(self, k_neighbors):
        """
        Creates a new KNN classifier object
        """
        # YOUR CODE GOES HERE #
        self.k_neighbors = k_neighbors

    def fit(self, data):
        """
        Stores the given set of data and labels for later
        """
        # YOUR CODE GOES HERE #
        #If given number of data points is less than the number of neighbors
        #raise error, else store input data in the data instance
        if len(data) < self.k_neighbors:
            raise ValueError("Number of data points should be greater than \
the number of neighbors.")
        else:
            self.data = data


    def distance(self, image1, image2):
        """
        Returns the distance between the given images

        >>> img1 = img_read_helper('img/steve.png')
        >>> img2 = img_read_helper('img/knn_test_img.png')
        >>> knn = ImageKNNClassifier(3)
        >>> knn.distance(img1, img2)
        15946.312896716909
        >>> knn.distance(('r','g','b'), img2)
        Traceback (most recent call last):
        ...
        TypeError: Both image 1 and image 2 should be RGBImage instances.
        """
        # YOUR CODE GOES HERE #
        # Check if both image are RBGImage instances and have the same size.
        if not isinstance(image1, RGBImage) or not isinstance(image2, RGBImage):
            raise TypeError('Both image 1 and image 2 should be RGBImage instances.')
        if image1.size() != image2.size():
            raise ValueError('Both image 1 and image 2 should have the same size.')

        # So the logic I had here was that we need to iterate through each 
        #row and column of pixels in each image. Then, we need to fetch RBG 
        #values for which I added another loop that iterates through the 3 
        #channels. Lastly, we subtract the values, square them, and add them 
        #together. Then we take the square root of the summed values.
        squared_diff = sum(
            (image1.get_pixel(row, col)[RGB_channel] - image2.get_pixel(row, col)[RGB_channel]) ** 2 \
            for row in range(image1.size()[0]) for col in range(image1.size()[1])\
            for RGB_channel in range(3)
        )
        return squared_diff ** 0.5

    def vote(self, candidates):
        """
        Returns the most frequent label in the given list

        >>> knn = ImageKNNClassifier(3)
        >>> knn.vote(['label1', 'label2', 'label2', 'label2', 'label1'])
        'label2'
        >>> knn.vote(['label1', 'label2', 'label2', 'label1'])
        'label1'
        """
        # YOUR CODE GOES HERE #
        #Create an empty dictionary to keep tract of the count of all labels
        #Increases count by 1 each time the same label sppears in candidates.
        count_dict = {}
        for candidate in candidates:
            if candidate in count_dict:
                count_dict[candidate] += 1
            else:
                count_dict[candidate] = 1
        #Lmk if there's a better way to do this bit I reversed the key and
        #values in the count dictionaries and sorted them to get the label
        # with the highest value by indexing. The purposing of reversing 
        # was to help the sort function access the keys and sort according
        # to them.
        reverse_count_dict = {count:candidate for candidate, count in \
        sorted(count_dict.items(), reverse = True)}
        return list(reverse_count_dict.values())[0]

    def predict(self, image):
        """
        Predicts the label of the given image using the labels of
        the K closest neighbors to this image

        The test for this method is located in the knn_tests method below
        """
        # YOUR CODE GOES HERE #
        # If no training data is provided to the classifier it should raise a
        #value error.
        if self.data is None:
            raise ValueError("The fit method has not been called so we do not \
have any training data to make predictions.")
        # I created a list of tuples of the format (distance, label) which 
        # would make it easier to sort based on the distance later. Then, I 
        # calculated the distance between our input image and the data that was
        # assumed to have been inputted using fit before calling this function.
        # Sorted  the list in ascending order to get the smallest values that 
        # correspond to the closest match between the image and the data.
        distances = sorted([(self.distance(image, data_image), label) \
            for data_image, label in self.data])
        # I sliced the list of distances using k_neighbors to get the first k 
        # tuples in the list. Then, I used map to get the corresponding labels.
        k_nearest_labels = list(map(lambda x: x[1], distances[:self.k_neighbors]))
        # Lastly, I used vote to get the label that was seem most frequenlty.
        # This would be the label that we would predict the image to fall in to.
        prediction = self.vote(k_nearest_labels) 
        return prediction


def knn_tests(test_img_path):
    """
    Function to run knn tests

    >>> knn_tests('img/knn_test_img.png')
    'nighttime'
    """
    # Read all of the sub-folder names in the knn_data folder
    # These will be treated as labels
    path = 'knn_data'
    data = []
    for label in os.listdir(path):
        label_path = os.path.join(path, label)
        # Ignore non-folder items
        if not os.path.isdir(label_path):
            continue
        # Read in each image in the sub-folder
        for img_file in os.listdir(label_path):
            train_img_path = os.path.join(label_path, img_file)
            img = img_read_helper(train_img_path)
            # Add the image object and the label to the dataset
            data.append((img, label))

    # Create a KNN-classifier using the dataset
    knn = ImageKNNClassifier(5)

    # Train the classifier by providing the dataset
    knn.fit(data)

    # Create an RGBImage object of the tested image
    test_img = img_read_helper(test_img_path)

    # Return the KNN's prediction
    predicted_label = knn.predict(test_img)
    return predicted_label
