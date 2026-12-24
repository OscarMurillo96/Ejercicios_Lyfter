"""
- Crea un bubble_sort por tu cuenta sin revisar el código de la lección.
- Modifica el bubble_sort para que funcione de derecha a izquierda, ordenando los números menores primero.
"""
#Sorts the list in place, from smallest to largest
def bubble_sort(random_list):
    #External cycle: each pass moves the smallest remaining number to the front
    for outer_index in range(0, len(random_list) - 1):
        #Internal cycle: goes from the end toward the front, comparing each value with its left neighbor.
        for index in range(len(random_list) - 1, outer_index, -1):
            #Saves the two neighboring values to compare them
            current = random_list[index]
            left_element = random_list[index - 1]
            #If the right value is smaller than its left neighbor, they must swap.
            if current < left_element:
                random_list[index] = left_element
                random_list[index - 1] = current

    #Prints from the first position to the last. The output is smallest to largest.
    for position in range(len(random_list)):
        #Last position: print with a newline.
        if position == len(random_list) - 1:
            print(random_list[position])
        #Other values: print with a comma and space, no newline.
        else:
            print(random_list[position], end=", ")

#Unordered list
my_list = [18, -11, 68, 6, 32, 53, -2]
#Sorts my_list from smallest to largest.
bubble_sort(my_list)